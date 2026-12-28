## Préparer la moyenne ? {#S1}

:::presentation
Un atelier prépare chaque soir une quantité de glace sans connaître la demande du lendemain. Préparer la demande moyenne semble naturel, et c'est une erreur. Ce chapitre donne les outils pour décider : la moyenne et l'étalement d'une densité, la moyenne d'un calcul, et celle d'un gain que quelque chose vient couper.
:::

:::objectifs
- Calculer l'espérance d'une densité, et la voir comme un point d'équilibre.
- Calculer $E(g(X))$ sans remplacer $X$ par sa moyenne.
- Calculer une variance et un écart-type, dans la bonne unité.
- Utiliser $E(aX + b)$ et $V(aX + b)$.
- Calculer la moyenne d'un gain coupé, et choisir une quantité.
- Reconnaître une moyenne ou une variance qui n'existe pas.
:::

Dans l'exemple du chapitre, un kilo coûte $1$ €, se vend $5$ €, et l'invendu est perdu. Manquer un client coûte $4$ € ; jeter un kilo coûte $1$ €. Les deux erreurs ne se valent pas : c'est pour cela que la moyenne ne suffit pas à décider.

## Le point d'équilibre d'une courbe {#S2}

:::definition id=def-esperance titre="Espérance"
Soit $X$ une variable de densité $f$. Son **espérance** est
$$E(X) = \int_{-\infty}^{+\infty} x\,f(x)\,\mathrm{d}x,$$
quand $\int_{-\infty}^{+\infty} \lvert x \rvert f(x)\,\mathrm{d}x$ est finie. Sinon, $X$ n'a pas d'espérance.
:::

C'est la somme « valeur fois probabilité » du cours discret, avec des tranches de largeur $\mathrm{d}x$ et de probabilité $f(x)\,\mathrm{d}x$.

:::exemple titre="Une demande décroissante"
$f(x) = \frac{200 - x}{20\,000}$ entre $0$ et $200$. Calculer $E(D)$.

--- solution ---

1. $\int_0^{200} \frac{200x - x^2}{20\,000}\,\mathrm{d}x = \frac{1}{20\,000}\left[100x^2 - \frac{x^3}{3}\right]_0^{200}$.
2. $\frac{1}{20\,000}\left(4\,000\,000 - \frac{8\,000\,000}{3}\right) = \frac{200}{3} \approx 66{,}7$ kg.
3. La médiane vaut $58{,}6$ kg, et la valeur la plus probable est $0$ : trois centres différents.
:::

:::attention
Une moyenne peut ne pas exister. Si $f(x) = \frac{1}{x^2}$ pour $x \geq 1$, alors $\int_1^M x f(x)\,\mathrm{d}x = \ln M$ grandit sans fin. La médiane, elle, vaut $2$.
:::

:::point id=P1 type=fraction reponse="4/3"
$X$ a pour densité $\frac{x}{2}$ sur $[0 \,; 2]$, et $0$ ailleurs. Que vaut $E(X)$ ?
:::

## La moyenne d'un calcul n'est pas le calcul de la moyenne {#S3}

:::propriete id=prop-transfert titre="Espérance d'une fonction (admis)"
Si $X$ a pour densité $f$ et si l'intégrale a un sens, alors $E(g(X)) = \int_{-\infty}^{+\infty} g(x)\,f(x)\,\mathrm{d}x$. En particulier, $E(X^k)$ est le **moment d'ordre** $k$ de $X$.
:::

L'idée : quand $X$ tombe dans une tranche autour de $x$, ce qui arrive avec la probabilité $f(x)\,\mathrm{d}x$, la quantité $g(X)$ vaut à peu près $g(x)$. On pèse donc $g(x)$ par $f(x)\,\mathrm{d}x$.

:::exemple titre="Le camion"
$100$ km à une vitesse uniforme entre $50$ et $100$ km/h. Quelle est la durée moyenne ?

--- solution ---

1. Durée en minutes : $g(v) = \frac{6\,000}{v}$. Densité : $\frac{1}{50}$.
2. $\int_{50}^{100} \frac{6\,000}{v} \times \frac{1}{50}\,\mathrm{d}v = 120\ln 2 \approx 83{,}2$ min.
3. À la vitesse moyenne, on trouverait $80$ min : trop peu.
:::

