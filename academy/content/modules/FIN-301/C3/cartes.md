## Un vieux contrat au fond du tiroir {#S1}

:::mission ref=K01 kp=FIN-301.C3:echange retour=S5 titre="Un vieux contrat au fond du tiroir"
Tu paies 2 %. Tout le monde paie 4 %.
--- apres ---
Un swap vaut zéro le jour où on le signe, puis sa valeur bouge avec les taux. On la calcule en comparant l'ancien contrat à un contrat neuf.
:::

:::predire ref=K02 kp=FIN-301.C3:echange titre="Le jour de la signature"
Deux banques, un contrat, un stylo.
--- apres ---
Aucun argent ne change de mains au départ : c'est ce qui rend ces contrats si faciles à signer, et si faciles à oublier.
:::

## Qui gagne quand les taux bougent ? {#S2}

:::classer ref=K03 kp=FIN-301.C3:echange titre="Les taux montent"
Trois positions, une seule nouvelle.
:::

:::carte ref=K04/1 kp=FIN-301.C3:echange lire=def-valeur titre="L'économie d'une année"
Compare toujours ton taux au taux d'un contrat neuf.
:::

:::manipuler modele=fonction famille=affine m=28 p=-56 x=0 x_min=0 x_max=4 x_pas=0.5 y_min=-60 y_max=60 nom_x="taux neuf (%)" nom_y="valeur (milliers €)" sans=formule,racines ref=K05 kp=FIN-301.C3:echange titre="La valeur suit les taux"
Fais monter le taux du marché, pas à pas.
--- apres ---
À gauche de ce point, ton contrat te coûte. À droite, il vaut de l'argent.
:::

:::carte ref=K26 kp=FIN-301.C3:echange titre="La peur du banquier"
Voici à quoi servent la plupart des swaps.
:::

:::recap refs=P1,K04/2 kp=FIN-301.C3:echange titre="L'écart, chaque année"
:::

## Un euro plus tard {#S3}

:::carte ref=K06/1 kp=FIN-301.C3:facteurs lire=def-facteur titre="Le prix d'un euro futur"
Chaque date a son prix.
:::

:::carte ref=K07/1 kp=FIN-301.C3:facteurs titre="Du taux au facteur"
Tu retrouves ici l'actualisation, sous un autre nom.
:::

:::carte ref=K08 kp=FIN-301.C3:facteurs titre="Une liste, pas un seul nombre"
Les banques travaillent avec des dizaines de facteurs.
:::

:::recap refs=P2,K06/2 kp=FIN-301.C3:facteurs titre="Une multiplication"
:::

## Deux obligations {#S4}

:::predire ref=K09 kp=FIN-301.C3:obligations titre="Un prêt au taux du jour"
Ni généreux, ni avare : exactement le taux du marché.
--- apres ---
Une obligation à taux variable revaut donc son montant à **chaque** paiement. C'est la clé de tout ce chapitre.
:::

:::exemple ref=K10/1 kp=FIN-301.C3:obligations pourquoi_apres=2 titre="La jambe fixe"
Exemple fictif : 4 € par an pendant deux ans, puis 100 €. Facteurs : 0,95 et 0,90.
--- etape but="La première date" ---
$4 \times 0{,}95 = 3{,}80$ €.
--- etape but="La seconde date" ---
$104 \times 0{,}90 = 93{,}60$ € : les intérêts et le remboursement.
--- etape but="Le total" ---
97,40 €.
:::

:::estompe ref=K11 kp=FIN-301.C3:obligations montrer=0 titre="Le swap, enfin"
**L'idée** : tu reçois une obligation, tu en paies une autre.
--- etape but="Ce que tu paies" ---
$2 \times 0{,}96 + 102 \times 0{,}92 = 95{,}76$ €.
--- etape but="Ce que tu reçois" ---
100 €, car un paiement vient d'avoir lieu.
--- etape but="La différence" ---
$100 - 95{,}76 = 4{,}24$ €.
:::

:::piege ref=K13 kp=FIN-301.C3:obligations confiance=oui titre="Cent euros qui n'existent pas"
Dans le vrai contrat, ce remboursement n'est écrit nulle part.
--- apres ---
Ajouter la même somme des deux côtés ne change pas une différence. L'astuce permet d'utiliser des prix déjà connus.
:::

