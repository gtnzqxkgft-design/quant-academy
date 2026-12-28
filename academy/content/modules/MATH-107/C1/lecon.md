## Viser la Lune {#S1}

:::presentation
Une salle de visée : une antenne, un laser, un bras de robot, un satellite. Partout la même question : un petit angle faux, et l'on tombe à côté de combien ? Ce chapitre apprend à mesurer un angle avec un rayon, à savoir où l'on arrive après avoir tourné, et à se passer de la calculatrice quand c'est possible. Il sert à tout ce qui tourne ou se répète : robots, orbites, images, saisons d'un chiffre d'affaires.
:::

:::objectifs
- Convertir des degrés en radians, et l'inverse, avec une valeur exacte.
- Passer d'un angle à une distance : $s = r\theta$.
- Lire le cosinus et le sinus de n'importe quel angle comme deux coordonnées.
- Reconstruire les valeurs exactes de $\dfrac{\pi}{6}$, $\dfrac{\pi}{4}$ et $\dfrac{\pi}{3}$ avec deux triangles.
- Passer d'un angle à ses jumeaux par un geste, sans formule récitée.
- Lire une pente comme une tangente, et remplacer un petit angle par son sinus à bon escient.
:::

Le laser, le bras de robot, l'échelle, le cerf-volant et les villes sont des exemples fictifs. Les distances de la Lune, du Soleil et le rayon de la Terre sont réels.

Un disque de rayon $20$ cm est vissé au centre d'une roue de rayon $60$ cm. Quand le bord du disque parcourt $30$ cm, celui de la roue en parcourt $90$. Mais $\dfrac{30}{20} = \dfrac{90}{60} = 1{,}5$ : le quotient ne dépend que de l'angle.

:::definition id=def-radian titre="Radian"
Soit un angle au centre d'un cercle de rayon $r$, et $s$ la longueur de l'arc qu'il découpe. Sa mesure en **radians** (rad) est $\theta = \dfrac{s}{r}$. L'angle vaut $1$ rad quand l'arc est aussi long que le rayon.
:::

Ce nombre ne dépend pas du cercle choisi : si l'on agrandit la figure $k$ fois, l'arc et le rayon sont tous deux multipliés par $k$.

:::propriete id=prop-tour titre="Degrés et radians"
Un tour complet vaut $2\pi$ rad, donc $180$° $= \pi$ rad. Un angle de $d$ degrés vaut $\dfrac{d\pi}{180}$ rad.
:::

:::demonstration de=prop-tour
**Idée.** Compter les rayons sur le tour du cercle.

1. Le tour mesure $2\pi r$. Divisé par $r$, il donne $2\pi$.
2. Un demi-tour vaut donc $\pi$ rad, et aussi $180$°.
3. Un degré est la $180$ᵉ partie du demi-tour : $\dfrac{\pi}{180}$ rad. On multiplie par $d$.
:::

:::exemple titre="Trois conversions"
Convertis $60$° et $135$° en radians, puis $\dfrac{2\pi}{9}$ rad en degrés.

--- solution ---

1. $\dfrac{60}{180} \times \pi = \dfrac{\pi}{3}$.
2. $\dfrac{135}{180} \times \pi = \dfrac{3\pi}{4}$.
3. On remplace $\pi$ par $180$° : $\dfrac{2 \times 180}{9} = 40$°.
:::

:::attention
$1$ rad vaut $\dfrac{180}{\pi} \approx 57{,}3$°, et non $60$°. À $60$°, c'est la **corde**, le segment droit entre les deux points du bord, qui a la longueur du rayon. L'arc, lui, est un peu plus long.
:::

:::propriete id=prop-arc titre="Longueur d'un arc"
Sur un cercle de rayon $r$, un angle de $\theta$ **radians** découpe un arc de longueur $s = r\theta$.
:::

C'est la définition du radian, lue à l'envers. Avec un angle en degrés, le résultat serait $57$ fois trop grand.

