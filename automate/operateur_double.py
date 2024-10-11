from graphviz import Digraph

dot = Digraph()


dot.node('S0', '0')

dot.node('S1', '1', shape='doublecircle')
dot.node('S2', '2', shape='doublecircle')
dot.node('S3', '3', shape='doublecircle')
dot.edge('S0', 'S1', label='<')
dot.edge('S1', 'S2', label='=')
dot.edge('S1', 'S3', label='Autre')


dot.node('S4', '4', shape='doublecircle')
dot.node('S5', '5', shape='doublecircle')
dot.node('S6', '6', shape='doublecircle')
dot.edge('S0', 'S4', label='>')
dot.edge('S4', 'S5', label='=')
dot.edge('S4', 'S6', label='Autre')


dot.node('S7', '7', shape='doublecircle')
dot.node('S8', '8', shape='doublecircle')
dot.node('S9', '9', shape='doublecircle')
dot.edge('S0', 'S7', label='=')
dot.edge('S7', 'S8', label='=')
dot.edge('S7', 'S9', label='Autre')

dot.node('S10', '10', shape='doublecircle')
dot.node('S11', '11', shape='doublecircle')
dot.node('S12', 'ERREUR')
dot.edge('S0', 'S10', label='!')
dot.edge('S10', 'S11', label='=')
dot.edge('S10', 'S12', label='Autre')


dot.node('S13', '13', shape='doublecircle')
dot.node('S14', '14', shape='doublecircle')
dot.edge('S0', 'S13', label='/')
dot.edge('S13', 'S14', label='/')
dot.edge('S13', 'S12', label='Autre')



dot.render('operateur_double', format='png', view=True)