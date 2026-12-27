## Un seul nombre pour deux listes {#S1}

:::mission ref=K01 kp=MATH-105.C2:correlation retour=S5 figure=titre-parapluie titre="Le meilleur parapluie"
Un parapluie se vend quand il pleut. Tu cherches le titre qui gagne les jours où le tien perd. La figure montre ton titre, jour après jour. Choisis, puis dis si tu en es sûr.
--- apres ---
Un seul nombre par titre suffit : $0$ pour B, $-7$ pour C, $+20$ pour D. C'est le produit scalaire. Avec C, les jours réunis donnent $0$, $0$, $-1$, $+1$ : le parapluie s'ouvre au bon moment. Mais quatre jours ne prouvent rien sur la suite.
:::

:::predire ref=K02 kp=MATH-105.C2:calcul titre="Deux listes, un seul total"
D'un côté les quantités, de l'autre les prix. La caisse, elle, ne rend qu'un nombre.
--- apres ---
Tu viens de multiplier case par case, puis d'additionner. Ce calcul porte un nom, et il va servir à mesurer des longueurs, des angles et des risques.
:::

:::carte ref=K03 kp=MATH-105.C2:calcul lire=def-produit-scalaire titre="Le mot : produit scalaire"
On multiplie case par case, puis on additionne tout :
$$\vec u \cdot \vec v = u_1v_1 + u_2v_2 + \dots + u_nv_n.$$
Deux listes entrent, **un nombre** sort. Ce nombre peut être négatif ou nul.
:::

:::python kp=MATH-105.C2:calcul titre="La facture en quatre lignes"
```python
q = [2, -1, 4]
p = [5, 3, 0.5]
total = 0
for i in range(3):
    total = total + q[i] * p[i]
print(total)
```
```sortie
9.0
```
--- apres ---
`total` part de zéro et reçoit un produit à chaque tour. Le $-1$ est un article rendu : il fait baisser la facture. Avec cinquante titres, seul le nombre dans `range` changerait.
:::

:::piege ref=K04 kp=MATH-105.C2:calcul confiance=oui titre="Nombre ou vecteur ?"
--- apres ---
Avant de calculer, demande-toi toujours ce que l'on tient : une liste ou un nombre. La plupart des erreurs de vecteurs se voient à cette seule question.
:::

:::carte ref=K05 kp=MATH-105.C2:calcul lire=prop-regles titre="Il se développe comme un produit"
$$\begin{aligned} \vec u \cdot \vec v &= \vec v \cdot \vec u \\ \vec u \cdot (\vec v + \vec w) &= \vec u \cdot \vec v + \vec u \cdot \vec w \\ \vec u \cdot (k\vec v) &= k(\vec u \cdot \vec v) \end{aligned}$$
Pas besoin de connaître les coordonnées : ces trois règles suffisent.
:::

:::pont ref=K06 kp=MATH-105.C2:calcul domaine=info titre="Pourquoi le bleu est illisible sur du noir"
Ton œil ne traite pas les trois couleurs de la même façon. Les règles d'accessibilité du web lui donnent des poids, et un produit scalaire donne la clarté.
--- apres ---
Les créateurs de sites comparent ainsi la clarté du texte et celle du fond : si l'écart est trop petit, la page est difficile à lire.
:::

:::pont ref=K07 kp=MATH-105.C2:calcul domaine=physique titre="Porter une valise sans travailler"
En physique, une force ne travaille que si le déplacement va un peu dans sa direction. Le produit scalaire le dit en une ligne.
--- apres ---
Porter une lourde valise à plat fatigue tes muscles, mais le poids ne travaille pas. Dès que tu montes, il travaille contre toi : le signe moins le dit.
:::

## Longueur et ombre {#S2}

:::predire ref=K08 kp=MATH-105.C2:norme-carree confiance=oui titre="Cinq et deux font combien ?"
Prends deux crayons, un long et un court. Pose-les bout à bout, puis fais tourner le second.
--- apres ---
Les longueurs seules ne suffisent pas : il manque l'angle. Cherchons quel calcul le contient.
:::

