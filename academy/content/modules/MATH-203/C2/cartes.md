## La base de secours {#S1}

:::mission ref=K01 kp=MATH-203.C2:critique retour=S5 titre="Où poser l'hélicoptère ?"
Trois refuges, une seule base. Chaque kilomètre compte, et les longs trajets comptent double… et même plus.
--- apres ---
La moyenne n'est pas une recette d'école : c'est la **solution** d'un problème de minimum, celui des carrés. Et tu as vu que cette même idée ajuste une droite, couvre un stock et choisit des poids. À chaque fois : gradient nul, puis un système à résoudre.
:::

:::predire ref=K02 kp=MATH-203.C2:critique confiance=oui figure=refuges titre="Un pas vers l'est"
On développe la somme des carrés des trois distances.
--- apres ---
Quand les variables ne se mélangent pas, on règle chacune séparément. C'est rare, et c'est confortable.
:::

:::estompe ref=K03 kp=MATH-203.C2:critique montrer=1 parties=b,c titre="Le meilleur point"
$f(x \,; y) = 3x^2 - 12x + 3y^2 - 18y + 117$.
--- etape but="Annuler la pente en x" ---
$6x - 12 = 0$, donc $x = 2$.
--- etape but="Annuler la pente en y" ---
Même geste.
--- etape but="Calculer le coût" ---
Remplace dans $f$.
:::

## Toutes les pentes à zéro {#S2}

:::carte ref=K04/1 kp=MATH-203.C2:critique lire=def-critique titre="Un point critique"
Au fond d'un creux, aucune direction ne descend. Donc **toutes** les dérivées partielles sont nulles, en même temps.
:::

:::predire ref=K05 kp=MATH-203.C2:critique confiance=oui titre="Un terme de plus"
On ajoute $xy$. Rien d'autre.
--- apres ---
Le terme croisé relie les variables : bouge l'une, et le meilleur choix de l'autre bouge aussi.
:::

:::estompe ref=K06 kp=MATH-203.C2:critique montrer=1 parties=b titre="Résoudre ensemble"
$f(x \,; y) = x^2 + xy + y^2 - 4x - 5y$.
--- etape but="Écrire et résoudre le système" ---
$2x + y = 4$ et $x + 2y = 5$ : le point est $(1 \,; 2)$.
--- etape but="Calculer la hauteur" ---
Remplace dans $f$, sans te presser sur les signes.
:::

:::recap refs=K04/2,P1 kp=MATH-203.C2:critique titre="Sans regarder"
:::

## Creux, bosse ou selle ? {#S3}

:::classer ref=K07 kp=MATH-203.C2:ordre-deux titre="Lire les valeurs propres"
Une valeur propre positive : ça monte dans cette direction. Négative : ça descend.
--- apres ---
C'est le test du chapitre 1, mais valable pour 3, 10 ou 500 variables.
:::

:::exemple ref=K08 kp=MATH-203.C2:ordre-deux pourquoi_apres=1 titre="Deux directions bien choisies"
Une matrice symétrique a des directions où elle se contente de multiplier.
--- etape but="Essayer la diagonale (1 ; 1)" ---
On multiplie la matrice par ce vecteur, ligne par ligne.
--- etape but="Essayer l'autre diagonale (1 ; −1)" ---
Même calcul. Les deux facteurs trouvés sont les valeurs propres.
:::

:::carte ref=K09 kp=MATH-203.C2:ordre-deux figure=niveaux titre="Vue du ciel"
Chaque ligne relie des points de même altitude, comme sur une carte de randonnée.
:::

:::carte ref=K11/1 kp=MATH-203.C2:ordre-deux lire=prop-ordre2 titre="À toi : la plus petite"
La plus petite valeur propre décide de tout : si elle est positive, les autres le sont aussi.
:::

:::piege ref=K10 kp=MATH-203.C2:ordre-deux confiance=oui titre="Un raccourci qui casse"
--- apres ---
Le déterminant est le **produit** des valeurs propres. Un produit positif peut cacher deux signes moins.
:::

:::carte ref=K12 kp=MATH-203.C2:ordre-deux titre="La méthode complète"
Quand la fonction n'est pas convexe, chaque étape compte.
:::

:::recap refs=K11/2,P2 kp=MATH-203.C2:ordre-deux titre="Sans regarder"
:::

## La forme qui revient partout {#S4}

:::carte ref=K13 kp=MATH-203.C2:quadratique lire=def-quadratique titre="Ranger les coefficients"
Carrés et produits dans une matrice $A$, termes simples dans un vecteur $B$. Et un $\frac12$ devant, pour que la dérivée soit propre.
:::

:::exemple ref=K14 kp=MATH-203.C2:quadratique pourquoi_apres=1 titre="Un creux, un système"
Minimiser $\frac12 X^\top A X - B^\top X$.
--- etape but="Annuler le gradient" ---
Le gradient vaut $AX - B$. Il est nul quand $AX = B$.
--- etape but="Lire la hauteur du creux" ---
On remplace, et tout se simplifie en une petite formule.
:::

