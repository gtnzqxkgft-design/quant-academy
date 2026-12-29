## Cher, ou pas cher ? {#S1}

:::mission ref=K01 kp=QUANT-301.C5:historique retour=S6 titre="8 € contre 12 €"
Deux options jumelles sur le papier, deux prix.
--- apres ---
Une option ne se juge pas en euros. Elle se juge à la **volatilité** que son prix suppose.
:::

:::predire ref=K02 kp=QUANT-301.C5:historique titre="Qui s'agite le plus ?"
Quatre cours pour chacune.
--- apres ---
La volatilité est l'écart-type des **rendements**. Une action peut monter vite et rester calme.
:::

## Mesurer la volatilité passée {#S2}

:::exemple ref=K03/1 kp=QUANT-301.C5:historique pourquoi_apres=2 titre="D'un jour à un an"
Une action bouge de 1,5 % par jour. L'année compte 256 séances.
--- etape but="Les variances" ---
Elles s'ajoutent : 256 fois celle d'un jour.
--- etape but="La racine" ---
$\sqrt{256} = 16$.
--- etape but="La volatilité annuelle" ---
$1{,}5 \times 16 = 24$ %.
:::

:::estompe ref=K04 kp=QUANT-301.C5:historique montrer=0 titre="À partir des rendements"
**L'idée** : l'écart à la moyenne, au carré, puis la racine.
--- etape but="La moyenne" ---
Somme des rendements, divisée par leur nombre.
--- etape but="L'écart-type" ---
On divise par le nombre de rendements moins un.
--- etape but="L'année" ---
On multiplie par la racine du nombre de séances.
:::

:::piege ref=K05 kp=QUANT-301.C5:historique confiance=oui titre="Vingt jours très calmes"
Une mesure toute fraîche.
--- apres ---
La volatilité historique décrit le passé. Le prix d'une option dépend de ce qui **vient**.
:::

:::recap refs=P1,K06/1 kp=QUANT-301.C5:historique titre="Annualiser"
:::

## Lire la volatilité dans un prix {#S3}

:::predire ref=K07 kp=QUANT-301.C5:implicite titre="La formule à l'envers"
Le prix est connu. La volatilité, non.
--- apres ---
On a cherché la volatilité qui redonne le prix du marché : c'est la volatilité **implicite**.
:::

:::carte ref=K08 kp=QUANT-301.C5:implicite lire=def-implicite titre="Le mot exact"
Une donnée cachée dans un prix.
:::

:::manipuler ref=K09 kp=QUANT-301.C5:implicite modele=fonction famille=affine m=39.69 p=0 x=0.1 x_min=0 x_max=0.6 x_pas=0.05 niveau=13.89 y_min=0 y_max=25 nom_x="volatilité" nom_y="prix du call" unite_y=€ sans=formule,racines masquer=antecedent titre="Où atteint-on le prix coté ?"
Déplace la volatilité jusqu'au prix coté.
:::

:::estompe ref=K10 kp=QUANT-301.C5:implicite montrer=0 titre="Couper en deux"
**L'idée** : trop haut ou trop bas, on garde la bonne moitié.
--- etape but="Le milieu" ---
Entre 20 % et 30 %.
--- etape but="Première coupe" ---
Compare le prix calculé au prix coté.
--- etape but="Deuxième coupe" ---
Même geste, sur un intervalle deux fois plus court.
:::

:::piege ref=K11 kp=QUANT-301.C5:implicite confiance=oui titre="35 contre 20"
Le passé et le marché ne sont pas d'accord.
--- apres ---
L'une regarde derrière, l'autre devant. Leur écart est une **question** à creuser, pas une preuve d'erreur.
:::

:::recap refs=P2,K13/1 kp=QUANT-301.C5:implicite titre="De tête"
:::

## Viser juste, plus vite {#S4}

:::predire ref=K14 kp=QUANT-301.C5:newton titre="Combien de points ?"
Tu connais l'effet d'un seul.
--- apres ---
C'est la méthode de **Newton**. L'effet d'un point de volatilité s'appelle **vega**.
:::

:::carte ref=K15/1 kp=QUANT-301.C5:newton lire=prop-newton titre="Le prochain essai"
Un prix calculé, un prix coté, une pente.
:::

:::classer ref=K16 kp=QUANT-301.C5:newton titre="Deux méthodes"
L'une est prudente, l'autre rapide.
:::

:::piege ref=K17 kp=QUANT-301.C5:newton confiance=oui titre="Une pente presque nulle"
Une option qui ne vaut presque rien.
--- apres ---
Newton divise par vega. Quand vega s'écrase, il faut **borner** le pas.
:::

:::recap refs=P3,K18/1 kp=QUANT-301.C5:newton titre="Vega, en points"
:::

## Le sourire de volatilité {#S5}

:::predire ref=K19 kp=QUANT-301.C5:sourire titre="Une action, trois contrats"
Et si la formule était exacte ?
--- apres ---
Sur les vrais marchés, on trouve **plusieurs** volatilités implicites. Dessinées, elles forment souvent un sourire.
:::

:::carte ref=K20 kp=QUANT-301.C5:sourire figure=sourire titre="Un sourire penché"
Chaque barre est une option de la même échéance.
:::

:::classer ref=K23 kp=QUANT-301.C5:sourire titre="Laquelle utiliser ?"
Trois questions de tous les jours.
:::

:::piege ref=K21 kp=QUANT-301.C5:sourire confiance=oui titre="28 % et 20 % : une aubaine ?"
La même action, deux volatilités.
--- apres ---
Le sourire corrige un modèle trop simple. Ce n'est pas un gain gratuit.
:::

:::recap refs=P4,K22/1 kp=QUANT-301.C5:sourire titre="Entre deux options cotées"
:::

## Comme un quant {#S6}

:::carte ref=K24/1 kp=QUANT-301.C5:historique titre="Le calcul de tête des traders"
De l'année au jour.
:::

:::carte ref=K25 kp=QUANT-301.C5:sourire titre="Un jour pas comme les autres"
Quinze séances calmes, une séance de résultats.
:::

:::carte ref=K26 kp=QUANT-301.C5:sourire titre="Le lendemain des résultats"
Rien n'a bougé, ou presque.
:::

:::carte ref=K12/1 kp=QUANT-301.C5:implicite titre="Combien d'étapes ?"
La bissection coupe, encore et encore.
:::

:::recap refs=K29,K30 kp=QUANT-301.C5:implicite titre="Avant de continuer"
:::
