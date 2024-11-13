from Token import Token
from dico import TOKENS

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0
        if self.tokens:
            self.current_token = self.tokens[self.position]
        else:
            self.current_token = Token(TOKENS['EOF'], line=0, column=0)
        print(self.tokens)

    def advance(self):
        self.position += 1
        print(self.position, len(self.tokens))
        print(self.current_token)
        if self.position < len(self.tokens):
            self.current_token = self.tokens[self.position]
        else:
            # No more tokens; set current_token to EOF token
            self.current_token = Token(TOKENS['EOF'], line=0, column=0)

    def consume(self, expected_type):
        if self.current_token.type_code == expected_type:
            self.advance()
        else:
            self.error(f"Expected token type {self.get_token_name(expected_type)}, got {self.get_token_name(self.current_token.type_code)} at line {self.current_token.line}, column {self.current_token.column}")

    def error(self, message):
        raise Exception(message)

    def get_token_name(self, token_code):
        for name, code in TOKENS.items():
            if code == token_code:
                return name
        return 'UNKNOWN_TOKEN'

    def parse(self):
        self.file()

    # Grammar methods
    def file(self):
        self.N()
        self.D()
        while self.current_token.type_code in self.first_of_stmt():
            self.stmt()
            self.S()
        # Consume any trailing NEWLINE tokens
        while self.current_token.type_code == TOKENS['NEWLINE']:
            self.consume(TOKENS['NEWLINE'])
        if self.current_token.type_code != TOKENS['EOF']:
            self.error(f"Expected EOF, got {self.get_token_name(self.current_token.type_code)} at line {self.current_token.line}, column {self.current_token.column}")

    def N(self):
        if self.current_token.type_code == TOKENS['NEWLINE']:
            self.consume(TOKENS['NEWLINE'])
        else:
            pass  # Empty production

    def D(self):
        if self.current_token.type_code == TOKENS['def']:
            self.consume(TOKENS['def'])
            self.consume(TOKENS['identifier'])
            self.consume(TOKENS['('])
            self.I()
            self.consume(TOKENS[')'])
            self.consume(TOKENS[':'])
            self.suite()
            self.D()
        else:
            pass  # Empty production

    def I(self):
        if self.current_token.type_code == TOKENS['identifier']:
            self.consume(TOKENS['identifier'])
            self.I_prime()
        else:
            pass  # Empty production

    def I_prime(self):
        if self.current_token.type_code == TOKENS[',']:
            self.consume(TOKENS[','])
            self.consume(TOKENS['identifier'])
            self.I_prime()
        else:
            pass  # Empty production

    def S(self):
        while self.current_token.type_code in self.first_of_stmt():
            self.stmt()
        # Empty production is handled by the while loop

    def suite(self):
        if self.current_token.type_code == TOKENS['NEWLINE']:
            self.consume(TOKENS['NEWLINE'])
            self.consume(TOKENS['BEGIN'])
            self.stmt()
            self.S()
            self.consume(TOKENS['END'])
        else:
            self.simple_stmt()
            self.consume(TOKENS['NEWLINE'])

    def stmt(self):
        if self.current_token.type_code == TOKENS['if']:
            self.consume(TOKENS['if'])
            self.expr()
            self.consume(TOKENS[':'])
            self.suite()
            self.stmt_seconde()
        elif self.current_token.type_code == TOKENS['for']:
            self.consume(TOKENS['for'])
            self.consume(TOKENS['identifier'])
            self.consume(TOKENS['in'])
            self.expr()
            self.consume(TOKENS[':'])
            self.suite()
        elif self.current_token.type_code in self.first_of_simple_stmt():
            self.simple_stmt()
            self.consume(TOKENS['NEWLINE'])
        else:
            self.error("Invalid statement")

    def stmt_seconde(self):
        if self.current_token.type_code == TOKENS['else']:
            self.consume(TOKENS['else'])
            self.consume(TOKENS[':'])
            self.suite()
        else:
            pass  # Empty production

    def simple_stmt(self):
        if self.current_token.type_code == TOKENS['identifier']:
            self.consume(TOKENS['identifier'])
            self.test()
        elif self.current_token.type_code == TOKENS['return']:
            self.consume(TOKENS['return'])
            self.expr()
        elif self.current_token.type_code == TOKENS['print']:
            self.consume(TOKENS['print'])
            self.consume(TOKENS['('])
            self.expr()
            self.consume(TOKENS[')'])
        elif self.current_token.type_code == TOKENS['-']:
            self.consume(TOKENS['-'])
            self.consume(TOKENS['identifier'])
            self.expr_prime()
            self.term_prime()
            self.arith_expr_prime()
            self.comp_expr_prime()
            self.and_expr_prime()
            self.or_expr_prime()
        else:
            self.error("Invalid simple statement")

    def test(self):
        if self.current_token.type_code == TOKENS['=']:
            self.consume(TOKENS['='])
            self.expr()
        else:
            self.expr_prime()
            self.term_prime()
            self.arith_expr_prime()
            self.comp_expr_prime()
            self.and_expr_prime()
            self.or_expr_prime()

    def expr(self):
        self.or_expr()

    def or_expr(self):
        self.and_expr()
        self.or_expr_prime()

    def or_expr_prime(self):
        if self.current_token.type_code == TOKENS['or']:
            self.consume(TOKENS['or'])
            self.and_expr()
            self.or_expr_prime()
        else:
            pass  # Empty production

    def and_expr(self):
        self.comp_expr()
        self.and_expr_prime()

    def and_expr_prime(self):
        if self.current_token.type_code == TOKENS['and']:
            self.consume(TOKENS['and'])
            self.comp_expr()
            self.and_expr_prime()
        else:
            pass  # Empty production

    def comp_expr(self):
        self.arith_expr()
        self.comp_expr_prime()

    def comp_expr_prime(self):
        if self.current_token.type_code in self.comp_ops():
            self.comp_op()
            self.arith_expr()
        else:
            pass  # Empty production

    def comp_op(self):
        if self.current_token.type_code in self.comp_ops():
            self.consume(self.current_token.type_code)
        else:
            self.error("Expected comparison operator")

    def arith_expr(self):
        self.term()
        self.arith_expr_prime()

    def arith_expr_prime(self):
        if self.current_token.type_code in self.arith_ops():
            self.arith_op()
            self.term()
            self.arith_expr_prime()
        else:
            pass  # Empty production

    def arith_op(self):
        if self.current_token.type_code in self.arith_ops():
            self.consume(self.current_token.type_code)
        else:
            self.error("Expected arithmetic operator")

    def term(self):
        self.factor()
        self.term_prime()

    def term_prime(self):
        if self.current_token.type_code in self.term_ops():
            self.term_op()
            self.factor()
            self.term_prime()
        else:
            pass  # Empty production

    def term_op(self):
        if self.current_token.type_code in self.term_ops():
            self.consume(self.current_token.type_code)
        else:
            self.error("Expected term operator")

    def factor(self):
        self.unary()
        self.primary()

    def unary(self):
        if self.current_token.type_code == TOKENS['-']:
            self.consume(TOKENS['-'])
        else:
            pass  # Empty production

    def primary(self):
        if self.current_token.type_code in [TOKENS['integer'], TOKENS['string']]:
            self.const()
        elif self.current_token.type_code == TOKENS['identifier']:
            self.consume(TOKENS['identifier'])
            self.expr_prime()
        elif self.current_token.type_code == TOKENS['(']:
            self.consume(TOKENS['('])
            self.expr()
            self.consume(TOKENS[')'])
        elif self.current_token.type_code == TOKENS['[']:
            self.consume(TOKENS['['])
            self.E()
            self.consume(TOKENS[']'])
        elif self.current_token.type_code == TOKENS['not']:
            self.consume(TOKENS['not'])
            self.primary()
        else:
            self.error("Invalid primary")

    def const(self):
        if self.current_token.type_code == TOKENS['integer']:
            self.consume(TOKENS['integer'])
        elif self.current_token.type_code == TOKENS['string']:
            self.consume(TOKENS['string'])
        else:
            self.error("Expected constant")

    def expr_prime(self):
        if self.current_token.type_code == TOKENS['(']:
            self.consume(TOKENS['('])
            self.E()
            self.consume(TOKENS[')'])
        else:
            pass  # Empty production

    def E(self):
        if self.current_token.type_code in self.first_of_expr():
            self.expr()
            self.E_prime()
        else:
            pass  # Empty production

    def E_prime(self):
        if self.current_token.type_code == TOKENS[',']:
            self.consume(TOKENS[','])
            self.expr()
            self.E_prime()
        else:
            pass  # Empty production

    # Helper methods
    def first_of_stmt(self):
        return set([
            TOKENS['identifier'],
            TOKENS['return'],
            TOKENS['print'],
            TOKENS['-'],
            TOKENS['if'],
            TOKENS['for']
        ])

    def first_of_simple_stmt(self):
        return set([
            TOKENS['identifier'],
            TOKENS['return'],
            TOKENS['print'],
            TOKENS['-']
        ])

    def first_of_expr(self):
        return set([
            TOKENS['integer'],
            TOKENS['string'],
            TOKENS['identifier'],
            TOKENS['('],
            TOKENS['['],
            TOKENS['not'],
            TOKENS['-'],
        ])

    def comp_ops(self):
        return set([
            TOKENS['<'],
            TOKENS['<='],
            TOKENS['>'],
            TOKENS['>='],
            TOKENS['=='],
            TOKENS['!='],
        ])

    def arith_ops(self):
        return set([
            TOKENS['+'],
            TOKENS['-'],
        ])

    def term_ops(self):
        return set([
            TOKENS['*'],
            TOKENS['//'],
            TOKENS['%'],
        ])