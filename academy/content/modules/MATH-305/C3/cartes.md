## La mouche sur le banc {#S1}

:::mission ref=K01 kp=MATH-305.C3:extraire retour=S2 titre="Une infinité de visites"
Il fait chaud. Une mouche se pose sur le banc, repart, revient. Elle a l'éternité devant elle, et un mètre de bois.
--- apres ---
**Dans un espace fermé et borné, l'infini est obligé de s'accumuler quelque part.** Cette phrase s'appelle la compacité. Elle garantit qu'un maximum existe, qu'un meilleur plan existe, qu'une équation a une solution. Ce chapitre montre d'où elle vient, et où elle cesse d'être vraie.
:::

:::predire ref=K02 kp=MATH-305.C3:compact titre="Une route sans fin"
La même mouche, un autre jour, sur une route qui ne s'arrête jamais.
--- apres ---
**Il y a deux façons de s'enfuir : vers l'infini, ou par un trou.** « Borné » bouche la première. « Fermé » bouche la seconde. Garde ces deux images, elles suffisent pour presque tout le chapitre.
:::

## Il revient toujours quelque part {#S2}

:::estompe ref=K03 kp=MATH-305.C3:extraire montrer=0 titre="Une suite qui hésite"
**L'idée** : place les premiers termes sur une droite. Deux petits tas se forment.
--- etape but="Un tas" ---
Un terme sur deux.
--- etape but="L'autre tas" ---
Les autres termes.
--- etape but="Le bilan" ---
Combien d'endroits où elle revient sans cesse ?
:::

:::piege ref=K04 kp=MATH-305.C3:extraire confiance=oui titre="Elle finira bien par se calmer"
La suite reste entre deux murs. Il attend, bras croisés.
--- apres ---
**Bornée ne veut pas dire convergente.** Il faut avoir le droit de choisir ses termes. « Quitte à extraire » est l'une des phrases les plus utiles de toute l'analyse.
:::

:::exemple ref=K05/3 kp=MATH-305.C3:extraire pourquoi_apres=1 titre="Cinq coupes"
40 mètres de câble, et une panne quelque part dedans.
--- etape but="Diviser par deux, cinq fois" ---
$2^5 = 32$, et $40 \div 32 = 1{,}25$ mètre.
--- etape but="Ce que l'on enferme" ---
Des segments emboîtés, de plus en plus courts. Leurs bouts de gauche montent, leurs bouts de droite descendent, et l'écart tend vers 0 : ils enferment **un seul** point. C'est lui que l'on cherche.
:::

:::carte ref=K06 kp=MATH-305.C3:extraire lire=prop-bw titre="Toujours une moitié"
À chaque coupe, il faut choisir un côté. Et si aucun des deux ne convenait ?
:::

:::predire ref=K07 kp=MATH-305.C3:extraire titre="La mouche dans un carré"
Elle a maintenant une deuxième direction pour se cacher.
--- apres ---
**Une extraction par coordonnée.** L'argument marche tant que le nombre de coordonnées est fini. Retiens cette petite condition. C'est elle qui va casser à la fin du chapitre.
:::

:::carte ref=K08 kp=MATH-305.C3:extraire titre="Extraire d'une suite sage"
Une suite marche droit vers 5. On n'en garde qu'un morceau.
:::

:::recap refs=P1,K05/1 kp=MATH-305.C3:extraire titre="Couper en deux"
:::

## Fermé, borné, et pourquoi {#S3}

:::carte ref=K09 kp=MATH-305.C3:compact lire=def-compact titre="Par le trou"
Une suite avance vers 0. La porte est ouverte. On ne la reverra plus.
:::

:::classer ref=K10 kp=MATH-305.C3:compact titre="Qui laisse fuir ?"
Pour chacun, essaie de t'enfuir. Par le bout, ou par un trou.
:::

