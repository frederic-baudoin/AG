# AG — Algo Graphique

`algographic` est une petite bibliothèque Python pour apprendre l'algorithmique en dessinant. Elle reprend les noms et le repère de [Processing](https://processing.org) (`size`, `fill`, `rect`, `circle`…) et dessine avec matplotlib, ce qui permet de l'utiliser directement dans Google Colab ou Jupyter, sans rien installer d'autre.

Elle sert dans des cours d'introduction à la programmation (L1, NSI) : variables, conditions, boucles et fonctions se travaillent sur des dessins, dont le résultat se voit tout de suite.

![Exemples](exemples/images/01_formes.png)

## Démarrer dans Colab ou Jupyter

Dans une première cellule :

```python
!wget -q https://raw.githubusercontent.com/frederic-baudoin/AG/main/algographic.py
from algographic import *
```

Puis :

```python
size(400, 300)
background(230)
fill(255, 0, 0)
circle(200, 150, 100)
```

Le dessin s'affiche à la fin de la cellule. Chaque nouveau `size()` repart d'une feuille vierge avec les réglages par défaut.

En dehors d'un notebook, on termine par `save("dessin.png")`.

## Fonctions disponibles

| Catégorie | Fonctions |
|---|---|
| Fenêtre | `size`, `background`, `clear`, `save`, `width`, `height` |
| Couleurs et trait | `fill`, `noFill`, `stroke`, `noStroke`, `strokeWeight` |
| Formes | `point`, `line`, `rect`, `square`, `circle`, `ellipse`, `triangle`, `arc` |
| Texte | `textSize`, `text` |
| Échelle | `scale` |
| Calcul | `dist` |
| Hasard | `random`, `randomSeed` |

Le détail de chaque fonction est dans [docs/reference.md](docs/reference.md).

## Exemples

Le dossier [exemples](exemples) contient des programmes courts, chacun avec l'image qu'il produit :

| Programme | Notion | Résultat |
|---|---|---|
| [01_formes.py](exemples/01_formes.py) | formes, couleurs, trait | <img src="exemples/images/01_formes.png" width="200"> |
| [02_grille.py](exemples/02_grille.py) | boucles imbriquées, condition | <img src="exemples/images/02_grille.png" width="200"> |
| [03_hasard.py](exemples/03_hasard.py) | hasard, transparence | <img src="exemples/images/03_hasard.png" width="200"> |
| [04_degrade.py](exemples/04_degrade.py) | boucle, calcul de couleur, `width` | <img src="exemples/images/04_degrade.png" width="200"> |
| [05_fonction_maison.py](exemples/05_fonction_maison.py) | fonction avec paramètres, boucle `while` | <img src="exemples/images/05_fonction_maison.png" width="200"> |
| [06_echelle.py](exemples/06_echelle.py) | `scale()` | <img src="exemples/images/06_echelle.png" width="200"> |

Pour les relancer : `python exemples/02_grille.py` (l'image est réécrite dans `exemples/images`).

## Notebooks d'exercices

Le dossier [notebooks](notebooks) contient des séries d'exercices prêtes à l'emploi : énoncé, cellule de réponse, indice et correction repliés.

| Notebook | Contenu | Ouvrir |
|---|---|---|
| [ALGO_Graphique_boucles.ipynb](notebooks/ALGO_Graphique_boucles.ipynb) | rappels sur `while`, `for` et `range`, puis 11 exercices de dessin : boucles simples, jeu du chaos, boucles imbriquées, cercles de Ford | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/frederic-baudoin/AG/blob/main/notebooks/ALGO_Graphique_boucles.ipynb) |
| [boucles_simples.ipynb](notebooks/boucles_simples.ipynb) | 17 exercices sur `for` et `while`, en console puis en dessin | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/frederic-baudoin/AG/blob/main/notebooks/boucles_simples.ipynb) |

![Quelques dessins du notebook ALGO_Graphique_boucles](notebooks/images/algo_graphique_boucles/apercu.png)

Dans `ALGO_Graphique_boucles.ipynb`, les indices et les corrections sont des cellules repliées : dans Colab, cliquer sur « Afficher le code » ; dans Jupyter (version 7 ou JupyterLab), cliquer sur les trois points `•••` de la cellule. Les corrections peuvent aussi être exécutées directement.

## Différences avec Processing

- Les couleurs s'écrivent entre guillemets : `fill("#FF8800")`.
- Pas d'animation : `draw()` n'est pas appelée en boucle. `setup()` est exécutée automatiquement dans un notebook.
- `random()` renvoie un décimal, comme en Processing ; `int(random(10))` pour un entier.

## Les autres fichiers

| Fichier | Rôle |
|---|---|
| `algographic.py` | la bibliothèque (anciennement `ag2.py`) |
| `ag.py` | première version (couleurs à une seule valeur), gardée pour les anciens notebooks |
| `processing_runner.py` | convertit du code Processing (Java) en Python, l'exécute avec algographic et enregistre l'image, en couleur et en niveaux de gris ; sert à préparer des énoncés d'exercices |
| `convertisseur.py`, `convert.py`, `convertRunSave.py` | versions antérieures du convertisseur |

## Dépendances

Python 3 et matplotlib (déjà présents dans Colab). IPython pour l'affichage automatique dans un notebook.

## Auteur

Frédéric Baudoin