:::carte ref=K15/1 kp=MATH-203.C2:quadratique titre="À toi : la pente ailleurs"
Loin du creux, le gradient dit dans quel sens ça monte.
:::

:::carte ref=K16 kp=MATH-203.C2:quadratique lire=prop-quadratique titre="Le prix d'une erreur"
On ne tombe jamais pile au fond. Combien perd-on ?
:::

:::predire ref=K17 kp=MATH-203.C2:quadratique confiance=oui titre="Deux fois plus loin"
Tu t'éloignes encore du fond.
--- apres ---
Au fond d'une cuvette, le sol est presque plat : inutile de chercher la dixième décimale.
:::

:::recap refs=K15/2,P3 kp=MATH-203.C2:quadratique titre="Sans regarder"
:::

## La droite la plus proche {#S5}

:::manipuler ref=K18 kp=MATH-203.C2:moindres modele=fonction famille=trinome a=14 b=-56 c=62 x=0.5 x_min=0 x_max=4 x_pas=0.1 nom_x="pente m" nom_y="somme des carrés" sans=racines,delta,formule masquer=sommet titre="Fais tourner la droite"
Change la pente, et regarde le total des erreurs au carré.
:::

:::estompe ref=K19 kp=MATH-203.C2:moindres montrer=1 parties=b,c figure=droite titre="Sans tâtonner"
$m = \frac{\sum x_i y_i}{\sum x_i^2}$, pour $(1 \,; 5)$, $(2 \,; 5)$ et $(4 \,; 12)$.
--- etape but="Le haut de la fraction" ---
$1 \times 5 + 2 \times 5 + 4 \times 12 = 63$.
--- etape but="Le bas de la fraction" ---
Les carrés des $x$.
--- etape but="La pente" ---
On divise.
:::

:::piege ref=K20 kp=MATH-203.C2:moindres confiance=oui titre="Un zéro de trop"
--- apres ---
Avant d'ajuster une droite, regarde toujours les points. Un seul coup d'œil évite des semaines d'erreurs.
:::

:::recap refs=K04/3,P4 kp=MATH-203.C2:moindres titre="Sans regarder"
:::

## Quand il n'y a pas un seul fond {#S6}

:::predire ref=K21 kp=MATH-203.C2:degenere confiance=oui titre="Un carré, deux variables"
Combien de points donnent la plus petite valeur ?
--- apres ---
Tous les points de la droite sont aussi bons les uns que les autres.
:::

:::carte ref=K22 kp=MATH-203.C2:degenere figure=gouttiere titre="La gouttière"
Un ordinateur qui cherche « le » minimum ici peut répondre n'importe quel point du fond.
:::

:::piege ref=K23 kp=MATH-203.C2:degenere confiance=oui titre="Convexe, donc… ?"
--- apres ---
Convexe, mais sans fond. Un algorithme de descente partirait à gauche, sans jamais s'arrêter.
:::

:::piege ref=K24 kp=MATH-203.C2:degenere confiance=oui titre="Et ensuite ?"
--- apres ---
Reconnaître une fonction convexe, c'est s'épargner la moitié du travail.
:::

:::recap refs=K11/3,K15/3 kp=MATH-203.C2:quadratique titre="Sans regarder"
:::

## Comme un quant {#S7}

:::exemple ref=K25 kp=MATH-203.C2:portefeuille pourquoi_apres=2 titre="Rendement contre risque"
Deux actifs non corrélés, une prudence de 4.
--- etape but="Annuler la pente en w₁" ---
Rendement d'un côté, risque de l'autre : au meilleur poids, ils s'équilibrent.
--- etape but="Annuler la pente en w₂" ---
Même calcul, avec l'autre actif.
--- etape but="Regarder le total" ---
On n'a imposé aucune somme.
:::

:::carte ref=K26/1 kp=MATH-203.C2:portefeuille titre="Une formule à garder"
$w = \frac{\mu}{\gamma\sigma^2}$ : plus de rendement espéré, plus de poids ; plus de risque, beaucoup moins.
:::

:::carte ref=K27 kp=MATH-203.C2:ordre-deux titre="Maximiser, c'est minimiser à l'envers"
Le même test, avec les signes retournés.
:::

:::carte ref=K28 kp=MATH-203.C2:portefeuille titre="Couvrir un stock"
Un négociant possède du cuivre et craint une baisse. Il vend des contrats qui bougent presque pareil. Combien ?
:::

:::carte ref=K29 kp=MATH-203.C2:portefeuille titre="Une petite erreur, un grand écart"
Le calcul est exact. L'estimation, elle, ne l'est jamais.
:::

:::pont ref=K32 kp=MATH-203.C2:quadratique domaine=physique titre="Le ressort cherche son minimum"
Une bille roule au fond d'un bol, un ressort s'arrête quelque part : la nature descend, elle aussi.
:::

:::carte ref=K31 kp=MATH-203.C2:moindres titre="Pourquoi les carrés ?"
Une question classique d'entretien. On attend une raison **et** une limite.
:::

:::carte ref=K30 kp=MATH-203.C2:ordre-deux titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K26/2,P5 kp=MATH-203.C2:portefeuille titre="Sans regarder"
:::
