## Deux personnes, un programme {#S1}

:::mission ref=K01 kp=INFO-301.C3:branches retour=S6 titre="Le même fichier, le même jour"
Vous êtes deux, et rien ne doit se perdre.
--- apres ---
Une **branche** est une ligne de travail à part. On la fait entrer dans le projet avec une **fusion**.
:::

:::predire ref=K02 kp=INFO-301.C3:branches titre="Ouvrir une branche"
Trois gigaoctets de projet.
--- apres ---
Créer une branche ne coûte rien. On en ouvre une par idée, et on la ferme après.
:::

## Une branche par idée {#S2}

:::classer ref=K06 kp=INFO-301.C3:branches titre="Lister, changer, créer"
Trois commandes proches.
:::

:::carte ref=K04 kp=INFO-301.C3:branches lire=def-branche titre="Essayer sans toucher à main"
Un autre taux, juste pour voir.
:::

:::piege ref=K03 kp=INFO-301.C3:branches confiance=oui titre="Où est passé le fichier ?"
Un commit sur `idee`, puis retour sur `main`.
--- apres ---
Le dossier montre la branche où tu es. Rien n'est perdu : chaque branche garde ses fichiers.
:::

:::carte ref=K07 kp=INFO-301.C3:branches titre="Git refuse de changer"
Le message fait peur, mais il te protège.
:::

:::carte ref=K12 kp=INFO-301.C3:branches titre="La vie d'une branche"
Cinq commandes, de l'idée au ménage.
:::

:::recap refs=P1,K05/1 kp=INFO-301.C3:branches titre="Ce que voit ta branche"
:::

## Fusionner {#S3}

:::predire ref=K08 kp=INFO-301.C3:fusion titre="Un seul côté a bougé"
La fusion la plus simple.
--- apres ---
Une avance rapide ne crée aucun commit. Le nom `main` se déplace, et c'est tout.
:::

:::predire ref=K11 kp=INFO-301.C3:fusion titre="La ligne 1 et la ligne 3"
Le même fichier, deux endroits.
--- apres ---
Git part de l'ancêtre commun et applique les deux changements.
:::

:::exemple ref=K09/1 kp=INFO-301.C3:fusion pourquoi_apres=1 titre="Compter après une fusion"
12 commits en commun. Depuis, 2 sur `main` et 5 sur la branche.
--- etape but="Le passé commun" ---
12 commits.
--- etape but="Les deux côtés" ---
$2 + 5 = 7$ commits de plus.
--- etape but="La fusion" ---
Elle est un commit elle-même : $12 + 7 + 1 = 20$.
:::

:::carte ref=K10 kp=INFO-301.C3:fusion lire=def-fusion titre="Faire entrer les essais"
Un programme de contrôle attend sur une branche.
:::

:::estompe ref=K13 kp=INFO-301.C3:fusion montrer=2 titre="Fusionner, puis ranger"
**L'idée** : une branche fusionnée a fini son travail.
--- etape but="Où es-tu ?" ---
Sur `main` : c'est elle qui va changer.
--- etape but="Quelle branche entre ?" ---
`minimum`, qui a changé la ligne 3.
--- etape but="La fusion et le ménage" ---
Une commande pour chacun.
:::

:::recap refs=P2,K09/2 kp=INFO-301.C3:fusion titre="Le commit de trop"
:::

## Quand Git te pose une question {#S4}

:::predire ref=K14 kp=INFO-301.C3:conflit titre="Deux taux, une ligne"
0,005 ou 0,02 ?
--- apres ---
Un conflit n'est pas une panne. C'est une décision que Git te laisse.
:::

:::classer ref=K15 kp=INFO-301.C3:conflit titre="Lire les marques"
Trois zones dans le fichier.
:::

:::piege ref=K16 kp=INFO-301.C3:conflit confiance=oui titre="Les marques sont parties"
Et le programme tourne.
--- apres ---
Après un conflit, relis le fichier entier, puis lance les essais.
:::

:::estompe ref=K17 kp=INFO-301.C3:conflit montrer=2 titre="Prendre une version entière"
**L'idée** : choisir, dire « réglé », enregistrer.
--- etape but="Le conflit" ---
`git merge taux` s'arrête sur `frais.py`.
--- etape but="La décision" ---
L'équipe garde le taux de la branche `taux`.
--- etape but="Le choix, puis le signal" ---
Une commande reprend le fichier, une autre dit qu'il est réglé.
:::

:::carte ref=K18 kp=INFO-301.C3:conflit titre="Sortie de secours"
Huit fichiers en conflit.
:::

:::carte ref=K20 kp=INFO-301.C3:conflit lire=def-conflit titre="Abandonner proprement"
On recommencera plus tard.
:::

:::recap refs=P3,K19/1 kp=INFO-301.C3:conflit titre="Compter les marques"
:::

## Partager {#S5}

:::predire ref=K21 kp=INFO-301.C3:distant titre="Tes commits, vus par Nina"
Deux machines, un projet.
--- apres ---
On enregistre souvent, sur sa machine, même sans connexion. On envoie quand c'est prêt.
:::

:::classer ref=K22 kp=INFO-301.C3:distant titre="Cloner, tirer, pousser"
Trois besoins, trois commandes.
:::

:::carte ref=K24 kp=INFO-301.C3:distant lire=def-distant titre="Recevoir, puis envoyer"
Nina a été plus rapide que toi.
:::

:::piege ref=K23 kp=INFO-301.C3:distant confiance=oui titre="« Ajoute --force »"
Le dépôt partagé refuse tes commits.
--- apres ---
Un refus veut dire : « regarde d'abord ce que tu n'as pas vu ».
:::

:::carte ref=K26 kp=INFO-301.C3:distant titre="Demander avant d'entrer"
La règle de beaucoup d'équipes.
:::

:::carte ref=K27 kp=INFO-301.C3:distant titre="Commencer une tâche"
Le bon départ évite des conflits.
:::

:::recap refs=P4,K25/1 kp=INFO-301.C3:distant titre="Ce qui part"
:::

## Comme en entretien {#S6}

:::carte ref=K30 kp=INFO-301.C3:fusion titre="Regarder avant de fusionner"
Une comparaison, aucun risque.
:::

:::carte ref=K31 kp=INFO-301.C3:fusion titre="Sans conflit, donc juste ?"
Une question qui revient souvent.
:::

:::carte ref=K28 kp=INFO-301.C3:conflit titre="Trois semaines à part"
Une branche qui vieillit.
:::

:::carte ref=K29 kp=INFO-301.C3:conflit titre="À dix sur un projet"
Une façon de travailler, pas une commande.
:::

:::recap refs=K19/2,K25/2 kp=INFO-301.C3:conflit titre="Marques et envois"
:::
