## Une somme qui dépend de x {#S1}

:::presentation
Un écho renvoie à chaque tour une part $x$ du son. Pour $x = 0{,}9$, le volume total est fini ; pour $x = 1{,}1$, la salle siffle. Une même addition sans fin donne donc un nombre pour certains $x$, et rien pour d'autres. Dans ce chapitre, tu apprends à trouver la frontière, à juger ses deux bouts, puis à reconnaître la plus célèbre de ces séries : l'exponentielle, dont la frontière n'existe pas. Elle répond à une question de banquier : que rapportent des intérêts versés à chaque instant ?
:::

:::objectifs
- Voir une série comme une fonction de $x$, définie seulement là où elle converge.
- Calculer un rayon de convergence par le critère de d'Alembert.
- Étudier les deux bouts de l'intervalle, l'un après l'autre.
- Reconnaître la série de l'exponentielle, et prouver qu'elle vaut bien $e^x$.
- Calculer avec un taux continu, et dire de combien il dépasse un taux versé $n$ fois par an.
:::

Le studio, les banques et les titres de ce chapitre sont des exemples fictifs. Le taux du Livret A est réel. Rappel : $n! = n \times (n-1) \times \dots \times 1$, et $0! = 1$.

Un clap de volume $1$ part dans un couloir qui renvoie une part $x$ du son à chaque tour. Le volume total est $1 + x + x^2 + x^3 + \dots$ C'est une série géométrique : pour $0 \leq x < 1$, elle vaut $\dfrac{1}{1-x}$. Avec $x = 0{,}9$, on trouve $10$. À chaque réglage $x$ correspond un total : on a fabriqué une fonction.

:::definition id=def-serie-entiere titre="Série entière"
Une **série entière** est une série de la forme $\sum_{n=0}^{+\infty} a_n x^n = a_0 + a_1 x + a_2 x^2 + \dots$ Les nombres $a_n$ sont ses **coefficients** : ils ne dépendent pas de $x$. Le terme de rang $0$ vaut $a_0$, même en $x = 0$.
:::

En $x = 0$, une série entière converge toujours : elle vaut $a_0$. Ailleurs, tout dépend de la taille de $x$.

:::attention
La fonction $\dfrac{1}{1-x}$ existe en $x = 1{,}25$, où elle vaut $-4$. La série $1 + 1{,}25 + 1{,}25^2 + \dots$, elle, dépasse tout nombre. L'égalité $\sum x^n = \dfrac{1}{1-x}$ n'est vraie que pour $\lvert x \rvert < 1$.
:::

Dans une salle, $x$ est le gain d'un tour entre le micro et le haut-parleur. Tant qu'il reste sous $1$, le son total est fini, mais il monte très vite près de $1$ : $20$ fois le départ pour $0{,}95$, $50$ fois pour $0{,}98$. À partir de $1$, la salle siffle : c'est l'effet Larsen.

:::point id=P1 type=expression variables=x reponse="1/(1-6x)"
On suppose $\lvert x \rvert < \dfrac16$. Donne, en fonction de `x`, la somme de $1 + 6x + 36x^2 + 216x^3 + \dots$
:::

## Le rayon {#S2}

La série $\sum n\,2^n x^n$ a pour terme $n\,(2x)^n$. En $x = 0{,}4$, le cinquantième terme vaut $0{,}0007$. En $x = 0{,}6$, il vaut $455\,022$. La bascule a lieu quand $2x$ atteint $1$.

:::definition id=def-rayon titre="Rayon de convergence"
Pour toute série entière, il existe un unique $R$, nombre positif ou nul, ou $+\infty$, tel que : si $\lvert x \rvert < R$, la série converge absolument ; si $\lvert x \rvert > R$, elle diverge. $R$ est son **rayon de convergence**. Si $\lvert x \rvert = R$, la définition ne dit rien : il faut étudier la série.
:::

