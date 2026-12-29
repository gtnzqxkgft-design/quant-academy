## Calme ou agité ? {#S1}

:::mission ref=K01 kp=PROB-301.C1:bayes retour=S5 titre="Une perte de 3 %"
L'écran vire au rouge. Avant de vendre, ta cheffe pose une seule question : un accident dans un marché calme, ou un marché qui a changé ?
--- apres ---
À la fin, tu sauras répondre avec un nombre. L'outil : la loi d'une grandeur **quand on sait déjà quelque chose**.
:::

:::predire ref=K02 kp=PROB-301.C1:ligne figure=jours titre="Mille jours, rangés"
La largeur compte les jours calmes et les jours agités. Les zones colorées sont les jours de forte baisse.
--- apres ---
Savoir, c'est **rétrécir le monde**. Il restait $1\,000$ jours possibles ; il n'en reste que $80$.
:::

:::predire ref=K03 kp=PROB-301.C1:ligne confiance=oui figure=jours titre="La même zone, une autre question"
Même dessin. Cette fois, on te souffle le régime, pas la baisse.
--- apres ---
$75$ % dans un sens, $30$ % dans l'autre. Le mot qui suit « sachant » dit **par quoi on divise**.
:::

## Une ligne devient un monde {#S2}

:::piege ref=K04 kp=PROB-301.C1:ligne confiance=oui titre="Trois nombres suspects"
Le collègue a lu la bonne ligne du tableau. Et pourtant.
--- apres ---
Une ligne d'un tableau n'est pas encore une loi. Il faut la **regonfler** jusqu'à ce que sa somme vaille $1$.
:::

:::carte ref=K05/1 kp=PROB-301.C1:ligne lire=def-conditionnelle-discrete titre="Le mot : loi conditionnelle"
La loi de $X$ **sachant** $Y = y$ donne une probabilité à chaque valeur de $X$, dans le monde où $Y$ vaut $y$ :
$$P(X = x \mid Y = y) = \frac{P(X = x \text{ et } Y = y)}{P(Y = y)}$$
La case, divisée par le total de sa ligne.
:::

:::manipuler modele=loi famille=finie valeurs=-4,-2,0,2,4 probas=0.1,0.2,0.4,0.2,0.1 seuil=-4 seuil_min=-4 seuil_max=4 seuil_pas=1 nom_x="variation (%)" ref=K06 kp=PROB-301.C1:ligne titre="La loi d'un jour agité"
Ces cinq bâtons sont la loi de la variation, **sachant** que le jour est agité. Leur somme vaut $1$.
--- apres ---
Moyenne, écart-type, probabilités : tout ce que tu sais faire avec une loi marche avec une loi conditionnelle.
:::

:::recap refs=P1,K05/2 titre="Sans regarder"
:::

## Couper une densité {#S3}

:::predire ref=K07 kp=PROB-301.C1:tranche figure=coupe titre="Un point dans un triangle"
On te souffle la hauteur du point. Regarde ce qui reste possible sur la ligne en pointillés.
--- apres ---
La ligne coupe le triangle. Ce qui reste est un segment, et **aucun endroit** n'y est préféré.
:::

:::estompe ref=K08 kp=PROB-301.C1:tranche montrer=0 figure=coupe titre="Regonfler la coupe"
**L'idée** : une coupe n'a pas forcément une aire de $1$. On la mesure, puis on divise.
--- etape but="Mesurer la coupe" ---
Hauteur $2$, largeur $0{,}5$ : aire $1$.
--- etape but="Diviser" ---
$2 / 1 = 2$.
--- etape but="Contrôler" ---
$2 \times 0{,}5 = 1$.
:::

:::carte ref=K09/1 kp=PROB-301.C1:tranche lire=def-densite-conditionnelle titre="Le mot : densité conditionnelle"
Pour deux variables continues, même geste, avec des densités :
$$f_{X \mid Y}(x \mid y) = \frac{f(x \,; y)}{f_Y(y)}$$
En haut, la coupe. En bas, son aire. Le résultat a toujours une aire de $1$.
:::

:::estompe ref=K10 kp=PROB-301.C1:tranche montrer=1 titre="Une coupe en pente"
**L'idée** : la coupe à $y = 1$ est la droite $x + 1$. Elle n'est pas plate, donc on intègre.
--- etape but="L'aire de toute la coupe" ---
$\int_0^1 (x + 1)\,\mathrm{d}x = \frac12 + 1 = 1{,}5$.
--- etape but="L'aire de la moitié gauche" ---
$\int_0^{0{,}5} (x + 1)\,\mathrm{d}x = 0{,}125 + 0{,}5 = 0{,}625$.
--- etape but="La part" ---
$\frac{0{,}625}{1{,}5} = \frac{5}{12}$.
:::

