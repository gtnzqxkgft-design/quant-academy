## Plier jusqu'à la Lune {#S1}

:::mission ref=K01 kp=INFO-102.C2:seuil retour=S4 titre="Une feuille et la Lune"
Une feuille de papier : un dixième de millimètre. La Lune : 384 400 km.
--- apres ---
Doubler va plus vite que l'imagination. On ne connaît pas d'avance le nombre de plis : il faut une boucle qui s'arrête **toute seule**, au bon moment. Tu l'écris à la section 4.
:::

:::predire ref=K02 kp=INFO-102.C2:tour titre="Tant que"
Un mot nouveau, et tu peux déjà deviner.
--- apres ---
`while` relit sa condition avant chaque tour. Vraie : on recommence. Fausse : on passe à la suite.
:::

## Encore un tour ? {#S2}

:::carte ref=K03 kp=INFO-102.C2:tour lire=def-while titre="Compte à rebours"
Ce que `range` faisait pour toi, tu le fais maintenant toi-même.
:::

:::carte ref=K04 kp=INFO-102.C2:tour titre="Écrire la condition"
Demande-toi : quand faut-il **continuer** ?
:::

:::piege ref=K06 kp=INFO-102.C2:tour confiance=oui titre="Avant même de commencer"
`x` est déjà grand.
--- apres ---
Zéro tour, c'est possible, et c'est souvent voulu : si le panier est vide, il n'y a rien à compter.
:::

:::exemple ref=K05/1 kp=INFO-102.C2:tour pourquoi_apres=2 titre="Dépasser la limite"
Exemple : `n` part de 4, avance de 6, tant que `n < 15`.
--- etape but="Écrire les valeurs" ---
4, 10, 16.
--- etape but="Relire la condition" ---
10 < 15 : encore un tour. 16 < 15 : non.
--- etape but="Conclure" ---
On sort avec 16 : une valeur **au-delà** de la limite.
:::

:::recap refs=P1,K07/1 kp=INFO-102.C2:tour titre="Compter les tours"
:::

## La boucle qui ne finit pas {#S3}

:::predire ref=K08 kp=INFO-102.C2:arret titre="De deux en deux"
On attend que `n` vaille 10.
--- apres ---
C'est une **boucle infinie**. Réflexe : préfère `<` ou `>` à « différent de ». On ne peut pas sauter par-dessus « plus petit que ».
:::

:::carte ref=K09 kp=INFO-102.C2:arret titre="Répare la boucle folle"
Lance-la d'abord. L'app l'arrêtera pour toi, et te dira quelle ligne tourne.
:::

:::carte ref=K10 kp=INFO-102.C2:arret lire=met-arret titre="Prouver l'arrêt"
« Ça marche chez moi » n'est pas une preuve.
:::

:::piege ref=K11 kp=INFO-102.C2:arret confiance=oui titre="Un compte à zéro pour cent"
Un seul nombre a changé.
--- apres ---
Une boucle peut marcher cent fois, et tourner sans fin le jour où une donnée est étrange. Teste toujours le cas **nul**.
:::

:::carte ref=K30 kp=INFO-102.C2:arret titre="Cinq minutes sans rien"
Cela t'arrivera. Que fais-tu ?
:::

:::recap refs=P2,K07/2 kp=INFO-102.C2:arret titre="Jusqu'où ?"
:::

## Le premier moment {#S4}

:::carte ref=K12 kp=INFO-102.C2:seuil titre="Plier jusqu'au but"
Un mètre d'abord. La Lune ensuite.
:::

:::carte ref=K13 kp=INFO-102.C2:seuil titre="En combien d'années ?"
Une boucle avec un compteur : la question la plus utile de toute la finance.
:::

:::carte ref=K14 kp=INFO-102.C2:seuil titre="L'ordre des lignes"
Qu'est-ce qui change en premier ?
:::

