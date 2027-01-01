## Une assurance, pas un gaspillage {#S1}

:::presentation
Une protection coûte tous les ans, et ne sert presque jamais. C'est pour cela qu'on la supprime, souvent un an trop tôt. Ce chapitre apprend à chiffrer un stock, une seconde source et de la souplesse, à choisir selon la durée de l'arrêt, et à calculer à partir de quand une protection se paie, sans inventer de probabilité. Les prix sont fictifs.
:::

:::objectifs
- Reconnaître trois protections, et ce que chacune couvre.
- Calculer le prix annuel d'un stock et d'une seconde source.
- Choisir selon la durée de l'arrêt.
- Calculer le seuil à partir duquel une protection se rembourse.
:::

## Trois façons de se protéger {#S2}

:::definition id=def-protections titre="Stock, seconde source, souplesse"
Un **stock de protection** couvre les premiers jours d'un arrêt. Une **seconde source** est un autre fournisseur, déjà capable de livrer la pièce. La **souplesse** permet de changer de pièce, de machine ou de route sans rien avoir acheté d'avance.
:::

:::exemple titre="Le prix d'un jour couvert"
Un atelier utilise 250 pièces par jour, à 24 €. Garder un stock coûte 20 % de sa valeur par an. Que coûte chaque jour de protection, par an ?

--- solution ---

Un jour de pièces vaut $250 \times 24 = 6\,000$ €. Le garder coûte $6\,000 \times 0{,}20 = 1\,200$ € par an. Pour douze jours, 14 400 €. Ce prix par jour permet de comparer toutes les durées.
:::

:::attention
Une protection rangée au même endroit que le danger ne protège pas. Et une réserve de pièces ne sert à rien si c'est ta propre usine qui s'arrête : là, il faut des produits finis, ailleurs.
:::

:::point id=P1 type=nombre unite="€" reponse="14400"
Tu utilises 400 pièces par jour, à 15 €. Tu gardes 12 jours de stock, qui coûte 20 % de sa valeur par an. Combien coûte-t-il par an ?
:::

## Ce que coûte une seconde source {#S3}

:::definition id=def-source titre="Le prix d'une seconde source"
Le **surcoût** de ses pièces, plus son **suivi** (essais, contrôles, visites), plus la **remise perdue** chez le premier fournisseur, qui vend moins.
:::

:::exemple titre="Combien lui confier ?"
Un second fournisseur reçoit 10 % des commandes. En un mois, il peut quadrupler. Le premier s'arrête. Que couvre-t-il un mois plus tard ? Et s'il avait reçu 25 % ?

--- solution ---

Avec 10 %, il couvre $4 \times 10 = 40\,\%$ du besoin. Avec 25 %, il le couvre en entier. La part qu'on lui donne en temps calme décide de ce qu'il peut faire en temps de crise. Elle se choisit donc avec son temps de montée, et non au hasard.
:::

:::attention
Un fournisseur de secours à qui l'on ne commande rien oublie la pièce, et sert d'abord ses clients réguliers.
:::

:::point id=P2 type=nombre unite="€" reponse="30000"
Tu achètes 50 000 pièces par an. 30 % viennent d'un second fournisseur, à 2 € de plus chacune. Combien ce surcoût fait-il par an ?
:::

## Choisir selon la durée {#S4}

:::propriete id=prop-croisement titre="La durée où les deux se valent"
Un jour de stock coûte $k$ euros par an, et une seconde source coûte $f$ euros par an. Pour couvrir un arrêt de $j$ jours, le stock est le moins cher si $j < \frac{f}{k}$, et la seconde source si $j > \frac{f}{k}$.
:::

:::demonstration de=prop-croisement
Le stock coûte $k \times j$ : il grandit avec la durée. La seconde source coûte $f$, quelle que soit la durée. Comme $k$ est positif, $k \times j < f$ équivaut à $j < \frac{f}{k}$. Les deux prix sont égaux quand $j = \frac{f}{k}$. On suppose ici que la seconde source livre dès le premier jour. Sinon, il faut un peu de stock pour tenir jusqu'à elle.
:::

