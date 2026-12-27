## Rester dans le couloir {#S1}

:::mission ref=K01 kp=MATH-103.C1:couloir retour=S5 titre="Le prix d'un chiffre de plus"
Les banques estiment certains prix en simulant des milliers d'avenirs possibles, puis en faisant la moyenne. Plus on simule, plus on est précis. Mais combien coûte un chiffre de plus ? Choisis, puis dis si tu en es sûr. Le modèle est simplifié.
--- apres ---
Quelle que soit la précision demandée, il existe un nombre de scénarios qui suffit. Voilà exactement ce que veut dire « tendre vers $0$ » : tu l'as déjà compris. Et ici, chaque chiffre de plus coûte cent fois plus de calcul.
:::

:::predire ref=K02 kp=MATH-103.C1:couloir titre="Un capteur qui se calme"
Les premières mesures sont fausses, puis l'affichage se rapproche de la vraie température. Quand peux-tu lui faire confiance, définitivement ?
--- apres ---
Avec une marge dix fois plus petite, il aurait fallu attendre dix fois plus longtemps. Mais il aurait suffi d'attendre.
:::

:::manipuler modele=limite u="4 - 6/n" limite=4 epsilon=1 epsilon_crans=0.25,0.5,1 rang=1 rang_min=1 rang_max=40 rang_pas=1 n_max=60 y_min=-2 y_max=6 ref=K03/1 kp=MATH-103.C1:couloir titre="Tu choisis la marge, tu cherches le rang"
La bande est un couloir autour de $4$. Règle sa marge, puis avance le rang jusqu'à ce que plus aucun point ne sorte, à partir de lui.
--- apres ---
Une marge plus petite, un couloir plus étroit, un rang plus grand. Mais il y en a toujours un.
:::

:::carte ref=K04 kp=MATH-103.C1:couloir lire=def-tend figure=couloir titre="Le mot pour le dire : « tend vers »"
Une suite **tend vers** un nombre si, **quelle que soit la marge** choisie autour de ce nombre, tous les termes finissent par entrer dans le couloir et y rester. Ce nombre est sa **limite**. Les premiers termes ne comptent pas.
:::

:::piege ref=K05 kp=MATH-103.C1:couloir confiance=oui figure=visiteur titre="Le visiteur qui ressort"
--- apres ---
Entrer dans le couloir ne suffit pas. Y revenir souvent non plus. Il faut y **rester** : tous les termes, à partir d'un certain rang.
:::

:::exemple ref=K06 kp=MATH-103.C1:couloir pourquoi_apres=2 titre="Trouver le rang, étape par étape"
À partir de quel rang $u_n = 2 + \dfrac{5}{n^2}$ est-elle à $0{,}05$ près de $2$ ?
--- etape but="Écrire l'écart" ---
$\left\lvert 2 + \dfrac{5}{n^2} - 2 \right\rvert = \dfrac{5}{n^2}$. On ne s'occupe plus que de lui.
--- etape but="Demander qu'il tienne dans la marge" ---
$\dfrac{5}{n^2} \leq 0{,}05$ équivaut à $n^2 \geq 100$, donc à $n \geq 10$.
--- etape but="Vérifier qu'il y reste" ---
Quand $n$ grandit, l'écart diminue : tous les termes à partir du dixième conviennent.
:::

:::estompe ref=K07 kp=MATH-103.C1:couloir montrer=0 titre="À toi : une fraction qui frôle un"
Mêmes gestes : l'écart d'abord, le rang ensuite.
--- etape but="Écrire l'écart" ---
$1 - \dfrac{n}{n+1} = \dfrac{1}{n+1}$.
--- etape but="Demander qu'il tienne dans la marge" ---
$\dfrac{1}{n+1} \leq 0{,}02$ équivaut à $n + 1 \geq 50$, donc à $n \geq 49$.
:::

:::pont ref=K08 kp=MATH-103.C1:couloir domaine=physique titre="Quand la bille a-t-elle atteint sa vitesse ?"
Une bille lâchée dans l'huile accélère, puis semble tomber à vitesse constante. Les livres disent : « elle a atteint sa vitesse limite ».
--- apres ---
En théorie, jamais. En pratique, dès que ton chronomètre ne voit plus la différence. « Atteindre » une limite dépend toujours d'une marge : ici, celle de l'instrument.
:::

:::recap refs=P1,K03/2 titre="Sans regarder"
:::

## La phrase, mot à mot {#S2}

:::predire ref=K09 kp=MATH-103.C1:definition titre="Trois adversaires, puis un quatrième"
Chacun essaie de te mettre en défaut avec sa marge. Tu gagnes si tu trouves un rang.
--- apres ---
Une seule formule bat tous les adversaires possibles. Prouver une limite, c'est exactement cela : une recette qui transforme n'importe quelle marge en rang.
:::

