## Six toits de plus {#S1}

:::presentation
Combien d'entrepôts faut-il ? Ce chapitre montre comment la distance baisse quand on en ouvre, pourquoi le total a un creux, comment choisir parmi plusieurs sites, et ce que coûte vraiment une fermeture. Les cas sont fictifs, sauf une étude américaine citée.
:::

:::objectifs
- Estimer la distance moyenne avec un, quatre ou neuf entrepôts.
- Trouver le nombre qui rend le total le plus petit.
- Juger un site par ce qu'il ajoute au réseau.
- Chiffrer une fermeture, avec son coût de départ et la capacité du voisin.
:::

## Plus d'entrepôts, moins de kilomètres {#S2}

:::propriete id=prop-racine titre="La règle de la racine"
Si les clients sont bien répartis sur une région, et les entrepôts bien placés, la distance moyenne avec $n$ entrepôts vaut environ celle d'un seul, divisée par $\sqrt{n}$.
:::

:::demonstration de=prop-racine
Chaque entrepôt couvre une zone dont la surface est $n$ fois plus petite. Une zone de même forme et de surface $n$ fois plus petite a toutes ses longueurs divisées par $\sqrt{n}$. Une distance est une longueur. C'est un raisonnement approché : les bords de la région et les villes le troublent.
:::

:::exemple titre="Ce que trouve une étude"
Aux États-Unis, une étude publiée en 2024 donne 811 miles en moyenne avec le meilleur entrepôt unique, et 497 avec les deux meilleurs. Que disait la règle ?

--- solution ---

$811 \div \sqrt{2} \approx 573$ miles. L'étude trouve moins, parce que les habitants se regroupent près de deux côtes éloignées. La règle donne l'ordre de grandeur, pas la réponse.
:::

:::point id=P1 type=nombre reponse="200" unite="km"
Avec un entrepôt, la distance moyenne est de 400 km. Combien avec quatre, si les clients sont bien répartis ?
:::

## Le total a un creux {#S3}

:::propriete id=prop-creux titre="La règle du suivant"
On ouvre un entrepôt de plus tant qu'il économise plus de transport qu'il ne coûte. Quand chaque ouverture rapporte moins que la précédente, le total descend, puis remonte.
:::

:::demonstration de=prop-creux
Notons $t_n$ le transport avec $n$ entrepôts, et $f$ le loyer. Le total change de $f - (t_n - t_{n+1})$ à l'ouverture suivante. Tant que le gain $t_n - t_{n+1}$ dépasse $f$, ce changement est négatif. Comme les gains diminuent, il devient positif à un moment, et le reste.
:::

:::exemple titre="Trois ou quatre ?"
En milliers d'euros, le transport vaut 800, 560, 460 puis 400. Un entrepôt coûte 90. Combien en ouvrir ?

--- solution ---

Le deuxième économise 240, le troisième 100, le quatrième 60. On s'arrête à trois : le quatrième ne paie pas son loyer.
:::

:::python
```python
def combien(t, f):
    n = 1
    for k in range(len(t)):
        a = t[k] + (k + 1) * f
        b = t[n - 1] + n * f
        if a < b:
            n = k + 1
    return n

print(combien([800, 560, 460, 400], 90))
print(combien([800, 560, 460, 400], 180))
```
```sortie
3
2
```
:::

:::point id=P2 type=nombre reponse="490"
En milliers d'euros, le transport vaut 500 avec un entrepôt, 350 avec deux, 290 avec trois. Chacun coûte 70. Quel est le plus petit total ?
:::

## Ouvrir, ou non {#S4}

:::definition id=def-reseau titre="Un réseau"
Un **réseau** est la liste des sites ouverts. Son coût est la somme des loyers, plus, pour chaque client, le trajet depuis le site ouvert le moins cher pour lui.
:::

:::attention
La valeur d'un site dépend des autres. Deux sites rentables séparément peuvent ne pas l'être ensemble, s'ils servent les mêmes clients.
:::

:::methode titre="Ajouter un site à la fois"
1. Calculer le coût de chaque site ouvert seul, et garder le meilleur.
2. Essayer d'ajouter chacun des autres.
3. Garder l'ajout qui fait le plus baisser le total.
4. Recommencer, jusqu'à ce qu'aucun ajout n'aide.
5. Vérifier avec un programme en nombres entiers, si l'enjeu le mérite.
:::

:::point id=P3 type=nombre reponse="50"
En milliers d'euros par an, un site économise 140 de transport et coûte 90. Combien rapporte-t-il ?
:::

## Fermer sans casser {#S5}

:::definition id=def-capacite titre="Capacité d'un entrepôt"
La **capacité** est ce qu'un entrepôt peut recevoir, garder et préparer par jour. Elle dépend des quais, des places, des heures et des personnes.
:::

:::methode titre="Chiffrer une fermeture"
1. Ce que l'on ne paie plus chaque année.
2. Ce que l'on paie en plus : transport, équipe du voisin.
3. Ce que coûte le départ, une seule fois.
4. La durée de remboursement : le départ, divisé par le gain annuel réel.
5. La place chez le voisin, puis ce que cela fait aux personnes.
:::

:::exemple titre="Deux ans pour rembourser"
On économise 150 par an, le transport monte de 90, le départ coûte 120. Est-ce intéressant ?

--- solution ---

Le gain réel est de 60 par an. Le départ est remboursé en deux ans. Au bout de cinq ans, on a gagné $5 \times 60 - 120 = 180$.
:::

:::point id=P4 type=nombre reponse="75"
En milliers d'euros par an, fermer un entrepôt économise 120 et ajoute 45 de transport. Quel est le gain annuel ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Combien d'entrepôts pour nous ? »"
On te donne les ventes par région et un plan du réseau actuel.

--- solution ---

« Je calcule le coût total de plusieurs réseaux, pas seulement le transport. J'ouvre tant que le suivant paie son loyer. Je regarde ensuite l'écart entre les deux meilleurs : s'il est petit, je préfère le plus simple. Je refais le calcul avec un carburant plus cher et des volumes plus bas. Enfin, si l'on ferme un site, je vérifie la place du voisin et je dis clairement ce que cela change pour les équipes. »
:::

## Récapitulatif {#S7}

:::resume
- Distance moyenne : divisée par la racine du nombre d'entrepôts.
- On ouvre tant que le suivant paie son loyer.
- Un site vaut ce qu'il ajoute au réseau.
- Fermer : gain réel, coût du départ, place du voisin.
- Autour du creux, préférer le plus simple.
:::

:::references
- [scmr-entrepots] couvre : les distances moyennes aux États-Unis, avec un ou deux entrepôts.
- [mit-15-762j] couvre : la planification d'une chaîne comme un tout.
:::
