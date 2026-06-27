from parser_py.apis import run_parser_from_string
from parser_py.lexer_types import Mode


def test_basic_assignment():
    code = "a = 1 + 2\n"
    cst = run_parser_from_string(code, "test.py", Mode.File)
    assert cst is not None
    assert cst.finished()


def test_function_def():
    code = """def foo(a, b):
    return a + b
"""
    cst = run_parser_from_string(code, "test.py", Mode.File)
    assert cst is not None
    assert cst.finished()


def test_fstring():
    code = 'a = f"hello {name}!"\n'
    cst = run_parser_from_string(code, "test.py", Mode.File)
    assert cst is not None
    assert cst.finished()