:::attention
$E(g(X)) = g(E(X))$ est vrai quand $g$ est affine, et faux en général. $E(U^2) = \frac13$, mais $E(U)^2 = \frac14$.
:::

:::point id=P2 type=nombre reponse="2"
$U$ est uniforme sur $[0 \,; 1]$. Que vaut $E(6U^2)$ ?
:::

## Mesurer l'étalement {#S4}

:::definition id=def-variance titre="Variance, écart-type"
Si $E(X^2)$ est finie, la **variance** de $X$ est $V(X) = E\left((X - E(X))^2\right)$, et son **écart-type** est $\sigma = \sqrt{V(X)}$. En développant le carré : $V(X) = E(X^2) - E(X)^2$.
:::

:::exemple titre="L'étalement de random()"
Calculer la variance et l'écart-type de $U$, uniforme sur $[0 \,; 1]$.

--- solution ---

1. $E(U^2) = \int_0^1 u^2\,\mathrm{d}u = \frac13$.
2. $V(U) = \frac13 - \frac14 = \frac{1}{12}$, donc $\sigma \approx 0{,}289$.
:::

:::propriete id=prop-affine titre="Étirer et décaler"
$E(aX + b) = aE(X) + b$ et $V(aX + b) = a^2V(X)$. Donc $\sigma_{aX + b} = \lvert a \rvert\,\sigma_X$.
:::

:::demonstration de=prop-affine
$\int (ax + b)f(x)\,\mathrm{d}x = a\int xf(x)\,\mathrm{d}x + b\int f(x)\,\mathrm{d}x = aE(X) + b$, car l'aire totale vaut $1$. Ensuite, $aX + b - E(aX + b) = a(X - E(X))$ : on met au carré et on prend la moyenne.
:::

:::propriete id=prop-uniforme titre="Variable uniforme"
Si $X$ est uniforme sur $[a \,; b]$, alors $E(X) = \frac{a + b}{2}$ et $V(X) = \frac{(b - a)^2}{12}$.
:::

:::demonstration de=prop-uniforme
$X = a + (b - a)U$ est uniforme sur $[a \,; b]$. On applique la propriété précédente avec $E(U) = \frac12$ et $V(U) = \frac{1}{12}$.
:::

**Centrer et réduire**, c'est passer de $X$ à $\frac{X - E(X)}{\sigma}$, de moyenne $0$ et d'écart-type $1$. La forme de la densité ne change pas : un rectangle reste un rectangle.