L'existence de ce rayon est admise ici. Pour le calculer, on emploie le critère de d'Alembert, vu au chapitre *Séries numériques*, avec $x$ fixé et $n$ qui grandit.

:::propriete id=prop-dalembert titre="Rayon par le critère de d'Alembert"
Si les $a_n$ sont non nuls à partir d'un rang et si $\left\lvert \dfrac{a_{n+1}}{a_n} \right\rvert$ tend vers $L$, alors $R = \dfrac1L$. Si $L = 0$, alors $R = +\infty$. Si ce quotient tend vers $+\infty$, alors $R = 0$.
:::

:::demonstration de=prop-dalembert
**Idée.** Le quotient de deux termes voisins de la série est celui des coefficients, multiplié par $\lvert x \rvert$.

1. Pour $x \neq 0$ : $\left\lvert \dfrac{a_{n+1} x^{n+1}}{a_n x^n} \right\rvert = \left\lvert \dfrac{a_{n+1}}{a_n} \right\rvert \times \lvert x \rvert$, qui tend vers $L \lvert x \rvert$.
2. D'après d'Alembert, la série converge absolument si $L\lvert x \rvert < 1$ et diverge si $L\lvert x \rvert > 1$.
3. Si $L > 0$, la bascule est en $\lvert x \rvert = \dfrac1L$. Si $L = 0$, on a $L \lvert x \rvert = 0 < 1$ pour tout $x$ : $R = +\infty$.
4. Si le quotient des coefficients tend vers $+\infty$, celui des termes aussi dès que $x \neq 0$ : la série ne converge qu'en $0$.
:::

:::exemple titre="Deux rayons"
Trouve le rayon de $\sum n\,2^n x^n$, puis celui de $\sum \dfrac{x^n}{n^2\,3^n}$.

--- solution ---

1. $\left\lvert \dfrac{(n+1)2^{n+1}x^{n+1}}{n\,2^n x^n} \right\rvert = 2\lvert x \rvert \times \dfrac{n+1}{n}$ tend vers $2\lvert x \rvert$. Plus petit que $1$ quand $\lvert x \rvert < \dfrac12$ : $R = \dfrac12$.
2. $\left\lvert \dfrac{x^{n+1}}{(n+1)^2 3^{n+1}} \times \dfrac{n^2 3^n}{x^n} \right\rvert = \dfrac{\lvert x \rvert}{3} \left(\dfrac{n}{n+1}\right)^2$ tend vers $\dfrac{\lvert x \rvert}{3}$ : $R = 3$.
:::

Une puissance fixe de $n$, en haut ou en bas, ne change pas le rayon. Une factorielle change tout : $\sum n!\,x^n$ a pour rayon $0$, $\sum \dfrac{x^n}{n!}$ a un rayon infini.

:::attention
Dans une série à trous, comme $\sum \dfrac{x^{2n}}{4^n}$, applique d'Alembert au terme entier. Le quotient vaut $\dfrac{x^2}{4}$ : il est plus petit que $1$ quand $\lvert x \rvert < 2$. Le rayon est $2$, pas $4$.
:::

Le rayon ne se voit pas sur la courbe. $\dfrac{1}{1+x^2}$ existe pour tout $x$, sans trou ni pointe. Pourtant, sa série $1 - x^2 + x^4 - x^6 + \dots$ est géométrique, de raison $-x^2$ : elle converge pour $\lvert x \rvert < 1$ et diverge ailleurs. L'explication viendra avec les nombres complexes.

:::point id=P2 type=expression forme=limite reponse="12"
Quel est le rayon de convergence de $\sum_{n \geq 0} \dfrac{(n+1)\,x^n}{12^n}$ ? Donne la valeur exacte, ou +inf.
:::

## Au bord {#S3}

Les séries $\sum x^n$, $\sum \dfrac{x^n}{n}$ et $\sum \dfrac{x^n}{n^2}$ ont le même rayon, $1$. En $x = 1$, le quotient tend vers $1$ et d'Alembert se tait. On connaît pourtant les trois séries de nombres obtenues : $1 + 1 + 1 + \dots$ diverge, $\sum \dfrac1n$ diverge, $\sum \dfrac{1}{n^2}$ converge.

