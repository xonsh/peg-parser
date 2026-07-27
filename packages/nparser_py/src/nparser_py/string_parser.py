from typing import Any


def decode_unicode_with_escapes(lexer: Any, s: str) -> str:
    # Use python's built-in unicode_escape codec
    # Note: invalid escapes (e.g., '\z') in python >= 3.12 issue a SyntaxWarning.
    # In a full translation we could catch these, but for now we just use the built-in decoder.
    try:
        return s.encode("utf-8").decode("unicode_escape")
    except Exception as e:  # noqa: BLE001
        # For full emulation we might want to raise SyntaxError
        raise SyntaxError(f"invalid escape sequence: {e}")  # noqa: B904


def decode_bytes_with_escapes(lexer: Any, s: str) -> str:
    # bytes escapes
    try:
        # String parser for bytes should probably return a string of raw bytes?
        # Nim returned a string. We'll decode using string_escape if py2 or unicode_escape.
        # 'unicode_escape' works for bytes-like content as well for \xNN escapes.
        return s.encode("utf-8").decode("unicode_escape")
    except Exception as e:  # noqa: BLE001
        raise SyntaxError(f"invalid escape sequence: {e}")  # noqa: B904
