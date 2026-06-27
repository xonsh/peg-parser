from .grammar_data import GrammarNode, grammarSet, successGrammarNode
from .token_type import Token


def match_token(node: GrammarNode, token: Token) -> bool:
    if node.token.is_terminator():
        if node is successGrammarNode:
            return True
        else:
            return node.token == token
    else:
        # non-terminator
        return token in grammarSet[node.token].firstSet
