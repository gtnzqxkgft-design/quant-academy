## La version d'hier {#S1}

:::mission ref=K01 kp=INFO-301.C2:commit retour=S6 titre="Tout marchait hier"
Six fichiers changés, et plus rien ne va.
--- apres ---
Git garde des photos du projet. Chaque photo s'appelle un **commit**. On peut toujours revenir à l'une d'elles.
:::

:::predire ref=K02 kp=INFO-301.C2:commit titre="Un nouveau fichier"
Git regarde le dossier. Que fait-il ?
--- apres ---
Rien n'est enregistré sans ton accord. C'est ce qui te permet de choisir.
:::

## Préparer, puis enregistrer {#S2}

:::classer ref=K03 kp=INFO-301.C2:commit titre="Trois endroits"
Une modification passe du dossier à la préparation, puis à l'historique.
:::

:::carte ref=K04 kp=INFO-301.C2:commit lire=def-commit titre="Choisir ce qui entre"
Un fichier à prendre, un autre à laisser.
:::

:::piege ref=K05 kp=INFO-301.C2:commit confiance=oui titre="Modifié deux fois"
Une ligne avant `git add`, une ligne après.
--- apres ---
`git add` ne suit pas le fichier : il en prend une copie, à cet instant.
:::

:::carte ref=K07 kp=INFO-301.C2:commit titre="Un après-midi de travail"
Trois idées différentes.
:::

:::carte ref=K14 kp=INFO-301.C2:commit titre="Du dossier vide au premier commit"
Cinq commandes à remettre en ordre.
:::

:::recap refs=P1,K06/1 kp=INFO-301.C2:commit titre="Dedans, ou dehors"
:::

## Lire l'historique {#S3}

:::predire ref=K08 kp=INFO-301.C2:historique titre="Le journal du projet"
Quatre commits. Lequel s'affiche en haut ?
--- apres ---
On lit l'historique comme un fil de messages : le plus récent d'abord.
:::

:::classer ref=K09 kp=INFO-301.C2:historique titre="Moins, plus, ou rien"
Trois lignes d'une comparaison.
:::

:::estompe ref=K10 kp=INFO-301.C2:historique montrer=2 titre="Ce que le dernier commit a changé"
**L'idée** : comparer deux photos, l'ancienne puis la nouvelle.
--- etape but="La nouvelle photo" ---
`HEAD` : le dernier commit.
--- etape but="L'ancienne photo" ---
`HEAD~1` : celui d'avant.
--- etape but="La comparaison" ---
`git diff`, l'ancienne, la nouvelle.
:::

:::exemple ref=K11/1 kp=INFO-301.C2:historique pourquoi_apres=1 titre="Compter à reculons"
Un historique de 10 commits. Quel est le numéro de `HEAD~3` ?
--- etape but="Le point de départ" ---
`HEAD` est le numéro 10.
--- etape but="Reculer" ---
`HEAD~1` est le 9, `HEAD~2` le 8.
--- etape but="Arriver" ---
$10 - 3 = 7$ : le septième commit.
:::

:::carte ref=K13 kp=INFO-301.C2:historique lire=def-historique titre="Relire l'ancien fichier"
Sans rien changer à celui d'aujourd'hui.
:::

:::predire ref=K12/1 kp=INFO-301.C2:historique titre="Le commit coupable"
64 suspects.
--- apres ---
Chaque essai élimine la moitié des suspects. La recherche par moitiés sert aussi aux erreurs.
:::

:::recap refs=P2,K11/2 kp=INFO-301.C2:historique titre="Remonter le temps"
:::

## Revenir en arrière {#S4}

:::piege ref=K15 kp=INFO-301.C2:retour confiance=oui titre="Une heure de travail"
Aucun commit depuis une heure.
--- apres ---
`git restore` écrase le fichier. Avant de le taper, `git diff` montre ce que tu vas perdre.
:::

:::carte ref=K16 kp=INFO-301.C2:retour lire=def-retour titre="Le fichier écrasé"
`echo oups > prix.py` : un chevron de trop.
:::

:::classer ref=K17 kp=INFO-301.C2:retour titre="Trois accidents, trois commandes"
Où est l'erreur : dans le dossier, dans la préparation, ou dans l'historique ?
:::

:::carte ref=K18 kp=INFO-301.C2:retour titre="Sortir la clé à temps"
`git add .` a tout pris.
:::

:::estompe ref=K19 kp=INFO-301.C2:retour montrer=2 titre="Défaire un commit partagé"
**L'idée** : on ne change pas le passé, on ajoute une correction.
--- etape but="Le coupable" ---
Le dernier commit : `HEAD`.
--- etape but="Le contraire" ---
Git calcule les lignes à remettre et celles à enlever.
--- etape but="Un commit de plus" ---
Une seule commande fait les deux.
:::

:::recap refs=P3,K20/1 kp=INFO-301.C2:retour titre="Rien ne s'efface"
:::

## Ce qui n'entre pas dans Git {#S5}

:::piege ref=K22 kp=INFO-301.C2:secrets confiance=oui titre="Le mot de passe supprimé"
Un commit l'ajoute, le suivant l'enlève.
--- apres ---
Un commit garde tout, pour longtemps. Un secret entré dans l'historique est un secret à changer.
:::

:::carte ref=K23 kp=INFO-301.C2:secrets titre="Retrouve la clé"
Mets-toi à la place d'un curieux.
:::

:::carte ref=K24 kp=INFO-301.C2:secrets lire=def-gitignore titre="La liste des absents"
Un motif avec une étoile.
:::

:::classer ref=K25 kp=INFO-301.C2:secrets titre="Un programme, une clé, un gros fichier"
Trois fichiers, trois décisions.
:::

:::carte ref=K26 kp=INFO-301.C2:secrets titre="Un message pour plus tard"
Tu l'écris aujourd'hui, tu le lis dans six mois.
:::

:::recap refs=P4,K27/1 kp=INFO-301.C2:secrets titre="Combien de fichiers entrent"
:::

## Comme en entretien {#S6}

:::carte ref=K30 kp=INFO-301.C2:historique titre="Une liste de suspects"
Seulement les commits qui ont touché à un fichier.
:::

:::carte ref=K31 kp=INFO-301.C2:historique titre="La comparaison vide"
Tu as pourtant modifié le fichier.
:::

:::carte ref=K29 kp=INFO-301.C2:retour titre="Annuler sans effacer"
Une question de travail à plusieurs.
:::

:::piege ref=K28 kp=INFO-301.C2:secrets confiance=oui titre="Une clé sur internet"
Une heure est déjà passée.
--- apres ---
On ne court pas après une copie. On rend la clé inutile, puis on nettoie.
:::

:::carte ref=K32 kp=INFO-301.C2:secrets titre="Où ranger un mot de passe"
Le programme en a besoin, le dépôt non.
:::

:::recap refs=K12/2,K20/2 kp=INFO-301.C2:historique titre="Moitiés et annulations"
:::
