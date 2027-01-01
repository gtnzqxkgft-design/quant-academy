## Une fourchette vaut mieux qu'un chiffre {#S1}

:::presentation
Une prévision ne sert qu'à décider. Et pour décider, un seul nombre ne suffit pas : il faut savoir jusqu'où la réalité peut aller, et ce que coûte chaque erreur. Ce chapitre fabrique une fourchette avec les erreurs passées, y lit la quantité à commander, puis vérifie que les promesses sont tenues. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Construire une fourchette avec des erreurs passées.
- Calculer un quantile, avec des données ou une loi simple.
- Choisir le quantile selon le coût d'un manque et celui d'un reste.
- Vérifier qu'un quantile tient sa promesse.
:::

## Un nombre, ou une fourchette {#S2}

:::definition id=def-fourchette titre="Une fourchette à 80 %"
Un intervalle dans lequel les ventes tombent environ huit fois sur dix. Les deux autres fois font partie de la promesse.
:::

:::methode titre="Une fourchette sans théorie"
1. Rassembler les erreurs passées du modèle, sur des semaines **qu'il n'avait pas vues** : ventes moins prévision.
2. Les ranger.
3. Retirer les plus basses et les plus hautes, autant de chaque côté.
4. Ajouter à la prévision la plus petite et la plus grande erreur qui restent.
:::

:::exemple titre="Dix erreurs"
Les erreurs rangées sont –40, –25, –15, –10, –5, 0, 10, 20, 30, 55. La prévision est 300. Quelle fourchette à 80 % ?

--- solution ---

On garde huit erreurs sur dix : de –25 à 30. La fourchette va de $300 - 25 = 275$ à $300 + 30 = 330$. Avec dix erreurs seulement, elle est elle-même incertaine. Avec cent, on lui ferait davantage confiance.
:::

:::attention
Les erreurs mesurées sur les données d'apprentissage sont trop petites. Elles donnent une fourchette trop étroite, et une équipe trop sûre d'elle.
:::

:::point id=P1 type=nombre unite="pièces" reponse="420"
La prévision est de 350 pièces. Huit fois sur dix, les ventes vont de 10 % de moins à 20 % de plus. Quel est le haut de la fourchette ?
:::

## Lire un quantile {#S3}

:::definition id=def-quantile titre="Le quantile"
Le quantile 90 % des ventes est la quantité que les ventes ne dépassent pas, neuf fois sur dix. C'est donc la quantité qui **suffit** neuf fois sur dix. On dit aussi « 90e centile ».
:::

:::exemple titre="De petits nombres entiers"
Un article se vend 0, 1, 2 ou 3 fois par jour dans un magasin. La moyenne est de 0,6 et l'écart type de 0,9. Peut-on dire « entre –0,5 et 1,7 » ?

--- solution ---

Non : on ne vend pas –0,5 article. La règle « moyenne plus ou moins un multiple de l'écart type » convient mal à de petits nombres entiers, et c'est le cas de la plupart des articles d'un magasin. On compte directement : combien de jours à 0, à 1, à 2 ? Le quantile se lit dans cette liste.
:::

:::attention
Les quantiles ne s'additionnent pas. Dix magasins qui demandent 50 pièces chacun, pour suffire neuf fois sur dix, n'en demandent pas 500 ensemble, sauf si leurs grosses semaines tombent toutes en même temps.
:::

:::point id=P2 type=nombre unite="pièces" reponse="140"
Les ventes vont de 50 à 150 pièces, et toutes les valeurs sont aussi probables. Quelle quantité suffit 90 fois sur 100 ?
:::

## Choisir selon les coûts {#S4}

:::definition id=def-cout titre="Le coût d'une erreur"
Pour une quantité $q$ et des ventes possibles $v$, le coût vaut $m(v - q)$ s'il en manque, et $s(q - v)$ s'il en reste. $m$ est le coût d'une pièce manquante, $s$ celui d'une pièce en trop.
:::

:::propriete id=prop-quantile titre="Le meilleur quantile"
La quantité qui rend ce coût le plus petit possible, en moyenne, est le quantile $\frac{m}{m + s}$ des ventes.
:::

