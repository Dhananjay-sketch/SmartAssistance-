from pyDatalog import pyDatalog

pyDatalog.clear()
pyDatalog.create_terms('Connected, Path, X, Y, Z')

# Facts
+ Connected('MainGate', 'BlockA')
+ Connected('BlockA', 'Library')
+ Connected('BlockA', 'Lab1')
+ Connected('Library', 'Canteen')
+ Connected('BlockB', 'Lab2')

# Forward Chaining Rule
Path(X, Y) <= Connected(X, Y)
Path(X, Y) <= (Connected(X, Z) & Path(Z, Y))
