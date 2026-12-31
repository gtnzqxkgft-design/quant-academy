## Deux camions se croisent {#S1}

:::presentation
Des dépôts ont du stock, des magasins ont des besoins, chaque route a un tarif : qui livre qui ? Ce chapitre écrit ce problème dans un tableau, construit un premier plan, l'améliore par des échanges en boucle, puis trouve les routes qui ne servent à rien. Il reprend la livraison du chapitre 1, qui est un exemple fictif.
:::

:::objectifs
- Écrire un plan de transport dans un tableau équilibré.
- Construire un premier plan possible.
- Améliorer un plan avec une boucle.
- Repérer une route inutile grâce à son surcoût.
:::

## Le tableau des routes {#S2}

:::definition id=def-transport titre="Problème de transport"
On connaît le **stock** de chaque dépôt, la **demande** de chaque magasin et le **tarif** de chaque route. On cherche les quantités $x_{i,j}$ qui coûtent le moins. Chaque **ligne** (un dépôt) ne dépasse pas son stock. Chaque **colonne** (un magasin) reçoit ce qui est demandé. Le tableau est **équilibré** quand le stock total égale la demande totale.
:::

| | Île | Val | Baie | Réserve | Stock |
|---|---|---|---|---|---|
| Nord | 4 € | 6 € | 9 € | 0 € | 40 |
| Sud | 5 € | 3 € | 7 € | 0 € | 30 |
| Demande | 25 | 20 | 15 | 10 | 70 |

:::methode titre="Équilibrer un tableau"
1. Trop de stock : ajoute un magasin fictif. Son tarif est le coût de garder une palette.
2. Trop de demande : ajoute un dépôt fictif. Son tarif est la pénalité d'une palette non livrée.
3. Une route interdite : retire la variable.
:::

:::propriete id=prop-entier titre="Des nombres entiers, sans les demander"
Si tous les stocks et toutes les demandes sont entiers, chaque coin du problème de transport est entier. Un plan de coin utilise au plus $n + m - 1$ routes, avec $n$ dépôts et $m$ magasins, colonne fictive comprise.
:::

Un cas particulier est l'**affectation** : chaque ligne et chaque colonne vaut 1. Qui fait quelle tournée, quelle équipe prend quel quai ? Les réponses sont des 0 et des 1.

:::point id=P1 type=nombre reponse="15" unite="palettes"
Trois dépôts ont 50, 30 et 40 palettes. Les magasins en demandent 105 en tout. Combien de palettes restent en réserve ?
:::

## Un premier plan {#S3}

:::methode titre="Trois recettes de départ"
1. **Le coin nord-ouest** : remplir depuis le coin en haut à gauche, sans regarder les tarifs.
2. **La case la moins chère** : la servir le plus possible, puis passer à la suivante.
3. **Les regrets** : servir d'abord le magasin qui perdrait le plus à changer de dépôt.
:::

:::exemple titre="Notre livraison, par le coin"
Remplir le tableau depuis le coin en haut à gauche.

--- solution ---

Nord vers Île : 25. Nord vers Val : 15, et Nord est vide. Sud vers Val : 5. Sud vers Baie : 15. Sud vers Réserve : 10. Coût : $100 + 90 + 15 + 105 = 310$ €. C'est le plan de la semaine dernière du chapitre 1.
:::

:::python
```python
def glouton(routes, s, d):
    total = 0
    for p, i, j in sorted(routes):
        q = min(s[i], d[j])
        s[i] = s[i] - q
        d[j] = d[j] - q
        total = total + p * q
    return total

bien = [(4,0,0), (6,0,1), (9,0,2), (5,1,0), (3,1,1), (7,1,2)]
print(glouton(bien, [40, 30], [25, 20, 15]))
mal = [(1,0,0), (2,0,1), (3,1,0), (10,1,1)]
print(glouton(mal, [10, 10], [10, 10]))
```
```sortie
275
110
```
:::

:::attention
Dans le second exemple, le meilleur plan coûte 50 €, et non 110. La recette de la case la moins chère a obligé la dernière livraison à passer par la route à 10 €.
:::

:::point id=P2 type=nombre reponse="12"
4 dépôts et 9 magasins, tableau équilibré. Combien de routes un plan de coin utilise-t-il, au plus ?
:::

## Échanger en boucle {#S4}

