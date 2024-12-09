from lexer import Lexer
from parser import Parser

def test():
    with open("tests/test10.txt", "r") as f:
        code = f.read()
    lexer = Lexer(code)
    tokens = lexer.tokenize()

    parser = Parser(tokens)
    try:
        ast = parser.parse()
        print(ast)
    except Exception as e:
        print(e)



if __name__ == '__main__':
    test()