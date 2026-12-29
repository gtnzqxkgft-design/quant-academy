## La ligne 4 017 {#S1}

:::mission ref=K01 kp=INFO-103.C5:attraper retour=S7 titre="La ligne 4 017"
Tu lances le programme, et tu vas dormir.
--- apres ---
Les données réelles contiennent toujours une case absurde. Un bon programme l'a prévue, la compte, et te la montre.
:::

:::predire ref=K02 kp=INFO-103.C5:attraper titre="Essaie, sinon…"
Deux mots nouveaux, qui se lisent presque comme une phrase.
--- apres ---
L'erreur a eu lieu, mais le programme l'attendait : il a pris l'autre chemin.
:::

## Prévoir l'erreur {#S2}

:::carte ref=K03 kp=INFO-103.C5:attraper lire=def-try titre="Et quand tout va bien ?"
Le même bloc, avec un texte lisible.
:::

:::carte ref=K04 kp=INFO-103.C5:attraper titre="Une valeur de secours"
La fonction répond, quoi qu'on lui donne.
:::

:::classer ref=K05 kp=INFO-103.C5:attraper titre="Quel nom pour cette erreur ?"
Le nom dit déjà où chercher.
:::

:::exemple ref=K07/1 kp=INFO-103.C5:attraper pourquoi_apres=1 titre="Compter ce qui passe"
50 textes à convertir, 8 échouent.
--- etape but="Un filet par essai" ---
Le `try` est dans la boucle : chaque échec ne coûte que son tour.
--- etape but="Compter" ---
$50 - 8 = 42$ conversions réussies.
:::

:::carte ref=K09 kp=INFO-103.C5:attraper titre="Remets en ordre"
Une boucle, et un filet à chaque tour.
:::

:::estompe ref=K06 kp=INFO-103.C5:attraper montrer=2 titre="Additionner malgré tout"
**L'idée** : essayer chaque case, et passer à la suivante si elle est illisible.
--- etape but="Partir de zéro" ---
`s = 0`, avant la boucle.
--- etape but="Prévoir l'échec" ---
`continue` passe directement au tour suivant.
--- etape but="Additionner" ---
L'ancien total, plus la case convertie.
:::

:::piege ref=K08 kp=INFO-103.C5:attraper confiance=oui titre="Plus jamais d'erreur"
Deux mots qui font taire tout le programme.
--- apres ---
Une erreur silencieuse coûte plus cher qu'un programme arrêté : on la découvre trop tard.
:::

:::recap refs=P1,K07/2 kp=INFO-103.C5:attraper titre="Réussites et échecs"
:::

## Lever l'erreur soi-même {#S3}

:::carte ref=K10 kp=INFO-103.C5:lever titre="La moyenne de rien"
Trois réactions possibles, une seule honnête.
:::

:::predire ref=K11 kp=INFO-103.C5:lever titre="Une erreur sur mesure"
Cette fois, c'est la fonction qui proteste.
--- apres ---
`e` est l'erreur elle-même. L'afficher donne ton message.
:::

:::carte ref=K12 kp=INFO-103.C5:lever lire=def-raise titre="Refuser un prix"
Celui qui appelle décidera quoi faire du refus.
:::

:::classer ref=K14 kp=INFO-103.C5:lever titre="Le videur"
Deux raisons de rester dehors.
:::

:::carte ref=K13 kp=INFO-103.C5:lever titre="Un message utile"
Imagine-le à trois heures du matin.
:::

:::recap refs=P2,K15/1 kp=INFO-103.C5:lever titre="Compter les refus"
:::

## Un métier par fonction {#S4}

:::carte ref=K16 kp=INFO-103.C5:fonctions titre="Trois cents lignes"
Tout est au même endroit, l'erreur aussi.
:::

:::predire ref=K17 kp=INFO-103.C5:fonctions titre="Deux petites fonctions"
La seconde se sert de la première.
--- apres ---
On lit `prix` sans se demander comment `net` travaille. C'est tout l'intérêt.
:::

:::estompe ref=K18 kp=INFO-103.C5:fonctions montrer=2 titre="Faire travailler l'autre"
**L'idée** : `total` additionne, `lire` nettoie.
--- etape but="Regarder l'outil" ---
`lire(" 2")` rend 2.0.
--- etape but="Préparer le total" ---
`s = 0`, puis une boucle sur les textes.
--- etape but="Assembler" ---
L'ancien total, plus ce que rend `lire`.
:::

:::classer ref=K19 kp=INFO-103.C5:fonctions titre="Trois métiers"
Lire, calculer, écrire.
:::

:::carte ref=K20 kp=INFO-103.C5:fonctions lire=prop-decouper titre="Rendre, ou afficher ?"
Les deux semblent marcher.
:::

:::recap refs=P3,K21/1 kp=INFO-103.C5:fonctions titre="L'une dans l'autre"
:::

## Les boîtes d'outils {#S5}

:::predire ref=K22 kp=INFO-103.C5:modules titre="Déjà écrit, déjà testé"
Une seule ligne pour ouvrir la boîte.
--- apres ---
Python est livré avec des dizaines de modules : dates, hasard, fichiers, statistiques.
:::

:::classer ref=K23 kp=INFO-103.C5:modules titre="Trois façons d'ouvrir"
Le nom à écrire dépend de la première ligne.
:::

:::carte ref=K24 kp=INFO-103.C5:modules lire=def-module titre="Mesurer un risque"
L'outil existe. Il reste à l'appeler.
:::

:::piege ref=K25 kp=INFO-103.C5:modules confiance=oui titre="Le mauvais nom de fichier"
Un petit programme de tirage au sort, bien nommé.
--- apres ---
Ne donne jamais à ton fichier le nom d'un module. L'erreur affichée parlerait de tout, sauf de cela.
:::

:::recap refs=P4,K34/1 kp=INFO-103.C5:modules titre="Des racines"
:::

## Lancé, ou importé ? {#S6}

:::carte ref=K26 kp=INFO-103.C5:script titre="La ligne oubliée"
Elle servait à vérifier, un soir.
:::

:::carte ref=K27 kp=INFO-103.C5:script lire=def-script titre="Une ligne étrange"
Tu la verras dans presque tous les programmes Python.
:::

:::carte ref=K28 kp=INFO-103.C5:script titre="Le même fichier, deux usages"
Compte ce qui s'affiche.
:::

:::carte ref=K29 kp=INFO-103.C5:script titre="Chaque chose à sa place"
De haut en bas.
:::

:::recap refs=P5,K35/1 kp=INFO-103.C5:script titre="Une ligne, ou aucune ?"
:::

## Comme un quant {#S7}

:::carte ref=K31 kp=INFO-103.C5:attraper titre="Dire combien on a sauté"
Le total seul ne suffit pas.
:::

:::carte ref=K30 kp=INFO-103.C5:fonctions titre="Un rendement protégé"
Vérifier d'abord, diviser ensuite.
:::

:::piege ref=K32 kp=INFO-103.C5:lever confiance=oui titre="Une action gratuite"
Le robot n'a qu'une fraction de seconde pour décider.
--- apres ---
Les robots sérieux ont des limites : au-delà d'un certain écart avec la veille, ils s'arrêtent.
:::

:::carte ref=K33 kp=INFO-103.C5:script titre="Trois mois plus tard"
Tu ne te souviens de rien.
:::

:::recap refs=K15/2,K15/3 kp=INFO-103.C5:lever titre="Refus et acceptations"
:::
