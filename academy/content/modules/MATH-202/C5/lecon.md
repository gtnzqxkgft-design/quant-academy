## Des colonnes au lieu de rectangles {#S1}

:::presentation
Combien d'habitants dans une ville où la densité change d'une rue à l'autre ? Il faut additionner sur une surface, plus seulement sur une ligne. Ce chapitre construit l'intégrale double, la ramène à deux intégrales simples, puis choisit un meilleur découpage pour ce qui est rond. Au bout du chemin : l'aire sous la courbe en cloche, que rien d'autre ne sait calculer.
:::

:::objectifs
- Interpréter une intégrale double comme un volume ou un total.
- Calculer sur un rectangle avec Fubini.
- Écrire les bornes d'un domaine qui n'est pas un rectangle.
- Changer l'ordre d'intégration.
- Passer en coordonnées polaires, sans oublier le facteur $r$.
- Démontrer que l'aire sous $e^{-x^2}$ vaut $\sqrt{\pi}$.
:::

:::definition id=def-integrale-double titre="Intégrale double"
Soit $f$ continue sur un domaine borné $D$. On coupe $D$ en petites cases et on additionne les volumes « hauteur $f$, fois aire de la case ». Quand la taille des cases tend vers $0$, ce total tend vers un nombre : l'**intégrale double** de $f$ sur $D$, notée $\int\!\!\!\int_D f(x \,; y)\,\mathrm{d}x\,\mathrm{d}y$.
:::

Si $f$ est positive, c'est un volume. Si $f$ est une densité, c'est un total : des habitants, des kilos. Si $f = 1$, c'est l'aire de $D$. Comme pour les intégrales simples, nous admettons que cette limite existe pour une fonction continue sur les domaines de ce chapitre.

:::propriete id=prop-fubini titre="Théorème de Fubini (admis)"
Si $f$ est continue sur le rectangle $a \leq x \leq b$, $c \leq y \leq d$, alors
$$\int\!\!\!\int f = \int_a^b\left(\int_c^d f(x \,; y)\,\mathrm{d}y\right)\mathrm{d}x = \int_c^d\left(\int_a^b f(x \,; y)\,\mathrm{d}x\right)\mathrm{d}y.$$
:::

L'idée : $\int_c^d f(x \,; y)\,\mathrm{d}y$ est l'aire d'une tranche du volume, à $x$ bloqué. On additionne ensuite les tranches.

:::exemple titre="Les deux ordres"
Intégrer $x + 2y$ sur $0 \leq x \leq 3$, $0 \leq y \leq 2$.

--- solution ---

1. En $y$ d'abord : $\int_0^2 (x + 2y)\,\mathrm{d}y = 2x + 4$, puis $\int_0^3 (2x + 4)\,\mathrm{d}x = 21$.
2. En $x$ d'abord : $\int_0^3 (x + 2y)\,\mathrm{d}x = 4{,}5 + 6y$, puis $\int_0^2 (4{,}5 + 6y)\,\mathrm{d}y = 21$.
:::

:::attention
$\int\!\!\!\int u(x)\,v(y) = \int u \times \int v$ demande un **produit** de deux fonctions d'une variable et un **rectangle**. Pour une somme, ou pour un triangle, c'est faux.
:::

:::point id=P1 type=nombre reponse="10"
Quatre colonnes ont pour hauteurs $2$, $4$, $5$ et $9$. Chaque case a une aire de $0{,}5$. Quel est leur volume total ?
:::

## Un bord qui n'est pas droit {#S2}

:::propriete id=prop-domaine titre="Bornes variables (admis)"
Si $D$ est l'ensemble des points où $a \leq x \leq b$ et $g_1(x) \leq y \leq g_2(x)$, avec $g_1$ et $g_2$ continues, alors
$$\int\!\!\!\int_D f = \int_a^b\left(\int_{g_1(x)}^{g_2(x)} f(x \,; y)\,\mathrm{d}y\right)\mathrm{d}x.$$
:::

:::exemple titre="Une plaque triangulaire"
Une plaque occupe $0 \leq y \leq \frac{x}{2}$, $0 \leq x \leq 4$ (en m), avec une masse de $3x$ kg par m². Quelle est sa masse ?

--- solution ---

1. Trait vertical : $y$ va de $0$ à $\frac{x}{2}$. Tranche : $3x \times \frac{x}{2} = \frac{3x^2}{2}$.
2. $\int_0^4 \frac{3x^2}{2}\,\mathrm{d}x = 32$ kg.
:::

