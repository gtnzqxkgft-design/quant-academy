## Entre midi et minuit {#S1}

:::mission ref=K01 kp=MATH-305.C6:connexe retour=S2 titre="Zéro degré"
Personne n'a surveillé le thermomètre. Il reste deux nombres notés sur un carnet, et une question.
--- apres ---
**Une chose d'un seul morceau ne peut pas sauter par-dessus une valeur.** Ce chapitre donne un sens exact à « d'un seul morceau ». On en tire des zéros d'équations, des rencontres obligées, et une façon de prouver que deux formes sont vraiment différentes.
:::

:::predire ref=K02 kp=MATH-305.C6:intermediaire titre="De l'autre côté de la Terre"
Quelque part, il fait nuit et froid. Juste en face, de l'autre côté du globe, il fait peut-être exactement pareil.
--- apres ---
**La preuve dit que ces deux points existent, sans dire où ils sont.** C'est frustrant, et c'est très puissant : elle marche ce soir, demain, et sur toutes les planètes.
:::

## Impossible à couper en deux {#S2}

:::estompe ref=K03 kp=MATH-305.C6:connexe montrer=0 titre="Compter les morceaux"
**L'idée** : pose ton doigt sur un point, et avance sans jamais le lever.
--- etape but="Un point en moins" ---
Où faudrait-il sauter ?
--- etape but="Un raccord" ---
Le point du raccord est-il à quelqu'un ?
--- etape but="Un raccord manqué" ---
Et maintenant ?
:::

:::piege ref=K04 kp=MATH-305.C6:connexe confiance=oui titre="Presque collés"
Entre les deux, il n'y a qu'un point. Et un point, cela n'a pas d'épaisseur.
--- apres ---
**Pour couper, il n'y a pas besoin de distance.** Il suffit qu'aucun point d'un morceau ne soit au contact de l'autre. Le mot juste est « ouvert », et non « éloigné ».
:::

:::exemple ref=K05/3 kp=MATH-305.C6:connexe pourquoi_apres=1 titre="Cinq coupes, puis quatre"
Cinq points retirés d'une droite, quatre d'un cercle.
--- etape but="La droite" ---
6 morceaux : un de plus que de points.
--- etape but="Le cercle" ---
4 morceaux : autant que de points. En tout, 10. Une ficelle et un élastique ne réagissent pas pareil au premier coup de ciseaux. C'est déjà une preuve que ces deux formes sont différentes.
:::

:::carte ref=K06 kp=MATH-305.C6:connexe lire=def-connexe titre="Quel partage est interdit ?"
On peut toujours partager un ensemble en deux. Mais pas n'importe comment.
:::

:::predire ref=K07 kp=MATH-305.C6:connexe titre="Ouvert et fermé, encore"
Au chapitre 2, ces ensembles étaient des curiosités. Les revoilà, avec un rôle important.
--- apres ---
**Tout ou rien.** Dans un espace d'un seul morceau, une propriété « ouverte et fermée » est vraie partout dès qu'elle est vraie quelque part. Beaucoup de grandes preuves finissent ainsi.
:::

:::carte ref=K08 kp=MATH-305.C6:connexe titre="Des nombres entiers seulement"
Une fonction continue qui refuse les nombres à virgule. A-t-elle encore le droit de bouger ?
:::

:::recap refs=P1,K05/1 kp=MATH-305.C6:connexe titre="Ficelle et élastique"
:::

## Passer par toutes les valeurs {#S3}

:::carte ref=K09 kp=MATH-305.C6:intermediaire lire=prop-image titre="D'un morceau à l'autre"
On tord, on étire, on plie. On n'a pas le droit de déchirer.
:::

:::estompe ref=K10 kp=MATH-305.C6:intermediaire montrer=0 titre="Trois zéros sans formule"
**L'idée** : calcule quatre valeurs, et note seulement leur signe.
--- etape but="À gauche" ---
Attention au cube d'un nombre négatif.
--- etape but="Au milieu" ---
Une somme de trois petits nombres.
--- etape but="Le compte" ---
Range les signes de gauche à droite.
:::

