## Le taxi et l'oiseau {#S1}

:::mission ref=K01 kp=MATH-305.C1:regles retour=S2 titre="Une ville en damier"
Un oiseau et un taxi partent du même coin, vers le même coin. Le taxi arrive avec plus de kilomètres au compteur.
--- apres ---
**Il y a plusieurs façons justes de mesurer un même trajet.** Les mathématiciens n'en ont choisi aucune : ils ont écrit trois règles, et tout ce qui les respecte s'appelle une distance. Ce chapitre part de ces trois règles, et finit par mesurer l'écart entre deux courbes.
:::

:::predire ref=K02 kp=MATH-305.C1:choix titre="Port et pont"
Un correcteur souligne un mot en rouge, et en propose un autre tout proche. Proche comment ?
--- apres ---
**On mesure tout ce que l'on sait comparer** : des mots, des courbes, des images. Dès que les trois règles sont là, tous les théorèmes suivent, sans refaire une seule preuve.
:::

## Trois règles, pas une de plus {#S2}

:::estompe ref=K03 kp=MATH-305.C1:regles montrer=0 titre="Un détour par B"
**L'idée** : un écart dans un sens, un écart dans l'autre. On ajoute.
--- etape but="Le premier morceau" ---
De A à B.
--- etape but="Le deuxième morceau" ---
De B à C. Les écarts n'ont pas de signe.
--- etape but="Le trajet direct" ---
Et maintenant, sans passer par B.
:::

:::piege ref=K04 kp=MATH-305.C1:regles confiance=oui titre="Le carré de l'écart"
Il a vérifié trois propriétés, et il a posé son stylo.
--- apres ---
**La règle du détour est celle qui casse le plus souvent.** C'est elle qu'il faut tester en premier, avec trois points faciles : 0, 1 et 2 suffisent presque toujours.
:::

:::exemple ref=K05/3 kp=MATH-305.C1:regles pourquoi_apres=1 titre="Au plus près"
On connaît deux côtés d'un triangle, 15 et 7. Que peut-on dire du troisième ?
--- etape but="Écrire le détour" ---
De A à B, en passant par C : $15 \le d(A,C) + 7$.
--- etape but="Conclure" ---
$d(A,C) \ge 8$. La règle du détour donne aussi une borne par le bas. On l'appelle souvent la deuxième inégalité triangulaire, et elle sert autant que la première.
:::

:::carte ref=K06 kp=MATH-305.C1:regles lire=def-distance titre="La colline"
Deux villages, une seule route, et des cyclistes qui n'ont pas tous le même visage à l'arrivée.
:::

:::predire ref=K07 kp=MATH-305.C1:regles titre="Zéro ou un"
La distance la plus paresseuse du monde. Elle ne connaît que deux réponses.
--- apres ---
**On l'appelle la distance discrète.** Garde-la dans ta poche. Chaque fois que quelqu'un dira « c'est évident, il suffit de faire un dessin », essaie-la.
:::

:::carte ref=K08 kp=MATH-305.C1:regles titre="Un seul point de contrôle"
Deux coureurs sont côte à côte sur la ligne de départ. Peut-on dire que c'est la même personne ?
:::

:::recap refs=P1,K05/1 kp=MATH-305.C1:regles titre="Avec et contre le détour"
:::

## Le taxi, l'oiseau et le roi {#S3}

:::carte ref=K09 kp=MATH-305.C1:choix lire=def-trois titre="Le roi traverse l'échiquier"
Il n'est pas rapide, mais il sait marcher en biais. Cela change tout.
:::

:::estompe ref=K10 kp=MATH-305.C1:choix montrer=0 titre="Trois voyageurs"
**L'idée** : toujours les deux mêmes écarts, 5 et 12. Seule la façon de les résumer change.
--- etape but="Le taxi" ---
Il suit les rues.
--- etape but="L'oiseau" ---
Il vole tout droit.
--- etape but="Le roi" ---
Il avance en biais tant qu'il peut.
:::

:::piege ref=K11 kp=MATH-305.C1:choix confiance=oui titre="La vraie distance"
C'est celle de l'école, celle de la règle en plastique. Les autres auraient l'air de jeux.
--- apres ---
**Une distance n'est ni vraie ni fausse : elle convient, ou non.** La question utile est : « Qui se déplace, et comment ? » Ou bien : « Quelle erreur me ferait le plus de mal ? »
:::

:::exemple ref=K12/3 kp=MATH-305.C1:choix pourquoi_apres=1 titre="L'écart entre deux droites"
Deux fonctions sur $[0 ; 1]$ : $6x + 1$ et $3x$. Imagine-les dessinées.
--- etape but="La différence" ---
$3x + 1$ : elle grandit avec $x$.
--- etape but="Le plus grand écart" ---
En $x = 1$ : 4. On a mesuré la distance entre deux **fonctions** avec un seul nombre. Les points de notre espace sont maintenant des courbes entières.
:::

:::carte ref=K13 kp=MATH-305.C1:choix titre="Le roi en Python"
Deux écarts, et un seul mot pour les résumer. Lequel ?
:::

:::predire ref=K14 kp=MATH-305.C1:choix titre="Un jour de trop"
Trois cent soixante-quatre jours impeccables. Et un mardi de mars.
--- apres ---
**Choisir une distance, c'est choisir ce que l'on refuse de rater.** En intelligence artificielle, on appelle cela la fonction de perte. Deux modèles entraînés avec deux distances différentes n'apprennent pas la même chose.
:::

:::recap refs=P2,K12/1 kp=MATH-305.C1:choix titre="Taxi, puis courbes"
:::

## Dessiner une boule {#S4}

