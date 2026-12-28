## Qui dit mieux ? {#S1}

:::mission ref=K01 kp=MATH-206.C1:trou retour=S6 titre="Adjugé ?"
Salle des ventes, règlement bizarre. Le jeune homme pressé vient de crier « $1{,}414$ ». Plus personne ne parle. Le commissaire-priseur lève son marteau et te regarde. Tranche à l'instinct, puis dis si tu en es sûr.
--- apres ---
Une borne peut exister sans qu'aucun nombre permis ne l'atteigne. Les fractions laissent un trou à la place de la racine de $2$ : les nombres réels sont faits pour le combler.
:::

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 niveau=2 x=1.3 x_min=1.3 x_max=1.5 x_pas=0.01 sans=racines,delta,sommet nom_x=offre nom_y="carré de l'offre" masquer=antecedent ref=K02 kp=MATH-206.C1:trou titre="Deux décimales, pas plus"
Une heure plus tôt : les offres ont deux décimales au plus. La ligne horizontale est la limite du règlement. Fais monter l'offre. Laquelle est la dernière sous la ligne ?
--- apres ---
Autorise une troisième décimale, et $1{,}414$ passe devant. Une quatrième, et c'est $1{,}4142$. Chaque décimale de plus relance la vente.
:::

:::predire ref=K03 kp=MATH-206.C1:trou titre="Le carnet de l'enchérisseuse"
Elle n'aime pas les virgules. Son carnet est plein de fractions, et de ratures. Trois lignes sur quatre sont mauvaises : aide-la à miser.
--- apres ---
$24^2 = 576$ et $2 \times 17^2 = 578$ : il s'en faut de deux. Comparer $p^2$ à $2q^2$ juge une offre $\dfrac{p}{q}$ sans une seule virgule. Garde ce geste, il resservira.
:::

:::piege ref=K04 kp=MATH-206.C1:trou confiance=oui titre="Serré, donc complet ?"
Le jeune homme regarde la règle graduée et hausse les épaules. « C'est plein partout, il ne manque rien. » Il a même une preuve, en deux phrases.
--- apres ---
Autour de $\sqrt{2}$, des fractions à perte de vue, aussi près que l'on veut. À sa place exacte, personne. **Serré ne veut pas dire complet.**
:::

:::carte ref=K05 kp=MATH-206.C1:trou lire=def-q figure=regle-zooms titre="Les mots : rationnels, réels, et un trou"
$\mathbb{Q}$ réunit les fractions d'entiers : les **rationnels**. $\mathbb{R}$ réunit tous les points de la règle : les **réels**. $\sqrt{2}$ est sur la règle : c'est la diagonale d'un carré de côté $1$. Mais ce n'est pas une fraction : le cours sur les démonstrations l'a prouvé. Vu de $\mathbb{Q}$, sa place est un **trou**.
:::

:::pont ref=K06 kp=MATH-206.C1:trou domaine=info titre="L'offre du téléphone"
Le jeune homme brandit son téléphone : « Racine de deux, seize décimales. Qui dit mieux ? » Le commissaire sort une loupe et compare, chiffre par chiffre.
--- apres ---
Un ordinateur ne range que des fractions. À la place de $\sqrt{2}$, il garde une voisine, ici un cheveu trop haute. Un cheveu plus bas, elle serait permise. Resterait-elle longtemps la meilleure ?
:::

:::recap refs=P1,K02/2 titre="Deux ventes plus loin"
La salle change le règlement. Toi, tu gardes la méthode.
:::

## Le plafond le plus bas {#S2}

:::predire ref=K07 kp=MATH-206.C1:max-borne titre="Un panneau au mur"
Le commissaire veut la paix. Il accroche un panneau : « Aucune offre ne dépassera … » Puis il s'arrête, le feutre en l'air. Quels nombres peut-il écrire sans mentir ?
--- apres ---
Un nombre que rien ne dépasse, appelons-le un **plafond**. Avec $100$, le panneau dit vrai et ne sert à rien. Le meilleur serait le plafond **le plus bas**. Existe-t-il seulement ?
:::

