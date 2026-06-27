from enum import IntEnum


class Token(IntEnum):
    NULLTOKEN = 0
    Endmarker = 1
    Name = 2
    Number = 3
    Bytes = 4
    String = 5
    FStringStart = 6
    FStringMiddle = 7
    FStringEnd = 8
    TStringStart = 9
    TStringMiddle = 10
    TStringEnd = 11
    Newline = 12
    Indent = 13
    Dedent = 14
    Lpar = 15
    Rpar = 16
    Lsqb = 17
    Rsqb = 18
    Colon = 19
    Comma = 20
    Semi = 21
    Plus = 22
    Minus = 23
    Star = 24
    Slash = 25
    Vbar = 26
    Amper = 27
    Less = 28
    Greater = 29
    Equal = 30
    Dot = 31
    Percent = 32
    Lbrace = 33
    Rbrace = 34
    Eqequal = 35
    Notequal = 36
    Lessequal = 37
    Greaterequal = 38
    Colonequal = 39
    Exclamation = 40
    Tilde = 41
    Circumflex = 42
    Leftshift = 43
    Rightshift = 44
    Doublestar = 45
    Plusequal = 46
    Minequal = 47
    Starequal = 48
    Slashequal = 49
    Percentequal = 50
    Amperequal = 51
    Vbarequal = 52
    Circumflexequal = 53
    Leftshiftequal = 54
    Rightshiftequal = 55
    Doublestarequal = 56
    Doubleslash = 57
    Doubleslashequal = 58
    At = 59
    Atequal = 60
    Rarrow = 61
    Ellipsis = 62
    PEP401 = 63
    KW_False = 64
    KW_None = 65
    KW_True = 66
    KW_and = 67
    KW_as = 68
    KW_assert = 69
    KW_async = 70
    KW_await = 71
    KW_break = 72
    KW_class = 73
    KW_continue = 74
    KW_def = 75
    KW_del = 76
    KW_elif = 77
    KW_else = 78
    KW_except = 79
    KW_finally = 80
    KW_for = 81
    KW_from = 82
    KW_global = 83
    KW_if = 84
    KW_import = 85
    KW_in = 86
    KW_is = 87
    KW_lambda = 88
    KW_nonlocal = 89
    KW_not = 90
    KW_or = 91
    KW_pass = 92
    KW_raise = 93
    KW_return = 94
    KW_try = 95
    KW_while = 96
    KW_with = 97
    KW_yield = 98
    boundary = 99
    single_input = 100
    file_input = 101
    eval_input = 102
    decorator = 103
    decorators = 104
    decorated = 105
    async_funcdef = 106
    funcdef = 107
    parameters = 108
    typedargslist = 109
    tfpdef = 110
    varargslist = 111
    vfpdef = 112
    stmt = 113
    simple_stmt = 114
    small_stmt = 115
    expr_stmt = 116
    annassign = 117
    testlist_star_expr = 118
    augassign = 119
    del_stmt = 120
    pass_stmt = 121
    flow_stmt = 122
    break_stmt = 123
    continue_stmt = 124
    return_stmt = 125
    yield_stmt = 126
    raise_stmt = 127
    import_stmt = 128
    import_name = 129
    import_from = 130
    import_as_name = 131
    dotted_as_name = 132
    import_as_names = 133
    dotted_as_names = 134
    dotted_name = 135
    global_stmt = 136
    nonlocal_stmt = 137
    assert_stmt = 138
    compound_stmt = 139
    async_stmt = 140
    if_stmt = 141
    while_stmt = 142
    for_stmt = 143
    try_stmt = 144
    with_stmt = 145
    with_item = 146
    except_clause = 147
    suite = 148
    test = 149
    innertest = 150
    test_nocond = 151
    lambdef = 152
    lambdef_nocond = 153
    or_test = 154
    and_test = 155
    not_test = 156
    comparison = 157
    comp_op = 158
    star_expr = 159
    expr = 160
    xor_expr = 161
    and_expr = 162
    shift_expr = 163
    arith_expr = 164
    term = 165
    factor = 166
    power = 167
    atom_expr = 168
    fstring_format_spec = 169
    fstring_replacement_field = 170
    fstring = 171
    tstring = 172
    atom = 173
    testlist_comp = 174
    trailer = 175
    subscriptlist = 176
    subscript = 177
    sliceop = 178
    exprlist = 179
    testlist = 180
    dictorsetmaker = 181
    classdef = 182
    arglist = 183
    argument = 184
    comp_iter = 185
    sync_comp_for = 186
    comp_for = 187
    comp_if = 188
    encoding_decl = 189
    yield_expr = 190
    yield_arg = 191

    def is_terminator(self) -> bool:
        return self < Token.boundary

    def is_non_terminator(self) -> bool:
        return Token.boundary < self

    def __str__(self) -> str:
        return _TOKEN_STRINGS.get(self, str(self.name))


