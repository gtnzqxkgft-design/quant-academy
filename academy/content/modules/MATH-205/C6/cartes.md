## Sept ponts {#S1}

:::mission ref=K01 kp=MATH-205.C6:euler retour=S3 figure=ponts titre="La promenade impossible"
Le dimanche, toute la ville cherche. Personne ne trouve.
--- apres ---
En 1736, Euler efface la ville : il ne garde que des **points** et des **traits**. Un tel dessin s'appelle un **graphe**. La promenade est impossible, et tu sauras pourquoi à la section 3.
:::

:::predire ref=K02 kp=MATH-205.C6:degres titre="Neuf invités"
Tu peux dessiner. Mais tu n'y arriveras pas par hasard.
--- apres ---
Chaque lien a deux bouts : le nombre de bouts est toujours pair. Une seule idée, et des milliards de dessins éliminés.
:::

## Les bouts de chaque lien {#S2}

:::carte ref=K03/1 kp=MATH-205.C6:degres lire=prop-degres titre="Compter les bouts"
Le nombre de liens qui touchent un point s'appelle son **degré**.
:::

:::carte ref=K04/1 kp=MATH-205.C6:degres titre="Des lignes aériennes"
Chaque aéroport annonce fièrement ses liaisons.
:::

:::piege ref=K05 kp=MATH-205.C6:degres confiance=oui titre="Les impairs vont par deux"
Pense à la somme de tous les degrés.
--- apres ---
C'est le lemme des **poignées de main** : dans toute réunion, le nombre de gens qui ont serré un nombre impair de mains est pair.
:::

:::recap refs=P1,K06/1,K03/2 kp=MATH-205.C6:degres titre="Points et traits"
:::

## Sans lever le crayon {#S3}

:::carte ref=K08 kp=MATH-205.C6:euler figure=ponts titre="Retour à Königsberg"
Pose ton doigt sur un quartier, et compte.
:::

:::predire ref=K07 kp=MATH-205.C6:euler figure=enveloppe titre="L'enveloppe"
Essaie sur un papier, en partant de plusieurs endroits.
--- apres ---
Zéro point impair : on part d'où l'on veut, et on y revient. Deux points impairs : on part de l'un, on finit à l'autre. Plus de deux : impossible.
:::

:::carte ref=K09 kp=MATH-205.C6:euler lire=prop-euler titre="Entrer, sortir"
Imagine que tu traverses un rond-point.
:::

:::carte ref=K10/1 kp=MATH-205.C6:euler titre="Combien de traits de crayon ?"
Quand un seul trait ne suffit pas.
:::

:::recap refs=P2,K10/2,K04/2 kp=MATH-205.C6:euler titre="Pair ou impair"
:::

## Le moins de routes possible {#S4}

:::predire ref=K12 kp=MATH-205.C6:arbres titre="Huit villages"
Chaque route coûte cher.
--- apres ---
Un réseau relié, sans aucune boucle, s'appelle un **arbre**. Il n'a rien de trop : coupe un lien, et il se sépare en deux.
:::

:::carte ref=K13/1 kp=MATH-205.C6:arbres lire=prop-arbre titre="Une de moins"
Un premier sommet, puis chaque nouveau vient avec son arête.
:::

:::exemple ref=K14/1 kp=MATH-205.C6:arbres pourquoi_apres=2 titre="Couper sans isoler"
Exemple : $5$ villes et $8$ lignes. Combien sont en trop ?
--- etape but="Le strict minimum" ---
$5$ villes : un arbre de $4$ lignes suffit.
--- etape but="Ce qui dépasse" ---
$8 - 4 = 4$ lignes peuvent être coupées.
--- etape but="Attention" ---
Pas n'importe lesquelles : il faut casser une boucle à chaque fois.
:::

:::carte ref=K15 kp=MATH-205.C6:arbres titre="La preuve par la feuille"
On retire une feuille, comme on enlève un domino.
:::

:::piege ref=K16 kp=MATH-205.C6:arbres confiance=oui titre="Le bon compte suffit-il ?"
Dix sommets, neuf arêtes.
--- apres ---
Une règle et son inverse sont deux affirmations différentes. Il faut le bon compte **et** un seul morceau.
:::

:::estompe ref=K17 kp=MATH-205.C6:arbres montrer=0 figure=couts titre="Le réseau le moins cher"
**L'idée** : prendre d'abord ce qui coûte le moins.
--- etape but="Combien de routes ?" ---
$5 - 1 = 4$.
--- etape but="La première refusée" ---
A–C, à $3$ : elle fermerait la boucle A, B, C.
--- etape but="Le total" ---
$1 + 2 + 2 + 4 = 9$.
:::