:::carte ref=K08 kp=MATH-206.C1:max-borne lire=def-borne figure=plafonds titre="Les mots : majorant, maximum, borne supérieure"
Un **majorant** de $A$ est un plafond : $a \leq M$ pour tout $a$ de $A$. Le **maximum**, $\max A$, est un plafond qui est **dans** $A$. La **borne supérieure**, $\sup A$, est le **plus bas des plafonds** ; elle peut être dans $A$, ou pas.
:::

:::classer ref=K09 kp=MATH-206.C1:max-borne titre="Cinq ensembles, trois étiquettes"
Pour chacun, cherche un plafond. S'il y en a, cherche le plus bas. Puis demande-toi s'il est dans l'ensemble.
:::

:::piege ref=K10 kp=MATH-206.C1:max-borne confiance=oui titre="Tout s'écrase sur zéro"
Le jeune homme tape $n = 1\,000$ : presque rien. « Les valeurs fondent, elles filent vers $0$. La borne supérieure, c'est $0$. Suivant ! »
--- apres ---
Savoir où une liste **finit** ne dit pas où elle est **la plus haute**. Avant de parler de plafond, calcule les premières valeurs et regarde si elles montent ou descendent.
:::

:::carte ref=K11 kp=MATH-206.C1:max-borne lire=prop-borne titre="Ce que ℝ promet, et pas ℚ"
**Admis** : toute partie de $\mathbb{R}$ **non vide** et **majorée** a une borne supérieure. Cette promesse sépare $\mathbb{R}$ de $\mathbb{Q}$ : les fractions ne la tiennent pas, et la vente va le prouver. Les deux conditions comptent. « Majorée », cela se comprend. Mais pourquoi « non vide » ?
:::

:::carte ref=K12 kp=MATH-206.C1:max-borne lire=def-inf titre="La même chose, au sol"
Un **minorant** est un plancher : $m \leq a$ pour tout $a$ de $A$. La **borne inférieure**, $\inf A$, est le **plus haut des planchers**. Toute partie non vide et minorée de $\mathbb{R}$ en a une : retourne la règle graduée, et le sol devient le plafond.
:::

:::pont ref=K13 kp=MATH-206.C1:max-borne domaine=finance titre="Au plus, et au pire"
Un conseiller résume un placement : « Au pire, vous perdez $312$ €. » Son collègue fronce les sourcils : « Au pire… de quoi ? »
--- apres ---
« Au plus » annonce un **majorant**, souvent plus haut qu'il ne faudrait. « Le pire observé » est un **maximum**, celui du passé. Les confondre, c'est prendre un souvenir pour une garantie.
:::

:::recap refs=P2,K10/2 titre="Deux plafonds, deux surprises"
:::

## À epsilon du plafond {#S3}

:::manipuler modele=limite u="5 - 3/n" limite=5 epsilon=0.5 epsilon_crans=0.1,0.2,0.5 rang=1 rang_min=1 rang_max=40 rang_pas=1 n_max=50 bande=ouverte ref=K14 kp=MATH-206.C1:epsilon titre="Fais tomber le panneau"
Autre vente : les offres sont $5 - \dfrac{3}{n}$. Le commissaire en a calculé vingt, toutes sous $4{,}9$, et il accroche $4{,}9$. Règle $\varepsilon$ sur $0{,}1$ : le bas de la bande est son panneau. Quel $n$ passe au-dessus le premier ?
--- apres ---
Contre un panneau à $4{,}99$, il aurait fallu $n = 301$. Plus le panneau est près de $5$, plus il faut aller loin, mais il finit par tomber. C'est à cela que $5$ se reconnaît.
:::

:::carte ref=K15 kp=MATH-206.C1:epsilon lire=prop-epsilon titre="Deux signes pour reconnaître la borne"
$\varepsilon$ (« epsilon ») est un écart choisi par un adversaire : aussi petit qu'il veut, mais **strictement positif**. $M$ est la borne supérieure si rien ne la dépasse, et si tout panneau accroché plus bas, à $M - \varepsilon$, finit par tomber. Range la phrase des livres.
:::

