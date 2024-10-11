from graphviz import Digraph

# Création de l'automate
dot = Digraph()

# Ajout des états
dot.node('S0', 'État initial')
dot.node('S1','1')
dot.node('S2','2')
dot.node('S3','Mot Clé',shape='doublecircle')
dot.node('S4', 'Ident', shape='doublecircle')

# Ajout des transitions
dot.edge('S0','S1',label="d")
dot.edge('S0', 'S4', label='alpha | _')

dot.edge('S1', 'S2', label='e')
dot.edge('S1','S4',label='Autre')

dot.edge('S2','S3',label='f')
dot.edge('S2','S4',label='Autre')

dot.edge('S3','S4',label='autre')

dot.edge('S4', 'S4', label='alpha | _ | (0-9)')

# Sauvegarde de l'automate
dot.render('exemple_def', format='png', view=True)