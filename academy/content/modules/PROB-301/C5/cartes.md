## Deux hasards liés {#S1}

:::mission ref=K01 kp=PROB-301.C5:prevoir retour=S8 titre="L'autre action"
Tu vois bouger une action. Une seconde lui ressemble, mais pas tout à fait. Réponds au jugé.
--- apres ---
Connaître un hasard en éclaire un autre. Deux nombres et une matrice suffisent pour dire de combien, et avec quelle marge.
:::

:::predire ref=K02/1 kp=PROB-301.C5:lire titre="Quatre cases"
Tout ce qui lie deux variables tient dans un petit tableau.
--- apres ---
Diagonale : les **variances**. À côté : la **covariance**, écrite deux fois. C'est la matrice de covariance, notée $\Sigma$.
:::

## Le vecteur gaussien {#S2}

:::carte ref=K03/1 kp=PROB-301.C5:lire lire=def-sigma titre="Lire la diagonale"
Une matrice de covariance donne des variances. En entretien, on te demandera presque toujours des écarts-types.
:::

:::carte ref=K04 kp=PROB-301.C5:lire titre="Le contrôle avant tout calcul"
Une corrélation reste entre $-1$ et $1$. Cette règle élimine beaucoup de matrices.
:::

:::carte ref=K05 kp=PROB-301.C5:lire lire=def-gaussien titre="Une définition exigeante"
Deux lois normales côte à côte ne suffisent pas. Il faut que le **couple** se tienne bien.
:::

:::classer ref=K30 kp=PROB-301.C5:lire titre="Gaussien ou pas ?"
Teste une combinaison $aU + bV$ des deux variables. Reste-t-elle normale ?
:::

:::recap refs=P1,K02/2,K03/2 titre="Sans regarder"
:::

## Combiner {#S3}

:::predire ref=K06/1 kp=PROB-301.C5:affine titre="Additionner les cases"
On additionne les deux variables. Et leurs variances ?
--- apres ---
La variance de $X + Y$ est la somme des **quatre** cases. La covariance y compte deux fois.
:::

:::estompe ref=K07 kp=PROB-301.C5:affine montrer=0 titre="Deux fois l'un, moins l'autre"
**L'idée** : une combinaison d'un vecteur gaussien est normale. Il ne manque que son espérance et sa variance.
--- etape but="L'espérance" ---
$2 \times 3 - 1 = 5$.
--- etape but="La variance" ---
$2^2 \times 4 + (-1)^2 \times 9 + 2 \times 2 \times (-1) \times 3 = 13$.
--- etape but="La loi" ---
Normale, par définition.
:::

:::exemple ref=K08/1 kp=PROB-301.C5:affine pourquoi_apres=1 titre="Les poids autour de la matrice"
Exemple : matrice $\begin{pmatrix} 5 & 2 \\ 2 & 3 \end{pmatrix}$, combinaison $3X + 4Y$. À toi ensuite.
--- etape but="La diagonale" ---
$3^2 \times 5 = 45$ et $4^2 \times 3 = 48$.
--- etape but="Les deux autres cases" ---
$2 \times 3 \times 4 \times 2 = 48$.
--- etape but="Le total" ---
$45 + 48 + 48 = 141$. En écriture matricielle : $w^T\Sigma w$.
:::

:::carte ref=K27/1 kp=PROB-301.C5:affine titre="Sortir les facteurs"
La covariance se développe comme un produit. Les nombres sortent, chacun de son côté.
:::

:::recap refs=P2,K08/2,K06/2 titre="Combinaisons"
:::

## Zéro covariance {#S4}

:::carte ref=K10 kp=PROB-301.C5:independance lire=prop-independance titre="Ce que le mot « gaussien » apporte"
En général, une covariance nulle ne prouve pas grand-chose. Ici, la structure du couple change tout.
:::

:::piege ref=K11 kp=PROB-301.C5:independance confiance=oui titre="La pièce qui triche"
Deux lois normales, une covariance nulle. Tout semble réuni.
--- apres ---
Chaque variable est normale, mais pas le **couple**. Vérifie toujours une combinaison avant de conclure.
:::

:::estompe ref=K12 kp=PROB-301.C5:independance montrer=0 titre="La somme et l'écart"
**L'idée** : passer de deux prix liés à deux quantités qui ne le sont plus.
--- etape but="La somme" ---
$4 + 4 + 2 \times 1 = 10$.
--- etape but="L'écart" ---
$4 + 4 - 2 \times 1 = 6$.
--- etape but="Leur covariance" ---
$4 - 1 + 1 - 4 = 0$ : indépendantes, puisque le couple est gaussien.
:::

:::recap refs=P3,K27/2,K09/1 kp=PROB-301.C5:affine titre="Développer"
:::

## Prévoir {#S5}

