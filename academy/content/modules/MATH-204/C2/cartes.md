## L'écart qui fond {#S1}

:::mission ref=K01 kp=MATH-204.C2:refroidir retour=S8 titre="Le café oublié"
Tu as posé ton café et tu as répondu à un message. À quelle température le retrouves-tu ?
--- apres ---
Ce n'est pas la température qui fond, c'est l'**écart** avec la pièce. La même équation gouverne un thermomètre, un condensateur et une cuve.
:::

:::carte ref=K17/1 kp=MATH-204.C2:refroidir titre="La vitesse de refroidissement"
La loi de Newton : on refroidit d'autant plus vite qu'on est loin de la température de la pièce.
:::

## Reconnaître {#S2}

:::carte ref=K28/1 kp=MATH-204.C2:reconnaitre lire=def-lineaire titre="Mettre y' tout seul"
Avant toute méthode, une forme : $y' + p\,y = q$. Les lettres $p$ et $q$ peuvent dépendre de $x$.
:::

:::classer ref=K04 kp=MATH-204.C2:reconnaitre titre="Linéaire, oui ou non ?"
Ne regarde que $y$ et $y'$. Ce qui arrive à $x$ ne compte pas.
:::

:::piege ref=K27 kp=MATH-204.C2:reconnaitre confiance=oui titre="La pièce chauffe aussi"
Au chapitre précédent, la pièce restait à $20$ °C. Plus maintenant.
--- apres ---
Séparer demande un produit. Le facteur intégrant demande seulement que $y$ soit **seul**, sans carré ni cosinus.
:::

:::recap refs=P1,K28/2,K28/3 titre="Trouver p"
:::

## Le facteur qui répare {#S3}

:::predire ref=K02 kp=MATH-204.C2:facteur titre="Une dérivée bien pratique"
Un produit de deux fonctions. L'une est une exponentielle.
--- apres ---
Lis-le à l'envers : multiplié par $e^{2x}$, le morceau $y' + 2y$ devient **une seule dérivée**.
:::

:::carte ref=K03/1 kp=MATH-204.C2:facteur lire=prop-facteur titre="Choisir la bonne exponentielle"
$y' + p\,y$ n'est la dérivée de rien. Il lui manque un facteur.
:::

