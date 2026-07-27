from .token_type import Token


class Repeat:
    NONE = 0
    STAR = 1
    PLUS = 2
    QUERY = 3


class GrammarNode:
    __slots__ = ("children", "epsilonSet", "father", "id", "idx", "kind", "nextSet", "repeat", "token")

    def __init__(self, idx, nid, kind, repeat, token):
        self.idx = idx
        self.id = nid
        self.kind = kind
        self.repeat = repeat
        self.token = token
        self.father = None
        self.children = []
        self.epsilonSet = set()
        self.nextSet = set()

    def is_grammar_terminator(self):
        return self.kind == "a" or self.kind == "s"


class Grammar:
    __slots__ = ("firstSet", "rootNode", "token")

    def __init__(self, token, rootNode, firstSet):
        self.token = token
        self.rootNode = rootNode
        self.firstSet = firstSet


# Instantiate all nodes
_nodes = [None] * 781


_nodes[0] = GrammarNode(0, 1, "F", 0, None)

_nodes[1] = GrammarNode(1, 4, "A", 0, None)

_nodes[2] = GrammarNode(2, 6, "a", 0, Token.Newline)

_nodes[3] = GrammarNode(3, 5, "a", 0, Token.compound_stmt)

_nodes[4] = GrammarNode(4, 3, "a", 0, Token.simple_stmt)

_nodes[5] = GrammarNode(5, 2, "a", 0, Token.Newline)

_nodes[6] = GrammarNode(6, 1, "A", 0, None)

_nodes[7] = GrammarNode(7, 3, "a", 0, Token.Endmarker)

_nodes[8] = GrammarNode(8, 2, "F", 1, None)

_nodes[9] = GrammarNode(9, 5, "a", 0, Token.stmt)

_nodes[10] = GrammarNode(10, 4, "a", 0, Token.Newline)

_nodes[11] = GrammarNode(11, 1, "A", 0, None)

_nodes[12] = GrammarNode(12, 4, "a", 0, Token.Endmarker)

_nodes[13] = GrammarNode(13, 3, "a", 1, Token.Newline)

_nodes[14] = GrammarNode(14, 2, "a", 0, Token.testlist)

_nodes[15] = GrammarNode(15, 1, "A", 0, None)

_nodes[16] = GrammarNode(16, 5, "a", 0, Token.Newline)

_nodes[17] = GrammarNode(17, 4, "A", 3, None)

_nodes[18] = GrammarNode(18, 8, "a", 0, Token.Rpar)

_nodes[19] = GrammarNode(19, 7, "A", 3, None)

_nodes[20] = GrammarNode(20, 9, "a", 0, Token.arglist)

_nodes[21] = GrammarNode(21, 6, "a", 0, Token.Lpar)

_nodes[22] = GrammarNode(22, 3, "a", 0, Token.dotted_name)

_nodes[23] = GrammarNode(23, 2, "a", 0, Token.At)

_nodes[24] = GrammarNode(24, 1, "A", 0, None)

_nodes[25] = GrammarNode(25, 2, "a", 2, Token.decorator)

_nodes[26] = GrammarNode(26, 1, "A", 0, None)

_nodes[27] = GrammarNode(27, 3, "F", 0, None)

_nodes[28] = GrammarNode(28, 6, "a", 0, Token.async_funcdef)

_nodes[29] = GrammarNode(29, 5, "a", 0, Token.funcdef)

_nodes[30] = GrammarNode(30, 4, "a", 0, Token.classdef)

_nodes[31] = GrammarNode(31, 2, "a", 0, Token.decorators)

_nodes[32] = GrammarNode(32, 1, "A", 0, None)

_nodes[33] = GrammarNode(33, 3, "a", 0, Token.funcdef)

_nodes[34] = GrammarNode(34, 2, "a", 0, Token.KW_async)

_nodes[35] = GrammarNode(35, 1, "A", 0, None)

_nodes[36] = GrammarNode(36, 7, "a", 0, Token.suite)

_nodes[37] = GrammarNode(37, 6, "a", 0, Token.Colon)

_nodes[38] = GrammarNode(38, 5, "A", 3, None)

_nodes[39] = GrammarNode(39, 9, "a", 0, Token.test)

_nodes[40] = GrammarNode(40, 8, "a", 0, Token.Rarrow)

_nodes[41] = GrammarNode(41, 4, "a", 0, Token.parameters)

_nodes[42] = GrammarNode(42, 3, "a", 0, Token.Name)

_nodes[43] = GrammarNode(43, 2, "a", 0, Token.KW_def)

_nodes[44] = GrammarNode(44, 1, "A", 0, None)

_nodes[45] = GrammarNode(45, 4, "a", 0, Token.Rpar)

_nodes[46] = GrammarNode(46, 3, "A", 3, None)

_nodes[47] = GrammarNode(47, 5, "a", 0, Token.typedargslist)

_nodes[48] = GrammarNode(48, 2, "a", 0, Token.Lpar)

_nodes[49] = GrammarNode(49, 1, "F", 0, None)

_nodes[50] = GrammarNode(50, 4, "A", 0, None)

_nodes[51] = GrammarNode(51, 15, "A", 3, None)

_nodes[52] = GrammarNode(52, 29, "a", 0, Token.Comma)

_nodes[53] = GrammarNode(53, 14, "a", 0, Token.tfpdef)

_nodes[54] = GrammarNode(54, 13, "a", 0, Token.Doublestar)

_nodes[55] = GrammarNode(55, 3, "A", 0, None)

_nodes[56] = GrammarNode(56, 12, "A", 3, None)

_nodes[57] = GrammarNode(57, 28, "A", 3, None)

_nodes[58] = GrammarNode(58, 38, "A", 3, None)

_nodes[59] = GrammarNode(59, 46, "a", 0, Token.Comma)

_nodes[60] = GrammarNode(60, 37, "a", 0, Token.tfpdef)

_nodes[61] = GrammarNode(61, 36, "a", 0, Token.Doublestar)

_nodes[62] = GrammarNode(62, 27, "a", 0, Token.Comma)

_nodes[63] = GrammarNode(63, 11, "A", 1, None)

_nodes[64] = GrammarNode(64, 26, "A", 3, None)

_nodes[65] = GrammarNode(65, 35, "a", 0, Token.test)

_nodes[66] = GrammarNode(66, 34, "a", 0, Token.Equal)

_nodes[67] = GrammarNode(67, 25, "a", 0, Token.tfpdef)

_nodes[68] = GrammarNode(68, 24, "a", 0, Token.Comma)

_nodes[69] = GrammarNode(69, 10, "A", 3, None)

_nodes[70] = GrammarNode(70, 23, "a", 0, Token.tfpdef)

_nodes[71] = GrammarNode(71, 9, "a", 0, Token.Star)

_nodes[72] = GrammarNode(72, 2, "A", 0, None)

_nodes[73] = GrammarNode(73, 8, "A", 3, None)

_nodes[74] = GrammarNode(74, 22, "F", 3, None)

_nodes[75] = GrammarNode(75, 33, "A", 0, None)

_nodes[76] = GrammarNode(76, 45, "A", 3, None)

_nodes[77] = GrammarNode(77, 53, "a", 0, Token.Comma)

_nodes[78] = GrammarNode(78, 44, "a", 0, Token.tfpdef)

_nodes[79] = GrammarNode(79, 43, "a", 0, Token.Doublestar)

_nodes[80] = GrammarNode(80, 32, "A", 0, None)

_nodes[81] = GrammarNode(81, 42, "A", 3, None)

_nodes[82] = GrammarNode(82, 52, "A", 3, None)

_nodes[83] = GrammarNode(83, 58, "A", 3, None)

_nodes[84] = GrammarNode(84, 59, "a", 0, Token.Comma)

_nodes[85] = GrammarNode(85, 57, "a", 0, Token.tfpdef)

_nodes[86] = GrammarNode(86, 56, "a", 0, Token.Doublestar)

_nodes[87] = GrammarNode(87, 51, "a", 0, Token.Comma)

_nodes[88] = GrammarNode(88, 41, "A", 1, None)

_nodes[89] = GrammarNode(89, 50, "A", 3, None)

_nodes[90] = GrammarNode(90, 55, "a", 0, Token.test)

_nodes[91] = GrammarNode(91, 54, "a", 0, Token.Equal)

_nodes[92] = GrammarNode(92, 49, "a", 0, Token.tfpdef)

_nodes[93] = GrammarNode(93, 48, "a", 0, Token.Comma)

_nodes[94] = GrammarNode(94, 40, "A", 3, None)

_nodes[95] = GrammarNode(95, 47, "a", 0, Token.tfpdef)

_nodes[96] = GrammarNode(96, 39, "a", 0, Token.Star)

_nodes[97] = GrammarNode(97, 21, "a", 0, Token.Comma)

_nodes[98] = GrammarNode(98, 7, "A", 1, None)

_nodes[99] = GrammarNode(99, 20, "A", 3, None)

_nodes[100] = GrammarNode(100, 31, "a", 0, Token.test)

_nodes[101] = GrammarNode(101, 30, "a", 0, Token.Equal)

_nodes[102] = GrammarNode(102, 19, "a", 0, Token.tfpdef)

_nodes[103] = GrammarNode(103, 18, "a", 0, Token.Comma)

_nodes[104] = GrammarNode(104, 6, "A", 3, None)

_nodes[105] = GrammarNode(105, 17, "a", 0, Token.test)

_nodes[106] = GrammarNode(106, 16, "a", 0, Token.Equal)

_nodes[107] = GrammarNode(107, 5, "a", 0, Token.tfpdef)

_nodes[108] = GrammarNode(108, 1, "A", 0, None)

_nodes[109] = GrammarNode(109, 3, "A", 3, None)

_nodes[110] = GrammarNode(110, 5, "a", 0, Token.test)

_nodes[111] = GrammarNode(111, 4, "a", 0, Token.Colon)

_nodes[112] = GrammarNode(112, 2, "a", 0, Token.Name)

_nodes[113] = GrammarNode(113, 1, "F", 0, None)

_nodes[114] = GrammarNode(114, 4, "A", 0, None)

_nodes[115] = GrammarNode(115, 15, "A", 3, None)

_nodes[116] = GrammarNode(116, 29, "a", 0, Token.Comma)

_nodes[117] = GrammarNode(117, 14, "a", 0, Token.vfpdef)

_nodes[118] = GrammarNode(118, 13, "a", 0, Token.Doublestar)

_nodes[119] = GrammarNode(119, 3, "A", 0, None)

_nodes[120] = GrammarNode(120, 12, "A", 3, None)

_nodes[121] = GrammarNode(121, 28, "A", 3, None)

_nodes[122] = GrammarNode(122, 38, "A", 3, None)

_nodes[123] = GrammarNode(123, 46, "a", 0, Token.Comma)

_nodes[124] = GrammarNode(124, 37, "a", 0, Token.vfpdef)

_nodes[125] = GrammarNode(125, 36, "a", 0, Token.Doublestar)

_nodes[126] = GrammarNode(126, 27, "a", 0, Token.Comma)

_nodes[127] = GrammarNode(127, 11, "A", 1, None)

_nodes[128] = GrammarNode(128, 26, "A", 3, None)

_nodes[129] = GrammarNode(129, 35, "a", 0, Token.test)

_nodes[130] = GrammarNode(130, 34, "a", 0, Token.Equal)

_nodes[131] = GrammarNode(131, 25, "a", 0, Token.vfpdef)

_nodes[132] = GrammarNode(132, 24, "a", 0, Token.Comma)

_nodes[133] = GrammarNode(133, 10, "A", 3, None)

_nodes[134] = GrammarNode(134, 23, "a", 0, Token.vfpdef)

_nodes[135] = GrammarNode(135, 9, "a", 0, Token.Star)

_nodes[136] = GrammarNode(136, 2, "A", 0, None)

_nodes[137] = GrammarNode(137, 8, "A", 3, None)

_nodes[138] = GrammarNode(138, 22, "F", 3, None)

_nodes[139] = GrammarNode(139, 33, "A", 0, None)

_nodes[140] = GrammarNode(140, 45, "A", 3, None)

_nodes[141] = GrammarNode(141, 53, "a", 0, Token.Comma)

_nodes[142] = GrammarNode(142, 44, "a", 0, Token.vfpdef)

_nodes[143] = GrammarNode(143, 43, "a", 0, Token.Doublestar)

_nodes[144] = GrammarNode(144, 32, "A", 0, None)

_nodes[145] = GrammarNode(145, 42, "A", 3, None)

_nodes[146] = GrammarNode(146, 52, "A", 3, None)

_nodes[147] = GrammarNode(147, 58, "A", 3, None)

_nodes[148] = GrammarNode(148, 59, "a", 0, Token.Comma)

_nodes[149] = GrammarNode(149, 57, "a", 0, Token.vfpdef)

_nodes[150] = GrammarNode(150, 56, "a", 0, Token.Doublestar)

_nodes[151] = GrammarNode(151, 51, "a", 0, Token.Comma)

_nodes[152] = GrammarNode(152, 41, "A", 1, None)

_nodes[153] = GrammarNode(153, 50, "A", 3, None)

_nodes[154] = GrammarNode(154, 55, "a", 0, Token.test)

_nodes[155] = GrammarNode(155, 54, "a", 0, Token.Equal)

_nodes[156] = GrammarNode(156, 49, "a", 0, Token.vfpdef)

_nodes[157] = GrammarNode(157, 48, "a", 0, Token.Comma)

_nodes[158] = GrammarNode(158, 40, "A", 3, None)

_nodes[159] = GrammarNode(159, 47, "a", 0, Token.vfpdef)

_nodes[160] = GrammarNode(160, 39, "a", 0, Token.Star)

_nodes[161] = GrammarNode(161, 21, "a", 0, Token.Comma)

_nodes[162] = GrammarNode(162, 7, "A", 1, None)

_nodes[163] = GrammarNode(163, 20, "A", 3, None)

_nodes[164] = GrammarNode(164, 31, "a", 0, Token.test)

_nodes[165] = GrammarNode(165, 30, "a", 0, Token.Equal)

_nodes[166] = GrammarNode(166, 19, "a", 0, Token.vfpdef)

_nodes[167] = GrammarNode(167, 18, "a", 0, Token.Comma)

_nodes[168] = GrammarNode(168, 6, "A", 3, None)

_nodes[169] = GrammarNode(169, 17, "a", 0, Token.test)

_nodes[170] = GrammarNode(170, 16, "a", 0, Token.Equal)

_nodes[171] = GrammarNode(171, 5, "a", 0, Token.vfpdef)

_nodes[172] = GrammarNode(172, 1, "A", 0, None)

_nodes[173] = GrammarNode(173, 2, "a", 0, Token.Name)

_nodes[174] = GrammarNode(174, 1, "F", 0, None)

_nodes[175] = GrammarNode(175, 3, "a", 0, Token.compound_stmt)

_nodes[176] = GrammarNode(176, 2, "a", 0, Token.simple_stmt)

_nodes[177] = GrammarNode(177, 1, "A", 0, None)

_nodes[178] = GrammarNode(178, 5, "a", 0, Token.Newline)

_nodes[179] = GrammarNode(179, 4, "A", 3, None)

_nodes[180] = GrammarNode(180, 8, "a", 0, Token.Semi)

_nodes[181] = GrammarNode(181, 3, "A", 1, None)

_nodes[182] = GrammarNode(182, 7, "a", 0, Token.small_stmt)

_nodes[183] = GrammarNode(183, 6, "a", 0, Token.Semi)

_nodes[184] = GrammarNode(184, 2, "a", 0, Token.small_stmt)

_nodes[185] = GrammarNode(185, 1, "F", 0, None)

_nodes[186] = GrammarNode(186, 9, "a", 0, Token.assert_stmt)

_nodes[187] = GrammarNode(187, 8, "a", 0, Token.nonlocal_stmt)

_nodes[188] = GrammarNode(188, 7, "a", 0, Token.global_stmt)

_nodes[189] = GrammarNode(189, 6, "a", 0, Token.import_stmt)

_nodes[190] = GrammarNode(190, 5, "a", 0, Token.flow_stmt)

_nodes[191] = GrammarNode(191, 4, "a", 0, Token.pass_stmt)

_nodes[192] = GrammarNode(192, 3, "a", 0, Token.del_stmt)

_nodes[193] = GrammarNode(193, 2, "a", 0, Token.expr_stmt)

_nodes[194] = GrammarNode(194, 1, "A", 0, None)

_nodes[195] = GrammarNode(195, 3, "F", 0, None)

_nodes[196] = GrammarNode(196, 6, "A", 1, None)

_nodes[197] = GrammarNode(197, 10, "F", 0, None)

_nodes[198] = GrammarNode(198, 14, "a", 0, Token.testlist_star_expr)

_nodes[199] = GrammarNode(199, 13, "a", 0, Token.yield_expr)

_nodes[200] = GrammarNode(200, 9, "a", 0, Token.Equal)

_nodes[201] = GrammarNode(201, 5, "A", 0, None)

_nodes[202] = GrammarNode(202, 8, "F", 0, None)

_nodes[203] = GrammarNode(203, 12, "a", 0, Token.testlist)

_nodes[204] = GrammarNode(204, 11, "a", 0, Token.yield_expr)

_nodes[205] = GrammarNode(205, 7, "a", 0, Token.augassign)

_nodes[206] = GrammarNode(206, 4, "a", 0, Token.annassign)

_nodes[207] = GrammarNode(207, 2, "a", 0, Token.testlist_star_expr)

_nodes[208] = GrammarNode(208, 1, "A", 0, None)

_nodes[209] = GrammarNode(209, 4, "A", 3, None)

_nodes[210] = GrammarNode(210, 6, "a", 0, Token.test)

_nodes[211] = GrammarNode(211, 5, "a", 0, Token.Equal)

_nodes[212] = GrammarNode(212, 3, "a", 0, Token.test)

_nodes[213] = GrammarNode(213, 2, "a", 0, Token.Colon)

_nodes[214] = GrammarNode(214, 1, "A", 0, None)

_nodes[215] = GrammarNode(215, 4, "A", 3, None)

_nodes[216] = GrammarNode(216, 9, "a", 0, Token.Comma)

_nodes[217] = GrammarNode(217, 3, "A", 1, None)

_nodes[218] = GrammarNode(218, 8, "F", 0, None)

_nodes[219] = GrammarNode(219, 11, "a", 0, Token.star_expr)

_nodes[220] = GrammarNode(220, 10, "a", 0, Token.test)

_nodes[221] = GrammarNode(221, 7, "a", 0, Token.Comma)

_nodes[222] = GrammarNode(222, 2, "F", 0, None)

_nodes[223] = GrammarNode(223, 6, "a", 0, Token.star_expr)

_nodes[224] = GrammarNode(224, 5, "a", 0, Token.test)

_nodes[225] = GrammarNode(225, 1, "F", 0, None)

_nodes[226] = GrammarNode(226, 14, "a", 0, Token.Doubleslashequal)

_nodes[227] = GrammarNode(227, 13, "a", 0, Token.Doublestarequal)

_nodes[228] = GrammarNode(228, 12, "a", 0, Token.Rightshiftequal)

_nodes[229] = GrammarNode(229, 11, "a", 0, Token.Leftshiftequal)

_nodes[230] = GrammarNode(230, 10, "a", 0, Token.Circumflexequal)

_nodes[231] = GrammarNode(231, 9, "a", 0, Token.Vbarequal)

_nodes[232] = GrammarNode(232, 8, "a", 0, Token.Amperequal)

_nodes[233] = GrammarNode(233, 7, "a", 0, Token.Percentequal)

_nodes[234] = GrammarNode(234, 6, "a", 0, Token.Slashequal)

_nodes[235] = GrammarNode(235, 5, "a", 0, Token.Atequal)

_nodes[236] = GrammarNode(236, 4, "a", 0, Token.Starequal)

_nodes[237] = GrammarNode(237, 3, "a", 0, Token.Minequal)

_nodes[238] = GrammarNode(238, 2, "a", 0, Token.Plusequal)

_nodes[239] = GrammarNode(239, 1, "A", 0, None)

_nodes[240] = GrammarNode(240, 3, "a", 0, Token.exprlist)

_nodes[241] = GrammarNode(241, 2, "a", 0, Token.KW_del)

_nodes[242] = GrammarNode(242, 1, "A", 0, None)

_nodes[243] = GrammarNode(243, 2, "a", 0, Token.KW_pass)

_nodes[244] = GrammarNode(244, 1, "F", 0, None)

_nodes[245] = GrammarNode(245, 6, "a", 0, Token.yield_stmt)

_nodes[246] = GrammarNode(246, 5, "a", 0, Token.raise_stmt)

_nodes[247] = GrammarNode(247, 4, "a", 0, Token.return_stmt)

_nodes[248] = GrammarNode(248, 3, "a", 0, Token.continue_stmt)

_nodes[249] = GrammarNode(249, 2, "a", 0, Token.break_stmt)

_nodes[250] = GrammarNode(250, 1, "A", 0, None)

_nodes[251] = GrammarNode(251, 2, "a", 0, Token.KW_break)

_nodes[252] = GrammarNode(252, 1, "A", 0, None)

_nodes[253] = GrammarNode(253, 2, "a", 0, Token.KW_continue)

_nodes[254] = GrammarNode(254, 1, "A", 0, None)

_nodes[255] = GrammarNode(255, 3, "A", 3, None)

_nodes[256] = GrammarNode(256, 4, "a", 0, Token.testlist)

_nodes[257] = GrammarNode(257, 2, "a", 0, Token.KW_return)

_nodes[258] = GrammarNode(258, 1, "A", 0, None)

_nodes[259] = GrammarNode(259, 2, "a", 0, Token.yield_expr)

_nodes[260] = GrammarNode(260, 1, "A", 0, None)

_nodes[261] = GrammarNode(261, 3, "A", 3, None)

_nodes[262] = GrammarNode(262, 5, "A", 3, None)

_nodes[263] = GrammarNode(263, 7, "a", 0, Token.test)

_nodes[264] = GrammarNode(264, 6, "a", 0, Token.KW_from)

_nodes[265] = GrammarNode(265, 4, "a", 0, Token.test)

_nodes[266] = GrammarNode(266, 2, "a", 0, Token.KW_raise)

_nodes[267] = GrammarNode(267, 1, "F", 0, None)

_nodes[268] = GrammarNode(268, 3, "a", 0, Token.import_from)

_nodes[269] = GrammarNode(269, 2, "a", 0, Token.import_name)

_nodes[270] = GrammarNode(270, 1, "A", 0, None)

_nodes[271] = GrammarNode(271, 3, "a", 0, Token.dotted_as_names)

_nodes[272] = GrammarNode(272, 2, "a", 0, Token.KW_import)

_nodes[273] = GrammarNode(273, 1, "A", 0, None)

_nodes[274] = GrammarNode(274, 5, "F", 0, None)

_nodes[275] = GrammarNode(275, 10, "a", 0, Token.import_as_names)

_nodes[276] = GrammarNode(276, 9, "A", 0, None)

_nodes[277] = GrammarNode(277, 17, "a", 0, Token.Rpar)

_nodes[278] = GrammarNode(278, 16, "a", 0, Token.import_as_names)

_nodes[279] = GrammarNode(279, 15, "a", 0, Token.Lpar)

_nodes[280] = GrammarNode(280, 8, "a", 0, Token.Star)

_nodes[281] = GrammarNode(281, 4, "a", 0, Token.KW_import)

_nodes[282] = GrammarNode(282, 3, "F", 0, None)

_nodes[283] = GrammarNode(283, 7, "F", 2, None)

_nodes[284] = GrammarNode(284, 14, "a", 0, Token.Ellipsis)

_nodes[285] = GrammarNode(285, 13, "a", 0, Token.Dot)

