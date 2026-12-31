## Un polynôme sans fin {#S1}

:::presentation
Un polynôme se calcule avec des additions et des multiplications. Certaines fonctions, comme l'exponentielle, s'écrivent comme un polynôme qui ne s'arrête pas : une série entière. Cette écriture n'est valable que sur un certain domaine. Ce chapitre apprend à trouver ce domaine, puis à dériver la somme en justifiant chaque étape.
:::

:::objectifs
- Dire si une série de nombres converge, avec une comparaison.
- Calculer un rayon de convergence.
- Majorer un reste pour tous les points d'un segment à la fois.
- Dériver terme à terme, et dire pourquoi c'est permis.
:::

## Additionner sans fin {#S2}

:::definition id=def-serie titre="Série convergente"
On note $S_N = u_0 + u_1 + \dots + u_N$ : c'est une somme partielle. La série $\sum u_n$ **converge** si $S_N$ a une limite finie $S$, appelée somme de la série. Sinon, elle **diverge**.
:::

:::propriete id=prop-geo titre="Série géométrique"
Si $|q| < 1$, alors $\sum_{n \geq 0} q^n = \frac{1}{1 - q}$. Si $|q| \geq 1$, la série diverge.
:::

:::demonstration de=prop-geo
On développe $(1 - q)(1 + q + \dots + q^N)$. Les termes s'annulent deux à deux, sauf le premier et le dernier : il reste $1 - q^{N+1}$. Pour $q \neq 1$, on a donc $S_N = \frac{1 - q^{N+1}}{1 - q}$. Si $|q| < 1$, $q^{N+1}$ tend vers 0, d'où la limite. Si $|q| \geq 1$, alors $|q^n| \geq 1$ : les termes ne tendent pas vers 0, et la propriété suivante donne la divergence.
:::

:::propriete id=prop-terme titre="Condition nécessaire"
Si $\sum u_n$ converge, alors $u_n$ tend vers 0. La réciproque est fausse : $\sum \frac{1}{n}$ diverge.
:::

:::demonstration de=prop-terme
Pour $n \geq 1$, $u_n = S_n - S_{n-1}$. Les deux sommes ont la même limite $S$, donc $u_n$ tend vers $S - S = 0$.

Pour la réciproque, notons $H_N = 1 + \frac{1}{2} + \dots + \frac{1}{N}$. La différence $H_{2N} - H_N$ contient $N$ termes, tous au moins égaux à $\frac{1}{2N}$. Elle vaut donc au moins $\frac{1}{2}$. Si $H_N$ avait une limite finie, cette différence tendrait vers 0 : c'est impossible.
:::

:::propriete id=prop-comp titre="Comparaison"
Si $0 \leq u_n \leq v_n$ pour tout $n$, et si $\sum v_n$ converge, alors $\sum u_n$ converge, et sa somme est au plus celle de $\sum v_n$.
:::

:::demonstration de=prop-comp
Comme $u_n \geq 0$, les sommes partielles de $\sum u_n$ sont croissantes. Comme $u_n \leq v_n$ et $v_n \geq 0$, elles sont majorées par la somme de $\sum v_n$. Une suite croissante et majorée converge, et sa limite ne dépasse pas ce majorant.
:::

**À quoi sert $u_n \geq 0$ ?** Prends $u_n = -1$ et $v_n = \frac{1}{2^n}$. On a bien $u_n \leq v_n$, mais $\sum u_n$ diverge.

**Un cas utile.** Pour $n \geq 2$, $\frac{1}{n^2} \leq \frac{1}{n(n-1)} = \frac{1}{n-1} - \frac{1}{n}$. La somme de ces différences, de 2 à $N$, vaut $1 - \frac{1}{N}$. Donc $\sum \frac{1}{n^2}$ converge, et sa somme est au plus 2.

:::propriete id=prop-abs titre="Convergence absolue"
Si $\sum |u_n|$ converge, alors $\sum u_n$ converge.
:::

:::demonstration de=prop-abs
Pour $p < m$, l'inégalité triangulaire donne $|S_m - S_p| \leq |u_{p+1}| + \dots + |u_m|$. Le membre de droite est la différence de deux sommes partielles de $\sum |u_n|$. Cette série converge, donc ses sommes partielles forment une suite de Cauchy : la différence passe sous $\varepsilon$ dès que $p$ est assez grand. La suite $S_N$ est donc de Cauchy, et toute suite de Cauchy de réels converge.
:::

