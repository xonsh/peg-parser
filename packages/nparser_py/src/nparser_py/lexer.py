from collections.abc import Callable

from .lexer_types import Lexer, Mode, StringKind, TokenizerMode, TokenizerModeKind, TokenNode
from .lexer_utils import parse_name, parse_number
from .string_parser import decode_bytes_with_escapes, decode_unicode_with_escapes
from .token_type import Token

B_PREFIX = {"b", "B"}
R_PREFIX = {"r", "R"}
F_PREFIX = {"f", "F"}
T_PREFIX = {"t", "T"}
STR_LIT_PREFIX = B_PREFIX | R_PREFIX | F_PREFIX | T_PREFIX | {"u", "U"}
STR_LIT_QUOTE = {'"', "'"}


class Source:
    def __init__(self):
        self.lines: list[str] = []


sourceFiles: dict[str, Source] = {}


def add_source(file_path: str, content: str):
    if file_path not in sourceFiles:
        sourceFiles[file_path] = Source()
    sourceFiles[file_path].lines.extend(content.split("\n"))


def new_token_node(token: Token, line_no: int = -1, col_no: int = -1, content: str = "") -> TokenNode:
    from .token_type import contentTokenSet

    # If the token is a Name and it happens to be a reserved keyword,
    # the token is changed from Token.Name to that specific keyword Token.
    if token == Token.Name:
        # Check if it's a keyword. In our token_type, KW_name corresponds to keywords
        try_kw = "KW_" + content
        if hasattr(Token, try_kw):
            token = getattr(Token, try_kw)
        elif hasattr(Token, content) and getattr(Token, content) not in (
            Token.Name,
            Token.Number,
            Token.String,
            Token.Bytes,
        ):
            # Check for other grammar tokens that are identifiers? Actually keywords are just the reserve names.
            # wait, strTokenMap maps "def" to Token.KW_def
            from .token_type import strTokenMap

            if content in strTokenMap:
                mapped = strTokenMap[content]
                # In Nim, only reserveNameSet is checked, which are the strings in grammar quotes.
                # So they match strTokenMap for those strings.
                if mapped.is_terminator():
                    token = mapped

    node = TokenNode(token=token)
    if token in contentTokenSet:
        node.content = content

    if token.is_terminator():
        node.line_no = line_no
        node.col_no = col_no
    return node


def clear_tokens(lexer: Lexer):
    lexer.token_nodes.clear()


def clear_indent(lexer: Lexer):
    lexer.indent_stack = [0]


def add_token_node(lexer: Lexer, node: TokenNode):
    lexer.token_nodes.append(node)


def add_token(lexer: Lexer, token: Token, col_no: int):
    add_token_node(lexer, new_token_node(token, lexer.line_no, col_no))


def dedent_all(lexer: Lexer):
    while len(lexer.indent_stack) > 1:
        lexer.indent_stack.pop()
        add_token(lexer, Token.Dedent, lexer.indent_stack[-1])


def eat_triple_quote(line: str, idx: int, pairing_char: str) -> tuple[bool, int]:
    if (
        idx + 2 < len(line)
        and line[idx] == pairing_char
        and line[idx + 1] == pairing_char
        and line[idx + 2] == pairing_char
    ):
        return True, idx + 3
    return False, idx


def raise_syntax_error(msg: str, lexer: Lexer, idx: int):
    raise SyntaxError(f"{msg} at {lexer.file_name}:{lexer.line_no}:{idx}")


