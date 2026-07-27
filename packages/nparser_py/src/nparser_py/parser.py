from enum import Enum, auto

from .grammar import match_token
from .grammar_data import GrammarNode, grammarSet, successGrammarNode
from .lexer_types import Lexer, Mode, TokenNode
from .token_type import Token


class ParseStatus(Enum):
    Normal = auto()
    Finished = auto()
    Error = auto()


class ParseNode:
    __slots__ = ("children", "grammar_node_seq", "token_node")

    def __init__(self, token_node: TokenNode, first_token: TokenNode | None = None):
        self.token_node = token_node
        self.children: list[ParseNode] = []
        self.grammar_node_seq: list[GrammarNode] = []

        if first_token is None:
            # First constructor branch in Nim: assert tokenNode.token.isTerminator
            assert token_node.token.is_terminator()
            return

        # Second constructor branch
        node = grammarSet[token_node.token]
        assert first_token.token in node.firstSet

        g_node = node.rootNode
        to_add: ParseNode | None = None
        for child in g_node.epsilonSet:
            if match_token(child, first_token.token):
                self.grammar_node_seq.append(child)
                if child.token is not None and child.token.is_terminator():
                    if to_add is None:
                        to_add = ParseNode(first_token)
                    else:
                        assert to_add.token_node.token == child.token
                else:
                    if to_add is None:
                        # child.token can be None if kind is 's', but match_token shouldn't return true for 's' unless it's successGrammarNode
                        # wait, successGrammarNode.token is None. But successGrammarNode.match_token returns true if first_token is terminator...
                        # wait, in nim: `child.token.isTerminator` is checked. `successGrammarNode.token` is NULLTOKEN which is a terminator (0 < boundary).
                        # Let's ensure child.token is not None here, or fallback to NULLTOKEN
                        from .lexer import new_token_node

                        to_add = ParseNode(
                            new_token_node(child.token if child.token else Token.NULLTOKEN), first_token
                        )
                    else:
                        assert to_add.token_node.token == (child.token if child.token else Token.NULLTOKEN)
        assert to_add is not None
        self.children.append(to_add)

    def __str__(self) -> str:
        if not self.children:
            return f"{self.token_node}"
        string_seq = [str(self.token_node)]
        for child in self.children:
            string_seq.extend("    " + line for line in str(child).split("\n"))
        return "\n".join(string_seq)

    def finished(self) -> bool:
        non_terminator_token_appeared = False
        for gn in self.grammar_node_seq:
            if successGrammarNode not in gn.nextSet:
                return False
            if not non_terminator_token_appeared and (gn.token is None or not gn.token.is_terminator()):
                non_terminator_token_appeared = True
                if not self.children[-1].finished():
                    return False
        return True

    def apply_token(self, token: TokenNode) -> ParseStatus:
        new_gn_seq: list[GrammarNode] = []
        this_layer = False

        def add_nexts(gn: GrammarNode):
            nonlocal this_layer
            for next_gn in gn.nextSet:
                if match_token(next_gn, token.token):
                    new_gn_seq.append(next_gn)
                    if next_gn is successGrammarNode:
                        continue
                    if this_layer:
                        assert self.children[-1].token_node.token == next_gn.token
                    else:
                        this_layer = True
                        if next_gn.token is not None and next_gn.token.is_terminator():
                            self.children.append(ParseNode(token))
                        else:
                            from .lexer import new_token_node

                            t = next_gn.token if next_gn.token else Token.NULLTOKEN
                            self.children.append(ParseNode(new_token_node(t), token))

        non_terminator_token_appeared = False
        for gn in self.grammar_node_seq:
            if gn.kind == "a":
                if gn.token is not None and gn.token.is_terminator():
                    add_nexts(gn)
                else:
                    if not non_terminator_token_appeared:
                        child_status = self.children[-1].apply_token(token)
                        non_terminator_token_appeared = True
                    if child_status == ParseStatus.Normal:
                        new_gn_seq.append(gn)
                    elif child_status == ParseStatus.Error:
                        pass
                    elif child_status == ParseStatus.Finished:
                        add_nexts(gn)
            elif gn.kind == "s":
                pass
            else:
                raise AssertionError(f"Grammar Node has kind {gn.kind}")

        if not new_gn_seq:
            return ParseStatus.Error

        self.grammar_node_seq = new_gn_seq

        if len(self.grammar_node_seq) == 1 and self.grammar_node_seq[0] is successGrammarNode:
            return ParseStatus.Finished
        else:
            return ParseStatus.Normal


def parse_with_state(
    input_str: str, lexer: Lexer, mode: Mode = Mode.File, parse_node_arg: ParseNode | None = None
) -> ParseNode | None:
    from .lexer import clear_tokens, lex_string

    lex_string(lexer, input_str, mode)
    try:
        token_seq = lexer.token_nodes
        if not token_seq and mode != Mode.Single:
            return None

        start = 0
        if parse_node_arg is None:
            first_token = token_seq[0]
            start = 1
            if mode == Mode.Single:
                root_token = Token.single_input
            elif mode == Mode.File:
                root_token = Token.file_input
            elif mode == Mode.Eval:
                root_token = Token.eval_input
            else:
                root_token = Token.file_input

            if first_token.token not in grammarSet[root_token].firstSet:
                raise SyntaxError(f"inner SyntaxError token at {first_token.line_no}:{first_token.col_no}")

            from .lexer import new_token_node

            parse_node = ParseNode(new_token_node(root_token), first_token)
        else:
            parse_node = parse_node_arg

        for token in token_seq[start:]:
            status = parse_node.apply_token(token)
            if status == ParseStatus.Normal:
                continue
            else:
                raise SyntaxError(
                    f"inner SyntaxError ParseStatus: {status} at {token.line_no}:{token.col_no}"
                )
        return parse_node
    finally:
        clear_tokens(lexer)


def parse(input_str: str, file_name: str, mode: Mode = Mode.File) -> ParseNode | None:
    lexer = Lexer(file_name)
    return parse_with_state(input_str, lexer, mode)
