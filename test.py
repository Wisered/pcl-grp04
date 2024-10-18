from lexer import *

def test():
    with open("test.txt", "r") as f:
        code = f.read()
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    print(tokens)



if __name__ == '__main__':
    test()