_nodes[286] = GrammarNode(286, 6, "A", 0, None)

_nodes[287] = GrammarNode(287, 12, "a", 0, Token.dotted_name)

_nodes[288] = GrammarNode(288, 11, "F", 1, None)

_nodes[289] = GrammarNode(289, 19, "a", 0, Token.Ellipsis)

_nodes[290] = GrammarNode(290, 18, "a", 0, Token.Dot)

_nodes[291] = GrammarNode(291, 2, "a", 0, Token.KW_from)

_nodes[292] = GrammarNode(292, 1, "A", 0, None)

_nodes[293] = GrammarNode(293, 3, "A", 3, None)

_nodes[294] = GrammarNode(294, 5, "a", 0, Token.Name)

_nodes[295] = GrammarNode(295, 4, "a", 0, Token.KW_as)

_nodes[296] = GrammarNode(296, 2, "a", 0, Token.Name)

_nodes[297] = GrammarNode(297, 1, "A", 0, None)

_nodes[298] = GrammarNode(298, 3, "A", 3, None)

_nodes[299] = GrammarNode(299, 5, "a", 0, Token.Name)

_nodes[300] = GrammarNode(300, 4, "a", 0, Token.KW_as)

_nodes[301] = GrammarNode(301, 2, "a", 0, Token.dotted_name)

_nodes[302] = GrammarNode(302, 1, "A", 0, None)

_nodes[303] = GrammarNode(303, 4, "A", 3, None)

_nodes[304] = GrammarNode(304, 7, "a", 0, Token.Comma)

_nodes[305] = GrammarNode(305, 3, "A", 1, None)

_nodes[306] = GrammarNode(306, 6, "a", 0, Token.import_as_name)

_nodes[307] = GrammarNode(307, 5, "a", 0, Token.Comma)

_nodes[308] = GrammarNode(308, 2, "a", 0, Token.import_as_name)

_nodes[309] = GrammarNode(309, 1, "A", 0, None)

_nodes[310] = GrammarNode(310, 3, "A", 1, None)

_nodes[311] = GrammarNode(311, 5, "a", 0, Token.dotted_as_name)

_nodes[312] = GrammarNode(312, 4, "a", 0, Token.Comma)

_nodes[313] = GrammarNode(313, 2, "a", 0, Token.dotted_as_name)

_nodes[314] = GrammarNode(314, 1, "A", 0, None)

_nodes[315] = GrammarNode(315, 3, "A", 1, None)

_nodes[316] = GrammarNode(316, 5, "a", 0, Token.Name)

_nodes[317] = GrammarNode(317, 4, "a", 0, Token.Dot)

_nodes[318] = GrammarNode(318, 2, "a", 0, Token.Name)

_nodes[319] = GrammarNode(319, 1, "A", 0, None)

_nodes[320] = GrammarNode(320, 4, "A", 1, None)

_nodes[321] = GrammarNode(321, 6, "a", 0, Token.Name)

_nodes[322] = GrammarNode(322, 5, "a", 0, Token.Comma)

_nodes[323] = GrammarNode(323, 3, "a", 0, Token.Name)

_nodes[324] = GrammarNode(324, 2, "a", 0, Token.KW_global)

_nodes[325] = GrammarNode(325, 1, "A", 0, None)

_nodes[326] = GrammarNode(326, 4, "A", 1, None)

_nodes[327] = GrammarNode(327, 6, "a", 0, Token.Name)

_nodes[328] = GrammarNode(328, 5, "a", 0, Token.Comma)

_nodes[329] = GrammarNode(329, 3, "a", 0, Token.Name)

_nodes[330] = GrammarNode(330, 2, "a", 0, Token.KW_nonlocal)

_nodes[331] = GrammarNode(331, 1, "A", 0, None)

_nodes[332] = GrammarNode(332, 4, "A", 3, None)

_nodes[333] = GrammarNode(333, 6, "a", 0, Token.test)

_nodes[334] = GrammarNode(334, 5, "a", 0, Token.Comma)

_nodes[335] = GrammarNode(335, 3, "a", 0, Token.test)

_nodes[336] = GrammarNode(336, 2, "a", 0, Token.KW_assert)

_nodes[337] = GrammarNode(337, 1, "F", 0, None)

_nodes[338] = GrammarNode(338, 10, "a", 0, Token.async_stmt)

_nodes[339] = GrammarNode(339, 9, "a", 0, Token.decorated)

_nodes[340] = GrammarNode(340, 8, "a", 0, Token.classdef)

_nodes[341] = GrammarNode(341, 7, "a", 0, Token.funcdef)

_nodes[342] = GrammarNode(342, 6, "a", 0, Token.with_stmt)

_nodes[343] = GrammarNode(343, 5, "a", 0, Token.try_stmt)

_nodes[344] = GrammarNode(344, 4, "a", 0, Token.for_stmt)

_nodes[345] = GrammarNode(345, 3, "a", 0, Token.while_stmt)

_nodes[346] = GrammarNode(346, 2, "a", 0, Token.if_stmt)

_nodes[347] = GrammarNode(347, 1, "A", 0, None)

_nodes[348] = GrammarNode(348, 3, "F", 0, None)

_nodes[349] = GrammarNode(349, 6, "a", 0, Token.for_stmt)

_nodes[350] = GrammarNode(350, 5, "a", 0, Token.with_stmt)

_nodes[351] = GrammarNode(351, 4, "a", 0, Token.funcdef)

_nodes[352] = GrammarNode(352, 2, "a", 0, Token.KW_async)

_nodes[353] = GrammarNode(353, 1, "A", 0, None)

_nodes[354] = GrammarNode(354, 7, "A", 3, None)

_nodes[355] = GrammarNode(355, 14, "a", 0, Token.suite)

_nodes[356] = GrammarNode(356, 13, "a", 0, Token.Colon)

_nodes[357] = GrammarNode(357, 12, "a", 0, Token.KW_else)

_nodes[358] = GrammarNode(358, 6, "A", 1, None)

_nodes[359] = GrammarNode(359, 11, "a", 0, Token.suite)

_nodes[360] = GrammarNode(360, 10, "a", 0, Token.Colon)

_nodes[361] = GrammarNode(361, 9, "a", 0, Token.test)

_nodes[362] = GrammarNode(362, 8, "a", 0, Token.KW_elif)

_nodes[363] = GrammarNode(363, 5, "a", 0, Token.suite)

_nodes[364] = GrammarNode(364, 4, "a", 0, Token.Colon)

_nodes[365] = GrammarNode(365, 3, "a", 0, Token.test)

_nodes[366] = GrammarNode(366, 2, "a", 0, Token.KW_if)

_nodes[367] = GrammarNode(367, 1, "A", 0, None)

_nodes[368] = GrammarNode(368, 6, "A", 3, None)

_nodes[369] = GrammarNode(369, 9, "a", 0, Token.suite)

_nodes[370] = GrammarNode(370, 8, "a", 0, Token.Colon)

_nodes[371] = GrammarNode(371, 7, "a", 0, Token.KW_else)

_nodes[372] = GrammarNode(372, 5, "a", 0, Token.suite)

_nodes[373] = GrammarNode(373, 4, "a", 0, Token.Colon)

_nodes[374] = GrammarNode(374, 3, "a", 0, Token.test)

_nodes[375] = GrammarNode(375, 2, "a", 0, Token.KW_while)

_nodes[376] = GrammarNode(376, 1, "A", 0, None)

_nodes[377] = GrammarNode(377, 8, "A", 3, None)

_nodes[378] = GrammarNode(378, 11, "a", 0, Token.suite)

_nodes[379] = GrammarNode(379, 10, "a", 0, Token.Colon)

_nodes[380] = GrammarNode(380, 9, "a", 0, Token.KW_else)

_nodes[381] = GrammarNode(381, 7, "a", 0, Token.suite)

_nodes[382] = GrammarNode(382, 6, "a", 0, Token.Colon)

_nodes[383] = GrammarNode(383, 5, "a", 0, Token.testlist)

_nodes[384] = GrammarNode(384, 4, "a", 0, Token.KW_in)

_nodes[385] = GrammarNode(385, 3, "a", 0, Token.exprlist)

_nodes[386] = GrammarNode(386, 2, "a", 0, Token.KW_for)

_nodes[387] = GrammarNode(387, 1, "A", 0, None)

_nodes[388] = GrammarNode(388, 5, "F", 0, None)

_nodes[389] = GrammarNode(389, 7, "A", 0, None)

_nodes[390] = GrammarNode(390, 13, "a", 0, Token.suite)

_nodes[391] = GrammarNode(391, 12, "a", 0, Token.Colon)

_nodes[392] = GrammarNode(392, 11, "a", 0, Token.KW_finally)

_nodes[393] = GrammarNode(393, 6, "A", 0, None)

_nodes[394] = GrammarNode(394, 10, "A", 3, None)

_nodes[395] = GrammarNode(395, 22, "a", 0, Token.suite)

_nodes[396] = GrammarNode(396, 21, "a", 0, Token.Colon)

_nodes[397] = GrammarNode(397, 20, "a", 0, Token.KW_finally)

_nodes[398] = GrammarNode(398, 9, "A", 3, None)

_nodes[399] = GrammarNode(399, 19, "a", 0, Token.suite)

_nodes[400] = GrammarNode(400, 18, "a", 0, Token.Colon)

_nodes[401] = GrammarNode(401, 17, "a", 0, Token.KW_else)

_nodes[402] = GrammarNode(402, 8, "A", 2, None)

_nodes[403] = GrammarNode(403, 16, "a", 0, Token.suite)

_nodes[404] = GrammarNode(404, 15, "a", 0, Token.Colon)

_nodes[405] = GrammarNode(405, 14, "a", 0, Token.except_clause)

_nodes[406] = GrammarNode(406, 4, "a", 0, Token.suite)

_nodes[407] = GrammarNode(407, 3, "a", 0, Token.Colon)

_nodes[408] = GrammarNode(408, 2, "a", 0, Token.KW_try)

_nodes[409] = GrammarNode(409, 1, "A", 0, None)

_nodes[410] = GrammarNode(410, 6, "a", 0, Token.suite)

_nodes[411] = GrammarNode(411, 5, "a", 0, Token.Colon)

_nodes[412] = GrammarNode(412, 4, "A", 1, None)

_nodes[413] = GrammarNode(413, 8, "a", 0, Token.with_item)

_nodes[414] = GrammarNode(414, 7, "a", 0, Token.Comma)

_nodes[415] = GrammarNode(415, 3, "a", 0, Token.with_item)

_nodes[416] = GrammarNode(416, 2, "a", 0, Token.KW_with)

_nodes[417] = GrammarNode(417, 1, "A", 0, None)

_nodes[418] = GrammarNode(418, 3, "A", 3, None)

_nodes[419] = GrammarNode(419, 5, "a", 0, Token.expr)

_nodes[420] = GrammarNode(420, 4, "a", 0, Token.KW_as)

_nodes[421] = GrammarNode(421, 2, "a", 0, Token.test)

_nodes[422] = GrammarNode(422, 1, "A", 0, None)

_nodes[423] = GrammarNode(423, 3, "A", 3, None)

_nodes[424] = GrammarNode(424, 5, "A", 3, None)

_nodes[425] = GrammarNode(425, 7, "a", 0, Token.Name)

_nodes[426] = GrammarNode(426, 6, "a", 0, Token.KW_as)

_nodes[427] = GrammarNode(427, 4, "a", 0, Token.test)

_nodes[428] = GrammarNode(428, 2, "a", 0, Token.KW_except)

_nodes[429] = GrammarNode(429, 1, "F", 0, None)

_nodes[430] = GrammarNode(430, 3, "A", 0, None)

_nodes[431] = GrammarNode(431, 7, "a", 0, Token.Dedent)

_nodes[432] = GrammarNode(432, 6, "a", 2, Token.stmt)

_nodes[433] = GrammarNode(433, 5, "a", 0, Token.Indent)

_nodes[434] = GrammarNode(434, 4, "a", 0, Token.Newline)

_nodes[435] = GrammarNode(435, 2, "a", 0, Token.simple_stmt)

_nodes[436] = GrammarNode(436, 1, "A", 0, None)

_nodes[437] = GrammarNode(437, 3, "A", 3, None)

_nodes[438] = GrammarNode(438, 5, "a", 0, Token.test)

_nodes[439] = GrammarNode(439, 4, "a", 0, Token.Colonequal)

_nodes[440] = GrammarNode(440, 2, "a", 0, Token.innertest)

_nodes[441] = GrammarNode(441, 1, "F", 0, None)

_nodes[442] = GrammarNode(442, 3, "a", 0, Token.lambdef)

_nodes[443] = GrammarNode(443, 2, "A", 0, None)

_nodes[444] = GrammarNode(444, 5, "A", 3, None)

_nodes[445] = GrammarNode(445, 9, "a", 0, Token.innertest)

_nodes[446] = GrammarNode(446, 8, "a", 0, Token.KW_else)

_nodes[447] = GrammarNode(447, 7, "a", 0, Token.or_test)

_nodes[448] = GrammarNode(448, 6, "a", 0, Token.KW_if)

_nodes[449] = GrammarNode(449, 4, "a", 0, Token.or_test)

_nodes[450] = GrammarNode(450, 1, "F", 0, None)

_nodes[451] = GrammarNode(451, 3, "a", 0, Token.lambdef_nocond)

_nodes[452] = GrammarNode(452, 2, "a", 0, Token.or_test)

_nodes[453] = GrammarNode(453, 1, "A", 0, None)

_nodes[454] = GrammarNode(454, 5, "a", 0, Token.test)

_nodes[455] = GrammarNode(455, 4, "a", 0, Token.Colon)

_nodes[456] = GrammarNode(456, 3, "A", 3, None)

_nodes[457] = GrammarNode(457, 6, "a", 0, Token.varargslist)

_nodes[458] = GrammarNode(458, 2, "a", 0, Token.KW_lambda)

_nodes[459] = GrammarNode(459, 1, "A", 0, None)

_nodes[460] = GrammarNode(460, 5, "a", 0, Token.test_nocond)

_nodes[461] = GrammarNode(461, 4, "a", 0, Token.Colon)

_nodes[462] = GrammarNode(462, 3, "A", 3, None)

_nodes[463] = GrammarNode(463, 6, "a", 0, Token.varargslist)

_nodes[464] = GrammarNode(464, 2, "a", 0, Token.KW_lambda)

_nodes[465] = GrammarNode(465, 1, "A", 0, None)

_nodes[466] = GrammarNode(466, 3, "A", 1, None)

_nodes[467] = GrammarNode(467, 5, "a", 0, Token.and_test)

_nodes[468] = GrammarNode(468, 4, "a", 0, Token.KW_or)

_nodes[469] = GrammarNode(469, 2, "a", 0, Token.and_test)

_nodes[470] = GrammarNode(470, 1, "A", 0, None)

_nodes[471] = GrammarNode(471, 3, "A", 1, None)

_nodes[472] = GrammarNode(472, 5, "a", 0, Token.not_test)

_nodes[473] = GrammarNode(473, 4, "a", 0, Token.KW_and)

_nodes[474] = GrammarNode(474, 2, "a", 0, Token.not_test)

_nodes[475] = GrammarNode(475, 1, "F", 0, None)

_nodes[476] = GrammarNode(476, 3, "a", 0, Token.comparison)

_nodes[477] = GrammarNode(477, 2, "A", 0, None)

_nodes[478] = GrammarNode(478, 5, "a", 0, Token.not_test)

_nodes[479] = GrammarNode(479, 4, "a", 0, Token.KW_not)

_nodes[480] = GrammarNode(480, 1, "A", 0, None)

_nodes[481] = GrammarNode(481, 3, "A", 1, None)

_nodes[482] = GrammarNode(482, 5, "a", 0, Token.expr)

_nodes[483] = GrammarNode(483, 4, "a", 0, Token.comp_op)

_nodes[484] = GrammarNode(484, 2, "a", 0, Token.expr)

_nodes[485] = GrammarNode(485, 1, "F", 0, None)

_nodes[486] = GrammarNode(486, 12, "A", 0, None)

_nodes[487] = GrammarNode(487, 16, "a", 0, Token.KW_not)

_nodes[488] = GrammarNode(488, 15, "a", 0, Token.KW_is)

_nodes[489] = GrammarNode(489, 11, "a", 0, Token.KW_is)

_nodes[490] = GrammarNode(490, 10, "A", 0, None)

_nodes[491] = GrammarNode(491, 14, "a", 0, Token.KW_in)

_nodes[492] = GrammarNode(492, 13, "a", 0, Token.KW_not)

_nodes[493] = GrammarNode(493, 9, "a", 0, Token.KW_in)

_nodes[494] = GrammarNode(494, 8, "a", 0, Token.Notequal)

_nodes[495] = GrammarNode(495, 7, "a", 0, Token.PEP401)

_nodes[496] = GrammarNode(496, 6, "a", 0, Token.Lessequal)

_nodes[497] = GrammarNode(497, 5, "a", 0, Token.Greaterequal)

_nodes[498] = GrammarNode(498, 4, "a", 0, Token.Eqequal)

_nodes[499] = GrammarNode(499, 3, "a", 0, Token.Greater)

_nodes[500] = GrammarNode(500, 2, "a", 0, Token.Less)

_nodes[501] = GrammarNode(501, 1, "A", 0, None)

_nodes[502] = GrammarNode(502, 3, "a", 0, Token.expr)

_nodes[503] = GrammarNode(503, 2, "a", 0, Token.Star)

_nodes[504] = GrammarNode(504, 1, "A", 0, None)

_nodes[505] = GrammarNode(505, 3, "A", 1, None)

_nodes[506] = GrammarNode(506, 5, "a", 0, Token.xor_expr)

_nodes[507] = GrammarNode(507, 4, "a", 0, Token.Vbar)

_nodes[508] = GrammarNode(508, 2, "a", 0, Token.xor_expr)

_nodes[509] = GrammarNode(509, 1, "A", 0, None)

_nodes[510] = GrammarNode(510, 3, "A", 1, None)

_nodes[511] = GrammarNode(511, 5, "a", 0, Token.and_expr)

_nodes[512] = GrammarNode(512, 4, "a", 0, Token.Circumflex)

_nodes[513] = GrammarNode(513, 2, "a", 0, Token.and_expr)

_nodes[514] = GrammarNode(514, 1, "A", 0, None)

_nodes[515] = GrammarNode(515, 3, "A", 1, None)

_nodes[516] = GrammarNode(516, 5, "a", 0, Token.shift_expr)

_nodes[517] = GrammarNode(517, 4, "a", 0, Token.Amper)

_nodes[518] = GrammarNode(518, 2, "a", 0, Token.shift_expr)

_nodes[519] = GrammarNode(519, 1, "A", 0, None)

_nodes[520] = GrammarNode(520, 3, "A", 1, None)

_nodes[521] = GrammarNode(521, 5, "a", 0, Token.arith_expr)

_nodes[522] = GrammarNode(522, 4, "F", 0, None)

_nodes[523] = GrammarNode(523, 7, "a", 0, Token.Rightshift)

_nodes[524] = GrammarNode(524, 6, "a", 0, Token.Leftshift)

_nodes[525] = GrammarNode(525, 2, "a", 0, Token.arith_expr)

_nodes[526] = GrammarNode(526, 1, "A", 0, None)

_nodes[527] = GrammarNode(527, 3, "A", 1, None)

_nodes[528] = GrammarNode(528, 5, "a", 0, Token.term)

_nodes[529] = GrammarNode(529, 4, "F", 0, None)

_nodes[530] = GrammarNode(530, 7, "a", 0, Token.Minus)

_nodes[531] = GrammarNode(531, 6, "a", 0, Token.Plus)

_nodes[532] = GrammarNode(532, 2, "a", 0, Token.term)

_nodes[533] = GrammarNode(533, 1, "A", 0, None)

_nodes[534] = GrammarNode(534, 3, "A", 1, None)

_nodes[535] = GrammarNode(535, 5, "a", 0, Token.factor)

_nodes[536] = GrammarNode(536, 4, "F", 0, None)

_nodes[537] = GrammarNode(537, 10, "a", 0, Token.Doubleslash)

_nodes[538] = GrammarNode(538, 9, "a", 0, Token.Percent)

_nodes[539] = GrammarNode(539, 8, "a", 0, Token.Slash)

_nodes[540] = GrammarNode(540, 7, "a", 0, Token.At)

_nodes[541] = GrammarNode(541, 6, "a", 0, Token.Star)

_nodes[542] = GrammarNode(542, 2, "a", 0, Token.factor)

_nodes[543] = GrammarNode(543, 1, "F", 0, None)

_nodes[544] = GrammarNode(544, 3, "a", 0, Token.power)

_nodes[545] = GrammarNode(545, 2, "A", 0, None)

_nodes[546] = GrammarNode(546, 5, "a", 0, Token.factor)

_nodes[547] = GrammarNode(547, 4, "F", 0, None)

_nodes[548] = GrammarNode(548, 8, "a", 0, Token.Tilde)

_nodes[549] = GrammarNode(549, 7, "a", 0, Token.Minus)

_nodes[550] = GrammarNode(550, 6, "a", 0, Token.Plus)

_nodes[551] = GrammarNode(551, 1, "A", 0, None)

_nodes[552] = GrammarNode(552, 3, "A", 3, None)

_nodes[553] = GrammarNode(553, 5, "a", 0, Token.factor)

_nodes[554] = GrammarNode(554, 4, "a", 0, Token.Doublestar)

_nodes[555] = GrammarNode(555, 2, "a", 0, Token.atom_expr)

_nodes[556] = GrammarNode(556, 1, "A", 0, None)

_nodes[557] = GrammarNode(557, 4, "a", 1, Token.trailer)

_nodes[558] = GrammarNode(558, 3, "a", 0, Token.atom)

_nodes[559] = GrammarNode(559, 2, "A", 3, None)

_nodes[560] = GrammarNode(560, 5, "a", 0, Token.KW_await)

_nodes[561] = GrammarNode(561, 1, "F", 0, None)

_nodes[562] = GrammarNode(562, 3, "a", 0, Token.fstring_replacement_field)

_nodes[563] = GrammarNode(563, 2, "a", 0, Token.FStringMiddle)

_nodes[564] = GrammarNode(564, 1, "A", 0, None)

_nodes[565] = GrammarNode(565, 7, "a", 0, Token.Rbrace)

_nodes[566] = GrammarNode(566, 6, "A", 3, None)

_nodes[567] = GrammarNode(567, 14, "a", 1, Token.fstring_format_spec)

_nodes[568] = GrammarNode(568, 13, "a", 0, Token.Colon)

_nodes[569] = GrammarNode(569, 5, "A", 3, None)

_nodes[570] = GrammarNode(570, 12, "a", 0, Token.Name)

_nodes[571] = GrammarNode(571, 11, "a", 0, Token.Exclamation)

_nodes[572] = GrammarNode(572, 4, "A", 3, None)

_nodes[573] = GrammarNode(573, 10, "a", 0, Token.Equal)

_nodes[574] = GrammarNode(574, 3, "F", 0, None)

_nodes[575] = GrammarNode(575, 9, "a", 0, Token.test)

_nodes[576] = GrammarNode(576, 8, "a", 0, Token.yield_expr)

_nodes[577] = GrammarNode(577, 2, "a", 0, Token.Lbrace)

_nodes[578] = GrammarNode(578, 1, "A", 0, None)

_nodes[579] = GrammarNode(579, 4, "a", 0, Token.FStringEnd)

_nodes[580] = GrammarNode(580, 3, "a", 1, Token.fstring_format_spec)

_nodes[581] = GrammarNode(581, 2, "a", 0, Token.FStringStart)

_nodes[582] = GrammarNode(582, 1, "A", 0, None)

_nodes[583] = GrammarNode(583, 4, "a", 0, Token.TStringEnd)