:::methode titre="Changer l'ordre d'intégration"
1. Dessiner le domaine à partir des bornes données.
2. Tracer un trait dans l'autre sens, et lire où il entre et où il sort.
3. Écrire les bornes du dehors : ce sont des nombres.

Exemple : $0 \leq y \leq 3x$ et $0 \leq x \leq 2$. À la hauteur $y$, $x$ va de $\frac{y}{3}$ à $2$, et $y$ de $0$ à $6$.
:::

:::exemple titre="Quand la primitive est introuvable"
Calculer $\int_0^1\left(\int_x^1 e^{y^2}\,\mathrm{d}y\right)\mathrm{d}x$.

--- solution ---

1. On ne connaît pas de primitive de $e^{y^2}$ en $y$. On change l'ordre.
2. À la hauteur $y$, $x$ va de $0$ à $y$ : $\int_0^y e^{y^2}\,\mathrm{d}x = y\,e^{y^2}$.
3. $\int_0^1 y\,e^{y^2}\,\mathrm{d}y = \frac{e - 1}{2} \approx 0{,}86$.
:::

:::point id=P2 type=nombre reponse="9"
Calcule l'intégrale double de $2y$ sur le triangle $0 \leq y \leq x$, $0 \leq x \leq 3$.
:::

## La ville en couronnes {#S3}

:::definition id=def-polaires titre="Coordonnées polaires"
Un point du plan, autre que l'origine, est repéré par sa distance $r > 0$ à l'origine et par son angle $\theta$, compté depuis l'axe des $x$, entre $0$ et $2\pi$ : $x = r\cos\theta$ et $y = r\sin\theta$. On a $x^2 + y^2 = r^2$.
:::

:::propriete id=prop-polaires titre="Le facteur r"
En coordonnées polaires, l'élément d'aire est $r\,\mathrm{d}r\,\mathrm{d}\theta$. Si $f$ ne dépend que de $r$, son intégrale sur le disque de centre $O$ et de rayon $R$ vaut
$$\int_0^{2\pi}\!\int_0^R f(r)\,r\,\mathrm{d}r\,\mathrm{d}\theta = \int_0^R f(r)\,2\pi r\,\mathrm{d}r.$$
:::

:::demonstration de=prop-polaires
Une part de disque de rayon $R$ et d'angle $\mathrm{d}\theta$ a pour aire $\frac{R^2}{2}\,\mathrm{d}\theta$. La case entre $r$ et $r + \mathrm{d}r$ vaut donc $\frac{(r + \mathrm{d}r)^2 - r^2}{2}\,\mathrm{d}\theta = \left(r + \frac{\mathrm{d}r}{2}\right)\mathrm{d}r\,\mathrm{d}\theta$. Quand les cases deviennent minuscules, le terme $\frac{\mathrm{d}r}{2}$ disparaît à la limite. Sur un tour complet, on multiplie par $2\pi$.
:::

:::exemple titre="La ville de la mission"
Densité $6 - \frac65r$ milliers d'habitants par km², rayon $5$ km. Combien d'habitants ?

--- solution ---

1. Couronne à la distance $r$ : $2\pi r\left(6 - \frac65r\right)\mathrm{d}r$.
2. $2\pi\int_0^5\left(6r - \frac65r^2\right)\mathrm{d}r = 2\pi(75 - 50) = 50\pi$.
3. Environ $157{,}1$ milliers : moins que les $200$ milliers demandés.
:::

:::attention
La moyenne des densités prises le long d'un rayon ($3$ milliers par km²) surestime la ville : le bord, presque vide, couvre bien plus de surface que le centre. La vraie moyenne est $\frac{50\pi}{25\pi} = 2$.
:::

:::point id=P3 type=nombre reponse="32"
La densité vaut $4$ partout entre les rayons $1$ et $3$. Le total vaut $k\pi$. Quel est $k$ ?
:::

## L'aire sous la cloche {#S4}

:::propriete id=prop-gauss titre="Intégrale de Gauss"
$\displaystyle\int_{-\infty}^{+\infty} e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}$, et pour tout $c > 0$ et tout $m$ : $\displaystyle\int_{-\infty}^{+\infty} e^{-(x - m)^2/c^2}\,\mathrm{d}x = c\sqrt{\pi}$.
:::

