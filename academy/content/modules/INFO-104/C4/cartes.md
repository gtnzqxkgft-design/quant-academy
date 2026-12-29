## Une somme bizarre {#S1}

:::mission ref=K01 kp=INFO-104.C4:types retour=S6 titre="100,5 et 102,0"
Un fichier tout simple, un résultat étrange.
--- apres ---
Un fichier lu sans erreur peut être mal lu. Avant de calculer, on regarde ce que l'ordinateur a compris.
:::

:::predire ref=K02 kp=INFO-104.C4:lecture titre="Le premier fichier"
Trois lignes de texte, des virgules.
--- apres ---
Un fichier CSV n'est que du texte : une ligne par jour, un signe entre les colonnes.
:::

## Du fichier à la table {#S2}

:::classer ref=K03 kp=INFO-104.C4:lecture titre="Trois réglages"
Ouvre d'abord le fichier, et regarde.
:::

:::piege ref=K04 kp=INFO-104.C4:lecture confiance=oui titre="Une seule colonne"
Aucune erreur, et pourtant.
--- apres ---
Regarde `t.shape` juste après chaque lecture. C'est la vérification la plus rapide.
:::

:::estompe ref=K06 kp=INFO-104.C4:lecture montrer=2 titre="Un fichier à points-virgules"
**L'idée** : dire à `read_csv` ce que tes yeux ont vu.
--- etape but="Le texte comme un fichier" ---
`StringIO(x)` se lit comme un fichier ouvert.
--- etape but="Regarder le signe" ---
Entre `jour` et `prix`, un point-virgule.
--- etape but="Le dire" ---
Le réglage `sep`, avec ce signe.
:::

:::exemple ref=K05/1 kp=INFO-104.C4:lecture pourquoi_apres=1 titre="Compter les vraies lignes"
Un fichier de 28 lignes, dont 3 de commentaire.
--- etape but="Sauter les commentaires" ---
$28 - 3 = 25$.
--- etape but="Retirer les titres" ---
$25 - 1 = 24$ lignes de données.
:::

:::recap refs=P1,K05/2 kp=INFO-104.C4:lecture titre="Combien de lignes ?"
:::

## Des nombres qui n'en sont pas {#S3}

:::predire ref=K07 kp=INFO-104.C4:types titre="Entre guillemets"
Deux petits nombres. Vraiment ?
--- apres ---
Le maximum est faux, sans aucune erreur. C'est le plus dangereux.
:::

:::carte ref=K08 kp=INFO-104.C4:types lire=def-types titre="Un type inattendu"
Le premier contrôle après la forme.
:::

:::carte ref=K09 kp=INFO-104.C4:types titre="Convertir, puis compter"
Une conversion qui ne dit pas ce qu'elle a perdu.
:::

:::piege ref=K11 kp=INFO-104.C4:types confiance=oui titre="La conversion magique"
On force la conversion, et tout ira bien.
--- apres ---
`errors='coerce'` cache les erreurs. Compte les NaN avant et après : s'ils explosent, le réglage était mauvais.
:::

:::recap refs=P2,K10/1 kp=INFO-104.C4:types titre="Textes et nombres"
:::

## Le temps dans l'index {#S4}

:::predire ref=K12 kp=INFO-104.C4:dates titre="Le format sans surprise"
Année, puis deux nombres.
--- apres ---
Une date connaît son mois, son jour, et sa distance aux autres dates.
:::

:::piege ref=K13/1 kp=INFO-104.C4:dates confiance=oui titre="Le 5 mars, ou le 3 mai ?"
Pour toi, aucune hésitation.
--- apres ---
Les jours de 1 à 12 sont échangés avec les mois, sans message. Un fichier entier peut être faux ainsi.
:::

:::estompe ref=K14 kp=INFO-104.C4:dates montrer=2 titre="Des dates à la française"
**L'idée** : préciser l'ordre une fois, à la conversion.
--- etape but="Des textes" ---
`s` contient des dates écrites jour/mois/année.
--- etape but="Convertir" ---
`to_datetime` en fait de vraies dates.
--- etape but="Préciser l'ordre" ---
Le jour d'abord.
:::

:::carte ref=K15 kp=INFO-104.C4:dates lire=met-dates titre="Tout février"
Un morceau de date suffit.
:::

:::classer ref=K16 kp=INFO-104.C4:dates titre="Une année, un mois, un jour"
Une période, ou une place ?
:::

:::recap refs=P3,K13/2 kp=INFO-104.C4:dates titre="Quel mois ?"
:::

## Trous et doublons {#S5}

:::predire ref=K17 kp=INFO-104.C4:controle titre="Mardi est vide"
Et regarde bien les jours.
--- apres ---
Un jour absent du fichier est plus difficile à voir qu'une case vide. Compare le nombre de lignes à ce que tu attendais.
:::

:::classer ref=K18 kp=INFO-104.C4:controle titre="Trois remèdes"
Reporter, retirer, dédoublonner.
:::

:::carte ref=K19 kp=INFO-104.C4:controle figure=report titre="Le dernier prix connu"
Le prix avance jusqu'au suivant.
:::

:::piege ref=K20 kp=INFO-104.C4:controle confiance=oui titre="Le prix du lendemain"
Un trou, deux voisins.
--- apres ---
Cette faute a un nom : le **regard dans le futur**. Elle se cache souvent dans le nettoyage, bien avant la stratégie.
:::

:::carte ref=K22 kp=INFO-104.C4:controle titre="Le plus récent en premier"
Beaucoup de sites livrent leurs fichiers ainsi.
:::

:::recap refs=P4,K21/1,K29/1 kp=INFO-104.C4:controle titre="Ce qui reste"
:::

## Comme un quant {#S6}

:::carte ref=K28 kp=INFO-104.C4:controle titre="Avant le premier calcul"
Quatre gestes, un ordre.
:::

:::carte ref=K23 kp=INFO-104.C4:controle titre="Le bulletin du fichier"
Trois nombres à lire avant tout le reste.
:::

:::carte ref=K27 kp=INFO-104.C4:types titre="Convertir, puis reporter"
Cinq lignes en désordre.
:::

:::carte ref=K26 kp=INFO-104.C4:controle titre="Chercher les sauts"
Un cours qui saute mérite un regard.
:::

:::piege ref=K25 kp=INFO-104.C4:controle confiance=oui titre="Moins 90 % en une nuit"
Le fichier est propre, les types sont bons.
--- apres ---
Les fournisseurs vendent souvent deux séries : le prix affiché ce jour-là, et le prix ajusté. Demande laquelle tu lis.
:::

:::piege ref=K30 kp=INFO-104.C4:controle confiance=oui titre="Le fichier sans défaut"
Vingt ans, aucun trou.
--- apres ---
Un fichier propre peut quand même mentir par ce qu'il ne contient pas. Aucune commande de pandas ne le verra.
:::

:::recap refs=K24/2,K21/2 kp=INFO-104.C4:controle titre="Un saut, un nettoyage"
:::