:::demonstration de=prop-quantile
Appelons $F$ la chance que les ventes ne dépassent pas $q$. Ajoutons une pièce. Si elle est de trop, ce qui arrive avec la chance $F$, le coût monte de $s$. Si elle manquait, avec la chance $1 - F$, le coût baisse de $m$. En moyenne, le coût change de $sF - m(1 - F) = (m + s)F - m$. C'est négatif tant que $F < \frac{m}{m + s}$ : on ajoute. C'est positif ensuite : on s'arrête. Le minimum est donc là où $F = \frac{m}{m + s}$.
:::

:::python
```python
ventes = [80, 85, 90, 95, 100,
          105, 110, 120, 140, 170]
m, s = 12, 4

def cout(q, v):
    if v > q:
        return (v - q) * m
    return (q - v) * s

for q in (100, 110, 120, 140, 170):
    t = sum(cout(q, v) for v in ventes)
    print(q, t / len(ventes))
```
```sortie
100 194.0
110 162.0
120 154.0
140 170.0
170 242.0
```
:::

:::exemple titre="La main qui ne suit pas"
Dans une expérience publiée en 2000, des joueurs connaissaient toutes les probabilités. Pour un produit très rentable, ils commandaient trop peu. Pour un produit peu rentable, ils commandaient trop. Que faire, dans une équipe ?

--- solution ---

Écrire le calcul avant la réunion, avec les deux coûts. Puis discuter des coûts, et non du résultat. La moyenne attire la main, même quand on sait qu'elle a tort.
:::

:::point id=P3 type=nombre unite="fois" reponse="75"
Une pièce qui manque coûte 9 €. Une pièce en trop coûte 3 €. Combien de fois sur 100 faut-il en avoir assez ?
:::

## Vérifier ses quantiles {#S5}

:::definition id=def-calibre titre="Un modèle calibré"
Ses promesses se réalisent aussi souvent qu'il l'annonce : un quantile à 90 % est dépassé environ un jour sur dix, ni plus, ni moins.
:::

:::methode titre="Contrôler une promesse"
1. Compter les jours où les ventes ont dépassé la quantité.
2. Calculer le nombre attendu : le nombre de jours, fois la part de dépassement promise.
3. Comparer. Un petit écart peut venir du hasard.
4. Regarder **quand** tombent les dépassements : par mois, par magasin, par produit.
5. Refaire la fourchette avec des erreurs récentes.
:::

:::exemple titre="Dix pour cent, tous en hiver"
Une quantité promise à 90 % est dépassée 36 jours sur 365. Les 36 jours sont en décembre et en janvier. Est-elle bien réglée ?

--- solution ---

Non. Sur 62 jours d'hiver, elle est dépassée 36 fois, soit 58 % du temps. Le reste de l'année, elle n'est jamais dépassée : elle est trop haute. Les deux défauts se compensent dans le total. Il faut une quantité par saison.
:::

:::attention
Un quantile jamais dépassé n'est pas un bon quantile. Il coûte des restes tous les jours pour une promesse que personne n'a demandée.
:::

:::point id=P4 type=nombre unite="jours" reponse="9"
Une quantité doit suffire 90 % des jours. Sur 150 jours, elle a été dépassée 24 fois. Combien de dépassements de trop ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La chaise du couloir"
Mon grand-père rentrait de l'usine entre six heures et sept heures. Cela dépendait du train. Ma grand-mère ne disait pas « il est en retard » avant sept heures dix. Après sa retraite, il est sorti acheter le journal tous les matins. Comment faisait-elle ?

--- solution ---

Entre dix heures et onze heures. Elle avait mis une chaise dans le couloir, près de la porte. Elle y cousait. Après sa mort, mon grand-père a continué d'aller chercher le journal. Le premier matin, en rentrant, il a trouvé la chaise. Il s'est assis dessus. Il a regardé la porte un moment. Il n'avait jamais su qu'on y entendait l'ascenseur.
:::

## Récapitulatif {#S7}

:::resume
Une prévision utile dit jusqu'où la réalité peut aller, et combien de fois. Range les erreurs passées pour en tirer une fourchette. Un quantile à 90 % suffit neuf fois sur dix. Vise la part $\frac{m}{m+s}$, où $m$ est le coût d'un manque et $s$ celui d'un reste. Compte ensuite les dépassements, et regarde quand ils tombent.
:::

:::references
- [kolassa-m5-2022] couvre : les petits nombres de ventes et les quantiles.
- [schweitzer-cachon-2000] couvre : l'expérience où les joueurs restent trop près de la moyenne.
- [hyndman-prevision] couvre : les fourchettes de prévision et leur évaluation.
:::
