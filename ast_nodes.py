class ASTNode:
    pass

class Program(ASTNode):
    def __init__(self, definitions, statements):
        self.definitions = definitions  # Liste de définitions de fonctions
        self.statements = statements    # Liste de statements globaux

    def __repr__(self):
        return f"Program(definitions={self.definitions}, statements={self.statements})"

class FunctionDef(ASTNode):
    def __init__(self, name, params, body):
        self.name = name                # Nom de la fonction
        self.params = params            # Liste de paramètres
        self.body = body                # Corps de la fonction (liste de statements)

    def __repr__(self):
        return f"FunctionDef(name={self.name}, params={self.params}, body={self.body})"

class IfStatement(ASTNode):
    def __init__(self, condition, then_branch, else_branch=None):
        self.condition = condition              # Condition de l'if
        self.then_branch = then_branch          # Bloc exécuté si la condition est vraie
        self.else_branch = else_branch          # Bloc exécuté sinon (optionnel)

    def __repr__(self):
        return f"IfStatement(condition={self.condition}, then_branch={self.then_branch}, else_branch={self.else_branch})"

class ForStatement(ASTNode):
    def __init__(self, var, iterable, body):
        self.var = var                          # Variable de boucle
        self.iterable = iterable                # Objet itérable
        self.body = body                        # Corps de la boucle

    def __repr__(self):
        return f"ForStatement(var={self.var}, iterable={self.iterable}, body={self.body})"

class ReturnStatement(ASTNode):
    def __init__(self, expression):
        self.expression = expression            # Expression retournée

    def __repr__(self):
        return f"ReturnStatement(expression={self.expression})"

class PrintStatement(ASTNode):
    def __init__(self, expression):
        self.expression = expression            # Expression à imprimer

    def __repr__(self):
        return f"PrintStatement(expression={self.expression})"

class AssignStatement(ASTNode):
    def __init__(self, target, value):
        self.target = target                    # Variable cible
        self.value = value                      # Valeur assignée

    def __repr__(self):
        return f"AssignStatement(target={self.target}, value={self.value})"

class BinaryOp(ASTNode):
    def __init__(self, op, left, right):
        self.op = op                            # Opérateur binaire
        self.left = left                        # Opérande gauche
        self.right = right                      # Opérande droit

    def __repr__(self):
        return f"BinaryOp(op='{self.op}', left={self.left}, right={self.right})"

class UnaryOp(ASTNode):
    def __init__(self, op, operand):
        self.op = op                            # Opérateur unaire
        self.operand = operand                  # Opérande

    def __repr__(self):
        return f"UnaryOp(op='{self.op}', operand={self.operand})"

class Identifier(ASTNode):
    def __init__(self, name):
        self.name = name                        # Nom de l'identifiant

    def __repr__(self):
        return f"Identifier(name='{self.name}')"

class Literal(ASTNode):
    def __init__(self, value):
        self.value = value                      # Valeur littérale

    def __repr__(self):
        return f"Literal(value={self.value})"

class Call(ASTNode):
    def __init__(self, function, arguments):
        self.function = function                # Fonction appelée
        self.arguments = arguments              # Arguments de l'appel

    def __repr__(self):
        return f"Call(function={self.function}, arguments={self.arguments})"

class List(ASTNode):
    def __init__(self, elements):
        self.elements = elements                # Liste d'éléments

    def __repr__(self):
        return f"List(elements={self.elements})"
    
class CallTarget(ASTNode):
    def __init__(self, function, arguments):
        self.function = function                # Fonction appelée
        self.arguments = arguments              # Arguments de l'appel
    
    def __repr__(self):
        return f"CallTarget(function={self.function}, arguments={self.arguments})"

class IndexTarget(ASTNode):
    def __init__(self, ident, index):
        self.ident = ident                      # Identifiant de la liste
        self.index = index                      # Index de l'élément

    def __repr__(self):
        return f"IndexTarget(ident={self.ident}, index={self.index})"
    
class Index(ASTNode):
    def __init__(self, sequence, index):
        self.sequence = sequence                      # Identifiant de la liste
        self.index = index                      # Index de l'élément

    def __repr__(self):
        return f"Index(ident={self.sequence}, index={self.index})"