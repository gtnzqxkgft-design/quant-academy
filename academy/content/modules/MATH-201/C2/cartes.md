## Deux boîtes, un seul écran {#S1}

:::mission ref=K01 kp=MATH-201.C2:theoreme-rang retour=S5 figure=boite-neuf titre="Le scanner qui ne se trompe jamais"
Un hangar, des colis fermés. Le scanner annonce le poids de chaque ligne, de chaque colonne, des deux diagonales et du tout, en centaines de grammes. L'écran affiche $15$ partout, $45$ au total. Le vendeur : « Neuf mesures, neuf inconnues : une seule boîte possible. » Tu signes ?
--- apres ---
Neuf mesures, mais sept utiles : il restait deux réglages invisibles. Et pourtant une case était sûre. Savoir **combien** on ignore, et **où**, vaut mieux qu'un catalogue de capteurs.
:::

:::predire ref=K02 kp=MATH-201.C2:noyau titre="Changer le colis sans réveiller l'écran"
Une petite boîte de quatre cases : $a, b$ en haut, $c, d$ en bas. Quatre capteurs : les deux lignes, les deux colonnes. L'opératrice te défie : change **les quatre** cases, et que l'écran ne bouge pas d'un gramme.
--- apres ---
Ce que l'on ajoute dans un coin se retire chez ses deux voisins, puis se remet en face. Ce changement est un **fantôme** : il est bien là, aucun capteur ne le voit.
:::

:::carte ref=K03 kp=MATH-201.C2:noyau titre="Une ligne par capteur, une colonne par case"
Le capteur de la première ligne compte $a$ et $b$, pas $c$ ni $d$ : on l'écrit $(1 ; 1 ; 0 ; 0)$. En empilant les capteurs, on obtient une matrice $A$. Le colis est $x$, l'écran est $b = Ax$. Ce que le cours de matrices écrivait $AX = B$.
:::

:::carte ref=K04 kp=MATH-201.C2:noyau lire=def-noyau titre="Le mot : noyau"
Les changements invisibles forment le **noyau** de $A$, noté $\mathrm{Ker}\, A$ : tous les vecteurs $x$ tels que $Ax = 0$. C'est un sous-espace : la somme de deux fantômes est encore un fantôme. Pour tester un vecteur, un seul geste : le passer dans la machine.
:::

:::manipuler modele=matrice a=2 b=1 c=4 d=2 vx=1 vy=1 vy_min=-3 vy_max=3 vy_pas=1 sans=aire masquer=image_v ref=K05 kp=MATH-201.C2:noyau titre="Écraser une flèche"
Deux cases, deux capteurs. Le vecteur $v = (1 ; b)$ se règle ; son image est cachée. Calcule d'abord, règle ensuite, puis vérifie : la bonne valeur envoie $v$ exactement sur $0$.
--- apres ---
Le second capteur affiche toujours le double du premier. Une valeur éteint l'un, donc l'autre. Deux capteurs sur la fiche, un seul qui travaille.
:::

:::piege ref=K06 kp=MATH-201.C2:noyau confiance=oui titre="Une machine sans fantôme"
--- apres ---
Si $Ax = Ay$, alors $A(x - y) = 0$ : la différence est un fantôme. S'il n'y a que $0$ dans le noyau, $x = y$. Un noyau réduit à $0$, c'est la seule garantie qui vaille sur une fiche technique.
:::

:::recap refs=P1,K02/2 titre="Voir ce que l'écran ne montre pas"
:::

## Autant de fantômes que de cases libres {#S2}

:::predire ref=K07 kp=MATH-201.C2:base-noyau titre="Deux boutons à fantômes"
Quatre cases $x$, $y$, $z$, $t$, deux capteurs. L'opératrice voudrait la liste de **tous** les changements invisibles. Il y en a une infinité. Commence par en fabriquer deux, avec une consigne simple.
--- apres ---
Tu choisis $y$ et $t$, les capteurs imposent $x$ et $z$. Un fantôme quelconque s'écrit $y(-2 ; 1 ; 0 ; 0) + t(-1 ; 0 ; -3 ; 1)$ : deux vecteurs suffisent à les décrire tous.
:::

