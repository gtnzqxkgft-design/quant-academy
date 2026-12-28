## Un quai, deux navires {#S1}

:::presentation
Un port a un seul quai, et deux cargos arrivent chaque jour à une heure quelconque. L'un attendra-t-il l'autre ? Pour répondre, il faut regarder deux hasards en même temps. Ce chapitre les dessine dans un carré, où chaque question devient une région à mesurer.
:::

:::objectifs
- Lire la densité d'un couple comme une probabilité par unité d'aire.
- Traduire une phrase en région, et écrire les bornes.
- Obtenir une loi marginale en intégrant l'autre variable.
- Reconnaître l'indépendance avec deux contrôles.
- Expliquer pourquoi deux lois séparées ne donnent pas la loi du couple.
- Calculer avec le minimum, le maximum et la somme.
:::

Dans l'exemple du chapitre, les arrivées sont uniformes sur $24$ h, indépendantes, et chaque déchargement dure $6$ h. Un cargo attend si les deux arrivées sont à moins de $6$ h l'une de l'autre.

## Le hasard sur une feuille {#S2}

:::definition id=def-couple titre="Densité d'un couple"
Un **couple** $(X \,; Y)$ a pour densité $f$ si $f \geq 0$, si son intégrale double sur tout le plan vaut $1$, et si, pour toute région $A$,
$$P((X \,; Y) \in A) = \int\!\!\!\int_A f(x \,; y)\,\mathrm{d}x\,\mathrm{d}y.$$
:::

Quand la densité est constante sur un domaine, la probabilité est l'aire favorable divisée par l'aire du domaine.

:::methode titre="D'une phrase à un nombre"
1. Dessiner le domaine.
2. Tracer la frontière de la région, puis tester un point.
3. Densité constante : mesurer une aire, ou celle du complément.
4. Sinon : fixer $x$, écrire les bornes de $y$, intégrer.
:::

:::exemple titre="La bande du port"
Quelle est la probabilité qu'un cargo attende ?

--- solution ---

1. Hors de la bande $\lvert X - Y \rvert < 6$, il reste deux triangles de côté $24 - 6 = 18$.
2. Réunis, ils forment un carré : $\frac{18^2}{24^2} = \frac{9}{16}$.
3. La réponse est $1 - \frac{9}{16} = \frac{7}{16}$, soit $43{,}75$ %.
:::

:::exemple titre="Une densité qui n'est pas constante"
Densité $x + y$ sur le carré de côté $1$. Calculer $P(X + Y < 1)$.

--- solution ---

1. Pour $x$ fixé, $y$ va de $0$ à $1 - x$.
2. $\int_0^{1 - x}(x + y)\,\mathrm{d}y = x(1 - x) + \frac{(1 - x)^2}{2} = \frac{1 - x^2}{2}$.
3. $\int_0^1 \frac{1 - x^2}{2}\,\mathrm{d}x = \frac13$, moins que l'aire $\frac12$ : la densité est faible près de $(0 \,; 0)$.
:::

:::point id=P1 type=fraction reponse="1/4"
$X$ et $Y$ sont uniformes sur $[0 \,; 1]$ et indépendantes. Que vaut $P\left(Y < \frac{X}{2}\right)$ ?
:::

## Effacer une variable {#S3}

:::definition id=def-marginale titre="Loi marginale"
La densité de $X$ seule, dite **marginale**, est $f_X(x) = \int_{-\infty}^{+\infty} f(x \,; y)\,\mathrm{d}y$. De même, $f_Y(y) = \int_{-\infty}^{+\infty} f(x \,; y)\,\mathrm{d}x$.
:::

:::exemple titre="Un triangle"
Densité $2$ sur le triangle $0 < y < x < 1$. Trouver les deux marginales.

--- solution ---

1. Pour $x$ fixé, $y$ va de $0$ à $x$ : $f_X(x) = 2x$.
2. Pour $y$ fixé, $x$ va de $y$ à $1$ : $f_Y(y) = 2(1 - y)$.
3. Contrôle : les deux aires valent $1$.
:::

:::attention
Avec les bornes du carré, on trouverait $f_Y(y) = 2$, d'aire $2$. Quand le domaine n'est pas un rectangle, les bornes dépendent de l'autre variable.
:::

:::point id=P2 type=expression variables=x reponse="2*(1-x)"
$(X \,; Y)$ a pour densité $2$ sur le triangle $0 < x < y < 1$. Quelle est la densité de $X$ ? Tape une expression en $x$.
:::

## Se renseigner sur l'autre {#S4}

:::definition id=def-independance titre="Variables indépendantes"
$X$ et $Y$ sont **indépendantes** si $f(x \,; y) = f_X(x)\,f_Y(y)$ partout. Alors, pour tous intervalles $A$ et $B$, $P(X \in A \text{ et } Y \in B) = P(X \in A)\,P(Y \in B)$.
:::

:::propriete id=prop-critere titre="Deux contrôles"
Si la densité est strictement positive sur un domaine rectangulaire, nulle ailleurs, et si elle s'y écrit $g(x)\,h(y)$, alors $X$ et $Y$ sont indépendantes.
:::

:::demonstration de=prop-critere
Soit $G$ l'intégrale de $g$ et $H$ celle de $h$ sur les côtés du rectangle : on peut les prendre positives, et $GH = 1$. Alors $f_X(x) = g(x)H$ et $f_Y(y) = h(y)G$. Leur produit est $g(x)h(y) \times GH = f(x \,; y)$.
:::

:::attention
$8xy$ sur le triangle $0 < y < x < 1$ est un produit, mais le domaine n'est pas un rectangle. $X < \frac12$ et $Y > \frac12$ sont possibles séparément, jamais ensemble : les variables sont dépendantes.
:::