:::demonstration de=prop-gauss
1. On pose $J_R = \int_{-R}^{R} e^{-x^2}\,\mathrm{d}x$. D'après Fubini, $J_R^2 = \int_{-R}^{R} e^{-x^2}\,\mathrm{d}x \times \int_{-R}^{R} e^{-y^2}\,\mathrm{d}y$ est l'intégrale double de $e^{-(x^2 + y^2)}$ sur le carré de côté $2R$.
2. Sur le disque de rayon $\rho$ : $\int_0^{\rho} 2\pi r\,e^{-r^2}\,\mathrm{d}r = \left[-\pi e^{-r^2}\right]_0^{\rho} = \pi\left(1 - e^{-\rho^2}\right)$.
3. Le carré contient le disque de rayon $R$ et il est contenu dans celui de rayon $R\sqrt2$. La fonction est positive, donc $\pi\left(1 - e^{-R^2}\right) \leq J_R^2 \leq \pi\left(1 - e^{-2R^2}\right)$.
4. Quand $R$ tend vers $+\infty$, les deux bouts tendent vers $\pi$. Donc $J_R^2$ tend vers $\pi$, et comme $J_R > 0$, $J_R$ tend vers $\sqrt{\pi}$.
5. Le changement de variable $x = m + cu$ donne la seconde formule.
:::

Avec $c = \sqrt2$ : $\int_{-\infty}^{+\infty} e^{-u^2/2}\,\mathrm{d}u = \sqrt{2\pi} \approx 2{,}507$. C'est le nombre admis dans le module sur les intégrales, et celui qui ramène à $1$ l'aire de la loi normale.

:::finance faits="spy_2025_moyenne_pct,spy_2025_ecart_type_pct,spy_2025_max_pct"
En 2025, les variations quotidiennes du fonds SPY ont eu pour moyenne $0{,}0727$ % et pour écart-type $1{,}2275$ %. La plus forte hausse, $+10{,}50$ %, est à $8{,}49$ écarts-types de la moyenne. Sous une cloche, l'aire au-delà de $8$ écarts-types est inférieure à $6 \times 10^{-16}$. Cette séance a pourtant eu lieu : la cloche décrit mal les jours extrêmes.
:::

:::attention
$\left(\int f\right)^2$ n'est pas $\int f^2$. On écrit la seconde intégrale avec une autre lettre, et on obtient une intégrale double.
:::

:::point id=P4 type=nombre reponse="5"
$\int_{-\infty}^{+\infty} e^{-x^2/25}\,\mathrm{d}x = k\sqrt{\pi}$. Quel est $k$ ?
:::

## Comme un quant {#S5}

1. **Où vit le plus de monde ?** Densité $e^{-r^2/16}$ : on maximise $r\,e^{-r^2/16}$, d'où $r = \sqrt8 \approx 2{,}83$ km. La densité est maximale au centre, pas la population d'une couronne.
2. **Distance moyenne au centre** d'un disque de rayon $6$ : $\frac{1}{36\pi}\int_0^6 2\pi r^2\,\mathrm{d}r = 4$, pas $3$.
3. $\int_0^1\int_x^1 e^{y^2}\,\mathrm{d}y\,\mathrm{d}x = \frac{e - 1}{2}$ : changer l'ordre fait apparaître le $y$ qui manquait.
4. $\int_{-\infty}^{+\infty} e^{-(x - 3)^2/8}\,\mathrm{d}x = 2\sqrt{2\pi}$ : glisser ne change rien, étirer par $2$ double l'aire.
5. **Au-delà de** $3$ : $\int_3^{+\infty} e^{-x^2/2}\,\mathrm{d}x \leq \frac13\int_3^{+\infty} x\,e^{-x^2/2}\,\mathrm{d}x = \frac{e^{-4{,}5}}{3}$. Divisé par $\sqrt{2\pi}$ : environ $0{,}15$ %, pour une vraie valeur de $0{,}135$ %.

:::resume
- Intégrale double : hauteur fois aire de la case, additionné partout.
- Fubini : une variable, puis l'autre, dans l'ordre qu'on veut.
- Domaine courbe : un trait, ses deux bouts. Les bornes du dehors sont des nombres.
- Changer l'ordre : redessiner, jamais échanger les bornes telles quelles.
- Polaires : l'aire d'une case est $r\,\mathrm{d}r\,\mathrm{d}\theta$. Une couronne : $2\pi r\,\mathrm{d}r$.
- $\int_{-\infty}^{+\infty} e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}$, prouvé avec un carré entre deux disques.
:::

:::references
- [mit-18-02] couvre : intégrales doubles et coordonnées polaires ; en anglais.
- [mit-18-02sc] couvre : le même cours, organisé pour apprendre seul ; en anglais.
:::
