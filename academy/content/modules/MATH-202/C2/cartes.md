## Une variable bouge, l'autre attend {#S1}

:::mission ref=K01 kp=MATH-202.C2:plus-forte-pente retour=S5 titre="Dix mètres de batterie"
Un feu couve sous la tourbe. Un drone cherche le point le plus chaud. Il ne voit pas la carte : il connaît seulement la température sous lui, et ses deux pentes. Elles ne changent pas sur $10$ m.
--- apres ---
Le drone lit cette direction dans ses deux pentes : c'est celle du gradient. Aucune autre ne fait mieux, et tu sais le prouver.
:::

:::predire ref=K02 kp=MATH-202.C2:partielle titre="Deux lettres, une dérivée ?"
Tu sais dériver quand il y a **une** lettre. Ici, il y en a deux. Le chapitre 1 a donné l'astuce : bloquer.
--- apres ---
$y$ bloqué est un **nombre**. Il reste devant $x^2$, comme n'importe quel facteur.
:::

:::manipuler modele=secante f="3*x^2 - 4*x" a=2 h=1 h_crans=-1,-0.5,-0.1,-0.01,0.01,0.1,0.5,1 x_min=0 x_max=4 masquer=derivee ref=K03 kp=MATH-202.C2:partielle titre="La pente de la coupe"
La courbe est la coupe $y = 3$ de $f$. Rapproche le second point et regarde vers quelle pente tu vas.
--- apres ---
C'est une dérivée ordinaire, prise sur une coupe. Rien de neuf à calculer : il suffit de savoir qui bouge.
:::

:::carte ref=K04/1 kp=MATH-202.C2:partielle lire=def-partielle titre="Le mot : dérivée partielle"
La **dérivée partielle** $\partial_x f$ est la pente de $f$ quand **seul $x$ bouge**. Pour $\partial_y f$, c'est $x$ qui attend. Le signe $\partial$ se lit « d rond ». On écrit aussi $\frac{\partial f}{\partial x}$.
:::

:::piege ref=K05 kp=MATH-202.C2:partielle confiance=oui titre="Le terme qui disparaît"
Deux termes. Un seul contient la lettre qui bouge.
--- apres ---
Un facteur bloqué **reste**. Un terme entier bloqué **disparaît**. C'est la même règle que $5x^2 + 7$.
:::

:::recap refs=P1 titre="Sans regarder"
:::

## Le gradient et toutes les directions {#S2}

:::carte ref=K06/1 kp=MATH-202.C2:gradient lire=def-gradient titre="Le mot : gradient"
Deux pentes par point : on les range dans une flèche. Le **gradient** est $\nabla f = (\partial_x f \,; \partial_y f)$, et se lit « nabla $f$ ». Il se dessine **sur la carte**, à plat, au point où on l'a calculé.
:::

:::python kp=MATH-202.C2:gradient titre="Le gradient sans formule"
```python
def f(x, y):
    return x**2 * y + 3 * y**2

h = 0.001
print(round((f(2 + h, 1) - f(2, 1)) / h, 1))
print(round((f(2, 1 + h) - f(2, 1)) / h, 1))
```
```sortie
4.0
10.0
```
--- apres ---
Le drone fait la même chose : un petit pas vers l'est, un petit pas vers le nord, et deux divisions. Il n'a besoin d'aucune formule.
:::

:::predire ref=K07 kp=MATH-202.C2:directionnelle titre="Entre l'est et le nord"
On connaît la pente vers l'est et la pente vers le nord. Et entre les deux ?
--- apres ---
On ajoute les deux gains, mais chacun pour la distance **vraiment** parcourue dans son sens. C'est un produit scalaire.
:::

:::carte ref=K08/1 kp=MATH-202.C2:directionnelle lire=prop-directionnelle figure=ombre titre="La pente dans une direction"
On prend une flèche $u$ de longueur $1$. La pente dans sa direction est $\nabla f \cdot u$ : la longueur de l'ombre du gradient sur elle. On la note $D_u f$, la **dérivée directionnelle**.
:::

:::exemple ref=K09 kp=MATH-202.C2:directionnelle pourquoi_apres=1 titre="Vérifier le plan de vol"
Le gradient du drone est $(0{,}05 \,; 0{,}12)$. La direction proposée : $(5 \,; 12)$.
--- etape but="Ramener la flèche à un mètre" ---
$\sqrt{25 + 144} = 13$, donc $u = \left(\frac{5}{13} \,; \frac{12}{13}\right)$.
--- etape but="Faire le produit scalaire" ---
$\frac{0{,}05 \times 5 + 0{,}12 \times 12}{13} = \frac{1{,}69}{13} = 0{,}13$ °C par mètre.
--- etape but="Compter les dix mètres" ---
$10 \times 0{,}13 = 1{,}3$ °C.
:::

