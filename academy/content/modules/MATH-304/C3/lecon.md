## L'orange {#S1}

:::presentation
Une planète, un fil électrique, un tuyau : la nature aime les formes rondes. Avec $x$, $y$ et $z$, leurs équations sont compliquées. Avec un rayon et des angles, une seule variable suffit souvent. Ce chapitre présente ces deux repères, et le prix à payer : des petits morceaux dont la taille change d'un endroit à l'autre.
:::

:::objectifs
- Repérer un point en coordonnées cylindriques et sphériques.
- Écrire une petite longueur, une petite aire, un petit volume.
- Calculer un volume ou une masse par couches.
- Écrire le laplacien en coordonnées sphériques.
:::

## Deux nouveaux repères {#S2}

:::definition id=def-cylindriques titre="Coordonnées cylindriques"
Un point est repéré par $r$, sa distance à l'axe $z$, par $\theta$, l'angle autour de cet axe, et par sa hauteur $z$ :
$$x = r \cos \theta, \qquad y = r \sin \theta.$$
:::

:::definition id=def-spheriques titre="Coordonnées sphériques"
Un point est repéré par $r$, sa distance à l'origine, par $\theta$, l'angle entre l'axe $z$ et sa direction (de 0 à $\pi$), et par $\varphi$, l'angle autour de l'axe (de 0 à $2\pi$) :
$$x = r \sin \theta \cos \varphi, \qquad y = r \sin \theta \sin \varphi, \qquad z = r \cos \theta.$$
:::

:::attention
Les mêmes lettres $r$ et $\theta$ n'ont pas le même sens dans les deux repères. Certains livres échangent aussi $\theta$ et $\varphi$ : vérifie toujours la convention.
:::

:::exemple titre="Le point (3 ; 4 ; 12)"
Quelle est sa distance à l'axe ? Et à l'origine ?

--- solution ---

À l'axe : $\sqrt{9 + 16} = 5$. À l'origine : $\sqrt{25 + 144} = 13$.
:::

:::point id=P1 type=nombre reponse="10"
Quelle est la distance à l'axe $z$ du point $(8 \,; 6 \,; 20)$ ?
:::

## Des petits morceaux qui changent de taille {#S3}

Un angle $\mathrm{d}\theta$, en radians, sur un cercle de rayon $r$, donne une longueur $r \, \mathrm{d}\theta$.

:::propriete id=prop-elements titre="Petits volumes"
- Cylindriques : $\mathrm{d}V = r \, \mathrm{d}r \, \mathrm{d}\theta \, \mathrm{d}z$.
- Sphériques : $\mathrm{d}V = r^2 \sin \theta \, \mathrm{d}r \, \mathrm{d}\theta \, \mathrm{d}\varphi$.
:::

:::demonstration de=prop-elements
En sphériques, la petite boîte a trois côtés perpendiculaires. Vers l'extérieur : $\mathrm{d}r$. Du nord au sud, le long d'un cercle de rayon $r$ : $r \, \mathrm{d}\theta$. D'ouest en est, le long d'un parallèle de rayon $r \sin \theta$ : $r \sin \theta \, \mathrm{d}\varphi$. Leur produit donne la formule. En cylindriques, les côtés sont $\mathrm{d}r$, $r \, \mathrm{d}\theta$ et $\mathrm{d}z$.
:::

:::exemple titre="L'aire d'une sphère"
Additionne les petites aires $r^2 \sin \theta \, \mathrm{d}\theta \, \mathrm{d}\varphi$ sur toute la sphère.

--- solution ---

$\int_0^{\pi} \sin \theta \, \mathrm{d}\theta = 2$ et le tour complet donne $2\pi$. L'aire vaut $4\pi r^2$.
:::

:::point id=P2 type=nombre reponse="30"
L'aire du tour d'un cylindre de rayon 3 et de hauteur 5, sans ses deux disques, vaut $\pi$ fois un nombre. Lequel ?
:::

## Additionner les couches {#S4}

:::propriete id=prop-boule titre="Volume d'une boule"
Une boule de rayon $R$ a pour volume $\dfrac{4}{3} \pi R^3$. Si sa masse volumique $\rho$ ne dépend que de $r$, sa masse est $\displaystyle \int_0^R \rho(r) \, 4\pi r^2 \, \mathrm{d}r$.
:::

