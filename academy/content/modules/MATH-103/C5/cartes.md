## Le signe de la pente {#S1}

:::mission ref=K01 kp=MATH-103.C5:optimiser retour=S5 titre="Tu gagnes 60 fois sur 100 : combien miser ?"
Tu as l'avantage, et tu le sais. Reste la vraie question : jusqu'où en profiter ?
--- apres ---
Trop peu, et l'avantage ne sert à rien. Trop, et les pertes l'emportent. Entre les deux, un sommet : il se trouve avec une dérivée. Dans la vie, personne ne connaît d'avance son nombre de victoires : on mise alors encore moins.
:::

:::predire ref=K02 kp=MATH-103.C5:tableau titre="Monte ou descend ?"
Tu sais dériver. Tu n'as pas besoin de la courbe pour le savoir.
--- apres ---
Un seul nombre, $f'(2)$, dit dans quel sens va la courbe en $2$. Et le **signe** suffit.
:::

:::carte ref=K03 kp=MATH-103.C5:tableau lire=prop-variations figure=signe-et-fleches titre="Le signe donne la flèche"
Là où $f'$ est positive, $f$ monte. Là où $f'$ est négative, $f$ descend. On cherche donc où $f'$ s'annule, puis son signe entre ces points.
:::

:::estompe ref=K04 kp=MATH-103.C5:tableau montrer=0 titre="Une étude complète"
Dériver, factoriser, lire les signes, calculer les hauteurs. Toujours dans cet ordre.
--- etape but="Factoriser la dérivée" ---
$f'(x) = 3x^2 - 12x + 9 = 3(x-1)(x-3)$.
--- etape but="Lire les signes" ---
Positive avant $1$, négative entre $1$ et $3$, positive après $3$.
--- etape but="Calculer les hauteurs" ---
$f(1) = 6$ : un sommet. $f(3) = 2$ : un creux.
:::

:::carte ref=K05 kp=MATH-103.C5:tableau titre="À toi, sans aide : une descente"
Le discriminant de $f$ n'existe pas : elle est de degré $3$. Celui de $f'$, si.
:::

:::piege ref=K06 kp=MATH-103.C5:tableau confiance=oui titre="Monter ne veut pas dire être haut"
--- apres ---
Le signe de $f$ dit si la courbe est au-dessus de l'axe. Le signe de $f'$ dit si elle monte. Ce sont deux questions sans rapport.
:::

:::recap refs=P1,K03 titre="Sans regarder"
:::

## Sommets et creux {#S2}

:::predire ref=K07 kp=MATH-103.C5:extremum titre="Pente nulle : que se passe-t-il ?"
Calcule $f(-0{,}1)$, $f(0)$ et $f(0{,}1)$ si tu hésites.
--- apres ---
Une pente nulle ne suffit pas. Il faut encore que la courbe **fasse demi-tour**.
:::

:::carte ref=K08 kp=MATH-103.C5:extremum lire=prop-extremum titre="Le demi-tour"
$f'$ passe du positif au négatif : **sommet**. Du négatif au positif : **creux**. Si $f'$ s'annule sans changer de signe, il n'y a ni l'un ni l'autre.
:::

:::classer ref=K09 kp=MATH-103.C5:extremum titre="Sommet, creux, ou rien"
Pour chaque dérivée, essaie un nombre juste avant $2$ et un nombre juste après.
:::

:::carte ref=K10 kp=MATH-103.C5:extremum titre="À toi, sans aide : un produit"
Une exponentielle n'est jamais nulle, et toujours positive. Il reste l'autre facteur.
:::

:::piege ref=K11 kp=MATH-103.C5:bornes confiance=oui titre="Le plus haut sommet n'est pas toujours un sommet"
--- apres ---
$6$ est un maximum **local** : le plus haut des environs. $22$ est le maximum **sur l'intervalle**. Un alpiniste sur une colline n'est pas au sommet du monde.
:::

:::carte ref=K12 kp=MATH-103.C5:bornes titre="Les candidats, puis le concours"
Sur un intervalle fermé, le plus haut point est un sommet **ou un bout**. Calcule $f$ à chaque point où $f'$ s'annule, puis aux deux bouts. Le plus grand nombre gagne, le plus petit perd.
:::

:::carte ref=K13 kp=MATH-103.C5:bornes titre="Combien, ou bien où ?"
Pas besoin de dériver : regarde ce que fait le carré, tout en bas.
:::

