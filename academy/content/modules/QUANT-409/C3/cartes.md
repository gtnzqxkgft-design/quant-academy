## La plus calme, toute seule ? {#S1}

:::mission ref=K01 kp=QUANT-409.C3:minimum retour=S3 figure=deux titre="La plus calme, toute seule ?"
Deux actions, un seul but : dormir la nuit.
--- apres ---
Ajouter **un peu** d'une action plus agitée peut rendre l'ensemble plus calme.
:::

:::predire ref=K02 kp=QUANT-409.C3:mesurer titre="Moitié-moitié"
Tombent-elles toujours le même jour ?
--- apres ---
Dans une variance, les **poids sont au carré**. C'est là que se cache la magie.
:::

## Le risque de l'ensemble {#S2}

:::estompe ref=K03 kp=QUANT-409.C3:mesurer montrer=0 titre="Qui secoue le plus ?"
**L'idée** : poids au carré, fois variance.
--- etape but="La plus calme" ---
0,36 fois 100.
--- etape but="La plus agitée" ---
0,16 fois 400.
--- etape but="L'ensemble" ---
Additionne, puis prends la racine.
:::

:::carte ref=K04 kp=QUANT-409.C3:mesurer titre="Brique 1 : la volatilité"
Trois symboles suffisent.
:::

:::exemple ref=K05/3 kp=QUANT-409.C3:mesurer pourquoi_apres=1 titre="Une covariance"
Volatilités de 12 % et 20 %, corrélation −0,5.
--- etape but="Le produit" ---
$12 \times 20 = 240$.
--- etape but="Le lien" ---
$240 \times (-0{,}5) = -120$ : l'une monte quand l'autre baisse.
:::

:::piege ref=K06 kp=QUANT-409.C3:mesurer confiance=oui titre="Deux années calmes"
Que deviennent les liens un jour de panique ?
--- apres ---
Peut-on compter sur une corrélation ? Jamais tout à fait : elle change au pire moment.
:::

:::recap refs=P1,K05/1 kp=QUANT-409.C3:mesurer titre="Mesurer l'ensemble"
:::

## Le fond de la cuvette {#S3}

:::predire ref=K07 kp=QUANT-409.C3:minimum titre="1 contre 4"
Quelle part pour la plus calme ?
--- apres ---
Sans lien entre elles : poids proportionnels à **l'inverse** des variances.
:::

:::manipuler ref=K10 kp=QUANT-409.C3:minimum modele=fonction famille=trinome a=0.05 b=-2 c=100 x=0 x_min=0 x_max=60 x_pas=5 y_min=60 y_max=170 nom_x="part de B (%)" nom_y="variance" sans=racines,delta,sommet,formule titre="Descendre dans la cuvette"
A : volatilité 10 %. B : 20 %. Aucun lien.
:::

:::estompe ref=K08 kp=QUANT-409.C3:minimum montrer=0 titre="2 contre 6"
**L'idée** : des parts, puis des pourcentages.
--- etape but="Le rapport" ---
6 divisé par 2.
--- etape but="Le poids" ---
Compte toutes les parts.
--- etape but="Le résultat" ---
Poids au carré, encore.
:::

:::carte ref=K09 kp=QUANT-409.C3:minimum titre="Brique 2 : le plus calme"
Un système d'équations en une ligne.
:::

:::piege ref=K11 kp=QUANT-409.C3:minimum confiance=oui titre="130 % et −30 %"
Le programme est-il devenu fou ?
--- apres ---
Un poids négatif est-il impossible ? C'est une vente à découvert. À toi de l'autoriser, ou non.
:::

:::recap refs=P2,K12/1 kp=QUANT-409.C3:minimum titre="La part la plus calme"
:::

## Un plafond pour chacun {#S4}

:::predire ref=K13 kp=QUANT-409.C3:prudence titre="Pas plus de la moitié"
Que devient ce que tu retires ?
--- apres ---
Un **plafond** coûte un peu de calme calculé, et achète beaucoup de prudence.
:::

:::estompe ref=K14 kp=QUANT-409.C3:prudence montrer=0 titre="Partager le surplus"
**L'idée** : aux plus gros, un peu plus.
--- etape but="Le surplus" ---
Ce qui dépasse 40.
--- etape but="Le deuxième" ---
Deux parts sur trois.
--- etape but="Le troisième" ---
La part qui reste.
:::

:::carte ref=K15 kp=QUANT-409.C3:prudence titre="Brique 3 : le plafond"
Tant qu'un titre dépasse, on recommence.
:::

:::piege ref=K16 kp=QUANT-409.C3:prudence confiance=oui titre="« Tu l'as abîmé ! »"
Le minimum de quoi, au juste ?
--- apres ---
Le minimum calculé est-il le vrai ? Non : c'est celui du passé mesuré, avec ses erreurs.
:::

:::recap refs=P3,K18/1 kp=QUANT-409.C3:prudence titre="Après le plafond"
:::

## L'année neuve {#S5}

:::predire ref=K19 kp=QUANT-409.C3:epreuve figure=promesse titre="8 % promis"
Et l'an prochain ?
--- apres ---
On juge toujours sur des jours que le calcul **n'a pas vus**.
:::

:::estompe ref=K20 kp=QUANT-409.C3:epreuve montrer=0 titre="Trois portefeuilles face à la suite"
**L'idée** : comparer, puis relativiser.
--- etape but="Le gain" ---
Contre les poids égaux.
--- etape but="La promesse" ---
11 au lieu de 8.
--- etape but="La décision" ---
Une seule année suffit-elle ?
:::

:::classer ref=K17 kp=QUANT-409.C3:epreuve titre="Trois volatilités"
Laquelle croire ?
:::

:::carte ref=K21 kp=QUANT-409.C3:epreuve titre="Brique 4 : l'épreuve"
Apprendre d'un côté, juger de l'autre.
:::

:::piege ref=K28 kp=QUANT-409.C3:epreuve confiance=oui titre="Battu par la simplicité"
Que fais-tu de cette défaite ?
--- apres ---
Un projet qui perd est-il raté ? Non, s'il dit la vérité sur ce qu'il a mesuré.
:::

:::recap refs=P4,K23/1 kp=QUANT-409.C3:epreuve titre="Promesses et frais"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=QUANT-409.C3:epreuve lire=def-calme titre="Le projet, dans l'ordre"
Contre qui te bats-tu, à la fin ?
:::

:::carte ref=K22 kp=QUANT-409.C3:epreuve titre="Brique 5 : les échanges"
Acheter coûte. Vendre aussi.
:::

:::carte ref=K29 kp=QUANT-409.C3:mesurer titre="10 % du poids, 40 % du risque"
Deux colonnes à lire ensemble.
:::

:::piege ref=K26 kp=QUANT-409.C3:prudence confiance=oui titre="Volatilité nulle"
Compte les jours, puis les actions.
--- apres ---
Zéro risque, est-ce possible ? Seulement sur un passé trop court pour te contredire.
:::

:::carte ref=K25 kp=QUANT-409.C3:epreuve titre="« Pourquoi le plus calme ? »"
Une question que l'on te posera.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-409.C3:mesurer titre="Avec la covariance"
:::