:::piege ref=K08 kp=MATH-201.C2:base-noyau confiance=oui titre="Le raccourci du vendeur"
Le vendeur va plus vite : il met $y = 1$ **et** $t = 1$ d'un coup.
--- apres ---
Une seule inconnue libre à $1$, toutes les autres à $0$, et l'on recommence pour chacune. Sinon, on trouve un fantôme, pas une base.
:::

:::carte ref=K09 kp=MATH-201.C2:base-noyau lire=prop-base-noyau titre="La recette, sans rien résoudre de plus"
Mène le pivot. Une colonne **avec** pivot : l'inconnue est calculée. Une colonne **sans** pivot : l'inconnue est libre, elle donne un vecteur de base. La dimension du noyau est donc le nombre de colonnes sans pivot.
:::

:::exemple ref=K10 kp=MATH-201.C2:base-noyau pourquoi_apres=2 titre="Une base du noyau, du début à la fin"
$A = \begin{pmatrix} 1 & 2 & 1 \\ 1 & 3 & 4 \\ 2 & 5 & 5 \end{pmatrix}$. On cherche tous les $x$ tels que $Ax = 0$.
--- etape but="Mener le pivot" ---
$L_2 - L_1 = (0 ; 1 ; 3)$ et $L_3 - 2L_1 = (0 ; 1 ; 3)$. La dernière ligne disparaît.
--- etape but="Repérer l'inconnue libre" ---
Pivots en colonnes $1$ et $2$. La troisième n'en a pas : $z$ se choisit.
--- etape but="Mettre la libre à 1, remonter" ---
$z = 1$, donc $y = -3$, puis $x = -2y - z = 5$.
--- etape but="Vérifier sur la matrice de départ" ---
$(5 ; -3 ; 1)$ : $5 - 6 + 1 = 0$, $5 - 9 + 4 = 0$, $10 - 15 + 5 = 0$.
:::

:::estompe ref=K11 kp=MATH-201.C2:base-noyau montrer=1 titre="À toi, à partir du pivot"
Même recette avec $M$. Le pivot est fait ; termine.
--- etape but="Mener le pivot" ---
$L_2 - 2L_1 = (0 ; 0 ; 1)$ et $L_3 - L_1 = (0 ; 0 ; 1)$. Il reste deux lignes utiles : $(1 ; 4 ; 2)$ et $(0 ; 0 ; 1)$.
--- etape but="Repérer l'inconnue libre" ---
Pivots en colonnes $1$ et $3$ : $y$ est libre.
--- etape but="Mettre la libre à 1, remonter" ---
$y = 1$, $z = 0$, donc $x = -4$ : le vecteur $(-4 ; 1 ; 0)$.
:::

:::pont ref=K12 kp=MATH-201.C2:base-noyau domaine=finance titre="Un portefeuille que le risque ne voit pas"
Remplace les cases par des titres et les capteurs par des risques : le marché, le prix du pétrole. Un fantôme devient un portefeuille dont aucun de ces deux risques ne change la valeur.
--- apres ---
Le noyau de la matrice des risques est l'ensemble des portefeuilles **neutres**. Neutre pour ces risques-là : un troisième, absent de la matrice, peut toujours frapper.
:::

:::classer ref=K13 kp=MATH-201.C2:base-noyau titre="La page du livre : un sous-espace de dimension 2"
Voici la phrase telle qu'un livre de licence l'écrit. Traduis-la morceau par morceau.
:::

:::recap refs=P2,K09/2 titre="Compter les libres"
:::

## Ce que les mesures disent vraiment {#S3}

:::predire ref=K14 kp=MATH-201.C2:rang titre="Un écran inventé"
Trois capteurs, des centaines de colis. Quelqu'un a glissé dans le registre un écran inventé. Tu ne connais ni la machine, ni les colis. Tu peux quand même le trouver.
--- apres ---
Les vrais écrans obéissent tous à une même règle : le troisième nombre se déduit des deux autres. Une machine ne peut pas tout afficher. Ce qu'elle peut afficher forme un sous-espace, lui aussi.
:::

:::carte ref=K15 kp=MATH-201.C2:rang lire=def-rang titre="Le mot : rang"
Le **rang** de $A$, noté $\mathrm{rg}\, A$, est le nombre de pivots : le nombre de mesures vraiment utiles. Une ligne qui se déduit des autres disparaît pendant le pivot ; elle ne compte pas.
:::

