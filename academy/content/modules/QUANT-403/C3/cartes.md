## Gagner dans la chute {#S1}

:::mission ref=K01 kp=QUANT-403.C3:signal retour=S6 titre="2008, à contre-courant"
Que peut-on faire d'un marché qui baisse longtemps ?
--- apres ---
Le suivi de tendance ne **devine** rien. Il suit, à la hausse comme à la baisse, sur des dizaines de marchés à la fois.
:::

:::predire ref=K02 kp=QUANT-403.C3:signal titre="Parier sur la baisse"
Le marché lui donne raison.
--- apres ---
Gain = sens du pari × mouvement du marché.
:::

## Lire une tendance {#S2}

:::classer ref=K03 kp=QUANT-403.C3:signal figure=tendance titre="Trois zones"
Où est le prix, par rapport à sa moyenne ?
:::

:::estompe ref=K04 kp=QUANT-403.C3:signal montrer=0 titre="Deux moyennes"
**L'idée** : le récent contre l'ancien.
--- etape but="Le récent" ---
Les deux derniers.
--- etape but="L'ancien" ---
Les quatre.
--- etape but="Le signal" ---
Le signe suffit.
:::

:::piege ref=K05 kp=QUANT-403.C3:signal confiance=oui titre="A baisse moins"
Compare A à son propre passé.
--- apres ---
Les deux momentums sont-ils les mêmes ? L'un compare des actions entre elles, l'autre chaque marché à lui-même.
:::

:::carte ref=K06 kp=QUANT-403.C3:signal titre="Un signal, en Python"
Seulement ce que l'on connaît ce jour-là.
:::

:::recap refs=P1,K30/2 kp=QUANT-403.C3:signal titre="Deux moyennes"
:::

## Régler la taille {#S3}

:::predire ref=K08 kp=QUANT-403.C3:taille titre="Cuivre contre obligation"
Imagine une mauvaise année pour chacun.
--- apres ---
On donne à chaque marché le même **risque**, pas la même somme.
:::

:::estompe ref=K09 kp=QUANT-403.C3:taille montrer=0 titre="Dix pour cent, partout"
**L'idée** : moins de capital là où ça bouge plus.
--- etape but="Marché agité" ---
Voulu ÷ mesuré.
--- etape but="Marché calmé" ---
La position grandit.
--- etape but="En euros" ---
Part × capital.
:::

:::manipuler ref=K11 kp=QUANT-403.C3:taille modele=fonction famille=affine m=25 p=0 x=0 x_min=0 x_max=1 x_pas=0.1 niveau=15 y_min=0 y_max=26 nom_x="part engagée" nom_y="ton risque" unite_y=% sans=formule,racines masquer=antecedent titre="Règle ton risque"
Augmente la part, cran par cran.
:::

:::carte ref=K12 kp=QUANT-403.C3:taille titre="Une agitation qui change"
L'ancien compte pour 90 %.
:::

:::exemple ref=K14/2 kp=QUANT-403.C3:taille pourquoi_apres=1 titre="Combien de millions ?"
Capital 3 M€, volatilité voulue 12 %, marché à 30 %.
--- etape but="La part" ---
$12 \div 30 = 0{,}4$.
--- etape but="Le montant" ---
$0{,}4 \times 3 = 1{,}2$ M€.
--- etape but="La vérification" ---
$0{,}4 \times 30 = 12$ % : le risque voulu.
:::

:::recap refs=P2,K10/1 kp=QUANT-403.C3:taille titre="Deux tailles"
:::

## Beaucoup de marchés {#S4}

:::predire ref=K15 kp=QUANT-403.C3:melange titre="Pourquoi cinquante ?"
Un seul pari est à peine meilleur qu'une pièce.
--- apres ---
Beaucoup de petits avantages **sans lien** font un avantage solide.
:::

:::estompe ref=K16 kp=QUANT-403.C3:melange montrer=0 titre="Neuf marchés, avec un lien"
**L'idée** : la racine du nombre, corrigée par la corrélation.
--- etape but="Sans lien" ---
La racine de 9.
--- etape but="La correction" ---
Une autre racine.
--- etape but="Le vrai ratio" ---
Divise.
:::

:::carte ref=K18 kp=QUANT-403.C3:melange titre="Des contrats, pas des actions"
Que faut-il pour parier sur une baisse ?
:::

:::carte ref=K19 kp=QUANT-403.C3:melange titre="Le gain du jour"
Trois nombres par marché.
:::

:::carte ref=K29 kp=QUANT-403.C3:melange titre="Deux fonds jumeaux"
Que regardent-ils, tous les deux ?
:::

:::recap refs=P3,K17/1 kp=QUANT-403.C3:melange titre="Des racines"
:::

## Mettre à l'épreuve {#S5}

:::predire ref=K20 kp=QUANT-403.C3:epreuve titre="Trois échecs, un gain"
Fais le total.
--- apres ---
Le suivi de tendance perd souvent **un peu**, et gagne rarement **beaucoup**.
:::

:::estompe ref=K21 kp=QUANT-403.C3:epreuve montrer=0 titre="Sept contre trois"
**L'idée** : compter la fréquence, puis les montants.
--- etape but="La fréquence" ---
Trois sur dix.
--- etape but="Le total" ---
Gains moins pertes.
--- etape but="La moyenne" ---
Par pari.
:::

:::classer ref=K23 kp=QUANT-403.C3:epreuve titre="Trois sortes de marchés"
Une direction dure-t-elle ?
:::

:::piege ref=K25 kp=QUANT-403.C3:epreuve confiance=oui titre="Cent trente-sept jours"
Que font les durées voisines ?
--- apres ---
Le meilleur réglage du passé est-il le meilleur demain ? Rarement. Cherche une zone, pas un pic.
:::

:::recap refs=P4,K22/1 kp=QUANT-403.C3:epreuve titre="Deux totaux"
:::

## Comme en entretien {#S6}

:::carte ref=K26 kp=QUANT-403.C3:signal lire=def-tendance titre="Une journée au fonds"
D'abord regarder, ensuite parier.
:::

:::carte ref=K28 kp=QUANT-403.C3:epreuve titre="Un lundi à −20 %"
Quel était son pari ?
:::

:::piege ref=K13 kp=QUANT-403.C3:taille confiance=oui titre="Une règle trop partagée"
Que fait la même règle chez tout le monde ?
--- apres ---
Une règle prudente pour un fonds l'est-elle pour le marché ? Pas si tous vendent le même jour.
:::

:::carte ref=K24 kp=QUANT-403.C3:epreuve titre="Avant, après 2008"
Laquelle des deux périodes ressemble à demain ?
:::

:::carte ref=K27 kp=QUANT-403.C3:epreuve titre="Un drôle d'ami"
Quand a-t-elle gagné, par le passé ?
:::

:::recap refs=K07/2,K07/3 kp=QUANT-403.C3:signal titre="Le sens du pari"
:::
