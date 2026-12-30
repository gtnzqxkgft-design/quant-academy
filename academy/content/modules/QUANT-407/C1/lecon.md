## Un seul examen {#S1}

:::presentation
Un test sur une seule période dit peu de choses. En découpant le temps en plusieurs plis, on obtient plusieurs examens. Mais en finance, deux jours voisins se ressemblent, et leurs réponses se chevauchent : il faut vider les bords. Ce chapitre t'apprend à construire ces plis, à calculer les vides, et à lire les notes sans te mentir. Les chiffres sont inventés.
:::

:::objectifs
- Construire des plis à fenêtre croissante, glissante, ou par blocs.
- Purger les jours dont la réponse chevauche celle du test.
- Choisir un embargo à partir de la mémoire des colonnes.
- Lire les notes pli par pli, avant leur moyenne.
:::

## Tester plusieurs fois {#S2}

:::definition id=def-plis titre="Un pli"
Un pli est un couple : une période pour apprendre, une période pour tester. La fenêtre est croissante si l'apprentissage garde tout le passé, glissante s'il garde une longueur fixe. Par blocs, il se fait avant et après le test.
:::

:::point id=P1 type=nombre reponse="1000"
Le premier test commence après 600 jours d'apprentissage. Chaque test dure 200 jours, et la fenêtre est croissante. Avec combien de jours apprends-tu avant le troisième test ?
:::

## Vider avant le test {#S3}

:::propriete id=prop-communs titre="Jours communs à deux réponses"
Si la réponse du jour $t$ se lit sur les $h$ jours suivants, deux jours séparés de $d$ jours ont des réponses qui partagent $h - d$ jours quand $d < h$, et aucun sinon.
:::

:::demonstration de=prop-communs
La réponse du jour $t$ couvre les jours $t + 1$ à $t + h$. Celle du jour $t + d$ couvre les jours $t + d + 1$ à $t + d + h$. Les jours communs vont de $t + d + 1$ à $t + h$ : il y en a $h - d$ si $d < h$. Sinon, la seconde commence après la fin de la première.
:::

:::point id=P2 type=nombre reponse="18"
Chaque réponse est le rendement des 30 jours suivants. Deux jours sont séparés de 12 jours. Combien de jours leurs réponses ont-elles en commun ?
:::

## Vider après le test {#S4}

:::methode titre="Entourer un bloc de test"
1. **Note** l'horizon des réponses, et la mémoire de la colonne la plus lente.
2. **Retire** l'horizon, à gauche du test : c'est la purge.
3. **Retire** l'horizon, à droite, puis la mémoire : c'est la purge et l'embargo.
4. **Compte** ce qu'il reste pour apprendre.
5. **Raccourcis** l'horizon ou la mémoire, si ce reste est trop petit.
:::

:::point id=P3 type=nombre reponse="436"
Un test finit au jour 400. L'horizon est de 10 jours, et l'embargo de 25 jours. Quel est le premier jour où l'on recommence à apprendre ?
:::

Mesurons le mensonge. Voici mille deux cents jours sans aucun signal : les colonnes et les rendements sont tirés au hasard, chacun de leur côté. Le modèle cherche les cinq jours qui ressemblent le plus à celui du test, et prévoit la moyenne de leurs réponses. La seule note honnête est zéro.

:::python
```python
import numpy as np

g = np.random.default_rng(12)
n, h, memoire, blocs = 1200, 20, 40, 5

def somme(x, k):
    c = np.cumsum(np.concatenate([np.zeros((1,) + x.shape[1:]), x]), axis=0)
    return c[k:] - c[:-k]

def note(x, y, test, apprendre):
    d = ((x[test][:, None] - x[apprendre][None]) ** 2).sum(axis=2)
    proches = np.argpartition(d, 5, axis=1)[:, :5]
    return np.corrcoef(y[apprendre][proches].mean(axis=1), y[test])[0, 1]

jours, taille = np.arange(n), n // blocs
notes = {'au hasard': [], 'par blocs': [], 'blocs, purge et embargo': []}
for _ in range(12):
    y = somme(g.normal(size=n + h - 1), h)
    x = somme(g.normal(size=(n + memoire - 1, 3)), memoire)
    melange = g.permutation(n)
    for k in range(blocs):
        t = melange[k * taille:(k + 1) * taille]
        notes['au hasard'].append(note(x, y, t, np.setdiff1d(jours, t)))
        a, b = k * taille, (k + 1) * taille - 1
        t = jours[a:b + 1]
        notes['par blocs'].append(note(x, y, t, np.setdiff1d(jours, t)))
        loin = jours[(jours + h < a) | (jours > b + h + memoire)]
        notes['blocs, purge et embargo'].append(note(x, y, t, loin))
print('corrélation moyenne sur 60 plis, sans aucun signal')
for nom, v in notes.items():
    print(f'{nom:<25s}{np.mean(v):6.2f}   marge {np.std(v) / 60 ** 0.5:.2f}')
```
:::

Un tirage au hasard affiche 0,58, alors qu'il n'y a rien à trouver. Le modèle n'a pas prévu : pour chaque jour de test, il a retrouvé la veille ou le lendemain, et recopié leur réponse.

Le découpage en blocs fait tomber la note à 0,02, à une marge de zéro. La purge et l'embargo la ramènent à 0,00. Ici, les blocs sont longs et l'effet des bords est petit. Avec un horizon de trois mois ou des blocs plus courts, il compterait bien davantage.

## Lire les notes {#S5}

:::definition id=def-marge titre="La marge d'une note moyenne"
Avec $K$ plis dont les notes ont un écart type $s$, la marge de la moyenne vaut environ $\frac{s}{\sqrt{K}}$. Elle est un peu trop optimiste, car les plis partagent des jours d'apprentissage.
:::

:::point id=P4 type=nombre reponse="3"
Seize plis donnent une note moyenne de 0,06, avec un écart type de 0,08. À combien de marges d'erreur de zéro se trouve la moyenne ?
:::

## Comme un quant {#S6}

:::exemple titre="« Montrez-moi vos plis »"
Tu prévois le rendement à vingt jours. Tu as dix ans de données, et des colonnes dont la mémoire va jusqu'à soixante jours. Un recruteur te demande de décrire tes tests.

--- solution ---

« Je garde la dernière année à part, et je n'y touche pas. Sur les neuf autres, je fais neuf blocs d'un an.

Autour de chaque bloc, je vide vingt jours à gauche. À droite, je vide vingt jours, puis soixante : ma colonne la plus lente se souvient de soixante jours. Il me reste environ sept ans et demi pour apprendre à chaque fois.

Je choisis mes réglages sur ces plis, en prenant le plus simple parmi ceux qui sont presque aussi bons que le meilleur. Je refais alors un passage avec une fenêtre qui avance, sans aucun apprentissage après le test.

Enfin, j'ouvre la dernière année, une seule fois. Et je montre les dix notes, une par une. »
:::

## Récapitulatif {#S7}

:::resume
- Plusieurs plis, dans l'ordre du temps.
- Croissante, glissante, ou par blocs.
- La purge vide l'horizon, des deux côtés.
- L'embargo ajoute la mémoire des colonnes, à droite.
- Des blocs pour comparer, une fenêtre qui avance pour annoncer.
- Les notes une par une, puis leur moyenne.
- Une dernière période, jamais touchée.
:::

:::references
- [stanford-cs229] couvre : la validation croisée et le choix d'un modèle. En anglais.
- [mit-18-05] couvre : l'erreur type d'une moyenne. En anglais.
:::
