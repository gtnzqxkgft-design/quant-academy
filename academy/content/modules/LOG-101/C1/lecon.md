## Un mois de stock {#S1}

:::presentation
Fin septembre 1997, Apple a 437 millions de dollars de stock : environ un mois de ventes. Un an plus tard, il en reste 78, soit six jours. Ce chapitre montre comment on compte ces jours, ce qu'ils coûtent, et pourquoi le délai décide du stock.
:::

:::objectifs
- Passer d'un stock en euros à un stock en jours.
- Dire ce que coûte un jour de stock.
- Relier le délai et ce qui est en cours.
- Calculer l'argent libéré, et sa limite.
:::

## Le stock en jours {#S2}

:::definition id=def-jours titre="Stock en jours"
La valeur du stock, divisée par ce que coûtent les produits vendus en un jour. Le résultat répond à une question : si l'on n'achetait plus rien, combien de jours pourrait-on encore vendre ?
:::

:::point id=P1 type=nombre reponse="15" unite="jours"
Un atelier a 60 000 € de stock. Il vend chaque jour des produits qui lui ont coûté 4 000 €. Combien de jours de stock a-t-il ?
:::

Un stock vendu et remplacé 10 fois par an fait 36,5 jours. On passe de l'un à l'autre en divisant 365.

## Ce que coûte un stock {#S3}

:::definition id=def-cout titre="Coût du stock"
Trois coûts s'ajoutent : l'argent bloqué, la perte de valeur avec le temps, et la garde du produit (place, assurance, casse). On l'écrit souvent en pourcentage de la valeur du stock, par an.
:::

:::point id=P2 type=nombre reponse="40000" unite="€"
Un stock vaut 200 000 €. Le garder coûte 20 % de sa valeur par an. Combien coûte-t-il par an ?
:::

## Le délai fait le stock {#S4}

:::propriete id=prop-little titre="Loi de Little"
En moyenne, quand ce qui entre finit par sortir :

$$\text{en cours} = \text{débit} \times \text{délai}$$
:::

:::demonstration de=prop-little
Regarde un atelier pendant $T$ jours. Il y entre $d$ pièces par jour, donc $d \times T$ pièces. Chacune reste $W$ jours en moyenne. Compte les « jours de présence » : $d \times T \times W$. Compte-les autrement : chaque jour, il y a $L$ pièces en moyenne, donc $L \times T$ jours de présence. Les deux comptes sont le même nombre, donc $L = d \times W$. Aux deux bords de la période, quelques pièces comptent à moitié ; plus $T$ est grand, moins cela pèse.
:::

:::point id=P3 type=nombre reponse="300"
Il entre 50 commandes par jour. Chacune reste 6 jours dans l'entreprise. Combien de commandes sont en cours ?
:::

## L'argent libéré {#S5}

:::methode titre="Chiffrer une baisse de stock"
1. Calcule ce que coûte une journée de ventes.
2. Multiplie par le nombre de jours enlevés : c'est l'argent libéré, **une fois**.
3. Multiplie cet argent par le coût annuel du stock : c'est l'économie de **chaque année**.
4. Compare avec ce que coûterait une rupture.
:::

:::point id=P4 type=nombre reponse="20000" unite="€"
Une journée de ventes coûte 4 000 €. Le stock passe de 15 à 10 jours. Combien d'argent est libéré ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez-moi une chaîne logistique que vous admirez »"
Un fait, un calcul, une limite.

--- solution ---

« Apple, en 1998. En un an, le stock passe de 437 à 78 millions de dollars, d'environ trente jours à six. Cela libère 359 millions, une seule fois. Ensuite, l'entreprise vend des pièces achetées la semaine même, dans un marché où les prix baissent. Je n'en retiens pas le chiffre de six jours, mais l'ordre : le délai d'abord, le stock ensuite. La limite est connue : avec six jours, un fournisseur arrêté une semaine arrête les ventes. »
:::

## Récapitulatif {#S7}

:::resume
- Stock en jours : valeur du stock, divisée par le coût des ventes d'un jour.
- Trois coûts : argent bloqué, perte de valeur, garde.
- En cours = débit × délai.
- L'argent libéré arrive une fois ; l'économie revient chaque année.
- On réduit le délai, puis le stock.
:::

:::references
- [industryweek-apple-1999] couvre : le stock d'Apple, d'un mois à six jours, puis à deux jours dans les usines. En anglais.
- [cnn-apple-1998] couvre : 78 millions de dollars de stock, six jours, en octobre 1998. En anglais.
- [mit-15-762j] couvre : la planification d'une chaîne, pour aller plus loin. En anglais.
:::
