## Des listes qui s'additionnent {#S1}

:::mission ref=K01 kp=MATH-105.C1:engendrer retour=S5 titre="Deux commandes presque identiques"
Tu as deux fonds en magasin et deux clients. Leurs commandes ne diffèrent que de $2$ €. Choisis une réponse et dis si tu en es sûr : à la fin du chapitre, un seul coup d'œil te suffira.
--- apres ---
$60$ % de X et $40$ % de Y donnent exactement $(60\,; 22\,; 18)$. Pour l'autre client, l'or et les obligations devraient être égaux, et la moindre part de Y l'interdit. Deux fonds ne remplissent pas l'espace des commandes : seulement un plan, et la seconde passe juste à côté.
:::

:::predire ref=K02 kp=MATH-105.C1:operations titre="Deux comptes n'en font plus qu'un"
Tu n'as besoin d'aucune formule : compte les titres.
--- apres ---
Chaque titre s'additionne avec le même titre, jamais avec un autre. Une liste de nombres rangés dans un ordre fixé s'appelle un **vecteur**.
:::

:::carte ref=K03 kp=MATH-105.C1:operations lire=def-vecteur titre="Un vecteur : une liste dans un ordre fixé"
On écrit $\vec u = (2\,; -1\,; 4)$. Ses nombres sont ses **coordonnées**.
- On additionne case par case.
- $3\vec u$ multiplie **chaque** case par $3$.

Avec deux coordonnées, c'est une flèche du plan ; avec trois, une flèche de l'espace ; avec cinquante, un portefeuille.
:::

:::piege ref=K04 kp=MATH-105.C1:operations confiance=oui titre="Une case de plus"
--- apres ---
Deux vecteurs ne s'additionnent que s'ils ont le même nombre de cases, rangées dans le même ordre. En finance comme en informatique, une liste décalée d'une case donne un résultat qui a l'air normal.
:::

:::python kp=MATH-105.C1:operations titre="Le même calcul pour mille cases"
```python
u = [2, -1, 4]
v = [1, 3, 0]
w = []
for i in range(3):
    w.append(3*u[i] - 2*v[i])
print(w)
print([1, 2] + [3, 4])
```
```sortie
[4, -9, 12]
[1, 2, 3, 4]
```
--- apres ---
La boucle calcule $3\vec u - 2\vec v$, case par case. La dernière ligne est un piège : entre deux listes Python, le signe `+` colle les listes bout à bout. Il n'additionne rien.
:::

:::predire ref=K05 kp=MATH-105.C1:norme titre="La tige dans la caisse"
Tu connais Pythagore dans un rectangle. Une caisse en contient plusieurs : cherche lesquels.
--- apres ---
Pythagore sert deux fois, et une racine défait l'autre : la longueur est la racine de la somme des **trois** carrés. Rien n'interdit d'en mettre quatre, ou cent.
:::

:::carte ref=K06 kp=MATH-105.C1:norme lire=def-norme titre="La longueur d'une liste"
La **norme** de $\vec u$ est la racine de la somme des carrés de ses coordonnées :
$$\lVert \vec u \rVert = \sqrt{u_1^2 + u_2^2 + \dots + u_n^2}.$$
La **distance** entre deux points est la norme de leur différence. En allongeant $3$ fois une flèche, dans un sens ou dans l'autre, on multiplie sa norme par $3$.
:::

:::piege ref=K07 kp=MATH-105.C1:norme confiance=oui titre="Deux flèches bout à bout"
--- apres ---
On additionne les listes, pas les longueurs. $\lVert \vec u + \vec v \rVert$ ne peut jamais dépasser $\lVert \vec u \rVert + \lVert \vec v \rVert$ : c'est le détour d'un triangle. L'égalité demande deux flèches de même direction et de même sens.
:::