La réciproque est fausse : $1 - \frac{1}{2} + \frac{1}{3} - \dots$ converge (résultat admis ici), mais la série des valeurs absolues est $\sum \frac{1}{n}$.

:::point id=P1 type=nombre reponse="1.25"
Que vaut la somme $1 + 0{,}2 + 0{,}04 + 0{,}008 + \dots$ ?
:::

## Jusqu'où aller ? {#S3}

:::definition id=def-rayon titre="Série entière et rayon"
Une série entière s'écrit $\sum a_n x^n$. Son **rayon de convergence** $R$ est la borne supérieure des $\rho \geq 0$ pour lesquels la suite $(a_n \rho^n)$ est bornée. On écrit $R = +\infty$ si cet ensemble n'est pas majoré.
:::

**Sur un cas.** Pour $\sum \frac{x^n}{3^n}$, la suite $\left(\frac{\rho}{3}\right)^n$ est bornée si $\rho \leq 3$, et ne l'est pas si $\rho > 3$. Donc $R = 3$.

:::propriete id=prop-rayon titre="Dedans et dehors"
Si $|x| < R$, la série $\sum a_n x^n$ converge absolument. Si $|x| > R$, elle diverge.
:::

:::demonstration de=prop-rayon
**Dedans.** Comme $|x| < R$, la définition de la borne supérieure donne un $\rho > |x|$ et un $M$ tels que $|a_n \rho^n| \leq M$ pour tout $n$. Posons $q = \frac{|x|}{\rho}$, donc $0 \leq q < 1$. Alors $|a_n x^n| = |a_n \rho^n| \, q^n \leq M q^n$. La série $\sum M q^n$ converge, donc $\sum |a_n x^n|$ aussi, par comparaison.

**Dehors.** Si $|x| > R$, la suite $(a_n |x|^n)$ n'est pas bornée, par définition de $R$. Donc $a_n x^n$ ne tend pas vers 0, et la série diverge.
:::

:::propriete id=prop-quotient titre="Règle du quotient"
On suppose $a_n \neq 0$ à partir d'un certain rang, et que $\left|\frac{a_{n+1}}{a_n}\right|$ tend vers $L$. Si $L > 0$ est fini, $R = \frac{1}{L}$. Si $L = 0$, $R = +\infty$. Si $L = +\infty$, $R = 0$.
:::

:::demonstration de=prop-quotient
Prenons $x \neq 0$ et $u_n = |a_n x^n|$. Le quotient $\frac{u_{n+1}}{u_n}$ tend vers $L|x|$.

**Si $L|x| < 1$**, choisissons $q$ avec $L|x| < q < 1$. À partir d'un rang $N$, $u_{n+1} \leq q\,u_n$, donc $u_n \leq u_N q^{n-N}$. La comparaison avec une série géométrique donne la convergence.

**Si $L|x| > 1$**, à partir d'un rang $N$ on a $u_{n+1} \geq u_n > 0$. Alors $u_n \geq u_N > 0$ : les termes ne tendent pas vers 0, et la série diverge.

La série converge donc pour $|x| < \frac{1}{L}$ et diverge pour $|x| > \frac{1}{L}$. D'après la propriété précédente, $R = \frac{1}{L}$. Si $L = 0$, le premier cas vaut pour tout $x$. Si $L = +\infty$, le second vaut pour tout $x \neq 0$.
:::

**À quoi sert $a_n \neq 0$ ?** Dans $\sum 4^n x^{2n}$, un coefficient sur deux est nul, et le quotient n'existe pas. On pose $y = x^2$ : la série converge si $4x^2 < 1$, donc $R = \frac{1}{2}$.

:::attention
En $x = R$ et en $x = -R$, le rayon ne dit rien. $\sum x^n$, $\sum \frac{x^n}{n}$ et $\sum \frac{x^n}{n^2}$ ont toutes pour rayon 1. En $x = 1$, les deux premières divergent et la troisième converge.
:::

:::point id=P2 type=nombre reponse="50"
Quel est le rayon de convergence de $\sum n \times 0{,}02^n x^n$ ?
:::

## Tous les points à la fois {#S4}

Dire que $\sum f_n$ converge uniformément sur $I$, c'est dire que ses sommes partielles convergent uniformément sur $I$.

