## Trente minutes à vélo {#S1}

:::presentation
Un nuage de mesures cache parfois deux populations. Personne n'a noté qui vient d'où. Tu apprends à calculer la probabilité qu'un point vienne de chaque groupe, puis à retrouver les groupes en deux gestes répétés. Tu vois aussi quand ce calcul raconte une histoire fausse.
:::

:::objectifs
- Écrire la hauteur d'un mélange de deux cloches.
- Calculer la part de chaque groupe en un point.
- Faire deux tours complets de l'algorithme à la main.
- Reconnaître un départ bloqué, un groupe effondré, une conclusion trop rapide.
:::

## Un nuage, deux cloches {#S2}

:::definition id=def-melange titre="Mélange de deux cloches"
On tire d'abord un groupe : A avec le poids $p$, B avec le poids $1 - p$. On tire ensuite une mesure dans ce groupe. La hauteur du mélange au point $x$ vaut $p\,h_A(x) + (1-p)\,h_B(x)$, où $h(x) = \frac{1}{\sigma\sqrt{2\pi}}\,e^{-(x-m)^2/(2\sigma^2)}$ est la hauteur d'une cloche de centre $m$ et de largeur $\sigma$. L'origine du point est une **variable cachée** : elle existe, mais on ne la voit pas.
:::

:::propriete id=prop-creux titre="Quand le milieu se creuse"
Deux cloches ont le même poids et la même largeur. Si leurs centres sont séparés de plus de deux largeurs, le milieu du mélange est un creux.
:::

:::demonstration de=prop-creux
Prends la largeur pour unité, et place les centres en $-u$ et $u$. Soit $\varphi$ la cloche centrée en $0$. Le mélange est $f(t) = \frac{1}{2}\left(\varphi(t-u) + \varphi(t+u)\right)$.

Par symétrie, $f'(0) = 0$. Comme $\varphi''(t) = (t^2 - 1)\,\varphi(t)$, on obtient $f''(0) = (u^2 - 1)\,\varphi(u)$. Si $u > 1$, ce nombre est positif : le milieu est un minimum local. Or $u > 1$ veut dire que l'écart $2u$ dépasse deux largeurs.
:::

:::point id=P1 type=nombre reponse="0.13"
En un point, la cloche A a une hauteur de 0,2 et la cloche B de 0,1. A pèse 0,3 et B pèse 0,7. Quelle est la hauteur du mélange ?
:::

## De quel groupe vient ce point ? {#S3}

:::definition id=def-part titre="La part d'un groupe"
La part de A au point $x$ est la probabilité que le point vienne de A, sachant sa valeur : $g_A(x) = \frac{p\,h_A(x)}{p\,h_A(x) + (1-p)\,h_B(x)}$. Les parts de A et de B font 1. On l'appelle aussi responsabilité.
:::

:::propriete id=prop-avance titre="À largeur égale, l'avance est une droite"
Si les deux cloches ont la même largeur $\sigma$, alors $\ln\frac{g_A(x)}{g_B(x)} = \ln\frac{p}{1-p} + \frac{m_A - m_B}{\sigma^2}\left(x - \frac{m_A + m_B}{2}\right)$.
:::

:::demonstration de=prop-avance
Dans le rapport $g_A / g_B$, le total du bas se simplifie, et la constante devant l'exponentielle aussi. Il reste $\ln\frac{p}{1-p} + \frac{(x - m_B)^2 - (x - m_A)^2}{2\sigma^2}$.

On développe : les $x^2$ s'annulent. Le numérateur vaut $2x(m_A - m_B) - (m_A^2 - m_B^2)$, soit $2(m_A - m_B)\left(x - \frac{m_A + m_B}{2}\right)$. On divise par $2\sigma^2$.

Au milieu des deux centres, seul reste le poids. Si les largeurs diffèrent, les $x^2$ ne s'annulent plus : la frontière peut alors avoir deux bords.
:::

:::attention
Une part proche de 1 ne dit pas que le point ressemble au groupe. Elle dit que l'autre groupe convient encore moins. Regarde aussi la hauteur du mélange en ce point.
:::

:::point id=P2 type=nombre reponse="0.8" forme=probabilite
A pèse 0,4 et B pèse 0,6. Au point mesuré, la cloche A a une hauteur de 0,3 et la cloche B de 0,05. Quelle est la part de A ?
:::

