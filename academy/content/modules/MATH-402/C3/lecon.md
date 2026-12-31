## Une seule courbe, trois notes {#S1}

:::presentation
Le chapitre précédent projetait sur quelques directions. Celui-ci prend une infinité de directions perpendiculaires, les ondes de fréquence entière, et montre que toute fonction de carré intégrable s'y décompose. On en tire une méthode de calcul, une façon de compresser, et trois sens différents du mot « converge ».
:::

:::objectifs
- Calculer les coefficients de Fourier d'un signal carré et d'une dent de scie.
- Énoncer et démontrer l'égalité de Parseval, puis l'utiliser pour mesurer une perte.
- Relier la régularité d'une fonction à la vitesse de ses coefficients.
- Distinguer convergence en moyenne, en un point, et uniforme.
:::

## Des fréquences à angle droit {#S2}

:::definition id=def-base titre="Base hilbertienne"
Une famille orthonormée $(e_n)$ d'un espace de Hilbert est une **base hilbertienne** si seul l'élément nul est orthogonal à tous les $e_n$.
:::

:::propriete id=prop-ondes titre="Les ondes sont orthonormées"
Sur $L^2([-\pi ; \pi])$, avec $\langle f, g\rangle = \frac{1}{\pi}\int_{-\pi}^{\pi} fg$, la constante $\frac{1}{\sqrt{2}}$, les $\cos(nx)$ et les $\sin(nx)$, pour $n \geq 1$, forment une famille orthonormée. C'est même une base hilbertienne.
:::

:::demonstration de=prop-ondes
**Orthonormée.** On utilise $\sin a \sin b = \frac{1}{2}\left(\cos(a - b) - \cos(a + b)\right)$. Pour deux fréquences différentes, on intègre deux cosinus sur un nombre entier de périodes : zéro. Pour la même fréquence, il reste $\frac{1}{\pi}\int_{-\pi}^{\pi} \frac{1}{2}\, dx = 1$. Les autres cas sont semblables, et un sinus fois un cosinus est impair.

**Base.** Voici l'idée. Le théorème de Fejér, admis ici, dit que toute fonction continue et périodique est limite uniforme de sommes d'ondes. De plus, toute fonction de $L^2$ est limite, dans $L^2$, de fonctions continues périodiques. Si $f$ est orthogonale à toutes les ondes, elle l'est donc à des fonctions aussi proches d'elle que l'on veut, et $\lVert f\rVert^2 = \langle f, f\rangle = 0$.
:::

:::attention
Avec ce produit scalaire, $\lVert 1\rVert^2 = 2$. Une constante $c$ apporte une énergie de $2c^2$, et non de $c^2$.
:::

:::point id=P1 type=nombre reponse="13"
Combien vaut la norme de $5\sin(x) + 12\cos(4x)$ ?
:::

## Extraire une fréquence {#S3}

:::propriete id=prop-coefficients titre="Coefficients de Fourier"
Pour $n \geq 1$, on pose $a_n = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\cos(nx)\, dx$ et $b_n = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\sin(nx)\, dx$, et l'on note $m$ la moyenne de $f$. La **série de Fourier** de $f$ est $m + \sum_{n \geq 1} \left(a_n\cos(nx) + b_n\sin(nx)\right)$. Si $f$ est impaire, $m$ et tous les $a_n$ sont nuls. Si elle est paire, ce sont les $b_n$.
:::

:::demonstration de=prop-coefficients
Ce sont les projections sur les directions de la base. La projection sur la constante est la moyenne, comme au chapitre 2. Pour les symétries, le produit d'une fonction paire et d'une fonction impaire est impair, et son intégrale sur $[-\pi ; \pi]$ est nulle.
:::

:::exemple titre="Le signal carré et la dent de scie"
Calculer les $b_n$ du signal carré, puis ceux de $f(x) = x$.

--- solution ---

Signal carré : $b_n = \frac{2}{\pi}\int_0^{\pi}\sin(nx)\, dx = \frac{2}{n\pi}\left(1 - \cos(n\pi)\right)$. C'est $\frac{4}{n\pi}$ si $n$ est impair, et 0 sinon. Dent de scie : on intègre par parties. $b_n = \frac{2}{\pi}\left[-\frac{x\cos(nx)}{n}\right]_0^{\pi} + \frac{2}{n\pi}\int_0^{\pi}\cos(nx)\, dx$. La seconde intégrale est nulle, donc $b_n = -\frac{2\cos(n\pi)}{n}$ : de taille $\frac{2}{n}$, avec le signe $+$ pour $n$ impair.
:::

:::python
```python
from math import pi, sin

def carre(x, m):
    s = 0
    for k in range(m):
        n = 2 * k + 1
        s += 4 / (n * pi) * sin(n * x)
    return s

for m in (1, 5, 50):
    print(m, round(carre(1, m), 3))
```
```sortie
1 1.071
5 1.065
50 0.994
```
:::

:::point id=P2 type=nombre reponse="0.42"
Combien vaut le coefficient $b_3$ du signal carré ? Deux décimales.
:::

## Ce que l'on garde, ce que l'on jette {#S4}

:::propriete id=prop-parseval titre="Égalité de Parseval"
Si $(e_n)$ est une base hilbertienne, alors pour tout $f$ : $f = \sum_n \langle f, e_n\rangle\, e_n$, et $\lVert f\rVert^2 = \sum_n \langle f, e_n\rangle^2$.
:::

