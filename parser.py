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
        return self.file()

    # file -> N D S EOF
    def file(self):
        self.N()
        self.D()
        self.S()
        self.expect(EOF)

    # N -> NEWLINE | ε
    def N(self):
        if self.current_token.type_code == NEWLINE:
            self.consume(NEWLINE)

    # D -> DEF IDENTIFIER LPAREN I RPAREN COLON suite D | ε
    def D(self):
        while self.current_token.type_code == DEF:
            self.consume(DEF)
            if self.current_token.type_code != IDENTIFIER:
                self.error("Expected function name after 'def'")
            self.consume(IDENTIFIER)
            self.expect(LPAREN)
            self.I()
            self.expect(RPAREN)
            self.expect(COLON)
            self.suite()

    # I -> IDENTIFIER I_prime | ε
    def I(self):
        if self.current_token.type_code == IDENTIFIER:
            self.consume(IDENTIFIER)
            self.I_prime()

    # I_prime -> COMMA IDENTIFIER I_prime | ε
    def I_prime(self):
        while self.current_token.type_code == COMMA:
            self.consume(COMMA)
            if self.current_token.type_code != IDENTIFIER:
                self.error("Expected identifier after ',' in parameter list")
            self.consume(IDENTIFIER)

    # S -> stmt S | ε
    def S(self):
        while self.current_token.type_code in (DEF, IF, FOR, RETURN, PRINT, IDENTIFIER, MINUS, NOT):
            self.stmt()
            if self.current_token.type_code == NEWLINE:
                self.consume(NEWLINE)

    # suite -> simple_stmt NEWLINE | NEWLINE BEGIN S END
    def suite(self):
        if self.current_token.type_code == NEWLINE:
            self.consume(NEWLINE)
            if self.current_token.type_code == BEGIN:
                self.consume(BEGIN)
                self.S()
                self.expect(END)
            else:
                self.simple_stmt()
                self.expect(NEWLINE)
        else:
            self.error("Expected suite after ':'")

    # stmt -> if_stmt | for_stmt | simple_stmt
    def stmt(self):
        if self.current_token.type_code == IF:
            self.if_stmt()
        elif self.current_token.type_code == FOR:
            self.for_stmt()
        else:
            self.simple_stmt()

    # if_stmt -> IF expr COLON suite stmt_seconde
    def if_stmt(self):
        self.consume(IF)
        self.expr()
        self.expect(COLON)
        self.suite()
        self.stmt_seconde()

    # stmt_seconde -> ELSE COLON suite | ε
    def stmt_seconde(self):
        if self.current_token.type_code == ELSE:
            self.consume(ELSE)
            self.expect(COLON)
            self.suite()