:::predire ref=K16 kp=MATH-201.C2:rang confiance=oui titre="Le cinquième capteur"
Le vendeur a cinq capteurs en promotion pour la petite boîte. Garde en tête le fantôme $(1 ; -1 ; -1 ; 1)$ : un capteur n'est utile que s'il **le voit**.
--- apres ---
Un capteur qui donne $0$ sur le fantôme est un mélange de ceux que l'on a déjà. Le poids total en est un : on le connaissait, c'est la somme des deux lignes.
:::

:::carte ref=K17 kp=MATH-201.C2:rang lire=def-image figure=noyau-image titre="Le mot : image"
Les écrans possibles forment l'**image** de $A$, notée $\mathrm{Im}\, A$. Ce sont tous les mélanges des **colonnes** de $A$. Ne mélange pas les deux mondes : le noyau vit au départ, avec les colis ; l'image vit à l'arrivée, avec les écrans.
:::

:::piege ref=K18 kp=MATH-201.C2:rang confiance=oui titre="Il a lu les bonnes colonnes, au mauvais endroit"
$A = \begin{pmatrix} 1 & 2 & 0 \\ 2 & 4 & 1 \\ 1 & 2 & 1 \end{pmatrix}$ donne, après le pivot, $\begin{pmatrix} 1 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$. Le vendeur recopie les colonnes $1$ et $3$ de cette dernière matrice.
--- apres ---
Le pivot dit **quels numéros** garder. Les colonnes, elles, se prennent dans la matrice de départ : $(1 ; 2 ; 1)$ et $(0 ; 1 ; 1)$.
:::

:::carte ref=K19 kp=MATH-201.C2:rang titre="Pourquoi les numéros restent bons"
Le pivot change les colonnes, mais pas les solutions de $Ax = 0$. Or une solution de $Ax = 0$ est une relation entre les colonnes. Les relations sont donc les mêmes avant et après : si $C_3 = 2C_1 + C_2$ à la fin, c'était déjà vrai au début.
:::

:::predire ref=K20 kp=MATH-201.C2:rang titre="Garder l'utile, de gauche à droite"
Une nouvelle machine, encore neuve. Quelles colonnes suffisent pour fabriquer tous ses écrans ?
--- apres ---
Autant de colonnes gardées que de pivots : la dimension de l'image est le rang. C'est aussi le nombre de lignes utiles.
:::

:::estompe ref=K21 kp=MATH-201.C2:rang montrer=0 titre="Reconnaître un écran possible"
On fait le pivot avec un écran quelconque $(p ; q ; r)$, et l'on regarde ce que devient la dernière ligne.
--- etape but="Descendre le pivot, second membre compris" ---
$L_2 - 2L_1$ : $y + z = q - 2p$. Et $L_3 - L_1$ : $2y + 2z = r - p$.
--- etape but="Vider la dernière ligne" ---
$r - p - 2(q - 2p) = 3p - 2q + r$. À gauche il ne reste rien : il faut donc $3p - 2q + r = 0$.
:::

:::recap refs=P3,K20/2 titre="Des colonnes de départ, une règle à l'arrivée"
:::

## Une solution, plus le noyau {#S4}

:::manipuler modele=combinaison ux=1 uy=1 vx=3 vy=3 wx=5 wy=5 a=0 a_min=-4 a_max=5 a_pas=1 b=0 b_min=-1 b_max=3 b_pas=1 ref=K22 kp=MATH-201.C2:solutions titre="Plusieurs réglages, la même cible"
Deux flèches alignées, $u$ et $v = 3u$. Règle $a$ et $b$ pour que $au + bv$ tombe sur la cible. Puis trouve un **autre** réglage, puis encore un. Note-les.
--- apres ---
$(5 ; 0)$, $(2 ; 1)$, $(-1 ; 2)$, $(-4 ; 3)$ : de l'un à l'autre, toujours le même pas. Ce pas est un fantôme : il change le réglage sans bouger l'arrivée.
:::

:::carte ref=K23 kp=MATH-201.C2:solutions lire=prop-solutions titre="Toutes les solutions, sans refaire le pivot"
Tu connais **une** solution $x_0$ de $Ax = b$. Ajoute n'importe quel fantôme : l'écran ne bouge pas, c'est encore une solution. Toutes les solutions s'écrivent $x_0 + v$, avec $v$ dans $\mathrm{Ker}\, A$.
:::