:::carte ref=K10 kp=MATH-103.C1:definition titre="Le déroulement d'une partie"
Un jeu à deux. Toi, tu affirmes : « cette suite tend vers ce nombre ». En face, quelqu'un en doute et choisit la marge la plus gênante possible.
:::

:::carte ref=K11 kp=MATH-103.C1:definition lire=def-limite titre="La même partie, en une phrase"
Les livres écrivent la marge $\varepsilon$ (« epsilon »), et ton rang $N$. L'écart entre le terme et la limite $\ell$ s'écrit $\lvert u_n - \ell \rvert$ : c'est une distance, toujours positive. Le reste de la phrase raconte le jeu, dans l'ordre.
:::

:::piege ref=K12 kp=MATH-103.C1:definition confiance=oui titre="Deux morceaux échangés"
Les mots sont les mêmes. L'ordre a changé : c'est toi qui parles en premier.
--- apres ---
« Pour chaque adversaire, un rang » n'est pas « un rang pour tous les adversaires ». Chaque enfant a une mère ; il n'existe pas une mère de tous les enfants. L'ordre des mots change tout.
:::

:::estompe ref=K13 kp=MATH-103.C1:definition montrer=0 titre="Ta première preuve avec une marge quelconque"
**L'idée** : jouer la partie sans connaître la marge, seulement son nom, $m$.
--- etape but="Trouver ce que n doit atteindre" ---
$\dfrac{1}{n} \leq m$ équivaut à $n \geq \dfrac{1}{m}$, car les deux nombres sont positifs.
--- etape but="Choisir le rang" ---
On prend pour $N$ un entier au moins égal à $\dfrac{1}{m}$. Pour $m = 0{,}03$ : $\dfrac{1}{0{,}03} \approx 33{,}3$, donc $N = 34$.
--- etape but="Conclure" ---
Si $n \geq N$, alors $\dfrac{1}{n} \leq \dfrac{1}{N} \leq m$. La marge était quelconque : $\dfrac{1}{n}$ tend vers $0$.
:::

:::carte ref=K14 kp=MATH-103.C1:definition titre="Deux signes, pour lire les livres"
$\forall$ se lit « pour tout », $\exists$ se lit « il existe ». Avec eux, la définition tient en une ligne :
$$\forall \varepsilon > 0, \; \exists N, \; \forall n \geq N, \; \lvert u_n - \ell \rvert \leq \varepsilon.$$
Ce n'est qu'une sténographie. Lis toujours la phrase en français.
:::

:::manipuler modele=limite u="(-1)^n" limite=0 limite_min=-1.5 limite_max=1.5 limite_pas=0.5 epsilon=0.5 rang=1 rang_min=1 rang_max=20 rang_pas=1 n_max=24 y_min=-2.5 y_max=2.5 sans_limite=oui ref=K15 kp=MATH-103.C1:sans-limite titre="Attrape-la"
La suite saute de $-1$ à $1$. Déplace le couloir de haut en bas, puis avance le rang. Cherche une hauteur qui garde tous les points.
--- apres ---
Rester entre deux nombres n'oblige pas une suite à se fixer. « Bornée » et « a une limite » sont deux choses différentes.
:::

:::carte ref=K16 kp=MATH-103.C1:sans-limite lire=def-infini titre="Même jeu, avec un plancher"
Pour l'infini, l'adversaire ne donne plus une marge mais un **plancher** $A$, aussi haut qu'il veut. Tu réponds par un rang à partir duquel tous les termes sont au moins égaux à $A$. On dit que la suite **tend vers** $+\infty$.
:::

:::piege ref=K17 kp=MATH-103.C1:sans-limite confiance=oui titre="Elle monte, elle retombe"
--- apres ---
Dépasser tous les nombres ne suffit pas : il faut **rester** au-dessus. C'est la même exigence que dans le couloir.
:::

:::pont ref=K18 kp=MATH-103.C1:couloir domaine=finance titre="Pourquoi personne ne connaît le rendement moyen"
En 2025, sur $250$ jours, le rendement moyen d'un jour du fonds SPY, qui suit $500$ grandes sociétés américaines, a été de $0{,}0727$ %. L'erreur typique sur cette moyenne vaut environ $0{,}078$ % : plus que la moyenne.
--- apres ---
Une vie d'investisseur pour un seul chiffre de plus, en supposant que rien ne change entre-temps. Tout le monde a une opinion sur le rendement moyen ; personne ne le connaît.
:::

