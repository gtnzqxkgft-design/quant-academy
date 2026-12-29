## Avoir raison trop tard {#S1}

:::presentation
Ce chapitre suit une petite baisse jusqu'à la chute d'un fonds. Trois épisodes réels servent de guide : 1998, août 2007 et mars 2020. Les nombres des exercices sont fictifs.
:::

:::objectifs
- Calculer les ventes qu'une perte impose à un fonds endetté.
- Dire si une spirale de ventes s'éteint ou s'emballe.
- Reconnaître une position partagée par trop de fonds.
- Tirer des règles de taille, de levier et de réserve.
:::

## Perdre, puis vendre {#S2}

:::definition id=def-spirale titre="Vente forcée"
Un fonds a des actifs $A$, des fonds propres $E$ et un levier $L = A \div E$. Il perd $p$. Pour retrouver le même levier, il doit vendre

$$(A - p) - L (E - p) = (L - 1) p$$
:::

:::point id=P1 type=nombre reponse="20"
Un fonds garde un levier de 6. Il perd 4 M€. Combien doit-il vendre, en M€ ?
:::

## La boucle {#S3}

:::definition id=def-facteur titre="Facteur de la spirale"
Vendre 1 M€ fait perdre $k$ M€ au reste du portefeuille. Une perte de 1 M€ en provoque donc une autre de $f = (L - 1) k$.

- Si $f < 1$, la perte totale vaut la première perte divisée par $1 - f$.
- Si $f \geq 1$, la spirale ne s'éteint pas seule.
:::

:::attention
Ce modèle est volontairement simple : l'impact y est constant et personne n'achète. Dans la réalité, des acheteurs reviennent quand le prix devient assez bas, s'ils ont de l'argent disponible.
:::

:::point id=P2 type=nombre reponse="10"
Première perte : 5 M€. Facteur de la spirale : 0,5. Perte totale, en M€ ?
:::

## Les mêmes titres que les autres {#S4}

:::exemple titre="Août 2007"
Pendant quelques jours, des fonds d'actions quantitatifs perdent beaucoup, sans grande nouvelle sur les entreprises. Que s'est-il passé ?

--- solution ---

Khandani et Lo proposent une explication : un ou plusieurs gros portefeuilles semblables auraient été fermés rapidement. Leurs ventes font perdre les fonds qui détiennent les mêmes titres, et certains réduisent à leur tour leurs positions. C'est une hypothèse appuyée sur des simulations, pas un aveu des vendeurs.
:::

:::point id=P3 type=nombre reponse="10"
Douze fonds détiennent chacun 5 M€ du même titre. Volume quotidien : 30 M€, dont le marché absorbe 20 %. Combien de jours pour que tous sortent ?
:::

## Ce que les crises ont appris {#S5}

:::exemple titre="1998 : LTCM"
Un fonds très endetté parie sur des écarts de prix qui doivent se refermer. Après une crise de dette en Russie, ils s'ouvrent au lieu de se fermer. Quelles leçons ?

--- solution ---

Des idées raisonnables, un levier très fort, et d'autres acteurs avec les mêmes positions. Le fonds n'a pas pu attendre. Un groupe de banques et de courtiers y a remis de l'argent, à l'initiative de la banque centrale américaine, qui n'a rien prêté elle-même.
:::

:::exemple titre="Mars 2020 : la course à l'argent liquide"
Pourquoi des actifs très sûrs ont-ils baissé en même temps que les autres ?

--- solution ---

Il fallait de l'argent tout de suite : appels de marge, retraits de clients, prudence. Beaucoup ont vendu ce qui se vendait le mieux, dont des obligations d'État. Les intermédiaires avaient du mal à tout absorber. Les banques centrales ont acheté massivement pour calmer le marché.
:::

:::methode titre="Cinq règles à garder"
1. Choisir une taille qui survit à bien pire que le passé.
2. Limiter le levier selon la baisse que l'on doit supporter.
3. Garder une réserve pour la perte **et** la hausse des garanties.
4. Surveiller qui détient les mêmes titres.
5. Négocier par temps calme la durée des prêts et les garanties.
:::

:::point id=P4 type=nombre reponse="5"
Une baisse de 20 % sur tous les actifs. Quel levier suffit pour effacer tous les fonds propres ?
:::

## Comme un quant {#S6}

Une même première perte de 1 M€, un même marché, quatre leviers :

```python
k = 0.05
for l in [3, 9, 15, 21]:
    q = (l - 1) * k
    p = 1
    t = 0
    for i in range(30):
        t += p
        p *= q
    print(l, round(t, 1))
```

Avec un levier de 3, la facture bouge à peine. Avec 15, elle triple. Avec 21, elle grandit tant que l'on ajoute des tours.

:::exemple titre="Tester un fonds en cinq lignes"
Fonds propres : 50 M€. Levier : 8. Réserve : 15 M€. Un scénario prévoit une baisse de 4 % et 10 M€ de garantie en plus. Tient-il ?

--- solution ---

Perte : $400 \times 0{,}04 = 16$ M€. Argent à trouver : $16 + 10 = 26$ M€, pour 15 de réserve. Il manque 11 M€. Pour garder un levier de 8, il faudrait aussi vendre $7 \times 16 = 112$ M€ de titres. Le fonds tient sur le papier, mais il devient un vendeur forcé.
:::

## Récapitulatif {#S7}

:::resume
- Ventes forcées : (levier − 1) × perte.
- Facteur sous 1 : la spirale s'éteint. Au-dessus : elle s'emballe.
- Le levier des voisins est aussi ton risque.
- Avoir raison ne suffit pas : il faut pouvoir attendre.
- Une réserve d'argent protège, et permet d'acheter.
:::

:::references
- [fed-ltcm-1998] couvre : la chute de LTCM et l'intervention des banques ; en anglais, extraits lus.
- [khandani-lo-2011] couvre : l'épisode d'août 2007 ; en anglais, article non ouvert.
- [fsb-mars-2020] couvre : la course à l'argent liquide de mars 2020 ; en anglais, extraits lus.
- [brunnermeier-pedersen-2009] couvre : les spirales entre financement et liquidité ; en anglais, article non ouvert.
- [python-tutoriel-fr] couvre : les boucles des programmes.
:::
