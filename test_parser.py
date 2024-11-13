from lexer import Lexer
from parser import Parser

def test():
    with open("tests/test1.txt", "r") as f:
        code = f.read()
    lexer = Lexer(code)
    tokens = lexer.tokenize()

    parser = Parser(tokens)
    parser.parse()



if __name__ == '__main__':
    test()