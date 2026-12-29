## Borner sans connaître {#S1}

:::mission ref=K01 kp=PROB-301.C6:markov retour=S8 titre="Une moyenne, et rien d'autre"
Tu ne connais que le salaire moyen. Pas la loi, pas l'écart-type. Peut-on quand même dire quelque chose ?
--- apres ---
Une moyenne suffit déjà pour borner une probabilité. Avec l'écart-type, puis la loi entière, la borne se resserre.
:::

:::predire ref=K02 kp=PROB-301.C6:markov titre="Le cas extrême"
Pour trouver une borne, on pousse la situation à bout.
--- apres ---
Au plus $20$ salariés sur $100$. La part au-dessus d'un seuil ne dépasse jamais **moyenne divisée par seuil**.
:::

## Markov {#S2}

:::carte ref=K03/1 kp=PROB-301.C6:markov lire=prop-markov titre="Moyenne sur seuil"
$$P(X \ge a) \le \frac{E(X)}{a}$$
Une seule condition : $X$ ne prend jamais de valeur négative.
:::

:::piege ref=K04 kp=PROB-301.C6:markov confiance=oui titre="Zéro chance de gagner ?"
Le calcul est court, la conclusion absurde. Cherche la condition oubliée.
--- apres ---
Avant d'écrire la borne, vérifie le signe. Pour une variable qui peut être négative, applique Markov à un carré ou à une exponentielle.
:::

:::carte ref=K05 kp=PROB-301.C6:markov titre="Peut-on faire mieux ?"
Une borne peut être grossière, ou exactement juste dans le pire des cas.
:::

:::recap refs=P1,K03/2,K03/3 titre="Moyenne sur seuil, encore"
:::

## Avec l'écart-type {#S3}

:::estompe ref=K07 kp=PROB-301.C6:tchebychev montrer=0 titre="Markov, sur un carré"
**L'idée** : un écart au carré n'est jamais négatif. Markov s'applique donc à lui.
--- etape but="La moyenne du carré" ---
C'est la variance : $4^2 = 16$.
--- etape but="Le seuil, au carré" ---
$10^2 = 100$.
--- etape but="Markov" ---
$\frac{16}{100} = 0{,}16$.
:::

:::carte ref=K06/1 kp=PROB-301.C6:tchebychev lire=prop-tchebychev titre="Compter en écarts-types"
$$P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}$$
Ni cloche, ni symétrie : cette borne vaut pour toute loi qui a une variance.
:::

:::exemple ref=K08/1 kp=PROB-301.C6:tchebychev pourquoi_apres=1 titre="Rester dans l'intervalle"
Exemple : moyenne $50$, écart-type $3$, distance $12$. À toi ensuite.
--- etape but="La borne pour l'extérieur" ---
$\frac{3^2}{12^2} = \frac{9}{144} = 0{,}0625$.
--- etape but="Passer à l'intérieur" ---
$1 - 0{,}0625 = 0{,}9375$.
--- etape but="La phrase" ---
Entre $38$ et $62$, avec une probabilité d'**au moins** $0{,}9375$.
:::

:::carte ref=K10 kp=PROB-301.C6:tchebychev titre="Le prix de l'ignorance"
La borne est large. C'est ce que coûte le fait de ne pas connaître la loi.
:::

:::carte ref=K09/1 kp=PROB-301.C6:tchebychev titre="Combien de mesures ?"
La variance d'une moyenne diminue avec $n$. La borne te dit donc quand t'arrêter.
:::

:::recap refs=P2,K06/2,K08/2 titre="Bornes, sans regarder"
:::

## La courbe et la moyenne {#S4}

:::predire ref=K11/1 kp=PROB-301.C6:jensen titre="Monter puis descendre"
Même pourcentage dans les deux sens. Tu te retrouves au départ ?
--- apres ---
La moyenne d'une transformation n'est pas la transformation de la moyenne. Une courbe creuse un écart entre les deux.
:::

:::manipuler modele=secante f="x^2" a=0 a_min=0 a_max=2 a_pas=1 h=3 h_crans=1,2,3,4 x_min=0 x_max=8 sans=derivee,formule ref=K16 kp=PROB-301.C6:jensen titre="Le milieu de la corde"
Place les deux points sur les deux valeurs de $X$. Regarde où passe le milieu du segment.
--- apres ---
Le milieu de la corde, c'est $E(f(X))$. Le point de la courbe juste en dessous, c'est $f(E(X))$.
:::

:::carte ref=K12 kp=PROB-301.C6:jensen lire=prop-jensen titre="La règle, pour toute courbe convexe"
Une courbe convexe se creuse vers le haut, comme un bol.
:::

:::carte ref=K13/1 kp=PROB-301.C6:jensen figure=corde titre="Un écart que tu connais déjà"
Prends la courbe $x^2$. L'écart entre les deux points porte un nom familier.
:::

:::classer ref=K14 kp=PROB-301.C6:jensen titre="Bol, cloche ou droite ?"
Décide d'abord de la forme de la courbe.
:::

:::carte ref=K15/1 kp=PROB-301.C6:jensen titre="Ce que le hasard coûte"
Deux placements de même rendement moyen ne font pas grandir ton argent à la même vitesse.
:::

:::recap refs=P3,K11/2,K13/2 titre="Courbes et moyennes"
:::

