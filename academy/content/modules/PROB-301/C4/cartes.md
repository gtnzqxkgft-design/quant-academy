## Deux files, une foule {#S1}

:::mission ref=K01 kp=PROB-301.C4:somme retour=S8 titre="Deux guichets"
Deux files d'attente, deux hasards. On ne regarde que le total. Réponds au jugé, sans calcul.
--- apres ---
Pour additionner deux lois, il fallait une intégrale. Une seule fonction bien choisie transforme cette somme en simple produit.
:::

:::predire ref=K02 kp=PROB-301.C4:definition titre="La moyenne d'une puissance"
Une pièce, deux valeurs. On la met en exposant.
--- apres ---
La moyenne de $2^X$ n'est pas $2$ puissance la moyenne. C'est de cette différence que naît tout le chapitre.
:::

## Une loi dans une fonction {#S2}

:::carte ref=K03/1 kp=PROB-301.C4:definition lire=def-generatrice titre="La fonction génératrice"
$$M(t) = E(e^{tX})$$
Pour chaque $t$, une moyenne. Avec $t = \ln 2$, elle devient $E(2^X)$ : facile à calculer à la main.
:::

:::carte ref=K04 kp=PROB-301.C4:definition titre="Le contrôle gratuit"
Un seul point de cette fonction est connu d'avance, quelle que soit la loi.
:::

:::classer ref=K05 kp=PROB-301.C4:definition titre="Vraie ou fausse ?"
Une fonction génératrice cache une loi. Cherche les probabilités dans la formule.
:::

:::carte ref=K06/1 kp=PROB-301.C4:definition titre="Lire la loi dans la formule"
Les **valeurs** sont dans les exposants. Les **probabilités** sont devant.
:::

:::recap refs=P1,K03/2,K06/2 titre="Sans regarder"
:::

## La pente en zéro {#S3}

:::manipuler modele=secante f="0.7+0.3*exp(x)" a=1 a_min=-1 a_max=1 a_pas=0.5 h=1 h_crans=-1,-0.1,-0.01,0.01,0.1,1 x_min=-2 x_max=3 nom_x="t" nom_y="M(t)" sans=derivee,formule ref=K07 kp=PROB-301.C4:moments titre="La pente en zéro"
Amène $a$ en $0$, puis réduis l'écart $h$.
--- apres ---
La pente en zéro donne l'espérance. Dérive encore, et tu auras $E(X^2)$. D'où son nom : elle **engendre** les moments.
:::

:::estompe ref=K08 kp=PROB-301.C4:moments montrer=0 titre="Pourquoi ça marche"
**L'idée** : dériver $e^{tx}$ fait descendre un $x$. En $t = 0$, l'exponentielle vaut $1$ et s'efface.
--- etape but="Dériver une fois" ---
$M'(t) = 0{,}8e^{2t} + 3e^{5t}$, donc $M'(0) = 3{,}8$.
--- etape but="Dériver encore" ---
$M''(t) = 1{,}6e^{2t} + 15e^{5t}$, donc $M''(0) = 16{,}6$.
--- etape but="La variance" ---
$16{,}6 - 3{,}8^2 = 2{,}16$.
:::

:::piege ref=K10 kp=PROB-301.C4:moments confiance=oui titre="Treize ?"
Deux dérivées, une variance. Ton voisin a fait vite.
--- apres ---
$M''(0)$ mesure l'écart à **zéro**. La variance mesure l'écart à la **moyenne**.
:::

:::carte ref=K11/1 kp=PROB-301.C4:moments lire=prop-log titre="Le raccourci du logarithme"
Prends $\ln M$ : sa première dérivée en $0$ donne l'espérance, la seconde donne **directement** la variance.
:::

:::carte ref=K09/1 kp=PROB-301.C4:moments titre="Tout près de zéro"
Près de zéro, une fonction ressemble à un polynôme. Ses coefficients parlent.
:::

:::recap refs=P2,K11/2,K09/2 titre="Dériver, lire"
:::

## Compter {#S4}

:::predire ref=K12 kp=PROB-301.C4:compter titre="Dix lancers"
Un lancer, une petite fonction. Et dix lancers indépendants ?
--- apres ---
Chaque essai indépendant apporte un facteur. C'est ta première silhouette : une **puissance**.
:::

:::carte ref=K13/1 kp=PROB-301.C4:compter titre="La silhouette binomiale"
$$M(t) = (1 - p + pe^t)^n$$
Pour $E(2^X)$, remplace $e^t$ par $2$.
:::

:::predire ref=K29/1 kp=PROB-301.C4:compter titre="Des fautes rares"
Des centaines d'essais, et presque aucune chance à chaque fois.
--- apres ---
Fautes, pannes, clients, défauts : quand les essais sont nombreux et rares, le compte suit la **loi de Poisson**. Son seul paramètre $\lambda$ est la moyenne.
:::

:::carte ref=K32/1 kp=PROB-301.C4:compter lire=def-poisson titre="La loi de Poisson"
$$P(X = k) = e^{-\lambda}\,\frac{\lambda^k}{k!}$$
Le total des probabilités vaut $1$, car $e^{\lambda}$ est la somme des $\frac{\lambda^k}{k!}$.
:::

:::carte ref=K14/1 kp=PROB-301.C4:compter lire=prop-poisson titre="Une exponentielle dans une exponentielle"
$$M(t) = e^{\lambda(e^t - 1)}$$
Son logarithme, $\lambda(e^t - 1)$, a toutes ses dérivées égales à $\lambda$ en zéro. Espérance et variance sont donc égales.
:::

:::recap refs=K13/2,K32/2,K14/2 titre="Compter, encore"
:::

## Attendre et mesurer {#S5}