Un bras de $2$ m qui tourne de $30$° déplace sa pince de $2 \times \dfrac{\pi}{6} \approx 1{,}05$ m. Un satellite situé à $6\,800$ km du centre de la Terre, lancé à $7{,}65$ km/s, parcourt $6\,885$ km en $15$ minutes : il tourne de $\dfrac{6\,885}{6\,800} \approx 1{,}01$ rad, soit environ $58$°. Un tour prend environ $93$ minutes.

:::point id=P1 type=expression reponse="7pi/6"
Convertis $210$° en radians. Valeur exacte.
:::

:::point id=P2 type=nombre unite=m reponse="30"
Une antenne vise un drone à $600$ m. Elle tourne de $0{,}05$ rad. De combien de mètres le point visé se déplace-t-il ?
:::

## Un point sur un cercle {#S2}

Une nacelle part du point le plus à droite d'une grande roue et tourne de $120$°. Aucun triangle rectangle n'a un tel angle. Pourtant deux nombres disent où elle est : sa position horizontale et sa position verticale.

:::definition id=def-cercle titre="Cercle trigonométrique, cosinus et sinus"
Le **cercle trigonométrique** a pour centre $(0 ; 0)$ et pour rayon $1$. On part de $(1 ; 0)$ et l'on tourne de $\theta$ : vers la gauche si $\theta$ est positif, vers la droite s'il est négatif. On arrive au point $M(\theta) = (\cos\theta ; \sin\theta)$. Cela définit le **cosinus** et le **sinus** de tout nombre $\theta$.
:::

« Vers la gauche » veut dire dans le sens inverse des aiguilles d'une montre. Après un tour entier, on retrouve le même point : $M(\theta + 2\pi) = M(\theta)$.

Pour un angle aigu, on retrouve les nombres du collège : dans un triangle rectangle d'hypoténuse $1$, le côté adjacent mesure $\cos\theta$ et le côté opposé $\sin\theta$. Sur un cercle de rayon $r$, tout est agrandi $r$ fois : le point est en $(r\cos\theta ; r\sin\theta)$.

:::propriete id=prop-pythagore titre="La somme des carrés"
Pour tout $\theta$ : $\cos^2\theta + \sin^2\theta = 1$. Le cosinus et le sinus sont donc toujours compris entre $-1$ et $1$.
:::

:::demonstration de=prop-pythagore
**Idée.** Le rayon est l'hypoténuse d'un triangle rectangle.

1. Si $M(\theta)$ n'est pas sur un axe, on le relie à l'axe horizontal par un segment vertical. Le triangle obtenu a pour côtés $\lvert \cos\theta \rvert$ et $\lvert \sin\theta \rvert$, et pour hypoténuse $1$. Pythagore donne l'égalité.
2. Si $M(\theta)$ est sur un axe, une coordonnée vaut $0$ et l'autre $1$ ou $-1$ : l'égalité est vraie aussi.
:::

:::exemple titre="Une coordonnée connue, l'autre à trouver"
$\cos\theta = \dfrac{9}{41}$ et $M(\theta)$ est en bas du cercle. Que vaut $\sin\theta$ ?

--- solution ---

1. $\sin^2\theta = 1 - \dfrac{81}{1\,681} = \dfrac{1\,600}{1\,681}$.
2. Deux nombres ont ce carré : $\dfrac{40}{41}$ et $-\dfrac{40}{41}$.
3. En bas, le sinus est négatif : $\sin\theta = -\dfrac{40}{41}$.
:::

:::attention
Un cosinus ne donne pas un seul sinus. Si $\cos\theta = 0{,}8$, alors $\sin\theta$ vaut $0{,}6$ ou $-0{,}6$. Il faut savoir si le point est en haut ou en bas.
:::

Pour placer un angle donné en radians, compare-le aux quarts de tour : $1{,}57$, $3{,}14$, $4{,}71$ et $6{,}28$. Ainsi $4$ rad finit en bas à gauche.

:::point id=P3 type=expression reponse="-35/37"
$M(\theta)$ est dans la moitié **gauche** du cercle, et $\sin\theta = \dfrac{12}{37}$. Que vaut $\cos\theta$, en valeur exacte ?
:::

