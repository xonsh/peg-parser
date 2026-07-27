import ast
import itertools
from typing import IO, Any

from pegen import grammar
from pegen.grammar import (
    Alt,
    Gather,
    Item,
    NamedItem,
    NameLeaf,
    NegativeLookahead,
    PositiveLookahead,
    Repeat0,
    Repeat1,
    Rhs,
    Rule,
    StringLeaf,
)
from pegen.parser_generator import ParserGenerator
from pegen.python_generator import (
    MODULE_PREFIX,
    MODULE_SUFFIX,
    InvalidNodeVisitor,
    PythonCallMakerVisitor,
    PythonParserGenerator,
    UsedNamesVisitor,
)
from xonsh_peg_parser.tokenize import Token


class XonshCallMakerVisitor(PythonCallMakerVisitor):
    def __init__(self, parser_generator: "XonshParserGenerator"):
        self.gen = parser_generator
        self.cache: dict[Any, Any] = {}
        self.keywords: set[str] = set()
        self.soft_keywords: set[str] = set()

    def lookahead_call_helper(self, node: Item, nested=True) -> tuple[str, str]:
        _name, call = self.visit(node.node if nested else node)
        head, tail = call.split("(", 1)
        assert tail[-1] == ")"
        tail = tail[:-1]
        return head, tail

    def _call_helper(self, node: Item, nested=True):
        for arg in self.lookahead_call_helper(node, nested=nested):
            if arg:
                yield arg

    def visit_NameLeaf(self, node: NameLeaf) -> tuple[str | None, str]:
        name = node.value
        special = {"SOFT_KEYWORD", "KEYWORD", "NAME", "ANY_TOKEN"}
        if name in special:
            name = name.lower()
            return name, f"self.{name}()"
        if name.isupper() and (name in self.gen.tokens):
            token = self.gen.tokens_enum[name]
            return "_" + name.lower(), f"self.token('{token.name}')"
        return name, f"self.{name}()"

    def rhs_helper(self, node: Rhs) -> tuple[str, str] | None:
        # special case to reduce generated code size
        if (
            len(node.alts) <= 1
            or (any(a.action for a in node.alts))
            or (any(len(a.items) > 1 for a in node.alts))
        ):
            return None
        alt_funcs = itertools.chain.from_iterable(a.items for a in node.alts)
        args = []
        for fn in alt_funcs:
            head, tail = self.lookahead_call_helper(fn, nested=False)
            if tail:
                args.append(f"({head}, {tail})")  # tuple
            else:
                args.append(head)  # func
        return "seq_alts", f"self.seq_alts({', '.join(args)},)"

    # def visit_Rhs(self, node: Rhs) -> tuple[str | None, str]:
    #     if node in self.cache:
    #         return self.cache[node]
    #     if len(node.alts) == 1 and len(node.alts[0].items) == 1:
    #         self.cache[node] = self.visit(node.alts[0].items[0])
    #     elif simple := self.rhs_helper(node):
    #         name, call = simple
    #         self.cache[node] = name, call
    #     else:
    #         name = self.gen.artifical_rule_from_rhs(node)
    #         self.cache[node] = name, f"self.{name}()"
    #     return self.cache[node]

    def visit_Gather(self, node: Gather) -> tuple[str, str]:
        if node in self.cache:
            return self.cache[node]
        func, fn_args = self.lookahead_call_helper(node)
        if fn_args:
            func = f"({func}, {fn_args})"
        sep = ", ".join(self._call_helper(node.separator, nested=False))
        self.cache[node] = "gathered", f"self.gathered({func}, {sep})"  # No trailing comma here either!
        return self.cache[node]

    def visit_PositiveLookahead(self, node: PositiveLookahead) -> tuple[None, str]:
        args = ", ".join(self._call_helper(node))
        return None, f"self.positive_lookahead({args})"

    def visit_NegativeLookahead(self, node: NegativeLookahead) -> tuple[None, str]:
        args = ", ".join(self._call_helper(node))
        return None, f"self.negative_lookahead({args})"

    def get_repeated(self, node):
        if isinstance(node.node, NameLeaf):
            args = ", ".join(self._call_helper(node))
        else:
            rhs = Rhs([Alt([NamedItem(None, node.node)])])
            args = ", ".join(self._call_helper(rhs, nested=False))
        return f"self.repeated({args})"

    def visit_Repeat0(self, node: Repeat0) -> tuple[str, str]:
        if node in self.cache:
            return self.cache[node]
        # Also a trailing comma! to make this a tuple result
        func = self.get_repeated(node) + ","
        self.cache[node] = "zero_or_more", func
        return self.cache[node]

    def visit_Repeat1(self, node: Repeat1) -> tuple[str, str]:
        if node in self.cache:
            return self.cache[node]
        self.cache[node] = "one_or_more", self.get_repeated(node)
        return self.cache[node]


