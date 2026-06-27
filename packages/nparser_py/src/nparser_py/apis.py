from .lexer_types import Lexer, Mode
from .parser import ParseNode, parse, parse_with_state


class ParseErrorcode:
    E_OK = 0
    E_EOF = 1


def tokenize_and_cst_one(input_str: str, lexer: Lexer) -> tuple[bool, ParseNode | None]:
    try:
        root_cst = parse_with_state(input_str, lexer, Mode.Single)
        if root_cst is None:
            return False, None
        return root_cst.finished(), root_cst
    except SyntaxError as e:
        raise e


def run_parser_from_string(input_str: str, file_name: str, mode: Mode = Mode.File) -> ParseNode | None:
    """
    Returns the CST (ParseNode) for the given input string.
    In the future, this would be passed to the AST builder.
    """
    return parse(input_str, file_name, mode)