:::pont ref=K08 kp=MATH-105.C1:norme domaine=ia titre="Reconnaître un chiffre écrit à la main"
Un ordinateur ne voit pas une image : il reçoit une liste de nombres. Ici trois ; en vrai, des centaines. Comment décide-t-il que deux images se ressemblent ?
--- apres ---
Ranger une image avec sa plus proche voisine est une vraie méthode, l'une des plus simples. Les mots d'un texte sont traités de la même façon : chacun devient une longue liste, et deux mots de sens voisin ont des listes proches.
:::

## Mélanger deux flèches {#S2}

:::manipuler modele=combinaison ux=2 uy=1 vx=-1 vy=2 wx=1 wy=8 a=0 a_min=-1 a_max=4 a_pas=1 b=0 b_min=-1 b_max=4 b_pas=1 maillage=oui masquer=a,b ref=K09 kp=MATH-105.C1:combinaison titre="Deux moteurs, un but"
Chaque curseur allume un moteur ; un cran vaut une seconde. Règle les deux pour que les flèches, mises bout à bout, arrivent sur la cible. Puis réponds avec les deux durées.
--- apres ---
Un seul réglage atteint la cible. Le quadrillage penché montre tous les points d'arrivée possibles avec des durées entières.
:::

:::carte ref=K10 kp=MATH-105.C1:combinaison lire=def-combinaison figure=quadrillage-penche titre="Le mot : combinaison linéaire"
Multiplier chaque vecteur par un nombre, puis additionner :
$$a\vec u + b\vec v.$$
C'est une **combinaison linéaire** de $\vec u$ et de $\vec v$. Les nombres $a$ et $b$ sont ses **coefficients**. Sur la figure, chaque croisement du quadrillage est une combinaison à coefficients entiers.
:::

:::exemple kp=MATH-105.C1:combinaison ref=K11 pourquoi_apres=1 titre="Trouver les coefficients, résolu"
Quels nombres $a$ et $b$ donnent $a(1\,; 2) + b(3\,; -1) = (5\,; 3)$ ?
--- etape but="Lire coordonnée par coordonnée" ---
$a + 3b = 5$ et $2a - b = 3$.
--- etape but="Isoler l'inconnue la plus facile" ---
La seconde donne $b = 2a - 3$.
--- etape but="Reporter" ---
$a + 3(2a - 3) = 5$, donc $7a = 14$ : $a = 2$, puis $b = 1$.
--- etape but="Contrôler en additionnant" ---
$2(1\,; 2) + (3\,; -1) = (5\,; 3)$.
:::

:::estompe ref=K12 kp=MATH-105.C1:combinaison montrer=1 titre="Le même chemin, avec de l'aide"
On traduit, on isole, on reporte, on contrôle. La première traduction est faite.
--- etape but="Première coordonnée" ---
$2a + b = 8$.
--- etape but="Seconde coordonnée" ---
$a - 2b = -1$.
--- etape but="Isoler, reporter" ---
$a = 2b - 1$, donc $2(2b - 1) + b = 8$ : $5b = 10$, $b = 2$ et $a = 3$.
:::

:::predire ref=K13 kp=MATH-105.C1:combinaison confiance=oui titre="Une cible sur le côté"
Dessine les deux flèches : elles pointent presque dans la même direction. Et la cible est plus basse que les deux.
--- apres ---
Un coefficient négatif n'a rien d'anormal : c'est un recul, une vente, un retrait. Les coefficients d'une combinaison linéaire sont des nombres quelconques.
:::

:::pont ref=K15 kp=MATH-105.C1:combinaison domaine=finance titre="Un portefeuille est une combinaison"
Un titre se résume par la liste de ses gains, un par avenir possible. Les coefficients sont les quantités que tu détiens. **Vendre à découvert**, c'est vendre un titre que l'on a emprunté : le coefficient devient négatif.
--- apres ---
Un seul vecteur dit tout : ce que devient le portefeuille dans chaque avenir. Ajouter des titres, c'est additionner des listes.
:::

:::carte ref=K14 kp=MATH-105.C1:combinaison titre="À toi, sans aide"
Traduis, isole, reporte. Puis contrôle ton couple dans la première coordonnée : cela prend cinq secondes et attrape presque toutes les erreurs de signe.
:::

