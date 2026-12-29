## Un temps de retard {#S1}

:::mission ref=K01 kp=MATH-204.C6:spirale retour=S8 titre="Roméo et Juliette, en équations"
Une histoire d'amour, et deux dérivées.
--- apres ---
Deux grandeurs qui se poussent l'une l'autre : des amoureux, des banques, des bassins. Une **matrice** de quatre nombres décide de la fin de l'histoire.
:::

:::predire ref=K02 kp=MATH-204.C6:solution titre="On ouvre le tuyau"
Imagine l'eau, juste après l'ouverture. Puis dix minutes plus tard.
--- apres ---
Deux quantités bougent, mais une seule question compte : que devient l'**écart** ?
:::

## Lire quatre nombres {#S2}

:::classer ref=K04 kp=MATH-204.C6:ecrire titre="Qui remplit qui ?"
Pour chaque nombre : dans quelle équation, et devant quelle lettre ?
:::

:::carte ref=K03/1 kp=MATH-204.C6:ecrire lire=def-systeme titre="Une vitesse, deux causes"
Donne-moi un point, je te donne la vitesse.
:::

:::predire ref=K05 kp=MATH-204.C6:ecrire titre="Le premier pas"
Tu es en un point, et une flèche t'indique où aller.
--- apres ---
Un système, c'est une **flèche** en chaque point. Résoudre, c'est suivre les flèches.
:::

:::recap refs=P1,K03/2,K29/1 titre="Des vitesses"
:::

## Les routes droites {#S3}

:::carte ref=K06/1 kp=MATH-204.C6:directions figure=directions lire=prop-directe titre="Quand la flèche suit la route"
Presque partout, les flèches font tourner. Sur deux droites, non.
:::

:::estompe ref=K08 kp=MATH-204.C6:directions montrer=0 titre="Trouver les deux valeurs"
**L'idée** : une somme, un produit, puis un second degré.
--- etape but="La somme" ---
$-6 - 5 = -11$.
--- etape but="Le produit" ---
$30 - 6 = 24$.
--- etape but="Les valeurs" ---
$(\lambda + 3)(\lambda + 8) = 0$ : $-3$ et $-8$.
:::

:::carte ref=K07/1 kp=MATH-204.C6:directions titre="La deuxième est gratuite"
Tu en connais une. Une soustraction donne l'autre.
:::

:::carte ref=K09/1 kp=MATH-204.C6:directions titre="Une seule équation"
Sur une route droite, tout redevient simple.
:::

:::recap refs=P2,K06/2,K07/3 titre="Valeurs propres"
:::

## Partir d'ailleurs {#S4}

:::manipuler modele=combinaison ux=1 uy=1 vx=1 vy=-2 wx=5 wy=-1 a=0 a_min=-1 a_max=5 a_pas=1 b=0 b_min=-1 b_max=4 b_pas=1 ref=K17 kp=MATH-204.C6:solution titre="Démonter le départ"
Atteins la cible avec les deux flèches.
--- apres ---
Tout départ est un **mélange** des deux routes droites. Ensuite, chaque morceau vit sa vie, à sa vitesse.
:::

:::estompe ref=K10 kp=MATH-204.C6:solution montrer=0 titre="Le voyage complet"
**L'idée** : couper le départ, faire vieillir chaque part, rassembler.
--- etape but="La seconde part" ---
$(a + b) - (a - 2b) = 3b = 6$.
--- etape but="La première" ---
$a = 7 - 2 = 5$.
--- etape but="Une seconde plus tard" ---
$5e^{-2} + 2e^{-5} \approx 0{,}69$.
:::

:::piege ref=K12 kp=MATH-204.C6:solution confiance=oui titre="Par où arrive-t-on ?"
$-5$ est plus grand que $-2$ en taille. Il devrait gagner, non ?
--- apres ---
Quand tout s'éteint, c'est le plus **lent** qu'on voit en dernier. Comme la dernière braise d'un feu.
:::

:::carte ref=K13/1 kp=MATH-204.C6:solution titre="L'écart entre deux bassins"
Oublie $x$ et $y$. Regarde seulement leur différence.
:::