_nodes[584] = GrammarNode(584, 3, "a", 1, Token.fstring_format_spec)

_nodes[585] = GrammarNode(585, 2, "a", 0, Token.TStringStart)

_nodes[586] = GrammarNode(586, 1, "F", 0, None)

_nodes[587] = GrammarNode(587, 14, "a", 0, Token.KW_False)

_nodes[588] = GrammarNode(588, 13, "a", 0, Token.KW_True)

_nodes[589] = GrammarNode(589, 12, "a", 0, Token.KW_None)

_nodes[590] = GrammarNode(590, 11, "a", 0, Token.Ellipsis)

_nodes[591] = GrammarNode(591, 10, "a", 2, Token.tstring)

_nodes[592] = GrammarNode(592, 9, "a", 2, Token.fstring)

_nodes[593] = GrammarNode(593, 8, "a", 2, Token.String)

_nodes[594] = GrammarNode(594, 7, "a", 2, Token.Bytes)

_nodes[595] = GrammarNode(595, 6, "a", 0, Token.Number)

_nodes[596] = GrammarNode(596, 5, "a", 0, Token.Name)

_nodes[597] = GrammarNode(597, 4, "A", 0, None)

_nodes[598] = GrammarNode(598, 23, "a", 0, Token.Rbrace)

_nodes[599] = GrammarNode(599, 22, "A", 3, None)

_nodes[600] = GrammarNode(600, 27, "a", 0, Token.dictorsetmaker)

_nodes[601] = GrammarNode(601, 21, "a", 0, Token.Lbrace)

_nodes[602] = GrammarNode(602, 3, "A", 0, None)

_nodes[603] = GrammarNode(603, 20, "a", 0, Token.Rsqb)

_nodes[604] = GrammarNode(604, 19, "A", 3, None)

_nodes[605] = GrammarNode(605, 26, "a", 0, Token.testlist_comp)

_nodes[606] = GrammarNode(606, 18, "a", 0, Token.Lsqb)

_nodes[607] = GrammarNode(607, 2, "A", 0, None)

_nodes[608] = GrammarNode(608, 17, "a", 0, Token.Rpar)

_nodes[609] = GrammarNode(609, 16, "F", 3, None)

_nodes[610] = GrammarNode(610, 25, "a", 0, Token.testlist_comp)

_nodes[611] = GrammarNode(611, 24, "a", 0, Token.yield_expr)

_nodes[612] = GrammarNode(612, 15, "a", 0, Token.Lpar)

_nodes[613] = GrammarNode(613, 1, "A", 0, None)

_nodes[614] = GrammarNode(614, 3, "F", 0, None)

_nodes[615] = GrammarNode(615, 7, "A", 0, None)

_nodes[616] = GrammarNode(616, 9, "A", 3, None)

_nodes[617] = GrammarNode(617, 12, "a", 0, Token.Comma)

_nodes[618] = GrammarNode(618, 8, "A", 1, None)

_nodes[619] = GrammarNode(619, 11, "F", 0, None)

_nodes[620] = GrammarNode(620, 14, "a", 0, Token.star_expr)

_nodes[621] = GrammarNode(621, 13, "a", 0, Token.test)

_nodes[622] = GrammarNode(622, 10, "a", 0, Token.Comma)

_nodes[623] = GrammarNode(623, 6, "a", 0, Token.comp_for)

_nodes[624] = GrammarNode(624, 2, "F", 0, None)

_nodes[625] = GrammarNode(625, 5, "a", 0, Token.star_expr)

_nodes[626] = GrammarNode(626, 4, "a", 0, Token.test)

_nodes[627] = GrammarNode(627, 1, "F", 0, None)

_nodes[628] = GrammarNode(628, 4, "A", 0, None)

_nodes[629] = GrammarNode(629, 12, "a", 0, Token.Name)

_nodes[630] = GrammarNode(630, 11, "a", 0, Token.Dot)

_nodes[631] = GrammarNode(631, 3, "A", 0, None)

_nodes[632] = GrammarNode(632, 10, "a", 0, Token.Rsqb)

_nodes[633] = GrammarNode(633, 9, "a", 0, Token.subscriptlist)

_nodes[634] = GrammarNode(634, 8, "a", 0, Token.Lsqb)

_nodes[635] = GrammarNode(635, 2, "A", 0, None)

_nodes[636] = GrammarNode(636, 7, "a", 0, Token.Rpar)

_nodes[637] = GrammarNode(637, 6, "A", 3, None)

_nodes[638] = GrammarNode(638, 13, "a", 0, Token.arglist)

_nodes[639] = GrammarNode(639, 5, "a", 0, Token.Lpar)

_nodes[640] = GrammarNode(640, 1, "A", 0, None)

_nodes[641] = GrammarNode(641, 4, "A", 3, None)

_nodes[642] = GrammarNode(642, 7, "a", 0, Token.Comma)

_nodes[643] = GrammarNode(643, 3, "A", 1, None)

_nodes[644] = GrammarNode(644, 6, "a", 0, Token.subscript)

_nodes[645] = GrammarNode(645, 5, "a", 0, Token.Comma)

_nodes[646] = GrammarNode(646, 2, "a", 0, Token.subscript)

_nodes[647] = GrammarNode(647, 1, "F", 0, None)

_nodes[648] = GrammarNode(648, 3, "A", 0, None)

_nodes[649] = GrammarNode(649, 7, "A", 3, None)

_nodes[650] = GrammarNode(650, 10, "a", 0, Token.sliceop)

_nodes[651] = GrammarNode(651, 6, "A", 3, None)

_nodes[652] = GrammarNode(652, 9, "a", 0, Token.test)

_nodes[653] = GrammarNode(653, 5, "a", 0, Token.Colon)

_nodes[654] = GrammarNode(654, 4, "A", 3, None)

_nodes[655] = GrammarNode(655, 8, "a", 0, Token.test)

_nodes[656] = GrammarNode(656, 2, "a", 0, Token.test)

_nodes[657] = GrammarNode(657, 1, "A", 0, None)

_nodes[658] = GrammarNode(658, 3, "A", 3, None)

_nodes[659] = GrammarNode(659, 4, "a", 0, Token.test)

_nodes[660] = GrammarNode(660, 2, "a", 0, Token.Colon)

_nodes[661] = GrammarNode(661, 1, "A", 0, None)

_nodes[662] = GrammarNode(662, 4, "A", 3, None)

_nodes[663] = GrammarNode(663, 9, "a", 0, Token.Comma)

_nodes[664] = GrammarNode(664, 3, "A", 1, None)

_nodes[665] = GrammarNode(665, 8, "F", 0, None)

_nodes[666] = GrammarNode(666, 11, "a", 0, Token.star_expr)

_nodes[667] = GrammarNode(667, 10, "a", 0, Token.expr)

_nodes[668] = GrammarNode(668, 7, "a", 0, Token.Comma)

_nodes[669] = GrammarNode(669, 2, "F", 0, None)

_nodes[670] = GrammarNode(670, 6, "a", 0, Token.star_expr)

_nodes[671] = GrammarNode(671, 5, "a", 0, Token.expr)

_nodes[672] = GrammarNode(672, 1, "A", 0, None)

_nodes[673] = GrammarNode(673, 4, "A", 3, None)

_nodes[674] = GrammarNode(674, 7, "a", 0, Token.Comma)

_nodes[675] = GrammarNode(675, 3, "A", 1, None)

_nodes[676] = GrammarNode(676, 6, "a", 0, Token.test)

_nodes[677] = GrammarNode(677, 5, "a", 0, Token.Comma)

_nodes[678] = GrammarNode(678, 2, "a", 0, Token.test)

_nodes[679] = GrammarNode(679, 1, "F", 0, None)

_nodes[680] = GrammarNode(680, 3, "A", 0, None)

_nodes[681] = GrammarNode(681, 7, "F", 0, None)

_nodes[682] = GrammarNode(682, 15, "A", 0, None)

_nodes[683] = GrammarNode(683, 24, "A", 3, None)

_nodes[684] = GrammarNode(684, 30, "a", 0, Token.Comma)

_nodes[685] = GrammarNode(685, 23, "A", 1, None)

_nodes[686] = GrammarNode(686, 29, "F", 0, None)

_nodes[687] = GrammarNode(687, 34, "a", 0, Token.star_expr)

_nodes[688] = GrammarNode(688, 33, "a", 0, Token.test)

_nodes[689] = GrammarNode(689, 28, "a", 0, Token.Comma)

_nodes[690] = GrammarNode(690, 14, "a", 0, Token.comp_for)

_nodes[691] = GrammarNode(691, 6, "F", 0, None)

_nodes[692] = GrammarNode(692, 13, "a", 0, Token.star_expr)

_nodes[693] = GrammarNode(693, 12, "a", 0, Token.test)

_nodes[694] = GrammarNode(694, 2, "A", 0, None)

_nodes[695] = GrammarNode(695, 5, "F", 0, None)

_nodes[696] = GrammarNode(696, 11, "A", 0, None)

_nodes[697] = GrammarNode(697, 22, "A", 3, None)

_nodes[698] = GrammarNode(698, 27, "a", 0, Token.Comma)

_nodes[699] = GrammarNode(699, 21, "A", 1, None)

_nodes[700] = GrammarNode(700, 26, "F", 0, None)

_nodes[701] = GrammarNode(701, 32, "A", 0, None)

_nodes[702] = GrammarNode(702, 39, "a", 0, Token.expr)

_nodes[703] = GrammarNode(703, 38, "a", 0, Token.Doublestar)

_nodes[704] = GrammarNode(704, 31, "A", 0, None)

_nodes[705] = GrammarNode(705, 37, "a", 0, Token.test)

_nodes[706] = GrammarNode(706, 36, "a", 0, Token.Colon)

_nodes[707] = GrammarNode(707, 35, "a", 0, Token.test)

_nodes[708] = GrammarNode(708, 25, "a", 0, Token.Comma)

_nodes[709] = GrammarNode(709, 10, "a", 0, Token.comp_for)

_nodes[710] = GrammarNode(710, 4, "F", 0, None)

_nodes[711] = GrammarNode(711, 9, "A", 0, None)

_nodes[712] = GrammarNode(712, 20, "a", 0, Token.expr)

_nodes[713] = GrammarNode(713, 19, "a", 0, Token.Doublestar)

_nodes[714] = GrammarNode(714, 8, "A", 0, None)

_nodes[715] = GrammarNode(715, 18, "a", 0, Token.test)

_nodes[716] = GrammarNode(716, 17, "a", 0, Token.Colon)

_nodes[717] = GrammarNode(717, 16, "a", 0, Token.test)

_nodes[718] = GrammarNode(718, 1, "A", 0, None)

_nodes[719] = GrammarNode(719, 6, "a", 0, Token.suite)

_nodes[720] = GrammarNode(720, 5, "a", 0, Token.Colon)

_nodes[721] = GrammarNode(721, 4, "A", 3, None)

_nodes[722] = GrammarNode(722, 9, "a", 0, Token.Rpar)

_nodes[723] = GrammarNode(723, 8, "A", 3, None)

_nodes[724] = GrammarNode(724, 10, "a", 0, Token.arglist)

_nodes[725] = GrammarNode(725, 7, "a", 0, Token.Lpar)

_nodes[726] = GrammarNode(726, 3, "a", 0, Token.Name)

_nodes[727] = GrammarNode(727, 2, "a", 0, Token.KW_class)

_nodes[728] = GrammarNode(728, 1, "A", 0, None)

_nodes[729] = GrammarNode(729, 4, "A", 3, None)

_nodes[730] = GrammarNode(730, 7, "a", 0, Token.Comma)

_nodes[731] = GrammarNode(731, 3, "A", 1, None)

_nodes[732] = GrammarNode(732, 6, "a", 0, Token.argument)

_nodes[733] = GrammarNode(733, 5, "a", 0, Token.Comma)

_nodes[734] = GrammarNode(734, 2, "a", 0, Token.argument)

_nodes[735] = GrammarNode(735, 1, "F", 0, None)

_nodes[736] = GrammarNode(736, 5, "A", 0, None)

_nodes[737] = GrammarNode(737, 14, "a", 0, Token.test)

_nodes[738] = GrammarNode(738, 13, "a", 0, Token.Star)

_nodes[739] = GrammarNode(739, 4, "A", 0, None)

_nodes[740] = GrammarNode(740, 12, "a", 0, Token.test)

_nodes[741] = GrammarNode(741, 11, "a", 0, Token.Doublestar)

_nodes[742] = GrammarNode(742, 3, "A", 0, None)

_nodes[743] = GrammarNode(743, 10, "a", 0, Token.test)

_nodes[744] = GrammarNode(744, 9, "a", 0, Token.Equal)

_nodes[745] = GrammarNode(745, 8, "a", 0, Token.test)

_nodes[746] = GrammarNode(746, 2, "A", 0, None)

_nodes[747] = GrammarNode(747, 7, "A", 3, None)

_nodes[748] = GrammarNode(748, 15, "a", 0, Token.comp_for)

_nodes[749] = GrammarNode(749, 6, "a", 0, Token.test)

_nodes[750] = GrammarNode(750, 1, "F", 0, None)

_nodes[751] = GrammarNode(751, 3, "a", 0, Token.comp_if)

_nodes[752] = GrammarNode(752, 2, "a", 0, Token.comp_for)

_nodes[753] = GrammarNode(753, 1, "A", 0, None)

_nodes[754] = GrammarNode(754, 6, "A", 3, None)

_nodes[755] = GrammarNode(755, 7, "a", 0, Token.comp_iter)

_nodes[756] = GrammarNode(756, 5, "a", 0, Token.or_test)

_nodes[757] = GrammarNode(757, 4, "a", 0, Token.KW_in)

_nodes[758] = GrammarNode(758, 3, "a", 0, Token.exprlist)

_nodes[759] = GrammarNode(759, 2, "a", 0, Token.KW_for)

_nodes[760] = GrammarNode(760, 1, "A", 0, None)

_nodes[761] = GrammarNode(761, 3, "a", 0, Token.sync_comp_for)

_nodes[762] = GrammarNode(762, 2, "A", 3, None)

_nodes[763] = GrammarNode(763, 4, "a", 0, Token.KW_async)

_nodes[764] = GrammarNode(764, 1, "A", 0, None)

_nodes[765] = GrammarNode(765, 4, "A", 3, None)

_nodes[766] = GrammarNode(766, 5, "a", 0, Token.comp_iter)

_nodes[767] = GrammarNode(767, 3, "a", 0, Token.test_nocond)

_nodes[768] = GrammarNode(768, 2, "a", 0, Token.KW_if)

_nodes[769] = GrammarNode(769, 1, "A", 0, None)

_nodes[770] = GrammarNode(770, 2, "a", 0, Token.Name)

_nodes[771] = GrammarNode(771, 1, "A", 0, None)

_nodes[772] = GrammarNode(772, 3, "A", 3, None)

_nodes[773] = GrammarNode(773, 4, "a", 0, Token.yield_arg)

_nodes[774] = GrammarNode(774, 2, "a", 0, Token.KW_yield)

_nodes[775] = GrammarNode(775, 1, "F", 0, None)

_nodes[776] = GrammarNode(776, 3, "a", 0, Token.testlist)

_nodes[777] = GrammarNode(777, 2, "A", 0, None)

_nodes[778] = GrammarNode(778, 5, "a", 0, Token.test)

_nodes[779] = GrammarNode(779, 4, "a", 0, Token.KW_from)

_nodes[780] = GrammarNode(780, 0, "s", 0, Token.NULLTOKEN)


# Link fathers and children


_nodes[0].children = [_nodes[i] for i in [5, 4, 1]]


_nodes[1].father = _nodes[0]


_nodes[1].children = [_nodes[i] for i in [3, 2]]


_nodes[2].father = _nodes[1]


_nodes[3].father = _nodes[1]


_nodes[4].father = _nodes[0]


_nodes[5].father = _nodes[0]


_nodes[6].children = [_nodes[i] for i in [8, 7]]


_nodes[7].father = _nodes[6]


_nodes[8].father = _nodes[6]


_nodes[8].children = [_nodes[i] for i in [10, 9]]


_nodes[9].father = _nodes[8]


_nodes[10].father = _nodes[8]


_nodes[11].children = [_nodes[i] for i in [14, 13, 12]]


_nodes[12].father = _nodes[11]


_nodes[13].father = _nodes[11]


_nodes[14].father = _nodes[11]


_nodes[15].children = [_nodes[i] for i in [23, 22, 17, 16]]


_nodes[16].father = _nodes[15]


_nodes[17].father = _nodes[15]


_nodes[17].children = [_nodes[i] for i in [21, 19, 18]]


_nodes[18].father = _nodes[17]


_nodes[19].father = _nodes[17]


_nodes[19].children = [_nodes[i] for i in [20]]


_nodes[20].father = _nodes[19]


_nodes[21].father = _nodes[17]


_nodes[22].father = _nodes[15]


_nodes[23].father = _nodes[15]


_nodes[24].children = [_nodes[i] for i in [25]]


_nodes[25].father = _nodes[24]


_nodes[26].children = [_nodes[i] for i in [31, 27]]


_nodes[27].father = _nodes[26]


_nodes[27].children = [_nodes[i] for i in [30, 29, 28]]


_nodes[28].father = _nodes[27]


_nodes[29].father = _nodes[27]


_nodes[30].father = _nodes[27]


_nodes[31].father = _nodes[26]


_nodes[32].children = [_nodes[i] for i in [34, 33]]


_nodes[33].father = _nodes[32]


_nodes[34].father = _nodes[32]


_nodes[35].children = [_nodes[i] for i in [43, 42, 41, 38, 37, 36]]


_nodes[36].father = _nodes[35]


_nodes[37].father = _nodes[35]


_nodes[38].father = _nodes[35]


_nodes[38].children = [_nodes[i] for i in [40, 39]]


_nodes[39].father = _nodes[38]


_nodes[40].father = _nodes[38]


_nodes[41].father = _nodes[35]


_nodes[42].father = _nodes[35]


_nodes[43].father = _nodes[35]


_nodes[44].children = [_nodes[i] for i in [48, 46, 45]]


_nodes[45].father = _nodes[44]


_nodes[46].father = _nodes[44]


_nodes[46].children = [_nodes[i] for i in [47]]


_nodes[47].father = _nodes[46]


_nodes[48].father = _nodes[44]


_nodes[49].children = [_nodes[i] for i in [72, 55, 50]]


_nodes[50].father = _nodes[49]


_nodes[50].children = [_nodes[i] for i in [54, 53, 51]]


_nodes[51].father = _nodes[50]


_nodes[51].children = [_nodes[i] for i in [52]]


_nodes[52].father = _nodes[51]


_nodes[53].father = _nodes[50]


_nodes[54].father = _nodes[50]


_nodes[55].father = _nodes[49]


_nodes[55].children = [_nodes[i] for i in [71, 69, 63, 56]]


_nodes[56].father = _nodes[55]


_nodes[56].children = [_nodes[i] for i in [62, 57]]


_nodes[57].father = _nodes[56]


_nodes[57].children = [_nodes[i] for i in [61, 60, 58]]


_nodes[58].father = _nodes[57]


_nodes[58].children = [_nodes[i] for i in [59]]


_nodes[59].father = _nodes[58]


_nodes[60].father = _nodes[57]


_nodes[61].father = _nodes[57]


_nodes[62].father = _nodes[56]


_nodes[63].father = _nodes[55]


_nodes[63].children = [_nodes[i] for i in [68, 67, 64]]


_nodes[64].father = _nodes[63]


_nodes[64].children = [_nodes[i] for i in [66, 65]]


_nodes[65].father = _nodes[64]


_nodes[66].father = _nodes[64]


_nodes[67].father = _nodes[63]


_nodes[68].father = _nodes[63]


_nodes[69].father = _nodes[55]


_nodes[69].children = [_nodes[i] for i in [70]]


_nodes[70].father = _nodes[69]


_nodes[71].father = _nodes[55]


_nodes[72].father = _nodes[49]


_nodes[72].children = [_nodes[i] for i in [107, 104, 98, 73]]


_nodes[73].father = _nodes[72]


_nodes[73].children = [_nodes[i] for i in [97, 74]]


_nodes[74].father = _nodes[73]


_nodes[74].children = [_nodes[i] for i in [80, 75]]


_nodes[75].father = _nodes[74]


_nodes[75].children = [_nodes[i] for i in [79, 78, 76]]


_nodes[76].father = _nodes[75]


_nodes[76].children = [_nodes[i] for i in [77]]


_nodes[77].father = _nodes[76]


_nodes[78].father = _nodes[75]


_nodes[79].father = _nodes[75]


_nodes[80].father = _nodes[74]


_nodes[80].children = [_nodes[i] for i in [96, 94, 88, 81]]


_nodes[81].father = _nodes[80]


_nodes[81].children = [_nodes[i] for i in [87, 82]]


_nodes[82].father = _nodes[81]


_nodes[82].children = [_nodes[i] for i in [86, 85, 83]]


_nodes[83].father = _nodes[82]


_nodes[83].children = [_nodes[i] for i in [84]]


_nodes[84].father = _nodes[83]


_nodes[85].father = _nodes[82]


_nodes[86].father = _nodes[82]


_nodes[87].father = _nodes[81]


_nodes[88].father = _nodes[80]


_nodes[88].children = [_nodes[i] for i in [93, 92, 89]]


_nodes[89].father = _nodes[88]


_nodes[89].children = [_nodes[i] for i in [91, 90]]


_nodes[90].father = _nodes[89]


_nodes[91].father = _nodes[89]


_nodes[92].father = _nodes[88]


_nodes[93].father = _nodes[88]


_nodes[94].father = _nodes[80]


_nodes[94].children = [_nodes[i] for i in [95]]


_nodes[95].father = _nodes[94]


_nodes[96].father = _nodes[80]


_nodes[97].father = _nodes[73]


_nodes[98].father = _nodes[72]


_nodes[98].children = [_nodes[i] for i in [103, 102, 99]]


_nodes[99].father = _nodes[98]


_nodes[99].children = [_nodes[i] for i in [101, 100]]


_nodes[100].father = _nodes[99]


_nodes[101].father = _nodes[99]


_nodes[102].father = _nodes[98]


_nodes[103].father = _nodes[98]


_nodes[104].father = _nodes[72]


_nodes[104].children = [_nodes[i] for i in [106, 105]]


_nodes[105].father = _nodes[104]


_nodes[106].father = _nodes[104]


_nodes[107].father = _nodes[72]


_nodes[108].children = [_nodes[i] for i in [112, 109]]


_nodes[109].father = _nodes[108]


_nodes[109].children = [_nodes[i] for i in [111, 110]]


_nodes[110].father = _nodes[109]


_nodes[111].father = _nodes[109]


_nodes[112].father = _nodes[108]


_nodes[113].children = [_nodes[i] for i in [136, 119, 114]]


_nodes[114].father = _nodes[113]


_nodes[114].children = [_nodes[i] for i in [118, 117, 115]]


_nodes[115].father = _nodes[114]


_nodes[115].children = [_nodes[i] for i in [116]]


_nodes[116].father = _nodes[115]


_nodes[117].father = _nodes[114]


_nodes[118].father = _nodes[114]


_nodes[119].father = _nodes[113]


_nodes[119].children = [_nodes[i] for i in [135, 133, 127, 120]]


_nodes[120].father = _nodes[119]


_nodes[120].children = [_nodes[i] for i in [126, 121]]


_nodes[121].father = _nodes[120]


_nodes[121].children = [_nodes[i] for i in [125, 124, 122]]


_nodes[122].father = _nodes[121]


_nodes[122].children = [_nodes[i] for i in [123]]


_nodes[123].father = _nodes[122]


_nodes[124].father = _nodes[121]


