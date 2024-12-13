from Token import *
from dico import *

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
        self.isInString = False 

    #avance au caractère suivant dans le code source
    def next(self):
        self.position += 1
        if self.position < len(self.code):
            self.current_char = self.code[self.position]
            if self.current_char == '\n':
                self.line += 1
                self.column = 0
            else:
                self.column += 1
        else:
            self.current_char = None
        
    #regarde le caractère suivant dans le code source
    def peek(self):
        peek_pos = self.position + 1
        if peek_pos < len(self.code):
            return self.code[peek_pos]
        else:
            return None

    #renvoi la liste de tokens correspondant au code source
    def tokenize(self):
        while self.current_char is not None:
            if self.current_char == ' ':
                self.skip_whitespace()
            elif self.current_char == '#':
                self.skip_comment()
            elif self.current_char == '\n':
                self.handle_newline()
            elif self.current_char.isalpha() or self.current_char == '_':
                self.tokens.append(self.collect_identifier_or_keyword())
            elif self.current_char.isdigit():
                self.tokens.append(self.collect_integer())
            elif self.current_char == '"':
                self.tokens.append(self.collect_string())
            elif self.current_char in SYMBOLS or self.current_char in ('<', '>', '!', '=', '/'):
                self.tokens.append(self.collect_symbol_or_operator())
            else:
                self.error(f'Caractère inattendu {self.current_char!r} à la ligne {self.line}, colonne {self.column}')
                
        while len(self.indent_stack) > 1:
            self.indent_stack.pop()
            self.tokens.append(Token(TOKENS['END'], line=self.line, column=self.column))
            
        self.tokens.append(Token(TOKENS['EOF'], line=self.line, column=self.column))
        return self.tokens

    #ignore les espaces
    def skip_whitespace(self):
        while self.current_char is not None and self.current_char == ' ':
            self.next()

    #ignore les commentaires
    def skip_comment(self):
        while self.current_char is not None and self.current_char != '\n':
            self.next()

    #gère les sauts de ligne et l'indentation (et donc la pile)
    def handle_newline(self):
        self.tokens.append(Token(TOKENS['NEWLINE'], line=self.line, column=self.column))
        self.next()
        indentation = 0

        while self.current_char == ' ':
            indentation += 1
            self.next()

        current_indent = self.indent_stack[-1]

        if indentation > current_indent:
            self.indent_stack.append(indentation)
            self.tokens.append(Token(TOKENS['BEGIN'], line=self.line, column=self.column))
        elif indentation < current_indent:
            while len(self.indent_stack) > 1 and indentation < self.indent_stack[-1]:
                self.indent_stack.pop()
                self.tokens.append(Token(TOKENS['END'], line=self.line, column=self.column))
            if indentation != self.indent_stack[-1]:
                self.error(f"Erreur d'indentation à la ligne {self.line}")

     #récupère un identificateur ou un mot clé
    def collect_identifier_or_keyword(self):
        value = ""
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == '_'):
            value += self.current_char
            self.next()
        if value in KEYWORDS:
            return Token(TOKENS[value] ,value, line=self.line, column=self.column)
        return Token(TOKENS['identifier'], value, line=self.line, column=self.column)

    #récupère un entier
    def collect_integer(self):
        if self.current_char == '0' :
            if self.peek() in '0123456789' or self.peek().isalpha() or self.peek() == '_':
                self.error(f'Entier invalide à la ligne {self.line}, colonne {self.column}')
            self.next()
            return Token(TOKENS['integer'], 0, line=self.line, column=self.column)
        else :
            value = ""
            while (self.current_char is not None and self.current_char in '0123456789'):
                if self.peek() is not None and not (self.peek() in '0123456789'):
                    self.error(f'Entier invalide à la ligne {self.line}, colonne {self.column}')
                value += self.current_char
                self.next()
            return Token(TOKENS['integer'], int(value), line=self.line, column=self.column)

    #récupère une chaîne de caractères
    def collect_string(self):
        last_gui = self.line
        self.isInString = not self.isInString
        self.next()
        value = ""
        while self.current_char is not None and self.current_char != '"':
            value += self.current_char
            self.next()
        if self.current_char is None and self.isInString:
            self.error(f'Chaîne de caractères non fermée à la ligne {last_gui}')
        self.isInString = not self.isInString
        self.next()
        return Token(TOKENS['string'], value, line=self.line, column=self.column)

    #récupère un symbole ou un opérateur
    def collect_symbol_or_operator(self):
        multi = ['==', '!=', '<=', '>=', '//']
        simple = ['+', '=', '-', "*", '%', '<', '>', '(', ')', '[', ']', ':', ',']
        peek = self.peek()
        if peek is not None:
            double = self.current_char + peek
            if double in multi:
                self.next()
                self.next()
                return Token(TOKENS[double], double, line=self.line, column=self.column)

        if self.current_char in simple:
            op = self.current_char
            token = SYMBOLS[op]
            self.next()
            return Token(token, op, line=self.line, column=self.column)

        self.error(f'Symbole ou opérateur inconnu à la ligne {self.line} et colonne {self.column}')

    def error(self, message):
        raise Exception(message)
