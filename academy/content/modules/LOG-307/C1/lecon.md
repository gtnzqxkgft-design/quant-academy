## Encaisser avant de payer {#S1}

:::presentation
Une entreprise peut gagner de l'argent et ne pas pouvoir payer ses salaires. Ce chapitre mesure le temps que l'argent passe dehors, le lit dans les comptes, calcule ce que vaut un jour, et montre comment certaines entreprises sont payées avant de payer. Les données sont fictives, sauf celles qui portent une date.
:::

:::objectifs
- Calculer un cycle de trésorerie.
- Passer des euros d'un bilan à des jours.
- Calculer l'argent libéré par un jour de moins.
- Voir comment un cycle devient négatif, et le danger quand l'activité baisse.
:::

## Le cycle de trésorerie {#S2}

:::definition id=def-cycle titre="Le cycle de trésorerie"
C'est le nombre de jours entre le moment où l'on paie son fournisseur et celui où le client paie : jours de stock, plus jours de clients, moins jours de fournisseurs. On le note $S + C - F$.
:::

:::propriete id=prop-besoin titre="L'argent à avancer"
Si l'on achète pour $a$ euros par jour, et que tout est compté au coût d'achat, un cycle de $S + C - F$ jours demande d'avancer $a \times (S + C - F)$ euros.
:::

:::demonstration de=prop-besoin
Prenons un jour ordinaire. Les achats faits depuis moins de $S + C$ jours n'ont pas encore été payés par les clients : ils valent $a \times (S + C)$. Parmi eux, ceux de moins de $F$ jours n'ont pas encore été payés au fournisseur : ils valent $a \times F$. Ce que l'on a réellement sorti est la différence, $a \times (S + C - F)$.
:::

:::exemple titre="Doubler les ventes"
Un atelier achète pour 1 000 € par jour, avec un cycle de 60 jours. Ses ventes doublent. Combien doit-il trouver ?

--- solution ---

Avant : 60 000 € avancés. Après : 120 000 €. Il faut trouver 60 000 € avant que les nouvelles ventes ne rapportent. C'est une bonne nouvelle qui se prépare avec sa banque, et non un jeudi soir.
:::

:::attention
Allonger le délai du fournisseur raccourcit ton cycle et allonge le sien. En France, entre entreprises, le délai est en général de 60 jours au plus après la facture. S'il ferme, tu perds plus que des jours.
:::

:::point id=P1 type=nombre unite="jours" reponse="25"
Une entreprise garde son stock 40 jours, ses clients paient en 30 jours, et elle paie ses fournisseurs en 45 jours. Quel est son cycle de trésorerie ?
:::

## Lire des jours dans les comptes {#S3}

:::definition id=def-jours titre="Des euros aux jours"
Jours de stock : stock divisé par le coût des marchandises consommées en un jour. Jours de fournisseurs : dettes fournisseurs divisées par les achats d'un jour. Jours de clients : ce que doivent les clients, divisé par les ventes d'un jour.
:::

:::methode titre="Trouver le cycle dans un rapport annuel"
1. Relever le stock, les créances clients et les dettes fournisseurs au bilan.
2. Relever les ventes et le coût des ventes au compte de résultat.
3. Diviser par 365 pour obtenir un jour de ventes et un jour de coût.
4. Calculer les trois nombres de jours, puis le cycle.
5. Comparer avec l'an dernier et avec des concurrents.
:::

:::exemple titre="Un bilan en trois divisions"
Ventes : 7 300 000 € par an. Coût des ventes : 5 475 000 €. Stock : 900 000 €. Clients : 800 000 €. Fournisseurs : 600 000 €. Quel est le cycle ?

--- solution ---

Un jour de ventes vaut 20 000 €, un jour de coût 15 000 €. Stock : 60 jours. Clients : 40 jours. Fournisseurs : 40 jours. Le cycle est de 60 jours.
:::

:::attention
Un bilan montre un seul jour, souvent choisi après la saison forte. Prends une moyenne de plusieurs dates quand tu le peux.
:::

:::point id=P2 type=nombre unite="jours" reponse="60"
Un stock vaut 300 000 €. L'entreprise consomme pour 1 825 000 € de marchandises par an. Combien de jours de stock a-t-elle, avec 365 jours dans l'année ?
:::

