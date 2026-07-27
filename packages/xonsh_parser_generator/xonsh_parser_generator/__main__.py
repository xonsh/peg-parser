from argparse import ArgumentParser
from pathlib import Path

import xonsh_peg_parser
from pegen.build import build_parser

from .generator import XonshParserGenerator


def main(output_file=None, grammar_file=None):
    output_file = output_file or Path(xonsh_peg_parser.__file__).with_name("parser.py").resolve()
    grammar_file = grammar_file or Path(__file__).with_name("xonsh.gram").resolve()
    grammar, *_ = build_parser(str(grammar_file))
    with output_file.open("w") as file:
        gen = XonshParserGenerator(grammar, file, memoize_all=True)
        gen.generate(str(grammar_file))
    return gen


def cli_parser():
    parser = ArgumentParser()
    parser.add_argument("-g", type=Path)
    parser.add_argument("-o", type=Path)
    return parser


if __name__ == "__main__":
    args = cli_parser().parse_args()
    main(args.o, args.g)
