# scale() : on dessine sur une grille 10 x 10 puis on agrandit
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from algographic import *

size(300, 300)
background(255)
scale(30)          # 1 unité = 30 pixels ; l'épaisseur du trait suit l'échelle
strokeWeight(0.05)

fill(255, 220, 0)
circle(5, 5, 8)    # le visage
fill(0)
circle(3.5, 4, 1)  # les yeux
circle(6.5, 4, 1)
noFill()
strokeWeight(0.3)
arc(5, 5.5, 4, 3, 0, 180)   # le sourire

save(os.path.join(os.path.dirname(__file__), "images", "06_echelle.png"))
