## Un carré fait de vagues {#S1}

:::mission ref=K01 kp=MATH-304.C4:ondes retour=S6 figure=creneau titre="Dessiner un carré avec des vagues"
Il n'a que des courbes lisses à sa disposition.
--- apres ---
C'est l'idée de Fourier : presque tout signal périodique est une somme d'ondes simples.
:::

:::predire ref=K02 kp=MATH-304.C4:ondes titre="La même note, deux sons"
Ferme les yeux et compare.
--- apres ---
Ces ondes plus rapides s'appellent des **harmoniques**. Leur dosage fait le timbre.
:::

## Lire une somme d'ondes {#S2}

:::carte ref=K03/1 kp=MATH-304.C4:ondes titre="Le rang d'une harmonique"
Rang 2 : deux fois plus rapide. Rang 3 : trois fois.
:::

:::exemple ref=K04/1 kp=MATH-304.C4:ondes pourquoi_apres=1 titre="Une valeur, deux ondes"
$f(x) = 7 \sin x + 2 \sin(3x)$, en $\frac{\pi}{2}$.
--- etape but="La première onde" ---
$\sin \frac{\pi}{2} = 1$ : elle apporte 7.
--- etape but="La seconde" ---
$\sin \frac{3\pi}{2} = -1$ : elle apporte $-2$.
--- etape but="La somme" ---
$7 - 2 = 5$.
:::

:::carte ref=K06/1 kp=MATH-304.C4:ondes lire=def-serie titre="Le nom des coefficients"
$a_n$ pour les cosinus, $b_n$ pour les sinus.
:::

:::piege ref=K05 kp=MATH-304.C4:ondes confiance=oui titre="Quand tout recommence"
Les deux ondes doivent finir un tour ensemble.
--- apres ---
Après quelle distance **toutes** les ondes ont-elles fait un nombre entier de tours ? C'est la période.
:::

:::recap refs=P1,K07/1 kp=MATH-304.C4:ondes titre="Le terme constant"
:::

## Extraire une onde {#S3}

:::predire ref=K08 kp=MATH-304.C4:coefficients figure=produit titre="Multiplier deux ondes"
Regarde les aires colorées.
--- apres ---
Deux ondes de rangs différents sont **orthogonales** : l'intégrale de leur produit est nulle.
:::

:::carte ref=K09/1 kp=MATH-304.C4:coefficients lire=prop-orthogonalite titre="Le filtre"
Multiplier, intégrer : une seule onde survit.
:::

:::estompe ref=K10 kp=MATH-304.C4:coefficients montrer=0 titre="La première onde du créneau"
**L'idée** : couper l'intégrale en deux, là où le signal saute.
--- etape but="À droite de zéro" ---
Le signal vaut 1.
--- etape but="À gauche de zéro" ---
Le signal vaut $-1$.
--- etape but="Le coefficient" ---
La somme, divisée par $\pi$.
:::

:::carte ref=K11/1 kp=MATH-304.C4:coefficients titre="Les ondes suivantes"
Un facteur sort de la primitive.
:::

:::piege ref=K12 kp=MATH-304.C4:coefficients confiance=oui titre="Le rang 2 a disparu"
Compare le créneau et l'onde $\sin(2x)$.
--- apres ---
Impaire ne veut pas dire « rangs impairs ». Une fonction impaire perd ses cosinus. Pour perdre les rangs pairs, il faut une autre symétrie.
:::

:::recap refs=P2,K13/1 kp=MATH-304.C4:coefficients titre="La dent de scie"
:::

## Prévoir l'allure {#S4}

:::predire ref=K14 kp=MATH-304.C4:allure figure=sommes titre="La pointe qui dépasse"
Compare 3 ondes et 15 ondes.
--- apres ---
C'est le **phénomène de Gibbs**. Loin du saut, la somme se rapproche du signal autant que tu veux.
:::

:::carte ref=K15/1 kp=MATH-304.C4:allure lire=thm-dirichlet titre="À l'endroit du saut"
Deux valeurs possibles, une seule limite.
:::

:::manipuler ref=K16 kp=MATH-304.C4:allure modele=limite u="1.273/n" limite=0 epsilon=0.2 epsilon_crans=0.1,0.2,0.4 rang=1 rang_min=1 rang_max=30 rang_pas=1 n_max=40 y_min=-0.4 y_max=1.4 titre="Des ondes de plus en plus faibles"
Règle la marge sur 0,1, puis cherche le rang.
:::

:::classer ref=K18 kp=MATH-304.C4:allure titre="Lisse ou brutal ?"
Cherche les sauts et les angles.
:::

:::piege ref=K17 kp=MATH-304.C4:allure confiance=oui titre="Le V qui se répète"
Trace-le autour de zéro.
--- apres ---
Le graphe est-il symétrique par rapport à l'axe vertical ? Alors seuls les cosinus restent.
:::

:::recap refs=P3,K19/1 kp=MATH-304.C4:allure titre="Un triangle"
:::

## Répartir l'énergie {#S5}

:::predire ref=K20 kp=MATH-304.C4:parseval titre="La puissance d'un mélange"
Deux ondes jouent ensemble.
--- apres ---
C'est le théorème de Pythagore, pour des ondes : des directions perpendiculaires, des carrés qui s'ajoutent.
:::

:::carte ref=K21/1 kp=MATH-304.C4:parseval lire=thm-parseval titre="L'égalité de Parseval"
Une somme de carrés, divisée par deux.
:::

:::estompe ref=K22 kp=MATH-304.C4:parseval montrer=0 titre="Le poids de la première onde"
**L'idée** : la part, divisée par le total.
--- etape but="Le total" ---
Mets le signal au carré.
--- etape but="La part" ---
La moitié du carré de l'amplitude.
--- etape but="Le pourcentage" ---
Une division.
:::

:::piege ref=K23 kp=MATH-304.C4:parseval confiance=oui titre="Une somme sans fin"
Une infinité de termes positifs.
--- apres ---
Les termes diminuent-ils assez vite ? En $\frac{1}{n^2}$, oui : la somme reste finie.
:::

:::recap refs=P4,K24/1 kp=MATH-304.C4:parseval titre="Compresser un son"
:::

## Comme en examen {#S6}

:::carte ref=K28/1 kp=MATH-304.C4:ondes titre="De la période à la fréquence"
En vrai, un signal se répète en secondes.
:::

:::carte ref=K25/1 kp=MATH-304.C4:coefficients titre="Un signal allumé, éteint"
Ce créneau-là ne descend pas sous zéro.
:::

:::carte ref=K29/1 kp=MATH-304.C4:coefficients titre="Une série sans intégrale"
Une formule de trigonométrie suffit.
:::

:::carte ref=K26 kp=MATH-304.C4:parseval titre="Une somme célèbre"
Longtemps cherchée, trouvée par Euler.
:::

:::carte ref=K27 kp=MATH-304.C4:allure titre="Dériver une série"
Onde par onde.
:::

:::recap refs=K30/1,K15/2 kp=MATH-304.C4:allure titre="Autour d'un saut"
:::
