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
        graph.attr(rankdir="TB")

    node_id = str(id(node))

    label = type(node).__name__
    if isinstance(node, Identifier):
        label += f"\\nName: {node.name}"
    elif isinstance(node, Literal):
        label += f"\\nValue: {node.value}"
    elif isinstance(node, BinaryOp):
        label += f"\\nOp: {node.op}"
    elif isinstance(node, UnaryOp):
        label += f"\\nOp: {node.op}"
    elif isinstance(node, Call):
        label += f"\\nFunction: {node.function.name}"
    elif isinstance(node, FunctionDef):
        label += f"\\nFunction Name: {node.name}"

    graph.node(node_id, label)

    if parent_id:
        graph.edge(parent_id, node_id)

    if isinstance(node, IfStatement):
        if_node_id = f"{node_id}_if"
        graph.node(if_node_id, "If")
        graph.edge(node_id, if_node_id)
        draw_ast(node.condition, graph, if_node_id)

        then_node_id = f"{node_id}_then"
        graph.node(then_node_id, "Then")
        graph.edge(node_id, then_node_id)
        for stmt in node.then_branch:
            if isinstance(stmt, ASTNode):
                draw_ast(stmt, graph, then_node_id)

        if node.else_branch:
            else_node_id = f"{node_id}_else"
            graph.node(else_node_id, "Else")
            graph.edge(node_id, else_node_id)
            for stmt in node.else_branch:
                if isinstance(stmt, ASTNode):
                    draw_ast(stmt, graph, else_node_id)

    elif isinstance(node, ForStatement):
        # Nœud pour la boucle for
        for_node_id = f"{node_id}_for"
        graph.node(for_node_id, "For")
        graph.edge(node_id, for_node_id)

        # Nœud pour l'indice de la boucle
        var_node_id = f"{node_id}_var"
        graph.node(var_node_id, "Var")
        graph.edge(for_node_id, var_node_id)
        draw_ast(node.var, graph, var_node_id)

        # Nœud pour l'itérable
        iterable_node_id = f"{node_id}_iterable"
        graph.node(iterable_node_id, "Iterable")
        graph.edge(for_node_id, iterable_node_id)
        draw_ast(node.iterable, graph, iterable_node_id)

        # Nœud pour le corps de la boucle
        body_node_id = f"{node_id}_body"
        graph.node(body_node_id, "Body")
        graph.edge(for_node_id, body_node_id)
        for stmt in node.body:
            if isinstance(stmt, ASTNode):
                draw_ast(stmt, graph, body_node_id)

    # Traitement générique pour les autres nœuds
    else:
        for attr_name, attr_value in vars(node).items():
            if attr_name == "params" and isinstance(node, FunctionDef):
                params_id = f"{node_id}_params"
                graph.node(params_id, "Params")
                graph.edge(node_id, params_id)
                for param in attr_value:
                    if isinstance(param, ASTNode):
                        draw_ast(param, graph, params_id)
            elif attr_name == "body" and isinstance(node, FunctionDef):
                body_id = f"{node_id}_body"
                graph.node(body_id, "Body")
                graph.edge(node_id, body_id)
                for stmt in attr_value:
                    if isinstance(stmt, ASTNode):
                        draw_ast(stmt, graph, body_id)
            elif isinstance(attr_value, ASTNode):
                draw_ast(attr_value, graph, node_id)
            elif isinstance(attr_value, list):
                for child in attr_value:
                    if isinstance(child, ASTNode):
                        draw_ast(child, graph, node_id)

    return graph


with open("tests/bigtest2.txt", "r") as f:
    code = f.read()
    lexer = Lexer(code)
    tokens = lexer.tokenize()

    parser = Parser(tokens)
    try:
        ast, errors = parser.parse()
        if errors:
            for error in errors:
                print(error)
        graph = draw_ast(ast)
        graph.render("ast/ast_graph")
    except Exception as e:
        print(e)
