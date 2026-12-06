# Référence des fonctions algographic

Le repère est celui de Processing : l'origine (0, 0) est en haut à gauche, x va vers la droite, y vers le bas. Les coordonnées et les tailles sont en pixels (sauf après `scale()`).

## Fenêtre

| Fonction | Rôle |
|---|---|
| `size(w, h)` | Crée une zone de dessin de `w` × `h` pixels. Remet tous les réglages par défaut : trait noir d'épaisseur 1, remplissage blanc, texte de taille 12, échelle 1. À appeler en premier. |
| `background(...)` | Remplit tout le fond avec une couleur (voir *Couleurs*). |
| `clear()` | Efface tout ce qui a été dessiné (le fond redevient blanc). |
| `save(nom)` | Enregistre le dessin dans un fichier image, par exemple `save("dessin.png")`. |
| `width`, `height` | Largeur et hauteur fixées par le dernier `size()`, utilisables comme en Processing : `line(0, 0, width, height)`. |

## Couleurs

`background`, `fill` et `stroke` acceptent de 1 à 4 valeurs, comme en Processing (valeurs entre 0 et 255) :

| Appel | Signification |
|---|---|
| `fill(g)` | gris (0 = noir, 255 = blanc) |
| `fill(g, a)` | gris avec transparence `a` (0 = invisible, 255 = opaque) |
| `fill(r, v, b)` | rouge, vert, bleu |
| `fill(r, v, b, a)` | rouge, vert, bleu, transparence |
| `fill("#FF8800")` | code hexadécimal (aussi `"#F80"`) |
| `fill("#FF8800", a)` | code hexadécimal avec transparence |

Constantes disponibles : `BLACK`, `WHITE`, `RED`, `GREEN`, `BLUE`, `YELLOW`, `CYAN`, `MAGENTA`.

| Fonction | Rôle |
|---|---|
| `fill(...)` | Couleur de remplissage des formes suivantes. |
| `noFill()` | Formes suivantes sans remplissage. |
| `stroke(...)` | Couleur du contour et des lignes. |
| `noStroke()` | Formes suivantes sans contour ; `line`, `point` et `arc` ne dessinent alors plus rien. |
| `strokeWeight(n)` | Épaisseur du trait. |

Un réglage reste valable jusqu'au réglage suivant ou jusqu'au prochain `size()`.

## Formes

| Fonction | Dessine |
|---|---|
| `point(x, y)` | un point de la couleur du trait |
| `line(x1, y1, x2, y2)` | un segment |
| `rect(x, y, w, h)` | un rectangle dont le coin haut gauche est (x, y) |
| `square(x, y, c)` | un carré de côté `c`, coin haut gauche en (x, y) |
| `circle(x, y, d)` | un cercle de centre (x, y) et de **diamètre** `d` |
| `ellipse(x, y, w, h)` | une ellipse de centre (x, y), de largeur `w` et de hauteur `h` |
| `triangle(x1, y1, x2, y2, x3, y3)` | un triangle |
| `arc(x, y, w, h, debut, fin)` | un arc d'ellipse centré en (x, y) ; angles en **degrés**, comptés dans le sens des aiguilles d'une montre à partir de la droite. `arc(x, y, 80, 80, 0, 180)` dessine la moitié basse. L'arc n'est pas rempli. |

Les formes sont dessinées dans l'ordre des instructions : la dernière passe par-dessus les précédentes.

## Texte

| Fonction | Rôle |
|---|---|
| `textSize(n)` | Taille du texte. |
| `text(s, x, y)` | Écrit `s` ; (x, y) est le début de la ligne de base. Le texte prend la couleur de remplissage (ou celle du trait après `noFill()`). |

## Échelle

`scale(s)` multiplie toutes les coordonnées et les tailles par `s` ; `scale(sx, sy)` utilise deux facteurs différents. Les appels se cumulent : `scale(2)` puis `scale(3)` donnent une échelle de 6. L'épaisseur du trait et la taille du texte suivent l'échelle. `size()` remet l'échelle à 1.

## Calcul

| Fonction | Renvoie |
|---|---|
| `dist(x1, y1, x2, y2)` | la distance entre les points (x1, y1) et (x2, y2) |

## Hasard

| Fonction | Renvoie |
|---|---|
| `random(b)` | un nombre décimal entre 0 et `b` |
| `random(a, b)` | un nombre décimal entre `a` et `b` |
| `randomSeed(n)` | fixe la graine : le même programme donne alors le même dessin à chaque exécution |

Pour un entier, utiliser `int(random(...))`.

## Affichage dans un notebook

Dans Jupyter ou Colab, le dessin s'affiche tout seul à la fin de la cellule ; il n'y a rien à appeler. Si la cellule définit une fonction `setup()`, elle est exécutée automatiquement, comme en Processing (une seule fois par définition).

Hors notebook (script Python lancé dans un terminal), rien ne s'affiche : utiliser `save()`.

## Remarque sur `width` et `height`

Avec `from algographic import *`, Python copie les noms une fois, au moment de l'import. Pour que `width` et `height` suivent quand même `size()`, comme en Processing, `size()` met à jour ces deux variables dans le programme qui l'appelle (le notebook, le script, ou le module où `setup()` est définie). Avec `import algographic`, on écrit `algographic.width` et `algographic.height`.

Conséquence : `width` et `height` sont réservés, comme en Processing. Une variable du même nom serait remplacée au prochain `size()`.
