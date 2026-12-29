## Deux millions de lignes {#S1}

:::mission ref=K01 kp=INFO-301.C1:tubes retour=S6 titre="Un fichier trop gros pour ton tableur"
Tu ne veux qu'un nombre.
--- apres ---
Un terminal lit un fichier ligne par ligne. Une commande courte suffit : `grep -c ERREUR journal.log`.
:::

:::predire ref=K02 kp=INFO-301.C1:chemins titre="Entrer dans un dossier"
Tes deux premières commandes.
--- apres ---
`cd` se tait quand tout va bien. `pwd` donne le chemin complet, depuis la racine `/`.
:::

## Où suis-je ? {#S2}

:::classer ref=K03 kp=INFO-301.C1:chemins titre="Trois façons d'écrire un chemin"
Tu pars de `/home/toi/cours`.
:::

:::carte ref=K04 kp=INFO-301.C1:chemins lire=def-chemin titre="Entre, puis regarde"
À toi de taper.
:::

:::carte ref=K07 kp=INFO-301.C1:chemins titre="Trois sauts"
Suis le chemin, un saut à la fois.
:::

:::carte ref=K06 kp=INFO-301.C1:chemins titre="Le dossier introuvable"
Le message le plus fréquent du terminal.
:::

:::recap refs=P1,K05/1 kp=INFO-301.C1:chemins titre="Monter et descendre"
:::

## Ranger ses fichiers {#S3}

:::piege ref=K08 kp=INFO-301.C1:fichiers confiance=oui titre="Une commande muette"
Trois lettres, aucun message.
--- apres ---
`rm` ne passe pas par une corbeille. Relis la ligne avant de valider.
:::

:::classer ref=K09 kp=INFO-301.C1:fichiers titre="Copier, renommer, créer"
Une commande de deux lettres change tout.
:::

:::exemple ref=K11/1 kp=INFO-301.C1:fichiers pourquoi_apres=1 titre="Faire le tri dans un dossier"
Un dossier contient 8 fichiers `.csv`, 3 `.txt` et 1 `.md`. On ne veut plus des `.txt`.
--- etape but="Le motif d'abord" ---
`ls *.txt` montre 3 noms. Rien n'est détruit.
--- etape but="La suppression" ---
`rm *.txt` : le même motif, donc les 3 mêmes fichiers.
--- etape but="Ce qui reste" ---
$8 + 1 = 9$ fichiers.
:::

:::estompe ref=K10 kp=INFO-301.C1:fichiers montrer=2 titre="Copier un groupe de fichiers"
**L'idée** : un motif avec `*` désigne plusieurs fichiers.
--- etape but="Le dossier" ---
`mkdir archives` : il est vide.
--- etape but="Le motif" ---
`cours/*.csv` : les fichiers de `cours` qui finissent par `.csv`.
--- etape but="La copie" ---
`cp`, ce que l'on copie, puis où.
:::

:::piege ref=K12 kp=INFO-301.C1:fichiers confiance=oui titre="Un espace de trop"
Deux lignes presque identiques.
--- apres ---
Une étoile seule désigne tout. Tape d'abord le motif avec `ls` : il ne détruit rien.
:::

:::carte ref=K13 kp=INFO-301.C1:fichiers lire=def-fichiers titre="Deux dossiers d'un coup"
Un dossier dans un dossier.
:::

:::recap refs=P2,K11/2 kp=INFO-301.C1:fichiers titre="Le motif et l'étoile"
:::

## Des commandes en chaîne {#S4}

:::predire ref=K14 kp=INFO-301.C1:tubes titre="Un tube entre deux commandes"
Trois commandes reliées par `|`.
--- apres ---
Chaque commande fait une seule chose. Le tube passe les lignes à la suivante.
:::

:::classer ref=K15 kp=INFO-301.C1:tubes titre="Des lignes, ou des colonnes"
Trois commandes à reconnaître.
:::

:::carte ref=K16 kp=INFO-301.C1:tubes lire=def-tube titre="La colonne des clients"
Une ligne de fichier : `Nina,achat,10`.
:::

:::estompe ref=K18 kp=INFO-301.C1:tubes montrer=2 titre="Chaque client une fois"
**L'idée** : `uniq` ne compare une ligne qu'à la précédente.
--- etape but="Sauter l'en-tête" ---
`tail -n +2` commence à la deuxième ligne.
--- etape but="Garder les noms" ---
`cut -d, -f1` : Nina, Omar, Nina, Lou, Omar.
--- etape but="Regrouper, puis réduire" ---
Les deux Nina doivent se suivre.
:::

:::carte ref=K17 kp=INFO-301.C1:tubes titre="Le client le plus actif"
Cinq commandes, un seul ordre possible.
:::

:::piege ref=K19 kp=INFO-301.C1:tubes confiance=oui titre="Un chevron, ou deux"
Le signe `>` envoie la sortie dans un fichier.
--- apres ---
`>` efface, `>>` ajoute. Beaucoup de fichiers ont été perdus avec un seul signe.
:::

:::carte ref=K20 kp=INFO-301.C1:tubes titre="Un rapport en deux temps"
Écrire, puis ajouter.
:::

:::predire ref=K22 kp=INFO-301.C1:tubes titre="Trouvé, ou absent"
Chaque commande dit si elle a réussi.
--- apres ---
Le code 0 veut dire « réussi ». `&&` et `||` s'en servent, et les contrôles automatiques aussi.
:::

:::recap refs=P3,K21/1 kp=INFO-301.C1:tubes titre="Compter des lignes"
:::

## Qui a le droit ? {#S5}

:::predire ref=K23 kp=INFO-301.C1:droits titre="Ton propre fichier te refuse"
Une permission manque.
--- apres ---
Lire, écrire et exécuter sont trois droits séparés. Un fichier neuf n'a pas le troisième.
:::

:::classer ref=K24 kp=INFO-301.C1:droits titre="Neuf lettres"
Trois pour toi, trois pour ton groupe, trois pour les autres.
:::

:::carte ref=K26 kp=INFO-301.C1:droits lire=def-droits titre="Lancer ton premier script"
Le droit d'abord, le lancement ensuite.
:::

:::predire ref=K28 kp=INFO-301.C1:droits titre="Un script qui reçoit des mots"
`$1`, `$2` : des cases à remplir.
--- apres ---
Le même script sert ainsi pour Alba, Boréal ou n'importe quel nom.
:::

:::piege ref=K27 kp=INFO-301.C1:droits confiance=oui titre="« Mets 777 »"
Un conseil très répandu.
--- apres ---
Donne le droit qui manque, à la personne qui en a besoin, et rien de plus.
:::

:::recap refs=P4,K25/1 kp=INFO-301.C1:droits titre="Des chiffres pour des droits"
:::

## Comme en entretien {#S6}

:::carte ref=K29 kp=INFO-301.C1:tubes titre="Le plus gros ordre"
Trois commandes, une ligne à l'arrivée.
:::

:::carte ref=K30 kp=INFO-301.C1:tubes titre="Trente gigaoctets"
Le fichier est plus gros que la mémoire.
:::

:::carte ref=K31 kp=INFO-301.C1:tubes titre="Combien d'heures"
Le journal commence chaque ligne par `09:12`.
:::

:::piege ref=K32 kp=INFO-301.C1:tubes confiance=oui titre="Le ménage de nuit"
Deux lignes de script, une seule vérification oubliée.
--- apres ---
Entre deux commandes qui dépendent l'une de l'autre, on écrit `&&`.
:::

:::recap refs=K21/2,K25/2 kp=INFO-301.C1:tubes titre="Deux réflexes"
:::
