## Des nombres sans nom {#S1}

:::mission ref=K01 kp=INFO-104.C3:alignement retour=S7 titre="Le bon prix sur la bonne action"
Deux fichiers, deux ordres différents.
--- apres ---
Un calcul peut être faux sans prévenir. pandas attache un nom à chaque nombre, et c'est le nom qui décide.
:::

:::predire ref=K02 kp=INFO-104.C3:serie titre="Un dictionnaire qui calcule"
Tu connais déjà les deux moitiés.
--- apres ---
`pd` est le raccourci habituel de pandas. Une **série**, c'est un tableau NumPy avec des noms.
:::

## Une série {#S2}

:::carte ref=K03 kp=INFO-104.C3:serie lire=def-serie titre="Combien, et qui ?"
Un nombre, puis un nom.
:::

:::classer ref=K04 kp=INFO-104.C3:serie titre="Que demander ?"
Un nombre, un nom, ou tous les noms.
:::

:::exemple ref=K05/1 kp=INFO-104.C3:serie pourquoi_apres=1 titre="Un écart entre deux noms"
`s` range 40 sous 'X' et 55 sous 'Y'. On veut `s['Y'] - s['X']`.
--- etape but="Lire par le nom" ---
`s['Y']` vaut 55, `s['X']` vaut 40.
--- etape but="Calculer" ---
$55 - 40 = 15$.
:::

:::carte ref=K06/1 kp=INFO-104.C3:serie titre="Pas le même diviseur que NumPy"
Un échantillon, sans rien demander.
:::

:::estompe ref=K07 kp=INFO-104.C3:serie montrer=2 titre="La part de chaque ligne"
**L'idée** : le total d'abord, puis une division pour toutes les lignes.
--- etape but="Des noms et des montants" ---
`s` range chaque montant sous son nom.
--- etape but="Le total" ---
`s.sum()`, un seul nombre.
--- etape but="Partager" ---
Toute la série, divisée par ce nombre.
:::

:::recap refs=P1,K05/2 kp=INFO-104.C3:serie titre="Par le nom"
:::

## L'étiquette avant la place {#S3}

:::predire ref=K08 kp=INFO-104.C3:alignement titre="Deux ordres différents"
Le même problème qu'au début, avec des noms.
--- apres ---
C'est l'**alignement** : avant tout calcul, pandas met face à face les cases du même nom.
:::

:::carte ref=K09 kp=INFO-104.C3:alignement lire=prop-alignement titre="Un nom d'un seul côté"
X et Y d'un côté, Y et Z de l'autre.
:::

:::piege ref=K10 kp=INFO-104.C3:alignement confiance=oui titre="Le total après l'achat"
Deux séries, une addition, une somme.
--- apres ---
Aucun message, et des lignes qui disparaissent du total. Un nom absent n'est pas compté comme un zéro.
:::

:::carte ref=K11 kp=INFO-104.C3:alignement figure=aligne titre="Absent veut dire zéro"
Ici, on peut le décider : pas de ligne, pas d'action.
:::

:::recap refs=P2,K31/1 kp=INFO-104.C3:alignement titre="Face à face"
:::

## Une table {#S4}

:::carte ref=K12 kp=INFO-104.C3:table titre="Deux colonnes"
Plusieurs séries, côte à côte, avec les mêmes étiquettes.
:::

:::predire ref=K13 kp=INFO-104.C3:table titre="Lire une colonne"
Trois nombres dans chaque liste.
--- apres ---
Une table s'appelle un **DataFrame**. Sans index donné, les lignes portent les étiquettes 0, 1, 2.
:::

:::classer ref=K14 kp=INFO-104.C3:table titre="Le contenu, les noms, la taille"
Trois questions sur la même table.
:::

:::piege ref=K15 kp=INFO-104.C3:table confiance=oui titre="Deux paires de crochets"
Une faute de frappe ?
--- apres ---
`t[['prix', 'nb']]` donne une table de deux colonnes. Les crochets intérieurs sont ceux d'une liste ordinaire.
:::

:::recap refs=P3,K16/1 kp=INFO-104.C3:table titre="Lignes et colonnes"
:::

## Choisir une case {#S5}

:::predire ref=K18 kp=INFO-104.C3:choisir titre="loc et iloc"
L'un lit des noms, l'autre compte.
--- apres ---
D'abord la ligne, puis la colonne, comme dans un tableau NumPy.
:::

:::classer ref=K17 kp=INFO-104.C3:choisir titre="Un nom, ou une place ?"
Que sais-tu de la ligne que tu cherches ?
:::

:::carte ref=K21 kp=INFO-104.C3:choisir figure=loc lire=def-loc titre="Le cours d'une action"
Les noms deviennent des étiquettes, puis on lit.
:::

:::piege ref=K19 kp=INFO-104.C3:choisir confiance=oui titre="De B à D"
Tu connais déjà la règle des tranches.
--- apres ---
Avec un nom, on ne sait pas quelle étiquette vient après D : pandas garde donc l'arrivée. Avec une place, elle reste exclue.
:::

:::recap refs=P4,K20/1,K30/1 kp=INFO-104.C3:choisir titre="Avec ou sans l'arrivée"
:::

## Filtrer et ajouter {#S6}

:::predire ref=K22 kp=INFO-104.C3:filtre titre="Garder des lignes"
Le masque de NumPy, sur une table.
--- apres ---
On lit : « les lignes de `t` où le prix dépasse 20 ».
:::

:::estompe ref=K23 kp=INFO-104.C3:filtre montrer=2 titre="Une colonne qui se calcule"
**L'idée** : une colonne se calcule avec d'autres colonnes, ligne par ligne.
--- etape but="La table" ---
Une colonne `p`, une colonne `n`.
--- etape but="Le nom de la nouvelle" ---
`t['v'] =` crée la colonne `v`.
--- etape but="Le calcul" ---
Le prix fois la quantité, sur toutes les lignes.
:::

:::carte ref=K24 kp=INFO-104.C3:filtre titre="Les grosses lignes"
Un masque, puis une seule colonne.
:::

:::piege ref=K25 kp=INFO-104.C3:filtre confiance=oui titre="Écrire dans une table filtrée"
On filtre, puis on écrit.
--- apres ---
Pour modifier une table, désigne les lignes et la colonne **en une seule fois**, avec `loc`.
:::

:::carte ref=K26 kp=INFO-104.C3:filtre titre="Écrire au bon endroit"
Des lignes, une virgule, une colonne.
:::

:::recap refs=P5,K32/1 kp=INFO-104.C3:filtre titre="Combien de lignes ?"
:::

## Comme un quant {#S7}

:::carte ref=K27 kp=INFO-104.C3:filtre titre="La valeur du portefeuille"
Le calcul raté du début, réparé.
:::

:::carte ref=K28 kp=INFO-104.C3:filtre titre="Chercher les trous"
Le contrôle à faire avant tout total.
:::

:::piege ref=K29 kp=INFO-104.C3:filtre confiance=oui titre="Moins 30 % dans la nuit"
Le programme n'a rien signalé.
--- apres ---
Un total qui bouge beaucoup se vérifie d'abord dans les données. Beaucoup de fausses alertes viennent d'une ligne sans prix.
:::

:::carte ref=K33/1 kp=INFO-104.C3:alignement titre="Ce que le total oublie"
Une ligne sans prix, une ligne en moins.
:::

:::recap refs=K31/2,K10/2 kp=INFO-104.C3:alignement titre="Les noms seuls"
:::
