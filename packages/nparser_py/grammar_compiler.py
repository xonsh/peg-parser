import os
import sys

# Ensure we can import nparser_py token_type
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from nparser_py.token_type import Token, strTokenMap


class Repeat:
    NONE = 0
    STAR = 1
    PLUS = 2
    QUERY = 3


class GrammarNode:
    def __init__(self, kind: str, token_string: str = ""):
        self.id = 0
        self.father = None
        self.repeat = Repeat.NONE
        self.epsilonSet = set()
        self.kind = kind

        if kind == "a":
            self.token = strTokenMap[token_string]
            self.nextSet = set()
            self.children = []
        elif kind == "s":
            self.token = Token.NULLTOKEN
            self.nextSet = set()
            self.children = []
        elif kind in "ABCDEFGH+*?":
            self.token = None
            self.nextSet = set()
            self.children = []
        else:
            raise ValueError(f"unknown name: {kind}")

    def is_grammar_terminator(self):
        return self.kind == "a" or self.kind == "s"

    def add_child(self, child):
        self.children.append(child)
        child.father = self

    def is_optional(self):
        return self.repeat == Repeat.STAR or self.repeat == Repeat.QUERY


successGrammarNode = GrammarNode("s")


class Grammar:
    def __init__(self, name: str, grammar_string: str):
        self.token = strTokenMap[name]
        self.grammar_string = grammar_string
        self.firstSet = set()
        self.cursor = 0

        self.rootNode = self.matchF()
        assert not self.rootNode.is_grammar_terminator()

        self.assign_id()
        self.gen_epsilon_set()
        self.gen_next_set()

    def exhausted(self):
        return self.cursor >= len(self.grammar_string)

    def get_char(self):
        while self.cursor < len(self.grammar_string) and self.grammar_string[self.cursor].isspace():
            self.cursor += 1
        if self.exhausted():
            return None
        c = self.grammar_string[self.cursor]
        self.cursor += 1
        return c

    def error_grammar(self):
        s = self.grammar_string
        c = self.cursor
        msg = f"invalid syntax for {s[:c]} $${s[c] if c < len(s) else 'EOF'}$$ {s[c + 1 :]}"
        raise ValueError(msg)

    def matchA(self):
        b = self.matchB()
        e = self.matchE()
        h = self.matchH()

        if e is not None:
            if e.kind == "+":
                assert b.repeat == Repeat.NONE
                b.repeat = Repeat.PLUS
            elif e.kind == "*":
                assert b.repeat == Repeat.NONE
                b.repeat = Repeat.STAR
            else:
                assert False

        if h is not None:
            result = GrammarNode("A")
            result.add_child(b)
            if h.repeat != Repeat.NONE or h.kind == "F" or h.is_grammar_terminator():
                result.add_child(h)
            else:
                for child in h.children:
                    result.add_child(child)
            return result
        else:
            return b

    def matchB(self):
        c = self.get_char()
        if c == "[":
            return self.matchC()
        elif c == "(":
            return self.matchD()
        elif c == "'":
            start = self.cursor
            end = self.grammar_string.find("'", start)
            if end == -1:
                self.error_grammar()
            substr = self.grammar_string[start:end]
            self.cursor = end + 1
            return GrammarNode("a", substr)
        else:
            start = self.cursor - 1
            while self.cursor < len(self.grammar_string) and (
                self.grammar_string[self.cursor].isalnum() or self.grammar_string[self.cursor] == "_"
            ):
                self.cursor += 1
            substr = self.grammar_string[start : self.cursor]
            return GrammarNode("a", substr)

    def matchC(self):
        res = self.matchF()
        res.repeat = Repeat.QUERY
        c = self.get_char()
        if c != "]":
            self.error_grammar()
        return res

    def matchD(self):
        res = self.matchF()
        c = self.get_char()
        if c != ")":
            self.error_grammar()
        return res

    def matchE(self):
        if self.exhausted():
            return None
        saved_cursor = self.cursor
        c = self.get_char()
        if c == "+":
            return GrammarNode("+")
        elif c == "*":
            return GrammarNode("*")
        else:
            self.cursor = saved_cursor
            return None

    def matchF(self):
        a = self.matchA()
        g = self.matchG()
        if g is not None:
            res = GrammarNode("F")
            res.add_child(a)
            for child in g.children:
                res.add_child(child)
            return res
        else:
            if a.kind == "a":
                res = GrammarNode("A")
                res.add_child(a)
                return res
            elif a.kind in ("A", "F"):
                return a
            else:
                assert False

    def matchG(self):
        if self.exhausted():
            return None
        saved_cursor = self.cursor
        c = self.get_char()
        if c == "|":
            res = GrammarNode("G")
            res.add_child(self.matchA())
            g = self.matchG()
            if g is not None:
                for child in g.children:
                    res.add_child(child)
            return res
        else:
            self.cursor = saved_cursor
            return None

    def matchH(self):
        if self.exhausted():
            return None
        saved_cursor = self.cursor
        c = self.get_char()
        if c is not None and (c.isalpha() or c in "['("):
            self.cursor = saved_cursor
            return self.matchA()
        else:
            self.cursor = saved_cursor
            return None

    def assign_id(self):
        from collections import deque

        to_visit = deque([self.rootNode])
        idx = 1
        while to_visit:
            node = to_visit.popleft()
            node.id = idx
            idx += 1
            if not node.is_grammar_terminator():
                for child in node.children:
                    to_visit.append(child)

    def next_in_tree(self, node):
        res = set()
        cur_node = node
        while True:
            father = cur_node.father
            if father is None:
                res.add(successGrammarNode)
                break
            if father.kind == "F":
                if father.repeat in (Repeat.PLUS, Repeat.STAR):
                    res.add(father)
                cur_node = father
            elif father.kind == "A":
                idx = father.children.index(cur_node)
                if idx == len(father.children) - 1:
                    if father.repeat in (Repeat.PLUS, Repeat.STAR):
                        res.add(father)
                    cur_node = father
                else:
                    res.add(father.children[idx + 1])
                    break
            else:
                assert False
        return res

    def gen_epsilon_set(self):
        to_visit = [self.rootNode]
        all_node = set()

        while to_visit:
            cur = to_visit.pop()
            all_node.add(cur)
            if cur.kind == "F":
                for child in cur.children:
                    cur.epsilonSet.add(child)
            elif cur.kind == "A":
                cur.epsilonSet.add(cur.children[0])
                if cur.is_optional():
                    for n in self.next_in_tree(cur):
                        cur.epsilonSet.add(n)
                for child in cur.children:
                    if child.is_optional():
                        for n in self.next_in_tree(child):
                            child.epsilonSet.add(n)
            elif cur.kind == "a":
                pass
            else:
                assert False

            if not cur.is_grammar_terminator():
                for child in cur.children:
                    to_visit.append(child)

        collected = set([successGrammarNode])
        for cur in all_node:
            if cur not in collected:
                to_visit.append(cur)
            while to_visit:
                n = to_visit.pop()
                if not n.epsilonSet:
                    collected.add(n)
                    continue

                all_children_collected = all(c in collected for c in n.epsilonSet)
                if all_children_collected:
                    new_eps = set(n.epsilonSet)
                    for c in list(n.epsilonSet):
                        new_eps.update(c.epsilonSet)
                    n.epsilonSet = new_eps
                    collected.add(n)
                else:
                    to_visit.append(n)
                    for c in n.epsilonSet:
                        if c not in collected:
                            to_visit.append(c)

        for n in all_node:
            to_exclude = {c for c in n.epsilonSet if c.kind in ("A", "F")}
            n.epsilonSet -= to_exclude

    def gen_next_set(self):
        to_visit = []
        if not self.rootNode.is_grammar_terminator():
            to_visit.extend(self.rootNode.children)

        while to_visit:
            cur = to_visit.pop()
            if not cur.is_grammar_terminator():
                to_visit.extend(cur.children)
                continue

            next_nodes = self.next_in_tree(cur)
            if cur.repeat in (Repeat.PLUS, Repeat.STAR):
                next_nodes.add(cur)

            for nxt in next_nodes:
                for eps in nxt.epsilonSet:
                    cur.nextSet.add(eps)
                if nxt.kind in ("A", "F"):
                    continue
                elif nxt.kind in ("a", "s"):
                    cur.nextSet.add(nxt)
                else:
                    assert False