:::piege ref=K11 kp=MATH-305.C6:intermediaire confiance=oui titre="Entre 2 et 5"
Il a bien appris son théorème. Il en a ajouté un petit bout.
--- apres ---
**« Au moins » n'est pas « seulement ».** Un théorème d'existence donne un minimum garanti. Tout ce qui dépasse est permis, tant que personne ne l'interdit.
:::

:::exemple ref=K12/3 kp=MATH-305.C6:intermediaire pourquoi_apres=1 titre="Cinq coupes"
Un intervalle de longueur 10, coupé cinq fois.
--- etape but="Le diviseur" ---
$2^5 = 32$.
--- etape but="La longueur" ---
$10 \div 32 = 0{,}3125$. Chaque coupe demande un seul calcul de signe. Vingt coupes de plus, et l'on connaît le zéro au cent-millième près. C'est la méthode que l'on choisit quand toutes les autres échouent.
:::

:::carte ref=K13 kp=MATH-305.C6:intermediaire titre="La bonne moitié"
On regarde deux signes. Un produit suffit pour savoir s'ils sont différents.
:::

:::predire ref=K14 kp=MATH-305.C6:intermediaire titre="Un point fixe sans contraction"
La fonction peut secouer le segment dans tous les sens. Elle n'a pas le droit d'en sortir.
--- apres ---
**C'est le théorème de Brouwer, dans le cas le plus simple.** Il est encore vrai pour un disque et pour une boule : remue ton café aussi longtemps que tu veux sans le déchirer, un point revient à sa place. La preuve est bien plus longue.
:::

:::recap refs=P2,K12/1 kp=MATH-305.C6:intermediaire titre="Couper, encore"
:::

## Aller d'un point à l'autre {#S4}

:::predire ref=K15 kp=MATH-305.C6:arcs titre="Un trou dans une grande feuille"
On perce une feuille avec la pointe d'une aiguille. Un crayon part d'un bord, et veut aller à l'autre.
--- apres ---
**Une dimension de plus, et l'on contourne.** Retiens ce contraste entre la droite et le plan. Il suffit à prouver que ces deux espaces n'ont pas la même forme.
:::

:::estompe ref=K16 kp=MATH-305.C6:arcs montrer=0 titre="Colorier le plan"
**L'idée** : trace d'abord ce qui est interdit, puis colorie ce qui reste.
--- etape but="Même signe" ---
Quels quarts du plan ?
--- etape but="Hors des axes" ---
Deux lignes interdites.
--- etape but="Hors du cercle" ---
Une ligne fermée sépare toujours un dedans et un dehors.
:::

:::exemple ref=K17/3 kp=MATH-305.C6:arcs pourquoi_apres=1 titre="Quatre coups de couteau"
Une pizza très grande, quatre coupes droites, toutes croisées.
--- etape but="Ajouter une droite" ---
La première ajoute 1 morceau, la deuxième 2, la troisième 3, la quatrième 4.
--- etape but="Additionner" ---
$1 + 1 + 2 + 3 + 4 = 11$. La réponse 16 vient facilement à l'esprit, car 1, 2, 4 commence comme les puissances de 2. Trois termes ne suffisent jamais pour deviner une suite.
:::

:::manipuler ref=K18 kp=MATH-305.C6:arcs modele=fonction famille=affine m=8 p=2 x=0 x_min=0 x_max=1 x_pas=0.1 y_min=0 y_max=12 niveau=6 nom_x="instant" nom_y="position" sans=formule masquer=antecedent titre="Suivre un chemin"
Avance dans le temps. Regarde où l'on est sur le chemin.
:::

:::carte ref=K19 kp=MATH-305.C6:arcs lire=prop-arcs titre="Un chemin interdit toute coupure"
On veut prouver qu'on ne peut pas couper. On suppose donc que quelqu'un y est arrivé.
:::