:::estompe ref=K06 kp=MATH-204.C2:facteur montrer=0 titre="Une équation, de bout en bout"
**L'idée** : multiplier, reconnaître une dérivée, puis prendre une primitive.
--- etape but="Multiplier par le facteur" ---
$e^{2x}(y' + 2y) = 6e^{2x}$.
--- etape but="Prendre une primitive" ---
$y\,e^{2x} = 3e^{2x} + C$.
--- etape but="Isoler, puis fixer la constante" ---
$y = 3 + Ce^{-2x}$, et $1 = 3 + C$.
:::

:::carte ref=K05 kp=MATH-204.C2:facteur titre="La méthode, en cinq gestes"
Tu viens de les faire tous. Dans quel ordre ?
:::

:::carte ref=K08/1 kp=MATH-204.C2:facteur titre="Quand p dépend de x"
La recette ne change pas : une primitive de $p$, puis son exponentielle.
:::

:::exemple ref=K09/1 kp=MATH-204.C2:facteur pourquoi_apres=1 titre="Un facteur déjà là"
Exemple : $x\,y' + y = 10x$, $x > 0$, $y(1) = 8$. Combien vaut $y(3)$ ? À toi ensuite.
--- etape but="Reconnaître la dérivée" ---
$x\,y' + y = (x\,y)'$.
--- etape but="Prendre une primitive" ---
$x\,y = 5x^2 + K$.
--- etape but="La condition, puis la valeur" ---
$8 = 5 + K$, donc $K = 3$. En $3$ : $3y = 48$, donc $y = 16$.
:::

:::recap refs=P2,K03/2,K09/2 titre="Des facteurs, vite"
:::

## Une solution, plus toutes les autres {#S4}

:::predire ref=K10 kp=MATH-204.C2:structure titre="L'écart entre deux solutions"
Deux départs différents, une même équation.
--- apres ---
Connaître **une** solution suffit : toutes les autres s'en écartent d'un $Ce^{-x}$, qui fond.
:::

:::carte ref=K11/1 kp=MATH-204.C2:structure figure=famille2 lire=prop-structure titre="La courbe qui attire les autres"
Si $p$ et $q$ sont des nombres, une solution ne bouge jamais. Cherche-la en premier.
:::

:::carte ref=K13/1 kp=MATH-204.C2:structure titre="Imiter le second membre"
À droite, une exponentielle. Essaie la même à gauche, avec un coefficient à régler.
:::

:::piege ref=K14 kp=MATH-204.C2:structure confiance=oui titre="L'imitation qui échoue"
Tu essaies la même exponentielle, comme avant. Cette fois, tout s'annule.
--- apres ---
Quand l'imitation est déjà solution **sans** second membre, multiplie-la par $x$.
:::

:::carte ref=K07/1 kp=MATH-204.C2:structure titre="Constante, plus ce qui fond"
Deux morceaux : l'un reste, l'autre fond. Ne fais fondre que le bon.
:::

:::recap refs=P3,K13/2,K11/2 titre="Solution particulière, encore"
:::

## Refroidir {#S5}

:::manipuler modele=fonction famille=exponentielle u0=64 taux=-0.1 x=0 x_min=0 x_max=30 x_pas=1 niveau=16 y_min=0 y_max=70 nom_x="minutes" nom_y="écart avec la pièce" unite_y=°C lettre=t sans=formule masquer=antecedent ref=K18 kp=MATH-204.C2:refroidir titre="Quand boire ?"
Avance dans le temps et surveille l'écart, pas la température.
--- apres ---
L'écart fond vite au début, lentement à la fin. Il ne devient jamais tout à fait nul.
:::

:::carte ref=K16/1 kp=MATH-204.C2:refroidir lire=prop-relaxation titre="Trois divisions par deux"
Écart, division, retour à la température. Toujours dans cet ordre.
:::

:::piege ref=K26 kp=MATH-204.C2:refroidir confiance=oui titre="Et pour une boisson froide ?"
La formule contient un signe moins. Est-ce qu'elle refroidit tout ?
--- apres ---
Le signe moins ramène **vers** l'équilibre, d'en haut comme d'en bas.
:::

:::recap refs=P4,K16/2,K17/2 titre="Écarts et vitesses"
:::

## Charger {#S6}

:::pont ref=K21 kp=MATH-204.C2:circuit domaine=physique titre="Le café électrique"
Le courant $i$ remplit le condensateur. Plus celui-ci est plein, moins le courant passe.
:::

:::carte ref=K19/1 kp=MATH-204.C2:circuit lire=def-tau titre="Un temps caché dans le circuit"
Une résistance freine, un condensateur stocke. Ensemble, ils fixent une durée.
:::

:::carte ref=K20/1 kp=MATH-204.C2:circuit figure=charge titre="Après un seul τ"
Au départ, la charge fonce droit vers la pile. Puis elle ralentit.
:::

:::predire ref=K22 kp=MATH-204.C2:circuit titre="Quand est-ce fini ?"
En théorie, jamais. En pratique, un ingénieur a besoin d'une réponse.
--- apres ---
À chaque $\tau$, il reste $37$ % de ce qui manquait. Cinq fois de suite, et il n'en reste presque rien.
:::

:::recap refs=P5,K19/2,K20/2 titre="Volts et secondes"
:::

## Ce qui entre, ce qui sort {#S7}

:::estompe ref=K31 kp=MATH-204.C2:bilan montrer=0 titre="Une cuve d'eau salée"
**L'idée** : la vitesse de changement, c'est ce qui entre moins ce qui sort.
--- etape but="Ce qui entre" ---
$5 \times 3 = 15$ g par minute.
--- etape but="Ce qui sort" ---
$\frac{5}{100}$ de la cuve, donc $0{,}05\,q$ grammes par minute.
--- etape but="L'équilibre" ---
$15 = 0{,}05\,q$, donc $q = 300$ g.
:::

:::carte ref=K24/1 kp=MATH-204.C2:bilan titre="À un instant donné"
Pas besoin de résoudre : l'équation donne la vitesse tout de suite.
:::

:::pont ref=K25/1 kp=MATH-204.C2:bilan domaine=finance titre="Une cuve d'argent"
Tes versements entrent. Rien ne sort, et les intérêts s'ajoutent d'eux-mêmes.
:::

:::recap refs=P6,K24/2,K23/1 titre="Entrées et sorties"
:::

## Comme en examen {#S8}

:::piege ref=K29 kp=MATH-204.C2:structure confiance=oui titre="Un départ bien choisi"
Avant de sortir la méthode, regarde la condition de départ.
--- apres ---
Partie de l'équilibre, la solution y **reste**. Cherche toujours la solution constante d'abord.
:::

:::carte ref=K12/1 kp=MATH-204.C2:structure titre="Imiter une droite"
Le second membre est une droite. Essaie une droite, décalée.
:::

:::carte ref=K15 kp=MATH-204.C2:structure titre="Additionner deux solutions"
Deux problèmes simples, un problème compliqué. Le lien tient en une addition.
:::

:::carte ref=K30/1 kp=MATH-204.C2:refroidir titre="La pièce sortie du four"
Personne ne te donne $k$. Tu n'en as pas besoin.
:::

:::recap refs=K30/2,K07/2,K16/3 kp=MATH-204.C2:refroidir titre="Trois écarts à suivre"
:::