:::estompe ref=K16 kp=INFO-102.C2:seuil montrer=2 titre="Dépasser cent"
**L'idée** : un compteur et une somme, qui avancent ensemble.
--- etape but="Avancer" ---
`i` augmente de 1.
--- etape but="Accumuler" ---
La somme reçoit la nouvelle valeur de `i`.
--- etape but="Vérifier" ---
13 tours donnent 91, et 14 tours donnent 105.
:::

:::recap refs=P3,K15/1 kp=INFO-102.C2:seuil titre="Le bon moment"
:::

## for ou while ? {#S5}

:::classer ref=K17 kp=INFO-102.C2:choix titre="Trois travaux"
Une seule question à te poser : est-ce que je connais le nombre de tours ?
:::

:::carte ref=K18 kp=INFO-102.C2:choix lire=prop-for-while titre="Traduire"
Tout `for` peut s'écrire avec `while`. Il faut juste ne rien oublier.
:::

:::piege ref=K19 kp=INFO-102.C2:choix confiance=oui titre="Sauter un nombre"
Ce programme marcherait avec `for`.
--- apres ---
Avec `while`, fais avancer la variable **avant** le `continue`. Ou choisis `for`, quand tu peux.
:::

:::recap refs=P4,K31/1 kp=INFO-102.C2:choix titre="Traduire et compter"
:::

## Défaire un nombre {#S6}

:::predire ref=K20 kp=INFO-102.C2:chiffres titre="Par la fin"
Deux petits signes, `%` et `//`, et un nombre s'effeuille.
--- apres ---
On ne sait pas combien de chiffres il y aura : c'est un travail pour `while`.
:::

:::carte ref=K21 kp=INFO-102.C2:chiffres titre="La somme des chiffres"
C'est ainsi que l'on vérifie un numéro de carte bancaire, ou presque.
:::

:::estompe ref=K22 kp=INFO-102.C2:chiffres montrer=2 titre="Deux mille ans, six lignes"
**L'idée** : remplacer un problème par un plus petit.
--- etape but="Prendre le reste" ---
Celui de `a` divisé par `b`.
--- etape but="Décaler" ---
`b` prend la place de `a`, le reste prend la place de `b`.
--- etape but="S'arrêter" ---
Quand le reste est nul, `a` contient la réponse.
:::

:::recap refs=P5,K23/1 kp=INFO-102.C2:chiffres titre="Chiffre par chiffre"
:::

## Deux raisons de s'arrêter {#S7}

:::carte ref=K24 kp=INFO-102.C2:garde titre="L'argent ou la place"
On s'arrête à la première qui manque.
:::

:::piege ref=K25 kp=INFO-102.C2:garde confiance=oui titre="Avec or"
Un seul mot remplace `and`.
--- apres ---
On écrit quand on **continue**. Pour s'arrêter dès que l'une des deux raisons arrive, il faut donc `and`.
:::

:::carte ref=K26 kp=INFO-102.C2:garde titre="La ceinture de sécurité"
Une limite de temps, et plus jamais de boucle infinie.
:::

:::carte ref=K27 kp=INFO-102.C2:garde titre="Sortir par le milieu"
Une condition toujours vraie, et une porte de secours.
:::

:::recap refs=P6,K32/1 kp=INFO-102.C2:garde titre="Qui s'arrête en premier ?"
:::

## Comme un quant {#S8}

:::carte ref=K28 kp=INFO-102.C2:seuil titre="Un billet qui fond"
On veut savoir quand il ne vaut plus que la moitié.
:::

:::carte ref=K29/1 kp=INFO-102.C2:arret titre="La boucle que personne ne comprend"
C'est la conjecture de **Syracuse**. On l'a vérifiée sur des nombres immenses. Personne n'a prouvé que la boucle s'arrête toujours.
:::

:::carte ref=K23/2 kp=INFO-102.C2:chiffres titre="Combien de chiffres ?"
Sans les compter avec les yeux.
:::

:::carte ref=K05/3 kp=INFO-102.C2:tour titre="Suivre à la main"
Regarde bien la dernière valeur.
:::

:::recap refs=K29/2,K07/3,K15/3 kp=INFO-102.C2:arret titre="Trois lectures"
:::
