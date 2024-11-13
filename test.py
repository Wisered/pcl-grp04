from lexer import *

def test():
    with open("tests/test5.txt", "r") as f:
        code = f.read()
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    for token in tokens :
        print(token)



if __name__ == '__main__':
    test()