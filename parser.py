from Token import Token
from ast_nodes import *
from token_constants import *
import sys

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current_token = self.tokens[self.pos]
        self.errors = []

    def error(self, message="Syntax error"):
        line = self.current_token.line
        column = self.current_token.column
        self.errors.append(f"Error at line {line if column != 0 else line-1}: {message}")

    def consume(self, type_code):
        if self.current_token.type_code == type_code:
            self.pos += 1
            if self.pos < len(self.tokens):
                self.current_token = self.tokens[self.pos]
            return True
        else:
            return False

    def expect(self, type_code):
        if self.consume(type_code):
            return
        else:
            expected_name = self.get_token_name(type_code)
            actual_name = self.get_token_name(self.current_token.type_code)
            self.error(f"Expected token {expected_name}, got {actual_name}")
            return

    def get_token_name(self, type_code):
        temp_token = Token(type_code)
        return temp_token.get_token_name(type_code)

    def peek(self):
        peek_pos = self.pos + 1
        if peek_pos < len(self.tokens):
            return self.tokens[peek_pos]
        else:
            return Token(EOF, None, self.current_token.line, self.current_token.column)

    def parse(self):
        res = self.file()
        errors = []
        if self.errors:
            for error in self.errors:
                errors.append(error)
        return res, errors

    # file -> (N | D | S)* EOF
    def file(self):
        definitions = []
        statements = []
        
        while self.current_token.type_code != EOF:
            if self.current_token.type_code == NEWLINE:
                self.consume(NEWLINE)
            elif self.current_token.type_code == DEF:
                definitions += self.D()
            else:
                statements += self.S()
        
        self.expect(EOF)
        return Program(definitions=definitions, statements=statements)

    # N -> NEWLINE | ε
    def N(self):
        if self.current_token.type_code == NEWLINE:
            self.consume(NEWLINE)

    # D -> DEF IDENTIFIER LPAREN I RPAREN COLON suite D | ε
    def D(self):
        definitions = []
        while self.current_token.type_code == DEF:
            self.consume(DEF)
            if self.current_token.type_code != IDENTIFIER:
                self.error("Expected function name after 'def'")
                return definitions
            name = self.current_token.value
            self.consume(IDENTIFIER)
            self.expect(LPAREN)
            params = self.I()
            self.expect(RPAREN)
            self.expect(COLON)
            body = self.suite()
            func_def = FunctionDef(name=name, params=params, body=body)
            definitions.append(func_def)
        return definitions

    # I -> IDENTIFIER I_prime | ε
    def I(self):
        params = []
        if self.current_token.type_code == IDENTIFIER:
            params.append(Identifier(self.current_token.value))
            self.consume(IDENTIFIER)
            params += self.I_prime()
        return params

    # I_prime -> COMMA IDENTIFIER I_prime | ε
    def I_prime(self):
        params = []
        while self.current_token.type_code == COMMA:
            self.consume(COMMA)
            if self.current_token.type_code != IDENTIFIER:
                self.error("Expected identifier after ',' in parameter list")
                return params
            params.append(Identifier(self.current_token.value))
            self.consume(IDENTIFIER)
        return params

    # S -> stmt S | ε
    def S(self):
        statements = []
        while self.current_token.type_code in (DEF, IF, FOR, RETURN, PRINT, IDENTIFIER, MINUS, NOT):
            stmt = self.stmt()
            statements.append(stmt)
            if self.current_token.type_code == NEWLINE:
                self.consume(NEWLINE)
        return statements

    # suite -> simple_stmt NEWLINE | NEWLINE BEGIN S END
    def suite(self):
        if self.current_token.type_code == NEWLINE:
            self.consume(NEWLINE)
            if self.current_token.type_code == BEGIN:
                self.consume(BEGIN)
                body = self.S()
                self.expect(END)
                return body
            else:
                # suite = simple_stmt
                stmt = self.simple_stmt()
                self.expect(NEWLINE)
                return [stmt]
        else:
            self.error("Expected suite after ':'")
            return []

    # stmt -> if_stmt | for_stmt | simple_stmt
    def stmt(self):
        if self.current_token.type_code == IF:
            return self.if_stmt()
        elif self.current_token.type_code == FOR:
            return self.for_stmt()
        else:
            return self.simple_stmt()

    # if_stmt -> IF expr COLON suite stmt_seconde
    def if_stmt(self):
        self.consume(IF)
        condition = self.expr()
        self.expect(COLON)
        then_branch = self.suite()
        else_branch = self.stmt_seconde()
        return IfStatement(condition=condition, then_branch=then_branch, else_branch=else_branch)

    # stmt_seconde -> ELSE COLON suite | ε
    def stmt_seconde(self):
        if self.current_token.type_code == ELSE:
            self.consume(ELSE)
            self.expect(COLON)
            else_branch = self.suite()
            return else_branch
        else:
            return None

    # for_stmt -> FOR IDENTIFIER IN expr COLON suite
    def for_stmt(self):
        self.consume(FOR)
        if self.current_token.type_code != IDENTIFIER:
            self.error("Expected identifier after 'for'")
            return 
        var = Identifier(self.current_token.value)
        self.consume(IDENTIFIER)
        self.expect(IN)
        iterable = self.expr()
        self.expect(COLON)
        body = self.suite()
        return ForStatement(var=var, iterable=iterable, body=body)

    # simple_stmt -> assign_stmt | return_stmt | print_stmt | expr_stmt | unary_expr_stmt
    def simple_stmt(self):
        if self.current_token.type_code == IDENTIFIER:
            next_token = self.peek()
            if next_token.type_code == EQUAL or next_token.type_code == LBRACKET:
                return self.assign_stmt()
            else:
                return self.expr_stmt()
        elif self.current_token.type_code == RETURN:
            return self.return_stmt()
        elif self.current_token.type_code == PRINT:
            return self.print_stmt()
        elif self.current_token.type_code in (MINUS, NOT):
            return self.unary_expr_stmt()
        else:
            return self.expr_stmt()

    # assign_stmt -> assign_target EQUAL expr
    def assign_stmt(self):
        target = self.assign_target()
        self.expect(EQUAL)
        value = self.expr()
        return AssignStatement(target=target, value=value)

    # assign_target -> IDENTIFIER | IDENTIFIER LPAREN E RPAREN | IDENTIFIER LBRACKET E RBRACKET
    def assign_target(self):
        if self.current_token.type_code == IDENTIFIER:
            ident = Identifier(self.current_token.value)
            self.consume(IDENTIFIER)

            if self.current_token.type_code == LBRACKET:
                self.consume(LBRACKET)
                index = self.expr()
                self.expect(RBRACKET)
                return IndexTarget(ident=ident, index=index)
            else:
                return ident
        else:
            self.error("Invalid assignment target")
            return

    # return_stmt -> RETURN expr
    def return_stmt(self):
        self.consume(RETURN)
        expr_node = self.expr()
        return ReturnStatement(expression=expr_node)

    # print_stmt -> PRINT LPAREN expr RPAREN
    def print_stmt(self):
        self.consume(PRINT)
        self.expect(LPAREN)
        expr_node = self.E()
        self.expect(RPAREN)
        return PrintStatement(expression=expr_node)

    # unary_expr_stmt -> (MINUS | NOT) expr
    def unary_expr_stmt(self):
        if self.current_token.type_code == MINUS:
            op = '-'
            self.consume(MINUS)
        elif self.current_token.type_code == NOT:
            op = 'not'
            self.consume(NOT)
        else:
            self.error("Expected unary operator")
            return
        operand = self.expr()
        return UnaryOp(op=op, operand=operand)

    # expr_stmt -> expr
    def expr_stmt(self):
        expr_node = self.expr()
        return expr_node

    # expr -> or_expr
    def expr(self):
        return self.or_expr()

    # or_expr -> and_expr (OR and_expr)*
    def or_expr(self):
        node = self.and_expr()
        while self.current_token.type_code == OR:
            op = 'or'
            self.consume(OR)
            right = self.and_expr()
            node = BinaryOp(op=op, left=node, right=right)
        return node

    # and_expr -> comp_expr (AND comp_expr)*
    def and_expr(self):
        node = self.comp_expr()
        while self.current_token.type_code == AND:
            op = 'and'
            self.consume(AND)
            right = self.comp_expr()
            node = BinaryOp(op=op, left=node, right=right)
        return node

    # comp_expr -> arith_expr (comp_op arith_expr)?
    def comp_expr(self):
        node = self.arith_expr()
        if self.current_token.type_code in (LT, LE, GT, GE, EQ, NE):
            op = self.comp_op()
            right = self.arith_expr()
            node = BinaryOp(op=op, left=node, right=right)
        return node

    # comp_op -> LT | LE | GT | GE | EQ | NE
    def comp_op(self):
        token_type = self.current_token.type_code
        op = self.current_token.value
        if token_type in (LT, LE, GT, GE, EQ, NE):
            self.consume(token_type)
            return op
        else:
            self.error("Invalid comparison operator")
            return

    # arith_expr -> term (arith_op term)*
    def arith_expr(self):
        node = self.term()
        while self.current_token.type_code in (PLUS, MINUS):
            op = self.arith_op()
            right = self.term()
            node = BinaryOp(op=op, left=node, right=right)
        return node

    # arith_op -> PLUS | MINUS
    def arith_op(self):
        token_type = self.current_token.type_code
        if token_type == PLUS:
            op = '+'
            self.consume(PLUS)
        elif token_type == MINUS:
            op = '-'
            self.consume(MINUS)
        else:
            self.error("Invalid arithmetic operator")
            return
        return op

    # term -> factor (term_op factor)*
    def term(self):
        node = self.factor()
        while self.current_token.type_code in (TIMES, DIVIDE, MOD):
            op = self.term_op()
            right = self.factor()
            node = BinaryOp(op=op, left=node, right=right)
        return node

    # term_op -> TIMES | DIVIDE | MOD
    def term_op(self):
        token_type = self.current_token.type_code
        if token_type == TIMES:
            op = '*'
            self.consume(TIMES)
        elif token_type == DIVIDE:
            op = '//'
            self.consume(DIVIDE)
        elif token_type == MOD:
            op = '%'
            self.consume(MOD)
        else:
            self.error("Invalid term operator")
            return
        return op

    # factor -> (MINUS | NOT) factor | primary
    def factor(self):
        if self.current_token.type_code == MINUS:
            op = '-'
            self.consume(MINUS)
            operand = self.factor()
            return UnaryOp(op=op, operand=operand)
        elif self.current_token.type_code == NOT:
            op = 'not'
            self.consume(NOT)
            operand = self.factor()
            return UnaryOp(op=op, operand=operand)
        else:
            return self.primary()

    # primary -> INTEGER | STRING | IDENTIFIER expr_prime | LPAREN expr RPAREN | LBRACKET E RBRACKET
    def primary(self):
        token = self.current_token
        if token.type_code == INTEGER:
            value = int(token.value)
            self.consume(INTEGER)
            return Literal(value=value)
        elif token.type_code == STRING:
            value = token.value.strip('"').strip("'")
            self.consume(STRING)
            return Literal(value=value)
        elif token.type_code == IDENTIFIER:
            ident = Identifier(token.value)
            self.consume(IDENTIFIER)
            if self.current_token.type_code == LPAREN:
                self.consume(LPAREN)
                if self.current_token.type_code == RPAREN:
                    self.consume(RPAREN)
                    return Call(function=ident, arguments=[])
                else:
                    args = self.E()
                    self.expect(RPAREN)
                    return Call(function=ident, arguments=args)
            elif self.current_token.type_code == LBRACKET:
                self.consume(LBRACKET)
                index = self.expr()
                self.expect(RBRACKET)
                return Index(sequence=ident, index=index)
            else:
                return ident
        elif token.type_code == LPAREN:
            self.consume(LPAREN)
            expr_node = self.expr()
            self.expect(RPAREN)
            return expr_node
        elif token.type_code == LBRACKET:
            self.consume(LBRACKET)
            if self.current_token.type_code == RBRACKET:
                self.consume(RBRACKET)
                return List(elements=[])
            else:
                elements = self.E()
                self.expect(RBRACKET)
                return List(elements=elements)
        else:
            self.error("Invalid primary expression")
            return

    # expr_prime -> LPAREN E RPAREN | ε
    def expr_prime(self):
        if self.current_token.type_code == LPAREN:
            self.consume(LPAREN)
            args = self.E()
            self.expect(RPAREN)
            return args
        else:
            return []

    # E -> expr (COMMA expr)*
    def E(self):
        exprs = []
        exprs.append(self.expr())
        while self.current_token.type_code == COMMA:
            self.consume(COMMA)
            exprs.append(self.expr())
        return exprs