_nodes[125].father = _nodes[121]


_nodes[126].father = _nodes[120]


_nodes[127].father = _nodes[119]


_nodes[127].children = [_nodes[i] for i in [132, 131, 128]]


_nodes[128].father = _nodes[127]


_nodes[128].children = [_nodes[i] for i in [130, 129]]


_nodes[129].father = _nodes[128]


_nodes[130].father = _nodes[128]


_nodes[131].father = _nodes[127]


_nodes[132].father = _nodes[127]


_nodes[133].father = _nodes[119]


_nodes[133].children = [_nodes[i] for i in [134]]


_nodes[134].father = _nodes[133]


_nodes[135].father = _nodes[119]


_nodes[136].father = _nodes[113]


_nodes[136].children = [_nodes[i] for i in [171, 168, 162, 137]]


_nodes[137].father = _nodes[136]


_nodes[137].children = [_nodes[i] for i in [161, 138]]


_nodes[138].father = _nodes[137]


_nodes[138].children = [_nodes[i] for i in [144, 139]]


_nodes[139].father = _nodes[138]


_nodes[139].children = [_nodes[i] for i in [143, 142, 140]]


_nodes[140].father = _nodes[139]


_nodes[140].children = [_nodes[i] for i in [141]]


_nodes[141].father = _nodes[140]


_nodes[142].father = _nodes[139]


_nodes[143].father = _nodes[139]


_nodes[144].father = _nodes[138]


_nodes[144].children = [_nodes[i] for i in [160, 158, 152, 145]]


_nodes[145].father = _nodes[144]


_nodes[145].children = [_nodes[i] for i in [151, 146]]


_nodes[146].father = _nodes[145]


_nodes[146].children = [_nodes[i] for i in [150, 149, 147]]


_nodes[147].father = _nodes[146]


_nodes[147].children = [_nodes[i] for i in [148]]


_nodes[148].father = _nodes[147]


_nodes[149].father = _nodes[146]


_nodes[150].father = _nodes[146]


_nodes[151].father = _nodes[145]


_nodes[152].father = _nodes[144]


_nodes[152].children = [_nodes[i] for i in [157, 156, 153]]


_nodes[153].father = _nodes[152]


_nodes[153].children = [_nodes[i] for i in [155, 154]]


_nodes[154].father = _nodes[153]


_nodes[155].father = _nodes[153]


_nodes[156].father = _nodes[152]


_nodes[157].father = _nodes[152]


_nodes[158].father = _nodes[144]


_nodes[158].children = [_nodes[i] for i in [159]]


_nodes[159].father = _nodes[158]


_nodes[160].father = _nodes[144]


_nodes[161].father = _nodes[137]


_nodes[162].father = _nodes[136]


_nodes[162].children = [_nodes[i] for i in [167, 166, 163]]


_nodes[163].father = _nodes[162]


_nodes[163].children = [_nodes[i] for i in [165, 164]]


_nodes[164].father = _nodes[163]


_nodes[165].father = _nodes[163]


_nodes[166].father = _nodes[162]


_nodes[167].father = _nodes[162]


_nodes[168].father = _nodes[136]


_nodes[168].children = [_nodes[i] for i in [170, 169]]


_nodes[169].father = _nodes[168]


_nodes[170].father = _nodes[168]


_nodes[171].father = _nodes[136]


_nodes[172].children = [_nodes[i] for i in [173]]


_nodes[173].father = _nodes[172]


_nodes[174].children = [_nodes[i] for i in [176, 175]]


_nodes[175].father = _nodes[174]


_nodes[176].father = _nodes[174]


_nodes[177].children = [_nodes[i] for i in [184, 181, 179, 178]]


_nodes[178].father = _nodes[177]


_nodes[179].father = _nodes[177]


_nodes[179].children = [_nodes[i] for i in [180]]


_nodes[180].father = _nodes[179]


_nodes[181].father = _nodes[177]


_nodes[181].children = [_nodes[i] for i in [183, 182]]


_nodes[182].father = _nodes[181]


_nodes[183].father = _nodes[181]


_nodes[184].father = _nodes[177]


_nodes[185].children = [_nodes[i] for i in [193, 192, 191, 190, 189, 188, 187, 186]]


_nodes[186].father = _nodes[185]


_nodes[187].father = _nodes[185]


_nodes[188].father = _nodes[185]


_nodes[189].father = _nodes[185]


_nodes[190].father = _nodes[185]


_nodes[191].father = _nodes[185]


_nodes[192].father = _nodes[185]


_nodes[193].father = _nodes[185]


_nodes[194].children = [_nodes[i] for i in [207, 195]]


_nodes[195].father = _nodes[194]


_nodes[195].children = [_nodes[i] for i in [206, 201, 196]]


_nodes[196].father = _nodes[195]


_nodes[196].children = [_nodes[i] for i in [200, 197]]


_nodes[197].father = _nodes[196]


_nodes[197].children = [_nodes[i] for i in [199, 198]]


_nodes[198].father = _nodes[197]


_nodes[199].father = _nodes[197]


_nodes[200].father = _nodes[196]


_nodes[201].father = _nodes[195]


_nodes[201].children = [_nodes[i] for i in [205, 202]]


_nodes[202].father = _nodes[201]


_nodes[202].children = [_nodes[i] for i in [204, 203]]


_nodes[203].father = _nodes[202]


_nodes[204].father = _nodes[202]


_nodes[205].father = _nodes[201]


_nodes[206].father = _nodes[195]


_nodes[207].father = _nodes[194]


_nodes[208].children = [_nodes[i] for i in [213, 212, 209]]


_nodes[209].father = _nodes[208]


_nodes[209].children = [_nodes[i] for i in [211, 210]]


_nodes[210].father = _nodes[209]


_nodes[211].father = _nodes[209]


_nodes[212].father = _nodes[208]


_nodes[213].father = _nodes[208]


_nodes[214].children = [_nodes[i] for i in [222, 217, 215]]


_nodes[215].father = _nodes[214]


_nodes[215].children = [_nodes[i] for i in [216]]


_nodes[216].father = _nodes[215]


_nodes[217].father = _nodes[214]


_nodes[217].children = [_nodes[i] for i in [221, 218]]


_nodes[218].father = _nodes[217]


_nodes[218].children = [_nodes[i] for i in [220, 219]]


_nodes[219].father = _nodes[218]


_nodes[220].father = _nodes[218]


_nodes[221].father = _nodes[217]


_nodes[222].father = _nodes[214]


_nodes[222].children = [_nodes[i] for i in [224, 223]]


_nodes[223].father = _nodes[222]


_nodes[224].father = _nodes[222]


_nodes[225].children = [_nodes[i] for i in [238, 237, 236, 235, 234, 233, 232, 231, 230, 229, 228, 227, 226]]


_nodes[226].father = _nodes[225]


_nodes[227].father = _nodes[225]


_nodes[228].father = _nodes[225]


_nodes[229].father = _nodes[225]


_nodes[230].father = _nodes[225]


_nodes[231].father = _nodes[225]


_nodes[232].father = _nodes[225]


_nodes[233].father = _nodes[225]


_nodes[234].father = _nodes[225]


_nodes[235].father = _nodes[225]


_nodes[236].father = _nodes[225]


_nodes[237].father = _nodes[225]


_nodes[238].father = _nodes[225]


_nodes[239].children = [_nodes[i] for i in [241, 240]]


_nodes[240].father = _nodes[239]


_nodes[241].father = _nodes[239]


_nodes[242].children = [_nodes[i] for i in [243]]


_nodes[243].father = _nodes[242]


_nodes[244].children = [_nodes[i] for i in [249, 248, 247, 246, 245]]


_nodes[245].father = _nodes[244]


_nodes[246].father = _nodes[244]


_nodes[247].father = _nodes[244]


_nodes[248].father = _nodes[244]


_nodes[249].father = _nodes[244]


_nodes[250].children = [_nodes[i] for i in [251]]


_nodes[251].father = _nodes[250]


_nodes[252].children = [_nodes[i] for i in [253]]


_nodes[253].father = _nodes[252]


_nodes[254].children = [_nodes[i] for i in [257, 255]]


_nodes[255].father = _nodes[254]


_nodes[255].children = [_nodes[i] for i in [256]]


_nodes[256].father = _nodes[255]


_nodes[257].father = _nodes[254]


_nodes[258].children = [_nodes[i] for i in [259]]


_nodes[259].father = _nodes[258]


_nodes[260].children = [_nodes[i] for i in [266, 261]]


_nodes[261].father = _nodes[260]


_nodes[261].children = [_nodes[i] for i in [265, 262]]


_nodes[262].father = _nodes[261]


_nodes[262].children = [_nodes[i] for i in [264, 263]]


_nodes[263].father = _nodes[262]


_nodes[264].father = _nodes[262]


_nodes[265].father = _nodes[261]


_nodes[266].father = _nodes[260]


_nodes[267].children = [_nodes[i] for i in [269, 268]]


_nodes[268].father = _nodes[267]


_nodes[269].father = _nodes[267]


_nodes[270].children = [_nodes[i] for i in [272, 271]]


_nodes[271].father = _nodes[270]


_nodes[272].father = _nodes[270]


_nodes[273].children = [_nodes[i] for i in [291, 282, 281, 274]]


_nodes[274].father = _nodes[273]


_nodes[274].children = [_nodes[i] for i in [280, 276, 275]]


_nodes[275].father = _nodes[274]


_nodes[276].father = _nodes[274]


_nodes[276].children = [_nodes[i] for i in [279, 278, 277]]


_nodes[277].father = _nodes[276]


_nodes[278].father = _nodes[276]


_nodes[279].father = _nodes[276]


_nodes[280].father = _nodes[274]


_nodes[281].father = _nodes[273]


_nodes[282].father = _nodes[273]


_nodes[282].children = [_nodes[i] for i in [286, 283]]


_nodes[283].father = _nodes[282]


_nodes[283].children = [_nodes[i] for i in [285, 284]]


_nodes[284].father = _nodes[283]


_nodes[285].father = _nodes[283]


_nodes[286].father = _nodes[282]


_nodes[286].children = [_nodes[i] for i in [288, 287]]


_nodes[287].father = _nodes[286]


_nodes[288].father = _nodes[286]


_nodes[288].children = [_nodes[i] for i in [290, 289]]


_nodes[289].father = _nodes[288]


_nodes[290].father = _nodes[288]


_nodes[291].father = _nodes[273]


_nodes[292].children = [_nodes[i] for i in [296, 293]]


_nodes[293].father = _nodes[292]


_nodes[293].children = [_nodes[i] for i in [295, 294]]


_nodes[294].father = _nodes[293]


_nodes[295].father = _nodes[293]


_nodes[296].father = _nodes[292]


_nodes[297].children = [_nodes[i] for i in [301, 298]]


_nodes[298].father = _nodes[297]


_nodes[298].children = [_nodes[i] for i in [300, 299]]


_nodes[299].father = _nodes[298]


_nodes[300].father = _nodes[298]


_nodes[301].father = _nodes[297]


_nodes[302].children = [_nodes[i] for i in [308, 305, 303]]


_nodes[303].father = _nodes[302]


_nodes[303].children = [_nodes[i] for i in [304]]


_nodes[304].father = _nodes[303]


_nodes[305].father = _nodes[302]


_nodes[305].children = [_nodes[i] for i in [307, 306]]


_nodes[306].father = _nodes[305]


_nodes[307].father = _nodes[305]


_nodes[308].father = _nodes[302]


_nodes[309].children = [_nodes[i] for i in [313, 310]]


_nodes[310].father = _nodes[309]


_nodes[310].children = [_nodes[i] for i in [312, 311]]


_nodes[311].father = _nodes[310]


_nodes[312].father = _nodes[310]


_nodes[313].father = _nodes[309]


_nodes[314].children = [_nodes[i] for i in [318, 315]]


_nodes[315].father = _nodes[314]


_nodes[315].children = [_nodes[i] for i in [317, 316]]


_nodes[316].father = _nodes[315]


_nodes[317].father = _nodes[315]


_nodes[318].father = _nodes[314]


_nodes[319].children = [_nodes[i] for i in [324, 323, 320]]


_nodes[320].father = _nodes[319]


_nodes[320].children = [_nodes[i] for i in [322, 321]]


_nodes[321].father = _nodes[320]


_nodes[322].father = _nodes[320]


_nodes[323].father = _nodes[319]


_nodes[324].father = _nodes[319]


_nodes[325].children = [_nodes[i] for i in [330, 329, 326]]


_nodes[326].father = _nodes[325]


_nodes[326].children = [_nodes[i] for i in [328, 327]]


_nodes[327].father = _nodes[326]


_nodes[328].father = _nodes[326]


_nodes[329].father = _nodes[325]


_nodes[330].father = _nodes[325]


_nodes[331].children = [_nodes[i] for i in [336, 335, 332]]


_nodes[332].father = _nodes[331]


_nodes[332].children = [_nodes[i] for i in [334, 333]]


_nodes[333].father = _nodes[332]


_nodes[334].father = _nodes[332]


_nodes[335].father = _nodes[331]


_nodes[336].father = _nodes[331]


_nodes[337].children = [_nodes[i] for i in [346, 345, 344, 343, 342, 341, 340, 339, 338]]


_nodes[338].father = _nodes[337]


_nodes[339].father = _nodes[337]


_nodes[340].father = _nodes[337]


_nodes[341].father = _nodes[337]


_nodes[342].father = _nodes[337]


_nodes[343].father = _nodes[337]


_nodes[344].father = _nodes[337]


_nodes[345].father = _nodes[337]


_nodes[346].father = _nodes[337]


_nodes[347].children = [_nodes[i] for i in [352, 348]]


_nodes[348].father = _nodes[347]


_nodes[348].children = [_nodes[i] for i in [351, 350, 349]]


_nodes[349].father = _nodes[348]


_nodes[350].father = _nodes[348]


_nodes[351].father = _nodes[348]


_nodes[352].father = _nodes[347]


_nodes[353].children = [_nodes[i] for i in [366, 365, 364, 363, 358, 354]]


_nodes[354].father = _nodes[353]


_nodes[354].children = [_nodes[i] for i in [357, 356, 355]]


_nodes[355].father = _nodes[354]


_nodes[356].father = _nodes[354]


_nodes[357].father = _nodes[354]


_nodes[358].father = _nodes[353]


_nodes[358].children = [_nodes[i] for i in [362, 361, 360, 359]]


_nodes[359].father = _nodes[358]


_nodes[360].father = _nodes[358]


_nodes[361].father = _nodes[358]


_nodes[362].father = _nodes[358]


_nodes[363].father = _nodes[353]


_nodes[364].father = _nodes[353]


_nodes[365].father = _nodes[353]


_nodes[366].father = _nodes[353]


_nodes[367].children = [_nodes[i] for i in [375, 374, 373, 372, 368]]


_nodes[368].father = _nodes[367]


_nodes[368].children = [_nodes[i] for i in [371, 370, 369]]


_nodes[369].father = _nodes[368]


_nodes[370].father = _nodes[368]


_nodes[371].father = _nodes[368]


_nodes[372].father = _nodes[367]


_nodes[373].father = _nodes[367]


_nodes[374].father = _nodes[367]


_nodes[375].father = _nodes[367]


_nodes[376].children = [_nodes[i] for i in [386, 385, 384, 383, 382, 381, 377]]


_nodes[377].father = _nodes[376]


_nodes[377].children = [_nodes[i] for i in [380, 379, 378]]


_nodes[378].father = _nodes[377]


_nodes[379].father = _nodes[377]


_nodes[380].father = _nodes[377]


_nodes[381].father = _nodes[376]


_nodes[382].father = _nodes[376]


_nodes[383].father = _nodes[376]


_nodes[384].father = _nodes[376]


_nodes[385].father = _nodes[376]


_nodes[386].father = _nodes[376]


_nodes[387].children = [_nodes[i] for i in [408, 407, 406, 388]]


_nodes[388].father = _nodes[387]


_nodes[388].children = [_nodes[i] for i in [393, 389]]


_nodes[389].father = _nodes[388]


_nodes[389].children = [_nodes[i] for i in [392, 391, 390]]


_nodes[390].father = _nodes[389]


_nodes[391].father = _nodes[389]


_nodes[392].father = _nodes[389]


_nodes[393].father = _nodes[388]


_nodes[393].children = [_nodes[i] for i in [402, 398, 394]]


_nodes[394].father = _nodes[393]


_nodes[394].children = [_nodes[i] for i in [397, 396, 395]]


_nodes[395].father = _nodes[394]


_nodes[396].father = _nodes[394]


_nodes[397].father = _nodes[394]


_nodes[398].father = _nodes[393]


_nodes[398].children = [_nodes[i] for i in [401, 400, 399]]


_nodes[399].father = _nodes[398]


_nodes[400].father = _nodes[398]


_nodes[401].father = _nodes[398]


_nodes[402].father = _nodes[393]


_nodes[402].children = [_nodes[i] for i in [405, 404, 403]]


_nodes[403].father = _nodes[402]


_nodes[404].father = _nodes[402]


_nodes[405].father = _nodes[402]


_nodes[406].father = _nodes[387]


_nodes[407].father = _nodes[387]


_nodes[408].father = _nodes[387]


_nodes[409].children = [_nodes[i] for i in [416, 415, 412, 411, 410]]


_nodes[410].father = _nodes[409]


_nodes[411].father = _nodes[409]


_nodes[412].father = _nodes[409]


_nodes[412].children = [_nodes[i] for i in [414, 413]]


_nodes[413].father = _nodes[412]


_nodes[414].father = _nodes[412]


_nodes[415].father = _nodes[409]


_nodes[416].father = _nodes[409]


_nodes[417].children = [_nodes[i] for i in [421, 418]]


_nodes[418].father = _nodes[417]


_nodes[418].children = [_nodes[i] for i in [420, 419]]


_nodes[419].father = _nodes[418]


_nodes[420].father = _nodes[418]


_nodes[421].father = _nodes[417]


_nodes[422].children = [_nodes[i] for i in [428, 423]]


_nodes[423].father = _nodes[422]


_nodes[423].children = [_nodes[i] for i in [427, 424]]


_nodes[424].father = _nodes[423]


_nodes[424].children = [_nodes[i] for i in [426, 425]]


_nodes[425].father = _nodes[424]


_nodes[426].father = _nodes[424]


_nodes[427].father = _nodes[423]


_nodes[428].father = _nodes[422]


_nodes[429].children = [_nodes[i] for i in [435, 430]]


_nodes[430].father = _nodes[429]


_nodes[430].children = [_nodes[i] for i in [434, 433, 432, 431]]


_nodes[431].father = _nodes[430]


_nodes[432].father = _nodes[430]


_nodes[433].father = _nodes[430]


_nodes[434].father = _nodes[430]


_nodes[435].father = _nodes[429]


_nodes[436].children = [_nodes[i] for i in [440, 437]]


_nodes[437].father = _nodes[436]


_nodes[437].children = [_nodes[i] for i in [439, 438]]


_nodes[438].father = _nodes[437]


_nodes[439].father = _nodes[437]


_nodes[440].father = _nodes[436]


_nodes[441].children = [_nodes[i] for i in [443, 442]]


_nodes[442].father = _nodes[441]


_nodes[443].father = _nodes[441]


_nodes[443].children = [_nodes[i] for i in [449, 444]]


_nodes[444].father = _nodes[443]


_nodes[444].children = [_nodes[i] for i in [448, 447, 446, 445]]


_nodes[445].father = _nodes[444]


_nodes[446].father = _nodes[444]


_nodes[447].father = _nodes[444]


_nodes[448].father = _nodes[444]


_nodes[449].father = _nodes[443]


_nodes[450].children = [_nodes[i] for i in [452, 451]]


_nodes[451].father = _nodes[450]


_nodes[452].father = _nodes[450]


_nodes[453].children = [_nodes[i] for i in [458, 456, 455, 454]]


_nodes[454].father = _nodes[453]


_nodes[455].father = _nodes[453]


_nodes[456].father = _nodes[453]


_nodes[456].children = [_nodes[i] for i in [457]]


_nodes[457].father = _nodes[456]


_nodes[458].father = _nodes[453]


_nodes[459].children = [_nodes[i] for i in [464, 462, 461, 460]]


_nodes[460].father = _nodes[459]


_nodes[461].father = _nodes[459]


_nodes[462].father = _nodes[459]


_nodes[462].children = [_nodes[i] for i in [463]]


_nodes[463].father = _nodes[462]


_nodes[464].father = _nodes[459]


_nodes[465].children = [_nodes[i] for i in [469, 466]]


_nodes[466].father = _nodes[465]


_nodes[466].children = [_nodes[i] for i in [468, 467]]


_nodes[467].father = _nodes[466]


_nodes[468].father = _nodes[466]


_nodes[469].father = _nodes[465]


_nodes[470].children = [_nodes[i] for i in [474, 471]]


_nodes[471].father = _nodes[470]


_nodes[471].children = [_nodes[i] for i in [473, 472]]


_nodes[472].father = _nodes[471]


_nodes[473].father = _nodes[471]


_nodes[474].father = _nodes[470]


_nodes[475].children = [_nodes[i] for i in [477, 476]]


_nodes[476].father = _nodes[475]


_nodes[477].father = _nodes[475]


_nodes[477].children = [_nodes[i] for i in [479, 478]]


_nodes[478].father = _nodes[477]


_nodes[479].father = _nodes[477]


_nodes[480].children = [_nodes[i] for i in [484, 481]]


_nodes[481].father = _nodes[480]


_nodes[481].children = [_nodes[i] for i in [483, 482]]


_nodes[482].father = _nodes[481]


_nodes[483].father = _nodes[481]


_nodes[484].father = _nodes[480]


_nodes[485].children = [_nodes[i] for i in [500, 499, 498, 497, 496, 495, 494, 493, 490, 489, 486]]


_nodes[486].father = _nodes[485]


_nodes[486].children = [_nodes[i] for i in [488, 487]]


_nodes[487].father = _nodes[486]


_nodes[488].father = _nodes[486]


_nodes[489].father = _nodes[485]


_nodes[490].father = _nodes[485]


_nodes[490].children = [_nodes[i] for i in [492, 491]]


_nodes[491].father = _nodes[490]


_nodes[492].father = _nodes[490]


_nodes[493].father = _nodes[485]


_nodes[494].father = _nodes[485]


_nodes[495].father = _nodes[485]


_nodes[496].father = _nodes[485]


_nodes[497].father = _nodes[485]


_nodes[498].father = _nodes[485]


_nodes[499].father = _nodes[485]


_nodes[500].father = _nodes[485]


_nodes[501].children = [_nodes[i] for i in [503, 502]]


_nodes[502].father = _nodes[501]


_nodes[503].father = _nodes[501]


_nodes[504].children = [_nodes[i] for i in [508, 505]]


_nodes[505].father = _nodes[504]


_nodes[505].children = [_nodes[i] for i in [507, 506]]


_nodes[506].father = _nodes[505]


_nodes[507].father = _nodes[505]


_nodes[508].father = _nodes[504]


_nodes[509].children = [_nodes[i] for i in [513, 510]]


_nodes[510].father = _nodes[509]


_nodes[510].children = [_nodes[i] for i in [512, 511]]


_nodes[511].father = _nodes[510]


_nodes[512].father = _nodes[510]


_nodes[513].father = _nodes[509]


_nodes[514].children = [_nodes[i] for i in [518, 515]]


_nodes[515].father = _nodes[514]


_nodes[515].children = [_nodes[i] for i in [517, 516]]


_nodes[516].father = _nodes[515]


_nodes[517].father = _nodes[515]


_nodes[518].father = _nodes[514]


_nodes[519].children = [_nodes[i] for i in [525, 520]]


_nodes[520].father = _nodes[519]


_nodes[520].children = [_nodes[i] for i in [522, 521]]