:::recap refs=P3,K13/2,K14/2 kp=MATH-205.C6:arbres titre="Arbres"
:::

## Le trajet le plus court {#S5}

:::carte ref=K18 kp=MATH-205.C6:chemins figure=villes titre="De A à D"
Ton téléphone résout ce problème des dizaines de fois par trajet.
:::

:::manipuler modele=fonction famille=affine m=1 p=5 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=16 nom_x="péage (€)" nom_y="coût (€)" niveau=9 sans=formule,racines masquer=antecedent ref=K19 kp=MATH-205.C6:chemins titre="Quand le détour gagne"
Le meilleur trajet peut changer d'un seul coup.
--- apres ---
Un euro de plus, et tout le monde passe par la nationale. Voilà pourquoi un petit péage peut vider une autoroute.
:::

:::piege ref=K20 kp=MATH-205.C6:chemins confiance=oui titre="Moins d'étapes"
Deux correspondances, ou aucune ?
--- apres ---
Court en **étapes** et court en **temps** sont deux questions. Choisis d'abord ce que tu mesures.
:::

:::estompe ref=K21 kp=MATH-205.C6:chemins montrer=0 titre="De proche en proche"
**L'idée** : un bon trajet est fait de bons morceaux.
--- etape but="La plus proche" ---
E, à $3$ heures.
--- etape but="Se servir de E" ---
F, par E : $3 + 2 = 5$.
--- etape but="Se servir de F" ---
G, par F : $5 + 4 = 9$.
:::

:::carte ref=K22/1 kp=MATH-205.C6:chemins titre="La rumeur"
Tour après tour, elle va de plus en plus vite.
:::

:::recap refs=P4,K22/2 kp=MATH-205.C6:chemins titre="Chemins"
:::

## Un réseau dans un tableau {#S6}

:::predire ref=K23 kp=MATH-205.C6:matrice figure=reseau titre="Aller et revenir"
Deux étapes, et tu dois être rentré.
--- apres ---
On vient de compter des trajets avec le doigt. Un ordinateur le fait avec un **tableau** de zéros et de uns.
:::

:::carte ref=K24/1 kp=MATH-205.C6:matrice lire=def-matrice titre="Lire une ligne"
Une ligne et une colonne par ville.
:::

:::carte ref=K25 kp=MATH-205.C6:matrice lire=prop-puissance titre="Multiplier, c'est voyager"
Prends une ligne, prends une colonne, multiplie deux à deux.
:::

:::carte ref=K26 kp=MATH-205.C6:matrice titre="Sens unique"
Tous les liens ne vont pas dans les deux sens.
:::

:::recap refs=P5,K24/2 kp=MATH-205.C6:matrice titre="Tableaux"
:::

## Des couleurs pour un planning {#S7}

:::predire ref=K27 kp=MATH-205.C6:couleurs figure=examens titre="Cinq examens"
L'école veut finir le plus tôt possible.
--- apres ---
On appelle cela **colorier** un graphe. Planning, fréquences radio, places d'un avion : c'est le même problème.
:::

:::carte ref=K28/1 kp=MATH-205.C6:couleurs lire=def-couleurs titre="La table ronde"
Commence à colorier, et fais le tour.
:::

:::carte ref=K29/1 kp=MATH-205.C6:couleurs titre="Une garantie"
Même si tu les places dans le désordre.
:::

:::piege ref=K30 kp=MATH-205.C6:couleurs confiance=oui titre="Quatre couleurs"
Un résultat célèbre, prouvé en 1976 avec l'aide d'un ordinateur.
--- apres ---
Le théorème parle de cartes, c'est-à-dire de graphes que l'on dessine **sans croiser** les traits. Lis toujours à quoi un théorème s'applique.
:::

:::recap refs=P6,K28/2,K29/2 kp=MATH-205.C6:couleurs titre="Couleurs"
:::

## Comme en examen {#S8}

:::carte ref=K11 kp=MATH-205.C6:euler figure=ponts titre="Le huitième pont"
Le maire a de l'argent pour un pont, un seul.
:::

:::carte ref=K10/3 kp=MATH-205.C6:euler titre="Encore des traits"
Chaque trait de crayon a deux extrémités.
:::

:::carte ref=K14/3 kp=MATH-205.C6:arbres titre="Des lignes en trop"
Pars du minimum.
:::

:::carte ref=K06/2 kp=MATH-205.C6:degres titre="Tous reliés pareil"
Les prises d'abord, les câbles ensuite.
:::

:::recap refs=K22/3,K29/3,K24/3 kp=MATH-205.C6:chemins titre="Trois questions courtes"
:::