:::piege ref=K11 kp=MATH-305.C3:compact confiance=oui titre="Petit et bien rangé"
Le mot lui rappelle une voiture, une valise, un appareil photo.
--- apres ---
**La taille ne compte pas, la fuite compte.** Pour savoir si un ensemble est compact, on n'a pas besoin de mètre. On imagine une suite qui cherche la sortie.
:::

:::exemple ref=K12/3 kp=MATH-305.C3:compact pourquoi_apres=1 titre="Vingt mètres, par cinq"
Quatre bâches de 5 mètres, sans leurs bords. Et vingt mètres à couvrir.
--- etape but="Bout à bout" ---
$20 \div 5 = 4$. Mais les points 5, 10 et 15 restent à l'air, et les deux bouts aussi.
--- etape but="Une de plus" ---
5 bâches, qui se chevauchent un peu. Avec des ouverts, il y a toujours un petit recouvrement. Ce petit reste de largeur sert dans beaucoup de preuves : on l'appelle le nombre de Lebesgue.
:::

:::carte ref=K13 kp=MATH-305.C3:compact titre="Une bâche de plus ?"
Une boucle toute simple. Le plus délicat tient dans un seul signe.
:::

:::predire ref=K14 kp=MATH-305.C3:compact titre="Une infinité de bâches"
Quelqu'un en a posé partout, en tous sens, des millions, des milliards, et encore.
--- apres ---
**Un compact transforme l'infini en fini.** C'est la définition la plus abstraite, et la plus puissante. On vérifie une propriété près de chaque point, puis on ne garde qu'un nombre fini de vérifications.
:::

:::recap refs=P2,K12/1 kp=MATH-305.C3:compact titre="Couvrir sans trou"
:::

## Le maximum existe {#S4}

:::predire ref=K15 kp=MATH-305.C3:bornes titre="Le plus grand carré"
On te demande un maximum. Il est là, juste devant. Il recule chaque fois que tu avances.
--- apres ---
**Avant de chercher un maximum, on vérifie qu'il existe.** Un logiciel, lui, cherchera quand même. Il rendra un nombre, sans dire qu'il n'a pas de sens.
:::

:::estompe ref=K16 kp=MATH-305.C3:bornes montrer=0 titre="Une bosse sur un segment"
**L'idée** : une parabole qui passe par 0 et par 6. On la coupe à 5.
--- etape but="En haut" ---
Le sommet est au milieu des deux zéros.
--- etape but="En bas" ---
Compare les deux bouts.
--- etape but="Un segment plus court" ---
Recommence, à partir de 2.
:::

:::exemple ref=K17/3 kp=MATH-305.C3:bornes pourquoi_apres=1 titre="Le sommet est dehors"
$12 - (x - 7)^2$, sur le segment de 1 à 4.
--- etape but="Où est le sommet ?" ---
En 7, trop loin. Sur le segment, la fonction ne fait que monter.
--- etape but="Au bout" ---
En 4 : $12 - 9 = 3$. Le théorème garantit un maximum, sans dire où. Il faut donc toujours regarder deux sortes de candidats : les points où la dérivée s'annule, et les bouts.
:::

:::manipuler ref=K18 kp=MATH-305.C3:bornes modele=fonction famille=affine m=3 p=0 x=1 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=24 niveau=15 nom_x="écart au départ" nom_y="écart à l'arrivée" sans=formule masquer=antecedent titre="Un réglage pour tous"
Augmente l'écart au départ. Regarde ce qu'il devient à l'arrivée, dans le pire des cas.
:::

:::carte ref=K19 kp=MATH-305.C3:bornes lire=prop-bornes titre="Une preuve en quatre temps"
Monter vers la borne, extraire, passer à la limite. L'ordre compte.
:::

