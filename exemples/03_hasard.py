# Des cercles placés au hasard, avec transparence
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from algographic import *

size(400, 300)
background(20, 30, 60)
randomSeed(42)   # même dessin à chaque exécution

noStroke()
for i in range(150):
    x = random(400)
    y = random(300)
    d = random(5, 40)
    fill(random(100, 255), random(50, 200), 255, 120)   # alpha = 120
    circle(x, y, d)

save(os.path.join(os.path.dirname(__file__), "images", "03_hasard.png"))