:::recap refs=P3,K11/1,K30/1 kp=MATH-204.C6:solution titre="Deux parts"
:::

## Le dessin d'un système {#S5}

:::classer ref=K14 kp=MATH-204.C6:portrait titre="Rentrer ou s'enfuir"
Deux valeurs propres, deux exponentielles.
:::

:::carte ref=K15/1 kp=MATH-204.C6:portrait figure=portraits lire=def-portrait titre="Le col, d'un coup d'œil"
Un seul nombre permet de le reconnaître.
:::

:::predire ref=K27 kp=MATH-204.C6:portrait titre="La rumeur"
Chacune, prise seule, est solide.
--- apres ---
Un système peut être instable alors que **chaque** morceau est stable. C'est toute la question du risque systémique.
:::

:::exemple ref=K26/1 kp=MATH-204.C6:portrait pourquoi_apres=3 titre="Du système au verdict"
Exemple : $\begin{pmatrix} 2 & 2 \\ 3 & 1 \end{pmatrix}$. À toi ensuite.
--- etape but="Somme et produit" ---
$2 + 1 = 3$ et $2 \times 1 - 2 \times 3 = -4$.
--- etape but="Le second degré" ---
$\lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1)$.
--- etape but="Le verdict" ---
$4$ et $-1$ : un col. Presque tout s'éloigne.
:::

:::recap refs=P4,K15/2,K28/1 titre="Col ou pas ?"
:::

## Quand ça tourne {#S6}

:::carte ref=K18 kp=MATH-204.C6:spirale lire=prop-spirale titre="Des nombres avec un i"
Une partie rapproche, l'autre fait tourner.
:::

:::classer ref=K19 kp=MATH-204.C6:spirale titre="Trois paires, trois dessins"
Regarde d'abord la partie **sans** $i$.
:::

:::carte ref=K20/1 kp=MATH-204.C6:spirale titre="La durée d'un tour"
La partie imaginaire est une vitesse de rotation.
:::

:::piege ref=K16/1 kp=MATH-204.C6:portrait confiance=oui titre="Tourne, ou ne tourne pas ?"
Somme négative, produit positif : tout rentre. Mais en tournant, ou pas ?
--- apres ---
Discriminant **négatif** : ça tourne. Positif : on rentre sans faire de tour.
:::

:::recap refs=P5,K21/1,K20/2 kp=MATH-204.C6:spirale titre="Tourner et s'approcher"
:::

## Un ressort est un système {#S7}

:::classer ref=K23 kp=MATH-204.C6:ordre titre="Remplir la matrice"
On donne un nom à la vitesse. C'est tout.
:::

:::carte ref=K22/1 kp=MATH-204.C6:ordre lire=prop-ordre titre="Position et vitesse"
Un point du plan : où est le ressort, et à quelle vitesse il va.
:::

:::piege ref=K24 kp=MATH-204.C6:ordre confiance=oui titre="Un air de déjà-vu"
Fais le calcul, même vite. Méfie-toi des signes.
--- apres ---
Les deux méthodes n'en sont qu'**une**. Les racines du chapitre 3 étaient des valeurs propres.
:::

:::recap refs=P6,K25/1,K22/2 titre="D'un langage à l'autre"
:::

## Comme en examen {#S8}

:::carte ref=K26/2 kp=MATH-204.C6:portrait titre="Sans aide"
Somme, produit, second degré.
:::

:::carte ref=K11/3 kp=MATH-204.C6:solution titre="Couper un départ"
Deux équations, deux inconnues.
:::

:::carte ref=K21/2 kp=MATH-204.C6:spirale titre="Après un tour complet"
Deux étapes : une durée, puis une exponentielle.
:::

:::carte ref=K28/2 kp=MATH-204.C6:portrait titre="Deux marchés jumeaux"
Le frein, ou la contagion : lequel gagne ?
:::

:::recap refs=K25/2,K13/2,K16/2 kp=MATH-204.C6:ordre titre="Trois calculs d'examen"
:::