:::estompe ref=K10 kp=MATH-202.C2:directionnelle montrer=1 parties=b,c titre="À toi : une descente"
$f(x \,; y) = x^2y + 3y^2$ et $\nabla f(2 \,; 1) = (4 \,; 10)$. On part vers $(3 \,; -4)$.
--- etape but="La longueur" ---
$\sqrt{9 + 16} = 5$.
--- etape but="La direction unitaire" ---
$\frac15(3 \,; -4) = (0{,}6 \,; -0{,}8)$.
--- etape but="La pente" ---
$4 \times 0{,}6 - 10 \times 0{,}8 = -5{,}6$.
:::

:::piege ref=K11 kp=MATH-202.C2:directionnelle confiance=oui titre="Cinquante ou cinq cents ?"
Un pompier calcule deux fois la même pente. Il trouve deux nombres.
--- apres ---
Un produit scalaire grandit avec la flèche. Une pente, non. Toujours **diviser par la longueur** d'abord.
:::

:::recap refs=P2,K04/2 titre="Sans regarder"
:::

## Pourquoi lui et pas un autre {#S3}

:::manipuler modele=secante f="3*x + 4*racine(1 - x^2)" a=0.1 a_min=0.1 a_max=0.9 a_pas=0.1 h=0.01 h_crans=-0.01,0.01 x_min=0 x_max=1 y_min=0 y_max=6 sans=derivee nom_x="1re coordonnée de u" nom_y="pente" ref=K12 kp=MATH-202.C2:plus-forte-pente titre="Faire tourner la direction"
$\nabla f = (3 \,; 4)$. Le réglage fait tourner la flèche $u = (x \,; \sqrt{1 - x^2})$. Cherche la pente la plus forte.
--- apres ---
$(0{,}6 \,; 0{,}8)$, c'est $(3 \,; 4)$ divisé par $5$ : la direction du gradient lui-même. Et la pente vaut $5$ : sa longueur. Un hasard ?
:::

:::predire ref=K13 kp=MATH-202.C2:plus-forte-pente titre="Dix essais, et la onzième ?"
Sur le terrain, on n'a pas de curseur. On essaie quelques directions, et on garde la meilleure.
--- apres ---
Tes réglages non plus n'ont pas tout essayé. Il faut un argument qui parle de **toutes** les directions d'un coup.
:::

:::estompe ref=K15 kp=MATH-202.C2:plus-forte-pente montrer=0 titre="La preuve, en trois pas"
**L'idée** : la pente est un produit scalaire, et un produit scalaire ne dépasse jamais le produit des longueurs.
--- etape but="Majorer" ---
Cauchy-Schwarz : $\nabla f \cdot u \leq \lVert \nabla f \rVert \, \lVert u \rVert$.
--- etape but="Utiliser la longueur de u" ---
$\lVert u \rVert = 1$, donc la pente ne dépasse pas $\lVert \nabla f \rVert$.
--- etape but="Trouver qui atteint le maximum" ---
Il y a égalité quand $u$ a la direction et le sens du gradient. Et seulement là, si $\nabla f \neq (0 \,; 0)$.
:::

:::carte ref=K14/1 kp=MATH-202.C2:plus-forte-pente lire=prop-plus-forte-pente titre="Ce que dit le gradient"
Le gradient montre la direction qui **monte le plus vite**. Sa longueur est la pente dans cette direction. À l'opposé, on descend le plus vite. À angle droit, la pente est nulle.
:::

:::classer ref=K16 kp=MATH-202.C2:plus-forte-pente figure=trois-fleches titre="Trois flèches depuis A"
Le gradient en A est $(3 \,; 4)$. Trois départs possibles.
:::

:::piege ref=K17 kp=MATH-202.C2:plus-forte-pente confiance=oui titre="Tout droit vers le feu ?"
Le pompier au sol veut gagner du temps : une seule mesure, puis tout droit.
--- apres ---
On monte un peu, on recalcule, on repart. Suivre $-\nabla f$ ainsi, pas à pas, s'appelle la **descente de gradient** : c'est ainsi qu'on règle beaucoup de modèles d'intelligence artificielle.
:::

:::recap refs=P3,K06/2 titre="Sans regarder"
:::

## Le plan qui remplace le relief {#S4}

:::predire ref=K18 kp=MATH-202.C2:approximation titre="Sans calculatrice"
$f(x \,; y) = x^2y + 3y^2$. On bouge à peine : $x$ gagne $0{,}1$ et $y$ perd $0{,}1$.
--- apres ---
Avec trois multiplications de tête, tu es à $0{,}001$ de la vérité.
:::

