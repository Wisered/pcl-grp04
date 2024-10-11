class Lexer:
    def __init__(self, code):
        self.code = code
        self.position = -1
        self.line = 1
        self.column = 0
        self.current_char = None
        self.indent_stack = [0]
        self.tokens = []
        self.next()

    #avance au caractère suivant dans le code source
    def next(self):
        return 0
    #regarde le caractère suivant dans le code source
    def peek(self):
        return 0

    #renvoi la liste de tokens correspondant au code source
    def tokenize(self):
        return 0