:::recap refs=P2,K19 kp=MATH-103.C1:sans-limite titre="Sans regarder"
:::

## Calculer sans revenir à la phrase {#S3}

:::predire ref=K20 kp=MATH-103.C1:operations titre="Deux petites erreurs, une somme"
Deux suites se rapprochent chacune de leur limite. On les ajoute.
--- apres ---
Deux erreurs petites donnent une erreur petite. Il reste à en faire une preuve : pour tenir une marge sur la somme, que faut-il exiger de chaque suite ?
:::

:::estompe ref=K21 kp=MATH-103.C1:operations montrer=0 titre="La limite d'une somme, démontrée"
**L'idée** : partager la marge entre les deux suites.
--- etape but="Partager la marge" ---
On demande à chaque suite d'être à $\dfrac{m}{2}$ près de sa limite : c'est possible, puisqu'elles en ont une.
--- etape but="Attendre les deux" ---
À partir du plus grand des deux rangs, les deux suites obéissent.
--- etape but="Ajouter les écarts" ---
L'écart de la somme est au plus $\dfrac{m}{2} + \dfrac{m}{2} = m$. La limite d'une somme est donc la somme des limites.
:::

:::carte ref=K22 kp=MATH-103.C1:operations lire=prop-operations titre="Les règles qui évitent la phrase"
Quand deux suites ont chacune pour limite un nombre, la limite de la somme est la somme des limites, celle du produit est le produit. Pour le quotient, pareil, **si le bas ne tend pas vers** $0$. Désormais, tu peux calculer sans chercher de rang.
:::

:::classer ref=K23 kp=MATH-103.C1:operations titre="La règle conclut, ou elle se tait"
Et quand une des suites part à l'infini ? Parfois on conclut, parfois on ne peut rien dire.
:::

:::piege ref=K24 kp=MATH-103.C1:operations confiance=oui titre="L'inverse d'un nombre minuscule"
--- apres ---
$\dfrac{1}{0{,}001}$ est énorme, mais $\dfrac{1}{-0{,}001}$ l'est aussi, de l'autre côté. Un dénominateur qui tend vers $0$ demande toujours : par le haut, ou par le bas ?
:::

:::carte ref=K25 kp=MATH-103.C1:operations lire=prop-qn titre="Multiplier sans fin par le même nombre"
Si $q$ est strictement entre $-1$ et $1$, $q^n$ tend vers $0$. Si $q > 1$, $q^n$ tend vers $+\infty$. Si $q = 1$, rien ne bouge. Et si $q \leq -1$, la suite saute sans se fixer.
:::

:::predire ref=K26 kp=MATH-103.C1:gendarmes titre="Un terme qui ne se décide pas"
Les règles demandent que chaque morceau ait une limite. Ici, l'un d'eux n'en a pas.
--- apres ---
On voudrait dire : « $(-1)^n$ saute, mais il reste petit, donc il ne compte pas ». Cette phrase devient une preuve avec deux gendarmes.
:::

:::carte ref=K27 kp=MATH-103.C1:gendarmes lire=prop-gendarmes titre="Deux gendarmes et un suspect"
Deux gendarmes encadrent un suspect et marchent vers la même porte. Le suspect passera par cette porte, même si on ignore tout de sa démarche. Une suite coincée entre deux suites qui ont **la même** limite a cette limite.
:::

:::estompe ref=K28 kp=MATH-103.C1:gendarmes montrer=0 titre="Encadrer, puis conclure"
$(-1)^n$ ne vaut que $-1$ ou $1$. Sers-t'en pour coincer le numérateur.
--- etape but="Encadrer le numérateur" ---
$-3 \leq 3(-1)^n \leq 3$, donc le numérateur est entre $8n - 3$ et $8n + 3$.
--- etape but="Diviser" ---
Le dénominateur est positif, l'ordre est gardé : $\dfrac{8n-3}{2n+1} \leq u_n \leq \dfrac{8n+3}{2n+1}$.
--- etape but="Conclure" ---
Les deux bouts tendent vers $\dfrac{8}{2} = 4$, donc $u_n$ aussi.
:::

:::recap refs=P3,K16 titre="Sans regarder"
:::

## Quand les règles se taisent {#S4}

:::predire ref=K29 kp=MATH-103.C1:terme-dominant titre="L'infini sur l'infini"
La règle du quotient se tait. Alors fais comme un physicien : prends des nombres énormes et regarde.
--- apres ---
Les nombres donnent la réponse, pas la preuve. Pour prouver, il faut transformer la fraction jusqu'à ce que la règle du quotient reparle.
:::