:::estompe ref=K16 kp=MATH-206.C1:epsilon montrer=1 titre="Pourquoi ces deux signes suffisent"
**L'idée** : sous le plus bas des plafonds, il n'y a plus aucun plafond.
--- etape but="De la borne au panneau" ---
Soit $M = \sup A$ et $\varepsilon > 0$. $M - \varepsilon$ est plus bas que le plus bas des plafonds : ce n'est pas un plafond.
--- etape but="Traduire « pas un plafond »" ---
Un élément $a$ de $A$ le dépasse : $a > M - \varepsilon$.
--- etape but="Dans l'autre sens" ---
$M$ majore $A$, et tout panneau $M - \varepsilon$ tombe. Un plafond $P < M$ s'écrit $M - \varepsilon$ avec $\varepsilon = M - P$, strictement positif : un élément le dépasse. Contradiction. $M$ est donc le plus bas.
:::

:::piege ref=K17 kp=MATH-206.C1:epsilon confiance=oui titre="La foule au bord"
« Si l'on trouve toujours un élément tout près de la borne, c'est qu'il y a **une foule** juste en dessous. » L'enchérisseuse prend un ensemble de deux nombres, et attend.
--- apres ---
Quand la borne est **dans** l'ensemble, elle répond seule à tous les $\varepsilon$. Et quand elle n'y est pas ? Garde la question : elle t'attend à la fin.
:::

:::predire ref=K18 kp=MATH-206.C1:calculer titre="Des carrés dans une boîte"
$x$ se promène, et à chaque pas on note son carré. Ferme la boîte au plus juste autour de tous ces carrés.
--- apres ---
Les bouts du départ ne donnent pas les bouts de l'arrivée : en chemin, le carré descend jusqu'à $0$, puis remonte. En bas, la borne est atteinte. En haut, non.
:::

:::exemple ref=K19 kp=MATH-206.C1:calculer pourquoi_apres=1 titre="Le pot de peinture"
Un litre de blanc, $x$ litres de bleu, $x \geq 0$. La part de bleu vaut $\dfrac{x}{x + 1}$. Jusqu'où monte-t-elle ? On travaille en deux temps.
--- etape but="Majorer" ---
$x < x + 1$, donc $\dfrac{x}{x + 1} < 1$. Le nombre $1$ est un plafond : il restera toujours du blanc.
--- etape but="S'approcher" ---
Il manque $1 - \dfrac{x}{x + 1} = \dfrac{1}{x + 1}$. Soit $\varepsilon > 0$. Dès que $x + 1 > \dfrac{1}{\varepsilon}$, il manque moins que $\varepsilon$.
--- etape but="Conclure" ---
$1$ majore, et tout panneau $1 - \varepsilon$ tombe : la borne supérieure est $1$. Elle n'est pas atteinte.
:::

:::pont ref=K20 kp=MATH-206.C1:calculer domaine=physique titre="Une résistance de plus"
Une résistance fixe, et une autre à côté, que tu remplaces par une plus grande, puis une plus grande encore. Jusqu'où monte l'ensemble ? À toi les deux temps : majorer, s'approcher.
--- apres ---
Pour **chaque** marge $m$, tu as une réponse : c'est la preuve que ce plafond est le plus bas. On ne l'atteint pas, car ajouter une voie à côté laisse toujours passer un peu plus de courant.
:::

:::carte ref=K21 kp=MATH-206.C1:calculer titre="À toi, sans aide : deux curseurs"
Cette fois, deux entiers bougent en même temps. Une boîte à fermer, en haut et en bas.
:::

:::recap refs=P3,K14/2 titre="Deux panneaux à faire tomber"
:::

## La machine qui bat toutes les offres {#S4}

:::predire ref=K22 kp=MATH-206.C1:machine titre="La recette du millième"
Retour à la première vente. Le jeune homme a une recette pour ne jamais perdre : « J'ajoute un millième à la dernière offre. C'est si petit que ça passe toujours. » Fais-la tourner.
--- apres ---
Un pas fixe, même minuscule, finit par sauter par-dessus le trou. Il faudrait un pas qui **rétrécit** à mesure que l'offre devient bonne.
:::