_nodes[521].father = _nodes[520]


_nodes[522].father = _nodes[520]


_nodes[522].children = [_nodes[i] for i in [524, 523]]


_nodes[523].father = _nodes[522]


_nodes[524].father = _nodes[522]


_nodes[525].father = _nodes[519]


_nodes[526].children = [_nodes[i] for i in [532, 527]]


_nodes[527].father = _nodes[526]


_nodes[527].children = [_nodes[i] for i in [529, 528]]


_nodes[528].father = _nodes[527]


_nodes[529].father = _nodes[527]


_nodes[529].children = [_nodes[i] for i in [531, 530]]


_nodes[530].father = _nodes[529]


_nodes[531].father = _nodes[529]


_nodes[532].father = _nodes[526]


_nodes[533].children = [_nodes[i] for i in [542, 534]]


_nodes[534].father = _nodes[533]


_nodes[534].children = [_nodes[i] for i in [536, 535]]


_nodes[535].father = _nodes[534]


_nodes[536].father = _nodes[534]


_nodes[536].children = [_nodes[i] for i in [541, 540, 539, 538, 537]]


_nodes[537].father = _nodes[536]


_nodes[538].father = _nodes[536]


_nodes[539].father = _nodes[536]


_nodes[540].father = _nodes[536]


_nodes[541].father = _nodes[536]


_nodes[542].father = _nodes[533]


_nodes[543].children = [_nodes[i] for i in [545, 544]]


_nodes[544].father = _nodes[543]


_nodes[545].father = _nodes[543]


_nodes[545].children = [_nodes[i] for i in [547, 546]]


_nodes[546].father = _nodes[545]


_nodes[547].father = _nodes[545]


_nodes[547].children = [_nodes[i] for i in [550, 549, 548]]


_nodes[548].father = _nodes[547]


_nodes[549].father = _nodes[547]


_nodes[550].father = _nodes[547]


_nodes[551].children = [_nodes[i] for i in [555, 552]]


_nodes[552].father = _nodes[551]


_nodes[552].children = [_nodes[i] for i in [554, 553]]


_nodes[553].father = _nodes[552]


_nodes[554].father = _nodes[552]


_nodes[555].father = _nodes[551]


_nodes[556].children = [_nodes[i] for i in [559, 558, 557]]


_nodes[557].father = _nodes[556]


_nodes[558].father = _nodes[556]


_nodes[559].father = _nodes[556]


_nodes[559].children = [_nodes[i] for i in [560]]


_nodes[560].father = _nodes[559]


_nodes[561].children = [_nodes[i] for i in [563, 562]]


_nodes[562].father = _nodes[561]


_nodes[563].father = _nodes[561]


_nodes[564].children = [_nodes[i] for i in [577, 574, 572, 569, 566, 565]]


_nodes[565].father = _nodes[564]


_nodes[566].father = _nodes[564]


_nodes[566].children = [_nodes[i] for i in [568, 567]]


_nodes[567].father = _nodes[566]


_nodes[568].father = _nodes[566]


_nodes[569].father = _nodes[564]


_nodes[569].children = [_nodes[i] for i in [571, 570]]


_nodes[570].father = _nodes[569]


_nodes[571].father = _nodes[569]


_nodes[572].father = _nodes[564]


_nodes[572].children = [_nodes[i] for i in [573]]


_nodes[573].father = _nodes[572]


_nodes[574].father = _nodes[564]


_nodes[574].children = [_nodes[i] for i in [576, 575]]


_nodes[575].father = _nodes[574]


_nodes[576].father = _nodes[574]


_nodes[577].father = _nodes[564]


_nodes[578].children = [_nodes[i] for i in [581, 580, 579]]


_nodes[579].father = _nodes[578]


_nodes[580].father = _nodes[578]


_nodes[581].father = _nodes[578]


_nodes[582].children = [_nodes[i] for i in [585, 584, 583]]


_nodes[583].father = _nodes[582]


_nodes[584].father = _nodes[582]


_nodes[585].father = _nodes[582]


_nodes[586].children = [_nodes[i] for i in [607, 602, 597, 596, 595, 594, 593, 592, 591, 590, 589, 588, 587]]


_nodes[587].father = _nodes[586]


_nodes[588].father = _nodes[586]


_nodes[589].father = _nodes[586]


_nodes[590].father = _nodes[586]


_nodes[591].father = _nodes[586]


_nodes[592].father = _nodes[586]


_nodes[593].father = _nodes[586]


_nodes[594].father = _nodes[586]


_nodes[595].father = _nodes[586]


_nodes[596].father = _nodes[586]


_nodes[597].father = _nodes[586]


_nodes[597].children = [_nodes[i] for i in [601, 599, 598]]


_nodes[598].father = _nodes[597]


_nodes[599].father = _nodes[597]


_nodes[599].children = [_nodes[i] for i in [600]]


_nodes[600].father = _nodes[599]


_nodes[601].father = _nodes[597]


_nodes[602].father = _nodes[586]


_nodes[602].children = [_nodes[i] for i in [606, 604, 603]]


_nodes[603].father = _nodes[602]


_nodes[604].father = _nodes[602]


_nodes[604].children = [_nodes[i] for i in [605]]


_nodes[605].father = _nodes[604]


_nodes[606].father = _nodes[602]


_nodes[607].father = _nodes[586]


_nodes[607].children = [_nodes[i] for i in [612, 609, 608]]


_nodes[608].father = _nodes[607]


_nodes[609].father = _nodes[607]


_nodes[609].children = [_nodes[i] for i in [611, 610]]


_nodes[610].father = _nodes[609]


_nodes[611].father = _nodes[609]


_nodes[612].father = _nodes[607]


_nodes[613].children = [_nodes[i] for i in [624, 614]]


_nodes[614].father = _nodes[613]


_nodes[614].children = [_nodes[i] for i in [623, 615]]


_nodes[615].father = _nodes[614]


_nodes[615].children = [_nodes[i] for i in [618, 616]]


_nodes[616].father = _nodes[615]


_nodes[616].children = [_nodes[i] for i in [617]]


_nodes[617].father = _nodes[616]


_nodes[618].father = _nodes[615]


_nodes[618].children = [_nodes[i] for i in [622, 619]]


_nodes[619].father = _nodes[618]


_nodes[619].children = [_nodes[i] for i in [621, 620]]


_nodes[620].father = _nodes[619]


_nodes[621].father = _nodes[619]


_nodes[622].father = _nodes[618]


_nodes[623].father = _nodes[614]


_nodes[624].father = _nodes[613]


_nodes[624].children = [_nodes[i] for i in [626, 625]]


_nodes[625].father = _nodes[624]


_nodes[626].father = _nodes[624]


_nodes[627].children = [_nodes[i] for i in [635, 631, 628]]


_nodes[628].father = _nodes[627]


_nodes[628].children = [_nodes[i] for i in [630, 629]]


_nodes[629].father = _nodes[628]


_nodes[630].father = _nodes[628]


_nodes[631].father = _nodes[627]


_nodes[631].children = [_nodes[i] for i in [634, 633, 632]]


_nodes[632].father = _nodes[631]


_nodes[633].father = _nodes[631]


_nodes[634].father = _nodes[631]


_nodes[635].father = _nodes[627]


_nodes[635].children = [_nodes[i] for i in [639, 637, 636]]


_nodes[636].father = _nodes[635]


_nodes[637].father = _nodes[635]


_nodes[637].children = [_nodes[i] for i in [638]]


_nodes[638].father = _nodes[637]


_nodes[639].father = _nodes[635]


_nodes[640].children = [_nodes[i] for i in [646, 643, 641]]


_nodes[641].father = _nodes[640]


_nodes[641].children = [_nodes[i] for i in [642]]


_nodes[642].father = _nodes[641]


_nodes[643].father = _nodes[640]


_nodes[643].children = [_nodes[i] for i in [645, 644]]


_nodes[644].father = _nodes[643]


_nodes[645].father = _nodes[643]


_nodes[646].father = _nodes[640]


_nodes[647].children = [_nodes[i] for i in [656, 648]]


_nodes[648].father = _nodes[647]


_nodes[648].children = [_nodes[i] for i in [654, 653, 651, 649]]


_nodes[649].father = _nodes[648]


_nodes[649].children = [_nodes[i] for i in [650]]


_nodes[650].father = _nodes[649]


_nodes[651].father = _nodes[648]


_nodes[651].children = [_nodes[i] for i in [652]]


_nodes[652].father = _nodes[651]


_nodes[653].father = _nodes[648]


_nodes[654].father = _nodes[648]


_nodes[654].children = [_nodes[i] for i in [655]]


_nodes[655].father = _nodes[654]


_nodes[656].father = _nodes[647]


_nodes[657].children = [_nodes[i] for i in [660, 658]]


_nodes[658].father = _nodes[657]


_nodes[658].children = [_nodes[i] for i in [659]]


_nodes[659].father = _nodes[658]


_nodes[660].father = _nodes[657]


_nodes[661].children = [_nodes[i] for i in [669, 664, 662]]


_nodes[662].father = _nodes[661]


_nodes[662].children = [_nodes[i] for i in [663]]


_nodes[663].father = _nodes[662]


_nodes[664].father = _nodes[661]


_nodes[664].children = [_nodes[i] for i in [668, 665]]


_nodes[665].father = _nodes[664]


_nodes[665].children = [_nodes[i] for i in [667, 666]]


_nodes[666].father = _nodes[665]


_nodes[667].father = _nodes[665]


_nodes[668].father = _nodes[664]


_nodes[669].father = _nodes[661]


_nodes[669].children = [_nodes[i] for i in [671, 670]]


_nodes[670].father = _nodes[669]


_nodes[671].father = _nodes[669]


_nodes[672].children = [_nodes[i] for i in [678, 675, 673]]


_nodes[673].father = _nodes[672]


_nodes[673].children = [_nodes[i] for i in [674]]


_nodes[674].father = _nodes[673]


_nodes[675].father = _nodes[672]


_nodes[675].children = [_nodes[i] for i in [677, 676]]


_nodes[676].father = _nodes[675]


_nodes[677].father = _nodes[675]


_nodes[678].father = _nodes[672]


_nodes[679].children = [_nodes[i] for i in [694, 680]]


_nodes[680].father = _nodes[679]


_nodes[680].children = [_nodes[i] for i in [691, 681]]


_nodes[681].father = _nodes[680]


_nodes[681].children = [_nodes[i] for i in [690, 682]]


_nodes[682].father = _nodes[681]


_nodes[682].children = [_nodes[i] for i in [685, 683]]


_nodes[683].father = _nodes[682]


_nodes[683].children = [_nodes[i] for i in [684]]


_nodes[684].father = _nodes[683]


_nodes[685].father = _nodes[682]


_nodes[685].children = [_nodes[i] for i in [689, 686]]


_nodes[686].father = _nodes[685]


_nodes[686].children = [_nodes[i] for i in [688, 687]]


_nodes[687].father = _nodes[686]


_nodes[688].father = _nodes[686]


_nodes[689].father = _nodes[685]


_nodes[690].father = _nodes[681]


_nodes[691].father = _nodes[680]


_nodes[691].children = [_nodes[i] for i in [693, 692]]


_nodes[692].father = _nodes[691]


_nodes[693].father = _nodes[691]


_nodes[694].father = _nodes[679]


_nodes[694].children = [_nodes[i] for i in [710, 695]]


_nodes[695].father = _nodes[694]


_nodes[695].children = [_nodes[i] for i in [709, 696]]


_nodes[696].father = _nodes[695]


_nodes[696].children = [_nodes[i] for i in [699, 697]]


_nodes[697].father = _nodes[696]


_nodes[697].children = [_nodes[i] for i in [698]]


_nodes[698].father = _nodes[697]


_nodes[699].father = _nodes[696]


_nodes[699].children = [_nodes[i] for i in [708, 700]]


_nodes[700].father = _nodes[699]


_nodes[700].children = [_nodes[i] for i in [704, 701]]


_nodes[701].father = _nodes[700]


_nodes[701].children = [_nodes[i] for i in [703, 702]]


_nodes[702].father = _nodes[701]


_nodes[703].father = _nodes[701]


_nodes[704].father = _nodes[700]


_nodes[704].children = [_nodes[i] for i in [707, 706, 705]]


_nodes[705].father = _nodes[704]


_nodes[706].father = _nodes[704]


_nodes[707].father = _nodes[704]


_nodes[708].father = _nodes[699]


_nodes[709].father = _nodes[695]


_nodes[710].father = _nodes[694]


_nodes[710].children = [_nodes[i] for i in [714, 711]]


_nodes[711].father = _nodes[710]


_nodes[711].children = [_nodes[i] for i in [713, 712]]


_nodes[712].father = _nodes[711]


_nodes[713].father = _nodes[711]


_nodes[714].father = _nodes[710]


_nodes[714].children = [_nodes[i] for i in [717, 716, 715]]


_nodes[715].father = _nodes[714]


_nodes[716].father = _nodes[714]


_nodes[717].father = _nodes[714]


_nodes[718].children = [_nodes[i] for i in [727, 726, 721, 720, 719]]


_nodes[719].father = _nodes[718]


_nodes[720].father = _nodes[718]


_nodes[721].father = _nodes[718]


_nodes[721].children = [_nodes[i] for i in [725, 723, 722]]


_nodes[722].father = _nodes[721]


_nodes[723].father = _nodes[721]


_nodes[723].children = [_nodes[i] for i in [724]]


_nodes[724].father = _nodes[723]


_nodes[725].father = _nodes[721]


_nodes[726].father = _nodes[718]


_nodes[727].father = _nodes[718]


_nodes[728].children = [_nodes[i] for i in [734, 731, 729]]


_nodes[729].father = _nodes[728]


_nodes[729].children = [_nodes[i] for i in [730]]


_nodes[730].father = _nodes[729]


_nodes[731].father = _nodes[728]


_nodes[731].children = [_nodes[i] for i in [733, 732]]


_nodes[732].father = _nodes[731]


_nodes[733].father = _nodes[731]


_nodes[734].father = _nodes[728]


_nodes[735].children = [_nodes[i] for i in [746, 742, 739, 736]]


_nodes[736].father = _nodes[735]


_nodes[736].children = [_nodes[i] for i in [738, 737]]


_nodes[737].father = _nodes[736]


_nodes[738].father = _nodes[736]


_nodes[739].father = _nodes[735]


_nodes[739].children = [_nodes[i] for i in [741, 740]]


_nodes[740].father = _nodes[739]


_nodes[741].father = _nodes[739]


_nodes[742].father = _nodes[735]


_nodes[742].children = [_nodes[i] for i in [745, 744, 743]]


_nodes[743].father = _nodes[742]


_nodes[744].father = _nodes[742]


_nodes[745].father = _nodes[742]


_nodes[746].father = _nodes[735]


_nodes[746].children = [_nodes[i] for i in [749, 747]]


_nodes[747].father = _nodes[746]


_nodes[747].children = [_nodes[i] for i in [748]]


_nodes[748].father = _nodes[747]


_nodes[749].father = _nodes[746]


_nodes[750].children = [_nodes[i] for i in [752, 751]]


_nodes[751].father = _nodes[750]


_nodes[752].father = _nodes[750]


_nodes[753].children = [_nodes[i] for i in [759, 758, 757, 756, 754]]


_nodes[754].father = _nodes[753]


_nodes[754].children = [_nodes[i] for i in [755]]


_nodes[755].father = _nodes[754]


_nodes[756].father = _nodes[753]


_nodes[757].father = _nodes[753]


_nodes[758].father = _nodes[753]


_nodes[759].father = _nodes[753]


_nodes[760].children = [_nodes[i] for i in [762, 761]]


_nodes[761].father = _nodes[760]


_nodes[762].father = _nodes[760]


_nodes[762].children = [_nodes[i] for i in [763]]


_nodes[763].father = _nodes[762]


_nodes[764].children = [_nodes[i] for i in [768, 767, 765]]


_nodes[765].father = _nodes[764]


_nodes[765].children = [_nodes[i] for i in [766]]


_nodes[766].father = _nodes[765]


_nodes[767].father = _nodes[764]


_nodes[768].father = _nodes[764]


_nodes[769].children = [_nodes[i] for i in [770]]


_nodes[770].father = _nodes[769]


_nodes[771].children = [_nodes[i] for i in [774, 772]]


_nodes[772].father = _nodes[771]


_nodes[772].children = [_nodes[i] for i in [773]]


_nodes[773].father = _nodes[772]


_nodes[774].father = _nodes[771]


_nodes[775].children = [_nodes[i] for i in [777, 776]]


_nodes[776].father = _nodes[775]


_nodes[777].father = _nodes[775]


_nodes[777].children = [_nodes[i] for i in [779, 778]]


_nodes[778].father = _nodes[777]


_nodes[779].father = _nodes[777]


# Link sets


_nodes[0].epsilonSet = {_nodes[i] for i in [3, 5, 4]}


_nodes[1].epsilonSet = {_nodes[i] for i in [3]}


_nodes[2].nextSet = {_nodes[i] for i in [780]}


_nodes[3].nextSet = {_nodes[i] for i in [2]}


_nodes[4].nextSet = {_nodes[i] for i in [780]}


_nodes[5].nextSet = {_nodes[i] for i in [780]}


_nodes[6].epsilonSet = {_nodes[i] for i in [7, 10, 9]}


_nodes[7].nextSet = {_nodes[i] for i in [780]}


_nodes[8].epsilonSet = {_nodes[i] for i in [9, 10, 7]}


_nodes[9].nextSet = {_nodes[i] for i in [7, 10, 9]}


_nodes[10].nextSet = {_nodes[i] for i in [7, 10, 9]}


_nodes[11].epsilonSet = {_nodes[i] for i in [14]}


_nodes[12].nextSet = {_nodes[i] for i in [780]}


_nodes[13].epsilonSet = {_nodes[i] for i in [12]}


_nodes[13].nextSet = {_nodes[i] for i in [13, 12]}


_nodes[14].nextSet = {_nodes[i] for i in [13, 12]}


_nodes[15].epsilonSet = {_nodes[i] for i in [23]}


_nodes[16].nextSet = {_nodes[i] for i in [780]}


_nodes[17].epsilonSet = {_nodes[i] for i in [16, 21]}


_nodes[18].nextSet = {_nodes[i] for i in [16]}


_nodes[19].epsilonSet = {_nodes[i] for i in [18, 20]}


_nodes[20].nextSet = {_nodes[i] for i in [18]}


_nodes[21].nextSet = {_nodes[i] for i in [18, 20]}


_nodes[22].nextSet = {_nodes[i] for i in [16, 21]}


_nodes[23].nextSet = {_nodes[i] for i in [22]}


_nodes[24].epsilonSet = {_nodes[i] for i in [25]}


_nodes[25].nextSet = {_nodes[i] for i in [25, 780]}


_nodes[26].epsilonSet = {_nodes[i] for i in [31]}


_nodes[27].epsilonSet = {_nodes[i] for i in [28, 29, 30]}


_nodes[28].nextSet = {_nodes[i] for i in [780]}


_nodes[29].nextSet = {_nodes[i] for i in [780]}


_nodes[30].nextSet = {_nodes[i] for i in [780]}


_nodes[31].nextSet = {_nodes[i] for i in [28, 29, 30]}


_nodes[32].epsilonSet = {_nodes[i] for i in [34]}


_nodes[33].nextSet = {_nodes[i] for i in [780]}


_nodes[34].nextSet = {_nodes[i] for i in [33]}


_nodes[35].epsilonSet = {_nodes[i] for i in [43]}


_nodes[36].nextSet = {_nodes[i] for i in [780]}


_nodes[37].nextSet = {_nodes[i] for i in [36]}


_nodes[38].epsilonSet = {_nodes[i] for i in [40, 37]}


_nodes[39].nextSet = {_nodes[i] for i in [37]}


_nodes[40].nextSet = {_nodes[i] for i in [39]}


_nodes[41].nextSet = {_nodes[i] for i in [40, 37]}


_nodes[42].nextSet = {_nodes[i] for i in [41]}


_nodes[43].nextSet = {_nodes[i] for i in [42]}


_nodes[44].epsilonSet = {_nodes[i] for i in [48]}


_nodes[45].nextSet = {_nodes[i] for i in [780]}


_nodes[46].epsilonSet = {_nodes[i] for i in [47, 45]}


_nodes[47].nextSet = {_nodes[i] for i in [45]}


_nodes[48].nextSet = {_nodes[i] for i in [47, 45]}


_nodes[49].epsilonSet = {_nodes[i] for i in [107, 71, 54]}


_nodes[50].epsilonSet = {_nodes[i] for i in [54]}


_nodes[51].epsilonSet = {_nodes[i] for i in [780, 52]}


_nodes[52].nextSet = {_nodes[i] for i in [780]}


_nodes[53].nextSet = {_nodes[i] for i in [780, 52]}


_nodes[54].nextSet = {_nodes[i] for i in [53]}


_nodes[55].epsilonSet = {_nodes[i] for i in [71]}


_nodes[56].epsilonSet = {_nodes[i] for i in [780, 62]}


_nodes[57].epsilonSet = {_nodes[i] for i in [780, 61]}


_nodes[58].epsilonSet = {_nodes[i] for i in [59, 780]}


_nodes[59].nextSet = {_nodes[i] for i in [780]}


_nodes[60].nextSet = {_nodes[i] for i in [59, 780]}


_nodes[61].nextSet = {_nodes[i] for i in [60]}


_nodes[62].nextSet = {_nodes[i] for i in [780, 61]}


_nodes[63].epsilonSet = {_nodes[i] for i in [780, 62, 68]}


_nodes[64].epsilonSet = {_nodes[i] for i in [62, 68, 66, 780]}


_nodes[65].nextSet = {_nodes[i] for i in [780, 62, 68]}


_nodes[66].nextSet = {_nodes[i] for i in [65]}


_nodes[67].nextSet = {_nodes[i] for i in [66, 780, 62, 68]}


_nodes[68].nextSet = {_nodes[i] for i in [67]}


_nodes[69].epsilonSet = {_nodes[i] for i in [70, 62, 68, 780]}


_nodes[70].nextSet = {_nodes[i] for i in [780, 62, 68]}


_nodes[71].nextSet = {_nodes[i] for i in [780, 70, 62, 68]}


_nodes[72].epsilonSet = {_nodes[i] for i in [107]}


_nodes[73].epsilonSet = {_nodes[i] for i in [780, 97]}


_nodes[74].epsilonSet = {_nodes[i] for i in [780, 96, 79]}


_nodes[75].epsilonSet = {_nodes[i] for i in [79]}


_nodes[76].epsilonSet = {_nodes[i] for i in [780, 77]}


_nodes[77].nextSet = {_nodes[i] for i in [780]}


_nodes[78].nextSet = {_nodes[i] for i in [780, 77]}


_nodes[79].nextSet = {_nodes[i] for i in [78]}


_nodes[80].epsilonSet = {_nodes[i] for i in [96]}


_nodes[81].epsilonSet = {_nodes[i] for i in [780, 87]}


_nodes[82].epsilonSet = {_nodes[i] for i in [780, 86]}


_nodes[83].epsilonSet = {_nodes[i] for i in [780, 84]}


_nodes[84].nextSet = {_nodes[i] for i in [780]}


_nodes[85].nextSet = {_nodes[i] for i in [780, 84]}


_nodes[86].nextSet = {_nodes[i] for i in [85]}


_nodes[87].nextSet = {_nodes[i] for i in [780, 86]}


_nodes[88].epsilonSet = {_nodes[i] for i in [780, 87, 93]}


_nodes[89].epsilonSet = {_nodes[i] for i in [87, 93, 91, 780]}


_nodes[90].nextSet = {_nodes[i] for i in [780, 87, 93]}


_nodes[91].nextSet = {_nodes[i] for i in [90]}