def feed_triple_str_content(lexer: Lexer, line: str, idx: int, mode: Mode) -> tuple[TokenNode | None, int]:
    # feed content to lexer.triple_str.val
    start = idx
    quote = lexer.triple_str.quote
    last = line.find(quote, idx)
    if last == -1:
        last = len(line)

    def push_till(i: int):
        prc = lexer.triple_str.escape
        is_fstring_like = prc is None
        if is_fstring_like:
            lexer.triple_str.val += line[start:i]
        else:
            lexer.triple_str.val += prc(lexer, line[start:i])

    if last != len(line):
        ok, new_idx = eat_triple_quote(line, last, quote)
        if ok:
            push_till(last)
            idx = new_idx
            prc = lexer.triple_str.escape
            is_fstring_like = prc is None

            if is_fstring_like:
                from .lexer_types import TokenizerMode

                strkind = (
                    StringKind.FSTRING
                    if lexer.triple_str.token_kind == Token.FStringStart
                    else StringKind.TSTRING
                )
                tok_mode = TokenizerMode(
                    kind=TokenizerModeKind.TOK_FSTRING_MODE,
                    quote=quote,
                    quote_size=3,
                    raw=lexer.triple_str.raw,
                    string_kind=strkind,
                )
                tok_mode.start = lexer.triple_str.start_line_no
                tok_mode.multi_line_start = lexer.triple_str.start_line_no
                tok_mode.start_offset = lexer.triple_str.start_col_no
                tok_mode.multi_line_start_offset = lexer.triple_str.start_col_no

                for _ in range(3):
                    lexer.triple_str.val += quote

                i = 0
                res, _ = lex_fstring(lexer, lexer.triple_str.val, i, mode, tok_mode)
            else:
                res = new_token_node(
                    lexer.triple_str.token_kind,
                    lexer.triple_str.start_line_no,
                    lexer.triple_str.start_col_no,
                    lexer.triple_str.val,
                )

            lexer.triple_str.within = False
            lexer.triple_str.val = ""
            return res, idx

    # still within triple string
    if last > 0 and line[last - 1] == "\\":
        push_till(last - 1)
        idx = last
        return None, idx

    push_till(len(line))
    idx = len(line)
    lexer.triple_str.val += "\n"
    return None, idx


def eat_start_triple_quote(
    lexer: Lexer, line: str, idx: int, pairing_char: str, tok: Token, raw: bool, prc: Callable
) -> tuple[bool, int]:
    ok, new_idx = eat_triple_quote(line, idx, pairing_char)
    if ok:
        lexer.triple_str.raw = raw
        lexer.triple_str.escape = prc
        lexer.triple_str.token_kind = tok
        lexer.triple_str.quote = pairing_char
        lexer.triple_str.within = True
        lexer.triple_str.start_line_no = lexer.line_no
        lexer.triple_str.start_col_no = idx
    return ok, new_idx


def lex_fstring_middle_or_middle_and_expr(
    lexer: Lexer, line: str, idx: int, mode: Mode, tok_mode: TokenizerMode
) -> tuple[TokenNode | None, int]:
    s = ""
    L = len(line)
    while idx < L:
        c = line[idx]
        if c == "{":
            if idx + 1 < L and line[idx + 1] == "{":
                s += "{"
                idx += 2
                continue
            else:
                lexer.paren_level += 1
                new_mode = TokenizerMode(
                    kind=TokenizerModeKind.TOK_FSTRING_MODE,
                    quote=tok_mode.quote,
                    quote_size=tok_mode.quote_size,
                    raw=tok_mode.raw,
                    string_kind=tok_mode.string_kind,
                )
                new_mode.enter_fstring_expr()
                idx += 1
                new_mode.start_offset = idx
                lexer.as_next_mode(new_mode)

                content = s if tok_mode.raw else decode_unicode_with_escapes(lexer, s)
                add_token_node(lexer, new_token_node(Token.FStringMiddle, lexer.line_no, idx, content))
                add_token_node(lexer, new_token_node(Token.Lbrace, lexer.line_no, idx))
                return lex_fstring_in_expr(lexer, line, idx, mode, lexer.get_mode())
        elif c == "}":
            if idx + 1 < L and line[idx + 1] == "}":
                s += "}"
                idx += 2
                continue
            else:
                if lexer.paren_level <= 0:
                    raise_syntax_error("unmatched closing bracket", lexer, idx)
                lexer.paren_level -= 1

                if lexer.get_mode().curly_bracket_expr_start_depth == 0:
                    lexer.get_mode().curly_bracket_expr_start_depth -= 1
                    idx += 1
                    content = s if tok_mode.raw else decode_unicode_with_escapes(lexer, s)
                    add_token_node(lexer, new_token_node(Token.FStringMiddle, lexer.line_no, idx, content))
                    return new_token_node(Token.Rbrace, lexer.line_no, idx), idx
                else:
                    raise_syntax_error("single '}' is not allowed", lexer, idx)
        elif c in ("'", '"'):
            if tok_mode.quote != c:
                s += c
            else:
                if not tok_mode.raw:
                    if idx > 0 and line[idx - 1] == "\\":
                        # In nim: s[^1] = c. In python string is immutable so s = s[:-1] + c
                        s = s[:-1] + c
                        idx += 1
                        continue
                if tok_mode.quote_size == 1:
                    idx += 1
                else:
                    ok, new_idx = eat_triple_quote(line, idx, c)
                    if not ok:
                        raise_syntax_error("unterminated triple-quoted literal", lexer, idx)
                    idx = new_idx

                content = s if tok_mode.raw else decode_unicode_with_escapes(lexer, s)
                add_token_node(lexer, new_token_node(Token.FStringMiddle, lexer.line_no, idx, content))
                ret_token = (
                    Token.FStringEnd if tok_mode.string_kind == StringKind.FSTRING else Token.TStringEnd
                )
                return new_token_node(ret_token, lexer.line_no, idx), idx
        else:
            s += c
        idx += 1

    content = s if tok_mode.raw else decode_unicode_with_escapes(lexer, s)
    return new_token_node(Token.FStringMiddle, lexer.line_no, idx, content), idx