## Converger {#S5}

:::carte ref=K18/1 kp=PROB-301.C6:convergence lire=def-convergences titre="De plus en plus rare"
Dire qu'un hasard « tend vers zéro » demande de préciser ce qui devient petit.
:::

:::piege ref=K19 kp=PROB-301.C6:convergence confiance=oui titre="Rare, mais énorme"
La variable est presque toujours nulle. Sa moyenne suit-elle ?
--- apres ---
Converger en probabilité ne dit rien des moyennes. Une perte rarissime peut dominer toute l'espérance.
:::

:::classer ref=K22 kp=PROB-301.C6:convergence titre="Trois définitions"
Demande-toi ce qui tend : une probabilité, une moyenne de carrés, ou une fonction de répartition.
:::

:::carte ref=K20 kp=PROB-301.C6:convergence lire=prop-hierarchie titre="Du plus fort au plus faible"
Certaines convergences en entraînent d'autres. Jamais dans les deux sens, en général.
:::

:::piege ref=K21 kp=PROB-301.C6:convergence confiance=oui titre="Le miroir"
Change le signe d'une loi normale centrée. Que voit-on sur l'histogramme ?
--- apres ---
Converger en loi compare des **histogrammes**, pas des valeurs. Deux variables de même loi peuvent rester très éloignées.
:::

:::carte ref=K23/1 kp=PROB-301.C6:convergence lire=prop-lgn titre="La moyenne se stabilise"
Plus tu répètes, moins la moyenne s'écarte. Mesure cet écart par son carré.
:::

:::recap refs=P4,K18/2,K23/2 titre="Ce qui tend vers zéro"
:::

## La cloche apparaît {#S6}

:::carte ref=K24/1 kp=PROB-301.C6:tcl lire=prop-tcl titre="Centrer, réduire"
Avant de comparer une somme à la cloche, on retire son espérance et on divise par son écart-type.
:::

:::estompe ref=K25 kp=PROB-301.C6:tcl montrer=0 titre="La preuve, avec des nombres"
**L'idée** : le logarithme transforme un produit de $100$ facteurs en $100$ fois le même terme.
--- etape but="Un seul tirage" ---
$u = \frac{2}{10} = 0{,}2$, puis $\frac{0{,}2^2}{2} = 0{,}02$.
--- etape but="Les cent tirages" ---
$100 \times 0{,}02 = 2$.
--- etape but="Reconnaître" ---
$e^{2} = e^{t^2/2}$ en $t = 2$ : la loi normale centrée réduite.
:::

:::carte ref=K26 kp=PROB-301.C6:tcl titre="La même preuve, dans l'ordre"
Tu viens de la faire avec des nombres. Remets-la debout avec des lettres.
:::

:::python kp=PROB-301.C6:tcl titre="Une cloche sans cloche au départ"
```python
from random import random, seed
seed(1)
dans = 0
for i in range(10000):
    s = 0
    for j in range(48):
        s = s + random()
    z = (s - 24) / 2
    if -2 <= z <= 2:
        dans = dans + 1
print(dans / 10000)
```
```sortie
0.9532
```
--- apres ---
Chaque tirage est uniforme, sans aucune bosse. La somme de $48$ tirages reste pourtant à moins de deux écarts-types environ $95$ % du temps.
:::

:::piege ref=K27 kp=PROB-301.C6:tcl confiance=oui titre="Des pertes géantes"
« Avec assez de tirages, tout devient normal. » Même quand la variance est infinie ?
--- apres ---
Vérifie toujours l'hypothèse : une variance finie. Certaines pertes d'assurance ou de marché s'en approchent dangereusement.
:::

:::recap refs=P5,K24/2,K24/3 titre="Centrer, réduire, encore"
:::

## Très loin de la moyenne {#S7}

:::predire ref=K29 kp=PROB-301.C6:chernoff titre="Deux bornes, un gouffre"
Même événement, même loi. Les deux bornes sont justes.
--- apres ---
Markov, appliqué à $e^{tX}$, utilise toute la loi. C'est la borne de Chernoff.
:::

:::carte ref=K28/1 kp=PROB-301.C6:chernoff lire=prop-chernoff titre="Choisir le meilleur t"
La borne vaut pour **chaque** $t$ positif. On prend donc celui qui la rend la plus petite.
:::

:::recap refs=P6,K28/2,K28/3 titre="Le bon exposant"
:::

## Comme un quant {#S8}

:::carte ref=K31 kp=PROB-301.C6:tchebychev titre="« Et si ce n'est pas normal ? »"
L'examinateur te donne une moyenne et un écart-type. Il guette le mot de trop.
:::

:::carte ref=K17 kp=PROB-301.C6:jensen titre="L'aller et le retour"
Une question célèbre, posée en trente secondes.
:::

:::carte ref=K32/1 kp=PROB-301.C6:jensen titre="Pourquoi une option aime le hasard"
Le contrat ne paie que d'un côté. Sa courbe a donc un coude.
:::

:::carte ref=K30/1 kp=PROB-301.C6:tcl titre="Le coût d'une décimale"
Ta simulation est trop imprécise. Ton chef demande mieux pour ce soir.
:::

:::recap refs=K32/2,K15/2,K30/2 kp=PROB-301.C6:jensen titre="Trois réflexes"
:::
