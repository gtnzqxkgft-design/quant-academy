## Un jardin sans clôture {#S1}

:::mission ref=K01 kp=MATH-305.C2:ouvert retour=S2 titre="À un millimètre"
Le propriétaire a été clair : la clôture est au voisin, le jardin est à toi. Tu avances vers elle, sans jamais la toucher.
--- apres ---
**Tant que la limite n'est pas à toi, il te reste de la place.** Cette idée simple suffit à refaire toute la théorie des limites et de la continuité, sans une seule formule de distance. Il faudra juste apprendre à lire les bords.
:::

:::predire ref=K02 kp=MATH-305.C2:ferme titre="Le plus grand"
On te demande un nombre. Tu en proposes un. On t'en donne aussitôt un plus grand.
--- apres ---
**Une limite qui n'est pas atteinte manque à l'ensemble.** C'est l'autre moitié du chapitre : repérer ce qui s'échappe, et décider si l'on ferme la porte.
:::

## De la place tout autour {#S2}

:::estompe ref=K03 kp=MATH-305.C2:ouvert montrer=0 titre="La plus grande boule"
**L'idée** : gonfle un ballon autour du point. Il s'arrête au premier mur.
--- etape but="Au large" ---
Deux murs. Lequel est touché en premier ?
--- etape but="Près du bord" ---
Le ballon est petit. Il existe quand même.
--- etape but="Tout près" ---
Fais la soustraction calmement.
:::

:::piege ref=K04 kp=MATH-305.C2:ouvert confiance=oui titre="Un millionième"
Son doigt est posé sur le bord du dessin. À cette échelle, il n'y a vraiment plus de place.
--- apres ---
**Un dessin a une épaisseur, un nombre n'en a pas.** L'ordre des mots compte : on donne d'abord le point, et l'on choisit ensuite le rayon. Dans l'autre sens, la définition serait impossible à satisfaire.
:::

