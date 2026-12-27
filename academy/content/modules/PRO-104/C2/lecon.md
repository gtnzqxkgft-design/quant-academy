## « Seulement si… » {#S1}

:::presentation
Deux clients doivent de l'argent à l'entreprise où tu travailles. L'un doit 145 000 €, l'autre 112 000 €. Les deux veulent être livrés à crédit, et tu ne peux en accepter qu'un. Le tableur contient toutes les factures : encore faut-il lui poser la bonne question. Ce chapitre apprend à additionner sous conditions, à copier une formule sans la casser, à poser des seuils de dates, et à construire le tableau que regarde toute personne qui prête de l'argent : qui doit combien, depuis quand.
:::

:::objectifs
- Additionner ou compter les lignes qui remplissent une ou plusieurs conditions.
- Prévoir ce que devient une formule copiée, avec ou sans dollar.
- Poser des seuils sans oublier une ligne ni la compter deux fois.
- Construire un taux juste à partir de deux comptages.
- Lire et construire une balance âgée, et vérifier son total.
:::

La lecture et les questions se font sur téléphone. Deux cartes de la quatrième partie demandent un ordinateur et un tableur. Cadrelune (exemple fictif) est un grossiste en pièces et outillage de vélo ; ses clients, ses transporteurs et tous les montants sont inventés.

:::definition id=def-condition titre="Additionner sous condition"
`SOMME.SI.ENS` (en anglais `SUMIFS`) garde les lignes qui remplissent **toutes** les conditions, puis additionne une colonne. Elle répond à trois questions, dans cet ordre : **quoi additionner ; où regarder ; quoi chercher**. `NB.SI.ENS` (`COUNTIFS`) répond aux deux dernières seulement : elle **compte** les lignes.
:::

Avec les clients en colonne A et les montants en colonne B, `=SOMME.SI.ENS(B2:B500; A2:A500; "C04")` donne tout ce qui a été facturé au client C04. En anglais, la même formule s'écrit `=SUMIFS(B2:B500,A2:A500,"C04")` : le nom change, et les virgules remplacent les points-virgules. Un texte cherché se met entre guillemets. Les plages doivent avoir la même longueur, sinon le tableur affiche `#VALEUR!` (`#VALUE!`).

Deux conditions dans une même formule veulent dire « l'une **et** l'autre ». Pour « l'une **ou** l'autre », on additionne deux formules, à condition qu'aucune ligne ne puisse remplir les deux.

:::exemple titre="Les réparations terminées de l'atelier"
Un garage a une ligne par réparation : l'atelier en colonne A, « terminée » (oui ou non) en colonne B, les heures en colonne C. Combien d'heures l'atelier « Freins » a-t-il terminées ?

--- solution ---

1. **Quoi additionner ?** Les heures : `C2:C80`.
2. **Où regarder, quoi chercher ?** L'atelier dans `A2:A80`, égal à « Freins » ; l'état dans `B2:B80`, égal à « oui ».
3. La formule s'écrit : `=SOMME.SI.ENS(C2:C80; A2:A80; "Freins"; B2:B80; "oui")`.
4. **Contrôle.** La même formule avec « non » donne les heures restantes. Les deux ensemble doivent redonner toutes les heures de l'atelier.
:::

Un **taux** est toujours fait de deux comptages : le nombre de cas, sur le nombre de lignes qui auraient pu en être un. Neuf refus sur 90 pièces et neuf refus sur 150 pièces sont le même nombre de refus, mais pas le même travail : 10 % contre 6 %.

:::point id=P1 type=nombre reponse="470" unite="€"
Quatre lignes : C09, 410 € ; C15, 430 € ; C09, 60 € ; C20, 95 €. Que rend `=SOMME.SI.ENS(B2:B5; A2:A5; "C09")` ?
:::

## Une formule que l'on copie {#S2}

:::definition id=def-dollar titre="Référence figée"
Une formule copiée déplace ses références du même nombre de lignes et de colonnes qu'elle. Un **dollar** fige ce qui se trouve juste après lui : `$A5` garde la colonne A, `A$5` garde la ligne 5, `$A$5` garde la case.
:::

La question à se poser avant d'écrire : *qu'est-ce qui change d'une ligne à l'autre, et qu'est-ce qui ne change pas ?* Ce qui change n'a pas de dollar. Ce qui ne change pas, comme un taux, une date du jour ou un total, en a deux. La touche F4, dans la plupart des tableurs, les ajoute.