## Les angles que l'on connaît par cœur {#S3}

Une échelle de $10$ m atteint $5$ m de haut à $30$°. À $60$°, elle atteint environ $8{,}66$ m, pas $10$ : le sinus n'est pas proportionnel à l'angle.

:::propriete id=prop-valeurs titre="Valeurs exactes"
$M\left(\dfrac{\pi}{6}\right) = \left(\dfrac{\sqrt 3}{2} ; \dfrac{1}{2}\right)$, $M\left(\dfrac{\pi}{4}\right) = \left(\dfrac{\sqrt 2}{2} ; \dfrac{\sqrt 2}{2}\right)$ et $M\left(\dfrac{\pi}{3}\right) = \left(\dfrac{1}{2} ; \dfrac{\sqrt 3}{2}\right)$. Les sinus sont donc $\dfrac{\sqrt 1}{2}$, $\dfrac{\sqrt 2}{2}$, $\dfrac{\sqrt 3}{2}$, et les cosinus la même liste, lue à l'envers.
:::

:::demonstration de=prop-valeurs
**Idée.** Couper un carré, puis un triangle aux trois côtés égaux.

1. Un carré coupé par sa diagonale, de longueur $1$, donne deux petits côtés égaux $x$, avec $2x^2 = 1$. Donc $x = \dfrac{1}{\sqrt 2} = \dfrac{\sqrt 2}{2}$ : ce sont le cosinus et le sinus de $45$°.
2. Un triangle de côtés $1$, $1$ et $1$ a trois angles de $60$°. Sa hauteur coupe un côté en deux moitiés de $\dfrac{1}{2}$.
3. Cette hauteur mesure $\sqrt{1 - \dfrac{1}{4}} = \dfrac{\sqrt 3}{2}$. On lit $\cos 60$° $= \dfrac{1}{2}$ et $\sin 60$° $= \dfrac{\sqrt 3}{2}$.
4. L'angle du haut vaut $30$° : on échange les deux longueurs.
:::

Et sur les axes : $M(0) = (1 ; 0)$, $M\left(\dfrac{\pi}{2}\right) = (0 ; 1)$, $M(\pi) = (-1 ; 0)$.

Une calculatrice ou un programme peut lire l'angle dans la mauvaise unité, sans rien signaler. Python compte en radians.

:::python
```python
import math
print(round(math.sin(90), 3))
print(round(math.sin(math.radians(90)), 3))
print(round(math.sin(math.radians(30)), 3))
```
```sortie
0.894
1.0
0.5
```
:::

:::point id=P4 type=expression reponse="racine(3)/2"
Que vaut $\cos\dfrac{\pi}{6}$ ? Valeur exacte.
:::

## Tourner sans recalculer {#S4}

$\sin 130$° $= \sin 50$° : les deux points sont à la même hauteur, l'un à gauche, l'autre à droite. Un point calculé en donne quatre autres.

:::propriete id=prop-symetries titre="Quatre gestes"
Soit $M(\theta) = (x ; y)$. Pour tout $\theta$ :

- $M(-\theta) = (x ; -y)$ : miroir haut-bas ;
- $M(\pi - \theta) = (-x ; y)$ : miroir gauche-droite ;
- $M(\pi + \theta) = (-x ; -y)$ : demi-tour ;
- $M\left(\theta + \dfrac{\pi}{2}\right) = (-y ; x)$ : quart de tour vers la gauche.
:::

:::demonstration de=prop-symetries
**Idée.** Suivre le point pendant le geste.

1. Tourner de $\theta$ vers la droite au lieu de la gauche donne l'image dans l'axe horizontal : la hauteur change de signe.
2. Le quart de tour envoie l'axe horizontal sur l'axe vertical, et l'axe vertical sur l'axe horizontal dirigé vers la gauche. Ce qui valait $x$ à l'horizontale vaut $x$ à la verticale ; ce qui valait $y$ à la verticale vaut $-y$ à l'horizontale.
3. Le demi-tour est fait de deux quarts de tour : $(x ; y)$ devient $(-y ; x)$, puis $(-x ; -y)$.
4. $\pi - \theta$, c'est un demi-tour après $-\theta$ : $(x ; -y)$ devient $(-x ; y)$.
:::