class XonshParserGenerator(PythonParserGenerator):
    def __init__(
        self,
        grammar: grammar.Grammar,
        file: IO[str] | None,
        unreachable_formatting: str | None = None,
        memoize_all: bool = False,
    ):
        self.tokens_enum = Token
        self.memoize_all = memoize_all
        tokens = {t.name for t in Token}
        tokens.update(["SOFT_KEYWORD", "KEYWORD", "ANY_TOKEN"])
        ParserGenerator.__init__(self, grammar, tokens, file)
        self._rhs_func_cache: dict[str, tuple[str, Rhs]] = {}
        self.callmakervisitor = XonshCallMakerVisitor(self)
        self.invalidvisitor = InvalidNodeVisitor()
        self.usednamesvisitor = UsedNamesVisitor()
        self.unreachable_formatting = unreachable_formatting or "None  # pragma: no cover"
        self.location_formatting = "**self.span(_lnum, _col)"
        self.cleanup_statements: list[str] = []
        self.rule_variable_names: set[str] = set()
        self.pratt_tables: dict[str, str] = {}

    def artifical_rule_from_rhs(self, rhs: Rhs) -> str:
        self.counter += 1
        name = f"_tmp_{self.counter}"  # TODO: Pick a nicer name.
        if dup := self._rhs_func_cache.get(repr(rhs)):
            return dup[0]
        else:
            self._rhs_func_cache[repr(rhs)] = (name, rhs)
        self.todo[name] = Rule(name, None, rhs)
        return name

    def generate(self, filename: str) -> None:
        header = self.grammar.metas.get("header", MODULE_PREFIX)
        if header is not None:
            self.print(header.rstrip("\n").format(filename=filename))
        subheader = self.grammar.metas.get("subheader", "")
        if subheader:
            self.print(subheader)
        cls_name = self.grammar.metas.get("class", "GeneratedParser")
        self.print("# Keywords and soft keywords are listed at the end of the parser definition.")
        self.print(f"class {cls_name}(Parser):")
        while self.todo:
            for rulename, rule in list(self.todo.items()):
                del self.todo[rulename]
                self.print()
                with self.indent():
                    self.visit(rule)

        self.print()
        with self.indent():
            self.print(f"KEYWORDS = {tuple(sorted(self.callmakervisitor.keywords))} # fmt: skip")
            self.print(f"SOFT_KEYWORDS = {tuple(sorted(self.callmakervisitor.soft_keywords))} # fmt: skip")
            for table_str in self.pratt_tables.values():
                self.print()
                self.printblock(table_str)

        trailer = self.grammar.metas.get("trailer", MODULE_SUFFIX.format(class_name=cls_name))
        if trailer is not None:
            self.print(trailer.rstrip("\n"))

    def add_return(self, ret_val: str) -> None:
        for stmt in self.cleanup_statements:
            self.print(stmt)
        # terse representation of return values
        ret_val = ast.unparse(ast.parse(ret_val))

        if ret_val.startswith("self.raise_"):
            self.print(ret_val)
        else:
            self.print(f"return {ret_val}")

    def visit_Rule(self, node: Rule) -> None:
        if node.memo == "precedence":
            self.generate_precedence_climbing_rule(node)
            return
        is_loop = node.is_loop()
        is_gather = node.is_gather()
        rhs = node.flatten()
        method_args = ""
        self.rule_variable_names.clear()
        if node.left_recursive:
            if node.leader:
                self.print("@memoize_left_rec")
            else:
                # Non-leader rules in a cycle are not memoized,
                # but they must still be logged.
                self.print("@logger")
        elif node.memo or self.memoize_all:
            self.print("@memoize")
            # method_args = ", mark: Mark"
        node_type = node.type or "Any"
        self.print(f"def {node.name}(self{method_args}) -> {node_type} | None:")
        with self.indent():
            self.print(f"# {node.name}: {rhs}")
            if node.nullable:
                self.print(f"# nullable={node.nullable}")

            if node.name.endswith("without_invalid"):
                self.print("_prev_call_invalid = self.call_invalid_rules")
                self.print("self.call_invalid_rules = False")
                self.cleanup_statements.append("self.call_invalid_rules = _prev_call_invalid")

            # special case to reduce generated code size
            if simple := self.callmakervisitor.rhs_helper(node.rhs):
                _, call = simple
                self.print(f"return {call}")
                return

            self.print("mark = self._mark()")
            if self.alts_uses_locations(node.rhs.alts):
                self.print("_lnum, _col = self._tokenizer.peek().start")
            if is_loop:
                self.print("children = []")
            self.visit(rhs, is_loop=is_loop, is_gather=is_gather)
            if is_loop:
                self.add_return("children")
            else:
                self.add_return("None")

        if node.name.endswith("without_invalid"):
            self.cleanup_statements.pop()

    def print_action(
        self,
        action: str | None,
        locations: bool,
        unreachable: bool,
        is_gather: bool,
        is_loop: bool,
        has_invalid: bool,
    ) -> None:
        if action and hasattr(self, "rename_map") and self.rename_map:
            try:
                tree = ast.parse(action, mode="eval")

                class KeywordRenamer(ast.NodeTransformer):
                    def visit_Name(self_, node: ast.Name):
                        if node.id in self.rename_map:
                            return ast.copy_location(
                                ast.Name(id=self.rename_map[node.id], ctx=node.ctx), node
                            )
                        return node

                tree = KeywordRenamer().visit(tree)
                action = ast.unparse(tree)
            except Exception:  # noqa: BLE001, S110
                pass

        if not action:
            if is_gather:
                assert len(self.local_variable_names) == 2
                action = f"[{self.local_variable_names[0]}] + {self.local_variable_names[1]}"
            elif has_invalid:
                assert unreachable
                assert isinstance(action, str)  # for type checker
            elif len(self.local_variable_names) == 1:
                action = f"{self.local_variable_names[0]}"
            else:
                action = f"[{', '.join(self.local_variable_names)}]"

        if is_loop:
            self.print(f"children.append({action})")
            self.print("mark = self._mark()")
        else:
            self.add_return(f"{action}")

    def generate_precedence_climbing_rule(self, node: Rule) -> None:
        # Group alternatives by '--' boundaries
        levels = []
        current_level = []
        for alt in node.rhs.alts:
            if (
                len(alt.items) == 1
                and isinstance(alt.items[0].item, StringLeaf)
                and alt.items[0].item.value in ("'--'", '"--"')
            ):
                if current_level:
                    levels.append(current_level)
                    current_level = []
            else:
                current_level.append(alt)
        if current_level:
            levels.append(current_level)

        # The last level contains the primary rule (fallback)
        primary_item = levels[-1][0].items[0]
        primary_rule = primary_item.item.value

        # Operators are in levels[:-1]
        operators = []
        for prec_idx, level_alts in enumerate(levels[:-1]):
            prec = prec_idx + 1
            for alt in level_alts:
                action = alt.action
                if action:
                    if "LOCATIONS" in action:
                        action = action.replace("LOCATIONS", self.location_formatting)
                    if hasattr(self, "rename_map") and self.rename_map:
                        try:
                            tree = ast.parse(action, mode="eval")

                            class KeywordRenamer(ast.NodeTransformer):
                                def visit_Name(self_, n: ast.Name):
                                    if n.id in self.rename_map:
                                        return ast.copy_location(
                                            ast.Name(id=self.rename_map[n.id], ctx=n.ctx), n
                                        )
                                    return n

                            tree = KeywordRenamer().visit(tree)
                            action = ast.unparse(tree)
                        except Exception as ex:  # noqa: BLE001
                            print(ex)

                # Prefix operator check: e.g. 'not' a=expression or '+' a=expression
                if (
                    len(alt.items) == 2
                    and isinstance(alt.items[0].item, StringLeaf)
                    and (alt.items[1].item.value == node.name or alt.items[1].name is not None)
                ):
                    op_str = alt.items[0].item.value.strip("'\"")
                    var_name = alt.items[1].name or "operand"
                    if not action:
                        action = f"[{op_str!r}, {var_name}]"
                    operators.append(
                        {
                            "op": op_str,
                            "prec": prec,
                            "op_type": "prefix",
                            "action": action,
                            "var_name": var_name,
                        }
                    )
                # Infix operator check: e.g. x=expression '+' y=expression or x=expression 'not' 'in' y=expression
                elif len(alt.items) >= 3:
                    left_item = alt.items[0]
                    right_item = alt.items[-1]
                    op_items = alt.items[1:-1]
                    op_str = " ".join(
                        item.item.value.strip("'\"") for item in op_items if isinstance(item.item, StringLeaf)
                    )

                    assoc = "L"
                    if right_item.item.value == node.name and left_item.item.value != node.name:
                        assoc = "R"

                    left_var = left_item.name or "left"
                    right_var = right_item.name or "right"
                    if not action:
                        action = f"[{left_var}, {right_var}]"

                    operators.append(
                        {
                            "op": op_str,
                            "prec": prec,
                            "assoc": assoc,
                            "op_type": "infix",
                            "action": action,
                            "left_var": left_var,
                            "right_var": right_var,
                        }
                    )

        # Sort operators by length of 'op' descending to match longer operators first
        operators.sort(key=lambda item: len(item["op"]), reverse=True)

        # Build table string
        table_lines = []
        table_lines.append(
            f"_PRATT_TABLE_{node.name}: ClassVar[builtins.dict[str, builtins.dict[str, tuple[int | None, int | None, str, Callable[..., Any]]]]] = {{"
        )
        prefix_ops = [op for op in operators if op["op_type"] == "prefix"]
        infix_ops = [op for op in operators if op["op_type"] == "infix"]

        table_lines.append("    'prefix': {")
        for op_info in prefix_ops:
            prec = op_info["prec"]
            r_bp = prec * 2
            action_lambda = f"lambda self, {op_info['var_name']}, _lnum, _col: {op_info['action']}"
            table_lines.append(f"        {op_info['op']!r}: (None, {r_bp}, 'prefix', {action_lambda}),")
        table_lines.append("    },")

        table_lines.append("    'infix': {")
        for op_info in infix_ops:
            prec = op_info["prec"]
            assoc = op_info["assoc"]
            l_bp, r_bp = (prec * 2, prec * 2 + 1) if assoc == "L" else (prec * 2 + 1, prec * 2)
            action_lambda = f"lambda self, {op_info['left_var']}, {op_info['right_var']}, _lnum, _col: {op_info['action']}"
            table_lines.append(f"        {op_info['op']!r}: ({l_bp}, {r_bp}, 'infix', {action_lambda}),")
        table_lines.append("    },")
        table_lines.append("}")
        self.pratt_tables[node.name] = "\n".join(table_lines)

        node_type = node.type or "Any"
        self.print(f"def {node.name}(self) -> {node_type} | None:")
        with self.indent():
            self.print(f"# {node.name} Pratt parser")
            self.print(f"return self.pratt_parse(self.{primary_rule}, self._PRATT_TABLE_{node.name})")

    def print(self, *args: object) -> None:
        super().print(*args)
        self.file.flush()
