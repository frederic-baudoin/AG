# Un dégradé : une ligne par colonne, la couleur dépend de x
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from algographic import *

size(400, 200)

# width et height sont mis à jour par size(), comme en Processing
for x in range(width):
    rouge = 255 * x / width
    stroke(rouge, 80, 255 - rouge)
    line(x, 0, x, height)

save(os.path.join(os.path.dirname(__file__), "images", "04_degrade.png"))