_nodes[92].nextSet = {_nodes[i] for i in [780, 87, 93, 91]}


_nodes[93].nextSet = {_nodes[i] for i in [92]}


_nodes[94].epsilonSet = {_nodes[i] for i in [95, 87, 93, 780]}


_nodes[95].nextSet = {_nodes[i] for i in [780, 87, 93]}


_nodes[96].nextSet = {_nodes[i] for i in [780, 95, 87, 93]}


_nodes[97].nextSet = {_nodes[i] for i in [780, 96, 79]}


_nodes[98].epsilonSet = {_nodes[i] for i in [780, 103, 97]}


_nodes[99].epsilonSet = {_nodes[i] for i in [97, 103, 101, 780]}


_nodes[100].nextSet = {_nodes[i] for i in [780, 103, 97]}


_nodes[101].nextSet = {_nodes[i] for i in [100]}


_nodes[102].nextSet = {_nodes[i] for i in [780, 97, 103, 101]}


_nodes[103].nextSet = {_nodes[i] for i in [102]}


_nodes[104].epsilonSet = {_nodes[i] for i in [97, 103, 106, 780]}


_nodes[105].nextSet = {_nodes[i] for i in [780, 103, 97]}


_nodes[106].nextSet = {_nodes[i] for i in [105]}


_nodes[107].nextSet = {_nodes[i] for i in [780, 97, 103, 106]}


_nodes[108].epsilonSet = {_nodes[i] for i in [112]}


_nodes[109].epsilonSet = {_nodes[i] for i in [780, 111]}


_nodes[110].nextSet = {_nodes[i] for i in [780]}


_nodes[111].nextSet = {_nodes[i] for i in [110]}


_nodes[112].nextSet = {_nodes[i] for i in [780, 111]}


_nodes[113].epsilonSet = {_nodes[i] for i in [135, 118, 171]}


_nodes[114].epsilonSet = {_nodes[i] for i in [118]}


_nodes[115].epsilonSet = {_nodes[i] for i in [780, 116]}


_nodes[116].nextSet = {_nodes[i] for i in [780]}


_nodes[117].nextSet = {_nodes[i] for i in [780, 116]}


_nodes[118].nextSet = {_nodes[i] for i in [117]}


_nodes[119].epsilonSet = {_nodes[i] for i in [135]}


_nodes[120].epsilonSet = {_nodes[i] for i in [780, 126]}


_nodes[121].epsilonSet = {_nodes[i] for i in [780, 125]}


_nodes[122].epsilonSet = {_nodes[i] for i in [780, 123]}


_nodes[123].nextSet = {_nodes[i] for i in [780]}


_nodes[124].nextSet = {_nodes[i] for i in [780, 123]}


_nodes[125].nextSet = {_nodes[i] for i in [124]}


_nodes[126].nextSet = {_nodes[i] for i in [780, 125]}


_nodes[127].epsilonSet = {_nodes[i] for i in [780, 126, 132]}


_nodes[128].epsilonSet = {_nodes[i] for i in [126, 132, 780, 130]}


_nodes[129].nextSet = {_nodes[i] for i in [780, 126, 132]}


_nodes[130].nextSet = {_nodes[i] for i in [129]}


_nodes[131].nextSet = {_nodes[i] for i in [780, 126, 132, 130]}


_nodes[132].nextSet = {_nodes[i] for i in [131]}


_nodes[133].epsilonSet = {_nodes[i] for i in [780, 126, 134, 132]}


_nodes[134].nextSet = {_nodes[i] for i in [780, 126, 132]}


_nodes[135].nextSet = {_nodes[i] for i in [780, 134, 126, 132]}


_nodes[136].epsilonSet = {_nodes[i] for i in [171]}


_nodes[137].epsilonSet = {_nodes[i] for i in [161, 780]}


_nodes[138].epsilonSet = {_nodes[i] for i in [160, 143, 780]}


_nodes[139].epsilonSet = {_nodes[i] for i in [143]}


_nodes[140].epsilonSet = {_nodes[i] for i in [780, 141]}


_nodes[141].nextSet = {_nodes[i] for i in [780]}


_nodes[142].nextSet = {_nodes[i] for i in [780, 141]}


_nodes[143].nextSet = {_nodes[i] for i in [142]}


_nodes[144].epsilonSet = {_nodes[i] for i in [160]}


_nodes[145].epsilonSet = {_nodes[i] for i in [780, 151]}


_nodes[146].epsilonSet = {_nodes[i] for i in [780, 150]}


_nodes[147].epsilonSet = {_nodes[i] for i in [780, 148]}


_nodes[148].nextSet = {_nodes[i] for i in [780]}


_nodes[149].nextSet = {_nodes[i] for i in [780, 148]}


_nodes[150].nextSet = {_nodes[i] for i in [149]}


_nodes[151].nextSet = {_nodes[i] for i in [780, 150]}


_nodes[152].epsilonSet = {_nodes[i] for i in [780, 151, 157]}


_nodes[153].epsilonSet = {_nodes[i] for i in [151, 157, 780, 155]}


_nodes[154].nextSet = {_nodes[i] for i in [780, 151, 157]}


_nodes[155].nextSet = {_nodes[i] for i in [154]}


_nodes[156].nextSet = {_nodes[i] for i in [780, 151, 157, 155]}


_nodes[157].nextSet = {_nodes[i] for i in [156]}


_nodes[158].epsilonSet = {_nodes[i] for i in [780, 159, 151, 157]}


_nodes[159].nextSet = {_nodes[i] for i in [780, 151, 157]}


_nodes[160].nextSet = {_nodes[i] for i in [780, 159, 151, 157]}


_nodes[161].nextSet = {_nodes[i] for i in [780, 160, 143]}


_nodes[162].epsilonSet = {_nodes[i] for i in [161, 780, 167]}


_nodes[163].epsilonSet = {_nodes[i] for i in [161, 167, 780, 165]}


_nodes[164].nextSet = {_nodes[i] for i in [161, 780, 167]}


_nodes[165].nextSet = {_nodes[i] for i in [164]}


_nodes[166].nextSet = {_nodes[i] for i in [161, 167, 780, 165]}


_nodes[167].nextSet = {_nodes[i] for i in [166]}


_nodes[168].epsilonSet = {_nodes[i] for i in [780, 161, 167, 170]}


_nodes[169].nextSet = {_nodes[i] for i in [161, 780, 167]}


_nodes[170].nextSet = {_nodes[i] for i in [169]}


_nodes[171].nextSet = {_nodes[i] for i in [161, 780, 170, 167]}


_nodes[172].epsilonSet = {_nodes[i] for i in [173]}


_nodes[173].nextSet = {_nodes[i] for i in [780]}


_nodes[174].epsilonSet = {_nodes[i] for i in [176, 175]}


_nodes[175].nextSet = {_nodes[i] for i in [780]}


_nodes[176].nextSet = {_nodes[i] for i in [780]}


_nodes[177].epsilonSet = {_nodes[i] for i in [184]}


_nodes[178].nextSet = {_nodes[i] for i in [780]}


_nodes[179].epsilonSet = {_nodes[i] for i in [180, 178]}


_nodes[180].nextSet = {_nodes[i] for i in [178]}


_nodes[181].epsilonSet = {_nodes[i] for i in [180, 178, 183]}


_nodes[182].nextSet = {_nodes[i] for i in [180, 178, 183]}


_nodes[183].nextSet = {_nodes[i] for i in [182]}


_nodes[184].nextSet = {_nodes[i] for i in [180, 178, 183]}


_nodes[185].epsilonSet = {_nodes[i] for i in [190, 188, 186, 191, 189, 193, 187, 192]}


_nodes[186].nextSet = {_nodes[i] for i in [780]}


_nodes[187].nextSet = {_nodes[i] for i in [780]}


_nodes[188].nextSet = {_nodes[i] for i in [780]}


_nodes[189].nextSet = {_nodes[i] for i in [780]}


_nodes[190].nextSet = {_nodes[i] for i in [780]}


_nodes[191].nextSet = {_nodes[i] for i in [780]}


_nodes[192].nextSet = {_nodes[i] for i in [780]}


_nodes[193].nextSet = {_nodes[i] for i in [780]}


_nodes[194].epsilonSet = {_nodes[i] for i in [207]}


_nodes[195].epsilonSet = {_nodes[i] for i in [780, 206, 205, 200]}


_nodes[196].epsilonSet = {_nodes[i] for i in [780, 200]}


_nodes[197].epsilonSet = {_nodes[i] for i in [199, 198]}


_nodes[198].nextSet = {_nodes[i] for i in [780, 200]}


_nodes[199].nextSet = {_nodes[i] for i in [780, 200]}


_nodes[200].nextSet = {_nodes[i] for i in [199, 198]}


_nodes[201].epsilonSet = {_nodes[i] for i in [205]}


_nodes[202].epsilonSet = {_nodes[i] for i in [204, 203]}


_nodes[203].nextSet = {_nodes[i] for i in [780]}


_nodes[204].nextSet = {_nodes[i] for i in [780]}


_nodes[205].nextSet = {_nodes[i] for i in [204, 203]}


_nodes[206].nextSet = {_nodes[i] for i in [780]}


_nodes[207].nextSet = {_nodes[i] for i in [780, 206, 205, 200]}


_nodes[208].epsilonSet = {_nodes[i] for i in [213]}


_nodes[209].epsilonSet = {_nodes[i] for i in [780, 211]}


_nodes[210].nextSet = {_nodes[i] for i in [780]}


_nodes[211].nextSet = {_nodes[i] for i in [210]}


_nodes[212].nextSet = {_nodes[i] for i in [780, 211]}


_nodes[213].nextSet = {_nodes[i] for i in [212]}


_nodes[214].epsilonSet = {_nodes[i] for i in [224, 223]}


_nodes[215].epsilonSet = {_nodes[i] for i in [780, 216]}


_nodes[216].nextSet = {_nodes[i] for i in [780]}


_nodes[217].epsilonSet = {_nodes[i] for i in [780, 221, 216]}


_nodes[218].epsilonSet = {_nodes[i] for i in [219, 220]}


_nodes[219].nextSet = {_nodes[i] for i in [780, 216, 221]}


_nodes[220].nextSet = {_nodes[i] for i in [780, 216, 221]}


_nodes[221].nextSet = {_nodes[i] for i in [219, 220]}


_nodes[222].epsilonSet = {_nodes[i] for i in [224, 223]}


_nodes[223].nextSet = {_nodes[i] for i in [780, 221, 216]}


_nodes[224].nextSet = {_nodes[i] for i in [780, 221, 216]}


_nodes[225].epsilonSet = {
    _nodes[i] for i in [231, 238, 229, 236, 227, 234, 232, 230, 237, 228, 235, 226, 233]
}


_nodes[226].nextSet = {_nodes[i] for i in [780]}


_nodes[227].nextSet = {_nodes[i] for i in [780]}


_nodes[228].nextSet = {_nodes[i] for i in [780]}


_nodes[229].nextSet = {_nodes[i] for i in [780]}


_nodes[230].nextSet = {_nodes[i] for i in [780]}


_nodes[231].nextSet = {_nodes[i] for i in [780]}


_nodes[232].nextSet = {_nodes[i] for i in [780]}


_nodes[233].nextSet = {_nodes[i] for i in [780]}


_nodes[234].nextSet = {_nodes[i] for i in [780]}


_nodes[235].nextSet = {_nodes[i] for i in [780]}


_nodes[236].nextSet = {_nodes[i] for i in [780]}


_nodes[237].nextSet = {_nodes[i] for i in [780]}


_nodes[238].nextSet = {_nodes[i] for i in [780]}


_nodes[239].epsilonSet = {_nodes[i] for i in [241]}


_nodes[240].nextSet = {_nodes[i] for i in [780]}


_nodes[241].nextSet = {_nodes[i] for i in [240]}


_nodes[242].epsilonSet = {_nodes[i] for i in [243]}


_nodes[243].nextSet = {_nodes[i] for i in [780]}


_nodes[244].epsilonSet = {_nodes[i] for i in [248, 245, 247, 249, 246]}


_nodes[245].nextSet = {_nodes[i] for i in [780]}


_nodes[246].nextSet = {_nodes[i] for i in [780]}


_nodes[247].nextSet = {_nodes[i] for i in [780]}


_nodes[248].nextSet = {_nodes[i] for i in [780]}


_nodes[249].nextSet = {_nodes[i] for i in [780]}


_nodes[250].epsilonSet = {_nodes[i] for i in [251]}


_nodes[251].nextSet = {_nodes[i] for i in [780]}


_nodes[252].epsilonSet = {_nodes[i] for i in [253]}


_nodes[253].nextSet = {_nodes[i] for i in [780]}


_nodes[254].epsilonSet = {_nodes[i] for i in [257]}


_nodes[255].epsilonSet = {_nodes[i] for i in [780, 256]}


_nodes[256].nextSet = {_nodes[i] for i in [780]}


_nodes[257].nextSet = {_nodes[i] for i in [780, 256]}


_nodes[258].epsilonSet = {_nodes[i] for i in [259]}


_nodes[259].nextSet = {_nodes[i] for i in [780]}


_nodes[260].epsilonSet = {_nodes[i] for i in [266]}


_nodes[261].epsilonSet = {_nodes[i] for i in [780, 265]}


_nodes[262].epsilonSet = {_nodes[i] for i in [780, 264]}


_nodes[263].nextSet = {_nodes[i] for i in [780]}


_nodes[264].nextSet = {_nodes[i] for i in [263]}


_nodes[265].nextSet = {_nodes[i] for i in [780, 264]}


_nodes[266].nextSet = {_nodes[i] for i in [780, 265]}


_nodes[267].epsilonSet = {_nodes[i] for i in [269, 268]}


_nodes[268].nextSet = {_nodes[i] for i in [780]}


_nodes[269].nextSet = {_nodes[i] for i in [780]}


_nodes[270].epsilonSet = {_nodes[i] for i in [272]}


_nodes[271].nextSet = {_nodes[i] for i in [780]}


_nodes[272].nextSet = {_nodes[i] for i in [271]}


_nodes[273].epsilonSet = {_nodes[i] for i in [291]}


_nodes[274].epsilonSet = {_nodes[i] for i in [275, 280, 279]}


_nodes[275].nextSet = {_nodes[i] for i in [780]}


_nodes[276].epsilonSet = {_nodes[i] for i in [279]}


_nodes[277].nextSet = {_nodes[i] for i in [780]}


_nodes[278].nextSet = {_nodes[i] for i in [277]}


_nodes[279].nextSet = {_nodes[i] for i in [278]}


_nodes[280].nextSet = {_nodes[i] for i in [780]}


_nodes[281].nextSet = {_nodes[i] for i in [275, 280, 279]}


_nodes[282].epsilonSet = {_nodes[i] for i in [290, 287, 284, 289, 285]}


_nodes[283].epsilonSet = {_nodes[i] for i in [285, 284]}


_nodes[284].nextSet = {_nodes[i] for i in [281, 285, 284]}


_nodes[285].nextSet = {_nodes[i] for i in [281, 285, 284]}


_nodes[286].epsilonSet = {_nodes[i] for i in [289, 287, 290]}


_nodes[287].nextSet = {_nodes[i] for i in [281]}


_nodes[288].epsilonSet = {_nodes[i] for i in [289, 287, 290]}


_nodes[289].nextSet = {_nodes[i] for i in [289, 287, 290]}


_nodes[290].nextSet = {_nodes[i] for i in [289, 287, 290]}


_nodes[291].nextSet = {_nodes[i] for i in [290, 287, 284, 289, 285]}


_nodes[292].epsilonSet = {_nodes[i] for i in [296]}


_nodes[293].epsilonSet = {_nodes[i] for i in [780, 295]}


_nodes[294].nextSet = {_nodes[i] for i in [780]}


_nodes[295].nextSet = {_nodes[i] for i in [294]}


_nodes[296].nextSet = {_nodes[i] for i in [780, 295]}


_nodes[297].epsilonSet = {_nodes[i] for i in [301]}


_nodes[298].epsilonSet = {_nodes[i] for i in [780, 300]}


_nodes[299].nextSet = {_nodes[i] for i in [780]}


_nodes[300].nextSet = {_nodes[i] for i in [299]}


_nodes[301].nextSet = {_nodes[i] for i in [780, 300]}


_nodes[302].epsilonSet = {_nodes[i] for i in [308]}


_nodes[303].epsilonSet = {_nodes[i] for i in [304, 780]}


_nodes[304].nextSet = {_nodes[i] for i in [780]}


_nodes[305].epsilonSet = {_nodes[i] for i in [304, 780, 307]}


_nodes[306].nextSet = {_nodes[i] for i in [304, 780, 307]}


_nodes[307].nextSet = {_nodes[i] for i in [306]}


_nodes[308].nextSet = {_nodes[i] for i in [304, 780, 307]}


_nodes[309].epsilonSet = {_nodes[i] for i in [313]}


_nodes[310].epsilonSet = {_nodes[i] for i in [780, 312]}


_nodes[311].nextSet = {_nodes[i] for i in [780, 312]}


_nodes[312].nextSet = {_nodes[i] for i in [311]}


_nodes[313].nextSet = {_nodes[i] for i in [780, 312]}


_nodes[314].epsilonSet = {_nodes[i] for i in [318]}


_nodes[315].epsilonSet = {_nodes[i] for i in [317, 780]}


_nodes[316].nextSet = {_nodes[i] for i in [317, 780]}


_nodes[317].nextSet = {_nodes[i] for i in [316]}


_nodes[318].nextSet = {_nodes[i] for i in [317, 780]}


_nodes[319].epsilonSet = {_nodes[i] for i in [324]}


_nodes[320].epsilonSet = {_nodes[i] for i in [780, 322]}


_nodes[321].nextSet = {_nodes[i] for i in [780, 322]}


_nodes[322].nextSet = {_nodes[i] for i in [321]}


_nodes[323].nextSet = {_nodes[i] for i in [780, 322]}


_nodes[324].nextSet = {_nodes[i] for i in [323]}


_nodes[325].epsilonSet = {_nodes[i] for i in [330]}


_nodes[326].epsilonSet = {_nodes[i] for i in [780, 328]}


_nodes[327].nextSet = {_nodes[i] for i in [780, 328]}


_nodes[328].nextSet = {_nodes[i] for i in [327]}


_nodes[329].nextSet = {_nodes[i] for i in [780, 328]}


_nodes[330].nextSet = {_nodes[i] for i in [329]}


_nodes[331].epsilonSet = {_nodes[i] for i in [336]}


_nodes[332].epsilonSet = {_nodes[i] for i in [780, 334]}


_nodes[333].nextSet = {_nodes[i] for i in [780]}


_nodes[334].nextSet = {_nodes[i] for i in [333]}


_nodes[335].nextSet = {_nodes[i] for i in [780, 334]}


_nodes[336].nextSet = {_nodes[i] for i in [335]}


_nodes[337].epsilonSet = {_nodes[i] for i in [345, 343, 341, 339, 346, 344, 342, 340, 338]}


_nodes[338].nextSet = {_nodes[i] for i in [780]}


_nodes[339].nextSet = {_nodes[i] for i in [780]}


_nodes[340].nextSet = {_nodes[i] for i in [780]}


_nodes[341].nextSet = {_nodes[i] for i in [780]}


_nodes[342].nextSet = {_nodes[i] for i in [780]}


_nodes[343].nextSet = {_nodes[i] for i in [780]}


_nodes[344].nextSet = {_nodes[i] for i in [780]}


_nodes[345].nextSet = {_nodes[i] for i in [780]}


_nodes[346].nextSet = {_nodes[i] for i in [780]}


_nodes[347].epsilonSet = {_nodes[i] for i in [352]}


_nodes[348].epsilonSet = {_nodes[i] for i in [351, 349, 350]}


_nodes[349].nextSet = {_nodes[i] for i in [780]}


_nodes[350].nextSet = {_nodes[i] for i in [780]}


_nodes[351].nextSet = {_nodes[i] for i in [780]}


_nodes[352].nextSet = {_nodes[i] for i in [351, 349, 350]}


_nodes[353].epsilonSet = {_nodes[i] for i in [366]}


_nodes[354].epsilonSet = {_nodes[i] for i in [357, 780]}


_nodes[355].nextSet = {_nodes[i] for i in [780]}


_nodes[356].nextSet = {_nodes[i] for i in [355]}


_nodes[357].nextSet = {_nodes[i] for i in [356]}


_nodes[358].epsilonSet = {_nodes[i] for i in [357, 780, 362]}


_nodes[359].nextSet = {_nodes[i] for i in [357, 780, 362]}


_nodes[360].nextSet = {_nodes[i] for i in [359]}


_nodes[361].nextSet = {_nodes[i] for i in [360]}


_nodes[362].nextSet = {_nodes[i] for i in [361]}


_nodes[363].nextSet = {_nodes[i] for i in [357, 780, 362]}


_nodes[364].nextSet = {_nodes[i] for i in [363]}


_nodes[365].nextSet = {_nodes[i] for i in [364]}


_nodes[366].nextSet = {_nodes[i] for i in [365]}


_nodes[367].epsilonSet = {_nodes[i] for i in [375]}


_nodes[368].epsilonSet = {_nodes[i] for i in [371, 780]}


_nodes[369].nextSet = {_nodes[i] for i in [780]}


_nodes[370].nextSet = {_nodes[i] for i in [369]}


_nodes[371].nextSet = {_nodes[i] for i in [370]}


_nodes[372].nextSet = {_nodes[i] for i in [371, 780]}


_nodes[373].nextSet = {_nodes[i] for i in [372]}


_nodes[374].nextSet = {_nodes[i] for i in [373]}


_nodes[375].nextSet = {_nodes[i] for i in [374]}


_nodes[376].epsilonSet = {_nodes[i] for i in [386]}


_nodes[377].epsilonSet = {_nodes[i] for i in [780, 380]}


_nodes[378].nextSet = {_nodes[i] for i in [780]}


_nodes[379].nextSet = {_nodes[i] for i in [378]}


_nodes[380].nextSet = {_nodes[i] for i in [379]}


_nodes[381].nextSet = {_nodes[i] for i in [780, 380]}


_nodes[382].nextSet = {_nodes[i] for i in [381]}


_nodes[383].nextSet = {_nodes[i] for i in [382]}


_nodes[384].nextSet = {_nodes[i] for i in [383]}


_nodes[385].nextSet = {_nodes[i] for i in [384]}


_nodes[386].nextSet = {_nodes[i] for i in [385]}


_nodes[387].epsilonSet = {_nodes[i] for i in [408]}


_nodes[388].epsilonSet = {_nodes[i] for i in [392, 405]}


_nodes[389].epsilonSet = {_nodes[i] for i in [392]}


_nodes[390].nextSet = {_nodes[i] for i in [780]}


_nodes[391].nextSet = {_nodes[i] for i in [390]}


_nodes[392].nextSet = {_nodes[i] for i in [391]}


_nodes[393].epsilonSet = {_nodes[i] for i in [405]}


_nodes[394].epsilonSet = {_nodes[i] for i in [780, 397]}


_nodes[395].nextSet = {_nodes[i] for i in [780]}


_nodes[396].nextSet = {_nodes[i] for i in [395]}


_nodes[397].nextSet = {_nodes[i] for i in [396]}


_nodes[398].epsilonSet = {_nodes[i] for i in [401, 780, 397]}


_nodes[399].nextSet = {_nodes[i] for i in [780, 397]}


_nodes[400].nextSet = {_nodes[i] for i in [399]}


_nodes[401].nextSet = {_nodes[i] for i in [400]}


_nodes[402].epsilonSet = {_nodes[i] for i in [405]}


_nodes[403].nextSet = {_nodes[i] for i in [401, 780, 397, 405]}


