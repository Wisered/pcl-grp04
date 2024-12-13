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

    # for_stmt -> FOR IDENTIFIER IN expr COLON suite
    def for_stmt(self):
        self.consume(FOR)
        if self.current_token.type_code != IDENTIFIER:
            self.error("Expected identifier after 'for'")
        self.consume(IDENTIFIER)
        self.expect(IN)
        self.expr()
        self.expect(COLON)
        self.suite()

    # simple_stmt -> assign_stmt | return_stmt | print_stmt | expr_stmt | unary_expr_stmt
    def simple_stmt(self):
        if self.current_token.type_code == IDENTIFIER:
            next_token = self.peek()
            if next_token.type_code == EQUAL:
                self.assign_stmt()
            else:
                self.expr_stmt()
        elif self.current_token.type_code == RETURN:
            self.return_stmt()
        elif self.current_token.type_code == PRINT:
            self.print_stmt()
        elif self.current_token.type_code in (MINUS, NOT):
            self.unary_expr_stmt()
        else:
            self.expr_stmt()

    # assign_stmt -> IDENTIFIER EQUAL expr
    def assign_stmt(self):
        self.consume(IDENTIFIER)
        self.expect(EQUAL)
        self.expr()

    # return_stmt -> RETURN expr
    def return_stmt(self):
        self.consume(RETURN)
        self.expr()

    # print_stmt -> PRINT LPAREN expr RPAREN
    def print_stmt(self):
        self.consume(PRINT)
        self.expect(LPAREN)
        self.expr()
        self.expect(RPAREN)

    # unary_expr_stmt -> (MINUS | NOT) expr
    def unary_expr_stmt(self):
        if self.current_token.type_code == MINUS:
            self.consume(MINUS)
        elif self.current_token.type_code == NOT:
            self.consume(NOT)
        else:
            self.error("Expected unary operator")
        self.expr()

    # expr_stmt -> expr
    def expr_stmt(self):
        self.expr()

    # expr -> or_expr
    def expr(self):
        self.or_expr()

    # or_expr -> and_expr (OR and_expr)*
    def or_expr(self):
        self.and_expr()
        while self.current_token.type_code == OR:
            self.consume(OR)
            self.and_expr()

    # and_expr -> comp_expr (AND comp_expr)*
    def and_expr(self):
        self.comp_expr()
        while self.current_token.type_code == AND:
            self.consume(AND)
            self.comp_expr()

# comp_expr -> arith_expr (comp_op arith_expr)?
    def comp_expr(self):
        self.arith_expr()
        if self.current_token.type_code in (LT, LE, GT, GE, EQ, NE):
            self.comp_op()
            self.arith_expr()

    # comp_op -> LT | LE | GT | GE | EQ | NE
    def comp_op(self):
        token_type = self.current_token.type_code
        if token_type in (LT, LE, GT, GE, EQ, NE):
            self.consume(token_type)
        else:
            self.error("Invalid comparison operator")

    # arith_expr -> term (arith_op term)*
    def arith_expr(self):
        self.term()
        while self.current_token.type_code in (PLUS, MINUS):
            self.arith_op()
            self.term()

    # arith_op -> PLUS | MINUS
    def arith_op(self):
        token_type = self.current_token.type_code
        if token_type == PLUS:
            self.consume(PLUS)
        elif token_type == MINUS:
            self.consume(MINUS)
        else:
            self.error("Invalid arithmetic operator")

    # term -> factor (term_op factor)*
    def term(self):
        self.factor()
        while self.current_token.type_code in (TIMES, DIVIDE, MOD):
            self.term_op()
            self.factor()

    # term_op -> TIMES | DIVIDE | MOD
    def term_op(self):
        token_type = self.current_token.type_code
        if token_type == TIMES:
            self.consume(TIMES)
        elif token_type == DIVIDE:
            self.consume(DIVIDE)
        elif token_type == MOD:
            self.consume(MOD)
        else:
            self.error("Invalid term operator")

    # factor -> (MINUS | NOT) factor | primary
    def factor(self):
        if self.current_token.type_code == MINUS:
            self.consume(MINUS)
            self.factor()
        elif self.current_token.type_code == NOT:
            self.consume(NOT)
            self.factor()
        else:
            self.primary()

    # primary -> INTEGER | STRING | IDENTIFIER expr_prime | LPAREN expr RPAREN | LBRACKET E RBRACKET
    def primary(self):
        token = self.current_token
        if token.type_code == INTEGER:
            self.consume(INTEGER)
        elif token.type_code == STRING:
            self.consume(STRING)
        elif token.type_code == IDENTIFIER:
            self.consume(IDENTIFIER)
            if self.current_token.type_code == LPAREN:
                self.expr_prime()
        elif token.type_code == LPAREN:
            self.consume(LPAREN)
            self.expr()
            self.expect(RPAREN)
        elif token.type_code == LBRACKET:
            self.consume(LBRACKET)
            self.E()
            self.expect(RBRACKET)
        else:
            self.error("Invalid primary expression")

    # expr_prime -> LPAREN E RPAREN | Îµ
    def expr_prime(self):
        if self.current_token.type_code == LPAREN:
            self.consume(LPAREN)
            self.E()
            self.expect(RPAREN)

    # E -> expr (COMMA expr)*
    def E(self):
        self.expr()
        while self.current_token.type_code == COMMA:
            self.consume(COMMA)
            self.expr()