:::demonstration de=prop-parseval
Notons $c_n = \langle f, e_n\rangle$ et $s_N = \sum_{n \leq N} c_n e_n$. L'inégalité de Bessel dit que $\sum c_n^2$ est finie. Pour $M < N$, Pythagore donne $\lVert s_N - s_M\rVert^2 = \sum_{M < n \leq N} c_n^2$, qui est aussi petit que l'on veut quand $M$ est grand. La suite $(s_N)$ est donc de Cauchy. **L'espace est complet** : elle a une limite $g$. Pour chaque $n$, $\langle f - g, e_n\rangle = c_n - c_n = 0$. **La famille est une base** : $f - g$ est nul, donc $f = g$. Enfin $\lVert s_N\rVert^2 = \sum_{n \leq N} c_n^2$, et l'on passe à la limite.
:::

:::exemple titre="Une somme d'Euler"
Appliquer Parseval à $f(x) = x$.

--- solution ---

À gauche : $\frac{1}{\pi}\int_{-\pi}^{\pi} x^2\, dx = \frac{2\pi^2}{3}$. À droite : $\sum \frac{4}{n^2}$. Donc $\sum_{n \geq 1} \frac{1}{n^2} = \frac{\pi^2}{6}$, environ 1,645.
:::

:::methode titre="Compresser une fonction"
1. Calcule les coefficients dans une base orthonormée.
2. Range-les par taille.
3. Garde les plus grands, jusqu'à la part d'énergie voulue.
4. Reconstruis. Le carré de l'erreur est la somme des carrés jetés.
:::

:::point id=P3 type=nombre reponse="81" unite="%"
Le signal carré a une énergie de 2, et le carré de son premier coefficient vaut 1,62. Quelle part de l'énergie ce coefficient porte-t-il ?
:::

## Comment la somme arrive {#S5}

:::propriete id=prop-vitesse titre="Plus c'est lisse, plus c'est rapide"
Si $f$ est périodique et $k$ fois dérivable, de dérivée $k$-ième continue, alors ses coefficients vérifient $|a_n| \leq \frac{C}{n^k}$ et $|b_n| \leq \frac{C}{n^k}$, pour une constante $C$.
:::

:::demonstration de=prop-vitesse
On intègre par parties sur une période. Les termes de bord se détruisent, car $f$ est périodique. Il reste $b_n(f) = \frac{1}{n}\, a_n(f')$ et $a_n(f) = -\frac{1}{n}\, b_n(f')$. On recommence $k$ fois. Les coefficients de la dérivée $k$-ième sont bornés, par Cauchy-Schwarz.
:::

:::attention
Trois convergences, trois réponses pour le signal carré. **En moyenne quadratique** : oui, par Parseval. **En un point** : oui, vers le signal hors du saut, et vers le milieu au saut. **Uniformément** : non. Près du saut, les sommes dépassent d'environ 9 % de sa hauteur, quel que soit le nombre de termes. C'est le phénomène de Gibbs, décrit dès 1848 par Henry Wilbraham.
:::

:::exemple titre="La chaleur efface les détails"
Une barre, refermée en anneau, a au départ la température $\sum \left(a_n\cos(nx) + b_n\sin(nx)\right)$. Que devient-elle ?

--- solution ---

L'équation de la chaleur $\partial_t u = \partial_x^2 u$ agit sur chaque onde séparément : dériver deux fois $\sin(nx)$ le multiplie par $-n^2$. Chaque coefficient est donc multiplié par $e^{-n^2 t}$. La fréquence 3 s'efface neuf fois plus vite, dans l'exposant, que la fréquence 1. Une équation difficile est devenue une liste d'équations faciles.
:::

:::point id=P4 type=nombre reponse="3"
Une fonction saute de 1 à 5 en un point. Vers quelle valeur sa série de Fourier tend-elle en ce point ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Pourquoi les séries de Fourier marchent-elles ? »"
On te demande l'idée, pas les formules.

--- solution ---

« Parce que les ondes de fréquences entières forment une base orthonormée de $L^2$. Orthonormée : chaque coefficient se calcule seul, par une intégrale. Base : il ne manque aucune direction, et l'on retrouve la fonction entière à la limite. La complétude de l'espace garantit que cette limite existe. L'égalité de Parseval tient ensuite les comptes d'énergie, et me dit ce que je perds quand je m'arrête à dix termes. Attention, cette convergence est en moyenne : près d'un saut, il reste un dépassement. »
:::

## Récapitulatif {#S7}

:::resume
- Ondes de fréquences entières : une base orthonormée.
- Coefficient : multiplier par l'onde, intégrer.
- Parseval : l'énergie est la somme des carrés.
- Compresser : garder les plus grands.
- Saut : $\frac{1}{n}$. Angle : $\frac{1}{n^2}$.
- Au saut : le milieu, avec un dépassement à côté.
:::

:::references
- [mit-18-102-notes] couvre : les bases orthonormées et la série de Fourier d'une fonction de $L^2$ (séance 15), le théorème de Fejér (séance 16).
- [mit-18-103] couvre : le lien entre l'égalité de Parseval et l'intégrale de Lebesgue, dans le plan du cours.
- [onneweer-gibbs] couvre : l'histoire du dépassement, de Wilbraham à Gibbs.
- [wiki-carleson] couvre : la convergence presque partout, démontrée en 1966.
- [ams-compression-images] couvre : le format JPEG, ses blocs de 8 sur 8 et ses arrondis.
:::