:::predire ref=K15 kp=MATH-305.C1:boules titre="Un kilomètre de taxi"
Prends une carte, un point rouge au milieu, et colorie tout ce que le taxi peut atteindre.
--- apres ---
**Une boule est l'ensemble des points assez proches du centre.** Rien dans la définition ne parle de rond. Sa forme raconte la distance qui l'a fabriquée.
:::

:::estompe ref=K16 kp=MATH-305.C1:boules montrer=0 titre="Compter les points d'une boule"
**L'idée** : prends du papier quadrillé. Commence par le centre, et avance par couches.
--- etape but="La boule du taxi" ---
Le centre, puis à une rue, puis à deux.
--- etape but="La boule du roi" ---
Combien de colonnes ? Combien de lignes ?
--- etape but="La boule discrète" ---
Où sont les voisins les plus proches ?
:::

:::exemple ref=K17/3 kp=MATH-305.C1:boules pourquoi_apres=1 titre="La plus petite, en croix"
Rayon 1, distance du taxi. Combien de points ?
--- etape but="Autour du centre" ---
Un pas à droite, à gauche, en haut, en bas : 4 points.
--- etape but="Avec le centre" ---
5, en forme de croix. La couche suivante en ajoute 8, puis 12, puis 16. Pour le roi, les couches sont deux fois plus fournies : 8, 16, 24.
:::

:::manipuler ref=K18 kp=MATH-305.C1:boules modele=fonction famille=affine m=2 p=0 x=1 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=16 niveau=10 nom_x="rayon" nom_y="côté du carré" sans=formule masquer=antecedent titre="Gonfler la boule du roi"
Augmente le rayon. Regarde le côté du carré grandir.
:::

:::carte ref=K19 kp=MATH-305.C1:boules lire=prop-disjointes titre="Deux boules qui s'évitent"
Une preuve sans dessin, qui marche partout à la fois.
:::

:::piege ref=K20 kp=MATH-305.C1:boules confiance=oui titre="Cinq fois plus grande"
Elle a dessiné deux cercles, l'un dans l'autre. C'est très convaincant.
--- apres ---
**Un dessin montre un cas, pas tous les cas.** On s'en sert pour deviner. Pour conclure, on revient aux trois règles, ou au contre-exemple paresseux.
:::

:::recap refs=P3,K17/1 kp=MATH-305.C1:boules titre="Côté, puis points"
:::

## Comparer deux longueurs {#S5}

:::predire ref=K21 kp=MATH-305.C1:normes titre="Doubler la flèche"
Une flèche deux fois plus grande devrait être deux fois plus longue. Cela semble la moindre des choses.
--- apres ---
**Une norme demande une règle de plus : elle suit les agrandissements.** Il faut donc un espace où l'on sait additionner et multiplier par un nombre. Entre des mots, il y a une distance, mais pas de norme.
:::

:::estompe ref=K22 kp=MATH-305.C1:normes montrer=0 titre="Trois, moins quatre"
**L'idée** : la longueur ne garde que les valeurs absolues.
--- etape but="La longueur" ---
Deux coordonnées, deux valeurs absolues.
--- etape but="Agrandir et retourner" ---
Multiplier par moins deux.
--- etape but="Un écart" ---
D'abord retrancher, ensuite mesurer.
:::

:::carte ref=K23 kp=MATH-305.C1:normes lire=def-equivalentes titre="Dix coordonnées"
Le roi annonce 3. Jusqu'où le taxi peut-il aller ?
:::

:::exemple ref=K24/3 kp=MATH-305.C1:normes pourquoi_apres=1 titre="Assez loin dans la suite"
Deux coordonnées, chacune au plus $10/k$. On veut une longueur d'au plus 0,25.
--- etape but="Additionner" ---
Au plus $20/k$.
--- etape but="Résoudre" ---
$k \ge 20 \div 0{,}25 = 80$. On a contrôlé une norme avec l'autre. Voilà tout l'intérêt de l'équivalence : elle transforme une question difficile en deux multiplications.
:::

:::piege ref=K25 kp=MATH-305.C1:normes confiance=oui titre="Et pour les fonctions ?"
La règle marche en dimension 2, en dimension 10, en dimension mille. Il est tentant de continuer.
--- apres ---
**La dimension infinie n'est pas une très grande dimension.** Les constantes s'y envolent, et des théorèmes bien connus tombent. C'est le sujet de la suite du module.
:::

:::carte ref=K26 kp=MATH-305.C1:normes titre="Presque rien, deux fois"
Le roi est presque arrivé. Le taxi peut-il être encore loin ?
:::

:::recap refs=P4,K24/1 kp=MATH-305.C1:normes titre="Du roi au taxi"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-305.C1:regles titre="« Donnez-moi les règles »"
La question paraît facile. On attend surtout de voir si tu en oublies une.
--- apres ---
**Dis chaque règle avec des mots, puis avec des symboles.** Puis donne un exemple qui n'est pas celui de l'école. Celui des mots plaît toujours.
:::

:::carte ref=K28 kp=MATH-305.C1:choix titre="« Deux courbes de température »"
La question a l'air de demander une formule. Elle demande d'abord un choix.
:::

:::piege ref=K29 kp=MATH-305.C1:boules confiance=oui titre="« Une boule est ronde »"
Il attend un oui ou un non, la craie à la main.
--- apres ---
**Quand une affirmation dépend d'un choix, commence par nommer le choix.** « Pour quelle distance ? » est une très bonne première phrase.
:::

:::carte ref=K30 kp=MATH-305.C1:normes titre="« À quoi ça sert ? »"
La question que tout le monde se pose tout bas. Autant avoir une réponse prête.
:::

:::recap refs=K24/2 kp=MATH-305.C1:normes titre="Encore une fois, assez loin"
:::