:::estompe ref=K09 kp=MATH-105.C2:norme-carree montrer=1 titre="Développer une longueur au carré"
**L'idée** : le produit scalaire d'un vecteur avec lui-même est le carré de sa norme. Une longueur se développe donc comme une identité remarquable.
--- etape but="Traduire la norme" ---
$\vec u \cdot \vec u = u_1^2 + u_2^2 + \dots = \lVert \vec u \rVert^2$.
--- etape but="Développer" ---
$\lVert \vec u + \vec v \rVert^2 = \lVert \vec u \rVert^2 + \lVert \vec v \rVert^2 + 2\,\vec u \cdot \vec v$.
--- etape but="Remplacer" ---
$5^2 + 2^2 + 2 \times (-3) = 23$.
:::

:::carte ref=K10 kp=MATH-105.C2:norme-carree lire=prop-norme-carree titre="Le terme qui contient l'angle"
$$\begin{aligned} \lVert \vec u + \vec v \rVert^2 = {}& \lVert \vec u \rVert^2 + \lVert \vec v \rVert^2 \\ &+ 2\,\vec u \cdot \vec v \end{aligned}$$
Pythagore est le cas où le dernier terme est nul. Pour une différence, développe de la même façon et surveille les signes.
:::

:::manipuler modele=vecteurs ax=-3 ay=0 ay_min=-6 ay_max=8 ay_pas=1 bx=4 by=2 ref=K11 kp=MATH-105.C2:orthogonalite titre="Trouve l'angle droit"
La première flèche se règle en hauteur. Cherche le réglage où l'angle est droit, puis vérifie-le par le calcul : quel produit scalaire obtiens-tu ?
--- apres ---
Un angle droit se vérifie donc sans équerre : il suffit que le produit scalaire soit nul. Cela marche aussi dans l'espace, et avec cent coordonnées.
:::

:::carte ref=K12 kp=MATH-105.C2:orthogonalite lire=def-orthogonaux titre="Le mot : orthogonaux"
$\vec u$ et $\vec v$ sont **orthogonaux** quand $\vec u \cdot \vec v = 0$. C'est exactement le cas où Pythagore est vrai :
$$\lVert \vec u + \vec v \rVert^2 = \lVert \vec u \rVert^2 + \lVert \vec v \rVert^2.$$
Dans le plan, il existe une astuce pour en fabriquer un de tête.
:::

:::predire ref=K13 kp=MATH-105.C2:ombre confiance=oui figure=ombre titre="Quelle part du vent t'aide ?"
Éclaire la flèche du vent bien droit au-dessus de la route du bateau : l'ombre est la part utile. Estime sa longueur, sans calcul.
--- apres ---
L'estimation est déjà un contrôle : une ombre ne dépasse jamais la flèche, et elle en est proche quand l'angle est petit.
:::

:::exemple kp=MATH-105.C2:ombre ref=K14 pourquoi_apres=2 titre="La part utile du vent, résolu"
Vent $\vec u = (2\,; 11)$, direction $\vec v = (3\,; 4)$.
--- etape but="Le produit scalaire" ---
$2 \times 3 + 11 \times 4 = 50$.
--- etape but="Effacer la longueur de la direction" ---
$\lVert \vec v \rVert = 5$, donc l'ombre mesure $\dfrac{50}{5} = 10$.
--- etape but="En faire une flèche" ---
$\vec v$ mesure $5$ : il en faut deux fois. L'ombre est $2(3\,; 4) = (6\,; 8)$, de longueur $10$.
:::

:::carte ref=K15 kp=MATH-105.C2:ombre lire=prop-ombre titre="Longueur ou flèche ?"
Deux questions, deux divisions :
- la **longueur** de l'ombre est $\dfrac{\vec u \cdot \vec v}{\lVert \vec v \rVert}$ ;
- la **flèche** est $\dfrac{\vec u \cdot \vec v}{\vec v \cdot \vec v}\,\vec v$.

Une longueur négative veut dire que l'ombre tombe de l'autre côté.
:::