:::piege ref=K20 kp=MATH-305.C3:bornes confiance=oui titre="Sans saut, sans danger"
Il fait glisser son doigt sur la courbe, de droite à gauche. Pour l'instant, tout va bien.
--- apres ---
**Un théorème a des conditions, et chacune sert à quelque chose.** Retire « fermé », et tu trouves $1/x$. Retire « borné », et tu trouves $x$. Retire « continue », et tu peux dessiner ce que tu veux.
:::

:::recap refs=P3,K17/1 kp=MATH-305.C3:bornes titre="Le sommet, ou le bout ?"
:::

## Quand il y a trop de place {#S5}

:::predire ref=K21 kp=MATH-305.C3:infini titre="Une infinité de directions"
La mouche découvre une pièce avec une infinité de murs. Elle choisit une nouvelle direction chaque jour.
--- apres ---
**En dimension infinie, fermé et borné ne suffit plus.** C'est le grand changement, quand on passe des vecteurs aux fonctions. Des problèmes d'apparence simple n'ont alors pas de solution.
:::

:::estompe ref=K22 kp=MATH-305.C3:infini montrer=0 titre="Chacun son axe"
**L'idée** : comme trois flèches le long des trois arêtes d'une pièce. Et cela continue.
--- etape but="Depuis le centre" ---
Une seule coordonnée n'est pas nulle.
--- etape but="Entre deux" ---
Deux coordonnées diffèrent.
--- etape but="Dans une petite boule" ---
Peut-elle en contenir deux ?
:::

:::carte ref=K23 kp=MATH-305.C3:infini lire=prop-riesz titre="Personne ne se rapproche"
Une foule où tout le monde garde exactement la même distance avec tout le monde.
:::

:::exemple ref=K24/3 kp=MATH-305.C3:infini pourquoi_apres=1 titre="Remplir un cube"
Dimension 5, petits cubes de côté 1 dans un cube de côté 2.
--- etape but="Le long d'un côté" ---
2 petits cubes.
--- etape but="Partout" ---
$2^5 = 32$. En dimension 100, il en faudrait plus d'un milliard de milliards de milliards. On appelle cela le fléau de la dimension : c'est aussi pour cela que des données à mille colonnes sont si difficiles à couvrir.
:::

:::piege ref=K25 kp=MATH-305.C3:infini confiance=oui titre="Des courbes bien sages"
Elles restent toutes dans un carré d'un mètre sur un mètre. Aucune ne dépasse.
--- apres ---
**Une fonction peut s'enfuir sans sortir du carré.** Elle ne part pas au loin : elle se redresse, elle se plie, elle oscille. L'infini a trouvé une autre place.
:::

:::carte ref=K26 kp=MATH-305.C3:infini titre="Tenir les courbes"
On ne peut pas empêcher les courbes d'être nombreuses. On peut leur interdire quelque chose.
:::

:::recap refs=P4,K24/1 kp=MATH-305.C3:infini titre="Par côté, puis partout"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-305.C3:extraire titre="« Énoncez le théorème »"
Deux noms propres, et une phrase où chaque mot pèse.
--- apres ---
**Un énoncé se teste mot par mot.** Retire « bornée », retire « extraite » : dans les deux cas, un contre-exemple arrive aussitôt.
:::

:::carte ref=K28 kp=MATH-305.C3:compact titre="« Et l'inverse ? »"
Tu viens de répondre juste. La deuxième question arrive avant que tu aies repris ton souffle.
:::

:::piege ref=K29 kp=MATH-305.C3:bornes confiance=oui titre="« Le meilleur prix »"
Tout le monde commence par dériver. On te demande autre chose.
--- apres ---
**D'abord l'existence, ensuite le calcul.** Trois mots suffisent : continue, fermé, borné. Celui qui les dit montre qu'il sait ce qu'il fait.
:::

:::carte ref=K30 kp=MATH-305.C3:infini titre="« En vrai ? »"
Une question honnête. Réponds avec des exemples que l'on peut toucher.
:::

:::recap refs=K24/2 kp=MATH-305.C3:infini titre="Encore plus de cubes"
:::