def lex_fstring_in_expr(
    lexer: Lexer, line: str, idx: int, mode: Mode, tok_mode: TokenizerMode
) -> tuple[TokenNode | None, int]:
    paren = 0
    bracket = 0
    braceCnt = 0

    while idx < len(line):
        ntok, idx = get_next_token_impl(lexer, line, idx, mode, True)
        if ntok is None:
            break

        t = ntok.token
        if t == Token.Lpar:
            paren += 1
        elif t == Token.Rpar:
            paren -= 1
        elif t == Token.Lsqb:
            bracket += 1
        elif t == Token.Rsqb:
            bracket -= 1
        elif t == Token.Lbrace:
            braceCnt += 1
        elif t == Token.Rbrace:
            if braceCnt == 0:
                lexer.get_mode().curly_bracket_depth += braceCnt
                lexer.pop_mode()
                return ntok, idx
            braceCnt -= 1
        elif t == Token.Colon:
            if paren == 0 and bracket == 0 and braceCnt == 0:
                add_token_node(lexer, ntok)
                return lex_fstring_middle_or_middle_and_expr(lexer, line, idx, mode, tok_mode)
        elif t == getattr(Token, "KW_lambda", None):
            if paren == 0 and bracket == 0 and braceCnt == 0:
                raise_syntax_error("lambda expressions are not allowed without parentheses", lexer, idx)

        add_token_node(lexer, ntok)

    lexer.paren_level += paren + bracket + braceCnt
    return None, idx


def lex_fstring(
    lexer: Lexer, line: str, idx: int, mode: Mode, tok_mode: TokenizerMode
) -> tuple[TokenNode | None, int]:
    start_tok = Token.FStringStart if tok_mode.string_kind == StringKind.FSTRING else Token.TStringStart
    add_token_node(lexer, new_token_node(start_tok, lexer.line_no, idx))

    while idx < len(line):
        res, idx = lex_fstring_middle_or_middle_and_expr(lexer, line, idx, mode, tok_mode)
        if res is None:
            return None, idx
        if res.token in (Token.FStringEnd, Token.TStringEnd):
            return res, idx
        add_token_node(lexer, res)

    if not lexer.cont():
        raise_syntax_error("unterminated literal", lexer, idx)
    return None, idx