## Ce qu'on peut atteindre {#S3}

:::predire ref=K16 kp=MATH-105.C1:colineaires titre="Un seul nombre pour toute la liste"
Les deux flèches ne se ressemblent pas : leur longueur est différente, leur sens aussi. Un même nombre fait pourtant passer de l'une à l'autre.
--- apres ---
Quand un seul nombre suffit, les deux flèches sont posées sur la même droite. Elles peuvent avoir des longueurs différentes, et même des sens opposés.
:::

:::carte ref=K17 kp=MATH-105.C1:colineaires lire=def-colineaires titre="Le mot : colinéaires"
$\vec u$ et $\vec v$ sont **colinéaires** quand l'un est un multiple de l'autre : $\vec u = k\vec v$ ou $\vec v = k\vec u$. Leurs coordonnées sont alors proportionnelles, avec le même facteur dans **toutes** les cases.
:::

:::classer ref=K18 kp=MATH-105.C1:colineaires titre="Sur la même droite ou pas ?"
Cherche le facteur sur la première case, puis vérifie-le sur toutes les autres. Un des couples cache un cas particulier.
:::

:::manipuler modele=combinaison ux=2 uy=1 vx=-4 vy=-2 wx=3 wy=3 a=1 a_min=-3 a_max=3 a_pas=0.5 b=0 b_min=-2 b_max=2 b_pas=0.5 inatteignable=oui ref=K19 kp=MATH-105.C1:engendrer titre="La cible têtue"
Essaie d'atteindre $(3\,; 3)$. Bouge les deux curseurs autant que tu veux et regarde où passent les arrivées. Puis réponds : parmi quatre autres points, un seul est accessible.
--- apres ---
Deux vecteurs colinéaires n'en valent qu'un : tous leurs mélanges restent sur une droite. Aucun réglage n'atteindra $(3\,; 3)$, même avec des nombres énormes.
:::

:::carte ref=K20 kp=MATH-105.C1:engendrer lire=def-engendrer titre="Le mot : engendrer"
Une famille de vecteurs **engendre** le plan quand **tout** point du plan est l'une de ses combinaisons linéaires. On dit aussi qu'elle est **génératrice**. Un vecteur seul n'engendre qu'une droite.
:::

:::estompe ref=K21 kp=MATH-105.C1:engendrer montrer=1 titre="Prouver que rien ne lui échappe"
**L'idée** : « tout point » se démontre avec un point quelconque $(x\,; y)$. S'il existe des coefficients pour lui, il en existe pour tous.
--- etape but="Traduire" ---
$2a + b = x$ et $a + b = y$.
--- etape but="Faire disparaître b" ---
On soustrait la seconde de la première : $a = x - y$.
--- etape but="Trouver b" ---
$b = y - a = 2y - x$.
:::

:::carte ref=K22 kp=MATH-105.C1:engendrer figure=plan-dans-l-espace titre="Dans l'espace, deux flèches font un plan"
Avec deux flèches non colinéaires de l'espace, on avance dans deux directions. Leurs combinaisons forment un plan qui passe par l'origine, comme sur la figure. Il reste une foule de points au-dessus et au-dessous.
:::

:::carte ref=K23 kp=MATH-105.C1:engendrer titre="À toi : la règle qui reconnaît le plan"
Tous les points d'un plan obéissent à une même règle entre leurs trois coordonnées. Mélange les deux flèches, et lis-la.
--- apres ---
Une équation remplace une infinité d'essais : pour savoir si un point est accessible, il suffit de tester la règle.
:::

:::piege ref=K24 kp=MATH-105.C1:engendrer confiance=oui titre="Trois flèches pour trois dimensions"
--- apres ---
Compter les vecteurs ne suffit pas. Trois vecteurs engendrent l'espace seulement si aucun ne vit déjà dans le plan des deux autres.
:::