:::propriete id=prop-weierstrass titre="Critère de Weierstrass"
On suppose que $|f_n(x)| \leq M_n$ pour tout $n$ et tout $x$ de $I$, et que la série de nombres $\sum M_n$ converge. Alors $\sum f_n$ converge uniformément sur $I$. Si de plus chaque $f_n$ est continue, la somme est continue sur $I$.
:::

:::demonstration de=prop-weierstrass
Pour chaque $x$, la comparaison montre que $\sum |f_n(x)|$ converge, donc $\sum f_n(x)$ aussi. Notons $S(x)$ sa somme, et $S_m(x)$ la somme partielle jusqu'au rang $m$. Par l'inégalité triangulaire, puis passage à la limite,

$$|S(x) - S_m(x)| \leq \sum_{n > m} M_n.$$

Le membre de droite est le reste d'une série convergente : il tend vers 0. Soit $\varepsilon > 0$. Il existe un rang $N$ à partir duquel ce reste est inférieur à $\varepsilon$. Ce rang ne dépend pas de $x$ : la convergence est uniforme.

Si les $f_n$ sont continues, chaque $S_m$ l'est, comme somme finie. Une limite uniforme de fonctions continues est continue.
:::

**À quoi servent les hypothèses ?**

- **$M_n$ sans $x$.** Sur $[0 ; 1[$, le reste de $\sum x^n$ après le rang $m$ vaut $\frac{x^{m+1}}{1 - x}$. Il grandit sans limite quand $x$ tend vers 1. La convergence n'est pas uniforme, alors que la série converge en chaque point.
- **$\sum M_n$ convergente.** Les fonctions constantes $f_n = \frac{1}{n}$ sont majorées par $M_n = \frac{1}{n}$, et leur série diverge.

:::propriete id=prop-segment titre="Séries entières sur un segment"
Si $0 < \rho < R$, la série $\sum a_n x^n$ converge uniformément sur $[-\rho ; \rho]$. Sa somme est continue sur $]-R ; R[$.
:::

:::demonstration de=prop-segment
Sur $[-\rho ; \rho]$, $|a_n x^n| \leq |a_n| \rho^n = M_n$. Comme $\rho < R$, la série converge absolument au point $\rho$ : $\sum M_n$ converge. Le critère de Weierstrass s'applique, et la somme est continue sur $[-\rho ; \rho]$.

Soit maintenant $x$ dans $]-R ; R[$. On choisit $\rho$ avec $|x| < \rho < R$. Le point $x$ est à l'intérieur de $[-\rho ; \rho]$, où la somme est continue. Elle est donc continue en $x$.
:::

:::point id=P3 type=nombre reponse="0.25"
Sur $[-0{,}5 ; 0{,}5]$, on remplace $\sum x^n$ par $1 + x + x^2$. Quel majorant du reste obtient-on en additionnant les $0{,}5^n$ oubliés ?
:::

## Dériver chaque terme {#S5}

:::propriete id=prop-rayon-derive titre="Même rayon"
Les séries $\sum a_n x^n$ et $\sum_{n \geq 1} n a_n x^{n-1}$ ont le même rayon de convergence.
:::

:::demonstration de=prop-rayon-derive
Notons $R$ le rayon de la première, $R'$ celui de la seconde.

**$R' \geq R$.** Soit $0 < |x| < R$. On prend $\rho > |x|$ et $M$ tels que $|a_n \rho^n| \leq M$, et l'on pose $q = \frac{|x|}{\rho} < 1$. Alors $|n a_n x^{n-1}| = \frac{n |a_n \rho^n| q^n}{|x|} \leq \frac{M}{|x|} \, n q^n$. La série $\sum n x^n$ a pour rayon 1, par la règle du quotient : elle converge en $q$. Par comparaison, la série dérivée converge en $x$. C'est vrai pour tout $x$ non nul de $]-R ; R[$, donc $R' \geq R$.

**$R \geq R'$.** Pour $n \geq 1$, $|a_n x^n| \leq |x| \times |n a_n x^{n-1}|$. Si la série dérivée converge absolument en $x$, la première aussi, par comparaison.
:::

:::propriete id=prop-derive titre="Dérivation terme à terme"
Soit $S(x) = \sum a_n x^n$, de rayon $R > 0$. Alors $S$ est dérivable sur $]-R ; R[$, et $S'(x) = \sum_{n \geq 1} n a_n x^{n-1}$.
:::

:::demonstration de=prop-derive
Notons $g(x) = \sum_{n \geq 1} n a_n x^{n-1}$. Soit $x$ dans $]-R ; R[$, et $\rho$ avec $|x| < \rho < R$.

1. La série dérivée a pour rayon $R$. Elle converge donc uniformément sur $[-\rho ; \rho]$.
2. Sa somme $g$ est continue sur ce segment, donc intégrable.
3. La convergence uniforme permet d'échanger la somme et l'intégrale : $\int_0^x g(t)\,\mathrm{d}t = \sum_{n \geq 1} \int_0^x n a_n t^{n-1}\,\mathrm{d}t = \sum_{n \geq 1} a_n x^n = S(x) - a_0$.
4. Comme $g$ est continue, le théorème fondamental dit que $x \mapsto \int_0^x g(t)\,\mathrm{d}t$ est dérivable, de dérivée $g$. Donc $S'(x) = g(x)$.
:::

**Sur un cas.** $\sum x^n = \frac{1}{1-x}$ donne $\sum_{n \geq 1} n x^{n-1} = \frac{1}{(1-x)^2}$ sur $]-1 ; 1[$. En intégrant $\sum x^n$ de 0 à $x$, on obtient $-\ln(1 - x) = x + \frac{x^2}{2} + \frac{x^3}{3} + \dots$

:::attention
Ce théorème parle des séries entières. $\sum \frac{\sin(n^2 x)}{n^2}$ converge uniformément sur $\mathbb{R}$, car ses termes sont majorés par $\frac{1}{n^2}$. La série des dérivées est $\sum \cos(n^2 x)$ : en 0, tous ses termes valent 1, et elle diverge.
:::

:::attention
Au bord, la dérivation peut échouer. $\sum \frac{x^n}{n^2}$ converge en $x = 1$, mais sa série dérivée y devient $\sum \frac{1}{n}$, qui diverge.
:::

:::point id=P4 type=nombre reponse="4"
Que vaut $1 + 2x + 3x^2 + 4x^3 + \dots$ pour $x = 0{,}5$ ?
:::

## Comme en entretien {#S6}

:::methode titre="Répondre sur une série entière"
1. Écris le quotient de deux coefficients voisins, ou pose $y = x^2$ si un terme sur deux manque.
2. Donne le rayon, et dis que les bords s'étudient à part.
3. Avant de dériver, vérifie que le point est à l'intérieur du rayon.
4. Si tu t'arrêtes à un rang, donne un majorant du reste.
:::

:::exemple titre="Calculer ln 2 avec une erreur connue"
On utilise $-\ln(1-x) = x + \frac{x^2}{2} + \frac{x^3}{3} + \dots$ On garde quatre termes. Que peut-on garantir ?

--- solution ---

1. **Le point** : $\ln 2 = -\ln \frac{1}{2}$, donc $x = 0{,}5$. Il est dans le rayon, qui vaut 1.
2. **La somme** : $0{,}5 + 0{,}125 + 0{,}041667 + 0{,}015625 \approx 0{,}6823$.
3. **Le reste** : à partir du rang 5, chaque terme est au plus $\frac{0{,}5^n}{5}$. Le total oublié est au plus $\frac{1}{5} \times \frac{0{,}5^5}{0{,}5} = 0{,}0125$.
4. **La conclusion** : tous les termes oubliés sont positifs, donc $\ln 2$ est entre 0,682 et 0,695.
:::

**Ton tour.** Refais ce calcul avec six termes. De combien le majorant du reste diminue-t-il ?

## Récapitulatif {#S7}

:::resume
- Série convergente : ses sommes partielles ont une limite finie.
- Des termes qui tendent vers 0 ne suffisent pas.
- Dans le rayon, convergence. Au-delà, divergence. Au bord, on étudie.
- Quotient de limite $L > 0$ : rayon $\frac{1}{L}$.
- Weierstrass : un majorant sans $x$, de série convergente.
- Dérivation terme à terme : à l'intérieur du rayon.
:::

:::references
- [mit-18-100a] couvre : les suites, la continuité, la dérivation, l'intégrale de Riemann et les suites de fonctions ; en anglais.
- [exo7-analyse] couvre : les suites, les fonctions continues, la dérivée, les intégrales et les développements limités ; en français.
:::
