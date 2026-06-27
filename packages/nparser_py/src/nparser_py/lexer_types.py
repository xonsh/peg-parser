from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum, auto

from .token_type import Token


class Mode(Enum):
    Single = "single"
    File = "exec"
    Eval = "eval"


class TokenizerModeKind(Enum):
    TOK_REGULAR_MODE = auto()
    TOK_FSTRING_MODE = auto()


class StringKind(Enum):
    FSTRING = auto()
    TSTRING = auto()


@dataclass
class TokenizerMode:
    kind: TokenizerModeKind
    quote: str = ""
    quote_size: int = 0
    raw: bool = False

    curly_bracket_depth: int = 0
    curly_bracket_expr_start_depth: int = -1

    start: int = 0
    multi_line_start: int = 0
    first_line: int = 0

    start_offset: int = -1
    multi_line_start_offset: int = -1

    last_expr_size: int = 0
    last_expr_end: int = -1

    in_debug: bool = False
    string_kind: StringKind | None = None

    def enter_fstring_expr(self):
        self.curly_bracket_expr_start_depth = 0

    def inside_fstring_expr(self) -> bool:
        return self.curly_bracket_expr_start_depth >= 0

    def inside_fstring_expr_at_top(self) -> bool:
        return (self.curly_bracket_depth - self.curly_bracket_expr_start_depth) == 1

    def within_fstring_expr(self) -> bool:
        return (self.curly_bracket_depth - self.curly_bracket_expr_start_depth) == 0


@dataclass
class TripleStr:
    within: bool = False
    val: str = ""
    quote: str = ""
    token_kind: Token | None = None
    raw: bool = False
    escape: Callable[[str], str] | None = None
    start_line_no: int = 0
    start_col_no: int = 0


@dataclass
class TokenNode:
    token: Token
    line_no: int = 0
    col_no: int = 0
    content: str = ""

    def get_info(self) -> tuple[int, int]:
        if self.token.is_terminator():
            return (self.line_no, self.col_no)
        else:
            return (0, 0)

    def __str__(self) -> str:
        # Assuming contentTokenSet is imported from token_type or checked dynamically
        from .token_type import contentTokenSet

        if self.token in contentTokenSet:
            return f"<{self.token.name}> {self.content}"
        else:
            return f"<{self.token.name}>"

    def __repr__(self) -> str:
        return str(self)


class Lexer:
    def __init__(self, file_name: str = "<unknown>"):
        self.indent_stack: list[int] = [0]
        self.line_no: int = 1
        self.token_nodes: list[TokenNode] = []
        self.file_name: str = file_name
        self.met_cont_char: bool = False
        self.paren_level: int = 0
        self.triple_str: TripleStr = TripleStr()
        self.tok_mode_stack: list[TokenizerMode] = []

    def get_mode(self) -> TokenizerMode:
        return self.tok_mode_stack[-1]

    def pop_mode(self) -> TokenizerMode:
        return self.tok_mode_stack.pop()

    def as_next_mode(self, m: TokenizerMode):
        self.tok_mode_stack.append(m)

    def inside_fstring(self) -> bool:
        return len(self.tok_mode_stack) > 0

    def cont(self) -> bool:
        return self.met_cont_char or self.triple_str.within or self.paren_level > 0


def parse_mode_enum(s: str) -> Mode | None:
    try:
        return Mode(s)
    except ValueError:
        return None