grammarSet = {}
firstSet = {}


def lex_grammar():
    grammar_path = os.path.join(os.path.dirname(__file__), "Grammar")
    with open(grammar_path, encoding="utf-8") as f:
        lines = f.read().splitlines()

    line_idx = 0
    while line_idx < len(lines):
        line = lines[line_idx]
        if not line or line.startswith("#"):
            line_idx += 1
            continue
        colon_idx = line.find(":")
        if colon_idx == -1:
            raise ValueError("expect colon but found none")

        name = line[:colon_idx].strip()
        num_par = 0
        num_bra = 0
        start_col_idx = colon_idx + 1
        col_idx = start_col_idx
        grammar_string = ""

        while True:
            while col_idx < len(line):
                c = line[col_idx]
                if c == "(":
                    num_par += 1
                elif c == ")":
                    num_par -= 1
                elif c == "[":
                    num_bra += 1
                elif c == "]":
                    num_bra -= 1
                col_idx += 1

            grammar_string += line[start_col_idx:col_idx]
            if num_par == 0 and num_bra == 0:
                break
            else:
                line_idx += 1
                line = lines[line_idx]
                start_col_idx = 0
                while start_col_idx < len(line) and line[start_col_idx] == " ":
                    start_col_idx += 1
                start_col_idx = max(start_col_idx - 1, 0)
                col_idx = start_col_idx

        line_idx += 1
        grammar = Grammar(name, grammar_string)
        grammarSet[strTokenMap[name]] = grammar


