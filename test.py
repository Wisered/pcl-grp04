from lexer import *

def test():
    lexer = Lexer("test.txt")
    lexer.tokenize()
    lexer.print_tokens()


if __name__ == '__main__':
    test()