:::exemple titre="La commission d'un représentant"
Les ventes sont en B2:B40. Le taux de commission, 4 %, est écrit une fois, en F1. Quelle formule écrire en C2 pour pouvoir la copier jusqu'en C40 ?

--- solution ---

1. La vente change à chaque ligne : `B2`, sans dollar.
2. Le taux ne change pas : `$F$1`.
3. On écrit `=B2*$F$1`. En C40, elle devient `=B40*$F$1`.
4. **Contrôle.** On clique sur la dernière case copiée, pas sur la première. Sans dollar, C40 multiplierait B40 par F39, une case vide, et afficherait zéro.
:::

Une plage peut glisser aussi, et c'est plus discret. `=SOMME.SI.ENS(C2:C9; …)` devient `C3:C10` une ligne plus bas : la première vente sort de la fenêtre, le total baisse un peu, et rien ne le signale.

:::point id=P2 type=nombre reponse="86" unite="€"
La case B1 contient 4 %. En D2, on écrit `=C2*$B$1`, puis on copie jusqu'en D6. C2 contient 900 €, C6 contient 2 150 € et B5 est vide. Combien d'euros affiche D6 ?
:::

## Des seuils et des dates {#S3}

:::definition id=def-seuil titre="Seuil dans une condition"
Une condition peut comparer : `"<=30"` garde les valeurs d'au plus 30, `">30"` celles de plus de 30, `"<>C09"` tout sauf C09. Quand le seuil est écrit dans une case, on colle le signe et la case avec `&` : `"<="&$F$1`.
:::

Pour ranger des valeurs en **tranches**, chaque borne doit appartenir à une tranche et à une seule. « Au plus 30 », puis « plus de 30 et au plus 60 », puis « plus de 60 » : tout y passe, rien n'est compté deux fois. Avec « au moins 30 » dans la deuxième tranche, une valeur de 30 serait comptée deux fois ; avec « moins de 30 » dans la première et « plus de 30 » dans la deuxième, elle disparaîtrait.

Un retard se compte depuis l'**échéance**, la date limite de paiement, et non depuis la date de la facture. Une facture à payer le 31 décembre n'est pas en retard ce jour-là. Avec la date du jour en F1 et l'échéance en D2, `=MAX(0; $F$1-D2)` donne les jours de retard, et zéro si l'échéance est à venir.

:::finance faits="delai_paiement_defaut_jours,delai_paiement_max_jours"
En France, entre entreprises, le délai est de 30 jours si le contrat ne dit rien. Un contrat peut aller jusqu'à 60 jours après la date de facture, ou 45 jours fin de mois. Des règles particulières existent pour certains secteurs. Règle lue sur le site officiel le 23 décembre 2026.
:::

:::point id=P3 type=nombre reponse="41" unite="jours"
Une facture était à payer le 20 novembre 2025. Le 31 décembre 2025, elle ne l'est toujours pas. De combien de jours est-elle en retard ?
:::

## La balance âgée {#S4}

:::definition id=def-balance titre="Reste dû et balance âgée"
Le **reste dû** d'une facture est son montant moins ce qui est déjà payé. Une **balance âgée** range le reste dû de chaque client par tranches de retard : pas encore dû, 1 à 30 jours, 31 à 60, 61 à 90, plus de 90.
:::

Elle se construit en trois gestes : une colonne « reste dû », une colonne « jours de retard », puis une formule à trois conditions par case : le client, la borne basse, la borne haute. Un **avoir**, somme que l'on doit au client après un retour de marchandise, compte en négatif.

:::propriete id=prop-tranches titre="Les tranches redonnent le total"
Si chaque ligne appartient à une tranche et à une seule, alors la somme des tranches est égale au total de la colonne.
:::

:::demonstration de=prop-tranches
Rangeons les montants $x_1, x_2, \ldots, x_n$ par tranche. Comme chaque montant est dans une tranche et une seule, il apparaît une fois, et une fois seulement, quand on additionne toutes les tranches. On obtient donc $x_1 + x_2 + \cdots + x_n$, dans un autre ordre. Si l'écart est positif, un montant a été compté deux fois ; s'il est négatif, un montant a été oublié. Avec un avoir, dont le montant est négatif, c'est l'inverse.
:::

Ce contrôle voit les oublis et les doubles. Il ne voit pas une ligne rangée dans la mauvaise tranche : si le retard est compté depuis la date de facture, tout est trop vieux et le total reste juste. On ajoute donc un second contrôle : refaire à la main deux ou trois factures.