:::definition id=def-intervalle titre="Intervalle de convergence"
L'**intervalle de convergence** d'une série entière est l'ensemble des $x$ où elle converge. Si $R$ est un nombre strictement positif, c'est $]{-R} \,; R[$, auquel on ajoute $-R$, ou $R$, ou les deux, ou aucun, selon ce que donne l'étude de chaque bout.
:::

:::propriete id=prop-ln2 titre="La somme alternée des 1/n"
$1 - \dfrac12 + \dfrac13 - \dfrac14 + \dots = \ln 2$.
:::

:::demonstration de=prop-ln2
**Idée.** C'est le développement de $\ln(1+x)$ en $x = 1$, tout au bord.

1. D'après la formule de Taylor, pour $0 \leq x \leq 1$, l'écart entre $\ln(1+x)$ et $x - \dfrac{x^2}{2} + \dots \pm \dfrac{x^n}{n}$ est au plus $\dfrac{x^{n+1}}{n+1}$.
2. En $x = 1$, l'écart entre $\ln 2$ et la somme partielle $S_n$ est donc au plus $\dfrac{1}{n+1}$.
3. $\dfrac{1}{n+1}$ tend vers $0$ : $S_n$ tend vers $\ln 2 \approx 0{,}693$.
:::

La convergence est très lente. Pour garantir un millième avec cette borne, il faut $999$ termes. Le nombre est exact, l'outil de calcul est mauvais.

En $x = -1$, la série de $\ln(1+x)$ devient $-1 - \dfrac12 - \dfrac13 - \dots$ : elle diverge. Son intervalle est $]{-1} \,; 1]$. Celui de $\sum \dfrac{x^n}{n}$ est l'image dans un miroir : $[-1 \,; 1[$.

:::exemple titre="Un intervalle complet"
Trouve l'intervalle de convergence de $\sum_{n \geq 1} \dfrac{x^n}{n^2\,2^n}$.

--- solution ---

1. Le quotient tend vers $\dfrac{\lvert x \rvert}{2}$ : $R = 2$.
2. En $x = 2$ : $\sum \dfrac{1}{n^2}$, qui converge.
3. En $x = -2$ : $\sum \dfrac{(-1)^n}{n^2}$, qui converge absolument.
4. L'intervalle est $[-2 \,; 2]$.
:::

:::point id=P3 type=ensemble reponse="]-1 ; 1["
Donne l'intervalle de convergence de $\sum_{n \geq 1} n^2 x^n$.
:::

## L'exponentielle est une série {#S4}

La série $\sum \dfrac{x^n}{n!}$ converge pour tout $x$ : son quotient $\dfrac{\lvert x \rvert}{n+1}$ tend vers $0$. Mais converger ne dit pas **vers quoi**. Il faut comparer les sommes partielles à $e^x$.

:::propriete id=prop-exp titre="L'exponentielle est une série"
Pour tout nombre $x$, $e^x = \sum_{n=0}^{+\infty} \dfrac{x^n}{n!}$. Le rayon de convergence est $+\infty$.
:::

:::demonstration de=prop-exp
**Idée.** Ce qui manque après le rang $n$ est plus petit qu'un nombre fixe multiplié par le terme d'une série convergente.

1. On fixe $x$. D'après la formule de Taylor, l'écart entre $e^x$ et la somme arrêtée au rang $n$ est au plus $e^{\lvert x \rvert}\,\dfrac{\lvert x \rvert^{n+1}}{(n+1)!}$.
2. $\sum \dfrac{\lvert x \rvert^n}{n!}$ converge par d'Alembert. Donc son terme tend vers $0$ : $\dfrac{\lvert x \rvert^{n+1}}{(n+1)!} \to 0$.
3. $e^{\lvert x \rvert}$ ne dépend pas de $n$. Le produit tend vers $0$ : la somme est $e^x$.
:::