## Un tour, puis un autre {#S4}

:::methode titre="Un tour d'espérance-maximisation"
1. Avec les cloches actuelles, calcule la part $g_i$ de chaque point $x_i$ dans A.
2. Additionne : $N = \sum g_i$ est le nombre de points attendu dans A.
3. Nouveau poids : $N / n$, où $n$ est le nombre de points.
4. Nouveau centre : $m = \frac{1}{N}\sum g_i x_i$.
5. Nouvelle variance : $\frac{1}{N}\sum g_i (x_i - m)^2$, avec le nouveau centre. C'est aussi $\frac{1}{N}\sum g_i x_i^2 - m^2$, plus rapide à la main.
6. Fais de même pour B, puis recommence.
:::

:::exemple titre="Deux tours complets sur quatre points"
Points 0, 1, 2, 3. Au départ, les poids sont égaux, les centres sont 1 et 2, et les deux cloches ont la même variance, $\frac{1}{2\ln 2} \approx 0{,}72$. Avec cette variance, la hauteur vaut $2^{-d^2}$ à distance $d$ du centre, à une constante près. Que deviennent le poids, le centre et la variance de A ?

--- solution ---

**Premier tour.** Les parts dans A valent $\frac{8}{9}$, $\frac{2}{3}$, $\frac{1}{3}$ et $\frac{1}{9}$.

- Poids : la somme des parts est 2, sur 4 points, donc $\frac{1}{2}$.
- Centre : $\frac{1}{2}\left(\frac{2}{3} + \frac{2}{3} + \frac{1}{3}\right) = \frac{5}{6} \approx 0{,}833$.
- Variance : $\frac{1}{2}\left(\frac{2}{3} + \frac{4}{3} + 1\right) - \frac{25}{36} = \frac{3}{2} - \frac{25}{36} = \frac{29}{36} \approx 0{,}806$.

Le nuage est symétrique autour de 1,5. B a donc le même poids et la même variance, et son centre est $\frac{13}{6}$.

**Deuxième tour.** Les variances sont égales, donc le logarithme du rapport des hauteurs vaut $\frac{(x - 13/6)^2 - (x - 5/6)^2}{2 \times 29/36}$. Au point 0, on trouve $\frac{72}{29} \approx 2{,}483$. Au point 1, $\frac{24}{29} \approx 0{,}828$. Les parts valent environ 0,923, 0,696, 0,304 et 0,077.

- Poids : la somme est encore 2, donc $\frac{1}{2}$.
- Centre : $\frac{1}{2}(0{,}696 + 0{,}608 + 0{,}231) \approx 0{,}768$.
- Variance : $\frac{1}{2}(0{,}696 + 1{,}216 + 0{,}693) - 0{,}768^2 \approx 0{,}71$.

Par symétrie, le centre de B arrive à environ 2,232, avec la même variance. Le poids ne bouge pas ici à cause de la symétrie. Dans un nuage quelconque, il change aussi.
:::

Le programme refait ces deux tours, avec les poids, les centres et les variances des deux groupes.

:::python
```python
import math

def h(x, m, v):
    e = (x - m)**2 / (2 * v)
    return math.exp(-e) / math.sqrt(v)

def refaire(xs, gs):
    n = sum(gs)
    m = sum(g * x for x, g in zip(xs, gs)) / n
    c = sum(g * x * x for x, g in zip(xs, gs)) / n
    return n / len(xs), m, c - m * m

xs = [0, 1, 2, 3]
v0 = 1 / (2 * math.log(2))
A = (0.5, 1, v0)               # poids, centre, variance
B = (0.5, 2, v0)
for k in range(2):
    gs = []
    for x in xs:
        a = A[0] * h(x, A[1], A[2])
        b = B[0] * h(x, B[1], B[2])
        gs.append(a / (a + b))
    A = refaire(xs, gs)
    B = refaire(xs, [1 - g for g in gs])
    print([round(z, 2) for z in A], [round(z, 2) for z in B])
```
:::

Le centre de A passe de 1 à 0,83, puis à 0,77 : le second pas est plus court que le premier. Sa variance passe de 0,72 à 0,81, puis à 0,71. Les deux groupes sont refaits avec les mêmes parts, calculées avant de toucher aux cloches.