:::demonstration de=prop-boule
Une coquille de rayon $r$ et d'épaisseur $\mathrm{d}r$ a pour volume $4\pi r^2 \, \mathrm{d}r$. On les additionne : $\int_0^R 4\pi r^2 \, \mathrm{d}r = \frac{4}{3} \pi R^3$. Pour la masse, chaque coquille est multipliée par sa masse volumique.
:::

:::exemple titre="La peau d'une orange"
Rayon 5 cm, peau de 1 cm. Quelle part du volume est de la peau ?

--- solution ---

L'intérieur représente $\left(\dfrac{4}{5}\right)^3 = 0{,}512$ du volume. La peau en représente $48{,}8$ %.
:::

:::point id=P3 type=nombre reponse="18"
La moitié d'une boule de rayon 3 a pour volume $\pi$ fois un nombre. Lequel ?
:::

## Dériver un champ rond {#S5}

:::propriete id=prop-laplacien titre="Laplacien d'un champ qui ne dépend que de r"
- Sphériques : $\Delta f = f'' + \dfrac{2}{r} f' = \dfrac{1}{r^2} \left(r^2 f'\right)'$.
- Cylindriques : $\Delta f = f'' + \dfrac{1}{r} f' = \dfrac{1}{r} \left(r f'\right)'$.
:::

:::demonstration de=prop-laplacien
Le gradient est dirigé selon le rayon et vaut $f'(r)$. Son flux à travers une sphère de rayon $r$ est $4\pi r^2 f'(r)$. D'après le théorème de flux-divergence, une coquille mince de volume $4\pi r^2 \, \mathrm{d}r$ laisse sortir $\Delta f \times 4\pi r^2 \, \mathrm{d}r$. Ce flux est aussi la variation de $4\pi r^2 f'$ entre ses deux faces. On divise : $\Delta f = \dfrac{1}{r^2} \left(r^2 f'\right)'$. Pour un cylindre, on remplace l'aire $4\pi r^2$ par $2\pi r h$.
:::

Quand le champ dépend aussi des angles, le laplacien en sphériques s'écrit
$$\Delta f = \frac{1}{r^2} \frac{\partial}{\partial r}\left(r^2 \frac{\partial f}{\partial r}\right) + \frac{1}{r^2 \sin \theta} \frac{\partial}{\partial \theta}\left(\sin \theta \frac{\partial f}{\partial \theta}\right) + \frac{1}{r^2 \sin^2 \theta} \frac{\partial^2 f}{\partial \varphi^2}.$$

:::exemple titre="Vérifier avec z"
$f = r \cos \theta$, c'est-à-dire $z$.

--- solution ---

Premier terme : $\dfrac{2 \cos \theta}{r}$. Deuxième terme : $\dfrac{1}{r^2 \sin \theta} \times \left(-2 r \sin \theta \cos \theta\right) = -\dfrac{2 \cos \theta}{r}$. Le troisième est nul. Le total vaut 0, comme prévu.
:::

:::point id=P4 type=nombre reponse="24"
En sphériques, $f(r) = r^3$. Quel est son laplacien en $r = 2$ ?
:::

## Comme en examen {#S6}

:::methode titre="Une température stable dans une forme ronde"
1. Choisir le repère : un point ou un axe.
2. Écrire que le laplacien est nul, avec la bonne formule.
3. La solution est $A + \dfrac{B}{r}$ autour d'un point, $A + B \ln r$ autour d'un axe.
4. Trouver $A$ et $B$ avec les températures des deux surfaces.
:::

:::exemple titre="Une coquille chaude"
100 °C en $r = 1$ et 20 °C en $r = 2$.

--- solution ---

$A + B = 100$ et $A + \dfrac{B}{2} = 20$, donc $B = 160$ et $A = -60$. En $r = 1{,}6$ : $-60 + 100 = 40$ °C. Une ligne droite aurait donné 52 °C.
:::

## Récapitulatif {#S7}

:::resume
- Cylindriques : autour d'un axe. Sphériques : autour d'un point.
- Une longueur est un rayon fois un angle.
- Petit volume : $r$ en cylindriques, $r^2 \sin \theta$ en sphériques.
- Le volume se cache près de la surface.
- Laplacien radial : $f'' + \frac{2}{r} f'$, ou $f'' + \frac{1}{r} f'$ autour d'un axe.
:::

:::references
- [mit-18-02] couvre : les coordonnées cylindriques et sphériques et les intégrales triples.
- [boas-methods] couvre : les opérateurs en coordonnées curvilignes ; ouvrage non vérifié en ligne.
:::
