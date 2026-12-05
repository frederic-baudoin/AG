# Une fonction qui dessine une maison, appelée plusieurs fois
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from algographic import *


def maison(x, y, t):
    """Dessine une maison de largeur t dont le coin bas gauche est (x, y)."""
    fill(240, 220, 180)
    rect(x, y - t, t, t)                              # les murs
    fill(180, 50, 40)
    triangle(x, y - t, x + t, y - t, x + t / 2, y - 1.6 * t)   # le toit
    fill(110, 70, 40)
    rect(x + 0.4 * t, y - 0.45 * t, 0.2 * t, 0.45 * t)    # la porte


size(500, 250)
background(170, 210, 255)
noStroke()
fill(90, 170, 80)
rect(0, 200, 500, 50)                                 # l'herbe

stroke(0)
x = 20
t = 40
while x + t < 500:
    maison(x, 200, t)
    x = x + t + 20
    t = t + 15

save(os.path.join(os.path.dirname(__file__), "images", "05_fonction_maison.png"))