:::propriete id=prop-moyenne titre="Un contrôle gratuit"
Après un tour complet, où l'on refait les poids et les centres, la moyenne du mélange est exactement la moyenne des données.
:::

:::demonstration de=prop-moyenne
Le poids de A fois son centre vaut $\frac{N_A}{n} \times \frac{1}{N_A}\sum g_i x_i = \frac{1}{n}\sum g_i x_i$. Pour B, on obtient $\frac{1}{n}\sum (1 - g_i)\,x_i$. On additionne : les parts d'un même point font 1, et il reste $\frac{1}{n}\sum x_i$. Si ton calcul à la main ne vérifie pas cette égalité, il contient une erreur.
:::

:::point id=P3 type=nombre reponse="3"
Deux points, 2 et 6. Leurs parts dans A valent 0,9 et 0,3. Quel est le nouveau centre de A ?
:::

## Quand le mélange trompe {#S5}

**Un départ sans différence.** Deux cloches identiques donnent à chaque point une part de 0,5. Elles font alors la même moyenne et restent confondues.

**Un groupe qui s'effondre.** Pose une cloche sur une seule mesure, et réduis sa largeur. Sa hauteur, environ $0{,}4 / \sigma$, monte sans limite. Les autres mesures restent couvertes par l'autre cloche. Le score, somme des logarithmes des hauteurs, grandit donc autant qu'on veut, sans rien apprendre. On impose une largeur minimale.

**Des noms échangés.** Rien dans les données ne dit quel groupe s'appelle A. Deux départs peuvent donner la même solution avec les noms inversés.

:::exemple titre="Les crabes de Naples"
En 1894, Karl Pearson étudie 1000 crabes mesurés par Weldon. La courbe des fronts, rapportés à la longueur du corps, est asymétrique. Il la décompose en deux cloches. Est-ce la preuve de deux familles ?

--- solution ---

Non, c'est une hypothèse qui convient à la courbe. Deux cloches inégales peuvent donner une courbe penchée, mais un seul groupe asymétrique aussi. Le calcul rend deux groupes parce qu'on lui en a demandé deux.

Pour avancer, il faut autre chose que la forme : une deuxième mesure sur les mêmes animaux, ou un tri fait sans regarder la première.
:::

:::attention
Ajouter des cloches fait en général monter le score sur les mêmes données. Ce n'est pas une preuve qu'il existe plus de groupes. Compare les modèles sur des données gardées à part.
:::

:::point id=P4 type=nombre reponse="8"
Au centre d'une cloche, la hauteur vaut environ 0,4 divisé par la largeur. La largeur est de 0,05. Quelle est la hauteur ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre modèle a trouvé deux types de clients »"
Exemple inventé. Un mélange ajusté sur les montants d'achat donne deux groupes : 85 % autour de 30 €, 15 % autour de 70 €. Le service commercial veut deux campagnes. Que réponds-tu ?

--- solution ---

**Le raisonnement.** On vérifie d'abord que la solution est saine : pas de largeur minuscule, et les mêmes groupes avec d'autres départs. On compare ensuite avec une seule courbe asymétrique, sur des clients gardés à part. Enfin, on regarde combien de clients ont une part proche de 0,5 : ceux-là, aucune campagne ne peut les cibler avec assurance.

**En deux phrases.** « Deux cloches décrivent bien les montants, mais cela ne prouve pas deux types de clients. Je vérifie que ces groupes se distinguent aussi sur une autre information, comme la fréquence d'achat, avant de payer deux campagnes. »
:::

## Récapitulatif {#S7}

:::resume
- Un mélange : on tire un groupe, puis une mesure.
- Sa hauteur : chaque hauteur, multipliée par son poids.
- La part : ce qu'un groupe apporte, divisé par le total.
- Un tour : calculer les parts, puis refaire poids, centres et largeurs.
- Un score très haut peut venir d'une cloche refermée.
- Une courbe penchée ne prouve pas deux groupes.
:::

:::references
- [pearson-1894] couvre : la décomposition de la courbe des crabes en deux cloches. En anglais.
- [biais-melange-pmc] couvre : les 1000 crabes, le rapport mesuré et la méthode des moments. En anglais.
- [melanges-intro-2017] couvre : les cinq nombres de Pearson et les usages plus anciens des mélanges. En anglais.
- [stanford-cs229] couvre : un cours avancé d'apprentissage automatique, pour aller plus loin. En anglais.
:::
