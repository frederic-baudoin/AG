# Une grille de carrés avec deux boucles imbriquées
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from algographic import *

size(400, 400)
background(255)

cote = 40
for ligne in range(10):
    for colonne in range(10):
        if (ligne + colonne) % 2 == 0:
            fill(30)
        else:
            fill(220)
        square(colonne * cote, ligne * cote, cote)

save(os.path.join(os.path.dirname(__file__), "images", "02_grille.png"))
