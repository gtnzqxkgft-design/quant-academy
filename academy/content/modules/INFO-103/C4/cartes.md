## Une heure de calcul, et puis rien {#S1}

:::mission ref=K01 kp=INFO-103.C4:garder retour=S7 titre="Une heure de calcul, et puis rien"
Le programme a bien marché. Il a tout affiché.
--- apres ---
Un résultat qui n'est pas dans un fichier n'existe plus. Écrire, relire, nettoyer : trois gestes, et ton travail survit à la nuit.
:::

:::predire ref=K02 kp=INFO-103.C4:ouvrir titre="Écrire, puis relire"
Deux blocs, un seul fichier.
--- apres ---
`open` ouvre le fichier, `with` le referme à la fin du bloc décalé.
:::

## Ouvrir, écrire, refermer {#S2}

:::predire ref=K03 kp=INFO-103.C4:ouvrir titre="Deux écritures"
Le même fichier, ouvert deux fois.
--- apres ---
Beaucoup de gens ont perdu un fichier de cette façon. Une seule fois.
:::

:::classer ref=K04 kp=INFO-103.C4:ouvrir titre="Trois lettres"
Une seule lettre change tout.
:::

:::carte ref=K05 kp=INFO-103.C4:ouvrir lire=def-fichier titre="À la ligne ?"
Quatre écritures à la suite.
:::

:::carte ref=K06 kp=INFO-103.C4:ouvrir titre="Le signe invisible"
Chaque ligne lue garde sa fin de ligne, collée au dernier mot.
:::

:::exemple ref=K07/1 kp=INFO-103.C4:ouvrir pourquoi_apres=1 titre="Compter les lignes utiles"
Un fichier de 20 lignes, dont 6 vides.
--- etape but="Tester chaque ligne" ---
Une ligne vide devient `""` après `strip()` : elle est refusée.
--- etape but="Compter le reste" ---
$20 - 6 = 14$ lignes utiles.
:::

:::carte ref=K14 kp=INFO-103.C4:ouvrir titre="Remets en ordre"
Cinq lignes, deux blocs.
:::

:::carte ref=K09 kp=INFO-103.C4:ouvrir titre="Lire deux fois"
La seconde lecture réserve une surprise.
:::

:::carte ref=K08 kp=INFO-103.C4:ouvrir titre="Pourquoi « with » ?"
Un mot de plus, une inquiétude de moins.
:::

:::recap refs=P1,K07/2 kp=INFO-103.C4:ouvrir titre="Compter des lignes"
:::

## Une colonne par son nom {#S3}

:::predire ref=K10 kp=INFO-103.C4:colonnes titre="Des étiquettes toutes prêtes"
`f` joue le rôle du fichier, ligne par ligne.
--- apres ---
Tu connais déjà la suite : une fiche par ligne, une clé par colonne.
:::

:::piege ref=K11 kp=INFO-103.C4:colonnes confiance=oui titre="Une colonne de plus"
Personne ne t'a prévenu du changement.
--- apres ---
Avec un numéro, le programme aurait tourné sans erreur, sur la mauvaise colonne.
:::

:::carte ref=K12 kp=INFO-103.C4:colonnes lire=def-dictreader titre="La liste des noms"
Une boucle, une case à ouvrir.
:::

:::estompe ref=K13 kp=INFO-103.C4:colonnes montrer=2 titre="Additionner une colonne"
**L'idée** : un total qui grandit, une ligne à la fois.
--- etape but="Partir de zéro" ---
`s = 0`, avant la boucle.
--- etape but="Ouvrir la bonne case" ---
`l["q"]` donne la quantité, en texte.
--- etape but="Ajouter" ---
L'ancien total, plus le nombre converti.
:::

:::recap refs=P2,K15/1 kp=INFO-103.C4:colonnes titre="Combien de tours ?"
:::

## Du texte aux nombres {#S4}

:::predire ref=K16 kp=INFO-103.C4:nettoyer titre="Trois fois deux"
Un calcul très simple, en apparence.
--- apres ---
Pas d'erreur, pas d'avertissement : juste un nombre faux. Convertis dès la lecture.
:::