:::recap refs=P2,K08 titre="Sans regarder"
:::

## Choisir le meilleur réglage {#S3}

:::predire ref=K14 kp=MATH-103.C5:optimiser titre="Souvent un peu, ou rarement beaucoup ?"
Avant de calculer, devine : les petits lots, ou les gros ?
--- apres ---
Un terme baisse quand l'autre monte : c'est la forme de tous les problèmes de réglage. Il existe un point d'équilibre, et une dérivée le trouve.
:::

:::carte ref=K15 kp=MATH-103.C5:optimiser titre="Du problème à la dérivée"
La dérivée n'est qu'une étape. Le plus difficile est avant : **une seule** variable, un domaine, une formule. Le plus oublié est après : vérifier, puis répondre à la question.
:::

:::estompe ref=K16 kp=MATH-103.C5:optimiser montrer=0 titre="Le stock, jusqu'au bout"
Un terme baisse, l'autre monte. Cherche le point où ils se compensent.
--- etape but="Dériver" ---
$C'(q) = 1 - \dfrac{360\,000}{q^2}$.
--- etape but="Annuler" ---
$q^2 = 360\,000$ et $q > 0$ : $q = 600$. Négative avant, positive après : un creux.
--- etape but="Répondre" ---
$C(600) = 1\,200$ € par an. Aucune taille de lot ne coûte moins.
:::

:::python kp=MATH-103.C5:optimiser titre="Le meilleur de trois essais"
```python
meilleur = 9999
for q in [300, 600, 900]:
    cout = 360000 / q + q
    if cout < meilleur:
        meilleur = cout
        choix = q
print(choix, round(meilleur))
```
```sortie
600 1200
```
:::

:::manipuler modele=secante f="55*ln(1+x) + 45*ln(1-x)" a=0.4 a_min=0.05 a_max=0.5 a_pas=0.05 h=0.01 h_crans=-0.01,0.001,0.01 x_min=0 x_max=0.6 y_min=-16 y_max=2 nom_x="part misée" ref=K17 kp=MATH-103.C5:optimiser titre="Un avantage plus mince"
La courbe montre ta richesse finale, en logarithme. Au-dessus de $0$, tu as gagné ; au-dessous, tu as perdu. Déplace le point jusqu'au sommet.
--- apres ---
Avec un avantage plus mince, la bonne part est plus petite. Et bien avant de tout miser, on perd déjà.
:::

:::carte ref=K18 kp=MATH-103.C5:optimiser titre="À toi, sans aide : l'enclos"
Fais un croquis, et compte les côtés à clôturer.
:::

:::pont ref=K19 kp=MATH-103.C5:bornes domaine=pro titre="Le meilleur réglage est interdit"
La dérivée donne $600$. L'entrepôt, lui, dit non.
--- apres ---
Une usine à pleine capacité, un budget dépensé en entier, un avion à sa masse maximale : beaucoup de bonnes décisions sont au bord. Écris le domaine avant de dériver.
:::

:::pont ref=K20 kp=MATH-103.C5:optimiser domaine=finance figure=part-misee titre="Gagner, puis perdre autant"
Un gérant de fonds se pose la même question chaque jour : quelle part sur cette idée ?
--- apres ---
La courbe part de la somme de départ, monte, puis replonge. Trop miser sur une bonne idée peut ruiner. C'est pourquoi la **taille** d'une position compte autant que son choix.
:::

:::recap refs=P3,K12 titre="Sans regarder"
:::

## Estimer sans tout recalculer {#S4}

:::predire ref=K21 kp=MATH-103.C5:approximation titre="Une racine de tête"
Tout près d'un point, une courbe ressemble à sa tangente. Profites-en.
--- apres ---
Une pente et une multiplication ont donné la racine à deux millièmes près.
:::

:::carte ref=K22 kp=MATH-103.C5:approximation lire=prop-approximation figure=estimation titre="Glisser le long de la tangente"
Pour un petit écart $h$ : $f(a + h) \approx f(a) + f'(a) \times h$. On part de la hauteur connue, et on ajoute la pente multipliée par le chemin.
:::

:::estompe ref=K23 kp=MATH-103.C5:approximation montrer=0 titre="Les intérêts, de tête : la preuve"
**L'idée** : partir de $x = 0$, où tout est simple, et avancer de $r$.
--- etape but="Dériver" ---
$f'(x) = n(1+x)^{n-1}$.
--- etape but="Se placer en zéro" ---
$f(0) = 1$ et $f'(0) = n$.
--- etape but="Avancer de r" ---
$(1 + r)^n \approx 1 + nr$. Ici, $1 + 4 \times 0{,}03 = 1{,}12$.
:::

