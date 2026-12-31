## Le plan posé par terre {#S1}

:::mission ref=K01 kp=MATH-305.C5:contracte retour=S2 titre="Un plan dans l'herbe"
Le vent a fait tomber le plan. Il est à l'envers du nord, un peu de travers, et une fourmi le traverse.
--- apres ---
**Une machine qui rapproche tout le monde laisse exactement un point à sa place.** Ce théorème tient en une page, et il prouve d'un coup l'existence de solutions d'équations, la convergence d'algorithmes d'intelligence artificielle, et l'unicité de trajectoires en physique.
:::

:::predire ref=K02 kp=MATH-305.C5:banach titre="Cent fois la même touche"
Prends vraiment une calculatrice, si tu en as une. Mets-la en radians. Le doigt sur cos.
--- apres ---
**Répéter, c'est chercher.** Quand la machine rapproche les points, la répétition trouve toute seule la solution. On n'a pas eu besoin de savoir résoudre $\cos x = x$ : personne ne sait l'écrire avec une formule simple.
:::

## Rapprocher à coup sûr {#S2}

:::estompe ref=K03 kp=MATH-305.C5:contracte montrer=0 titre="Moitié moins loin"
**L'idée** : fais passer deux nombres dans la machine, et compare.
--- etape but="Deux nombres" ---
Calcule chaque image, puis leur écart.
--- etape but="Le rapport" ---
Écart d'arrivée, divisé par écart de départ.
--- etape but="Celui qui ne bouge pas" ---
Il doit être égal à sa propre image.
:::

:::piege ref=K04 kp=MATH-305.C5:contracte confiance=oui titre="Rapprocher, un peu"
Il a vérifié sur dix couples de points. Chaque fois, ils se sont rapprochés.
--- apres ---
**« Plus petit que 1 » et « au plus 0,99 » ne disent pas la même chose.** Dans le premier cas, le rapport peut glisser vers 1 sans fin, et la suite s'enfuir. La nuance paraît minuscule. C'est elle qui porte le théorème.
:::

:::exemple ref=K05/3 kp=MATH-305.C5:contracte pourquoi_apres=1 titre="Un rapport de 0,8"
$f(x) = 0{,}8x + 3$. Où est le point qui ne bouge pas ?
--- etape but="Écrire" ---
$x = 0{,}8x + 3$, donc $0{,}2x = 3$.
--- etape but="Résoudre" ---
$x = 15$. En changeant d'origine, $f$ devient simplement « multiplier par 0,8 l'écart à 15 ». Un crédit qui se rembourse, un stock qui se renouvelle, un médicament pris chaque jour : tous ont cette forme.
:::

:::carte ref=K06 kp=MATH-305.C5:contracte lire=def-contraction titre="Lire le rapport sur la dérivée"
Vérifier tous les couples de points prendrait l'éternité. Il y a plus rapide.
:::

:::predire ref=K07 kp=MATH-305.C5:contracte titre="Une photo dans la photo"
Tu l'as sans doute déjà fait devant deux miroirs. L'image s'enfonce, et rétrécit.
--- apres ---
**Des images emboîtées dont la taille tend vers zéro ne laissent qu'un point commun.** On peut d'ailleurs démontrer le théorème de cette façon, sans parler de suite.
:::

:::carte ref=K08 kp=MATH-305.C5:contracte titre="L'une après l'autre"
Deux machines à la file. Chacune rapproche, à sa façon.
:::

:::recap refs=P1,K05/1 kp=MATH-305.C5:contracte titre="Celui qui ne bouge pas"
:::

## Un point, et un seul {#S3}

:::carte ref=K09 kp=MATH-305.C5:banach lire=prop-banach titre="Deux à la fois ?"
Suppose qu'il y en ait deux. Fais-les passer dans la machine, et mesure.
:::

