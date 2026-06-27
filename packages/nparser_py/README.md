# parser-py

This is the Python translation of the Nim parser from [`npython/Parser`](https://github.com/nimpylib/npython/).

## Prerequisites

This project is managed with [uv](https://github.com/astral-sh/uv). Please ensure you have `uv` installed.

## Generating Parser Code

The parser relies on statically generated code from the grammar definitions. Before running the parser or tests, you must generate the `Token` enum and the grammar graph:

1. **Generate Token Definitions**

   ```bash
   uv run codegen.py
   ```

   This reads the Python grammar definitions and creates `src/parser_py/token_type.py`.

2. **Generate Grammar Data**
   ```bash
   uv run grammar_compiler.py
   ```
   This compiles the grammar logic into an executable NFA structure stored in `src/parser_py/grammar_data.py`.

_(Note: These are usually already generated in the source tree, but you must re-run these commands if the source grammar files are modified.)_

## Running Tests

To run the automated tests using `pytest`:

```bash
uv run pytest
```

## Using the Parser API

You can use the high-level API exposed in `apis.py` to parse python code:

```python
from parser_py.apis import run_parser_from_string
from parser_py.lexer_types import Mode

code = "a = 1 + 2\n"
cst = run_parser_from_string(code, "example.py", Mode.File)

if cst.finished():
    print("Successfully parsed!")
    print(cst)
```