:::pont ref=K25 kp=MATH-105.C1:engendrer domaine=physique titre="Pousser dans la bonne direction"
La poussée totale d'une fusée est une combinaison des poussées de ses propulseurs. Peut-on obtenir n'importe quelle direction du plan avec deux propulseurs seulement ?
--- apres ---
En théorie, deux directions suffisent. En pratique, un propulseur ne pousse que dans un sens : ses coefficients sont positifs, et il en faut davantage pour tout couvrir.
:::

:::recap refs=P1,P2 kp=MATH-105.C1:combinaison titre="Sans regarder"
:::

## Un de trop {#S4}

:::predire ref=K26 kp=MATH-105.C1:libre confiance=oui titre="Lequel peut-on jeter ?"
Un magasin garde trois mélanges. L'un d'eux ne sert à rien, puisque l'on peut le fabriquer. Regarde les trois listes : que remarques-tu ?
--- apres ---
« Le vecteur de trop » n'est pas toujours le dernier. Pour ne désigner personne, on dit que la **famille** est liée : ses vecteurs dépendent les uns des autres.
:::

:::carte ref=K27 kp=MATH-105.C1:libre lire=def-liee titre="Fabriquer zéro"
Tout mettre du même côté évite de désigner un coupable. La famille est **liée** quand une combinaison donne $\vec 0$ avec des coefficients qui ne sont **pas tous nuls**. Trouve-la ici.
:::

:::carte ref=K29 kp=MATH-105.C1:libre lire=def-libre titre="Famille libre : la phrase, mot à mot"
Une famille est **libre** quand la **seule** façon d'obtenir $\vec 0$ est de prendre tous les coefficients nuls. Aucun vecteur n'est alors de trop. Le mot « seule » porte toute l'idée. Comment le vérifie-t-on ?
:::

:::piege ref=K30 kp=MATH-105.C1:libre confiance=oui titre="La même phrase, dans un livre"
$$\begin{aligned} &\forall a, b, c \in \mathbb{R}, \\ &a\vec u + b\vec v + c\vec w = \vec 0 \\ &\Rightarrow a = b = c = 0. \end{aligned}$$
Lis : « **quels que soient** les nombres $a$, $b$, $c$, **si** le mélange est nul, **alors** les trois sont nuls ».
--- apres ---
La flèche $\Rightarrow$ va du mélange nul vers les coefficients nuls. Le raisonnement de la question l'a prise à l'envers, et dans ce sens elle est toujours vraie.
:::

:::carte ref=K28 kp=MATH-105.C1:libre titre="À toi : une seule est libre"
Pour montrer qu'une famille est liée, un seul exemple de coefficients suffit. Cherche-le pour chacune.
--- apres ---
Dès que le vecteur nul est dans une famille, elle est liée. Et dans le plan, trois vecteurs sont toujours liés : deux suffisent déjà pour tout atteindre.
:::

:::exemple kp=MATH-105.C1:libre ref=K41 pourquoi_apres=2 titre="Tester trois vecteurs, résolu"
La famille $(1\,; 1\,; 0)$, $(0\,; 1\,; 1)$, $(1\,; 0\,; 1)$ est-elle libre ?
--- etape but="Partir du mélange nul" ---
On suppose $a(1\,; 1\,; 0) + b(0\,; 1\,; 1) + c(1\,; 0\,; 1) = (0\,; 0\,; 0)$.
--- etape but="Lire les trois cases" ---
$a + c = 0$, $a + b = 0$ et $b + c = 0$.
--- etape but="Voir si cela force les zéros" ---
$c = -a$ et $b = -a$, donc la dernière devient $-2a = 0$ : $a = 0$, puis $b = c = 0$. La famille est libre.
:::