## Ce que vaut un jour {#S4}

:::definition id=def-jour-argent titre="Le prix d'un jour"
Retirer un jour de stock libère un jour de coût d'achat. Retirer un jour de clients libère un jour de ventes. L'argent revient une fois. Ensuite, on économise chaque année les intérêts, la place et les pertes.
:::

:::exemple titre="Une phrase pour le directeur financier"
Une entreprise consomme 12 000 € par jour et passe de 55 à 40 jours de stock. Sa dette lui coûte 6 % par an. Que lui dire ?

--- solution ---

« Nous libérons 180 000 € cette année, et nous économisons 10 800 € d'intérêts chaque année, sans compter la place. Nous surveillons les ruptures. » Trois nombres et une promesse. Il n'a pas besoin du plan de l'entrepôt.
:::

:::attention
Ne présente pas une somme qui revient une fois comme un gain annuel. Et un stock vidé le dernier jour de l'année se rachète en janvier, souvent plus cher.
:::

:::point id=P3 type=nombre unite="€" reponse="80000"
Une entreprise consomme 8 000 € de marchandises par jour. Elle réduit son stock de 10 jours. Combien d'argent libère-t-elle ?
:::

## Encaisser avant de payer {#S5}

:::definition id=def-negatif titre="Le cycle négatif"
Un cycle est négatif quand le délai des fournisseurs dépasse l'attente du stock et des clients. L'entreprise encaisse avant de payer. Dell est passé d'un cycle de 40 jours fin 1994 à moins 8 jours en 1998, en montant chaque ordinateur après la commande.
:::

:::python
```python
achats = 5000
cycle = -20
caisse = 30000

for mois in range(1, 7):
    if mois > 3:
        achats = achats * 0.9
    avance = -cycle * achats
    print(mois, round(achats),
          round(avance),
          round(caisse + avance))
```
```sortie
1 5000 100000 130000
2 5000 100000 130000
3 5000 100000 130000
4 4500 90000 120000
5 4050 81000 111000
6 3645 72900 102900
```
:::

:::exemple titre="L'argent qui rentre chez lui"
Dans ce programme, l'activité perd 10 % par mois à partir du quatrième. Combien d'argent est sorti en trois mois, et combien appartenait vraiment à l'entreprise ?

--- solution ---

Le compte passe de 130 000 à 102 900 € : 27 100 € sont sortis. L'entreprise ne possédait que 30 000 €, et elle les a encore. Le reste était une avance. Si elle avait dépensé 110 000 € dans un nouveau magasin, il lui manquerait de quoi payer.
:::

:::attention
Un cycle négatif aide une entreprise qui grandit, et il la fragilise quand elle rétrécit. L'argent des fournisseurs et des clients payés d'avance est une dette, même s'il est sur ton compte.
:::

:::point id=P4 type=nombre unite="€" reponse="30000"
Une boutique a un cycle de moins 20 jours et achète pour 5 000 € par jour. Son activité baisse de 30 %. Combien d'argent sort de son compte à cause de cette baisse ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les confitures de juillet"
Ma tante faisait quarante pots en juillet, et les donnait tous avant septembre. L'hiver, il ne lui en restait pas. « Tu devrais en garder pour toi. » Quel était son cycle ?

--- solution ---

En janvier, elle a glissé sur le verglas. Le lendemain, il y avait une soupe devant sa porte, puis un gâteau, puis le fils du boulanger avec une pelle. Elle a compté : quarante visites. Elle avait été payée avant d'avoir besoin de quoi que ce soit.
:::

## Récapitulatif {#S7}

:::resume
Le cycle de trésorerie ajoute les jours de stock et de clients, puis retire ceux des fournisseurs. Le stock se divise par le coût d'un jour, les clients par les ventes d'un jour. Retirer un jour libère un jour d'achats, une fois. Un cycle négatif avance de l'argent qu'il faudra rendre quand l'activité baisse.
:::

:::references
- [cfo-dell-1998] couvre : le cycle de Dell, de 40 jours à moins 8 jours.
- [cfo-dell-1997] couvre : les mesures données aux équipes de Dell.
- [bdf-delais-2023] couvre : les délais réels des fournisseurs et les retards des grandes entreprises.
- [bercy-delais-paiement] couvre : le délai maximal entre entreprises en France.
:::