:::piege ref=K11 kp=PROB-301.C1:tranche confiance=oui titre="Sachant l'impossible"
$Y$ tombe **exactement** sur $0{,}5$ avec une probabilité de zéro. On vient pourtant de diviser.
--- apres ---
Même idée que la dérivée : deux quantités vont vers zéro, et leur **rapport** se stabilise. On divise par une densité, pas par une probabilité.
:::

:::carte ref=K12/1 kp=PROB-301.C1:tranche titre="Une largeur sur une largeur"
Coupe plate ? Alors la densité conditionnelle est uniforme, et une probabilité devient une **longueur sur une longueur**.
:::

:::recap refs=P2,K09/2,K12/2 titre="Sans regarder"
:::

## Deux mondes mélangés {#S4}

:::predire ref=K13 kp=PROB-301.C1:melange titre="Recoller les morceaux"
On connaît la chance d'une forte baisse dans chaque régime. On veut celle d'un jour **quelconque**.
--- apres ---
On retrouve les $80$ jours sur $1\,000$. Chaque monde compte à proportion de sa fréquence.
:::

:::carte ref=K14/1 kp=PROB-301.C1:melange lire=def-melange titre="Le mot : mélange"
On tire d'abord un régime, puis une valeur dans la loi de ce régime. La densité obtenue est un **mélange** :
$$f(x) = p\,f_1(x) + (1 - p)\,f_2(x)$$
Les poids font $1$, donc l'aire aussi.
:::

:::piege ref=K16 kp=PROB-301.C1:melange confiance=oui titre="Un risque moyen"
L'analyste fait $0{,}8 \times 1 + 0{,}2 \times 3 = 1{,}4$. Cela a l'air raisonnable.
--- apres ---
On moyenne des **carrés**, puis on prend la racine. Les jours agités y pèsent neuf fois plus que les jours calmes.
:::

:::estompe ref=K15 kp=PROB-301.C1:melange montrer=0 titre="Le vrai risque d'un jour quelconque"
**L'idée** : les moyennes sont nulles, donc la variance du mélange est la moyenne pesée des variances.
--- etape but="Passer aux carrés" ---
$1^2 = 1$ et $3^2 = 9$.
--- etape but="Peser" ---
$0{,}8 \times 1 + 0{,}2 \times 9 = 2{,}6$.
--- etape but="Prendre la racine" ---
$\sqrt{2{,}6} \approx 1{,}61$.
:::

:::exemple ref=K17 kp=PROB-301.C1:melange pourquoi_apres=3 titre="Quand les moyennes diffèrent"
Un gérant tire sa méthode à pile ou face. L'une rapporte $6$ en moyenne, l'autre $2$. Variance de chacune : $1$.
--- etape but="La moyenne du mélange" ---
$0{,}5 \times 6 + 0{,}5 \times 2 = 4$.
--- etape but="La moyenne des carrés" ---
$E(X^2) = V + (\text{moyenne})^2$ dans chaque cas : $37$ et $5$. En pesant : $21$.
--- etape but="La variance" ---
$21 - 4^2 = 5$.
:::

:::piege ref=K18 kp=PROB-301.C1:melange confiance=oui titre="Moitié-moitié, ou pile ou face ?"
Dans les deux cas, chaque fonds compte « pour moitié ».
--- apres ---
Un **portefeuille** additionne des valeurs : les hasards se compensent. Un **mélange** en choisit une seule : rien ne se compense.
:::

:::carte ref=K19/1 kp=PROB-301.C1:melange lire=prop-moments-melange titre="Moyenne et variance d'un mélange"
La moyenne et $E(X^2)$ se pèsent comme la densité. La variance vient après :
$$V(X) = E(X^2) - E(X)^2$$
Moyennes nulles ? Il reste la moyenne pesée des variances.
:::

:::recap refs=P3,K19/2,K14/2 titre="Sans regarder"
:::

## Retourner l'information {#S5}

:::estompe ref=K20 kp=PROB-301.C1:bayes montrer=0 figure=regimes titre="La perte de 3 %, enfin"
**L'idée** : au point $-3$, on compare les deux courbes, chacune pesée par la fréquence de son régime.
--- etape but="Peser le calme" ---
$0{,}8 \times 4{,}4 = 3{,}52$.
--- etape but="Peser l'agité" ---
$0{,}2 \times 80{,}7 = 16{,}14$.
--- etape but="Prendre la part" ---
$\frac{16{,}14}{3{,}52 + 16{,}14} \approx 82\,\%$.
:::

:::piege ref=K22 kp=PROB-301.C1:bayes confiance=oui titre="Dix-huit contre un"
L'analyste compare les deux hauteurs, et s'arrête là.
--- apres ---
Une observation ne fait que **déplacer** une croyance. Il faut toujours dire d'où l'on part.
:::