_TOKEN_STRINGS = {
    Token.NULLTOKEN: "NULLTOKEN",
    Token.Endmarker: "ENDMARKER",
    Token.Name: "NAME",
    Token.Number: "NUMBER",
    Token.Bytes: "BYTES",
    Token.String: "STRING",
    Token.FStringStart: "FSTRING_START",
    Token.FStringMiddle: "FSTRING_MIDDLE",
    Token.FStringEnd: "FSTRING_END",
    Token.TStringStart: "TSTRING_START",
    Token.TStringMiddle: "TSTRING_MIDDLE",
    Token.TStringEnd: "TSTRING_END",
    Token.Newline: "NEWLINE",
    Token.Indent: "INDENT",
    Token.Dedent: "DEDENT",
    Token.Lpar: "(",
    Token.Rpar: ")",
    Token.Lsqb: "[",
    Token.Rsqb: "]",
    Token.Colon: ":",
    Token.Comma: ",",
    Token.Semi: ";",
    Token.Plus: "+",
    Token.Minus: "-",
    Token.Star: "*",
    Token.Slash: "/",
    Token.Vbar: "|",
    Token.Amper: "&",
    Token.Less: "<",
    Token.Greater: ">",
    Token.Equal: "=",
    Token.Dot: ".",
    Token.Percent: "%",
    Token.Lbrace: "{",
    Token.Rbrace: "}",
    Token.Eqequal: "==",
    Token.Notequal: "!=",
    Token.Lessequal: "<=",
    Token.Greaterequal: ">=",
    Token.Colonequal: ":=",
    Token.Exclamation: "!",
    Token.Tilde: "~",
    Token.Circumflex: "^",
    Token.Leftshift: "<<",
    Token.Rightshift: ">>",
    Token.Doublestar: "**",
    Token.Plusequal: "+=",
    Token.Minequal: "-=",
    Token.Starequal: "*=",
    Token.Slashequal: "/=",
    Token.Percentequal: "%=",
    Token.Amperequal: "&=",
    Token.Vbarequal: "|=",
    Token.Circumflexequal: "^=",
    Token.Leftshiftequal: "<<=",
    Token.Rightshiftequal: ">>=",
    Token.Doublestarequal: "**=",
    Token.Doubleslash: "//",
    Token.Doubleslashequal: "//=",
    Token.At: "@",
    Token.Atequal: "@=",
    Token.Rarrow: "->",
    Token.Ellipsis: "...",
    Token.PEP401: "<>",
    Token.KW_False: "False",
    Token.KW_None: "None",
    Token.KW_True: "True",
    Token.KW_and: "and",
    Token.KW_as: "as",
    Token.KW_assert: "assert",
    Token.KW_async: "async",
    Token.KW_await: "await",
    Token.KW_break: "break",
    Token.KW_class: "class",
    Token.KW_continue: "continue",
    Token.KW_def: "def",
    Token.KW_del: "del",
    Token.KW_elif: "elif",
    Token.KW_else: "else",
    Token.KW_except: "except",
    Token.KW_finally: "finally",
    Token.KW_for: "for",
    Token.KW_from: "from",
    Token.KW_global: "global",
    Token.KW_if: "if",
    Token.KW_import: "import",
    Token.KW_in: "in",
    Token.KW_is: "is",
    Token.KW_lambda: "lambda",
    Token.KW_nonlocal: "nonlocal",
    Token.KW_not: "not",
    Token.KW_or: "or",
    Token.KW_pass: "pass",
    Token.KW_raise: "raise",
    Token.KW_return: "return",
    Token.KW_try: "try",
    Token.KW_while: "while",
    Token.KW_with: "with",
    Token.KW_yield: "yield",
    Token.boundary: "boundary",
    Token.single_input: "single_input",
    Token.file_input: "file_input",
    Token.eval_input: "eval_input",
    Token.decorator: "decorator",
    Token.decorators: "decorators",
    Token.decorated: "decorated",
    Token.async_funcdef: "async_funcdef",
    Token.funcdef: "funcdef",
    Token.parameters: "parameters",
    Token.typedargslist: "typedargslist",
    Token.tfpdef: "tfpdef",
    Token.varargslist: "varargslist",
    Token.vfpdef: "vfpdef",
    Token.stmt: "stmt",
    Token.simple_stmt: "simple_stmt",
    Token.small_stmt: "small_stmt",
    Token.expr_stmt: "expr_stmt",
    Token.annassign: "annassign",
    Token.testlist_star_expr: "testlist_star_expr",
    Token.augassign: "augassign",
    Token.del_stmt: "del_stmt",
    Token.pass_stmt: "pass_stmt",
    Token.flow_stmt: "flow_stmt",
    Token.break_stmt: "break_stmt",
    Token.continue_stmt: "continue_stmt",
    Token.return_stmt: "return_stmt",
    Token.yield_stmt: "yield_stmt",
    Token.raise_stmt: "raise_stmt",
    Token.import_stmt: "import_stmt",
    Token.import_name: "import_name",
    Token.import_from: "import_from",
    Token.import_as_name: "import_as_name",
    Token.dotted_as_name: "dotted_as_name",
    Token.import_as_names: "import_as_names",
    Token.dotted_as_names: "dotted_as_names",
    Token.dotted_name: "dotted_name",
    Token.global_stmt: "global_stmt",
    Token.nonlocal_stmt: "nonlocal_stmt",
    Token.assert_stmt: "assert_stmt",
    Token.compound_stmt: "compound_stmt",
    Token.async_stmt: "async_stmt",
    Token.if_stmt: "if_stmt",
    Token.while_stmt: "while_stmt",
    Token.for_stmt: "for_stmt",
    Token.try_stmt: "try_stmt",
    Token.with_stmt: "with_stmt",
    Token.with_item: "with_item",
    Token.except_clause: "except_clause",
    Token.suite: "suite",
    Token.test: "test",
    Token.innertest: "innertest",
    Token.test_nocond: "test_nocond",
    Token.lambdef: "lambdef",
    Token.lambdef_nocond: "lambdef_nocond",
    Token.or_test: "or_test",
    Token.and_test: "and_test",
    Token.not_test: "not_test",
    Token.comparison: "comparison",
    Token.comp_op: "comp_op",
    Token.star_expr: "star_expr",
    Token.expr: "expr",
    Token.xor_expr: "xor_expr",
    Token.and_expr: "and_expr",
    Token.shift_expr: "shift_expr",
    Token.arith_expr: "arith_expr",
    Token.term: "term",
    Token.factor: "factor",
    Token.power: "power",
    Token.atom_expr: "atom_expr",
    Token.fstring_format_spec: "fstring_format_spec",
    Token.fstring_replacement_field: "fstring_replacement_field",
    Token.fstring: "fstring",
    Token.tstring: "tstring",
    Token.atom: "atom",
    Token.testlist_comp: "testlist_comp",
    Token.trailer: "trailer",
    Token.subscriptlist: "subscriptlist",
    Token.subscript: "subscript",
    Token.sliceop: "sliceop",
    Token.exprlist: "exprlist",
    Token.testlist: "testlist",
    Token.dictorsetmaker: "dictorsetmaker",
    Token.classdef: "classdef",
    Token.arglist: "arglist",
    Token.argument: "argument",
    Token.comp_iter: "comp_iter",
    Token.sync_comp_for: "sync_comp_for",
    Token.comp_for: "comp_for",
    Token.comp_if: "comp_if",
    Token.encoding_decl: "encoding_decl",
    Token.yield_expr: "yield_expr",
    Token.yield_arg: "yield_arg",
}