def get_next_token_impl(
    lexer: Lexer, line: str, idx: int, mode: Mode, fstring_mode: bool
) -> tuple[TokenNode | None, int]:
    while True:
        if idx >= len(line):
            return None, idx

        c = line[idx]
        if c.isspace() and c != "\n":
            idx += 1
            continue
        if c == "#":
            idx = len(line)
            return None, idx

        if (c.isalpha() or c == "_") and c not in STR_LIT_PREFIX:
            ok, content, idx, msg = parse_name(line, idx)
            if not ok:
                raise_syntax_error(msg, lexer, idx)
            return new_token_node(Token.Name, lexer.line_no, idx, content), idx

        if c in STR_LIT_PREFIX:
            quote = line[idx + 1] if idx + 1 < len(line) else None
            if quote in STR_LIT_QUOTE:
                idx += 1
                is_raw = c in R_PREFIX
                if c in B_PREFIX:
                    return handle_string(
                        lexer, line, idx, quote, Token.Bytes, is_raw=is_raw, decoder=decode_bytes_with_escapes
                    )
                elif c in F_PREFIX:
                    return handle_fstring(lexer, line, idx, quote, StringKind.FSTRING, is_raw)
                else:
                    return handle_string(
                        lexer,
                        line,
                        idx,
                        quote,
                        Token.String,
                        is_raw=is_raw,
                        decoder=decode_unicode_with_escapes,
                    )
            else:
                # check combos like br, rb, fr, rf
                if idx + 2 < len(line) and line[idx + 2] in STR_LIT_QUOTE:
                    c2 = line[idx + 1]
                    if (c in B_PREFIX and c2 in R_PREFIX) or (c in R_PREFIX and c2 in B_PREFIX):
                        idx += 2
                        return handle_string(
                            lexer,
                            line,
                            idx,
                            line[idx],
                            Token.Bytes,
                            is_raw=True,
                            decoder=decode_bytes_with_escapes,
                        )
                    elif (c in F_PREFIX and c2 in R_PREFIX) or (c in R_PREFIX and c2 in F_PREFIX):
                        idx += 2
                        return handle_fstring(lexer, line, idx, line[idx], StringKind.FSTRING, True)

                ok, content, idx, msg = parse_name(line, idx)
                if not ok:
                    raise_syntax_error(msg, lexer, idx)
                return new_token_node(Token.Name, lexer.line_no, idx, content), idx

        if c.isdigit():
            ok, content, idx, msg = parse_number(line, idx)
            if not ok:
                raise_syntax_error(msg, lexer, idx)
            return new_token_node(Token.Number, lexer.line_no, idx, content), idx

        if c in STR_LIT_QUOTE:
            if idx == len(line) - 1:
                raise_syntax_error("Invalid string syntax", lexer, idx)
            return handle_string(
                lexer, line, idx, c, Token.String, is_raw=False, decoder=decode_unicode_with_escapes
            )

        if c == "\n":
            node = new_token_node(Token.Newline, lexer.line_no, idx)
            idx += 1
            return node, idx

        if c == "(":
            lexer.paren_level += 1
            return simple_token(lexer, idx, Token.Lpar, 1)
        if c == ")":
            if lexer.paren_level > 0:
                lexer.paren_level -= 1
            return simple_token(lexer, idx, Token.Rpar, 1)
        if c == "[":
            lexer.paren_level += 1
            return simple_token(lexer, idx, Token.Lsqb, 1)
        if c == "]":
            if lexer.paren_level > 0:
                lexer.paren_level -= 1
            return simple_token(lexer, idx, Token.Rsqb, 1)
        if c == ":":
            return two_char_token(lexer, line, idx, "=", Token.Colonequal, Token.Colon)
        if c == ",":
            return simple_token(lexer, idx, Token.Comma, 1)
        if c == ";":
            return simple_token(lexer, idx, Token.Semi, 1)

        if c == "+":
            return two_char_token(lexer, line, idx, "=", Token.Plusequal, Token.Plus)
        if c == "-":
            if idx + 1 < len(line):
                if line[idx + 1] == "=":
                    return simple_token(lexer, idx, Token.Minequal, 2)
                if line[idx + 1] == ">":
                    return simple_token(lexer, idx, Token.Rarrow, 2)
            return simple_token(lexer, idx, Token.Minus, 1)
        if c == "*":
            if idx + 1 < len(line) and line[idx + 1] == "*":
                if idx + 2 < len(line) and line[idx + 2] == "=":
                    return simple_token(lexer, idx, Token.Doublestarequal, 3)
                return simple_token(lexer, idx, Token.Doublestar, 2)
            return two_char_token(lexer, line, idx, "=", Token.Starequal, Token.Star)
        if c == "/":
            if idx + 1 < len(line) and line[idx + 1] == "/":
                if idx + 2 < len(line) and line[idx + 2] == "=":
                    return simple_token(lexer, idx, Token.Doubleslashequal, 3)
                return simple_token(lexer, idx, Token.Doubleslash, 2)
            return two_char_token(lexer, line, idx, "=", Token.Slashequal, Token.Slash)
        if c == "|":
            return two_char_token(lexer, line, idx, "=", Token.Vbarequal, Token.Vbar)
        if c == "&":
            return two_char_token(lexer, line, idx, "=", Token.Amperequal, Token.Amper)
        if c == "<":
            if idx + 1 < len(line):
                if line[idx + 1] == "=":
                    return simple_token(lexer, idx, Token.Lessequal, 2)
                if line[idx + 1] == "<":
                    if idx + 2 < len(line) and line[idx + 2] == "=":
                        return simple_token(lexer, idx, Token.Leftshiftequal, 3)
                    return simple_token(lexer, idx, Token.Leftshift, 2)
                if line[idx + 1] == ">":
                    raise_syntax_error("<> in PEP401 not implemented", lexer, idx)
            return simple_token(lexer, idx, Token.Less, 1)
        if c == ">":
            if idx + 1 < len(line):
                if line[idx + 1] == "=":
                    return simple_token(lexer, idx, Token.Greaterequal, 2)
                if line[idx + 1] == ">":
                    if idx + 2 < len(line) and line[idx + 2] == "=":
                        return simple_token(lexer, idx, Token.Rightshiftequal, 3)
                    return simple_token(lexer, idx, Token.Rightshift, 2)
            return simple_token(lexer, idx, Token.Greater, 1)
        if c == "=":
            return two_char_token(lexer, line, idx, "=", Token.Eqequal, Token.Equal)
        if c == ".":
            if idx + 2 < len(line) and line[idx + 1] == "." and line[idx + 2] == ".":
                return simple_token(lexer, idx, Token.Ellipsis, 3)
            return simple_token(lexer, idx, Token.Dot, 1)
        if c == "%":
            return two_char_token(lexer, line, idx, "=", Token.Percentequal, Token.Percent)
        if c == "{":
            lexer.paren_level += 1
            return simple_token(lexer, idx, Token.Lbrace, 1)
        if c == "}":
            if lexer.paren_level > 0:
                lexer.paren_level -= 1
            return simple_token(lexer, idx, Token.Rbrace, 1)
        if c == "!":
            if idx + 1 < len(line) and line[idx + 1] == "=":
                return simple_token(lexer, idx, Token.Notequal, 2)
            if fstring_mode:
                return simple_token(lexer, idx, Token.Exclamation, 1)
            raise_syntax_error("Single ! not allowed", lexer, idx)
        if c == "~":
            return simple_token(lexer, idx, Token.Tilde, 1)
        if c == "^":
            return two_char_token(lexer, line, idx, "=", Token.Circumflexequal, Token.Circumflex)
        if c == "@":
            return two_char_token(lexer, line, idx, "=", Token.Atequal, Token.At)
        if c == "\\":
            if idx + 1 == len(line):
                lexer.met_cont_char = True
                return None, len(line)
            else:
                raise_syntax_error("unexpected character after line continuation character", lexer, idx)

        raise_syntax_error(f"Unknown character {c}", lexer, idx)


