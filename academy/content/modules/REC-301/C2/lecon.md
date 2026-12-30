## Le vestiaire en panne {#S1}

:::presentation
Les énigmes d'entretien ont l'air toutes différentes. En réalité, quatre outils en résolvent la plupart : additionner des moyennes, utiliser la symétrie, regarder un seul pas, tenir compte d'une information. Et dix lignes de Python suffisent pour vérifier.
:::

:::objectifs
- Calculer une moyenne en additionnant des cas simples, même liés.
- Repérer les situations qui se valent.
- Écrire une équation en regardant le premier coup.
- Réviser une probabilité après un résultat.
:::

## Additionner sans tout compter {#S2}

:::propriete id=prop-lineaire titre="Linéarité de la moyenne"
La moyenne d'une somme est la somme des moyennes, que les termes soient liés ou non.
:::

:::demonstration de=prop-lineaire
Prends deux quantités $X$ et $Y$, et toutes les issues $w$ de probabilité $p(w)$. La moyenne de $X + Y$ est la somme des $p(w)(X(w) + Y(w))$. On sépare cette somme en deux : celle des $p(w)X(w)$ et celle des $p(w)Y(w)$. Ce sont les deux moyennes. On n'a jamais utilisé d'indépendance.
:::

:::point id=P1 type=nombre reponse="2"
Tu lances 12 dés à six faces. Combien de « 6 », en moyenne ?
:::

## Toutes les places se valent {#S3}

:::methode titre="Utiliser la symétrie"
1. Vérifie que rien ne distingue les situations, et que personne n'a rien révélé.
2. Compte-les.
3. Donne à chacune la même chance.
:::

:::point id=P2 type=nombre reponse="10" unite=%
Dix candidats passent dans un ordre au hasard. Chance que tu passes en troisième, en % ?
:::

## Un pas, puis on recommence {#S4}

:::definition id=def-pas titre="Raisonner au premier pas"
1. Donner un nom à la moyenne cherchée, une lettre par situation.
2. Lister ce qui peut arriver au premier coup.
3. Écrire ce qui reste à faire dans chaque cas.
4. Résoudre l'équation.
5. Vérifier sur un petit cas.
:::

Toujours vérifier avec une simulation quand tu t'entraînes :

:::python
```python
import random

h = random.Random(1)
N = 20000

def attente(motif):
    x = ''
    while not x.endswith(motif):
        x = x + h.choice('PF')
    return len(x)

def manteaux(n):
    p = list(range(n))
    h.shuffle(p)
    return sum(i == x
               for i, x in enumerate(p))

a = [attente('PP') for i in range(N)]
b = [attente('PF') for i in range(N)]
c = [manteaux(100) for i in range(2000)]
print('pile pile ', round(sum(a)/N, 2))
print('pile face ', round(sum(b)/N, 2))
print('manteaux  ', sum(c) / 2000)
```
:::

Les trois moyennes tombent tout près de 6, de 4 et de 1, sans être exactes : 5,98, 4 et 1,0075. C'est normal. Une simulation ne donne jamais la réponse au centième, elle dit si ton raisonnement tient debout. Et remarque la surprise : « pile, pile » met plus de temps à arriver que « pile, face », alors que les deux motifs ont la même chance à chaque essai.

:::point id=P3 type=nombre reponse="4"
Tu réussis une fois sur quatre à chaque essai. Combien d'essais, en moyenne, jusqu'au premier succès ?
:::

## Ce que le résultat t'apprend {#S5}

:::methode titre="Compter des parties"
1. Imagine un grand nombre de parties, choisi pour tomber juste.
2. Compte celles qui donnent le résultat observé, pour chaque explication.
3. Divise par le total.
:::

:::point id=P4 type=nombre reponse="80" unite=%
Une pièce normale, une à deux piles. Tu en prends une au hasard : deux piles de suite. Chance d'avoir la truquée, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Dix personnes, dix chapeaux… »"
L'intervieweur change le décor, pas le problème.

--- solution ---

« Je cherche une moyenne, donc j'additionne. Pour une personne, la chance d'avoir le bon chapeau est d'une sur dix. Dix personnes, dix fois un dixième : une. Je vérifie avec deux personnes : soit deux contentes, soit zéro, donc une en moyenne. » Reformuler, choisir l'outil, vérifier sur un petit cas : c'est ce que l'on évalue.
:::

## Récapitulatif {#S7}

:::resume
- Les moyennes s'additionnent toujours.
- Rien ne distingue les places : même chance, tant que rien n'est révélé.
- Attente : un coup, puis on recommence.
- Un résultat renforce ce qui le prédisait.
:::

:::references
- [mit-6-041] couvre : dénombrement, conditionnement et moyennes ; en anglais.
- [bertsekas-tsitsiklis] couvre : mêmes outils, avec des exercices ; ouvrage non ouvert, en anglais.
- [jane-street-guide] couvre : style des problèmes posés ; guide non relu en détail, en anglais.
:::