:::carte ref=K23 kp=PROB-301.C1:bayes lire=prop-bayes titre="Bayes, avec des densités"
Chance du régime $1$ après avoir observé $x$ :
$$P(1 \mid x) = \frac{p\,f_1(x)}{p\,f_1(x) + (1 - p)\,f_2(x)}$$
En bas, on reconnaît la densité du mélange.
:::

:::carte ref=K24/1 kp=PROB-301.C1:bayes titre="De tête : contre"
Compte en « contre ». $1$ agité **contre** $4$ calmes ; l'observation multiplie le côté agité. $18$ contre $4$ : $18$ sur $22$. En réunion, c'est plus rapide que la formule.
:::

:::manipuler modele=secante f="100/(1 + 12*exp(-4*x^2/9))" a=0 a_min=0 a_max=5 a_pas=0.1 h=0.1 h_crans=0.1,0.5 x_min=0 x_max=6 nom_x="variation du jour (%)" nom_y="chance d'un jour agité" unite_y=% sans=derivee,formule ref=K36 kp=PROB-301.C1:bayes titre="Le moment où tu changes d'avis"
Petite variation : tu penses « calme ». Grande : « agité ». Fais glisser le point, et trouve la bascule.
--- apres ---
Une règle de décision tient en un nombre : au-delà de $2{,}4$ %, agis comme un jour agité. Il changerait si les jours agités étaient plus fréquents.
:::

:::recap refs=P4,K21/1,K24/2 titre="Sans regarder"
:::

## Des bords plus épais {#S6}

:::predire ref=K25 kp=PROB-301.C1:queues confiance=oui titre="Même écart-type, mêmes catastrophes ?"
Deux modèles, un même nombre pour le risque. La direction en choisira un.
--- apres ---
L'écart-type ne voit pas les **bords**. Deux lois peuvent avoir le même, et ne pas du tout prévoir les mêmes krachs.
:::

:::carte ref=K26 kp=PROB-301.C1:queues titre="D'où viennent les grands écarts"
Pour une très grande variation, demande-toi **quel régime** peut la produire. Les autres ne comptent presque pas.
:::

:::carte ref=K27 kp=PROB-301.C1:queues figure=bords lire=prop-queues titre="Des queues épaisses"
En trait plein, le mélange ; en pointillés, une loi normale de même écart-type. Le mélange est plus haut au centre **et** plus épais aux bords : on dit qu'il a des **queues épaisses**.
:::

:::piege ref=K28 kp=PROB-301.C1:queues confiance=oui titre="Le centre aussi"
On retient souvent « plus de krachs ». C'est la moitié de l'histoire.
--- apres ---
Beaucoup de jours sans histoire, quelques jours terribles, peu de jours moyens. Les vrais marchés ressemblent souvent à cela.
:::

:::python kp=PROB-301.C1:queues titre="Cent mille jours simulés"
```python
from random import random, gauss, seed
seed(3)
grands = 0
for jour in range(100000):
    if random() < 0.2:
        x = gauss(0, 3)
    else:
        x = gauss(0, 1)
    if abs(x) > 6:
        grands = grands + 1
print(grands / 1000)
```
```sortie
0.896
```
--- apres ---
En %, tout près de $0{,}91$. Le `if` est le mélange lui-même : d'abord un régime, ensuite une valeur.
:::

:::predire ref=K30 kp=PROB-301.C1:memoire confiance=oui titre="Il devrait déjà être là"
L'ordre arrive au hasard, à un rythme constant. Tu regardes l'heure pour la dixième fois.
--- apres ---
Le passé ne rapproche rien. C'est une loi conditionnelle un peu spéciale : elle ressemble à la loi de départ.
:::

:::carte ref=K31/1 kp=PROB-301.C1:memoire lire=prop-sans-memoire titre="Sans mémoire"
Si $T$ suit une loi exponentielle, alors, pour tous $s$ et $t$ positifs :
$$P(T > s + t \mid T > s) = P(T > t)$$
Seul le temps **en plus** compte. Aucune autre loi continue ne fait cela.
:::

:::recap refs=P5,K29/1,K31/2 titre="Sans regarder"
:::

## Comme un quant {#S7}

:::carte ref=K33 kp=PROB-301.C1:melange confiance=oui titre="À toi : la phrase fausse"
Trois phrases dites avec aplomb. Une seule te ferait perdre l'entretien.
:::

:::carte ref=K32 kp=PROB-301.C1:tranche titre="À toi : une somme trop petite"
**Dessine** le carré, puis la région que l'information laisse. **Compare** des aires.
:::

:::carte ref=K34/1 kp=PROB-301.C1:tranche titre="À toi : le même, sans dessin"
**Par où attaquer** : c'est l'aire du petit triangle **de droite** qui est facile.
:::

:::carte ref=K35 kp=PROB-301.C1:memoire titre="À toi : le vieux disque dur"
**Sépare** deux questions : ce que dit le modèle, et ce que tu crois du vrai disque.
:::
