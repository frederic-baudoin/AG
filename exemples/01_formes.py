# Les formes de base, trait et remplissage
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from algographic import *

size(400, 300)
background(230)

# un rectangle et un carré
fill(255, 200, 0)
rect(20, 20, 120, 80)
fill(BLUE)
square(160, 20, 80)

# un cercle sans contour et une ellipse sans remplissage
noStroke()
fill(255, 0, 0)
circle(320, 60, 80)

stroke(0)
strokeWeight(3)
noFill()
ellipse(80, 190, 120, 60)

# un triangle, une ligne, un arc
strokeWeight(1)
fill(0, 160, 80)
triangle(170, 240, 230, 140, 290, 240)
line(20, 280, 380, 280)
strokeWeight(4)
arc(340, 200, 80, 80, 0, 180)

# du texte
fill(0)
textSize(14)
text("algographic", 20, 260)

save(os.path.join(os.path.dirname(__file__), "images", "01_formes.png"))