:::exemple ref=K05/3 kp=MATH-305.C2:ouvert pourquoi_apres=1 titre="Autour de zéro"
L'intervalle va de $-3$ à 4, sans ses bornes.
--- etape but="Deux distances" ---
$0 - (-3) = 3$ d'un côté, $4 - 0 = 4$ de l'autre.
--- etape but="La plus petite" ---
3. La boule $]-3 ; 3[$ tient dedans. Avec 4, elle dépasserait à gauche. Pour prouver qu'un ensemble est ouvert, on fait ce calcul pour un point quelconque, avec des lettres.
:::

:::carte ref=K06 kp=MATH-305.C2:ouvert lire=def-ouvert titre="Avec la clôture"
Cette fois, la clôture est comprise dans le prix. Quelque chose vient de changer.
:::

:::predire ref=K07 kp=MATH-305.C2:ouvert titre="Mille jardins"
On abat les murs entre des centaines de jardins sans clôture.
--- apres ---
**Réunir ne retire jamais de place à personne.** On garde donc une seule règle pour les réunions, sans limite de nombre. Pour les parties communes, il faudra être plus prudent.
:::

:::carte ref=K08 kp=MATH-305.C2:ouvert titre="Un point tout seul"
Il n'a pas de voisin proche. Est-ce un problème, ou une chance ?
:::

:::recap refs=P1,K05/1 kp=MATH-305.C2:ouvert titre="Le premier mur"
:::

## Personne ne s'échappe {#S3}

:::carte ref=K09 kp=MATH-305.C2:ferme lire=def-ferme titre="Un demi, un tiers, un quart"
Une file de nombres avance vers la sortie, de plus en plus lentement.
:::

:::classer ref=K10 kp=MATH-305.C2:ferme titre="Ouvert, fermé, les deux, aucun"
Deux questions pour chacun : y a-t-il de la place partout ? Une suite peut-elle s'échapper ?
:::

:::piege ref=K11 kp=MATH-305.C2:ferme confiance=oui titre="Comme une porte"
Il a trouvé un raccourci : une seule question au lieu de deux.
--- apres ---
**« Pas ouvert » ne donne jamais « fermé ».** Ce qui est vrai, c'est que le **complémentaire** d'un ouvert est fermé, et inversement. Le complémentaire, c'est tout ce qui reste quand on retire l'ensemble.
:::

:::exemple ref=K12/3 kp=MATH-305.C2:ferme pourquoi_apres=1 titre="La place vide"
$x_n = \frac{5n + 1}{4n + 1}$ : 1,2 puis 1,2222… puis 1,2307…
--- etape but="Loin dans la suite" ---
Les 1 ne pèsent plus rien : on compare $5n$ et $4n$.
--- etape but="La limite" ---
$5 \div 4 = 1{,}25$, qui n'est jamais atteint. On l'ajoute, et l'ensemble devient fermé. Les termes sont tous plus petits que 1,25 : la porte était au bout, à droite.
:::

:::carte ref=K13 kp=MATH-305.C2:ferme titre="De plus en plus étroit"
Des intervalles emboîtés, comme des poupées. Que garde-t-on, quand on veut être dans tous ?
:::

:::predire ref=K14 kp=MATH-305.C2:ferme titre="Dans tous à la fois"
Le premier est large, le centième est fin comme un cheveu. Et il y en a encore après.
--- apres ---
**Un nombre fini d'ouverts, et tout va bien. Une infinité, et tout peut arriver.** Pour les fermés, c'est exactement l'inverse. Retiens un seul des deux cas : l'autre s'obtient en passant au complémentaire.
:::

:::recap refs=P2,K12/1 kp=MATH-305.C2:ferme titre="Ce qui manque"
:::

## Tout contre l'ensemble {#S4}

:::predire ref=K15 kp=MATH-305.C2:adherence titre="Fermer la porte"
On fait le tour de l'intervalle, et l'on ramasse tout ce que ses suites touchaient presque.
--- apres ---
**Trois ensembles entourent chaque ensemble** : son intérieur, plus petit ; son adhérence, plus grande ; et entre les deux, son bord.
:::

:::estompe ref=K16 kp=MATH-305.C2:adherence montrer=0 titre="Un segment et un point"
**L'idée** : fais un dessin. Un trait plein, un rond vide en 1, un point noir en 3.
--- etape but="Le bord" ---
Autour de chaque point, y a-t-il à la fois du dedans et du dehors ?
--- etape but="Une distance" ---
Deux morceaux. Lequel est le plus près ?
--- etape but="Le rond vide" ---
Il n'est pas dedans. Est-il loin pour autant ?
:::

:::exemple ref=K17/3 kp=MATH-305.C2:adherence pourquoi_apres=1 titre="Vers un disque"
Le point $(8 ; 15)$, et un disque ouvert de rayon 2 autour de l'origine.
--- etape but="Au centre" ---
$8^2 + 15^2 = 289$, donc 17.
--- etape but="Au disque" ---
$17 - 2 = 15$. Aucun point du disque n'est exactement à 15, puisque le bord n'y est pas. La distance est une **borne inférieure** : on s'en approche, sans toujours l'atteindre.
:::

:::manipuler ref=K18 kp=MATH-305.C2:adherence modele=fonction famille=affine m=1 p=-3 x=3 x_min=3 x_max=12 x_pas=1 y_min=0 y_max=9 niveau=4 nom_x="position" nom_y="distance au jardin" sans=formule masquer=antecedent titre="S'éloigner du jardin"
Avance le promeneur. Regarde la distance au jardin grandir.
:::

:::carte ref=K19 kp=MATH-305.C2:adherence lire=prop-distance titre="Fabriquer une suite"
On n'a pas de suite. On a seulement une distance nulle. Il va falloir la construire.
:::

:::piege ref=K20 kp=MATH-305.C2:adherence confiance=oui titre="Des trous partout"
Elle pense à $\pi$, à la racine de 2, à tous ces nombres qui refusent de s'écrire simplement.
--- apres ---
**Être dehors n'est pas être loin.** Les fractions laissent passer une infinité de nombres, et n'en laissent aucun s'éloigner. C'est ce qui permet à une machine de calculer avec des fractions, et de tomber assez près.
:::

:::recap refs=P3,K17/1 kp=MATH-305.C2:adherence titre="Au plus près"
:::

## La continuité sans epsilon {#S5}

:::predire ref=K21 kp=MATH-305.C2:continuite titre="Le carré d'un ouvert"
On fait passer un intervalle sans bord dans une fonction toute lisse.
--- apres ---
**Suivre la flèche ne dit rien. La remonter dit tout.** On choisit une cible à l'arrivée, et l'on demande : d'où pouvait-on partir ?
:::

:::estompe ref=K22 kp=MATH-305.C2:continuite montrer=0 titre="D'où pouvait-on partir ?"
**L'idée** : trace la courbe du carré, et une bande horizontale entre 4 et 9.
--- etape but="Vers la droite" ---
Où la courbe sort-elle de la bande ?
--- etape but="Les morceaux" ---
La courbe est symétrique.
--- etape but="La longueur" ---
Ajoute les morceaux.
:::

:::carte ref=K23 kp=MATH-305.C2:continuite lire=def-continue titre="Une phrase plus courte"
Pour toute marge, il existe un écart, tel que pour tout point… Respire. On peut faire plus court.
:::

:::exemple ref=K24/3 kp=MATH-305.C2:continuite pourquoi_apres=1 titre="Une pente de 5"
$f(x) = 5x + 2$, et une cible de 1 à 11.
--- etape but="La cible" ---
Longueur : $11 - 1 = 10$.
--- etape but="Le départ" ---
$10 \div 5 = 2$. En détail : $-0{,}2 < x < 1{,}8$. Plus la pente est forte, plus il faut viser juste au départ. C'est le delta de l'ancienne définition, qui a simplement changé de nom.
:::

:::piege ref=K25 kp=MATH-305.C2:continuite confiance=oui titre="Et les fermés ?"
Il cherche une phrase symétrique, bien jolie. Elle sonne très juste.
--- apres ---
**Avec les départs, tout marche : les départs d'un fermé forment un fermé.** Avec les arrivées, rien n'est garanti. Il existe pourtant des ensembles dont l'image est toujours fermée. Ils méritent un chapitre à eux seuls.
:::

:::carte ref=K26 kp=MATH-305.C2:continuite titre="Égales sur les fractions"
Quelqu'un a vérifié l'égalité sur toutes les fractions. Il est fatigué. A-t-il fini ?
:::

:::recap refs=P4,K24/1 kp=MATH-305.C2:continuite titre="Remonter la flèche"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-305.C2:ouvert titre="« Une boule ouverte est ouverte »"
La phrase fait sourire. La démonstration, elle, est attendue.
--- apres ---
**Le bon geste : nommer un point, puis nommer la place qui lui reste.** Une fois ces deux objets écrits, l'inégalité triangulaire termine toute seule.
:::

:::carte ref=K28 kp=MATH-305.C2:ferme titre="« Les deux à la fois ? »"
Une question courte, posée avec un petit sourire.
:::

:::piege ref=K29 kp=MATH-305.C2:adherence confiance=oui titre="« Dense, ça veut dire quoi ? »"
Le mot existe aussi dans la vie courante. C'est bien là le danger.
--- apres ---
**Un mot de tous les jours, en maths, a toujours une définition à lui.** Donne-la d'abord. L'exemple vient après.
:::

:::carte ref=K30 kp=MATH-305.C2:continuite titre="« Pourquoi changer ? »"
L'ancienne définition a deux siècles, et elle n'a jamais failli.
:::

:::recap refs=K24/2 kp=MATH-305.C2:continuite titre="Encore une cible"
:::