_nodes[404].nextSet = {_nodes[i] for i in [403]}


_nodes[405].nextSet = {_nodes[i] for i in [404]}


_nodes[406].nextSet = {_nodes[i] for i in [405, 392]}


_nodes[407].nextSet = {_nodes[i] for i in [406]}


_nodes[408].nextSet = {_nodes[i] for i in [407]}


_nodes[409].epsilonSet = {_nodes[i] for i in [416]}


_nodes[410].nextSet = {_nodes[i] for i in [780]}


_nodes[411].nextSet = {_nodes[i] for i in [410]}


_nodes[412].epsilonSet = {_nodes[i] for i in [414, 411]}


_nodes[413].nextSet = {_nodes[i] for i in [414, 411]}


_nodes[414].nextSet = {_nodes[i] for i in [413]}


_nodes[415].nextSet = {_nodes[i] for i in [414, 411]}


_nodes[416].nextSet = {_nodes[i] for i in [415]}


_nodes[417].epsilonSet = {_nodes[i] for i in [421]}


_nodes[418].epsilonSet = {_nodes[i] for i in [780, 420]}


_nodes[419].nextSet = {_nodes[i] for i in [780]}


_nodes[420].nextSet = {_nodes[i] for i in [419]}


_nodes[421].nextSet = {_nodes[i] for i in [780, 420]}


_nodes[422].epsilonSet = {_nodes[i] for i in [428]}


_nodes[423].epsilonSet = {_nodes[i] for i in [780, 427]}


_nodes[424].epsilonSet = {_nodes[i] for i in [780, 426]}


_nodes[425].nextSet = {_nodes[i] for i in [780]}


_nodes[426].nextSet = {_nodes[i] for i in [425]}


_nodes[427].nextSet = {_nodes[i] for i in [780, 426]}


_nodes[428].nextSet = {_nodes[i] for i in [780, 427]}


_nodes[429].epsilonSet = {_nodes[i] for i in [435, 434]}


_nodes[430].epsilonSet = {_nodes[i] for i in [434]}


_nodes[431].nextSet = {_nodes[i] for i in [780]}


_nodes[432].nextSet = {_nodes[i] for i in [431, 432]}


_nodes[433].nextSet = {_nodes[i] for i in [432]}


_nodes[434].nextSet = {_nodes[i] for i in [433]}


_nodes[435].nextSet = {_nodes[i] for i in [780]}


_nodes[436].epsilonSet = {_nodes[i] for i in [440]}


_nodes[437].epsilonSet = {_nodes[i] for i in [780, 439]}


_nodes[438].nextSet = {_nodes[i] for i in [780]}


_nodes[439].nextSet = {_nodes[i] for i in [438]}


_nodes[440].nextSet = {_nodes[i] for i in [780, 439]}


_nodes[441].epsilonSet = {_nodes[i] for i in [442, 449]}


_nodes[442].nextSet = {_nodes[i] for i in [780]}


_nodes[443].epsilonSet = {_nodes[i] for i in [449]}


_nodes[444].epsilonSet = {_nodes[i] for i in [780, 448]}


_nodes[445].nextSet = {_nodes[i] for i in [780]}


_nodes[446].nextSet = {_nodes[i] for i in [445]}


_nodes[447].nextSet = {_nodes[i] for i in [446]}


_nodes[448].nextSet = {_nodes[i] for i in [447]}


_nodes[449].nextSet = {_nodes[i] for i in [780, 448]}


_nodes[450].epsilonSet = {_nodes[i] for i in [451, 452]}


_nodes[451].nextSet = {_nodes[i] for i in [780]}


_nodes[452].nextSet = {_nodes[i] for i in [780]}


_nodes[453].epsilonSet = {_nodes[i] for i in [458]}


_nodes[454].nextSet = {_nodes[i] for i in [780]}


_nodes[455].nextSet = {_nodes[i] for i in [454]}


_nodes[456].epsilonSet = {_nodes[i] for i in [457, 455]}


_nodes[457].nextSet = {_nodes[i] for i in [455]}


_nodes[458].nextSet = {_nodes[i] for i in [457, 455]}


_nodes[459].epsilonSet = {_nodes[i] for i in [464]}


_nodes[460].nextSet = {_nodes[i] for i in [780]}


_nodes[461].nextSet = {_nodes[i] for i in [460]}


_nodes[462].epsilonSet = {_nodes[i] for i in [463, 461]}


_nodes[463].nextSet = {_nodes[i] for i in [461]}


_nodes[464].nextSet = {_nodes[i] for i in [463, 461]}


_nodes[465].epsilonSet = {_nodes[i] for i in [469]}


_nodes[466].epsilonSet = {_nodes[i] for i in [780, 468]}


_nodes[467].nextSet = {_nodes[i] for i in [780, 468]}


_nodes[468].nextSet = {_nodes[i] for i in [467]}


_nodes[469].nextSet = {_nodes[i] for i in [780, 468]}


_nodes[470].epsilonSet = {_nodes[i] for i in [474]}


_nodes[471].epsilonSet = {_nodes[i] for i in [780, 473]}


_nodes[472].nextSet = {_nodes[i] for i in [780, 473]}


_nodes[473].nextSet = {_nodes[i] for i in [472]}


_nodes[474].nextSet = {_nodes[i] for i in [780, 473]}


_nodes[475].epsilonSet = {_nodes[i] for i in [476, 479]}


_nodes[476].nextSet = {_nodes[i] for i in [780]}


_nodes[477].epsilonSet = {_nodes[i] for i in [479]}


_nodes[478].nextSet = {_nodes[i] for i in [780]}


_nodes[479].nextSet = {_nodes[i] for i in [478]}


_nodes[480].epsilonSet = {_nodes[i] for i in [484]}


_nodes[481].epsilonSet = {_nodes[i] for i in [780, 483]}


_nodes[482].nextSet = {_nodes[i] for i in [780, 483]}


_nodes[483].nextSet = {_nodes[i] for i in [482]}


_nodes[484].nextSet = {_nodes[i] for i in [780, 483]}


_nodes[485].epsilonSet = {_nodes[i] for i in [495, 493, 500, 498, 488, 496, 494, 492, 499, 489, 497]}


_nodes[486].epsilonSet = {_nodes[i] for i in [488]}


_nodes[487].nextSet = {_nodes[i] for i in [780]}


_nodes[488].nextSet = {_nodes[i] for i in [487]}


_nodes[489].nextSet = {_nodes[i] for i in [780]}


_nodes[490].epsilonSet = {_nodes[i] for i in [492]}


_nodes[491].nextSet = {_nodes[i] for i in [780]}


_nodes[492].nextSet = {_nodes[i] for i in [491]}


_nodes[493].nextSet = {_nodes[i] for i in [780]}


_nodes[494].nextSet = {_nodes[i] for i in [780]}


_nodes[495].nextSet = {_nodes[i] for i in [780]}


_nodes[496].nextSet = {_nodes[i] for i in [780]}


_nodes[497].nextSet = {_nodes[i] for i in [780]}


_nodes[498].nextSet = {_nodes[i] for i in [780]}


_nodes[499].nextSet = {_nodes[i] for i in [780]}


_nodes[500].nextSet = {_nodes[i] for i in [780]}


_nodes[501].epsilonSet = {_nodes[i] for i in [503]}


_nodes[502].nextSet = {_nodes[i] for i in [780]}


_nodes[503].nextSet = {_nodes[i] for i in [502]}


_nodes[504].epsilonSet = {_nodes[i] for i in [508]}


_nodes[505].epsilonSet = {_nodes[i] for i in [780, 507]}


_nodes[506].nextSet = {_nodes[i] for i in [780, 507]}


_nodes[507].nextSet = {_nodes[i] for i in [506]}


_nodes[508].nextSet = {_nodes[i] for i in [780, 507]}


_nodes[509].epsilonSet = {_nodes[i] for i in [513]}


_nodes[510].epsilonSet = {_nodes[i] for i in [780, 512]}


_nodes[511].nextSet = {_nodes[i] for i in [780, 512]}


_nodes[512].nextSet = {_nodes[i] for i in [511]}


_nodes[513].nextSet = {_nodes[i] for i in [780, 512]}


_nodes[514].epsilonSet = {_nodes[i] for i in [518]}


_nodes[515].epsilonSet = {_nodes[i] for i in [780, 517]}


_nodes[516].nextSet = {_nodes[i] for i in [780, 517]}


_nodes[517].nextSet = {_nodes[i] for i in [516]}


_nodes[518].nextSet = {_nodes[i] for i in [780, 517]}


_nodes[519].epsilonSet = {_nodes[i] for i in [525]}


_nodes[520].epsilonSet = {_nodes[i] for i in [780, 524, 523]}


_nodes[521].nextSet = {_nodes[i] for i in [780, 524, 523]}


_nodes[522].epsilonSet = {_nodes[i] for i in [524, 523]}


_nodes[523].nextSet = {_nodes[i] for i in [521]}


_nodes[524].nextSet = {_nodes[i] for i in [521]}


_nodes[525].nextSet = {_nodes[i] for i in [780, 524, 523]}


_nodes[526].epsilonSet = {_nodes[i] for i in [532]}


_nodes[527].epsilonSet = {_nodes[i] for i in [780, 531, 530]}


_nodes[528].nextSet = {_nodes[i] for i in [780, 531, 530]}


_nodes[529].epsilonSet = {_nodes[i] for i in [531, 530]}


_nodes[530].nextSet = {_nodes[i] for i in [528]}


_nodes[531].nextSet = {_nodes[i] for i in [528]}


_nodes[532].nextSet = {_nodes[i] for i in [780, 531, 530]}


_nodes[533].epsilonSet = {_nodes[i] for i in [542]}


_nodes[534].epsilonSet = {_nodes[i] for i in [541, 540, 539, 538, 780, 537]}


_nodes[535].nextSet = {_nodes[i] for i in [541, 539, 537, 540, 538, 780]}


_nodes[536].epsilonSet = {_nodes[i] for i in [541, 540, 539, 538, 537]}


_nodes[537].nextSet = {_nodes[i] for i in [535]}


_nodes[538].nextSet = {_nodes[i] for i in [535]}


_nodes[539].nextSet = {_nodes[i] for i in [535]}


_nodes[540].nextSet = {_nodes[i] for i in [535]}


_nodes[541].nextSet = {_nodes[i] for i in [535]}


_nodes[542].nextSet = {_nodes[i] for i in [541, 539, 537, 540, 538, 780]}


_nodes[543].epsilonSet = {_nodes[i] for i in [544, 550, 549, 548]}


_nodes[544].nextSet = {_nodes[i] for i in [780]}


_nodes[545].epsilonSet = {_nodes[i] for i in [550, 549, 548]}


_nodes[546].nextSet = {_nodes[i] for i in [780]}


_nodes[547].epsilonSet = {_nodes[i] for i in [550, 549, 548]}


_nodes[548].nextSet = {_nodes[i] for i in [546]}


_nodes[549].nextSet = {_nodes[i] for i in [546]}


_nodes[550].nextSet = {_nodes[i] for i in [546]}


_nodes[551].epsilonSet = {_nodes[i] for i in [555]}


_nodes[552].epsilonSet = {_nodes[i] for i in [780, 554]}


_nodes[553].nextSet = {_nodes[i] for i in [780]}


_nodes[554].nextSet = {_nodes[i] for i in [553]}


_nodes[555].nextSet = {_nodes[i] for i in [780, 554]}


_nodes[556].epsilonSet = {_nodes[i] for i in [560, 558]}


_nodes[557].epsilonSet = {_nodes[i] for i in [780]}


_nodes[557].nextSet = {_nodes[i] for i in [780, 557]}


_nodes[558].nextSet = {_nodes[i] for i in [780, 557]}


_nodes[559].epsilonSet = {_nodes[i] for i in [560, 558]}


_nodes[560].nextSet = {_nodes[i] for i in [558]}


_nodes[561].epsilonSet = {_nodes[i] for i in [563, 562]}


_nodes[562].nextSet = {_nodes[i] for i in [780]}


_nodes[563].nextSet = {_nodes[i] for i in [780]}


_nodes[564].epsilonSet = {_nodes[i] for i in [577]}


_nodes[565].nextSet = {_nodes[i] for i in [780]}


_nodes[566].epsilonSet = {_nodes[i] for i in [568, 565]}


_nodes[567].epsilonSet = {_nodes[i] for i in [565]}


_nodes[567].nextSet = {_nodes[i] for i in [567, 565]}


_nodes[568].nextSet = {_nodes[i] for i in [567, 565]}


_nodes[569].epsilonSet = {_nodes[i] for i in [568, 565, 571]}


_nodes[570].nextSet = {_nodes[i] for i in [568, 565]}


_nodes[571].nextSet = {_nodes[i] for i in [570]}


_nodes[572].epsilonSet = {_nodes[i] for i in [565, 568, 573, 571]}


_nodes[573].nextSet = {_nodes[i] for i in [568, 565, 571]}


_nodes[574].epsilonSet = {_nodes[i] for i in [576, 575]}


_nodes[575].nextSet = {_nodes[i] for i in [568, 573, 565, 571]}


_nodes[576].nextSet = {_nodes[i] for i in [568, 573, 565, 571]}


_nodes[577].nextSet = {_nodes[i] for i in [576, 575]}


_nodes[578].epsilonSet = {_nodes[i] for i in [581]}


_nodes[579].nextSet = {_nodes[i] for i in [780]}


_nodes[580].epsilonSet = {_nodes[i] for i in [579]}


_nodes[580].nextSet = {_nodes[i] for i in [579, 580]}


_nodes[581].nextSet = {_nodes[i] for i in [579, 580]}


_nodes[582].epsilonSet = {_nodes[i] for i in [585]}


_nodes[583].nextSet = {_nodes[i] for i in [780]}


_nodes[584].epsilonSet = {_nodes[i] for i in [583]}


_nodes[584].nextSet = {_nodes[i] for i in [584, 583]}


_nodes[585].nextSet = {_nodes[i] for i in [584, 583]}


_nodes[586].epsilonSet = {
    _nodes[i] for i in [591, 589, 612, 596, 587, 594, 592, 601, 590, 588, 595, 606, 593]
}


_nodes[587].nextSet = {_nodes[i] for i in [780]}


_nodes[588].nextSet = {_nodes[i] for i in [780]}


_nodes[589].nextSet = {_nodes[i] for i in [780]}


_nodes[590].nextSet = {_nodes[i] for i in [780]}


_nodes[591].nextSet = {_nodes[i] for i in [780, 591]}


_nodes[592].nextSet = {_nodes[i] for i in [592, 780]}


_nodes[593].nextSet = {_nodes[i] for i in [780, 593]}


_nodes[594].nextSet = {_nodes[i] for i in [780, 594]}


_nodes[595].nextSet = {_nodes[i] for i in [780]}


_nodes[596].nextSet = {_nodes[i] for i in [780]}


_nodes[597].epsilonSet = {_nodes[i] for i in [601]}


_nodes[598].nextSet = {_nodes[i] for i in [780]}


_nodes[599].epsilonSet = {_nodes[i] for i in [600, 598]}


_nodes[600].nextSet = {_nodes[i] for i in [598]}


_nodes[601].nextSet = {_nodes[i] for i in [600, 598]}


_nodes[602].epsilonSet = {_nodes[i] for i in [606]}


_nodes[603].nextSet = {_nodes[i] for i in [780]}


_nodes[604].epsilonSet = {_nodes[i] for i in [605, 603]}


_nodes[605].nextSet = {_nodes[i] for i in [603]}


_nodes[606].nextSet = {_nodes[i] for i in [605, 603]}


_nodes[607].epsilonSet = {_nodes[i] for i in [612]}


_nodes[608].nextSet = {_nodes[i] for i in [780]}


_nodes[609].epsilonSet = {_nodes[i] for i in [610, 611, 608]}


_nodes[610].nextSet = {_nodes[i] for i in [608]}


_nodes[611].nextSet = {_nodes[i] for i in [608]}


_nodes[612].nextSet = {_nodes[i] for i in [610, 611, 608]}


_nodes[613].epsilonSet = {_nodes[i] for i in [625, 626]}


_nodes[614].epsilonSet = {_nodes[i] for i in [617, 623, 622, 780]}


_nodes[615].epsilonSet = {_nodes[i] for i in [617, 622, 780]}


_nodes[616].epsilonSet = {_nodes[i] for i in [780, 617]}


_nodes[617].nextSet = {_nodes[i] for i in [780]}


_nodes[618].epsilonSet = {_nodes[i] for i in [780, 617, 622]}


_nodes[619].epsilonSet = {_nodes[i] for i in [621, 620]}


_nodes[620].nextSet = {_nodes[i] for i in [780, 617, 622]}


_nodes[621].nextSet = {_nodes[i] for i in [780, 617, 622]}


_nodes[622].nextSet = {_nodes[i] for i in [621, 620]}


_nodes[623].nextSet = {_nodes[i] for i in [780]}


_nodes[624].epsilonSet = {_nodes[i] for i in [625, 626]}


_nodes[625].nextSet = {_nodes[i] for i in [780, 617, 623, 622]}


_nodes[626].nextSet = {_nodes[i] for i in [780, 617, 623, 622]}


_nodes[627].epsilonSet = {_nodes[i] for i in [630, 634, 639]}


_nodes[628].epsilonSet = {_nodes[i] for i in [630]}


_nodes[629].nextSet = {_nodes[i] for i in [780]}


_nodes[630].nextSet = {_nodes[i] for i in [629]}


_nodes[631].epsilonSet = {_nodes[i] for i in [634]}


_nodes[632].nextSet = {_nodes[i] for i in [780]}


_nodes[633].nextSet = {_nodes[i] for i in [632]}


_nodes[634].nextSet = {_nodes[i] for i in [633]}


_nodes[635].epsilonSet = {_nodes[i] for i in [639]}


_nodes[636].nextSet = {_nodes[i] for i in [780]}


_nodes[637].epsilonSet = {_nodes[i] for i in [636, 638]}


_nodes[638].nextSet = {_nodes[i] for i in [636]}


_nodes[639].nextSet = {_nodes[i] for i in [636, 638]}


_nodes[640].epsilonSet = {_nodes[i] for i in [646]}


_nodes[641].epsilonSet = {_nodes[i] for i in [642, 780]}


_nodes[642].nextSet = {_nodes[i] for i in [780]}


_nodes[643].epsilonSet = {_nodes[i] for i in [642, 780, 645]}


_nodes[644].nextSet = {_nodes[i] for i in [642, 780, 645]}


_nodes[645].nextSet = {_nodes[i] for i in [644]}


_nodes[646].nextSet = {_nodes[i] for i in [642, 780, 645]}


_nodes[647].epsilonSet = {_nodes[i] for i in [656, 655, 653]}


_nodes[648].epsilonSet = {_nodes[i] for i in [655, 653]}


_nodes[649].epsilonSet = {_nodes[i] for i in [650, 780]}


_nodes[650].nextSet = {_nodes[i] for i in [780]}


_nodes[651].epsilonSet = {_nodes[i] for i in [780, 650, 652]}


_nodes[652].nextSet = {_nodes[i] for i in [780, 650]}


_nodes[653].nextSet = {_nodes[i] for i in [650, 780, 652]}


_nodes[654].epsilonSet = {_nodes[i] for i in [655, 653]}


_nodes[655].nextSet = {_nodes[i] for i in [653]}


_nodes[656].nextSet = {_nodes[i] for i in [780]}


_nodes[657].epsilonSet = {_nodes[i] for i in [660]}


_nodes[658].epsilonSet = {_nodes[i] for i in [780, 659]}


_nodes[659].nextSet = {_nodes[i] for i in [780]}


_nodes[660].nextSet = {_nodes[i] for i in [780, 659]}


_nodes[661].epsilonSet = {_nodes[i] for i in [671, 670]}


_nodes[662].epsilonSet = {_nodes[i] for i in [780, 663]}


_nodes[663].nextSet = {_nodes[i] for i in [780]}


_nodes[664].epsilonSet = {_nodes[i] for i in [780, 668, 663]}


_nodes[665].epsilonSet = {_nodes[i] for i in [667, 666]}


_nodes[666].nextSet = {_nodes[i] for i in [780, 668, 663]}


_nodes[667].nextSet = {_nodes[i] for i in [780, 668, 663]}


_nodes[668].nextSet = {_nodes[i] for i in [667, 666]}


_nodes[669].epsilonSet = {_nodes[i] for i in [671, 670]}


_nodes[670].nextSet = {_nodes[i] for i in [780, 668, 663]}


_nodes[671].nextSet = {_nodes[i] for i in [780, 668, 663]}


_nodes[672].epsilonSet = {_nodes[i] for i in [678]}


_nodes[673].epsilonSet = {_nodes[i] for i in [780, 674]}


_nodes[674].nextSet = {_nodes[i] for i in [780]}


_nodes[675].epsilonSet = {_nodes[i] for i in [780, 677, 674]}


_nodes[676].nextSet = {_nodes[i] for i in [780, 677, 674]}


_nodes[677].nextSet = {_nodes[i] for i in [676]}


_nodes[678].nextSet = {_nodes[i] for i in [780, 677, 674]}


_nodes[679].epsilonSet = {_nodes[i] for i in [717, 693, 713, 692]}


_nodes[680].epsilonSet = {_nodes[i] for i in [693, 692]}


_nodes[681].epsilonSet = {_nodes[i] for i in [690, 689, 780, 684]}


_nodes[682].epsilonSet = {_nodes[i] for i in [780, 689, 684]}


_nodes[683].epsilonSet = {_nodes[i] for i in [780, 684]}


_nodes[684].nextSet = {_nodes[i] for i in [780]}


_nodes[685].epsilonSet = {_nodes[i] for i in [780, 684, 689]}


_nodes[686].epsilonSet = {_nodes[i] for i in [688, 687]}


_nodes[687].nextSet = {_nodes[i] for i in [780, 684, 689]}


_nodes[688].nextSet = {_nodes[i] for i in [780, 684, 689]}


_nodes[689].nextSet = {_nodes[i] for i in [688, 687]}


_nodes[690].nextSet = {_nodes[i] for i in [780]}


_nodes[691].epsilonSet = {_nodes[i] for i in [693, 692]}


_nodes[692].nextSet = {_nodes[i] for i in [780, 690, 684, 689]}


_nodes[693].nextSet = {_nodes[i] for i in [780, 690, 684, 689]}


_nodes[694].epsilonSet = {_nodes[i] for i in [713, 717]}


_nodes[695].epsilonSet = {_nodes[i] for i in [708, 709, 698, 780]}


_nodes[696].epsilonSet = {_nodes[i] for i in [708, 698, 780]}


_nodes[697].epsilonSet = {_nodes[i] for i in [780, 698]}


_nodes[698].nextSet = {_nodes[i] for i in [780]}


_nodes[699].epsilonSet = {_nodes[i] for i in [780, 708, 698]}


_nodes[700].epsilonSet = {_nodes[i] for i in [703, 707]}


_nodes[701].epsilonSet = {_nodes[i] for i in [703]}


_nodes[702].nextSet = {_nodes[i] for i in [780, 708, 698]}


_nodes[703].nextSet = {_nodes[i] for i in [702]}


_nodes[704].epsilonSet = {_nodes[i] for i in [707]}


_nodes[705].nextSet = {_nodes[i] for i in [780, 708, 698]}


_nodes[706].nextSet = {_nodes[i] for i in [705]}


_nodes[707].nextSet = {_nodes[i] for i in [706]}


_nodes[708].nextSet = {_nodes[i] for i in [703, 707]}


_nodes[709].nextSet = {_nodes[i] for i in [780]}


_nodes[710].epsilonSet = {_nodes[i] for i in [713, 717]}


_nodes[711].epsilonSet = {_nodes[i] for i in [713]}


