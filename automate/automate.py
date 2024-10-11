from graphviz import Digraph

# Création de l'automate
dot = Digraph()

# Ajout des états
dot.node('S0', 'État initial')
dot.node('S1', 'Commentaire')
dot.node('S2','Mot Clé')
dot.node('S3', 'Int')
dot.node('S4', 'Ident')
dot.node('S5', 'Opérateur simple')
dot.node('S6', 'Opérateur double')
dot.node('S7', "String")
dot.node('S8', 'Fin de fichier')


# Ajout des transitions
dot.edge('S0', 'S1', label='#')
dot.edge('S0','S2',label="Mot clé")
dot.edge('S0', 'S3', label='1-9')
dot.edge('S0', 'S4', label='alpha | _')
dot.edge('S0', 'S5', label='+ | - | * | %')
dot.edge('S0', 'S6', label='< | > | ! | = | /')
dot.edge('S0', 'S7', label='"')
dot.edge('S0', 'S8', label='EOF')

# Sauvegarde de l'automate
dot.render('automate', format='png', view=True)