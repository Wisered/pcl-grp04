from graphviz import Digraph

# Création de l'automate
dot = Digraph()

# Ajout des états
dot.node('S0', 'État initial')
dot.node('S1', "1")
dot.node('S2', "2")
dot.node('S3',"String", shape='doublecircle')
dot.node('S4',"NewLine", shape='doublecircle')
# Ajout des transitions
dot.edge('S0', 'S1', label='"')
dot.edge('S1', 'S1', label='autre')
dot.edge('S1', 'S2', label="\\\\")
dot.edge('S1', 'S3', label='"')

dot.edge('S2', 'S1', label='autre')
dot.edge('S2', 'S4', label='n')

dot.edge('S4', 'S1', label='autre')

# Sauvegarde de l'automate
dot.render('str', format='png', view=True)