:::manipuler modele=fonction famille=affine m=0 m_min=-1 m_max=1 m_pas=0.1 p=0 x=1 x_min=-4 x_max=4 x_pas=0.5 nom_x="x observé" nom_y="prévision de Y" sans=formule masquer=racines ref=K13 kp=PROB-301.C5:prevoir titre="La droite de prévision"
Règle la pente $m$ : c'est la corrélation. Puis déplace $x$.
--- apres ---
Avec des variables centrées réduites, la prévision est $\rho x$. Elle revient toujours vers la moyenne.
:::

:::carte ref=K14/1 kp=PROB-301.C5:prevoir lire=prop-conditionnelle figure=tranche titre="La même droite, à l'échelle"
$$E(Y \mid X = x) = \mu_Y + \rho\,\frac{\sigma_Y}{\sigma_X}(x - \mu_X)$$
Une observation coupe le nuage : la tranche est encore une cloche.
:::

:::carte ref=K15/1 kp=PROB-301.C5:prevoir titre="La largeur de la tranche"
$$\sigma_Y\sqrt{1 - \rho^2}$$
Plus le lien est fort, plus la tranche est mince.
:::

:::piege ref=K17 kp=PROB-301.C5:prevoir confiance=oui titre="Très loin de la moyenne"
Une valeur jamais vue. Que devient ta marge d'erreur ?
--- apres ---
Dans un vecteur gaussien, l'observation déplace la prévision, jamais sa largeur. Les vrais marchés, eux, sont moins sages.
:::

:::carte ref=K16 kp=PROB-301.C5:prevoir titre="Le fils d'un père très grand"
Calcule la prévision, puis sa marge. Compare ensuite les deux écarts à la moyenne.
:::

:::recap refs=P4,K14/2,K18/1 titre="Prévoir, sans formule"
:::

## Fabriquer {#S6}

:::carte ref=K19 kp=PROB-301.C5:construire lire=prop-construction titre="Mélanger deux hasards"
On part de deux variables qui n'ont rien à voir. On les mélange pour créer un lien.
:::

:::carte ref=K20/1 kp=PROB-301.C5:construire titre="La bonne dose de bruit"
$$Y = \rho X + \sqrt{1 - \rho^2}\,Z$$
Une part de $X$, une part de hasard neuf.
:::

:::python kp=PROB-301.C5:construire titre="Dix mille couples liés"
```python
from random import gauss, seed
seed(3)
n = 10000
s = 0
for i in range(n):
    x = gauss(0, 1)
    z = gauss(0, 1)
    y = 0.6 * x + 0.8 * z
    s = s + x * y
print(round(s / n, 2))
```
```sortie
0.59
```
--- apres ---
La moyenne des produits estime la covariance. Elle tombe tout près de $0{,}6$, la corrélation demandée.
:::

:::carte ref=K22/1 kp=PROB-301.C5:construire titre="Un scénario complet"
Tirer, mélanger, mettre à l'échelle, décaler. Voilà comment on simule deux actions liées.
:::

:::recap refs=P5,K20/2,K22/2 titre="Fabriquer, encore"
:::

## Signal et bruit {#S7}

:::predire ref=K24 kp=PROB-301.C5:signal titre="Un avis très peu fiable"
Tu as ton idée d'un prix. Quelqu'un en annonce un autre.
--- apres ---
Le poids d'une annonce est la part du **signal** dans la variance totale : $\frac{v}{v + w}$.
:::

:::carte ref=K23/1 kp=PROB-301.C5:signal lire=prop-signal titre="Corriger son avis"
Vraie valeur et annonce forment un vecteur gaussien. La prévision est donc encore une droite.
:::

:::carte ref=K25/1 kp=PROB-301.C5:signal lire=prop-couverture titre="La bonne quantité"
Couvrir, c'est prévoir ton portefeuille avec un contrat, puis vendre la prévision.
:::

:::recap refs=P6,K23/2,K25/2 titre="Signal, bruit, couverture"
:::

## Comme un quant {#S8}

:::carte ref=K28/1 kp=PROB-301.C5:affine titre="Ce qui ne se dilue pas"
On te promet qu'avec assez d'actions, le risque disparaît. Compte les cases de la matrice.
:::

:::piege ref=K21 kp=PROB-301.C5:prevoir confiance=oui titre="Une corrélation d'un demi"
« Corrélation de $0{,}5$ : mon incertitude est divisée par deux. » On l'entend souvent.
--- apres ---
$\sqrt{1 - 0{,}25} \approx 0{,}87$. Il faut une corrélation de $0{,}87$ pour diviser vraiment l'écart-type par deux.
:::

:::carte ref=K29 kp=PROB-301.C5:prevoir titre="Un lien négatif"
Une seule question : dans quel sens part la droite ?
:::

:::carte ref=K26 kp=PROB-301.C5:signal titre="Le reproche célèbre"
Ce modèle a beaucoup servi avant la crise de $2008$. Sa faiblesse se voit dans les coins du nuage.
:::

:::recap refs=K31/2,K28/2,K14/3 kp=PROB-301.C5:affine titre="Trois calculs de salle de marché"
:::
