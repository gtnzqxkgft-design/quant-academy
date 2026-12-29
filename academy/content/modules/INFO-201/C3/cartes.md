## Même pente, autre histoire {#S1}

:::mission ref=K01 kp=INFO-201.C3:r2 retour=S2 figure=deux titre="Même pente, autre histoire"
Deux nuages, la même droite.
--- apres ---
La pente dit **combien**. Le $R^2$ dit à quel point les points suivent la droite.
:::

:::predire ref=K02 kp=INFO-201.C3:r2 titre="Mieux que la moyenne ?"
La moyenne est le modèle le plus paresseux.
--- apres ---
Le **$R^2$** : la part des carrés que la droite efface, par rapport à la moyenne.
:::

## Un nombre pour la qualité {#S2}

:::estompe ref=K03 kp=INFO-201.C3:r2 montrer=0 titre="Moyenne contre droite"
**L'idée** : deux sommes de carrés à comparer.
--- etape but="Face à la moyenne" ---
Écarts : −2, 1, 1.
--- etape but="Face à la droite" ---
Écarts : −0,5, 1, −0,5.
--- etape but="Le quotient" ---
Puis 1 moins ce quotient.
:::

:::carte ref=K04 kp=INFO-201.C3:r2 titre="Le calculer"
Deux listes d'écarts.
:::

:::carte ref=K07 kp=INFO-201.C3:r2 titre="Ce qui reste à l'entreprise"
L'indice n'explique pas tout.
:::

:::exemple ref=K06/2 kp=INFO-201.C3:r2 pourquoi_apres=1 titre="0,7, est-ce beaucoup ?"
Corrélation de 0,7 entre une action et l'indice.
--- etape but="Le carré" ---
$0{,}7 \times 0{,}7 = 0{,}49$.
--- etape but="La lecture" ---
L'indice explique moins de la moitié de la variance.
:::

:::recap refs=P1,K06/1 kp=INFO-201.C3:r2 titre="De la corrélation au R²"
:::

## Le dessin des écarts {#S3}

:::predire ref=K08 kp=INFO-201.C3:residus figure=arc titre="Haut, bas, haut"
Peux-tu deviner le prochain ?
--- apres ---
On trace toujours les **écarts**. Une forme veut dire : la droite a raté quelque chose.
:::

:::estompe ref=K10 kp=INFO-201.C3:residus montrer=0 titre="Une courbe prise pour une droite"
**L'idée** : le nombre est beau, le dessin parle.
--- etape but="Une prévision" ---
Remplace $x$ par 0.
--- etape but="Un écart" ---
Vrai moins prévu.
--- etape but="Le motif" ---
Lis les quatre signes.
:::

:::carte ref=K11 kp=INFO-201.C3:residus titre="Tracer les écarts"
Prévisions en bas, écarts à gauche.
:::

:::classer ref=K09 kp=INFO-201.C3:residus titre="Nuage, entonnoir, sourire"
Que verrait un enfant dans ce dessin ?
:::

:::piege ref=K13 kp=INFO-201.C3:residus confiance=oui titre="0,97 !"
Deux nombres rassurants.
--- apres ---
Un $R^2$ élevé prouve-t-il que la droite convient ? Non : seul le dessin montre la forme.
:::

:::recap refs=P2,K14/1 kp=INFO-201.C3:residus titre="Loin, ou très loin ?"
:::

## Un seul point peut tout changer {#S4}

:::predire ref=K15 kp=INFO-201.C3:extreme titre="Seul contre vingt"
Pense aux carrés.
--- apres ---
Un point **influent** : loin en $x$ et hors de l'alignement. Il tire la droite à lui.
:::

:::estompe ref=K16 kp=INFO-201.C3:extreme montrer=0 figure=levier titre="Avant, après"
**L'idée** : la même droite, avec et sans lui.
--- etape but="Sans lui" ---
Trois points alignés.
--- etape but="Avec lui" ---
Produits en haut, carrés en bas.
--- etape but="Qui paie ?" ---
Un ancien point, avec la nouvelle droite.
:::

:::manipuler ref=K12 kp=INFO-201.C3:extreme modele=fonction famille=affine m=0.3 p=0.1 x=3 x_min=0 x_max=10 x_pas=1 niveau=2.5 y_min=0 y_max=3.5 nom_x="hauteur du point" nom_y="pente" sans=formule,racines masquer=antecedent titre="Tirer sur la droite"
Les trois autres points ne bougent pas.
:::

:::carte ref=K17 kp=INFO-201.C3:extreme titre="Chacun son tour dehors"
Qui change le plus la pente ?
:::

:::classer ref=K19 kp=INFO-201.C3:extreme titre="Trois points bizarres"
Quelle est leur histoire ?
:::

:::piege ref=K18 kp=INFO-201.C3:extreme confiance=oui titre="Le mois du krach"
Un mois sur soixante.
--- apres ---
Quel bêta est le bon ? Les deux disent quelque chose. Cacher l'un des deux serait mentir.
:::

:::recap refs=P3,K20/1 kp=INFO-201.C3:extreme titre="Le poids d'un point"
:::

## Juger sur du neuf {#S5}

:::predire ref=K21 kp=INFO-201.C3:choix titre="La température du jour"
Et si c'était un nombre au hasard ?
--- apres ---
Ajouter une variable fait **toujours** monter le $R^2$ du passé, ou le laisse égal.
:::

:::estompe ref=K22 kp=INFO-201.C3:choix montrer=0 titre="Faire payer chaque variable"
**L'idée** : une pénalité par colonne.
--- etape but="Le bas" ---
Points, moins variables, moins 1.
--- etape but="La part ratée, corrigée" ---
Elle grandit.
--- etape but="Le résultat" ---
1 moins cette part.
:::

:::carte ref=K23 kp=INFO-201.C3:choix titre="Un R² négatif"
Compare à la moyenne.
:::

:::carte ref=K24 kp=INFO-201.C3:choix titre="Apprendre, puis vérifier"
Coupe les données en deux.
:::

:::piege ref=K05 kp=INFO-201.C3:choix confiance=oui titre="0,01, est-ce ridicule ?"
Que prévoit-on, au juste ?
--- apres ---
Un petit $R^2$ est-il toujours inutile ? Cela dépend de ce que l'on prévoit, et des frais.
:::

:::recap refs=P4,K25/1 kp=INFO-201.C3:choix titre="La note des données neuves"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=INFO-201.C3:choix lire=def-r2 titre="Le diagnostic, dans l'ordre"
Par quoi commencent tes yeux ?
:::

:::carte ref=K28 kp=INFO-201.C3:residus titre="Plus de deux écarts types"
Une liste de points à revoir.
:::

:::carte ref=K29 kp=INFO-201.C3:residus titre="Quatre nuages, un seul R²"
Un exemple célèbre.
:::

:::piege ref=K27 kp=INFO-201.C3:choix confiance=oui titre="0,95 entre deux cours"
Que font deux courbes qui montent ?
--- apres ---
Un $R^2$ énorme doit-il te réjouir ? Il doit d'abord te rendre méfiant.
:::

:::recap refs=K30/1,K30/2 kp=INFO-201.C3:r2 titre="Le risque propre"
:::