:::exemple titre="Cinq quarts de π"
Que vaut $\sin\dfrac{5\pi}{4}$ ?

--- solution ---

1. $\dfrac{5\pi}{4} = \pi + \dfrac{\pi}{4}$ : un demi-tour après $\dfrac{\pi}{4}$.
2. Le demi-tour change les deux signes.
3. $\sin\dfrac{5\pi}{4} = -\sin\dfrac{\pi}{4} = -\dfrac{\sqrt 2}{2}$.
:::

:::attention
$\sin(\pi + \theta)$ n'est pas $\sin\theta$ : c'est $-\sin\theta$. Si $\sin\theta = 0{,}3$, alors $\sin(\pi - \theta) = 0{,}3$ mais $\sin(\pi + \theta) = -0{,}3$. Et $\cos\left(\theta + \dfrac{\pi}{2}\right) = -0{,}3$.
:::

:::point id=P5 type=vecteur reponse="(-1/2 ; racine(3)/2)"
Donne les coordonnées exactes de $M\left(\dfrac{2\pi}{3}\right)$.
:::

## Une pente, un tout petit angle {#S5}

Une route « à $8$ % » descend de $8$ m quand on avance de $100$ m à l'horizontale. Son angle n'est pas de $8$° : il vaut environ $4{,}6$°.

:::definition id=def-tangente titre="Tangente"
Si $\cos\theta \neq 0$, la **tangente** de $\theta$ est $\tan\theta = \dfrac{\sin\theta}{\cos\theta}$. C'est la pente de la droite qui passe par le centre et par $M(\theta)$.
:::

Pour $M(\theta) = (0{,}8 ; 0{,}6)$, la pente est $\dfrac{0{,}6}{0{,}8} = \dfrac{3}{4}$. À $\dfrac{\pi}{2}$, le cosinus est nul : la droite est verticale et la tangente n'existe pas. Juste avant, elle est immense : $\tan 89$° $\approx 57{,}3$ et $\tan 89{,}9$° $\approx 573$. Retrouver un angle à partir de sa tangente viendra plus loin dans ce module.

:::propriete id=prop-petits-angles titre="Petits angles"
Pour $0 < \theta < \dfrac{\pi}{2}$, avec $\theta$ **en radians** : $\sin\theta < \theta < \tan\theta$. Quand $\theta$ est petit, $\sin\theta \approx \theta \approx \tan\theta$. Pour $\theta \leq 0{,}2$, remplacer $\sin\theta$ par $\theta$ coûte moins de $1$ %.
:::

:::demonstration de=prop-petits-angles
**Idée.** Comparer trois surfaces emboîtées, sur un cercle de rayon $1$.

1. Le petit triangle a pour base $1$ et pour hauteur $\sin\theta$ : son aire est $\dfrac{\sin\theta}{2}$.
2. La part de disque est la fraction $\dfrac{\theta}{2\pi}$ d'un disque d'aire $\pi$ : son aire est $\dfrac{\theta}{2}$.
3. Le grand triangle a pour base $1$ et pour hauteur $\tan\theta$ : son aire est $\dfrac{\tan\theta}{2}$.
4. Chacune contient la précédente : $\sin\theta < \theta < \tan\theta$.
5. On divise $\theta < \dfrac{\sin\theta}{\cos\theta}$ par $\theta$, puis on multiplie par $\cos\theta$ : $\cos\theta < \dfrac{\sin\theta}{\theta} < 1$. Quand l'angle est petit, le cosinus est proche de $1$, donc le quotient aussi.
6. Le seuil de $1$ % se lit à la calculatrice : $\dfrac{\sin 0{,}2}{0{,}2} \approx 0{,}9933$. Pour un angle plus petit, l'erreur l'est aussi : on l'admet ici, la figure à curseur le montre.
:::

