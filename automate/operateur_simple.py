from graphviz import Digraph

# Création de l'automate
dot = Digraph()

# Ajout des états
dot.node('S0', 'État initial')
dot.node('S1','+',shape='doublecircle')
dot.node('S2', '-', shape='doublecircle')
dot.node('S3', '/', shape='doublecircle')
dot.node('S4', '*', shape='doublecircle')

# Ajout des transitions
dot.edge('S0','S1',label="+")
dot.edge('S0','S2',label="-")
dot.edge('S0','S3',label="*")
dot.edge('S0','S4',label="%")


# Sauvegarde de l'automate
dot.render('operateur_simple', format='png', view=True)