def simple_token(lexer: Lexer, idx: int, tok: Token, length: int) -> tuple[TokenNode, int]:
    return new_token_node(tok, lexer.line_no, idx), idx + length


def two_char_token(
    lexer: Lexer, line: str, idx: int, second: str, tok2: Token, tok1: Token
) -> tuple[TokenNode, int]:
    if idx + 1 < len(line) and line[idx + 1] == second:
        return new_token_node(tok2, lexer.line_no, idx), idx + 2
    return new_token_node(tok1, lexer.line_no, idx), idx + 1


def handle_string(
    lexer: Lexer, line: str, idx: int, pairing_char: str, tok: Token, is_raw: bool, decoder: Callable
) -> tuple[TokenNode, int]:
    ok, idx = eat_start_triple_quote(lexer, line, idx, pairing_char, tok, is_raw, None if is_raw else decoder)
    if ok:
        res, idx = feed_triple_str_content(lexer, line, idx, Mode.File)  # mode not strictly needed here
        return res, idx
    else:
        idx += 1  # skip start quote

    last = idx
    while True:
        last = line.find(pairing_char, last)
        if last == -1:
            raise_syntax_error("Invalid string syntax", lexer, idx)
        if not is_raw and line[last - 1] == "\\":
            # Check how many backslashes
            backslashes = 0
            curr = last - 1
            while curr >= idx and line[curr] == "\\":
                backslashes += 1
                curr -= 1
            if backslashes % 2 == 1:
                last += 1
                continue
        break

    s = line[idx:last]
    if not is_raw:
        s = decoder(lexer, s)

    res = new_token_node(tok, lexer.line_no, idx, s)
    return res, last + 1


