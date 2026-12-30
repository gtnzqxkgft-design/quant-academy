## La recette {#S1}

:::presentation
Un recruteur lit cent projets qui « marchent très bien ». Le tien donnera un score, sa marge, ses échecs, et la commande pour tout refaire. Ce chapitre t'apprend à écrire ce rapport de deux pages, et à éviter les tricheries que l'on commet sans le vouloir.
:::

:::objectifs
- Donner tout ce qu'il faut pour refaire la mesure.
- Accompagner chaque score de sa marge.
- Classer les échecs par cause, et les montrer.
- Comparer à une solution simple, sur les mêmes questions.
:::

## Que l'on peut refaire {#S2}

:::methode titre="Le rapport, en cinq parties"
1. **La question** : à quoi le rapport répond, et pour qui.
2. **La recette** : les questions du test, la règle de notation, les versions, les réglages, la date, la commande.
3. **Les scores** : chacun avec sa marge, à côté de la solution simple.
4. **Les échecs** : combien, par cause, avec un exemple de chaque.
5. **Les limites** : pour quoi ces chiffres ne valent pas.
:::

:::point id=P1 type=nombre reponse="6"
Un rapport annonce 91 %. Deux relances donnent 86 % et 84 %. De combien de points le rapport dépasse-t-il leur moyenne ?
:::

## Un score et sa marge {#S3}

:::definition id=def-marge titre="Marge d'un score"
La marge dit de combien le score mesuré peut s'écarter du vrai niveau, parce que l'on n'a posé qu'un certain nombre de questions. Elle ne parle que de questions du même genre que celles du test.
:::

:::propriete id=prop-marge titre="La règle de la racine"
Un score $p$ mesuré sur $n$ questions a une marge à 95 % d'environ $2\sqrt{p(1-p)/n}$. Elle ne dépasse jamais $1/\sqrt{n}$.
:::

:::demonstration de=prop-marge
Le nombre de réponses justes suit une loi binomiale, dont l'écart type vaut $\sqrt{np(1-p)}$. Le score est ce nombre divisé par $n$ : son écart type vaut $\sqrt{p(1-p)/n}$. Deux écarts types couvrent environ 95 % des cas. Et $p(1-p) = 1/4 - (p - 1/2)^2$ ne dépasse jamais $1/4$ : la marge ne dépasse donc jamais $2 \times \frac{1}{2\sqrt{n}} = 1/\sqrt{n}$.
:::

:::point id=P2 type=nombre reponse="2.5" unite="%"
Avec la règle $1/\sqrt{n}$, quelle est la marge d'un score mesuré sur 1 600 questions, en % ?
:::

## Montrer les échecs {#S4}

Voici le cœur d'un rapport, calculé en entier. Les notes sont inventées, tirées au hasard. La marge se calcule ici sans formule : on retire cent questions au hasard parmi les cent, deux mille fois, et l'on regarde comment le score bouge.

:::python
```python
import random

random.seed(8)
TYPES = {'fait simple': (45, 0.80, 0.93), 'calcul': (20, 0.30, 0.70),
         'tableau': (15, 0.45, 0.30), 'hors document': (20, 0.25, 0.90)}
notes = []                                 # une ligne par question : type, version simple, moteur
for nom, (n, a, b) in TYPES.items():
    for _ in range(n):
        notes.append((nom, random.random() < a, random.random() < b))

def part(valeurs):
    return 100 * sum(valeurs) / len(valeurs)

def marge(mesure, tirages=2000):           # on retire les questions au hasard, avec remise
    v = sorted(mesure(random.choices(notes, k=len(notes))) for _ in range(tirages))
    return v[int(0.025 * tirages)], v[int(0.975 * tirages)]

MESURES = {
    'version simple': lambda x: part([a for _, a, b in x]),
    'moteur': lambda x: part([b for _, a, b in x]),
    'écart': lambda x: part([b for _, a, b in x]) - part([a for _, a, b in x]),
}
print(len(notes), 'questions')
for nom, mesure in MESURES.items():
    bas, haut = marge(mesure)
    print(f'{nom:15} {mesure(notes):4.0f}   entre {bas:3.0f} et {haut:3.0f}')

print()
for nom in TYPES:
    x = [q for q in notes if q[0] == nom]
    avant, apres = part([a for _, a, b in x]), part([b for _, a, b in x])
    print(f'{nom:15} {avant:4.0f} -> {apres:3.0f}   ({len(x)} questions)')
```
:::

Le moteur réussit 75 questions sur 100, entre 66 et 83. La version simple en réussit 54. L'écart est de 21 points, et sa marge va de 9 à 33 : elle ne touche pas zéro, donc le progrès est réel, même si sa taille reste floue.

Le second tableau vaut autant que le premier. Le moteur gagne partout où il faut calculer ou savoir refuser. Il **perd** sur les tableaux, de 47 à 27. Avec quinze questions seulement, ce recul est très incertain : le rapport doit le dire, et proposer la suite, par exemple écrire quarante questions de plus sur des tableaux. Celui qui ne donne que le « 75 » cache la phrase la plus utile du rapport.

:::point id=P3 type=nombre reponse="40" unite="%"
Un moteur a 60 échecs. Dans 24 d'entre eux, la réponse contredit la page trouvée. Quelle part des échecs est-ce, en % ?
:::

## Comparer sans tricher {#S5}

:::attention
Trois tricheries que l'on commet sans le vouloir : retirer les questions ratées, garder la meilleure de vingt versions sans la mesurer à nouveau, et comparer deux scores obtenus sur des questions différentes.
:::

:::point id=P4 type=nombre reponse="0.488" forme=probabilite
Trois versions n'apportent aucun progrès. Chacune a une chance de 0,2 de paraître meilleure par hasard, sans lien entre elles. Quelle est la chance qu'au moins une paraisse meilleure ?
:::

## Comme en entretien {#S6}

:::exemple titre="Le résumé, en cinq lignes"
Écris le haut de ton rapport. Il sera peut-être la seule partie lue (exemple fictif).

--- solution ---

« Le moteur répond à des questions sur des contrats, en citant la page. Sur 100 questions écrites avant le développement, il en réussit 82, entre 74 et 89. Une recherche par mots seule en réussit 61. Sur les 18 échecs, 6 viennent de tableaux mal lus et 7 d'une page introuvable. Il n'a pas été essayé sur des documents scannés. Pour tout refaire : `python evaluer.py`, douze minutes, trois euros. »
:::

## Récapitulatif {#S7}

:::resume
- Une commande suffit pour tout refaire.
- Cent questions, dix points de marge au plus.
- Les échecs à côté du score, par cause.
- Toujours une solution simple en face.
- La meilleure version se mesure à nouveau.
:::

:::references
- [mit-18-05] couvre : intervalles de confiance, rééchantillonnage et comparaison de deux proportions. En anglais.
- [arxiv-juge-llm] couvre : faire noter des réponses par un modèle, et comparer ses notes à celles de personnes. En anglais.
:::