def gen_first_set(grammar: Grammar):
    if grammar.rootNode.kind == "a":
        root_token = grammar.rootNode.token
        if root_token.is_terminator():
            grammar.firstSet.add(root_token)
        else:
            g = grammarSet[root_token]
            if not g.firstSet:
                gen_first_set(g)
            grammar.firstSet.update(g.firstSet)
        return

    for first_node in grammar.rootNode.epsilonSet:
        if first_node.token.is_non_terminator():
            first_grammar = grammarSet[first_node.token]
            if not first_grammar.firstSet:
                gen_first_set(first_grammar)
            grammar.firstSet.update(first_grammar.firstSet)
        else:
            grammar.firstSet.add(first_node.token)


def gen_all_first_sets():
    for grammar in grammarSet.values():
        if not grammar.firstSet:
            gen_first_set(grammar)


def generate_python_code():
    lex_grammar()
    gen_all_first_sets()

    # We will generate python code that builds this exact graph.
    # We can assign a global ID to every node across all grammars to link them easily.

    global_nodes = []
    global_id = 0
    node_to_global = {}

    # Collect all nodes
    for grammar in grammarSet.values():
        to_visit = [grammar.rootNode]
        while to_visit:
            n = to_visit.pop()
            if n not in node_to_global:
                node_to_global[n] = global_id
                global_nodes.append(n)
                global_id += 1
                if not n.is_grammar_terminator():
                    to_visit.extend(n.children)

    # Also add successGrammarNode
    node_to_global[successGrammarNode] = global_id
    global_nodes.append(successGrammarNode)

    from jinja2 import Environment, FileSystemLoader

    env = Environment(loader=FileSystemLoader(os.path.dirname(__file__)))
    template = env.get_template("templates/grammar_data.py.j2")

    grammars_info = []
    for token, g in grammarSet.items():
        grammars_info.append(
            {
                "token": token.name,
                "root_node_idx": node_to_global[g.rootNode],
                "first_set": [t.name for t in g.firstSet],
            }
        )

    nodes_info = []
    for n in global_nodes:
        nodes_info.append(
            {
                "idx": node_to_global[n],
                "id": n.id,
                "kind": n.kind,
                "repeat": n.repeat,
                "token": n.token.name if n.token is not None else "None",
                "father_idx": node_to_global[n.father] if n.father else "None",
                "children_idxs": [node_to_global[c] for c in n.children],
                "epsilon_set_idxs": [node_to_global[e] for e in n.epsilonSet],
                "next_set_idxs": [node_to_global[nxt] for nxt in n.nextSet],
            }
        )

    output = template.render(grammars=grammars_info, nodes=nodes_info)

    out_path = os.path.join(os.path.dirname(__file__), "src", "nparser_py", "grammar_data.py")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(output)
    print(f"Generated {out_path}")


if __name__ == "__main__":
    generate_python_code()
