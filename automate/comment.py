from graphviz import Digraph

# Création de l'automate
dot = Digraph()

# Ajout des états
dot.node('S0', 'État initial')
dot.node('S1', 'Commentaire')

# Ajout des transitions
dot.edge('S0', 'S1', label='#')
dot.edge('S1', 'S1', label='Autre')

# Sauvegarde de l'automate
dot.render('comment', format='png', view=True)