:::estompe ref=K31 kp=MATH-105.C1:libre montrer=1 titre="Pourquoi l'écriture est unique"
**L'idée** : si un point s'écrivait de deux façons, la différence des deux écritures fabriquerait zéro.
--- etape but="Tout mettre du même côté" ---
$a\vec u + b\vec v - c\vec u - d\vec v = \vec 0$, puis on regroupe les $\vec u$ et les $\vec v$.
--- etape but="Supposer que c'est possible" ---
On obtient $(a - c)\vec u + (b - d)\vec v = \vec 0$. Si $a - c$ n'est pas nul, on isole $\vec u$ : contradiction.
--- etape but="Conclure" ---
$a = c$, puis $(b - d)\vec v = \vec 0$ avec $\vec v$ non nul : $b = d$.
:::

:::carte ref=K32 kp=MATH-105.C1:libre titre="Et si l'hypothèse manque ?"
La démonstration a servi une seule fois de « non colinéaires ». Voici ce qui arrive quand deux écritures différentes donnent le même vecteur.
:::

:::predire ref=K33 kp=MATH-105.C1:base figure=ensemble-ecart titre="Changer de règles sans bouger le point"
Sur la figure, le point ne bouge pas. Seules changent les deux flèches qui servent à le décrire.
--- apres ---
$(7\,; 3)$ avec les flèches habituelles, un autre couple avec « ensemble » et « écart » : le même point, deux adresses.
:::

:::carte ref=K34 kp=MATH-105.C1:base lire=def-base titre="Le mot : base"
Une **base** du plan est une famille libre qui engendre le plan : rien de trop, rien qui manque. Tout vecteur s'y écrit d'une seule façon. Ses deux coefficients, dans l'ordre de la base, sont ses **coordonnées** dans cette base.
:::

:::pont ref=K35 kp=MATH-105.C1:base domaine=finance titre="Ne garder que l'écart"
Deux entreprises du même secteur montent et baissent souvent ensemble. Un trader pense que l'une fera mieux que l'autre, sans savoir où ira la Bourse. Il achète la première et vend la seconde à découvert.
--- apres ---
Dans la base « ensemble, écart », sa position n'a plus aucune coordonnée « ensemble ». Reste un vrai risque : que l'écart aille dans l'autre sens.
:::

:::recap refs=P3,P4 kp=MATH-105.C1:libre titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K36 kp=MATH-105.C1:combinaison titre="À toi : plus d'actions que le fonds le plus risqué"
Aucun des deux fonds n'atteint $90$ % d'actions. Le mélange, lui, le peut. Que faut-il faire de l'autre fonds ?
--- apres ---
Quand la cible est au-delà de A, on s'éloigne de B. Le signe se devine avant le calcul, et il sert de contrôle.
:::

:::carte ref=K37 kp=MATH-105.C1:libre titre="À toi : trois listes à pas égaux"
Un système à trois équations y mène. Un regard sur les écarts entre les listes y mène plus vite.
--- apres ---
Avant de poser un système, cherche une relation à l'œil : somme, différence, moyenne. C'est souvent elle que l'auteur a cachée.
:::

:::carte ref=K38 kp=MATH-105.C1:norme titre="À toi : le cube à cent dimensions"
Personne ne peut le dessiner. La formule, elle, ne s'en rend pas compte.
--- apres ---
Dans un cube ordinaire, le coin opposé est à $1{,}73$. Plus il y a de dimensions, plus les coins s'éloignent, alors qu'aucun côté ne grandit.
:::

:::carte ref=K39 kp=MATH-105.C1:base titre="À toi : le robot aux deux pas"
Tu peux chercher un chemin pendant des heures. Ou montrer en trois lignes ce qu'il en est.
--- apres ---
Une base atteint tous les points du plan, à condition d'accepter tous les coefficients. Dès qu'on impose des nombres entiers, des points échappent, et l'unicité permet de le prouver d'un coup.
:::

:::carte ref=K40 kp=MATH-105.C1:libre titre="À toi : un titre de trop ?"
Trois avenirs, quatre titres. Réponds sans connaître un seul prix ni un seul gain.
--- apres ---
C'est ainsi que l'on donne un prix à un produit compliqué : on cherche le mélange de titres simples qui fait la même chose dans tous les avenirs.
:::