:::predire ref=K24 kp=MATH-201.C2:solutions titre="Et s'il en manquait une ?"
Ajouter un fantôme donne des solutions. Mais les donne-t-il **toutes** ? L'opératrice, qui a déjà été déçue par le vendeur, veut une preuve.
--- apres ---
Une solution quelconque $x$ diffère de $x_0$ par un fantôme. Donc $x = x_0 + (x - x_0)$ était déjà dans la liste.
:::

:::piege ref=K25 kp=MATH-201.C2:solutions confiance=oui titre="Un écran de trop"
La règle des écrans possibles de cette machine est $p - q + r = 0$.
--- apres ---
Deux questions, dans cet ordre. L'écran est-il possible ? C'est l'image qui répond. Combien de colis le donnent ? C'est le noyau. Sans une première solution, il n'y a rien à quoi ajouter des fantômes.
:::

:::estompe ref=K26 kp=MATH-201.C2:solutions montrer=0 titre="Décrire toutes les solutions"
Une inconnue libre à $0$ pour la solution particulière, puis à $1$, **avec un second membre nul**, pour le noyau.
--- etape but="Une solution, avec z = 0" ---
$L_2 - 2L_1$ : $y - z = 1$. Avec $z = 0$ : $y = 1$ et $x = 4 - 2 = 2$.
--- etape but="Le noyau, avec z = 1" ---
$y - z = 0$ donne $y = 1$, puis $x = -2 - 1 = -3$. Toutes les solutions : $(2 ; 1 ; 0) + z(-3 ; 1 ; 1)$.
:::

:::classer ref=K27 kp=MATH-201.C2:solutions titre="La page du livre : vide, ou décalée"
La phrase ferme tous les chapitres sur les systèmes linéaires. Chaque morceau a un sens dans le hangar.
:::

:::recap refs=P4,K23/2 titre="Une de connue, toutes de trouvées"
:::

## Compter avant de calculer {#S5}

:::predire ref=K28 kp=MATH-201.C2:theoreme-rang confiance=oui titre="Le modèle Éco"
Le vendeur revient avec une machine moins chère : moins de capteurs que de cases. Tu n'as que la fiche, pas la matrice. Que peux-tu promettre, sans aucun calcul ?
--- apres ---
Chaque capteur donne au plus un pivot. Les cases en trop sont donc libres, au moins. **Au moins** : si deux capteurs font double emploi, il y a encore plus de fantômes.
:::

:::carte ref=K29 kp=MATH-201.C2:theoreme-rang lire=prop-rang titre="Le théorème du rang"
Chaque colonne porte un pivot, ou donne une inconnue libre. Jamais les deux, jamais rien. En comptant les $n$ colonnes : $\mathrm{rg}\, A + \mathrm{dim}\, \mathrm{Ker}\, A = n$. Ce que l'on mesure plus ce que l'on ignore : le nombre d'inconnues.
:::

:::python kp=MATH-201.C2:theoreme-rang titre="Le scanner du vendeur, pour de bon"
```python
import numpy as np

A = np.zeros((9, 9), dtype=int)
for k in range(3):
    A[k, 3*k:3*k + 3] = 1     # lignes
    A[3 + k, k::3] = 1        # colonnes
A[6, [0, 4, 8]] = 1           # diagonales
A[7, [2, 4, 6]] = 1
A[8] = 1                      # total

cinq = [5] * 9
autre = [8, 1, 6, 3, 5, 7, 4, 9, 2]
print(np.linalg.matrix_rank(A))
print(A @ cinq)
print(A @ autre)
```
```sortie
7
[15 15 15 15 15 15 15 15 45]
[15 15 15 15 15 15 15 15 45]
```
--- apres ---
Neuf cases, sept mesures utiles : $9 - 7 = 2$ fantômes indépendants. Deux colis bien différents, un seul écran. Le vendeur comptait les lignes ; il fallait compter les pivots.
:::

:::predire ref=K33 kp=MATH-201.C2:theoreme-rang titre="Fabrique un fantôme à neuf cases"
Deux réglages libres : tu choisis les deux premières cases, tout le reste suit. Les huit alignements et le total doivent rester à zéro.
--- apres ---
La case du centre d'un fantôme vaut **toujours** $0$. Aucun changement invisible ne la touche : elle est sûre, même quand les huit autres ne le sont pas.
:::

