## Des étudiants de 216 ans {#S1}

:::presentation
Tu sais lire un fichier avec pandas et compter ses trous. Reste la partie que les livres oublient : décider quoi faire de chaque anomalie, et pouvoir l'expliquer. Une moyenne juste sur des données sales est un résultat faux, avec l'air sérieux.
:::

:::objectifs
- Repérer les codes, les écritures différentes et les valeurs extrêmes.
- Réunir les écritures d'une même chose.
- Signaler une valeur extrême sans la juger trop vite.
- Laisser une trace de chaque correction.
:::

Tous les fichiers de ce chapitre sont inventés.

## Regarder avant de toucher {#S2}

:::definition id=def-code titre="Code d'absence"
Certains fichiers écrivent une réponse absente avec un nombre impossible : 999, −1, −9999. Ce nombre n'est pas une mesure. `s.mask(s == 999)` le transforme en case vide.
:::

`describe()` donne d'un coup le nombre de valeurs, la moyenne, le minimum, le maximum et les quartiles. `value_counts()` compte chaque valeur différente. `dtypes` donne le type de chaque colonne.

:::point id=P1 type=nombre reponse="20"
Quatre personnes ont 18, 20, 21 et 21 ans. Une cinquième case contient 999, le code d'absence. Quel est le vrai âge moyen ?
:::

## Une chose, deux écritures {#S3}

:::propriete id=met-textes titre="Réunir les écritures"
`s.str.strip()` enlève les espaces au début et à la fin. `s.str.lower()` met en minuscules. `s.replace(d)` suit un dictionnaire, pour les abréviations. Après chaque geste, `value_counts()` montre ce qui reste à réunir.
:::

:::point id=P2 type=nombre reponse="2"
Une colonne contient : « Banque », « banque », « Santé », « santé ». Combien de secteurs différents y a-t-il vraiment ?
:::

## Trop grand pour être vrai ? {#S4}

:::definition id=def-mediane titre="Médiane"
La médiane est la valeur du milieu, une fois les nombres rangés. La moitié des valeurs est au-dessous, l'autre moitié au-dessus. Une valeur énorme ne la déplace presque pas.
:::

:::propriete id=met-distance titre="Signaler une valeur extrême"
On calcule la distance de chaque valeur à la médiane, puis la médiane de ces distances : c'est la distance habituelle. On signale les valeurs situées à plus de cinq distances habituelles, par exemple. Le nombre cinq est un choix, à écrire dans la note.
:::

:::attention
Signaler n'est pas supprimer. On cherche une seconde source, une nouvelle, ou un facteur 100 qui trahit une virgule perdue.
:::

:::point id=P3 type=nombre reponse="9"
Que vaut la médiane de 8, 500, 10, 7 et 9 ?
:::

## Chaque correction laisse une trace {#S5}

:::propriete id=met-journal titre="Un nettoyage que l'on peut refaire"
Le fichier reçu ne change jamais. Un programme lit ce fichier, applique des règles écrites, et compte ce qu'il change. Une colonne marque les cases remplies. Le même programme, relancé, donne le même résultat.
:::

Un trou se laisse vide, se remplit ou fait retirer la ligne. Le choix dépend de la question : une moyenne saute les trous, une valeur de portefeuille a besoin d'un prix.

:::point id=P4 type=nombre reponse="20"
Un fichier de 400 lignes n'en a plus que 380 après nettoyage. Combien de lignes ont été retirées ?
:::

## Comme un quant {#S6}

:::exemple titre="La note qui accompagne un résultat"
Tu rends un calcul fait sur 2 000 prix. Qu'écris-tu sous le tableau ?

--- solution ---

« Source : fichier du 4 mai. 2 000 lignes reçues, 6 doublons retirés, 11 prix absents remplacés par le dernier connu, 1 prix divisé par 100 après vérification. Programme joint. »
:::

:::methode titre="Nettoyer un fichier"
1. Ranger une copie intacte.
2. Décrire : bornes, types, écritures, trous.
3. Écrire chaque règle, avec sa raison.
4. Appliquer avec un programme, et marquer les cases remplies.
5. Compter, puis comparer ce qui part et ce qui reste.
:::

**Ton tour.** Dans un fichier que tu utilises, cherche une colonne de texte et lance `value_counts()`. Combien d'écritures désignent la même chose ?

## Récapitulatif {#S7}

:::resume
- Un nombre impossible est souvent un code d'absence.
- `strip`, `lower`, un dictionnaire : une chose, une écriture.
- La médiane résiste aux intrus, la moyenne les suit.
- Signaler, vérifier, puis décider.
- L'original intact, un programme, un bulletin.
:::

:::references
- [pandas-10-minutes] couvre : les gestes de base sur les séries et les tables ; en anglais.
- [python-tutoriel-fr] couvre : les textes et les dictionnaires de Python.
:::
