# Un dégradé : une ligne par colonne, la couleur dépend de x
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import ag2
from ag2 import *

size(400, 200)

# Avec "from ag2 import *", width et height valent 0 (copiés à l'import).
# On les lit donc dans le module : ag2.width, ag2.height.
for x in range(ag2.width):
    rouge = 255 * x / ag2.width
    stroke(rouge, 80, 255 - rouge)
    line(x, 0, x, ag2.height)

save(os.path.join(os.path.dirname(__file__), "images", "04_degrade.png"))