:::classer ref=K17 kp=MATH-105.C2:orthogonalite titre="Aigu, droit ou obtus ?"
L'ombre tombe du même côté que l'autre flèche, du côté opposé, ou nulle part. Un seul signe te le dit.
:::

:::estompe ref=K16 kp=MATH-105.C2:ombre montrer=1 titre="Couper une flèche en deux, avec de l'aide"
**L'idée** : un morceau suit $\vec v$, l'autre lui est perpendiculaire. Leur somme redonne $\vec u$.
--- etape but="Choisir la bonne formule" ---
On veut une flèche : le coefficient de $\vec v$ est $\dfrac{\vec u \cdot \vec v}{\vec v \cdot \vec v}$.
--- etape but="Calculer le coefficient" ---
$\dfrac{20}{10} = 2$ : l'ombre est $2(3\,; 1) = (6\,; 2)$.
--- etape but="Retirer l'ombre" ---
$(5\,; 5) - (6\,; 2) = (-1\,; 3)$. Contrôle : $-1 \times 3 + 3 \times 1 = 0$.
:::

:::recap refs=P1 kp=MATH-105.C2:calcul titre="Sans regarder"
:::

## L'angle {#S3}

:::predire ref=K18 kp=MATH-105.C2:angle titre="Allonger une flèche sans tourner"
L'angle entre deux flèches ne change pas quand on en allonge une. Quel calcul a la même propriété ?
--- apres ---
Pour mesurer un angle, il faut une quantité qui se moque des longueurs. On divise donc par la longueur de chacune des deux flèches.
:::

:::carte ref=K19 kp=MATH-105.C2:angle lire=def-cosinus figure=angle-et-longueurs titre="Le mot : cosinus"
Le **cosinus** de l'angle est l'ombre divisée par la longueur de la flèche :
$$\cos\theta = \dfrac{\vec u \cdot \vec v}{\lVert \vec u \rVert \times \lVert \vec v \rVert}.$$
Voici comment trouver celui de $60$°, sans calculatrice.
:::

:::exemple kp=MATH-105.C2:angle ref=K21 pourquoi_apres=2 titre="Un angle à partir de deux listes, résolu"
Quel est l'angle entre $(2\,; 1)$ et $(1\,; 3)$ ?
--- etape but="Le produit scalaire" ---
$2 + 3 = 5$.
--- etape but="Les deux longueurs" ---
$\sqrt{5}$ et $\sqrt{10}$, de produit $\sqrt{50} = 5\sqrt{2}$.
--- etape but="Reconnaître le cosinus" ---
$\dfrac{5}{5\sqrt{2}} = \dfrac{\sqrt{2}}{2}$. C'est celui de $45$° : la diagonale d'un carré de côté $1$ mesure $\sqrt{2}$, et son ombre mesure $1$.
:::

:::carte ref=K22 kp=MATH-105.C2:angle titre="À toi : le cosinus exact"
Trois petits calculs, une seule fraction. Contrôle à la fin que le résultat est bien entre $-1$ et $1$.
:::

:::carte ref=K20 kp=MATH-105.C2:angle titre="Remonter à l'angle"
Les cosinus à connaître vont de $1$ à $-1$ :

| 0° | 45° | 60° | 90° | 120° | 180° |
|---|---|---|---|---|---|
| $1$ | $\frac{\sqrt{2}}{2}$ | $\frac{1}{2}$ | $0$ | $-\frac{1}{2}$ | $-1$ |

Plus l'angle s'ouvre, plus le cosinus baisse. À $120$°, l'ombre est la même qu'à $60$°, de l'autre côté.
:::

:::pont ref=K23 kp=MATH-105.C2:angle domaine=ia titre="Comment un moteur de recherche choisit"
Un texte devient une liste de nombres. Le plus ressemblant n'est pas le plus long ni celui qui répète le plus : c'est celui qui pointe dans la même direction que ta question.
--- apres ---
C'est pour cela que l'on compare des cosinus. Les outils qui rapprochent des phrases de même sens le font aussi, avec des listes de centaines de nombres.
:::

