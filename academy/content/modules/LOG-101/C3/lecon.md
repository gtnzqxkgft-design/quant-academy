## Des pâtes et des manteaux {#S1}

:::presentation
Une chaîne économe remplit ses camions et ses machines. Une chaîne rapide garde de la place libre pour réagir. Ce chapitre apprend à choisir, produit par produit, à partir de deux nombres : la marge et l'erreur de prévision. Produits et montants sont des exemples fictifs.
:::

:::objectifs
- Mesurer ce que coûte un produit absent.
- Mesurer une erreur de prévision.
- Choisir entre une chaîne économe et une chaîne rapide.
- Donner un prix à la capacité gardée libre.
:::

## Ce que coûte un manque {#S2}

:::definition id=def-manque titre="Le coût d'un manque"
Au minimum, la marge de la vente perdue : prix de vente moins coût. Parfois le reste du panier, et parfois le client.
:::

:::point id=P1 type=nombre reponse="600" unite="€"
Un produit se vend 100 € et coûte 40 €. Dix clients repartent sans lui. Combien as-tu perdu ?
:::

## Peut-on prévoir ? {#S3}

:::definition id=def-erreur titre="Erreur de prévision"
L'écart entre la prévision $P$ et la vente réelle $V$, en part de la vente réelle :

$$\frac{|P - V|}{V}$$
:::

:::propriete id=prop-total titre="Le total se prévoit mieux que le détail"
L'écart sur le total n'est jamais plus grand que la somme des écarts de chaque version.
:::

:::demonstration de=prop-total
Pour deux versions, notons $a$ et $b$ les écarts, positifs ou négatifs. L'écart du total est $a + b$. Si les deux ont le même signe, $|a + b| = |a| + |b|$. Sinon, ils se compensent en partie et $|a + b|$ est plus petit. On ajoute ensuite les versions une par une : l'inégalité reste vraie à chaque fois.
:::

:::point id=P2 type=nombre reponse="25" unite="%"
Tu avais prévu 1 000 ventes. Il y en a eu 800. Quelle est l'erreur, en pourcentage des ventes réelles ?
:::

## La bonne chaîne {#S4}

:::propriete id=prop-accord titre="Quel produit, quelle chaîne"
- Petite marge et petite erreur de prévision : chaîne **économe**.
- Grosse marge et grosse erreur de prévision : chaîne **rapide**.
- Entre les deux : on calcule le coût total des deux chaînes.
:::

:::point id=P3 type=nombre reponse="20" unite="€"
Chaîne économe : 40 € pour produire et livrer, 30 € de manques et d'invendus. Chaîne rapide : 46 €, puis 4 €. De combien la rapide est-elle moins chère ?
:::

## Payer la vitesse {#S5}

:::methode titre="Donner un prix à la vitesse"
1. Calcule ce que coûte la capacité libre, par an.
2. Compte les ventes sauvées et les invendus évités.
3. Donne un prix à chacun.
4. Compare. Recommence quand les ventes deviennent plus régulières.
:::

:::point id=P4 type=nombre reponse="30000" unite="€"
Garder des machines libres coûte 60 000 € par an et évite 90 000 € de pertes. Combien gagne-t-on par an ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quelle chaîne pour une marque de mode ? »"
Trier les produits, choisir, dire la limite.

--- solution ---

« Je ne choisirais pas une seule chaîne. Les basiques, comme un tee-shirt blanc, se prévoient : chaîne économe, bateau, usine pleine. Les nouveautés se découvrent en magasin : petite première série, usine proche avec de la place libre, relance après dix jours de ventes. Je comparerais le coût total des deux, invendus et manques compris. Ma limite : il faut connaître les ventes perdues, et presque aucun magasin ne les compte. »
:::

## Récapitulatif {#S7}

:::resume
- Un manque coûte au moins la marge.
- L'erreur de prévision se mesure sur les ventes réelles.
- Le total se prévoit mieux que le détail.
- Régulier et peu de marge : économe. Imprévisible et forte marge : rapide.
- La place libre est une assurance : on compare son prix aux pertes évitées.
:::

:::references
- [mit-esd-273j] couvre : chaînes efficaces et chaînes réactives, pour aller plus loin. En anglais.
- [mit-15-762j] couvre : des cas d'entreprises sur le choix d'une chaîne. En anglais.
:::