:::attention
Une variable peut avoir une moyenne sans avoir de variance : $\frac{2}{x^3}$ sur $[1 \,; +\infty[$ a pour moyenne $2$, mais $\int_1^M \frac2x\,\mathrm{d}x = 2\ln M$ grandit sans fin.
:::

:::point id=P3 type=nombre reponse="20"
$V(X) = 5$. Que vaut $V(3 - 2X)$ ?
:::

## Quand quelque chose coupe le gain {#S5}

:::propriete id=prop-coupee titre="Additionner les chances de dépasser"
Soit $D \geq 0$ une variable de densité $f$, et $q \geq 0$. Alors
$$E(\min(D \,; q)) = \int_0^q P(D > t)\,\mathrm{d}t \qquad\text{et}\qquad E(D) = \int_0^{+\infty} P(D > t)\,\mathrm{d}t.$$
:::

:::demonstration de=prop-coupee
$\min(x \,; q)$ est la longueur des $t$ entre $0$ et $q$ qui sont inférieurs à $x$. Donc $E(\min(D \,; q))$ est l'intégrale double de $f(x)$ sur le domaine $0 \leq t \leq q$, $x > t$. On change l'ordre : pour $t$ fixé, l'intégrale en $x$, de $t$ à $+\infty$, vaut $P(D > t)$. La seconde formule s'obtient de la même façon, sans la borne $q$.
:::

:::exemple titre="Combien vend-on ?"
Demande uniforme entre $0$ et $200$ kg, $100$ kg préparés. Quelle est la vente moyenne ?

--- solution ---

1. En coupant : $\int_0^{100} \frac{x}{200}\,\mathrm{d}x + 100 \times \frac12 = 25 + 50 = 75$ kg.
2. Avec les kilos numérotés : $\int_0^{100}\left(1 - \frac{t}{200}\right)\mathrm{d}t = 100 - 25 = 75$ kg.
:::

:::propriete id=prop-quantite titre="La règle du dernier kilo"
Un produit coûte $c$, se vend $p > c$, et l'invendu est perdu. Si la demande $D \geq 0$ a une densité et si sa répartition monte sans palier, le gain moyen est le plus grand quand $P(D > q) = \frac{c}{p}$.
:::

:::demonstration de=prop-quantite
Le gain moyen est $G(q) = p\int_0^q P(D > t)\,\mathrm{d}t - cq$. Sa dérivée est $p\,P(D > q) - c$. Elle est positive tant que $P(D > q) > \frac{c}{p}$, puis négative, car $P(D > q)$ diminue quand $q$ augmente.
:::

Dans l'atelier : $P(D > q) = \frac15$, donc $q = 160$ kg. Le gain moyen est $4 \times 160 - 0{,}0125 \times 160^2 = 320$ €, contre $275$ € pour $100$ kg.

:::finance sans_donnees="contrat et prix fictifs, pour montrer le calcul"
Un contrat qui verse $\max(S - K \,; 0)$ quand le prix final est $S$ s'appelle une option d'achat, de prix d'exercice $K$. Avec $S$ uniforme entre $90$ et $110$ € et $K = 100$ €, il verse $2{,}5$ € en moyenne, alors que $S$ vaut $100$ € en moyenne. Plus le prix est étalé, plus ce contrat verse.
:::

:::point id=P4 type=nombre reponse="42"
La demande est uniforme entre $0$ et $100$ kg. On prépare $60$ kg. Combien en vend-on en moyenne, en kg ?
:::

## Comme un quant {#S6}

1. **Le coût passe à $2$ €** : $P(D > q) = \frac25$, donc $120$ kg, pour $5 \times 84 - 2 \times 120 = 180$ € en moyenne.
2. **La tige coupée** : petit morceau, $\frac14$ en moyenne ; quotient petit sur grand, $2\ln 2 - 1 \approx 0{,}386$, pas $\frac13$.
3. **Toucher ce qui dépasse $100$ €** : $5$ € si le prix est uniforme entre $80$ et $120$ €, $10$ € entre $60$ et $140$ €. Même moyenne, double étalement, double valeur.
4. **Garder ou relancer** : un nouveau tirage vaut $\frac12$, donc on garde au-dessus de $\frac12$, pour $\frac58$ en moyenne. Avec deux refus, on garde d'abord au-dessus de $\frac58$, pour $0{,}695$.
5. **Le meilleur résumé** : $E\left((X - c)^2\right) = E(X^2) - 2cE(X) + c^2$ est minimal en $c = E(X)$, et vaut alors $V(X)$. Pour $E(\lvert X - c \rvert)$, c'est la médiane.

:::resume
- $E(X) = \int x f(x)\,\mathrm{d}x$ : le point d'équilibre.
- $E(g(X)) = \int g(x) f(x)\,\mathrm{d}x$. Calculer d'abord, moyenner ensuite.
- $V(X) = E(X^2) - E(X)^2$ ; $V(aX + b) = a^2V(X)$.
- Uniforme sur $[a \,; b]$ : $\frac{a + b}{2}$ et $\frac{(b - a)^2}{12}$.
- Vente moyenne : l'aire sous $P(D > t)$ jusqu'à $q$.
- Quantité : $P(D > q) = \frac{\text{coût}}{\text{prix}}$.
- Une moyenne ou une variance peut ne pas exister.
:::

:::references
- [mit-6-041] couvre : espérance et variance des variables continues ; en anglais.
- [bertsekas-tsitsiklis] couvre : les mêmes chapitres, avec des exercices corrigés ; en anglais.
- [mit-18-05] couvre : espérance, variance et écart-type des lois continues ; en anglais.
:::