:::estompe ref=K10 kp=MATH-305.C5:banach montrer=0 titre="Combien de chemin encore ?"
**L'idée** : le premier pas te dit tout. Les suivants sont au plus la moitié, puis le quart…
--- etape but="Depuis le départ" ---
Une somme géométrique infinie.
--- etape but="Après trois étapes" ---
Le chemin restant est divisé par deux à chaque fois.
--- etape but="Jusqu'à la précision voulue" ---
8, 4, 2, 1… Compte sur tes doigts.
:::

:::piege ref=K11 kp=MATH-305.C5:banach confiance=oui titre="Le point qui manque"
L'équation se résout de tête. Un peu trop vite, peut-être.
--- apres ---
**Trois vérifications avant d'utiliser le théorème** : l'espace est complet, la machine n'en fait pas sortir, le rapport est plus petit que 1. La deuxième est celle que l'on oublie.
:::

:::exemple ref=K12/3 kp=MATH-305.C5:banach pourquoi_apres=1 titre="Un rapport moins bon"
Rapport 0,75, premier pas de 2, deux étapes faites.
--- etape but="Depuis le départ" ---
$2 \div 0{,}25 = 8$ au plus.
--- etape but="Après deux étapes" ---
$8 \times 0{,}75^2 = 4{,}5$. Avec un rapport de 0,2, on serait déjà tout près. Le rapport compte bien plus que la qualité du point de départ.
:::

:::carte ref=K13 kp=MATH-305.C5:banach titre="Quand peut-on s'arrêter ?"
Le programme compte les étapes avant même de commencer. Une seule ligne manque.
:::

:::predire ref=K14 kp=MATH-305.C5:banach titre="Depuis l'autre bout du monde"
On remet tout à zéro, et l'on part d'un nombre absurde.
--- apres ---
**Une méthode qui oublie son point de départ se corrige toute seule.** Une erreur d'arrondi au milieu du calcul ne fait que changer de départ. C'est une qualité rare, et très recherchée.
:::

:::recap refs=P2,K12/1 kp=MATH-305.C5:banach titre="À quelle distance, au plus ?"
:::

## Décider en répétant {#S4}

:::predire ref=K15 kp=MATH-305.C5:bellman titre="Dix par an, sans fin"
Un bout de trottoir, un distributeur de boissons, et la même somme chaque année.
--- apres ---
**Demain ressemble à aujourd'hui : la valeur se contient elle-même.** Cette phrase étrange est une équation de point fixe. Elle sert à donner un prix à une action, à une machine, ou à une position aux échecs.
:::

:::estompe ref=K16 kp=MATH-305.C5:bellman montrer=0 titre="Partir de zéro"
**L'idée** : on commence avec une valeur fausse, et l'on applique la formule encore et encore.
--- etape but="Deux tours" ---
$v_1 = 10$. Et ensuite ?
--- etape but="Ce qui manque" ---
La vraie valeur est 100.
--- etape but="Un tour de plus" ---
Que fait l'écart, à chaque tour ?
:::

:::exemple ref=K17/3 kp=MATH-305.C5:bellman pourquoi_apres=1 titre="Deux ou cinq ?"
Chaque année, le même choix : 2 avec A, ou 5 avec B. Attendre multiplie par 0,8.
--- etape but="Que choisir ?" ---
5, chaque année. L'équation devient $v = 5 + 0{,}8v$.
--- etape but="La valeur" ---
$5 \div 0{,}2 = 25$. Ici, le choix était évident. Quand une décision change la situation du lendemain, il ne l'est plus, et le calcul par répétition devient indispensable.
:::

:::manipuler ref=K18 kp=MATH-305.C5:bellman modele=fonction famille=exponentielle u0=100 taux=-0.1 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=100 niveau=72.9 nom_x="tours" nom_y="écart restant" sans=formule masquer=antecedent titre="L'erreur qui fond"
Avance tour par tour. L'erreur baisse, sans se presser.
:::

:::carte ref=K19 kp=MATH-305.C5:bellman lire=prop-bellman titre="Le maximum n'éloigne pas"
Deux listes de nombres, proches ligne par ligne. Leurs champions sont-ils proches ?
:::

