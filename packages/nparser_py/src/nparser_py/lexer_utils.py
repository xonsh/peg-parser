import string


def parse_name(s: str, idx: int) -> tuple[bool, str, int, str]:
    start = idx
    if idx < len(s) and (s[idx].isalpha() or s[idx] == "_"):
        idx += 1
        while idx < len(s) and (s[idx].isalnum() or s[idx] == "_"):
            idx += 1
        return True, s[start:idx], idx, ""
    return False, "", idx, "Invalid identifier"


_DIGITS = set(string.digits)
_HEX_DIGITS = set(string.hexdigits)
_OCT_DIGITS = set("01234567")
_BIN_DIGITS = set("01")


def _is_digit_of_base(c: str, base: int) -> bool:
    if base == 16:
        return c in _HEX_DIGITS
    if base == 10:
        return c in _DIGITS
    if base == 8:
        return c in _OCT_DIGITS
    if base == 2:
        return c in _BIN_DIGITS
    return False


def _verify_end_of_number(c: str, kind: str) -> tuple[bool, str]:
    if c.isalpha() or c == "_":
        return False, f"invalid {kind} literal"
    return True, ""


def parse_number(s: str, idx: int) -> tuple[bool, str, int, str]:
    start = idx
    msg = ""

    def cur_or(else_do=None):
        if idx < len(s):
            return s[idx]
        return else_do

    def eat_digits():
        nonlocal idx
        while idx < len(s) and (s[idx] in _DIGITS or s[idx] == "_"):
            idx += 1

    c = cur_or()
    if c == "0":
        idx += 1
        c = cur_or(True)

        def handle_digit(base: int, kind: str) -> tuple[bool, bool, str]:
            nonlocal idx
            idx += 1
            cur_c = cur_or()
            while True:
                if cur_c == "_":
                    idx += 1
                    cur_c = cur_or()

                if cur_c is None or (isinstance(cur_c, str) and not _is_digit_of_base(cur_c, base)):
                    return False, False, f"invalid {kind} literal"

                while True:
                    idx += 1
                    cur_c = cur_or()
                    if cur_c is None:
                        break
                    if not _is_digit_of_base(cur_c, base):
                        if cur_c != "_":
                            break
                        else:
                            return False, False, f"invalid {kind} literal"

                if cur_c != "_":
                    break

            if isinstance(cur_c, str):
                ok, err = _verify_end_of_number(cur_c, kind)
                if not ok:
                    return False, False, err
            return True, True, ""

        if c in ("x", "X"):
            success, res, err = handle_digit(16, "hexdecimal")
            if not success:
                return res, s[start:idx], idx, err
            return success, s[start:idx], idx, err
        elif c in ("o", "O"):
            success, res, err = handle_digit(8, "octal")
            if not success:
                return res, s[start:idx], idx, err
            return success, s[start:idx], idx, err
        elif c in ("b", "B"):
            success, res, err = handle_digit(2, "binary")
            if not success:
                return res, s[start:idx], idx, err
            return success, s[start:idx], idx, err
        else:
            idx -= 1
            eat_digits()
    else:
        eat_digits()

    c = cur_or()
    if c in (".", "e", "E"):
        idx += 1
    elif c in ("j", "J"):
        idx += 1
        return True, s[start:idx], idx, ""
    else:
        return True, s[start:idx], idx, ""

    eat_digits()

    c = cur_or()
    if c in ("e", "E"):
        idx += 1
    elif c in ("j", "J"):
        idx += 1
        return True, s[start:idx], idx, ""
    elif isinstance(c, str) and (c.isalpha() or c == "_"):
        return False, s[start:idx], idx, ""
    else:
        return True, s[start:idx], idx, ""

    c = cur_or()
    if c in ("+", "-"):
        idx += 1

    eat_digits()

    c = cur_or()
    if c in ("j", "J"):
        idx += 1
        return True, s[start:idx], idx, ""
    elif isinstance(c, str) and (c.isalpha() or c == "_"):
        return False, s[start:idx], idx, ""
    else:
        return True, s[start:idx], idx, ""