:::python
```python
k, f = 1200, 48000
for j in (10, 30, 50, 90):
    stock = k * j
    if stock < f:
        mieux = 'stock'
    else:
        mieux = 'source'
    print(j, stock, mieux)
```
```sortie
10 12000 stock
30 36000 stock
50 60000 source
90 108000 source
```
:::

:::exemple titre="Ce que dit la recherche"
Brian Tomlin a étudié ce choix en 2006. Deux fournisseurs sont en service la même part du temps. L'un s'arrête souvent, peu de temps. L'autre s'arrête rarement, très longtemps. Contre lequel un stock protège-t-il le mieux ?

--- solution ---

Contre le premier. Un petit stock couvre chaque petit arrêt, puis se remplit. Contre le second, il faudrait un stock énorme, gardé pendant des années. Son article conclut que, lorsque les arrêts deviennent plus rares et plus longs, une autre source devient préférable au stock.
:::

:::point id=P3 type=nombre unite="jours" reponse="30"
Un jour de stock coûte 1 500 € par an. Une seconde source coûte 45 000 € par an. À partir de combien de jours d'arrêt est-elle la moins chère ?
:::

## À partir de quand cela se paie {#S5}

:::definition id=def-seuil titre="Le seuil d'une protection"
La fréquence d'accident à partir de laquelle la protection se rembourse. Si elle coûte $c$ par an et évite une perte $L$, le seuil est une fois tous les $\frac{L}{c}$ ans, soit une probabilité de $\frac{c}{L}$ par an.
:::

:::methode titre="Décider sans deviner"
1. Calculer la perte que la protection évite.
2. La diviser par son prix annuel : on obtient un nombre d'années.
3. Demander à ceux qui connaissent le fournisseur : plus souvent que cela, ou moins ?
4. Écrire la réponse, et la raison.
5. Essayer la protection une fois par an.
:::

:::exemple titre="Huit pour cent, ou huit pour mille"
Une protection coûte 20 000 € par an et évite 250 000 €. Une autre coûte 2 000 € et évite 250 000 €. Que faut-il croire, pour les prendre ?

--- solution ---

La première demande plus d'un accident tous les 12,5 ans : 8 % par an. Il faut une bonne raison de s'inquiéter. La seconde demande plus d'un accident tous les 125 ans. Presque tout le monde la prendra, même les optimistes.
:::

:::attention
Ce calcul compte de l'argent. Il ne compte ni une vie, ni une réputation. Quand l'arrêt met des gens en danger, on ne se contente pas d'un seuil.
:::

:::point id=P4 type=nombre unite="ans" reponse="20"
Une protection coûte 30 000 € par an et évite une perte de 600 000 €. Un seul arrêt évité paie combien d'années de protection ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La lampe du placard"
Chaque 1er novembre, mon grand-père changeait les piles de la lampe du placard. Elle n'avait jamais servi. On riait. Il jetait des piles presque neuves, il en mettait d'autres, il l'allumait une seconde, et il disait : « Voilà. » À quoi a-t-elle servi, en trente ans ?

--- solution ---

À une nuit. La tempête avait coupé le courant, et la route. Ma sœur avait décidé d'arriver trois semaines trop tôt. Elle est née dans la cuisine. C'est lui qui tenait la lampe. Il tremblait tellement que la lumière courait partout sur le plafond. Ma mère dit qu'on aurait cru des étoiles. Depuis, le 1er novembre, c'est ma sœur qui change les piles. Elle l'allume une seconde. Elle dit : « Voilà. »
:::

## Récapitulatif {#S7}

:::resume
Un stock couvre le début d'un arrêt, une seconde source couvre la suite, la souplesse évite d'avoir à choisir. Chiffre leur prix par an. Plus l'arrêt est long, plus la seconde source gagne. Divise la perte évitée par ce prix : tu sais à partir de quelle fréquence la protection se rembourse. Puis essaie-la.
:::

:::references
- [tomlin-2006] couvre : stock ou autre source, selon la fréquence et la durée des arrêts.
- [simchi-levi-hbr-2014] couvre : partir de la perte plutôt que de la probabilité.
- [toyota-puces-2021] couvre : un constructeur qui a fait garder des mois de puces.
- [mit-scm-catalogue] couvre : les cours de risque et de chaîne logistique du MIT.
:::
