from graphviz import Digraph

# Création de l'automate
dot = Digraph()

# Ajout des états
dot.node('S0', 'État initial',shape='doublecircle')
dot.node('S1', 'Int', shape='doublecircle')
dot.node('S2',"Erreur")

# Ajout des transitions
dot.edge('S0', 'S0', label='0')
dot.edge('S0', 'S1', label='1-9')

dot.edge('S1', 'S1', label='(0-9)*')
dot.edge('S1','S2',label='Alpha | _')
# Sauvegarde de l'automate
dot.render('integer', format='png', view=True)