:::classer ref=K17 kp=INFO-103.C4:nettoyer titre="Python accepte, ou refuse ?"
Trois textes, trois sorts.
:::

:::carte ref=K18 kp=INFO-103.C4:nettoyer titre="La virgule française"
Un prix sur deux arrive écrit ainsi.
:::

:::carte ref=K19 kp=INFO-103.C4:nettoyer lire=prop-nettoyer titre="Une moyenne avec des trous"
Il manque des prix dans la colonne.
:::

:::piege ref=K20 kp=INFO-103.C4:nettoyer confiance=oui titre="Pour que ça tourne"
Un zéro à la place du vide, et plus d'erreur.
--- apres ---
Un programme qui s'arrête te prévient. Un programme qui invente te trompe.
:::

:::recap refs=P3,K21/1 kp=INFO-103.C4:nettoyer titre="Sans compter le vide"
:::

## Garder son travail {#S5}

:::carte ref=K22 kp=INFO-103.C4:garder titre="Fabriquer une ligne"
Le chemin inverse : des valeurs vers le texte.
:::

:::predire ref=K23 kp=INFO-103.C4:garder titre="Aller et retour"
Un dictionnaire devient du texte, puis redevient un dictionnaire.
--- apres ---
C'est aussi le format dans lequel la plupart des sites échangent leurs données.
:::

:::classer ref=K24 kp=INFO-103.C4:garder titre="Quel format ?"
Pense à celui qui va relire.
:::

:::estompe ref=K25 kp=INFO-103.C4:garder montrer=2 titre="Enregistrer, retrouver"
**L'idée** : le même module fait les deux chemins.
--- etape but="Ouvrir pour écrire" ---
`"w"` : une page blanche.
--- etape but="Écrire" ---
`json.dump(d, f)` : quoi, puis où.
--- etape but="Relire" ---
Le contraire de `dump`, sur le fichier rouvert.
:::

:::recap refs=P4,K26/1 kp=INFO-103.C4:garder titre="Lignes et colonnes"
:::

## Les accents {#S6}

:::predire ref=K27 kp=INFO-103.C4:accents titre="Des signes étranges"
Tu as sûrement déjà reçu un message comme celui-là.
--- apres ---
Rien n'est perdu : les octets sont bons, seule la lecture se trompe de code.
:::

:::carte ref=K29 kp=INFO-103.C4:accents lire=def-encodage titre="Lettres et octets"
Le même mot, compté de deux façons.
:::

:::carte ref=K28/1 kp=INFO-103.C4:accents titre="Peser un mot"
Chaque accent pèse un peu plus.
:::

:::piege ref=K30 kp=INFO-103.C4:accents confiance=oui titre="Chez moi, ça marche"
La phrase la plus dite par les programmeurs.
--- apres ---
Une option de plus, écrite chaque fois, et le fichier se lit partout pareil.
:::

:::recap refs=P5,K28/2 kp=INFO-103.C4:accents titre="Les accents comptent double"
:::

## Comme un quant {#S7}

:::carte ref=K31 kp=INFO-103.C4:colonnes titre="Le fichier du tableur"
Il ne contient aucune virgule entre les colonnes.
:::

:::carte ref=K32 kp=INFO-103.C4:colonnes titre="La valeur d'un portefeuille"
Lire, convertir, multiplier, additionner.
:::

:::carte ref=K34 kp=INFO-103.C4:ouvrir titre="Plus gros que la machine"
50 Go de prix, 8 Go de mémoire.
:::

:::piege ref=K33 kp=INFO-103.C4:garder confiance=oui titre="La clé dans le fichier"
Un projet public, un fichier de réglages.
--- apres ---
Les clés vivent dans un fichier à part, que le dépôt ignore, ou dans les réglages de la machine.
:::

:::recap refs=K21/2,K21/3 kp=INFO-103.C4:nettoyer titre="Encore un trou"
:::