:::carte ref=K12/1 kp=FIN-301.C3:obligations lire=prop-deux titre="Pour de vrais montants"
De 100 € à plusieurs millions.
:::

:::recap refs=P3,K12/2 kp=FIN-301.C3:obligations titre="Reçu, moins payé"
:::

## Le taux juste {#S5}

:::carte ref=K15/1 kp=FIN-301.C3:tauxjuste lire=def-annuite titre="Un euro par an"
Un nombre tout simple, utilisé cent fois par jour.
:::

:::carte ref=K14/1 kp=FIN-301.C3:tauxjuste lire=prop-juste titre="Le taux qui équilibre"
C'est ce taux que les banques affichent.
:::

:::carte ref=K16/1 kp=FIN-301.C3:tauxjuste titre="La méthode la plus rapide"
Combien vaut le contrat du tiroir ? Voici la réponse.
:::

:::piege ref=K17 kp=FIN-301.C3:tauxjuste confiance=oui titre="Un point, c'est un point ?"
Même montant, même hausse, deux durées.
--- apres ---
Plus un swap est long, plus il est sensible aux taux. C'est vrai aussi des obligations.
:::

:::recap refs=P4,K16/2,K14/2 kp=FIN-301.C3:tauxjuste titre="Écart, annuité, montant"
:::

## Les taux de demain {#S6}

:::predire ref=K18 kp=FIN-301.C3:terme titre="Un taux caché"
Un an, deux ans : et entre les deux ?
--- apres ---
On l'appelle le **taux à terme**. On peut le bloquer dès aujourd'hui.
:::

:::carte ref=K19/1 kp=FIN-301.C3:terme lire=prop-terme titre="Le trouver"
Deux facteurs suffisent.
:::

:::estompe ref=K20 kp=FIN-301.C3:terme montrer=0 titre="Année par année"
**L'idée** : couper le swap en tranches d'un an, puis les additionner.
--- etape but="Le variable" ---
$100 - 96 = 4$ €.
--- etape but="Le fixe" ---
$2 \times 0{,}96 = 1{,}92$ €.
--- etape but="Les deux années" ---
$2{,}08 + 2{,}16 = 4{,}24$ €.
:::

:::piege ref=K21 kp=FIN-301.C3:terme confiance=oui titre="Le marché sait-il l'avenir ?"
Un taux pour l'an prochain, affiché aujourd'hui.
--- apres ---
Un taux à terme se **bloque**. Il ne se **réalise** pas toujours.
:::

:::recap refs=P5,K19/2 kp=FIN-301.C3:terme titre="Un rapport, moins 1"
:::

## Deux monnaies {#S7}

:::carte ref=K22 kp=FIN-301.C3:devises titre="Chacun chez soi"
Deux entreprises, deux pays, le même problème.
:::

:::classer ref=K23 kp=FIN-301.C3:devises titre="Taux, devises, ou les deux ?"
Trois phrases, prises dans des contrats.
:::

:::carte ref=K25/1 kp=FIN-301.C3:devises lire=def-devises titre="Rendre les dollars"
L'euro a bougé entre-temps. Et le contrat ?
:::

:::carte ref=K24/1 kp=FIN-301.C3:devises titre="Sa valeur aujourd'hui"
La même méthode, avec une conversion en plus.
:::

:::recap refs=P6,K24/2 kp=FIN-301.C3:devises titre="Convertir, puis soustraire"
:::

## Comme un quant {#S8}

:::carte ref=K27/1 kp=FIN-301.C3:tauxjuste titre="Un tout petit pas"
La question que pose un trader de taux, dix fois par jour.
:::

:::carte ref=K28 kp=FIN-301.C3:echange titre="Si l'autre disparaît"
Un contrat gagnant ne vaut que si quelqu'un paie.
:::

:::carte ref=K29/1 kp=FIN-301.C3:obligations titre="Entre deux paiements"
En pratique, on n'est presque jamais juste après un paiement.
:::

:::carte ref=K30/1 kp=FIN-301.C3:tauxjuste titre="Construire la courbe"
Le marché affiche des taux de swap. À toi d'en tirer les facteurs.
:::

:::recap refs=K27/2,K29/2,K19/3 kp=FIN-301.C3:tauxjuste titre="Trois calculs de trader"
:::