strTokenMap = {
    "NULLTOKEN": Token.NULLTOKEN,
    "ENDMARKER": Token.Endmarker,
    "NAME": Token.Name,
    "NUMBER": Token.Number,
    "BYTES": Token.Bytes,
    "STRING": Token.String,
    "FSTRING_START": Token.FStringStart,
    "FSTRING_MIDDLE": Token.FStringMiddle,
    "FSTRING_END": Token.FStringEnd,
    "TSTRING_START": Token.TStringStart,
    "TSTRING_MIDDLE": Token.TStringMiddle,
    "TSTRING_END": Token.TStringEnd,
    "NEWLINE": Token.Newline,
    "INDENT": Token.Indent,
    "DEDENT": Token.Dedent,
    "(": Token.Lpar,
    ")": Token.Rpar,
    "[": Token.Lsqb,
    "]": Token.Rsqb,
    ":": Token.Colon,
    ",": Token.Comma,
    ";": Token.Semi,
    "+": Token.Plus,
    "-": Token.Minus,
    "*": Token.Star,
    "/": Token.Slash,
    "|": Token.Vbar,
    "&": Token.Amper,
    "<": Token.Less,
    ">": Token.Greater,
    "=": Token.Equal,
    ".": Token.Dot,
    "%": Token.Percent,
    "{": Token.Lbrace,
    "}": Token.Rbrace,
    "==": Token.Eqequal,
    "!=": Token.Notequal,
    "<=": Token.Lessequal,
    ">=": Token.Greaterequal,
    ":=": Token.Colonequal,
    "!": Token.Exclamation,
    "~": Token.Tilde,
    "^": Token.Circumflex,
    "<<": Token.Leftshift,
    ">>": Token.Rightshift,
    "**": Token.Doublestar,
    "+=": Token.Plusequal,
    "-=": Token.Minequal,
    "*=": Token.Starequal,
    "/=": Token.Slashequal,
    "%=": Token.Percentequal,
    "&=": Token.Amperequal,
    "|=": Token.Vbarequal,
    "^=": Token.Circumflexequal,
    "<<=": Token.Leftshiftequal,
    ">>=": Token.Rightshiftequal,
    "**=": Token.Doublestarequal,
    "//": Token.Doubleslash,
    "//=": Token.Doubleslashequal,
    "@": Token.At,
    "@=": Token.Atequal,
    "->": Token.Rarrow,
    "...": Token.Ellipsis,
    "<>": Token.PEP401,
    "False": Token.KW_False,
    "None": Token.KW_None,
    "True": Token.KW_True,
    "and": Token.KW_and,
    "as": Token.KW_as,
    "assert": Token.KW_assert,
    "async": Token.KW_async,
    "await": Token.KW_await,
    "break": Token.KW_break,
    "class": Token.KW_class,
    "continue": Token.KW_continue,
    "def": Token.KW_def,
    "del": Token.KW_del,
    "elif": Token.KW_elif,
    "else": Token.KW_else,
    "except": Token.KW_except,
    "finally": Token.KW_finally,
    "for": Token.KW_for,
    "from": Token.KW_from,
    "global": Token.KW_global,
    "if": Token.KW_if,
    "import": Token.KW_import,
    "in": Token.KW_in,
    "is": Token.KW_is,
    "lambda": Token.KW_lambda,
    "nonlocal": Token.KW_nonlocal,
    "not": Token.KW_not,
    "or": Token.KW_or,
    "pass": Token.KW_pass,
    "raise": Token.KW_raise,
    "return": Token.KW_return,
    "try": Token.KW_try,
    "while": Token.KW_while,
    "with": Token.KW_with,
    "yield": Token.KW_yield,
    "boundary": Token.boundary,
    "single_input": Token.single_input,
    "file_input": Token.file_input,
    "eval_input": Token.eval_input,
    "decorator": Token.decorator,
    "decorators": Token.decorators,
    "decorated": Token.decorated,
    "async_funcdef": Token.async_funcdef,
    "funcdef": Token.funcdef,
    "parameters": Token.parameters,
    "typedargslist": Token.typedargslist,
    "tfpdef": Token.tfpdef,
    "varargslist": Token.varargslist,
    "vfpdef": Token.vfpdef,
    "stmt": Token.stmt,
    "simple_stmt": Token.simple_stmt,
    "small_stmt": Token.small_stmt,
    "expr_stmt": Token.expr_stmt,
    "annassign": Token.annassign,
    "testlist_star_expr": Token.testlist_star_expr,
    "augassign": Token.augassign,
    "del_stmt": Token.del_stmt,
    "pass_stmt": Token.pass_stmt,
    "flow_stmt": Token.flow_stmt,
    "break_stmt": Token.break_stmt,
    "continue_stmt": Token.continue_stmt,
    "return_stmt": Token.return_stmt,
    "yield_stmt": Token.yield_stmt,
    "raise_stmt": Token.raise_stmt,
    "import_stmt": Token.import_stmt,
    "import_name": Token.import_name,
    "import_from": Token.import_from,
    "import_as_name": Token.import_as_name,
    "dotted_as_name": Token.dotted_as_name,
    "import_as_names": Token.import_as_names,
    "dotted_as_names": Token.dotted_as_names,
    "dotted_name": Token.dotted_name,
    "global_stmt": Token.global_stmt,
    "nonlocal_stmt": Token.nonlocal_stmt,
    "assert_stmt": Token.assert_stmt,
    "compound_stmt": Token.compound_stmt,
    "async_stmt": Token.async_stmt,
    "if_stmt": Token.if_stmt,
    "while_stmt": Token.while_stmt,
    "for_stmt": Token.for_stmt,
    "try_stmt": Token.try_stmt,
    "with_stmt": Token.with_stmt,
    "with_item": Token.with_item,
    "except_clause": Token.except_clause,
    "suite": Token.suite,
    "test": Token.test,
    "innertest": Token.innertest,
    "test_nocond": Token.test_nocond,
    "lambdef": Token.lambdef,
    "lambdef_nocond": Token.lambdef_nocond,
    "or_test": Token.or_test,
    "and_test": Token.and_test,
    "not_test": Token.not_test,
    "comparison": Token.comparison,
    "comp_op": Token.comp_op,
    "star_expr": Token.star_expr,
    "expr": Token.expr,
    "xor_expr": Token.xor_expr,
    "and_expr": Token.and_expr,
    "shift_expr": Token.shift_expr,
    "arith_expr": Token.arith_expr,
    "term": Token.term,
    "factor": Token.factor,
    "power": Token.power,
    "atom_expr": Token.atom_expr,
    "fstring_format_spec": Token.fstring_format_spec,
    "fstring_replacement_field": Token.fstring_replacement_field,
    "fstring": Token.fstring,
    "tstring": Token.tstring,
    "atom": Token.atom,
    "testlist_comp": Token.testlist_comp,
    "trailer": Token.trailer,
    "subscriptlist": Token.subscriptlist,
    "subscript": Token.subscript,
    "sliceop": Token.sliceop,
    "exprlist": Token.exprlist,
    "testlist": Token.testlist,
    "dictorsetmaker": Token.dictorsetmaker,
    "classdef": Token.classdef,
    "arglist": Token.arglist,
    "argument": Token.argument,
    "comp_iter": Token.comp_iter,
    "sync_comp_for": Token.sync_comp_for,
    "comp_for": Token.comp_for,
    "comp_if": Token.comp_if,
    "encoding_decl": Token.encoding_decl,
    "yield_expr": Token.yield_expr,
    "yield_arg": Token.yield_arg,
}

terminatorSet = {t for t in Token if t.is_terminator()}

contentTokenSet = {
    Token.Name,
    Token.Number,
    Token.String,
    Token.Bytes,
    Token.TStringMiddle,
    Token.FStringMiddle,
}