**Deux lois ne font pas un couple.** La densité $1$ sur le carré, et la densité $2$ sur les deux petits carrés de la diagonale, ont les mêmes marginales uniformes. Pourtant, $P\left(X > \frac12 \text{ et } Y > \frac12\right)$ vaut $\frac14$ dans un cas, et $\frac12$ dans l'autre.

:::finance sans_donnees="deux entreprises et des probabilités de faillite fictives"
Deux entreprises ont chacune $10$ % de risque de faillite. Le risque qu'elles tombent ensemble est entre $0$ et $10$ %, selon leur lien. Prendre $1$ % suppose qu'elles sont indépendantes : c'est une hypothèse, pas un calcul.
:::

:::point id=P3 type=nombre reponse="0.15" forme=probabilite
$X$ et $Y$ sont uniformes sur $[0 \,; 10]$ et indépendantes. Que vaut $P(X < 3 \text{ et } Y < 5)$ ?
:::

## Le premier, le dernier, le total {#S5}

:::propriete id=prop-extremes titre="Maximum et minimum"
Si $X_1, \dots, X_n$ sont indépendantes et de même répartition $F$, alors $P(\max \leq t) = F(t)^n$ et $P(\min > t) = (1 - F(t))^n$.
:::

:::demonstration de=prop-extremes
Le plus grand est sous $t$ quand **tous** sont sous $t$. Le plus petit dépasse $t$ quand **tous** dépassent $t$. L'indépendance permet de multiplier.
:::

:::exemple titre="Le premier et le dernier cargo"
Deux arrivées uniformes sur $24$ h. Quelles sont les heures moyennes du premier et du dernier ?

--- solution ---

1. En jours, $P(\max \leq t) = t^2$, donc $E(\max) = \int_0^1 (1 - t^2)\,\mathrm{d}t = \frac23$, soit $16$ h.
2. Le premier plus le dernier valent $X + Y$, de moyenne $24$ h : le premier arrive à $8$ h en moyenne.
:::

:::propriete id=prop-somme titre="Somme de deux uniformes"
Si $X$ et $Y$ sont uniformes sur $[0 \,; 1]$ et indépendantes, la densité de $X + Y$ vaut $s$ entre $0$ et $1$, et $2 - s$ entre $1$ et $2$.
:::

:::demonstration de=prop-somme
Pour $s \leq 1$, la région $x + y \leq s$ est un triangle d'aire $\frac{s^2}{2}$. Pour $1 \leq s \leq 2$, on enlève au carré un triangle de côté $2 - s$ : $1 - \frac{(2 - s)^2}{2}$. On dérive ces deux répartitions.
:::

:::propriete id=prop-esperance-somme titre="Moyenne d'une somme"
Si $X$ et $Y$ ont une moyenne, alors $E(X + Y) = E(X) + E(Y)$, qu'elles soient indépendantes ou non.
:::

:::demonstration de=prop-esperance-somme
On admet que $E(g(X \,; Y))$ est l'intégrale double de $g(x \,; y)\,f(x \,; y)$. L'intégrale double de $(x + y)f(x \,; y)$ se coupe en deux. En intégrant d'abord en $y$, la première donne $\int x f_X(x)\,\mathrm{d}x = E(X)$. En intégrant d'abord en $x$, la seconde donne $E(Y)$.
:::

:::point id=P4 type=nombre reponse="0.02" forme=probabilite
$X$ et $Y$ sont uniformes sur $[0 \,; 1]$ et indépendantes. Que vaut $P(X + Y > 1{,}8)$ ?
:::

:::point id=P5 type=fraction reponse="3/4"
On tire trois nombres uniformes sur $[0 \,; 1]$, indépendants. Quelle est la moyenne du plus grand ?
:::

## Comme un quant {#S6}

1. **Le port, avec $12$ h de déchargement** : les coins ont pour côté $12$, donc $1 - \frac14 = 75$ %. Le seuil d'un jour sur deux est franchi vers $7$ h.
2. **Deux guichets**, $2$ et $3$ services par heure : le premier fini arrive au bout de $12$ min en moyenne, et c'est le guichet lent deux fois sur cinq.
3. **Le plus petit sous la moitié du plus grand** : deux triangles d'aire $\frac14$, donc $\frac12$.
4. **$x^2 + bx + c = 0$ avec $b$ et $c$ au hasard** : la région $c \leq \frac{b^2}{4}$ a pour aire $\frac{1}{12}$.
5. **La tige cassée en deux points** : chaque morceau doit rester sous $\frac12$ ; deux triangles d'aire $\frac18$, donc $\frac14$.
6. **Les records** : le cargo $k$ bat tous les précédents avec la probabilité $\frac1k$. Pour dix cargos, $1 + \frac12 + \dots + \frac{1}{10} \approx 2{,}93$ records.

:::resume
- Un couple est un point ; une question est une région.
- Densité constante : aire sur aire. Sinon : intégrale double.
- Marginale : intégrer la variable à effacer, avec les bonnes bornes.
- Indépendance : domaine rectangulaire **et** densité produit.
- Deux marginales ne donnent pas le couple.
- Maximum : tous sous $t$. Minimum : tous au-dessus.
- $E(X + Y) = E(X) + E(Y)$, toujours.
:::

:::references
- [mit-6-041] couvre : lois jointes, marginales et indépendance ; en anglais.
- [bertsekas-tsitsiklis] couvre : les mêmes chapitres, avec des exercices corrigés ; en anglais.
- [mit-18-05] couvre : lois jointes et indépendance ; en anglais.
:::
