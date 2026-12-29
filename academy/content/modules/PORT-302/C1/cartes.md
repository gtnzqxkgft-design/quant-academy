## Un seul nombre pour le risque ? {#S1}

:::mission ref=K01 kp=PORT-302.C1:volatilite retour=S6 titre="Deux fonds jumeaux"
Même gain moyen, même volatilité.
--- apres ---
Un risque a une **fréquence** et une **gravité**. Un seul nombre a du mal à dire les deux.
:::

:::predire ref=K02 kp=PORT-302.C1:var titre="Compter les accidents"
Cent scénarios, trois résultats possibles.
--- apres ---
Compter les scénarios au-delà d'un seuil : la VaR est construite sur cette idée.
:::

## Ce que la volatilité cache {#S2}

:::exemple ref=K03/1 kp=PORT-302.C1:volatilite pourquoi_apres=2 titre="Une grosse perte, dix fois sur cent"
On perd 90 € dans 10 % des cas, et on gagne 10 € sinon.
--- etape but="La moyenne" ---
$0{,}9 \times 10 - 0{,}1 \times 90 = 0$.
--- etape but="La racine" ---
$\sqrt{0{,}1 \times 0{,}9} = 0{,}3$.
--- etape but="La volatilité" ---
$(10 + 90) \times 0{,}3 = 30$ €, comme un pari à pile ou face de 30 €.
:::

:::piege ref=K05 kp=PORT-302.C1:volatilite confiance=oui titre="Trois belles surprises"
La volatilité vient de doubler.
--- apres ---
Pour parler de **pertes**, il faut une mesure qui ne regarde que ce côté-là.
:::

:::classer ref=K04 kp=PORT-302.C1:volatilite titre="Suffisante, ou trompeuse ?"
Imagine la forme des gains.
:::

:::recap refs=P1,K06/1 kp=PORT-302.C1:volatilite titre="L'écart habituel"
:::

## La VaR {#S3}

:::carte ref=K30 kp=PORT-302.C1:var lire=def-var titre="Une phrase incomplète"
Un montant tout seul.
:::

:::predire ref=K07/1 kp=PORT-302.C1:var titre="Le seuil dépassé cinq fois"
Les pertes sont rangées, la pire d'abord.
--- apres ---
La **VaR** à 95 % est la plus petite perte que l'on dépasse dans au plus 5 % des cas.
:::

:::piege ref=K08 kp=PORT-302.C1:var confiance=oui titre="La phrase du directeur"
Elle rassure tout le monde.
--- apres ---
Dis toujours « dépassée un jour sur vingt », plutôt que « perte maximale ».
:::

:::estompe ref=K09 kp=PORT-302.C1:var montrer=0 titre="Du pourcentage à la VaR"
**L'idée** : traduire la volatilité en euros, puis la multiplier.
--- etape but="En euros" ---
La volatilité, fois la valeur du portefeuille.
--- etape but="À 95 %" ---
1,645 fois ce montant.
--- etape but="À 99 %" ---
2,326 fois ce montant.
:::

:::manipuler ref=K10 kp=PORT-302.C1:var modele=fonction famille=affine m=1.645 p=0 x=0 x_min=0 x_max=10 x_pas=0.5 y_min=0 y_max=18 niveau=9.87 nom_x="volatilité (k€)" nom_y="VaR à 95 % (k€)" sans=racines masquer=antecedent titre="Jusqu'où peux-tu aller ?"
La droite donne la VaR pour chaque volatilité.
:::

:::classer ref=K13 kp=PORT-302.C1:var titre="Trois boutons"
Monte, baisse, ou ne change pas.
:::

:::recap refs=P2,K11/1 kp=PORT-302.C1:var titre="Lire et calculer"
:::

## La perte moyenne au-delà {#S4}

:::predire ref=K14/1 kp=PORT-302.C1:es figure=zone titre="De l'autre côté du seuil"
Tu es dans la zone foncée.
--- apres ---
C'est la **perte moyenne au-delà** de la VaR, ou ES, de l'anglais *expected shortfall*.
:::

:::exemple ref=K15/1 kp=PORT-302.C1:es pourquoi_apres=1 titre="Une moyenne avec des poids"
Dans les 5 % pires cas, 1 % perdent 100 € et 4 % perdent 20 €.
--- etape but="Le total, avec les poids" ---
$1 \times 100 + 4 \times 20 = 180$.
--- etape but="La moyenne sur 5 %" ---
$180 \div 5 = 36$ €.
:::

:::piege ref=K17 kp=PORT-302.C1:es confiance=oui titre="Cent fois pire"
Un seul scénario change, le tout dernier.
--- apres ---
La VaR demande « combien de scénarios ? ». L'ES demande aussi « de combien ? ».
:::

:::carte ref=K16 kp=PORT-302.C1:es lire=prop-normale titre="Pour une cloche"
Un autre multiplicateur, la même volatilité.
:::

:::predire ref=K18 kp=PORT-302.C1:es titre="Changer de mesure sans changer le montant"
Quatre multiplicateurs à comparer.
--- apres ---
Le Comité de Bâle, qui fixe les règles des banques, a remplacé la VaR à 99 % par l'ES à 97,5 %.
:::

:::carte ref=K19 kp=PORT-302.C1:es titre="Le prix de l'ES"
Cinq cents scénarios, un niveau de 99 %.
:::

:::recap refs=P3,K15/2 kp=PORT-302.C1:es titre="Dans la zone"
:::

## Une mesure cohérente {#S5}

:::estompe ref=K20 kp=PORT-302.C1:coherence montrer=0 titre="Deux prêts sans risque ?"
**L'idée** : comparer le risque de chaque prêt à celui des deux.
--- etape but="Un prêt" ---
La perte est-elle plus fréquente que 5 % ?
--- etape but="Au moins un défaut" ---
Un, moins la probabilité de n'en avoir aucun.
--- etape but="Les deux prêts" ---
Comparer cette probabilité à 5 %.
:::

:::classer ref=K22 kp=PORT-302.C1:coherence titre="Trois règles de bon sens"
Une bonne mesure devrait les suivre toutes.
:::

:::carte ref=K24 kp=PORT-302.C1:coherence lire=def-coherente titre="De l'argent sûr"
Un dépôt, dans le fonds cette fois.
:::

:::piege ref=K23 kp=PORT-302.C1:coherence confiance=oui titre="Un plus un"
Le directeur additionne.
--- apres ---
La VaR n'est pas sous-additive. L'ES l'est, et c'est une raison de la préférer.
:::

:::recap refs=P4,K21/1 kp=PORT-302.C1:coherence titre="Un prêt, deux mesures"
:::

## Comme un quant {#S6}

:::carte ref=K12 kp=PORT-302.C1:var titre="Lire une VaR"
Cinq gestes.
:::

:::carte ref=K28 kp=PORT-302.C1:var titre="La limite contournée"
Un gérant malin, une règle mal choisie.
:::

:::carte ref=K26 kp=PORT-302.C1:es titre="Un contre six"
Deux nombres dans un rapport.
:::

:::carte ref=K25/1 kp=PORT-302.C1:coherence titre="Quand tout est en cloche"
Le mélange, sans mauvaise surprise.
:::

:::carte ref=K29/1 kp=PORT-302.C1:coherence titre="Les deux prêts, avec l'ES"
La mesure tient-elle sa promesse ?
:::

:::recap refs=K27/1,K03/2 kp=PORT-302.C1:es titre="D'une mesure à l'autre"
:::