Pour reconnaître cette série, cherche une puissance en haut et la factorielle du même rang en bas. $\sum_{n \geq 0} \dfrac{(-1)^n}{n!} = \dfrac1e$. Attention au premier rang : $\sum_{n \geq 1} \dfrac{1}{n!} = e - 1$, car il manque le terme de rang $0$.

:::exemple titre="Un facteur de trop, en haut"
Calcule $\sum_{n=1}^{+\infty} \dfrac{n}{n!}$.

--- solution ---

1. $n! = n \times (n-1)!$, donc $\dfrac{n}{n!} = \dfrac{1}{(n-1)!}$.
2. Avec $k = n - 1$, la somme devient $\sum_{k=0}^{+\infty} \dfrac{1}{k!}$.
3. C'est la série de $e^1$ : la somme vaut $e$.
:::

Converger ne suffit pas pour bien calculer. Pour $x = -20$, les termes montent jusqu'à $43$ millions avant de s'éteindre, et la réponse est de l'ordre de $10^{-9}$. Une machine qui garde $16$ chiffres perd tout dans les arrondis. Le remède : calculer $e^{20}$, où tous les termes sont positifs, puis prendre l'inverse.

:::python
```python
def serie(x):
    terme = 1
    somme = 1
    for n in range(1, 101):
        terme = terme * x / n
        somme = somme + terme
    return somme

print(f"{serie(-20):.1e}")
print(f"{1 / serie(20):.1e}")
```
```sortie
5.6e-09
2.1e-09
```
:::

:::point id=P4 type=expression reponse="exp(4) - 1"
Donne la valeur exacte de $\sum_{n=1}^{+\infty} \dfrac{4^n}{n!}$, avec `e`.
:::

## Des intérêts à chaque instant {#S5}

$100\,000$ € sont placés un an à $6$ %. Avec un seul versement d'intérêts, on obtient $106\,000$ €. Chaque mois : $106\,167{,}78$ €. Chaque jour : $106\,183{,}13$ €. Chaque seconde : $106\,183{,}65$ €. Les gains fondent : il y a un plafond.

:::propriete id=prop-continu titre="Capitalisation continue"
Pour tout nombre $r$, $\left(1 + \dfrac rn\right)^n$ tend vers $e^r$ quand $n$ tend vers $+\infty$. Au **taux continu** $r$, un capital $C$ vaut donc $C\,e^r$ après un an, et $C\,e^{rt}$ après $t$ années.
:::

:::demonstration de=prop-continu
**Idée.** L'exposant bouge avec $n$ : on passe au logarithme.

1. $\ln\left(1 + \dfrac rn\right)^n = n\ln\left(1 + \dfrac rn\right)$, et $u = \dfrac rn$ tend vers $0$. Dès que $n > \lvert r \rvert$, tout est bien défini.
2. $\ln(1+u) = u - \dfrac{u^2}{2} + o(u^2)$ donne $n\ln\left(1 + \dfrac rn\right) = r - \dfrac{r^2}{2n} + o\left(\dfrac1n\right)$.
3. Ce logarithme tend vers $r$. L'exponentielle est continue : $\left(1 + \dfrac rn\right)^n$ tend vers $e^r$.
:::

Le terme $\dfrac{r^2}{2n}$ dit de combien on reste en dessous. Sur un capital $C$ et un an, l'écart entre le continu et $n$ versements vaut environ $C\,\dfrac{r^2 e^r}{2n}$. Ici, chaque mois : $15{,}93$ € selon cette formule, $15{,}87$ € en vrai. Chaque jour : $0{,}52$ €.