:::predire ref=K30 kp=MATH-201.C2:quatre titre="L'écran qui se contredit"
Retour à la petite boîte. Le vendeur : « Quatre capteurs dont un inutile, c'est du gaspillage. » L'écran s'allume. Regarde bien.
--- apres ---
Les lignes de $A$ vérifient $L_1 + L_2 = C_1 + C_2$. L'écran doit la vérifier aussi. Un capteur redondant n'apprend rien sur le colis ; il apprend tout sur les **capteurs**.
:::

:::carte ref=K31 kp=MATH-201.C2:quatre lire=prop-lignes titre="Ce qui se lit à coup sûr"
Un mélange de mesures est encore une mesure. Les combinaisons sûres sont donc les mélanges des **lignes** de $A$. Il y en a autant d'indépendantes que de pivots : le rang des lignes est le rang des colonnes. Mais les unes parlent des colis, les autres des écrans.
:::

:::pont ref=K32 kp=MATH-201.C2:quatre domaine=physique titre="Le capteur que l'on croyait inutile"
Dans une usine, on pose trois débitmètres là où deux suffiraient. Pas pour mieux mesurer : pour savoir quand l'un d'eux ment.
--- apres ---
Une relation entre les lignes est un détecteur de panne. Avec une seule relation, on sait **qu'**un capteur ment ; pour savoir **lequel**, il en faut davantage.
:::

:::pont ref=K34 kp=MATH-201.C2:theoreme-rang domaine=physique titre="Voir l'intérieur sans ouvrir"
Un scanner d'hôpital fait le même métier que le nôtre : il additionne ce que ses rayons traversent, sous un angle, puis sous un autre. Trop peu d'angles, et des fantômes apparaissent sur l'image.
--- apres ---
Compter les colonnes donne un minimum, jamais une garantie : des rayons mal choisis se répètent. Chaque nouvel angle doit voir ce que les autres ne voyaient pas.
:::

:::recap refs=P5,P6 titre="Colonnes à partager, lignes à croiser"
:::

:::travail duree=30 titre="Dessine ton scanner"
Sur papier, une boîte de neuf cases et **six capteurs** que tu choisis : lignes, colonnes, diagonales, cases seules, ce que tu veux. Écris la matrice, une ligne par capteur. Cherche ensuite un fantôme, compte-les tous, et trouve une case sûre, ou montre qu'il n'y en a pas.
--- grille ---
- La matrice a six lignes et neuf colonnes, avec des $0$ et des $1$.
- Le fantôme est vérifié sur chacun des six capteurs.
- Le rang est justifié par un pivot, pas deviné.
- Une case sûre est démontrée, ou un fantôme la change.
--- apres ---
Six capteurs pour neuf cases : au moins trois fantômes indépendants, quel que soit ton dessin. Le choix des capteurs décide seulement **où** ils se cachent.
:::

## Comme un quant {#S6}

:::carte ref=K35 kp=MATH-201.C2:quatre titre="À toi : la case du milieu"
Tu ne peux pas ouvrir la boîte, et neuf cases te manquent. On ne t'en demande qu'une. Quels alignements choisis-tu ?
:::

:::predire ref=K36 kp=MATH-201.C2:quatre confiance=oui titre="À toi : trouver le menteur"
Deux relations à vérifier cette fois : la somme des lignes, et celle des colonnes, contre le total.
:::

:::carte ref=K37 kp=MATH-201.C2:theoreme-rang titre="À toi : un facteur de trop"
Un fonds annonce fièrement qu'il surveille beaucoup de risques. Compte ceux qui apprennent quelque chose.
:::

:::carte ref=K38 kp=MATH-201.C2:theoreme-rang titre="À toi : deux machines qui s'annulent"
On branche la sortie de $B$ sur l'entrée de $A$, et l'écran reste toujours noir. Où tombent donc les sorties de $B$ ?
--- apres ---
$AB = 0$ veut dire que chaque sortie de $B$ est un fantôme de $A$ : $\mathrm{Im}\, B$ est contenue dans $\mathrm{Ker}\, A$. Tout le reste n'est que du comptage.
:::