:::definition id=def-boucle titre="Boucle d'échange"
Une **boucle** part d'une route vide, et passe par des routes utilisées, en changeant de ligne puis de colonne. On ajoute une palette sur la première, on en retire une sur la deuxième, on en ajoute une sur la troisième, et ainsi de suite. Chaque dépôt et chaque magasin gardent leur total.
:::

:::exemple titre="De 310 à 275 €"
Améliorer le plan du coin nord-ouest.

--- solution ---

**Première boucle.** Nord vers Réserve $(+0)$, Nord vers Val $(-6)$, Sud vers Val $(+3)$, Sud vers Réserve $(-0)$ : $-3$ € par palette. On en déplace 10, tout ce que Sud avait en réserve. Coût : 280 €.

**Deuxième boucle.** Nord vers Baie $(+9)$, Nord vers Val $(-6)$, Sud vers Val $(+3)$, Sud vers Baie $(-7)$ : $-1$ € par palette. On en déplace 5. Coût : 275 €.

Aucune autre route vide ne donne une boucle négative : c'est le minimum.
:::

:::attention
La seconde boucle fait entrer Nord vers Baie, la route la plus chère du tableau. Interdire cette route ferait remonter le meilleur coût à 280 €.
:::

:::point id=P3 type=nombre reponse="3" unite="€"
Une boucle ajoute une palette sur des routes à 8 € et 5 €, et en retire une sur des routes à 6 € et 4 €. De combien le coût change-t-il, par palette ?
:::

## La route de trop {#S5}

:::definition id=def-surcout titre="Prix rendu, surcoût"
Le **prix rendu** $w_j$ est ce que coûterait une palette de plus demandée au magasin $j$. La **valeur au dépôt** $s_i$ est ce que ferait gagner une palette de plus au dépôt $i$. Le **surcoût** de la route de $i$ à $j$ est $c_{i,j} + s_i - w_j$. C'est ce que l'on perd à chaque palette qui l'emprunte.
:::

:::propriete id=prop-surcout titre="Le test du meilleur plan"
Un plan est le meilleur si l'on peut trouver des prix tels que chaque route ait un surcoût positif ou nul, que chaque route utilisée ait un surcoût nul, et qu'un dépôt qui a encore du stock ait une valeur nulle.
:::

:::exemple titre="Les surcoûts de notre livraison"
Prix rendus : Île 4 €, Val 5 €, Baie 9 €. Valeur au dépôt : Nord 0 €, Sud 2 €.

--- solution ---

| | Île | Val | Baie |
|---|---|---|---|
| Nord | $4 + 0 - 4 = 0$ | $6 + 0 - 5 = 1$ | $9 + 0 - 9 = 0$ |
| Sud | $5 + 2 - 4 = 3$ | $3 + 2 - 5 = 0$ | $7 + 2 - 9 = 0$ |

Deux routes sont inutiles : Nord vers Val, et Sud vers Île. Le plancher vaut $25 \times 4 + 20 \times 5 + 15 \times 9 - 30 \times 2 = 275$ €. Le plan l'atteint.
:::

:::point id=P4 type=nombre reponse="3" unite="€"
Une route coûte 5 € par palette. La palette vaut 2 € au dépôt, et 4 € rendue au magasin. Quel est le surcoût de la route ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Chaque région se débrouille »"
On te dit : « Chaque région organise ses livraisons. Elles sont toutes très efficaces. Que pourriez-vous améliorer ? »

--- solution ---

« Je mettrais tous les flux sur une même carte. Je chercherais deux camions qui se croisent avec le même produit : c'est une boucle qui gagne. Puis je calculerais le meilleur plan commun, et son coût. Si une région y perd, il faudra partager le gain avec elle, sinon elle refusera, et elle aura raison. Le calcul prend une semaine. L'accord prendra plus longtemps. »
:::

## Récapitulatif {#S7}

:::resume
- Lignes : les dépôts. Colonnes : les magasins.
- Trop de stock : un magasin fictif.
- Première recette, puis des boucles.
- Une boucle garde tous les totaux.
- Surcoût : tarif, plus valeur au dépôt, moins prix rendu.
- Une route utile a un surcoût nul.
:::

:::references
- [fulkerson-transport] couvre : le problème de transport et l'affectation.
- [mit-15-053] couvre : les flux dans un réseau, séance 16.
- [mit-15-093j] couvre : les réseaux de flux, séances 10 et 11.
:::
