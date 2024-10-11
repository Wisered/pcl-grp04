from graphviz import Digraph

# Création de l'automate
dot = Digraph()

# Ajout des états
dot.node('S0', 'État initial')
dot.node('S1','Mot Clé', shape='doublecircle')
dot.node('S2', 'Ident', shape='doublecircle')

# Ajout des transitions
dot.edge('S0','S1',label="Mot clé")
dot.edge('S0', 'S2', label='alpha | _')

dot.edge('S1', 'S2', label='alpha | _ | (0-9)')

dot.edge('S2','S2',label='Autre')

# Sauvegarde de l'automate
dot.render('motCle_ident', format='png', view=True)