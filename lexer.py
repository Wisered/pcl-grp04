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

    #ignore les espaces
    def skip_whitespace(self):
        return 0

    #ignore les commentaires
    def skip_comment(self):
        return 0

    #gère les sauts de ligne et l'indentation (et donc la pile)
    def handle_newline(self):
        return 0

    #récupère un identificateur ou un mot clé
    def collect_identifier_or_keyword(self):
        return 0

    #récupère un entier
    def collect_integer(self):
        return 0

    #récupère une chaîne de caractères
    def collect_string(self):
        return 0

    #récupère un symbole ou un opérateur
    def collect_symbol_or_operator(self):
        return 0
