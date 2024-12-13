from lexer import *
import time

def test():
    with open("tests/test2.txt", "r") as f:
        code = f.read()
    
    start_time = time.perf_counter()
    
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    for i, token in enumerate(tokens):
        print(i, token)
    
    end_time = time.perf_counter()
    print(f"Temps d'exécution : {end_time - start_time:.4f} secondes")


if __name__ == '__main__':
    test()