:::carte ref=K23/1 kp=MATH-206.C1:machine lire=def-machine titre="Un pas qui s'adapte"
Ce qui **manque** au carré, c'est $2 - x^2$. La machine en ajoute une part à l'offre : ce manque, divisé par $x + 2$. S'il manque beaucoup, grand pas ; s'il manque peu, petit pas. Elle vient de changer $1$ en $\dfrac{4}{3}$. Remets la réponse dans la machine.
:::

:::python kp=MATH-206.C1:machine titre="Trois tours de manivelle"
```python
from fractions import Fraction
# Fraction(1) : le nombre 1,
# gardé en fraction exacte
x = Fraction(1)
for i in range(3):
    x = x + (2 - x*x) / (x + 2)
    print(x, x*x < 2)
```
```sortie
4/3 True
7/5 True
24/17 True
```
--- apres ---
$\dfrac{24}{17}$ : la bonne ligne du carnet. La machine l'a trouvée seule, et elle peut continuer. Mais trois tours réussis ne prouvent rien pour le quatrième.
:::

:::estompe ref=K24 kp=MATH-206.C1:machine montrer=0 titre="Toujours plus, jamais trop"
On donne à la machine une fraction $x > 0$ **quelconque**, permise ou non. **L'idée** : comparer $y$ à $x$, puis $y^2$ à $2$.
--- etape but="Réunir la formule" ---
$y = \dfrac{x(x + 2) + 2 - x^2}{x + 2} = \dfrac{2x + 2}{x + 2}$ : encore une fraction.
--- etape but="Comparer y à x" ---
$y - x = \dfrac{2 - x^2}{x + 2}$ : strictement positif si $x^2 < 2$, strictement négatif si $x^2 > 2$.
--- etape but="Comparer y² à 2" ---
$y^2 - 2 = \dfrac{(2x + 2)^2 - 2(x + 2)^2}{(x + 2)^2} = \dfrac{2(x^2 - 2)}{(x + 2)^2}$ : même signe que $x^2 - 2$. La machine ne change jamais de côté.
:::

:::estompe ref=K25 kp=MATH-206.C1:machine montrer=1 figure=machine titre="La borne secrète"
L'adversaire sourit : « La borne supérieure des offres est une **fraction** $M$. Laquelle ? Mystère. » **L'idée** : donner $M$ à la machine, sans la connaître.
--- etape but="Écarter un cas" ---
$1$ est une offre, donc $M \geq 1$ : la machine accepte $M$. $M^2 = 2$ est impossible, car $\sqrt{2}$ n'est pas une fraction. Restent deux cas.
--- etape but="Si M² < 2" ---
$M$ est une offre, et la machine rend une offre plus grande : $M$ n'est pas un plafond.
--- etape but="Si M² > 2" ---
La machine rend $y < M$ avec $y^2 > 2$. Toute offre $x$ vérifie $x^2 < 2 < y^2$, donc $x < y$ : $y$ est un plafond plus bas que $M$.
--- etape but="Conclure" ---
Dans les deux cas, $M$ n'est pas la borne supérieure. Dans $\mathbb{Q}$, les offres n'en ont pas.
:::

:::predire ref=K26 kp=MATH-206.C1:machine titre="Le seul qui ressort intact"
La machine déplace tout ce qu'on lui donne. Tout, sauf **un** nombre. Trouve-le, puis demande-toi s'il a le droit de miser.
--- apres ---
Lui seul arrêterait la machine. Mais ce n'est pas une fraction, et son carré n'est pas inférieur à $2$ : deux raisons de rester dehors. Dans $\mathbb{Q}$, sa place est vide. Dans $\mathbb{R}$, elle est occupée.
:::

:::carte ref=K27/1 kp=MATH-206.C1:machine lire=prop-racine titre="Dans ℝ, la place est prise"
Dans $\mathbb{R}$, la borne supérieure des offres est $\sqrt{2}$. Premier signe : $\sqrt{2}$ les majore toutes. Second signe : coupe $\sqrt{2}$ après quelques décimales, et tu tiens une offre toute proche. L'adversaire annonce $\varepsilon$. Où coupes-tu ?
:::