:::carte ref=K15/1 kp=PROB-301.C4:usuelles lire=prop-exponentielle titre="La silhouette en fraction"
La loi exponentielle mesure une attente. Sa fonction :
$$M(t) = \frac{\lambda}{\lambda - t}$$
:::

:::piege ref=K16 kp=PROB-301.C4:usuelles confiance=oui titre="Une moyenne négative"
La formule est la bonne, le calcul est juste, et le résultat est absurde.
--- apres ---
Une fonction génératrice a un domaine. Vérifie-le **avant** de remplacer $t$.
:::

:::carte ref=K18/1 kp=PROB-301.C4:usuelles lire=prop-normale titre="La silhouette en cloche"
$$M(t) = e^{\mu t + \frac{\sigma^2 t^2}{2}}$$
Un trinôme dans l'exposant, et c'est une loi normale.
:::

:::classer ref=K19 kp=PROB-301.C4:usuelles titre="Trois silhouettes"
Ne calcule rien. Regarde seulement la forme.
:::

:::recap refs=P3,K15/2,K17/1 titre="Attente et cloche"
:::

## Une somme devient un produit {#S6}

:::carte ref=K20 kp=PROB-301.C4:somme lire=prop-somme titre="La ligne qui change tout"
$$M_{X + Y}(t) = M_X(t) \times M_Y(t)$$
Une seule étape a besoin d'une hypothèse. Trouve laquelle.
:::

:::carte ref=K21/1 kp=PROB-301.C4:somme figure=sommes titre="Deux files de Poisson"
En bas, le total des deux guichets. Même famille de lois ? Multiplie les fonctions pour le savoir.
:::

:::python kp=PROB-301.C4:somme titre="Vérifier sur quatre clients"
```python
from math import exp, factorial
k = 4
s = 0
for i in range(k + 1):
    j = k - i
    a = exp(-3)*3**i/factorial(i)
    b = exp(-2)*2**j/factorial(j)
    s = s + a * b
p = exp(-5)*5**k/factorial(k)
print(abs(s - p) < 1e-9)
```
```sortie
True
```
--- apres ---
$s$ additionne toutes les façons d'avoir $4$ clients : $0$ et $4$, $1$ et $3$, et ainsi de suite. On retrouve la loi de paramètre $5$.
:::

:::exemple ref=K22/1 kp=PROB-301.C4:somme pourquoi_apres=2 titre="Deux cloches"
Exemple : écarts-types $8$ et $15$, espérances nulles. À toi ensuite.
--- etape but="Multiplier" ---
$e^{\frac{8^2 t^2}{2}} \times e^{\frac{15^2 t^2}{2}} = e^{\frac{(64 + 225)t^2}{2}}$.
--- etape but="Reconnaître" ---
Un trinôme dans l'exposant : une loi normale, de variance $289$.
--- etape but="Conclure" ---
Écart-type : $\sqrt{289} = 17$.
:::

:::predire ref=K25 kp=PROB-301.C4:somme titre="Le même nombre, deux fois"
On garde la même loi, on retire l'indépendance.
--- apres ---
Additionner deux copies **indépendantes** n'est pas doubler. Un total de $2X$ saute de deux en deux.
:::

:::piege ref=K24 kp=PROB-301.C4:somme confiance=oui titre="Presque binomiale"
Vingt essais, tous indépendants. La réponse a l'air facile.
--- apres ---
Pour rester binomiale, une somme doit garder le **même** $p$. Écris les deux fonctions : les bases diffèrent.
:::

:::recap refs=P4,K26/1,K34 kp=PROB-301.C4:somme titre="Additionner des hasards"
:::

## Étirer, décaler, soustraire {#S7}

:::carte ref=K27 kp=PROB-301.C4:affine lire=prop-affine titre="Doubler et décaler"
Remplace $X$ par $2X + 5$ dans $E(e^{tX})$, puis range l'exposant.
:::

:::estompe ref=K28 kp=PROB-301.C4:affine montrer=0 titre="Buts marqués, buts encaissés"
**L'idée** : $D = X - Y$, donc $M_D(t) = M_X(t) \times M_Y(-t)$.
--- etape but="L'espérance" ---
$6 - 4 = 2$.
--- etape but="La variance" ---
Le signe disparaît au carré : $6 + 4 = 10$.
--- etape but="La loi" ---
$D$ peut être négative : ce n'est pas une loi de Poisson.
:::

:::carte ref=K23 kp=PROB-301.C4:somme titre="Deux attentes d'affilée"
Le total de deux cloches est une cloche. Le total de deux attentes, lui, change de famille.
:::

:::recap refs=P5,K21/2,K22/2 kp=PROB-301.C4:somme titre="La bonne règle"
:::

## Comme un quant {#S8}

:::carte ref=K30/1 kp=PROB-301.C4:sauts lire=prop-prix titre="La moyenne d'un prix"
Un prix s'écrit souvent $e^X$, avec $X$ normale. Sa moyenne est déjà dans la formule : prends $t = 1$.
:::

:::carte ref=K33/1 kp=PROB-301.C4:sauts lire=prop-chocs titre="Des chocs en nombre inconnu"
Certains jours, rien. D'autres, trois mauvaises nouvelles. Combien de chocs, et de quelle taille : deux hasards se superposent.
:::

:::carte ref=K35 kp=PROB-301.C4:affine titre="La loi qui se reproduit"
Additionne deux copies, puis divise par $\sqrt{2}$. C'est le premier pas vers le théorème central limite.
:::

:::carte ref=K31 kp=PROB-301.C4:sauts titre="Une loi sans fonction ?"
Mets un prix log-normal dans une exponentielle. Laquelle gagne : la densité qui descend, ou l'exponentielle qui monte ?
:::

:::recap refs=P6,K30/2,K33/2 titre="Prix et chocs"
:::