:::exemple ref=K30 kp=MATH-103.C1:terme-dominant pourquoi_apres=1 titre="Faire parler la règle"
On reprend $\dfrac{3n^2 + 5n}{2n^2 + 7}$.
--- etape but="Mettre le terme le plus fort en facteur" ---
$\dfrac{n^2\left(3 + \frac{5}{n}\right)}{n^2\left(2 + \frac{7}{n^2}\right)}$.
--- etape but="Simplifier" ---
$\dfrac{3 + \frac{5}{n}}{2 + \frac{7}{n^2}}$ : plus aucun infini.
--- etape but="Appliquer la règle du quotient" ---
Le haut tend vers $3$, le bas vers $2$ : la limite est $\dfrac{3}{2}$.
:::

:::estompe ref=K31 kp=MATH-103.C1:terme-dominant montrer=0 titre="Un degré de plus, un signe en plus"
Le terme le plus fort n'est pas forcément écrit en premier.
--- etape but="Factoriser le haut" ---
$4n - n^3 = n^3\left(\dfrac{4}{n^2} - 1\right)$.
--- etape but="Factoriser le bas" ---
$2n^3 + 1 = n^3\left(2 + \dfrac{1}{n^3}\right)$.
--- etape but="Conclure" ---
Il reste $\dfrac{-1}{2}$.
:::

:::classer ref=K32 kp=MATH-103.C1:terme-dominant titre="Trois fois la même forme"
Chaque suite est une différence de deux quantités qui partent à l'infini.
:::

:::carte ref=K33 kp=MATH-103.C1:terme-dominant lire=def-infini-fonction titre="La même idée pour une fonction"
Quand $x$ devient aussi grand que l'on veut, on joue au même jeu : l'adversaire donne une marge, tu réponds par un nombre à partir duquel $f(x)$ reste dans le couloir. Seule différence : $x$ n'est plus forcément un entier. Les calculs sont les mêmes.
:::

:::predire ref=K34 kp=MATH-103.C1:croissances confiance=oui titre="Un pour cent contre un carré"
Mille étapes de course, et l'écart est énorme.
--- apres ---
Une avance ne dit rien du vainqueur. Ce qui compte, c'est le gain en pour cent à chaque étape : celui de l'exponentielle est fixe, celui du carré fond.
:::

:::manipuler modele=fonction famille=exponentielle u0=1 taux=0.1 compare=trinome compare_a=1 compare_b=0 compare_c=0 x=10 x_min=0 x_max=120 x_pas=1 y_min=0 y_max=30000 nom_a="exponentielle" nom_b="carré" ref=K35 kp=MATH-103.C1:croissances titre="La tortue exponentielle"
Avec $10$ % par étape, la course est plus courte. Avance étape par étape et compare les deux hauteurs.
--- apres ---
Le gain du carré, environ $\dfrac{2}{n}$ par étape, finit toujours par passer sous celui de l'exponentielle, même minuscule. La carte suivante cherche ce moment pour $1$ %.
:::

:::python kp=MATH-103.C1:croissances titre="Avec un pour cent : le moment du dépassement"
```python
for n in [1000, 1400, 1465, 1466, 2000]:
    print(n, 1.01**n > n**2)
```
```sortie
1000 False
1400 False
1465 False
1466 True
2000 True
```
:::

:::carte ref=K36 kp=MATH-103.C1:croissances lire=prop-croissances figure=trois-courses titre="L'ordre d'arrivée"
À l'infini, trois familles, toujours dans le même ordre : les logarithmes, puis les puissances de $n$, puis les exponentielles de base plus grande que $1$. Le quotient d'une famille par la suivante tend vers $0$. Une racine est une puissance : $\sqrt{n} = n^{1/2}$.
:::

:::recap refs=P4,K37 kp=MATH-103.C1:croissances titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K38 kp=MATH-103.C1:definition titre="Qui a le droit de dépasser ?"
Pas de calcul ici : seulement la définition, lue avec soin.
:::

:::carte ref=K39 kp=MATH-103.C1:terme-dominant titre="Une racine moins un entier"
Commence par estimer avec un très grand nombre. La preuve vient après.
:::

:::carte ref=K40 kp=MATH-103.C1:sans-limite titre="Une infinité de pertes"
Une infinité de pertes, chacune plus petite que la précédente. Ne calcule pas chaque valeur : cherche ce qui se simplifie.
:::

:::carte ref=K41 kp=MATH-103.C1:croissances titre="Deux monstres"
Aucune calculatrice n'écrira ces nombres. Il existe pourtant un outil qui fait descendre les exposants.
:::

:::carte ref=K42 kp=MATH-103.C1:sans-limite confiance=oui titre="Des pertes de plus en plus petites"
Autre fonds, autres pertes. Attention à la ressemblance.
:::