:::recap refs=P4,K23/2 titre="Encore un tour de manivelle"
La seconde fois, la fraction donnée est **trop grande** pour être une offre. Que va faire la machine ?
:::

## Dépasser n'importe quel réel {#S5}

:::predire ref=K28 kp=MATH-206.C1:archimede confiance=oui titre="« C'est évident »"
L'enchérisseuse change de jeu. « Pense à un réel, aussi grand que tu veux. Es-tu **sûr** qu'un entier le dépasse ? » Le jeune homme bâille : évident. Sa preuve tient en une phrase. Elle a un défaut.
--- apres ---
« Alors je prends l'entier juste après. » Oui, s'il y en a un : c'est justement ce qu'il faut démontrer. La borne supérieure va s'en charger.
:::

:::carte ref=K29 kp=MATH-206.C1:archimede lire=prop-archimede titre="Reculer d'un pas"
**$\mathbb{R}$ est archimédien** : tout réel est dépassé par un entier. L'idée : si les entiers avaient un plafond, prends le plus bas et recule d'un pas. Tu n'es plus sur un plafond. Remets la preuve debout.
:::

:::pont ref=K30/1 kp=MATH-206.C1:archimede domaine=physique titre="Goutte à goutte"
Un robinet fuit. Une goutte, ce n'est presque rien. Pose un verre dessous et compte.
--- apres ---
Moins d'une demi-heure. Un pas minuscule, répété assez souvent, dépasse tout. Lu à l'envers : $\dfrac{1}{1\,429} < 0{,}0007$. Aucun réel strictement positif n'est plus petit que **tous** les $\dfrac{1}{n}$.
:::

:::piege ref=K31/1 kp=MATH-206.C1:archimede confiance=oui titre="Quand toutes les boîtes se referment"
Des boîtes de plus en plus étroites, emboîtées, sans fin. Le jeune homme parie qu'à force de serrer, il ne restera rien. L'enchérisseuse parie qu'il restera un petit morceau.
--- apres ---
Un réel plus grand que $3$, même d'un milliardième, finit dehors : un certain $\dfrac{1}{n}$ est plus petit que cet écart. Seul $3$ tient jusqu'au bout.
:::

:::recap refs=P5,K30/2,K27/2 titre="Trois adversaires, trois nombres"
:::

## Comme un quant {#S6}

:::carte ref=K32 kp=MATH-206.C1:max-borne titre="À toi : les pairs et les impairs"
Une seule formule, deux comportements. Écris les cinq premiers nombres avant de répondre : ils racontent presque tout.
:::

:::piege ref=K33/1 kp=MATH-206.C1:calculer titre="Le plus grand écart"
Deux titres. On connaît le plus haut et le plus bas de chacun, rien d'autre. Jusqu'où peut aller leur écart ?
:::

:::predire ref=K34 kp=MATH-206.C1:epsilon confiance=oui titre="Combien au bord ?"
Avec $\{1 ; 5\}$, un seul élément répondait à tous les $\varepsilon$, parce que la borne était dans l'ensemble. Et quand elle n'y est pas ?
:::

:::carte ref=K35 kp=MATH-206.C1:calculer figure=tableau titre="À toi : parler en premier, ou en second"
Un jeu à un seul coup. Le tableau est sur la table, tout le monde le voit. Reste une question : qui annonce en premier ?
:::

:::carte ref=K36 kp=MATH-206.C1:max-borne figure=diagonale titre="À toi : la courbe saute, un point reste"
Aucune continuité, aucune formule. Seulement une fonction croissante, avec des sauts si elle veut. Et pourtant, un nombre reste en place : $f(s) = s$. La borne supérieure le trouve.
--- apres ---
Une fonction qui **monte** ne peut sauter que vers le haut : en partant d'au-dessus de la diagonale, elle ne peut pas passer dessous d'un bond. Avec des sauts vers le bas, tout serait perdu.
:::
