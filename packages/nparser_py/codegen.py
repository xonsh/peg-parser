import keyword
import os

from jinja2 import Environment, FileSystemLoader

BASIC_TOKENS = [
    ("ENDMARKER", "Endmarker"),
    ("NAME", "Name"),
    ("NUMBER", "Number"),
    ("BYTES", "Bytes"),
    ("STRING", "String"),
    ("FSTRING_START", "FStringStart"),
    ("FSTRING_MIDDLE", "FStringMiddle"),
    ("FSTRING_END", "FStringEnd"),
    ("TSTRING_START", "TStringStart"),
    ("TSTRING_MIDDLE", "TStringMiddle"),
    ("TSTRING_END", "TStringEnd"),
    ("NEWLINE", "Newline"),
    ("INDENT", "Indent"),
    ("DEDENT", "Dedent"),
    ("(", "Lpar"),
    (")", "Rpar"),
    ("[", "Lsqb"),
    ("]", "Rsqb"),
    (":", "Colon"),
    (",", "Comma"),
    (";", "Semi"),
    ("+", "Plus"),
    ("-", "Minus"),
    ("*", "Star"),
    ("/", "Slash"),
    ("|", "Vbar"),
    ("&", "Amper"),
    ("<", "Less"),
    (">", "Greater"),
    ("=", "Equal"),
    (".", "Dot"),
    ("%", "Percent"),
    ("{", "Lbrace"),
    ("}", "Rbrace"),
    ("==", "Eqequal"),
    ("!=", "Notequal"),
    ("<=", "Lessequal"),
    (">=", "Greaterequal"),
    (":=", "Colonequal"),
    ("!", "Exclamation"),
    ("~", "Tilde"),
    ("^", "Circumflex"),
    ("<<", "Leftshift"),
    (">>", "Rightshift"),
    ("**", "Doublestar"),
    ("+=", "Plusequal"),
    ("-=", "Minequal"),
    ("*=", "Starequal"),
    ("/=", "Slashequal"),
    ("%=", "Percentequal"),
    ("&=", "Amperequal"),
    ("|=", "Vbarequal"),
    ("^=", "Circumflexequal"),
    ("<<=", "Leftshiftequal"),
    (">>=", "Rightshiftequal"),
    ("**=", "Doublestarequal"),
    ("//", "Doubleslash"),
    ("//=", "Doubleslashequal"),
    ("@", "At"),
    ("@=", "Atequal"),
    ("->", "Rarrow"),
    ("...", "Ellipsis"),
    ("<>", "PEP401"),
]


def generate():
    grammar_path = os.path.join(os.path.dirname(__file__), "Grammar")
    with open(grammar_path, encoding="utf-8") as f:
        text = f.read()

    grammar_token_list = []
    for line in text.splitlines():
        if not line:
            continue
        if "a" <= line[0] <= "z":
            token_str = line.split(":")[0]
            grammar_token_list.append(token_str)

    reserve_name_set = set()
    idx = 0
    while idx < len(text):
        if text[idx] == "'":
            idx += 1
            end = text.find("'", idx)
            if end != -1:
                reserve_name_set.add(text[idx:end])
                idx = end + 1
            else:
                break
        elif text[idx] == "#":
            end = text.find("\n", idx)
            if end != -1:
                idx = end + 1
            else:
                break
        else:
            idx += 1

    basic_token_strs = {t[0] for t in BASIC_TOKENS}
    reserve_name_set = {r for r in reserve_name_set if r not in basic_token_strs}
    reserve_names_sorted = sorted(list(reserve_name_set))

    enum_fields = []
    enum_fields.append(("NULLTOKEN", 0, "NULLTOKEN"))

    value = 1
    for t in BASIC_TOKENS:
        enum_fields.append((t[1], value, t[0]))
        value += 1

    for r in reserve_names_sorted:
        # Avoid python keywords
        name = f"KW_{r}" if keyword.iskeyword(r) else r
        enum_fields.append((name, value, r))
        value += 1

    enum_fields.append(("boundary", value, "boundary"))
    value += 1

    for g in grammar_token_list:
        enum_fields.append((g, value, g))
        value += 1

    content_tokens = ["Name", "Number", "String", "Bytes", "TStringMiddle", "FStringMiddle"]

    env = Environment(loader=FileSystemLoader(os.path.dirname(__file__)))
    template = env.get_template("templates/token_type.py.j2")

    output = template.render(
        enum_fields=enum_fields,
        content_tokens=content_tokens,
    )

    out_path = os.path.join(os.path.dirname(__file__), "src", "nparser_py", "token_type.py")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(output)
    print(f"Generated {out_path}")


if __name__ == "__main__":
    generate()