:::carte ref=K19/1 kp=MATH-202.C2:approximation lire=prop-approximation titre="Estimer une petite variation"
Près de $A = (a \,; b)$, si $f$ est **lisse** :
$$f(a + h \,; b + k) \approx f(A) + \partial_x f(A)\,h + \partial_y f(A)\,k$$
Lisse veut dire ici : des dérivées partielles continues près de $A$.
:::

:::piege ref=K20 kp=MATH-202.C2:approximation confiance=oui figure=plan-pose titre="Un pas de géant"
Le relief et le plan, vus de côté le long du même trajet.
--- apres ---
Près de $A$, on ne les distingue pas. Plus loin, le relief tourne et le plan continue tout droit. L'estimation est **locale**.
:::

:::carte ref=K21 kp=MATH-202.C2:plan-tangent lire=def-plan-tangent titre="Le mot : plan tangent"
À une variable, on remplaçait la courbe par sa tangente. À deux, on remplace le relief par un plan, le **plan tangent** : même hauteur en $A$, mêmes pentes en $A$.
:::

:::estompe ref=K22 kp=MATH-202.C2:plan-tangent montrer=1 parties=b,c titre="À toi : un plan complet"
$f(x \,; y) = x^2 + 3y^2$ en $(1 \,; 2)$.
--- etape but="La hauteur" ---
$f(1 \,; 2) = 1 + 12 = 13$.
--- etape but="Les pentes, au point" ---
$(2x \,; 6y)$ donne $(2 \,; 12)$.
--- etape but="Assembler" ---
$13 + 2(x - 1) + 12(y - 2) = 2x + 12y - 13$.
:::

:::pont ref=K23 kp=MATH-202.C2:approximation domaine=finance titre="Le temps passe, le taux monte"
Titre fictif, une seule somme versée à la fin. Son prix dépend de deux entrées, qui bougent en même temps.
--- apres ---
Un trésorier estime ainsi, de tête, l'effet de deux chocs à la fois. L'écart de $0{,}38$ € vient de la taille des pas : le prix n'est pas un plan.
:::

:::pont ref=K24 kp=MATH-202.C2:approximation domaine=physique titre="Une erreur de chronomètre"
Usain Bolt, $100$ m en $9{,}58$ s : $10{,}44$ m/s de moyenne. Que devient ce résultat si le chrono se trompe un peu ?
--- apres ---
Dérivée partielle, fois erreur de mesure : c'est ainsi qu'on dit combien vaut un résultat d'expérience. Tu le referas dans chaque compte rendu de physique.
:::

:::piege ref=K25 kp=MATH-202.C2:plan-tangent confiance=oui titre="Deux pentes, et pas de plan"
La fonction « déchirée » du chapitre 1 revient. On lui calcule quand même ses deux dérivées partielles.
--- apres ---
Avoir deux dérivées partielles ne suffit pas. Le plan tangent, l'estimation et $\nabla f \cdot u$ demandent une fonction **lisse**. Polynômes, exponentielles : aucun souci.
:::

:::travail duree=30 titre="Le gradient de ta pièce"
Prends une grandeur qui dépend de deux entrées près de toi : l'aire d'une table, le prix d'un trajet selon la distance et l'heure, la température dans une pièce. Mesure, bouge une entrée, puis l'autre.
--- grille ---
- Les deux entrées et leurs unités sont écrites.
- Chaque pente est calculée avec **une** seule entrée qui bouge.
- L'effet des deux changements à la fois est estimé, puis mesuré.
- L'écart entre les deux est noté.
--- apres ---
Un petit écart est normal : c'est ce que le plan ne voit pas.
:::

:::recap refs=P4,K14/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K26 kp=MATH-202.C2:directionnelle titre="À toi : deux pentes en oblique"
**Par où attaquer** : appelle le gradient $(a \,; b)$. Chaque pente connue donne une équation.
:::

:::carte ref=K27 kp=MATH-202.C2:approximation titre="À toi : une racine de tête"
**Par où attaquer** : quel point voisin donne une racine exacte ?
:::

:::carte ref=K28 kp=MATH-202.C2:approximation titre="À toi : le cylindre"
**Par où attaquer** : combien de fois le rayon apparaît-il dans la formule du volume ?
:::

:::carte ref=K29 kp=MATH-202.C2:directionnelle titre="À toi : plat deux fois"
**Par où attaquer** : écris les deux pentes nulles avec le gradient $(a \,; b)$.
:::

:::carte ref=K30 kp=MATH-202.C2:plan-tangent confiance=oui titre="À toi : la formule prise en défaut"
**Par où attaquer** : ne fais confiance à aucune formule. Avance d'un petit pas $t$ et mesure.
:::