:::piege ref=K20 kp=MATH-305.C6:arcs confiance=oui titre="Une courbe qui s'affole"
Plus elle s'approche du bord, plus elle oscille vite. À la fin, elle ressemble à un mur.
--- apres ---
**Un seul morceau, et pourtant pas de route.** Cette courbe est dans tous les livres de topologie. Elle rappelle que l'intuition se trompe surtout au bord, là où une infinité de choses se passent en même temps.
:::

:::recap refs=P3,K17/1 kp=MATH-305.C6:arcs titre="Colorier, puis couper"
:::

## Dire que deux formes diffèrent {#S5}

:::predire ref=K21 kp=MATH-305.C6:invariants titre="Une ligne peut-elle devenir une nappe ?"
Les deux sont infinies. Les deux n'ont aucun bord. Il faudrait trouver une différence.
--- apres ---
**Retirer un point, et compter.** Une astuce d'une ligne règle une question sur une infinité de déformations possibles. Pour comparer le plan et l'espace, retirer un point ne suffit plus : il faut compter des boucles.
:::

:::estompe ref=K22 kp=MATH-305.C6:invariants montrer=0 titre="Trois formes, trois nombres"
**L'idée** : des bouts de ficelle, et une paire de ciseaux qui enlève un seul point.
--- etape but="Le segment" ---
Au milieu.
--- etape but="Le cercle" ---
Où que l'on coupe.
--- etape but="La croix" ---
Au centre.
:::

:::carte ref=K23 kp=MATH-305.C6:invariants lire=def-homeo titre="Recourber sans coller"
Un bout de fil de fer. On le plie presque en rond. Presque.
:::

:::exemple ref=K24/3 kp=MATH-305.C6:invariants pourquoi_apres=1 titre="Une étoile à trois branches"
On retire le centre, et un point au milieu d'une branche.
--- etape but="Le centre" ---
3 branches séparées.
--- etape but="Une branche de plus" ---
Elle se coupe en deux : 4 morceaux. Le centre est le seul point qui donne 3 morceaux d'un coup. Toute déformation doit donc envoyer un centre sur un centre : une étoile à trois branches ne devient jamais une étoile à quatre.
:::

:::piege ref=K25 kp=MATH-305.C6:invariants confiance=oui titre="Même nombre, même forme ?"
Il a trouvé un nombre qui ne change pas. Il voudrait lui faire dire un peu plus.
--- apres ---
**Un invariant sépare, il ne réunit pas.** Deux personnes de groupes sanguins différents ne sont pas la même personne. Deux personnes du même groupe, cela ne prouve rien.
:::

:::carte ref=K26 kp=MATH-305.C6:invariants titre="La tasse et l'anneau"
La plaisanterie la plus connue des mathématiciens. Elle est exacte.
:::

:::recap refs=P4,K24/1 kp=MATH-305.C6:invariants titre="Retirer, puis compter"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-305.C6:connexe titre="« D'un seul morceau ? »"
Tout le monde comprend l'image. On attend la définition.
--- apres ---
**Donne les deux formes de la définition.** La première se comprend, la seconde s'utilise. Les relier en une phrase montre que tu les as vraiment comprises.
:::

:::carte ref=K28 kp=MATH-305.C6:intermediaire titre="« En une phrase »"
Un théorème de première année. Avec ce chapitre, il tient sur une ligne.
:::

:::piege ref=K29 kp=MATH-305.C6:arcs confiance=oui titre="« Montrez-le »"
C'est tellement évident que l'on ne sait pas quoi dire. C'est bien le problème.
--- apres ---
**Pour montrer qu'un ensemble est connexe, construis un chemin.** C'est la méthode la plus simple, et elle suffit dans presque tous les cas.
:::

:::carte ref=K30 kp=MATH-305.C6:invariants titre="« À quoi ça sert ? »"
La dernière question du module. Elle vaut pour toutes les mathématiques.
:::

:::recap refs=K24/2 kp=MATH-305.C6:invariants titre="Une étoile à six branches"
:::
