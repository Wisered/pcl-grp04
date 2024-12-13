from graphviz import Digraph
from ast_nodes import *
from lexer import *
from parser import *

def draw_ast(node, graph=None, parent_id=None):
    """
    Dessine récursivement un AST à l'aide de Graphviz.
    :param node: Le nœud courant de l'AST
    :param graph: L'objet Graphviz
    :param parent_id: L'identifiant du nœud parent
    :return: L'objet Graphviz mis à jour
    """
    if graph is None:
        graph = Digraph(format="png")
        graph.attr(rankdir="TB")  # Organiser de haut en bas

    # Identifiant unique pour chaque nœud
    node_id = str(id(node))

    # Étiquette pour le nœud (type de classe et détails principaux)
    label = type(node).__name__
    if isinstance(node, Identifier):
        label += f"\\nName: {node.name}"
    elif isinstance(node, Literal):
        label += f"\\nValue: {node.value}"
    elif isinstance(node, BinaryOp):
        label += f"\\nOp: {node.op}"
    elif isinstance(node, Call):
        label += f"\\nFunction: {node.function.name}"

    graph.node(node_id, label)

    # Connecter avec le parent si applicable
    if parent_id:
        graph.edge(parent_id, node_id)

    # Parcourir les enfants récursivement
    for attr_name, attr_value in vars(node).items():
        if isinstance(attr_value, ASTNode):  # Cas d'un nœud unique
            draw_ast(attr_value, graph, node_id)
        elif isinstance(attr_value, list):  # Cas d'une liste de nœuds
            for child in attr_value:
                if isinstance(child, ASTNode):
                    draw_ast(child, graph, node_id)

    return graph

# Exemple d'AST généré
with open("tests/test1.txt", "r") as f:
    code = f.read()
    lexer = Lexer(code)
    tokens = lexer.tokenize()

    parser = Parser(tokens)
    try:
        ast = parser.parse()
    except Exception as e:
        print(e)

# Générer et afficher l'AST
graph = draw_ast(ast)
graph.render("ast/ast_graph")  # Génère un fichier 'ast_graph.png'