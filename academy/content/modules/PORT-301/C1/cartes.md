## Une question bien posée {#S1}

:::mission ref=K01 kp=PORT-301.C1:minimale retour=S6 titre="Deux cent quarante pour cent"
L'ordinateur a mis une seconde.
--- apres ---
Optimiser, c'est choisir un **but** et des **règles**. Le calcul fait le reste, sans aucun bon sens.
:::

:::predire ref=K02/1 kp=PORT-301.C1:minimale titre="Le calme d'abord"
Deux actifs, un seul but : bouger le moins possible.
--- apres ---
Les parts suivent l'inverse des variances. Tu vas voir pourquoi.
:::

## La variance minimale {#S2}

:::exemple ref=K03/1 kp=PORT-301.C1:minimale pourquoi_apres=1 titre="La variance d'un mélange"
Moitié-moitié, variances 6 et 10, covariance 3.
--- etape but="Les carrés des parts" ---
$0{,}5^2 \times 6 + 0{,}5^2 \times 10 = 4$.
--- etape but="Le terme commun" ---
$2 \times 0{,}5 \times 0{,}5 \times 3 = 1{,}5$.
--- etape but="Le total" ---
$4 + 1{,}5 = 5{,}5$.
:::

:::manipuler modele=fonction famille=trinome a=20 b=-8 c=4 x=1 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=16 nom_x="part agitée x" nom_y="variance" sans=racines,delta,sommet,formule ref=K06 kp=PORT-301.C1:minimale titre="Descendre au fond du bol"
Deux actifs sans lien, de variances 16 et 4.
--- apres ---
Au creux, la pente est nulle : changer un peu les parts ne change presque plus rien.
:::

:::piege ref=K05 kp=PORT-301.C1:minimale confiance=oui titre="Rien que le plus calme ?"
L'un bouge peu, l'autre beaucoup.
--- apres ---
Le portefeuille le moins risqué est presque toujours un **mélange**.
:::

:::estompe ref=K04 kp=PORT-301.C1:minimale montrer=0 titre="Lagrange sur un portefeuille"
**L'idée** : au minimum, chaque euro déplacé coûte autant qu'il rapporte.
--- etape but="Égaler les dérivées" ---
Elles valent toutes $\lambda$.
--- etape but="Utiliser la contrainte" ---
Les parts font 1.
--- etape but="Calculer la variance" ---
Avec les parts trouvées.
:::

:::recap refs=P1,K07/1 kp=PORT-301.C1:minimale titre="Avec et sans lien"
:::

## Viser un rendement {#S3}

:::predire ref=K08 kp=PORT-301.C1:cible titre="Un actif de plus"
Une cible, trois possibilités.
--- apres ---
Avec plus d'actifs que de règles, il reste des choix. L'optimisation les utilise pour réduire le risque.
:::

:::exemple ref=K09/1 kp=PORT-301.C1:cible pourquoi_apres=1 titre="Où se trouve la cible ?"
Deux actifs à 6 % et 2 %, une cible de 3 %.
--- etape but="L'écart total" ---
$6 - 2 = 4$ points.
--- etape but="Le chemin jusqu'à la cible" ---
$3 - 2 = 1$ point.
--- etape but="La part du premier" ---
$1 \div 4 = 25$ %.
:::

:::piege ref=K10 kp=PORT-301.C1:cible confiance=oui titre="Exiger l'impossible ?"
Une cible plus haute que tous tes actifs.
--- apres ---
Un poids **négatif** est une vente à découvert. Sans règle, l'optimiseur s'en sert dès qu'elle l'arrange.
:::

:::estompe ref=K11 kp=PORT-301.C1:cible montrer=0 titre="Deux portefeuilles suffisent"
**L'idée** : mélanger deux portefeuilles efficients pour obtenir le troisième.
--- etape but="Le mélange" ---
La cible fixe la part de B.
--- etape but="L'or" ---
Une moyenne avec ces deux parts.
--- etape but="Les actions" ---
Les mêmes parts, un autre actif.
:::

:::recap refs=P2,K13/1 kp=PORT-301.C1:cible titre="Cible et prudence"
:::

## Respecter des règles {#S4}

:::carte ref=K14 kp=PORT-301.C1:contraintes figure=bord lire=def-contrainte titre="Moins vingt pour cent"
Le creux est à gauche de zéro.
:::

:::carte ref=K15 kp=PORT-301.C1:contraintes titre="Le client a dit non"
Pas de vente à découvert.
:::

:::piege ref=K16 kp=PORT-301.C1:contraintes confiance=oui titre="Effacer et diviser"
Une réparation rapide, à la main.
--- apres ---
Quand une règle bloque une part, on **recalcule** toutes les autres.
:::

:::classer ref=K18 kp=PORT-301.C1:contraintes titre="La règle qui serre"
Compare la solution et la limite.
:::

:::carte ref=K17 kp=PORT-301.C1:contraintes titre="Le prix d'une règle"
Pas plus de 40 % par actif.
:::

:::recap refs=P3,K20/1 kp=PORT-301.C1:contraintes titre="Bloqué, puis partagé"
:::

## Résoudre et vérifier {#S5}

:::predire ref=K21 kp=PORT-301.C1:calculer titre="Trois nombres à l'écran"
Le programme a fini.
--- apres ---
Avec cent actifs et des bornes, on laisse un programme chercher. Ton travail : bien poser, puis bien vérifier.
:::

:::exemple ref=K22/1 kp=PORT-301.C1:calculer pourquoi_apres=1 titre="Un pas du programme"
Part 0,2, pente 6, pas 0,05.
--- etape but="Descendre" ---
$0{,}2 - 0{,}05 \times 6 = -0{,}1$.
--- etape but="Appliquer la règle" ---
Une part négative est interdite : on la ramène à 0.
:::

:::piege ref=K23 kp=PORT-301.C1:calculer confiance=oui titre="Deux départs, une arrivée"
Tu recommences, pour être tranquille.
--- apres ---
Relancer depuis un autre départ est un bon contrôle : deux réponses différentes signalent un souci.
:::

:::recap refs=P4,K24/1 kp=PORT-301.C1:calculer titre="Contrôler à la main"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=PORT-301.C1:contraintes titre="Traduire la cliente"
Deux phrases, deux règles.
:::

:::carte ref=K12 kp=PORT-301.C1:cible titre="Toute la méthode"
De la variance aux parts.
:::

:::carte ref=K27 kp=PORT-301.C1:contraintes titre="Trop beau"
Une règle de plus, et un meilleur résultat.
:::

:::carte ref=K19 kp=PORT-301.C1:contraintes lire=def-multiplicateur titre="Ce que coûte une règle"
Le nombre que l'on oublie de lire.
:::

:::carte ref=K30 kp=PORT-301.C1:cible titre="Une erreur de saisie"
Quinze au lieu de six.
:::

:::recap refs=K26/1,K28/1,K29/1 kp=PORT-301.C1:minimale titre="Le plus petit risque"
:::
