## Borner sans connaître {#S1}

:::presentation
On connaît rarement la loi exacte d'une perte, d'une panne ou d'un prix. Une moyenne, un écart-type, parfois une fonction génératrice : chacune de ces informations donne déjà une garantie. Ce chapitre construit ces garanties, puis démontre le théorème central limite.
:::

:::objectifs
- Borner une probabilité avec une moyenne, puis avec un écart-type.
- Comparer $E(f(X))$ et $f(E(X))$ quand $f$ est convexe ou concave.
- Distinguer les convergences en probabilité, en moyenne quadratique, presque sûre et en loi.
- Démontrer le théorème central limite avec les fonctions génératrices.
- Borner un événement très rare avec une exponentielle.
:::

## Markov {#S2}

:::propriete id=prop-markov titre="Inégalité de Markov"
Si $X \ge 0$ et $a > 0$, alors $P(X \ge a) \le \frac{E(X)}{a}$.
:::

:::demonstration de=prop-markov
Soit $Y$ la variable qui vaut $a$ quand $X \ge a$, et $0$ sinon. Comme $X \ge 0$, on a toujours $Y \le X$, donc $E(Y) \le E(X)$. Or $E(Y) = a\,P(X \ge a)$. On divise par $a$.
:::

L'égalité est possible : c'est le cas quand $X$ ne prend que les valeurs $0$ et $a$.

:::attention
La condition $X \ge 0$ est indispensable. Un rendement de moyenne nulle peut très bien monter de $5$ %.
:::

:::point id=P1 type=nombre reponse="0.1"
$X$ est positive, de moyenne $5$. Quelle est la plus grande valeur possible de $P(X \ge 50)$ ?
:::

## Avec l'écart-type {#S3}

:::propriete id=prop-tchebychev titre="Inégalité de Bienaymé-Tchebychev"
Si $X$ a pour espérance $\mu$ et pour écart-type $\sigma$, alors, pour tout $d > 0$,
$$P(|X - \mu| \ge d) \le \frac{\sigma^2}{d^2}.$$
Avec $d = k\sigma$, la borne vaut $\frac{1}{k^2}$.
:::

:::demonstration de=prop-tchebychev
$|X - \mu| \ge d$ équivaut à $(X - \mu)^2 \ge d^2$. La variable $(X - \mu)^2$ est positive, de moyenne $\sigma^2$. On applique l'inégalité de Markov avec le seuil $d^2$.
:::

:::exemple titre="Rester dans l'intervalle"
Moyenne $50$, écart-type $3$. Quelle garantie d'être à moins de $12$ de la moyenne ?

--- solution ---

1. À l'extérieur : au plus $\frac{9}{144} = 0{,}0625$.
2. À l'intérieur : au moins $0{,}9375$, quelle que soit la loi.
:::

:::point id=P2 type=nombre reponse="0.0625"
Quelle borne, valable pour toute loi, pour la probabilité d'être à $4$ écarts-types ou plus de la moyenne ?
:::

## La courbe et la moyenne {#S4}

:::propriete id=prop-jensen titre="Inégalité de Jensen"
Si $f$ est convexe, $E(f(X)) \ge f(E(X))$. Si $f$ est concave, l'inégalité change de sens. Si $f$ est affine, il y a égalité.
:::

:::demonstration de=prop-jensen
Preuve quand $f$ est dérivable. Posons $\mu = E(X)$. Une courbe convexe est au-dessus de ses tangentes : $f(X) \ge f(\mu) + f'(\mu)(X - \mu)$. On prend l'espérance des deux côtés. Comme $E(X - \mu) = 0$, il reste $E(f(X)) \ge f(\mu)$.
:::

Avec $f(x) = x^2$, l'écart $E(X^2) - E(X)^2$ est la variance. Pour un placement de rendement moyen $m$ et d'écart-type $s$, la croissance à long terme vaut environ $m - \frac{s^2}{2}$ : le logarithme est concave.

:::exemple titre="Une option"
Une action vaudra $80$ ou $140$ €, avec les mêmes chances. Un contrat paie ce qui dépasse $100$ €.

--- solution ---

1. Prix moyen : $110$ €. Appliquée à ce prix, la règle donnerait $10$ €.
2. Vraie moyenne des paiements : $\frac{0 + 40}{2} = 20$ €.
3. La fonction de paiement est convexe : $20 \ge 10$, comme prévu.
:::

:::point id=P3 type=nombre reponse="18"
$X$ vaut $0$ ou $6$, avec les mêmes chances. Que vaut $E(X^2)$ ?
:::

## Converger {#S5}

:::definition id=def-convergences titre="Quatre façons de converger"
- **Presque sûre** : avec probabilité $1$, la suite des valeurs $X_n$ tend vers $X$.
- **En moyenne quadratique** : $E((X_n - X)^2) \to 0$.
- **En probabilité** : $P(|X_n - X| > \varepsilon) \to 0$ pour tout $\varepsilon > 0$.
- **En loi** : $P(X_n \le x) \to P(X \le x)$ en tout $x$ où la limite est continue.
:::

:::propriete id=prop-hierarchie titre="Ce qui entraîne quoi"
Presque sûre ou en moyenne quadratique entraîne en probabilité. En probabilité entraîne en loi. Les réciproques sont fausses en général.
:::