:::exemple titre="Une toute petite balance"
Nous sommes le 31 décembre. Trois factures : 5 000 €, dont 2 000 € payés, à régler le 1er décembre ; 1 200 € à régler le 15 octobre ; 900 € à régler le 20 janvier. Quelle est la balance âgée ?

--- solution ---

1. **Reste dû** : 3 000 €, 1 200 €, 900 €.
2. **Retard** : 30 jours ; $16 + 30 + 31 = 77$ jours ; aucun.
3. **Tranches** : pas encore dû, 900 € ; de 1 à 30 jours, 3 000 € ; de 61 à 90 jours, 1 200 €.
4. **Contrôle** : $900 + 3\,000 + 1\,200 = 5\,100$ €, et $3\,000 + 1\,200 + 900 = 5\,100$ €.
:::

La même balance s'écrit en Python ; chaque facture passe une seule fois dans le tri.

:::python
```python
factures = [(3000, 30), (1200, 77), (900, 0)]
tranches = {'pas en retard': 0, '1 à 30': 0, '31 à 60': 0, 'plus de 60': 0}
for reste, retard in factures:
    if retard <= 0:
        nom = 'pas en retard'
    elif retard <= 30:
        nom = '1 à 30'
    elif retard <= 60:
        nom = '31 à 60'
    else:
        nom = 'plus de 60'
    tranches[nom] = tranches[nom] + reste

print(tranches)
print(sum(tranches.values()) == sum(reste for reste, retard in factures))
```

```sortie
{'pas en retard': 900, '1 à 30': 3000, '31 à 60': 0, 'plus de 60': 1200}
True
```
:::

La même prudence vaut pour les livraisons. Un colis encore en route n'est ni à l'heure, ni en retard : on ne le juge pas encore. Et le transporteur qui a le plus de retards n'est pas forcément le pire : tout dépend du nombre de livraisons qu'on lui confie.

:::attention
Une formule ou un tableau fournis par une intelligence artificielle se contrôlent toujours de la même façon : la plage va-t-elle jusqu'à la dernière ligne ? Les tranches redonnent-elles le total ? Deux lignes refaites à la main donnent-elles la même chose ?
:::

:::point id=P4 type=nombre reponse="10600" unite="€"
Nous sommes le 31 décembre. Un client a trois factures : 8 400 €, dont 3 000 € déjà payés, à régler le 10 novembre ; 5 200 € à régler le 2 décembre ; 6 100 € à régler le 15 janvier. Combien d'euros sont en retard ?
:::

## Comme en entretien {#S5}

On te montrera un tableau qui a l'air juste. On regardera si tu cherches où il peut être faux.

:::exemple titre="Deux entrepôts, un seul taux"
Un grand entrepôt fait 900 livraisons, dont 10 % en retard ; un petit en fait 100, dont 30 % en retard. Quel est le taux de l'ensemble ?

--- solution ---

1. **Comment y penser.** On additionne des retards, jamais des taux : $90 + 30 = 120$ retards sur $1\,000$ livraisons.
2. Le taux de l'ensemble est de $12$ %. La moyenne des deux taux, $20$ %, ferait comme si les deux entrepôts pesaient autant.
3. **À voix haute.** « Je repasse aux nombres, puis je divise une seule fois. Le résultat est proche du taux du plus gros entrepôt, ce qui est normal. »
:::

:::resume
- `SOMME.SI.ENS` : quoi additionner, où regarder, quoi chercher. `NB.SI.ENS` compte. Plusieurs conditions veulent dire « toutes à la fois ».
- Un taux est fait de deux comptages. On n'additionne pas des taux et on n'en fait pas la moyenne sans regarder les effectifs.
- Un dollar fige ce qui le suit. On vérifie la dernière case copiée, pas la première.
- Des tranches sans trou ni doublon : chaque borne appartient à une seule tranche.
- Un retard se compte depuis l'échéance, sur le reste dû.
- La somme des tranches redonne le total. Ce contrôle voit les oublis et les doubles, pas les lignes mal classées.
:::

:::references
- [service-public-delais-paiement] couvre : le délai de paiement entre entreprises quand le contrat ne dit rien, le maximum prévu par contrat et les exceptions.
- [icaew-modelling] couvre : placer une valeur de départ dans une seule case, écrire la même formule sur toute une ligne et ajouter des contrôles ; en anglais.
:::
