from Token import Token
from token_const import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current_token = self.tokens[self.pos]

    #consomme le token actuel en s'assurant qu'il s'agit bien du bon
    def consume(self, type_code):
        if self.current_token.type_code == type_code:
            self.pos += 1
            if self.pos < len(self.tokens):
                self.current_token = self.tokens[self.pos]
            return True
        else:
            return False

    #vérifie que le token actuel est bien celui attendu sinon retourne une erreur
    def expect(self, type_code):
        if self.consume(type_code):
            return
        else:
            expected_name = self.get_token_name(type_code)
            actual_name = self.get_token_name(self.current_token.type_code)
            self.error(f"Expected token {expected_name}, got {actual_name}")

    #retourne une erreur en indiquant son emplacement
    def error(self, message="Syntax error"):
        raise Exception(f"{message} at line {self.current_token.line}, column {self.current_token.column}")

    #retourne le nom d'un token en fonction de la liste dans dico.py
    def get_token_name(self, type_code):
        temp_token = Token(type_code)
        return temp_token.get_token_name(type_code)

    #retourne le prochain token sans le consommer
    def peek(self):
        peek_pos = self.pos + 1
        if peek_pos < len(self.tokens):
            return self.tokens[peek_pos]
        else:
            return Token(EOF, None, self.current_token.line, self.current_token.column)

    #Parse le fichier pour s'assurer que la liste des tokens respecte la grammaire
    def parse(self):
        return None;