def handle_fstring(
    lexer: Lexer, line: str, idx: int, quote: str, strkind: StringKind, traw: bool
) -> tuple[TokenNode | None, int]:
    start_tok = Token.FStringStart if strkind == StringKind.FSTRING else Token.TStringStart
    ok, new_idx = eat_start_triple_quote(lexer, line, idx, quote, start_tok, traw, None)
    if ok:
        idx = new_idx
        quote_size = 3
    else:
        idx += 1
        quote_size = 1

    tok_mode = TokenizerMode(
        kind=TokenizerModeKind.TOK_FSTRING_MODE,
        quote=quote,
        quote_size=quote_size,
        raw=traw,
        string_kind=strkind,
    )
    tok_mode.start_offset = idx
    tok_mode.multi_line_start_offset = idx
    tok_mode.first_line = lexer.line_no

    return lex_fstring(lexer, line, idx, Mode.File, tok_mode)


def get_next_token(lexer: Lexer, line: str, idx: int, mode: Mode) -> tuple[TokenNode | None, int]:
    if lexer.triple_str.within:
        return feed_triple_str_content(lexer, line, idx, mode)
    return get_next_token_impl(lexer, line, idx, mode, False)


def lex_one_line(lexer: Lexer, line: str, mode: Mode):
    if line.endswith("\r"):
        line = line[:-1]

    idx = 0
    indent_level = 0

    if lexer.cont():
        lexer.met_cont_char = False
    else:
        while idx < len(line):
            if line[idx] == " ":
                indent_level += 1
                idx += 1
            elif line[idx] == "\t":
                indent_level += 8
                idx += 1
            else:
                break

        if idx == len(line) or line[idx] == "#":
            return

        current_indent = lexer.indent_stack[-1]
        if indent_level > current_indent:
            lexer.indent_stack.append(indent_level)
            add_token(lexer, Token.Indent, idx)
        elif indent_level < current_indent:
            while lexer.indent_stack[-1] > indent_level:
                lexer.indent_stack.pop()
                add_token(lexer, Token.Dedent, idx)
            if lexer.indent_stack[-1] != indent_level:
                raise_syntax_error("Indentation error", lexer, idx)

    while idx < len(line):
        tok, idx = get_next_token(lexer, line, idx, mode)
        if tok is not None:
            add_token_node(lexer, tok)

    if not lexer.cont():
        add_token(lexer, Token.Newline, idx)


def lex_string(lexer: Lexer, input: str, mode: Mode = Mode.File):
    if mode == Mode.Single and len(input) == 0 and not lexer.triple_str.within:
        dedent_all(lexer)
        add_token(lexer, Token.Newline, 0)
        lexer.line_no += 1
        add_source(lexer.file_name, input)
        return

    lines = input.split("\n")
    for line in lines:
        lexer.line_no += 1
        add_source(lexer.file_name, line)
        lex_one_line(lexer, line, mode)

    if mode != Mode.Single and lexer.cont():
        raise SyntaxError(f"unexpected EOF at {lexer.file_name}:{lexer.line_no}")

    if mode == Mode.File:
        dedent_all(lexer)
        add_token(lexer, Token.Endmarker, 0)
    elif mode == Mode.Eval:
        add_token(lexer, Token.Endmarker, 0)