Un degré vaut environ $0{,}017$ rad : à $100$ m, un écart de $1$° déplace la visée de $1{,}7$ m. Un phare de $40$ m vu sous un angle de $0{,}02$ rad est à $\dfrac{40}{0{,}02} = 2\,000$ m. Un petit angle mesure une grande distance.

:::finance sans_donnees="exemple fictif : un rendement de 2 %, puis de 60 %"
Le rendement logarithmique $\ln(1 + x)$ se confond avec $x$ quand $x$ est petit : $\ln(1{,}02) \approx 1{,}98$ %. Pour un grand rendement, l'écart est énorme : $\ln(1{,}6) \approx 47{,}0$ %. C'est la même idée que $\sin\theta \approx \theta$ : de très près, une courbe se confond avec une droite. Le raccourci est permis, à condition de savoir jusqu'où.
:::

:::point id=P6 type=nombre unite=m tolerance=5 reponse="2000"
Un phare de $40$ m de haut est vu de loin sous un angle de $0{,}02$ rad. À quelle distance es-tu, en mètres ? Utilise le raccourci des petits angles.
:::

## Comme un quant {#S6}

**La visée.** Un degré d'erreur à $384\,400$ km : $384\,400 \times \dfrac{\pi}{180} \approx 6\,709$ km. C'est plus que le rayon de la Terre.

**Ce qui disparaît du calcul.** On ajoute $1$ m à une corde qui fait le tour de la Terre. $2\pi(R + h) = 2\pi R + 1$ donne $h = \dfrac{1}{2\pi} \approx 0{,}16$ m : le rayon $R$ n'y est plus.

**Le même angle, deux tailles.** Le Soleil, de rayon $695\,700$ km, est à $149{,}6$ millions de km : il occupe environ $0{,}0093$ rad. Une pièce de $2$ cm occupe le même angle à $215$ cm. C'est un calcul : on ne regarde pas le Soleil en face.

**Mesurer trop grand pour soi.** Deux villes distantes de $800$ km du nord au sud voient, à midi, des ombres qui diffèrent de $7{,}2$°. Le rayon de la Terre est donc proche de $\dfrac{800 \times 180}{7{,}2 \, \pi} \approx 6\,366$ km. La valeur de référence à l'équateur est $6\,378$ km.

**Comparer des hauteurs.** En radians, $\sin 4 < \sin 3 < \sin 1 < \sin 2$ : on place les points, on ne calcule rien.

**Élever au carré.** Si $\cos\theta + \sin\theta = 1{,}2$, alors $1{,}44 = 1 + 2\cos\theta\sin\theta$, donc $\cos\theta\sin\theta = 0{,}22$.

:::resume
- Angle en radians = arc ÷ rayon. $180$° $= \pi$ rad, et $1$ rad $\approx 57{,}3$°.
- $s = r\theta$, avec $\theta$ en radians.
- $M(\theta) = (\cos\theta ; \sin\theta)$ : l'horizontale d'abord, la verticale ensuite, pour tout angle.
- $\cos^2\theta + \sin^2\theta = 1$. Le quart du cercle donne le signe.
- Demi-carré : $\dfrac{\sqrt 2}{2}$. Demi-triangle équilatéral : $\dfrac{1}{2}$ et $\dfrac{\sqrt 3}{2}$.
- Un quart de tour vers la gauche envoie $(x ; y)$ sur $(-y ; x)$.
- $\tan\theta$ est une pente. Pour un petit angle en radians, $\sin\theta \approx \theta \approx \tan\theta$.
:::

:::references
- [nasa-fiche-lune] couvre : la distance moyenne de la Terre à la Lune ; en anglais.
- [uai-2015-b3] couvre : les rayons nominaux du Soleil et de la Terre ; en anglais.
- [uai-2012-b2] couvre : la distance de la Terre au Soleil, prise égale à une unité astronomique ; version française.
- [esa-fiche-iss] couvre : la vitesse et l'altitude de l'orbite de la Station spatiale internationale ; en anglais.
:::