:::piege ref=K24 kp=MATH-105.C2:angle confiance=oui titre="Un cosinus de 1,2"
--- apres ---
C'est le contrôle le moins cher des mathématiques : un cosinus hors de l'intervalle de $-1$ à $1$ signale toujours une erreur. La section suivante démontre pourquoi.
:::

:::recap refs=P2,P3 kp=MATH-105.C2:ombre titre="Sans regarder"
:::

## Jamais plus que le produit des longueurs {#S4}

:::manipuler modele=vecteurs ax=6 ay=-3 ay_min=-3 ay_max=4 ay_pas=1 bx=2 by=1 ref=K25 kp=MATH-105.C2:cauchy-schwarz titre="Le détour qui ne coûte rien"
Deux pas de suite, puis la ligne droite du départ à l'arrivée. Règle le premier pas pour que le détour soit exactement aussi long que la ligne droite.
--- apres ---
Un seul réglage : les deux pas dans la même direction. Partout ailleurs, la ligne droite gagne.
:::

:::predire ref=K26 kp=MATH-105.C2:cauchy-schwarz confiance=oui titre="La valeur impossible"
Tu ne connais pas l'angle. Il peut prendre toutes les valeurs. Certaines réponses restent pourtant interdites.
--- apres ---
Le produit scalaire de deux vecteurs reste toujours entre moins et plus le produit des longueurs. Pour deux flèches du plan, cela se voit. Pour des listes de cinq cents nombres, il faut le démontrer.
:::

:::estompe ref=K27 kp=MATH-105.C2:cauchy-schwarz montrer=1 titre="La démonstration par le discriminant"
**L'idée** : une norme au carré n'est jamais négative. On l'écrit pour toute une famille de vecteurs à la fois, et un trinôme apparaît.
--- etape but="Fabriquer un trinôme" ---
Pour tout $t$ : $\lVert \vec u + t\vec v \rVert^2 = b^2t^2 + 2pt + a^2$, et ce nombre est positif ou nul.
--- etape but="Calculer le discriminant" ---
$(2p)^2 - 4b^2a^2 = 4p^2 - 4a^2b^2$.
--- etape but="Lire son signe" ---
Le trinôme ne change jamais de signe, donc le discriminant est négatif ou nul.
--- etape but="Conclure" ---
$p^2 \leq a^2b^2$, donc $|p| \leq ab$.
:::

:::carte ref=K28 kp=MATH-105.C2:cauchy-schwarz lire=prop-cauchy-schwarz titre="L'inégalité de Cauchy-Schwarz"
Pour deux vecteurs quelconques, avec deux coordonnées ou mille :
$$|\vec u \cdot \vec v| \leq \lVert \vec u \rVert \times \lVert \vec v \rVert.$$
Quand les deux côtés sont égaux, le discriminant est nul : un certain $\vec u + t\vec v$ est le vecteur nul. Que sais-tu alors des deux vecteurs ?
:::

:::predire ref=K29 kp=MATH-105.C2:correlation confiance=oui titre="Un titre qui fait toujours le double"
Voici le mot que tous les gérants emploient. Réponds avec ton intuition, puis on verra le calcul.
--- apres ---
La taille des mouvements a disparu, comme la longueur d'une flèche disparaît d'un cosinus. Ce n'est pas un hasard : c'est le même calcul.
:::

:::carte ref=K30 kp=MATH-105.C2:correlation lire=def-correlation titre="Centrer, puis prendre le cosinus"
La **corrélation** de deux séries est le cosinus de l'angle entre les deux séries **centrées**. Elle est donc toujours entre $-1$ et $1$. Première étape : centrer.
:::