:::demonstration de=prop-hierarchie
De la moyenne quadratique à la probabilité : par Markov, $P(|X_n - X| \ge \varepsilon) \le \frac{E((X_n - X)^2)}{\varepsilon^2}$, qui tend vers $0$. Les deux autres flèches sont admises. Contre-exemple pour les moyennes : $V_n = n^2$ avec probabilité $\frac{1}{n}$, et $0$ sinon. Contre-exemple pour la loi : $X$ normale centrée et $X_n = -X$.
:::

:::propriete id=prop-lgn titre="Loi des grands nombres"
Si $X_1, \dots, X_n$ sont indépendantes, de même espérance $\mu$ et de même variance $\sigma^2$, leur moyenne converge vers $\mu$ en moyenne quadratique, donc en probabilité.
:::

:::demonstration de=prop-lgn
La moyenne a pour espérance $\mu$ et pour variance $\frac{\sigma^2}{n}$. L'écart quadratique moyen est donc $\frac{\sigma^2}{n}$, qui tend vers $0$.
:::

:::point id=P4 type=nombre reponse="0.04"
On fait la moyenne de $400$ tirages indépendants, de variance $16$. Que vaut $E((\text{moyenne} - \mu)^2)$ ?
:::

## La cloche apparaît {#S6}

:::propriete id=prop-tcl titre="Théorème central limite"
Si $X_1, \dots, X_n$ sont indépendantes, de même loi, d'espérance $\mu$ et de variance finie $\sigma^2 > 0$, et si $S_n$ est leur somme, alors $Z_n = \frac{S_n - n\mu}{\sigma\sqrt{n}}$ converge en loi vers la loi normale centrée réduite.
:::

:::demonstration de=prop-tcl
Preuve quand la fonction génératrice existe autour de $0$. Soit $M$ celle de $\frac{X - \mu}{\sigma}$, une variable centrée réduite : $M(0) = 1$, $M'(0) = 0$ et $M''(0) = 1$. Posons $L = \ln M$. Alors $L(0) = 0$, $L'(0) = 0$, $L''(0) = 1$, donc $L(u) \approx \frac{u^2}{2}$ près de $0$.

La fonction génératrice de $Z_n$ est $M\left(\frac{t}{\sqrt{n}}\right)^n$. Son logarithme, $n\,L\left(\frac{t}{\sqrt{n}}\right)$, tend vers $n \times \frac{t^2}{2n} = \frac{t^2}{2}$. On reconnaît la loi normale centrée réduite. Quand les fonctions génératrices convergent, les lois convergent (admis).
:::

:::attention
Sans variance finie, le théorème ne s'applique pas. Une seule valeur géante peut alors dominer toute la somme.
:::

:::point id=P5 type=nombre reponse="2"
Somme de $64$ tirages indépendants, d'espérance $3$ et d'écart-type $2$ : on trouve $224$. À combien d'écarts-types est-ce de l'espérance ?
:::

## Très loin de la moyenne {#S7}

:::propriete id=prop-chernoff titre="Borne de Chernoff"
Pour tout $t > 0$, $P(X \ge a) \le e^{-ta} M(t)$, où $M$ est la fonction génératrice de $X$. On choisit le $t$ qui rend la borne la plus petite. Pour une loi normale centrée réduite et $a > 0$, on obtient $e^{-a^2/2}$.
:::

:::demonstration de=prop-chernoff
Comme $t > 0$, $X \ge a$ équivaut à $e^{tX} \ge e^{ta}$. La variable $e^{tX}$ est positive, de moyenne $M(t)$ : on applique Markov. Pour la loi normale, l'exposant est $-ta + \frac{t^2}{2}$. Sa dérivée, $-a + t$, s'annule en $t = a$, où il vaut $-\frac{a^2}{2}$.
:::

:::point id=P6 type=nombre reponse="12.5"
$X$ est normale centrée réduite. La meilleure borne de $P(X \ge 5)$ s'écrit $e^{-c}$. Que vaut $c$ ?
:::

## Comme un quant {#S8}

:::methode titre="Choisir sa borne"
1. Seulement une moyenne, variable positive : Markov.
2. Une moyenne et un écart-type : Bienaymé-Tchebychev.
3. La loi, ou sa fonction génératrice : Chernoff.
4. Une somme de beaucoup de tirages, de variance finie : théorème central limite, qui donne une approximation et non une garantie.
:::

Une simulation suit la même règle : son erreur diminue comme $\frac{1}{\sqrt{n}}$. Diviser l'erreur par $10$ demande $100$ fois plus de tirages.

## Récapitulatif {#S9}

:::resume
- Markov : moyenne sur seuil, variable positive.
- Bienaymé-Tchebychev : $\frac{1}{k^2}$ à $k$ écarts-types.
- Jensen : courbe convexe, $E(f(X)) \ge f(E(X))$.
- En probabilité entraîne en loi, pas l'inverse.
- Théorème central limite : variance finie exigée.
- Chernoff : Markov sur $e^{tX}$.
:::

:::references
- [mit-6-041] couvre : les inégalités, les convergences et le théorème central limite ; en anglais.
- [bertsekas-tsitsiklis] couvre : les théorèmes limites et leurs preuves ; en anglais.
:::