_nodes[712].nextSet = {_nodes[i] for i in [780, 708, 709, 698]}


_nodes[713].nextSet = {_nodes[i] for i in [712]}


_nodes[714].epsilonSet = {_nodes[i] for i in [717]}


_nodes[715].nextSet = {_nodes[i] for i in [780, 708, 709, 698]}


_nodes[716].nextSet = {_nodes[i] for i in [715]}


_nodes[717].nextSet = {_nodes[i] for i in [716]}


_nodes[718].epsilonSet = {_nodes[i] for i in [727]}


_nodes[719].nextSet = {_nodes[i] for i in [780]}


_nodes[720].nextSet = {_nodes[i] for i in [719]}


_nodes[721].epsilonSet = {_nodes[i] for i in [725, 720]}


_nodes[722].nextSet = {_nodes[i] for i in [720]}


_nodes[723].epsilonSet = {_nodes[i] for i in [724, 722]}


_nodes[724].nextSet = {_nodes[i] for i in [722]}


_nodes[725].nextSet = {_nodes[i] for i in [724, 722]}


_nodes[726].nextSet = {_nodes[i] for i in [725, 720]}


_nodes[727].nextSet = {_nodes[i] for i in [726]}


_nodes[728].epsilonSet = {_nodes[i] for i in [734]}


_nodes[729].epsilonSet = {_nodes[i] for i in [780, 730]}


_nodes[730].nextSet = {_nodes[i] for i in [780]}


_nodes[731].epsilonSet = {_nodes[i] for i in [780, 733, 730]}


_nodes[732].nextSet = {_nodes[i] for i in [780, 733, 730]}


_nodes[733].nextSet = {_nodes[i] for i in [732]}


_nodes[734].nextSet = {_nodes[i] for i in [780, 733, 730]}


_nodes[735].epsilonSet = {_nodes[i] for i in [749, 745, 741, 738]}


_nodes[736].epsilonSet = {_nodes[i] for i in [738]}


_nodes[737].nextSet = {_nodes[i] for i in [780]}


_nodes[738].nextSet = {_nodes[i] for i in [737]}


_nodes[739].epsilonSet = {_nodes[i] for i in [741]}


_nodes[740].nextSet = {_nodes[i] for i in [780]}


_nodes[741].nextSet = {_nodes[i] for i in [740]}


_nodes[742].epsilonSet = {_nodes[i] for i in [745]}


_nodes[743].nextSet = {_nodes[i] for i in [780]}


_nodes[744].nextSet = {_nodes[i] for i in [743]}


_nodes[745].nextSet = {_nodes[i] for i in [744]}


_nodes[746].epsilonSet = {_nodes[i] for i in [749]}


_nodes[747].epsilonSet = {_nodes[i] for i in [780, 748]}


_nodes[748].nextSet = {_nodes[i] for i in [780]}


_nodes[749].nextSet = {_nodes[i] for i in [780, 748]}


_nodes[750].epsilonSet = {_nodes[i] for i in [751, 752]}


_nodes[751].nextSet = {_nodes[i] for i in [780]}


_nodes[752].nextSet = {_nodes[i] for i in [780]}


_nodes[753].epsilonSet = {_nodes[i] for i in [759]}


_nodes[754].epsilonSet = {_nodes[i] for i in [780, 755]}


_nodes[755].nextSet = {_nodes[i] for i in [780]}


_nodes[756].nextSet = {_nodes[i] for i in [780, 755]}


_nodes[757].nextSet = {_nodes[i] for i in [756]}


_nodes[758].nextSet = {_nodes[i] for i in [757]}


_nodes[759].nextSet = {_nodes[i] for i in [758]}


_nodes[760].epsilonSet = {_nodes[i] for i in [763, 761]}


_nodes[761].nextSet = {_nodes[i] for i in [780]}


_nodes[762].epsilonSet = {_nodes[i] for i in [763, 761]}


_nodes[763].nextSet = {_nodes[i] for i in [761]}


_nodes[764].epsilonSet = {_nodes[i] for i in [768]}


_nodes[765].epsilonSet = {_nodes[i] for i in [766, 780]}


_nodes[766].nextSet = {_nodes[i] for i in [780]}


_nodes[767].nextSet = {_nodes[i] for i in [766, 780]}


_nodes[768].nextSet = {_nodes[i] for i in [767]}


_nodes[769].epsilonSet = {_nodes[i] for i in [770]}


_nodes[770].nextSet = {_nodes[i] for i in [780]}


_nodes[771].epsilonSet = {_nodes[i] for i in [774]}


_nodes[772].epsilonSet = {_nodes[i] for i in [780, 773]}


_nodes[773].nextSet = {_nodes[i] for i in [780]}


_nodes[774].nextSet = {_nodes[i] for i in [780, 773]}


_nodes[775].epsilonSet = {_nodes[i] for i in [779, 776]}


_nodes[776].nextSet = {_nodes[i] for i in [780]}


_nodes[777].epsilonSet = {_nodes[i] for i in [779]}


_nodes[778].nextSet = {_nodes[i] for i in [780]}


_nodes[779].nextSet = {_nodes[i] for i in [778]}


successGrammarNode = next(n for n in _nodes if n.kind == "s")

grammarSet = {}

grammarSet[Token.single_input] = Grammar(
    Token.single_input,
    _nodes[0],
    {
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.TStringStart,
        Token.Newline,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.Lbrace,
        Token.Tilde,
        Token.At,
        Token.Ellipsis,
        Token.KW_False,
        Token.KW_None,
        Token.KW_True,
        Token.KW_assert,
        Token.KW_async,
        Token.KW_await,
        Token.KW_break,
        Token.KW_class,
        Token.KW_continue,
        Token.KW_def,
        Token.KW_del,
        Token.KW_for,
        Token.KW_from,
        Token.KW_global,
        Token.KW_if,
        Token.KW_import,
        Token.KW_lambda,
        Token.KW_nonlocal,
        Token.KW_not,
        Token.KW_pass,
        Token.KW_raise,
        Token.KW_return,
        Token.KW_try,
        Token.KW_while,
        Token.KW_with,
        Token.KW_yield,
    },
)

grammarSet[Token.file_input] = Grammar(
    Token.file_input,
    _nodes[6],
    {
        Token.Endmarker,
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.TStringStart,
        Token.Newline,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.Lbrace,
        Token.Tilde,
        Token.At,
        Token.Ellipsis,
        Token.KW_False,
        Token.KW_None,
        Token.KW_True,
        Token.KW_assert,
        Token.KW_async,
        Token.KW_await,
        Token.KW_break,
        Token.KW_class,
        Token.KW_continue,
        Token.KW_def,
        Token.KW_del,
        Token.KW_for,
        Token.KW_from,
        Token.KW_global,
        Token.KW_if,
        Token.KW_import,
        Token.KW_lambda,
        Token.KW_nonlocal,
        Token.KW_not,
        Token.KW_pass,
        Token.KW_raise,
        Token.KW_return,
        Token.KW_try,
        Token.KW_while,
        Token.KW_with,
        Token.KW_yield,
    },
)

grammarSet[Token.eval_input] = Grammar(
    Token.eval_input,
    _nodes[11],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.decorator] = Grammar(
    Token.decorator,
    _nodes[15],
    {
        Token.At,
    },
)

grammarSet[Token.decorators] = Grammar(
    Token.decorators,
    _nodes[24],
    {
        Token.At,
    },
)

grammarSet[Token.decorated] = Grammar(
    Token.decorated,
    _nodes[26],
    {
        Token.At,
    },
)

grammarSet[Token.async_funcdef] = Grammar(
    Token.async_funcdef,
    _nodes[32],
    {
        Token.KW_async,
    },
)

grammarSet[Token.funcdef] = Grammar(
    Token.funcdef,
    _nodes[35],
    {
        Token.KW_def,
    },
)

grammarSet[Token.parameters] = Grammar(
    Token.parameters,
    _nodes[44],
    {
        Token.Lpar,
    },
)

grammarSet[Token.typedargslist] = Grammar(
    Token.typedargslist,
    _nodes[49],
    {
        Token.Star,
        Token.Name,
        Token.Doublestar,
    },
)

grammarSet[Token.tfpdef] = Grammar(
    Token.tfpdef,
    _nodes[108],
    {
        Token.Name,
    },
)

grammarSet[Token.varargslist] = Grammar(
    Token.varargslist,
    _nodes[113],
    {
        Token.Star,
        Token.Name,
        Token.Doublestar,
    },
)

grammarSet[Token.vfpdef] = Grammar(
    Token.vfpdef,
    _nodes[172],
    {
        Token.Name,
    },
)

grammarSet[Token.stmt] = Grammar(
    Token.stmt,
    _nodes[174],
    {
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.Lbrace,
        Token.Tilde,
        Token.At,
        Token.Ellipsis,
        Token.KW_False,
        Token.KW_None,
        Token.KW_True,
        Token.KW_assert,
        Token.KW_async,
        Token.KW_await,
        Token.KW_break,
        Token.KW_class,
        Token.KW_continue,
        Token.KW_def,
        Token.KW_del,
        Token.KW_for,
        Token.KW_from,
        Token.KW_global,
        Token.KW_if,
        Token.KW_import,
        Token.KW_lambda,
        Token.KW_nonlocal,
        Token.KW_not,
        Token.KW_pass,
        Token.KW_raise,
        Token.KW_return,
        Token.KW_try,
        Token.KW_while,
        Token.KW_with,
        Token.KW_yield,
    },
)

grammarSet[Token.simple_stmt] = Grammar(
    Token.simple_stmt,
    _nodes[177],
    {
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
        Token.KW_False,
        Token.KW_None,
        Token.KW_True,
        Token.KW_assert,
        Token.KW_await,
        Token.KW_break,
        Token.KW_continue,
        Token.KW_del,
        Token.KW_from,
        Token.KW_global,
        Token.KW_import,
        Token.KW_lambda,
        Token.KW_nonlocal,
        Token.KW_not,
        Token.KW_pass,
        Token.KW_raise,
        Token.KW_return,
        Token.KW_yield,
    },
)

grammarSet[Token.small_stmt] = Grammar(
    Token.small_stmt,
    _nodes[185],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.KW_assert,
        Token.Number,
        Token.FStringStart,
        Token.KW_break,
        Token.KW_await,
        Token.KW_continue,
        Token.String,
        Token.TStringStart,
        Token.KW_del,
        Token.Lpar,
        Token.Lsqb,
        Token.KW_from,
        Token.KW_global,
        Token.KW_import,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.Star,
        Token.KW_not,
        Token.KW_nonlocal,
        Token.KW_pass,
        Token.KW_raise,
        Token.KW_return,
        Token.Lbrace,
        Token.KW_yield,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.expr_stmt] = Grammar(
    Token.expr_stmt,
    _nodes[194],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.Star,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.annassign] = Grammar(
    Token.annassign,
    _nodes[208],
    {
        Token.Colon,
    },
)

grammarSet[Token.testlist_star_expr] = Grammar(
    Token.testlist_star_expr,
    _nodes[214],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.Star,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.augassign] = Grammar(
    Token.augassign,
    _nodes[225],
    {
        Token.Plusequal,
        Token.Minequal,
        Token.Starequal,
        Token.Slashequal,
        Token.Percentequal,
        Token.Amperequal,
        Token.Vbarequal,
        Token.Circumflexequal,
        Token.Leftshiftequal,
        Token.Rightshiftequal,
        Token.Doublestarequal,
        Token.Doubleslashequal,
        Token.Atequal,
    },
)

grammarSet[Token.del_stmt] = Grammar(
    Token.del_stmt,
    _nodes[239],
    {
        Token.KW_del,
    },
)

grammarSet[Token.pass_stmt] = Grammar(
    Token.pass_stmt,
    _nodes[242],
    {
        Token.KW_pass,
    },
)

grammarSet[Token.flow_stmt] = Grammar(
    Token.flow_stmt,
    _nodes[244],
    {
        Token.KW_yield,
        Token.KW_break,
        Token.KW_continue,
        Token.KW_raise,
        Token.KW_return,
    },
)

grammarSet[Token.break_stmt] = Grammar(
    Token.break_stmt,
    _nodes[250],
    {
        Token.KW_break,
    },
)

grammarSet[Token.continue_stmt] = Grammar(
    Token.continue_stmt,
    _nodes[252],
    {
        Token.KW_continue,
    },
)

grammarSet[Token.return_stmt] = Grammar(
    Token.return_stmt,
    _nodes[254],
    {
        Token.KW_return,
    },
)

grammarSet[Token.yield_stmt] = Grammar(
    Token.yield_stmt,
    _nodes[258],
    {
        Token.KW_yield,
    },
)

grammarSet[Token.raise_stmt] = Grammar(
    Token.raise_stmt,
    _nodes[260],
    {
        Token.KW_raise,
    },
)

grammarSet[Token.import_stmt] = Grammar(
    Token.import_stmt,
    _nodes[267],
    {
        Token.KW_from,
        Token.KW_import,
    },
)

grammarSet[Token.import_name] = Grammar(
    Token.import_name,
    _nodes[270],
    {
        Token.KW_import,
    },
)

grammarSet[Token.import_from] = Grammar(
    Token.import_from,
    _nodes[273],
    {
        Token.KW_from,
    },
)

grammarSet[Token.import_as_name] = Grammar(
    Token.import_as_name,
    _nodes[292],
    {
        Token.Name,
    },
)

grammarSet[Token.dotted_as_name] = Grammar(
    Token.dotted_as_name,
    _nodes[297],
    {
        Token.Name,
    },
)

grammarSet[Token.import_as_names] = Grammar(
    Token.import_as_names,
    _nodes[302],
    {
        Token.Name,
    },
)

grammarSet[Token.dotted_as_names] = Grammar(
    Token.dotted_as_names,
    _nodes[309],
    {
        Token.Name,
    },
)

grammarSet[Token.dotted_name] = Grammar(
    Token.dotted_name,
    _nodes[314],
    {
        Token.Name,
    },
)

grammarSet[Token.global_stmt] = Grammar(
    Token.global_stmt,
    _nodes[319],
    {
        Token.KW_global,
    },
)

grammarSet[Token.nonlocal_stmt] = Grammar(
    Token.nonlocal_stmt,
    _nodes[325],
    {
        Token.KW_nonlocal,
    },
)

grammarSet[Token.assert_stmt] = Grammar(
    Token.assert_stmt,
    _nodes[331],
    {
        Token.KW_assert,
    },
)

grammarSet[Token.compound_stmt] = Grammar(
    Token.compound_stmt,
    _nodes[337],
    {
        Token.KW_while,
        Token.KW_with,
        Token.KW_async,
        Token.KW_class,
        Token.KW_def,
        Token.KW_for,
        Token.KW_if,
        Token.At,
        Token.KW_try,
    },
)

grammarSet[Token.async_stmt] = Grammar(
    Token.async_stmt,
    _nodes[347],
    {
        Token.KW_async,
    },
)

grammarSet[Token.if_stmt] = Grammar(
    Token.if_stmt,
    _nodes[353],
    {
        Token.KW_if,
    },
)

grammarSet[Token.while_stmt] = Grammar(
    Token.while_stmt,
    _nodes[367],
    {
        Token.KW_while,
    },
)

grammarSet[Token.for_stmt] = Grammar(
    Token.for_stmt,
    _nodes[376],
    {
        Token.KW_for,
    },
)

grammarSet[Token.try_stmt] = Grammar(
    Token.try_stmt,
    _nodes[387],
    {
        Token.KW_try,
    },
)

grammarSet[Token.with_stmt] = Grammar(
    Token.with_stmt,
    _nodes[409],
    {
        Token.KW_with,
    },
)

grammarSet[Token.with_item] = Grammar(
    Token.with_item,
    _nodes[417],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.except_clause] = Grammar(
    Token.except_clause,
    _nodes[422],
    {
        Token.KW_except,
    },
)

grammarSet[Token.suite] = Grammar(
    Token.suite,
    _nodes[429],
    {
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.TStringStart,
        Token.Newline,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
        Token.KW_False,
        Token.KW_None,
        Token.KW_True,
        Token.KW_assert,
        Token.KW_await,
        Token.KW_break,
        Token.KW_continue,
        Token.KW_del,
        Token.KW_from,
        Token.KW_global,
        Token.KW_import,
        Token.KW_lambda,
        Token.KW_nonlocal,
        Token.KW_not,
        Token.KW_pass,
        Token.KW_raise,
        Token.KW_return,
        Token.KW_yield,
    },
)

grammarSet[Token.test] = Grammar(
    Token.test,
    _nodes[436],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.innertest] = Grammar(
    Token.innertest,
    _nodes[441],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.test_nocond] = Grammar(
    Token.test_nocond,
    _nodes[450],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.lambdef] = Grammar(
    Token.lambdef,
    _nodes[453],
    {
        Token.KW_lambda,
    },
)

grammarSet[Token.lambdef_nocond] = Grammar(
    Token.lambdef_nocond,
    _nodes[459],
    {
        Token.KW_lambda,
    },
)

grammarSet[Token.or_test] = Grammar(
    Token.or_test,
    _nodes[465],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.and_test] = Grammar(
    Token.and_test,
    _nodes[470],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.not_test] = Grammar(
    Token.not_test,
    _nodes[475],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.comparison] = Grammar(
    Token.comparison,
    _nodes[480],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.comp_op] = Grammar(
    Token.comp_op,
    _nodes[485],
    {
        Token.Eqequal,
        Token.Notequal,
        Token.Lessequal,
        Token.Greaterequal,
        Token.KW_in,
        Token.KW_is,
        Token.KW_not,
        Token.Less,
        Token.Greater,
        Token.PEP401,
    },
)

grammarSet[Token.star_expr] = Grammar(
    Token.star_expr,
    _nodes[501],
    {
        Token.Star,
    },
)

grammarSet[Token.expr] = Grammar(
    Token.expr,
    _nodes[504],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.xor_expr] = Grammar(
    Token.xor_expr,
    _nodes[509],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.and_expr] = Grammar(
    Token.and_expr,
    _nodes[514],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.shift_expr] = Grammar(
    Token.shift_expr,
    _nodes[519],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.arith_expr] = Grammar(
    Token.arith_expr,
    _nodes[526],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.term] = Grammar(
    Token.term,
    _nodes[533],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.factor] = Grammar(
    Token.factor,
    _nodes[543],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.Lbrace,
        Token.Bytes,
        Token.KW_True,
        Token.FStringStart,
        Token.KW_await,
        Token.Number,
        Token.String,
        Token.TStringStart,
        Token.Tilde,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Ellipsis,
    },
)

grammarSet[Token.power] = Grammar(
    Token.power,
    _nodes[551],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.Lbrace,
        Token.Bytes,
        Token.KW_True,
        Token.FStringStart,
        Token.KW_await,
        Token.Number,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Ellipsis,
    },
)

grammarSet[Token.atom_expr] = Grammar(
    Token.atom_expr,
    _nodes[556],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.Lbrace,
        Token.Bytes,
        Token.KW_True,
        Token.FStringStart,
        Token.KW_await,
        Token.Number,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Ellipsis,
    },
)

grammarSet[Token.fstring_format_spec] = Grammar(
    Token.fstring_format_spec,
    _nodes[561],
    {
        Token.Lbrace,
        Token.FStringMiddle,
    },
)

grammarSet[Token.fstring_replacement_field] = Grammar(
    Token.fstring_replacement_field,
    _nodes[564],
    {
        Token.Lbrace,
    },
)

grammarSet[Token.fstring] = Grammar(
    Token.fstring,
    _nodes[578],
    {
        Token.FStringStart,
    },
)

grammarSet[Token.tstring] = Grammar(
    Token.tstring,
    _nodes[582],
    {
        Token.TStringStart,
    },
)

grammarSet[Token.atom] = Grammar(
    Token.atom,
    _nodes[586],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.Lbrace,
        Token.Bytes,
        Token.KW_True,
        Token.FStringStart,
        Token.Number,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Ellipsis,
    },
)

grammarSet[Token.testlist_comp] = Grammar(
    Token.testlist_comp,
    _nodes[613],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.trailer] = Grammar(
    Token.trailer,
    _nodes[627],
    {
        Token.Lsqb,
        Token.Lpar,
        Token.Dot,
    },
)

grammarSet[Token.subscriptlist] = Grammar(
    Token.subscriptlist,
    _nodes[640],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.KW_True,
        Token.KW_await,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Colon,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.subscript] = Grammar(
    Token.subscript,
    _nodes[647],
    {
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Colon,
        Token.Plus,
        Token.Minus,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
        Token.KW_False,
        Token.KW_None,
        Token.KW_True,
        Token.KW_await,
        Token.KW_lambda,
        Token.KW_not,
    },
)

grammarSet[Token.sliceop] = Grammar(
    Token.sliceop,
    _nodes[657],
    {
        Token.Colon,
    },
)

grammarSet[Token.exprlist] = Grammar(
    Token.exprlist,
    _nodes[661],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.testlist] = Grammar(
    Token.testlist,
    _nodes[672],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)

grammarSet[Token.dictorsetmaker] = Grammar(
    Token.dictorsetmaker,
    _nodes[679],
    {
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.Lbrace,
        Token.Tilde,
        Token.Doublestar,
        Token.Ellipsis,
        Token.KW_False,
        Token.KW_None,
        Token.KW_True,
        Token.KW_await,
        Token.KW_lambda,
        Token.KW_not,
    },
)

grammarSet[Token.classdef] = Grammar(
    Token.classdef,
    _nodes[718],
    {
        Token.KW_class,
    },
)

grammarSet[Token.arglist] = Grammar(
    Token.arglist,
    _nodes[728],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.KW_True,
        Token.KW_await,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Doublestar,
        Token.Ellipsis,
    },
)

grammarSet[Token.argument] = Grammar(
    Token.argument,
    _nodes[735],
    {
        Token.Name,
        Token.Number,
        Token.Bytes,
        Token.String,
        Token.FStringStart,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.Plus,
        Token.Minus,
        Token.Star,
        Token.Lbrace,
        Token.Tilde,
        Token.Doublestar,
        Token.Ellipsis,
        Token.KW_False,
        Token.KW_None,
        Token.KW_True,
        Token.KW_await,
        Token.KW_lambda,
        Token.KW_not,
    },
)

grammarSet[Token.comp_iter] = Grammar(
    Token.comp_iter,
    _nodes[750],
    {
        Token.KW_for,
        Token.KW_if,
        Token.KW_async,
    },
)

grammarSet[Token.sync_comp_for] = Grammar(
    Token.sync_comp_for,
    _nodes[753],
    {
        Token.KW_for,
    },
)

grammarSet[Token.comp_for] = Grammar(
    Token.comp_for,
    _nodes[760],
    {
        Token.KW_for,
        Token.KW_async,
    },
)

grammarSet[Token.comp_if] = Grammar(
    Token.comp_if,
    _nodes[764],
    {
        Token.KW_if,
    },
)

grammarSet[Token.encoding_decl] = Grammar(
    Token.encoding_decl,
    _nodes[769],
    {
        Token.Name,
    },
)

grammarSet[Token.yield_expr] = Grammar(
    Token.yield_expr,
    _nodes[771],
    {
        Token.KW_yield,
    },
)

grammarSet[Token.yield_arg] = Grammar(
    Token.yield_arg,
    _nodes[775],
    {
        Token.KW_False,
        Token.KW_None,
        Token.Name,
        Token.KW_True,
        Token.Bytes,
        Token.Number,
        Token.FStringStart,
        Token.KW_await,
        Token.String,
        Token.TStringStart,
        Token.Lpar,
        Token.Lsqb,
        Token.KW_from,
        Token.Plus,
        Token.Minus,
        Token.KW_lambda,
        Token.KW_not,
        Token.Lbrace,
        Token.Tilde,
        Token.Ellipsis,
    },
)
