TOKENS = {
    'and' : 0,
    'def' : 1,
    'else' : 2,
    'for' : 3,
    'if' : 4,
    'in' : 5,
    'not' : 6,
    'or' : 7,
    'print' : 8,
    'return' : 9,
    'True' : 10,
    'False' : 11,
    'None' : 12,
    'identifier' : 13,
    'integer' : 14,
    'string' : 15,
    '+' : 16,
    '-' : 17,
    '*' : 18,
    '//' : 19,
    '%' : 20,
    '<=' : 21,
    '>=' : 22,
    '>' : 23,
    '<' : 24,
    '!=' : 25,
    '==' : 26,
    '=' : 27,
    '(' : 28,
    ')' : 29,
    '[' : 30,
    ']' : 31,
    ':' : 32,
    ',' : 33,
    'BEGIN' : 34,
    'END' : 35,
    'NEWLINE' : 36,
    'EOF' : 37
}

KEYWORDS = {
    word: TOKENS[word]
    for word in ['and', 'def', 'else', 'for', 'if', 'in', 'not', 'or', 'print', 'return', 'True', 'False', 'None']
}

SYMBOLS = {
    symbol: TOKENS[symbol]
    for symbol in ['+', '-', '*', '//', '%', '<=', '>=', '>', '<', '!=', '==', '=', '(', ')', '[', ']', ':', ',']
}