:::piege ref=K20 kp=MATH-305.C5:bellman confiance=oui titre="Le futur vaut le présent"
Son intention est généreuse. L'équation, elle, ne l'est pas du tout.
--- apres ---
**Un paramètre peut avoir deux rôles à la fois.** Celui-ci dit combien le futur compte, et il fait aussi exister la réponse. Avant de changer un réglage, demande toujours ce qu'il tient debout.
:::

:::recap refs=P3,K17/1 kp=MATH-305.C5:bellman titre="Une valeur qui se contient"
:::

## Construire une solution {#S5}

:::predire ref=K21 kp=MATH-305.C5:equadiff titre="Une machine à fonctions"
Jusqu'ici, on répétait sur des nombres. On va maintenant répéter sur des courbes entières.
--- apres ---
**Le théorème ne demande pas ce que sont les points.** Des nombres, des listes de valeurs, des fonctions : il suffit d'un espace complet. C'est pour cet instant que le chapitre 4 a été écrit.
:::

:::estompe ref=K22 kp=MATH-305.C5:equadiff montrer=0 titre="L'exponentielle, terme par terme"
**L'idée** : on intègre, on ajoute 1, et l'on recommence avec ce que l'on vient d'obtenir.
--- etape but="Un tour" ---
$1 + t$.
--- etape but="Deux tours" ---
Trois termes.
--- etape but="Un autre instant" ---
Le carré de 0,5, puis la moitié.
:::

:::carte ref=K23 kp=MATH-305.C5:equadiff lire=prop-cauchy-lipschitz titre="Pas à pas"
On demande toute la trajectoire. Le théorème répond : commençons par le premier dixième de seconde.
:::

:::exemple ref=K24/3 kp=MATH-305.C5:equadiff pourquoi_apres=1 titre="La plus longue durée"
Une pente d'au plus 2, et l'on accepte un facteur de 0,9.
--- etape but="L'équation" ---
$2 \times T = 0{,}9$.
--- etape but="La durée" ---
$T = 0{,}45$. Arrivé là, on repart du point atteint, pour une nouvelle durée de 0,45. Si la pente reste au plus 2 partout, on avance ainsi aussi loin que l'on veut.
:::

:::piege ref=K25 kp=MATH-305.C5:equadiff confiance=oui titre="Un seul avenir"
C'est l'idée que beaucoup se font de la physique : le présent décide de tout.
--- apres ---
**Un seul avenir, à condition que la pente ne soit pas trop raide.** L'hypothèse s'appelle « lipschitzienne ». Une fuite d'eau par un trou en donne un exemple célèbre : devant le seau vide, impossible de dire quand il s'est vidé.
:::

:::carte ref=K26 kp=MATH-305.C5:equadiff titre="Jusqu'à quand ?"
Plus elle est grande, plus elle grandit vite. Cela ne peut pas durer.
:::

:::recap refs=P4,K24/1 kp=MATH-305.C5:equadiff titre="Un facteur sous 1"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-305.C5:contracte titre="« Une contraction ? »"
Une définition courte. Il y a pourtant deux façons de la rater.
--- apres ---
**Dis d'abord l'espace, puis le rapport.** « D'un espace dans lui-même », sinon on ne peut pas répéter. « Un même rapport », sinon tout peut s'enfuir.
:::

:::carte ref=K28 kp=MATH-305.C5:banach titre="« Avec ses hypothèses »"
On te demande autant les conditions que la conclusion.
:::

:::piege ref=K29 kp=MATH-305.C5:bellman confiance=oui titre="« Comment apprend-il ? »"
Une question d'entretien en intelligence artificielle, posée à quelqu'un qui sort d'un cours de topologie. C'est la même réponse.
--- apres ---
**Relier deux domaines vaut plus que réciter l'un des deux.** Une seule phrase suffit : « Chaque tour est une contraction, l'erreur fond donc à coup sûr. »
:::

:::carte ref=K30 kp=MATH-305.C5:equadiff titre="« L'ordinateur le fait »"
L'objection est honnête. Elle mérite mieux qu'un haussement d'épaules.
:::

:::recap refs=K24/2 kp=MATH-305.C5:equadiff titre="Encore une durée"
:::