:::piege ref=K24 kp=MATH-103.C5:approximation confiance=oui titre="La même tangente, beaucoup plus loin"
--- apres ---
Une estimation par la tangente vaut **près du point**. Doubler le pas multiplie l'erreur par quatre environ.
:::

:::pont ref=K25 kp=MATH-103.C5:sensibilite domaine=finance titre="Et si le taux monte d'un point ?"
Quand les taux montent, les anciens titres valent moins. De combien, sans refaire tout le calcul ?
--- apres ---
C'est le calcul que fait une salle de marché toute la journée : une pente, multipliée par un petit mouvement. Attention à l'unité : un point, c'est $0{,}01$.
:::

:::carte ref=K26 kp=MATH-103.C5:sensibilite lire=def-sensibilite titre="La sensibilité"
La **sensibilité** d'un titre est la baisse de son prix, en %, quand le taux monte d'un point. C'est $-\dfrac{P'}{P}$. Pour un petit mouvement, on multiplie. Et si le taux baisse, le prix monte.
:::

:::carte ref=K27 kp=MATH-103.C5:sensibilite titre="Plus c'est loin, plus ça bouge"
La formule est donnée. Tout se joue dans l'écriture du taux.
:::

:::piege ref=K28 kp=MATH-103.C5:sensibilite confiance=oui titre="Un demi-point, en décimal"
--- apres ---
Un point $= 1$ % $= 0{,}01$. Un demi-point $= 0{,}005$. Écris toujours l'écart en décimal avant de multiplier par une dérivée.
:::

:::manipuler modele=secante f="100*(1 + x/100)^(-10)" a=4 h=1 h_crans=-3,-2,-1,-0.5,0.5,1,2,3 x_min=0 x_max=8 approximation=oui masquer=erreur nom_x="taux en %" nom_y="prix en €" ref=K29 kp=MATH-103.C5:convexite titre="De quel côté se trompe-t-on ?"
Un titre promet $100$ € dans dix ans. La tangente estime son prix. Fais varier l'écart $h$, dans les **deux** sens.
--- apres ---
L'erreur est toujours du même côté, et c'est le bon pour celui qui possède le titre. Cette petite avance a un nom sur les marchés : la **convexité**.
:::

:::carte ref=K30 kp=MATH-103.C5:convexite lire=def-convexe figure=tangente-dessous titre="Convexe ou concave"
La pente augmente sans cesse : la courbe est **convexe**, au-dessus de ses tangentes. La pente diminue sans cesse : elle est **concave**, au-dessous de ses tangentes. Rien à voir avec monter ou descendre.
:::

:::classer ref=K31 kp=MATH-103.C5:convexite titre="Trop haut, trop bas, ou juste"
Écris la dérivée, puis demande : augmente-t-elle, diminue-t-elle, ou reste-t-elle fixe ?
:::

:::pont ref=K32 kp=MATH-103.C5:approximation domaine=physique titre="Un peu plus loin, un peu plus léger"
Deux fois plus loin, la pesanteur est quatre fois plus faible. Et **un peu** plus loin ?
--- apres ---
Petit pourcentage sur la distance, exposant $-2$ : deux fois ce pourcentage, en moins. Les physiciens font ce calcul de tête, avec n'importe quelle formule à exposant.
:::

:::recap refs=P4,K22 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K33 kp=MATH-103.C5:approximation titre="Une racine en cinq secondes"
Pas de calculatrice. Et on te demande trois décimales.
:::

:::carte ref=K34 kp=MATH-103.C5:extremum confiance=oui titre="Deux puissances face à face"
$2^3$ et $3^2$, tu sais faire. Ici, les deux nombres ne sont pas entiers.
:::

:::carte ref=K35 kp=MATH-103.C5:optimiser titre="Couper cent en morceaux"
Peu de grosses parts, ou beaucoup de petites ?
:::

:::carte ref=K36 kp=MATH-103.C5:optimiser titre="Perdre souvent, gagner gros"
La règle n'est plus la même : un gain rapporte deux fois la mise.
:::

:::carte ref=K37 kp=MATH-103.C5:convexite titre="Une pente nulle qui rapporte"
« Pente nulle : il ne se passera rien. » À vérifier.
:::