:::exemple kp=MATH-105.C2:correlation ref=K31 pourquoi_apres=1 titre="Une corrélation à la main, résolu"
Trois mois de ventes, $x = (2\,; 6\,; 7)$, et de publicité, $y = (4\,; 3\,; 8)$.
--- etape but="Centrer les deux séries" ---
Les deux moyennes valent $5$. Il reste $(-3\,; 1\,; 2)$ et $(-1\,; -2\,; 3)$.
--- etape but="Produit scalaire" ---
$3 - 2 + 6 = 7$.
--- etape but="Diviser par les longueurs" ---
Les deux normes valent $\sqrt{14}$. Corrélation : $\dfrac{7}{14} = 0{,}5$.
--- etape but="Lire" ---
Les deux séries vont plutôt dans le même sens. Cela ne dit pas laquelle entraîne l'autre.
:::

:::carte ref=K32 kp=MATH-105.C2:correlation titre="À toi, sans aide"
Devine d'abord le signe en lisant les deux séries. Puis centre, multiplie, divise.
:::

:::piege ref=K33 kp=MATH-105.C2:correlation confiance=oui titre="Zéro, donc aucun lien ?"
--- apres ---
Avant de croire une corrélation nulle, regarde le nuage de points. Une courbe en U, un cercle, un lien qui s'inverse : la corrélation n'en voit rien.
:::

:::python kp=MATH-105.C2:correlation titre="Deux séries tirées à pile ou face"
```python
x = [1, -1, -1, 1, 1,
     1, -1, 1, -1, -1]
y = [1, 1, -1, 1, -1,
     1, 1, -1, -1, -1]
s = 0
for i in range(10):
    s = s + x[i] * y[i]
print(s / 10)
```
```sortie
0.2
```
--- apres ---
Chaque série a pour norme $\sqrt{10}$ : diviser par $10$ donne le cosinus. Deux séries sans aucun lien ont un cosinus proche de zéro, rarement zéro tout rond. Une petite corrélation mesurée sur dix jours ne prouve donc rien.
:::

:::pont ref=K34 kp=MATH-105.C2:correlation domaine=finance titre="Deux titres agités, un mélange calme"
C sort plus agité que A. Ajoute pourtant C à A : l'ensemble peut secouer moins que C seul. Le terme croisé fait tout.
--- apres ---
C'est la raison d'être de la diversification. Avec une corrélation de $1$, la norme serait $7$ ; avec $-0{,}5$, elle vaut environ $3{,}6$.
:::

:::recap refs=P4 kp=MATH-105.C2:correlation titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K35 kp=MATH-105.C2:norme-carree titre="À toi : un angle sans rapporteur"
Un géomètre mesure trois distances et en tire un angle. Tu n'as besoin d'aucune formule nouvelle.
--- apres ---
Trois longueurs, un produit scalaire caché dans un carré. Ce développement remplace une formule entière de trigonométrie.
:::

:::carte ref=K36 kp=MATH-105.C2:cauchy-schwarz titre="À toi : le maximum sans dériver"
Trois variables et une contrainte : cela ressemble à un long calcul. Cherche plutôt un produit scalaire.
--- apres ---
L'inégalité donne la borne, et son cas d'égalité donne le point où elle est atteinte. Il faut toujours vérifier les deux.
:::

:::carte ref=K37 kp=MATH-105.C2:cauchy-schwarz titre="À toi : le point le plus proche"
Fais un dessin : une droite, l'origine. Que cherches-tu exactement ?
--- apres ---
Le même outil donne un maximum quand la norme est fixée, un minimum quand le produit scalaire est fixé.
:::

:::carte ref=K38 kp=MATH-105.C2:correlation titre="À toi : trois ennemis mutuels"
Deux titres peuvent toujours s'opposer. Et trois, tous opposés deux à deux ? Cherche jusqu'où on peut aller.
--- apres ---
Quand quelqu'un te donne un tableau de corrélations inventé, il peut être impossible. Une norme au carré négative le trahit.
:::

:::carte ref=K39 kp=MATH-105.C2:ombre titre="À toi : combien d'indices vendre ?"
Vendre trop peu laisse du risque, vendre trop en ajoute. Entre les deux se cache un angle droit.
--- apres ---
Couvrir une position, c'est lui retirer son ombre sur l'indice. Ce qui reste est perpendiculaire à l'indice : ses hausses et ses baisses ne l'expliquent plus.
:::