:::finance faits="livret_a_taux_aout_2026_pct"
Le taux du Livret A est de 1,7 % par an depuis le 1er août 2026. Sur $10\,000$ €, un versement au bout d'un an donne $170$ €. Une banque imaginaire qui verserait les intérêts en continu, au même taux, donnerait $10\,000\,(e^{0{,}017} - 1) \approx 171{,}45$ €, soit $1{,}45$ € de plus. Le taux continu n'est pas un cadeau : c'est une façon de compter, commode parce que les taux de périodes successives s'additionnent.
:::

:::attention
« En continu » ne veut pas dire « plus avantageux ». $6$ % en continu multiplie le capital par $1{,}0618$ en un an ; $6{,}2$ % versés une fois le multiplient par $1{,}062$. Pour comparer deux offres, ramène-les au même calcul : que devient $1$ € en un an ?
:::

:::point id=P5 type=expression reponse="exp(-2)"
Vers quoi tend $\left(1 - \dfrac 2n\right)^n$ quand $n$ tend vers $+\infty$ ? Donne la valeur exacte, avec `e`.
:::

## Comme un quant {#S6}

**Reconnaître une série cachée.** Quand $100$ invités reprennent un manteau au hasard, la probabilité que personne n'ait le sien est $1 - \dfrac{1}{1!} + \dfrac{1}{2!} - \dots + \dfrac{1}{100!}$. C'est le début de la série de $e^{-1}$ : environ $37$ %. La réponse ne dépend presque pas du nombre d'invités.

**Fabriquer ce que la factorielle sait effacer.** Dans $\sum \dfrac{n^2}{n!}$, écris $n^2 = n(n-1) + n$. Chaque morceau redonne la série de $e$ : la somme vaut $2e$.

**Une croissance contre une puissance.** Un titre fictif verse $1$ €, puis $2$ €, puis $3$ €, sans fin, avec un taux de $10$ %. Son prix est $\sum n x^n$ en $x = \dfrac{1}{1{,}1}$, à l'intérieur du rayon $1$ : il est fini. En l'empilant en rentes de $1$ €, on trouve $110$ €.

**Changer d'écriture.** En $x = 2$, la série de $\ln(1+x)$ diverge : ajouter des termes aggrave l'erreur. Mais $\ln\dfrac{1+x}{1-x} = 2\left(x + \dfrac{x^3}{3} + \dfrac{x^5}{5} + \dots\right)$, avec $x = 0{,}5$, donne $\ln 3$ : trois termes donnent déjà $1{,}096$, pour $1{,}0986$.

**Une preuve en cinq lignes.** Si $e = \dfrac pq$, on retire de $e$ ses termes jusqu'à $\dfrac{1}{q!}$, puis on multiplie par $q!$. Le résultat $A$ est entier. Mais $A = \dfrac{1}{q+1} + \dfrac{1}{(q+1)(q+2)} + \dots < \dfrac1q \leq 1$ : un entier strictement entre $0$ et $1$, c'est impossible. Donc $e$ n'est pas une fraction.

:::resume
- Une série entière $\sum a_n x^n$ converge si $\lvert x \rvert < R$, diverge si $\lvert x \rvert > R$. En $R$ et en $-R$, on étudie chaque bout.
- Pour trouver $R$ : quotient de deux termes entiers voisins, en valeur absolue ; limite ; comparaison à $1$.
- Une fonction peut exister là où sa série diverge.
- $\sum x^n$ : $]{-1} \,; 1[$. $\sum \dfrac{x^n}{n}$ : $[-1 \,; 1[$. $\sum \dfrac{x^n}{n^2}$ : $[-1 \,; 1]$.
- Pour tout $x$ : $e^x = \sum_{n \geq 0} \dfrac{x^n}{n!}$. Converger ne suffit pas : c'est le reste de Taylor, qui tend vers $0$, qui le prouve.
- $\left(1 + \dfrac rn\right)^n \to e^r$ : au taux continu $r$, $C$ devient $C\,e^{rt}$ après $t$ années.
:::

:::references
- [mit-18-01sc] couvre : séries et formule de Taylor ; en anglais.
:::
