## Mieux que la tangente {#S1}

:::presentation
Une puce ne sait qu'additionner et multiplier. Comment lui faire calculer $e^{0{,}5}$, $\sqrt{4{,}4}$ ou $\ln 1{,}2$ ? En remplaçant la fonction par un polynôme qui l'imite près d'un point. Tu apprends à fabriquer ce polynôme, à écrire exactement ce qu'il laisse de côté, puis à **garantir** l'erreur sans connaître la vraie valeur. La même formule décrit un drone qui freine et un titre dont le prix saute quand les taux bougent.
:::

:::objectifs
- Trouver les coefficients d'un polynôme de Taylor avec les dérivées et la factorielle.
- Choisir un point d'appui et écrire le polynôme avec l'écart $x - a$.
- Démontrer la formule de Taylor avec reste intégral.
- Garantir une erreur avec un plafond de la dérivée suivante.
- Reconnaître un point trop éloigné, et raccourcir le chemin.
:::

La balise, ses capteurs, le drone et les titres de ce chapitre sont des exemples fictifs.

En $0{,}5$, la tangente de $e^x$ donne $1 + 0{,}5 = 1{,}5$. La vraie valeur est $1{,}6487$ : il manque $0{,}149$. On ajoute une courbure : $1 + x + cx^2$. Pour tomber juste en $x$, il faudrait $c = \dfrac{e^x - 1 - x}{x^2}$. Ce nombre dépend du point : $0{,}718$ en $1$, $0{,}595$ en $0{,}5$, $0{,}517$ en $0{,}1$. Quand $x$ tend vers $0$, il tend vers $\dfrac{1}{2}$.

:::propriete id=prop-courbure titre="Accorder la valeur, la pente et la dérivée seconde"
Soit $f$ deux fois dérivable en $0$. Il existe un seul polynôme de degré $2$ au plus qui a, en $0$, la même valeur, la même dérivée et la même dérivée seconde que $f$ : c'est $f(0) + f'(0)x + \dfrac{f''(0)}{2}x^2$.
:::

:::demonstration de=prop-courbure
**Idée.** Dériver le polynôme, et lire en $0$.

1. Soit $P(x) = p + qx + cx^2$. En $0$ : $P(0) = p$.
2. $P'(x) = q + 2cx$, donc $P'(0) = q$.
3. $P''(x) = 2c$, donc $P''(0) = 2c$.
4. Les trois accords imposent $p = f(0)$, $q = f'(0)$ et $c = \dfrac{f''(0)}{2}$.
:::

En divisant $x$ par $2$, on divise à peu près par $4$ l'erreur de la tangente, et par $8$ celle de la parabole : pour $e^x$, $0{,}0014$ en $0{,}2$, puis $0{,}00017$ en $0{,}1$.

:::point id=P1 type=expression reponse="4 - x + 3*x^2" variables="x"
On sait que $f(0) = 4$, $f'(0) = -1$ et $f''(0) = 6$. Écris le polynôme de degré $2$ qui a les mêmes valeurs en $0$, en fonction de `x`.
:::

## Fabriquer les coefficients {#S2}

Dériver $cx^3$ trois fois donne $3cx^2$, puis $6cx$, puis $6c$. Pour que cette dérivée troisième vaille $f^{(3)}(0)$, il faut $c = \dfrac{f^{(3)}(0)}{6}$, et $6 = 3 \times 2 \times 1$.

:::definition id=def-coefficient titre="Factorielle et coefficients"
Pour un entier $k \geq 1$, $k! = k \times (k-1) \times \dots \times 2 \times 1$ ; par convention, $0! = 1$. On note $f^{(k)}$ la fonction $f$ dérivée $k$ fois, avec $f^{(0)} = f$. Le coefficient de $x^k$ qui accorde $f^{(k)}(0)$ est $\dfrac{f^{(k)}(0)}{k!}$.
:::

:::exemple titre="Un signal qui faiblit"
Sous l'eau, la lumière faiblit comme $e^{-2x}$. Écris son polynôme d'ordre $3$ en $0$.

--- solution ---

1. Les dérivées sont $-2e^{-2x}$, $4e^{-2x}$ et $-8e^{-2x}$.
2. En $0$ : $1$, $-2$, $4$, $-8$.
3. On divise par $0! = 1$, $1! = 1$, $2! = 2$ et $3! = 6$ : $1 - 2x + 2x^2 - \dfrac{4}{3}x^3$.
:::

De la même façon, au point $0$ :

| Fonction | Polynôme d'ordre 3 |
|---|---|
| $e^x$ | $1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6}$ |
| $\dfrac{1}{1+x}$ | $1 - x + x^2 - x^3$ |
| $\ln(1+x)$ | $x - \dfrac{x^2}{2} + \dfrac{x^3}{3}$ |

La troisième ligne prouve ce qui avait été affirmé dans le module *Limites et dérivées* : pour un petit taux $r$, $\ln(1 + r)$ est plus petit que $r$, de presque $\dfrac{r^2}{2}$.

:::attention
Sans les factorielles, $1 + x + x^2 + x^3$ n'imite pas $e^x$. C'est le polynôme de $\dfrac{1}{1 - x}$, dont les dérivées en $0$ valent $1$, $1$, $2$ et $6$.
:::

:::python
```python
x = 0.5
somme = 1
terme = 1
for k in range(1, 4):
    terme = terme * x / k
    somme = somme + terme
    print(k, round(somme, 4))
```
```sortie
1 1.5
2 1.625
3 1.6458
```
:::

En physique, $x_0 + v_0t + \dfrac{1}{2}at^2$ est un polynôme d'ordre $2$ : position, vitesse, et la moitié de l'accélération. Il est exact quand l'accélération est constante. Un drone à $20$ m, qui s'approche à $6$ m/s et freine à $2$ m/s², est à $12$ m après $2$ s. Si l'accélération augmente de $0{,}6$ m/s² chaque seconde, il faut ajouter $\dfrac{0{,}6}{6} \times 2^3 = 0{,}8$ m.

## Choisir son point d'appui {#S3}

$\sqrt{x}$ n'a pas de dérivée en $0$ : sa courbe y démarre à la verticale. Pour $\sqrt{4{,}4}$, on s'appuie sur $4$, où tout se calcule de tête.

:::definition id=def-taylor titre="Polynôme de Taylor"
Soit $f$ une fonction $n$ fois dérivable en $a$. Son **polynôme de Taylor** en $a$, à l'ordre $n$, est
$$P_n(x) = f(a) + f'(a)(x-a) + \dfrac{f''(a)}{2!}(x-a)^2 + \dots + \dfrac{f^{(n)}(a)}{n!}(x-a)^n = \sum_{k=0}^{n} \dfrac{f^{(k)}(a)}{k!}(x-a)^k.$$
Le nombre $x - a$ est l'**écart**, souvent noté $h$. Le degré de $P_n$ est au plus $n$.
:::

:::exemple titre="Racine de 4,4"
Calcule $\sqrt{4{,}4}$ avec le polynôme d'ordre $2$ de $\sqrt{x}$ en $4$.

--- solution ---

1. $f'(x) = \dfrac{1}{2\sqrt{x}}$ et $f''(x) = -\dfrac{1}{4x\sqrt{x}}$.
2. En $4$ : $f(4) = 2$, $f'(4) = \dfrac{1}{4}$, $f''(4) = -\dfrac{1}{32}$.
3. $\sqrt{4 + h} \approx 2 + \dfrac{h}{4} - \dfrac{h^2}{64}$.
4. Avec $h = 0{,}4$ : $2 + 0{,}1 - 0{,}0025 = 2{,}0975$. La vraie valeur est $2{,}097618$.
:::

:::attention
Les coefficients multiplient l'écart $x - a$, pas $x$. En $x = 4$, la formule $2 + \dfrac{x}{4} - \dfrac{x^2}{64}$ donne $2{,}75$ au lieu de $2$. Contrôle rapide : en $x = a$, le polynôme doit rendre $f(a)$.
:::

De même, au point $2$ : $\dfrac{1}{2 + h} \approx \dfrac{1}{2} - \dfrac{h}{4} + \dfrac{h^2}{8}$, donc $\dfrac{1}{2{,}1} \approx 0{,}47625$, pour une vraie valeur de $0{,}47619$. La puce divise sans savoir diviser.

:::finance sans_donnees="exemple fictif : le titre, son taux et son échéance"
Un titre promet $100$ € dans dix ans. Au taux de $4$ %, son prix est $P = 67{,}56$ €, avec $P' = -649{,}6$ et $P'' = 6\,871$. Si le taux passe à $6$ %, $h = 0{,}02$ : la pente seule donne $54{,}56$ €, l'ordre $2$ donne $55{,}94$ €, et le vrai prix est $55{,}84$ €. La **sensibilité** $-\dfrac{P'}{P}$ est le terme d'ordre $1$, au signe près ; la **convexité** $\dfrac{P''}{P}$ donne celui d'ordre $2$, une fois divisée par $2$.
:::

:::point id=P2 type=nombre reponse="1.095"
Écris le polynôme de Taylor de $\sqrt{x}$ au point $1$, à l'ordre $2$. Que donne-t-il pour $\sqrt{1{,}2}$ ?
:::

## Rien n'est perdu {#S4}

Le **reste** est ce que le polynôme laisse de côté : $R_n(x) = f(x) - P_n(x)$, le vrai moins le gardé. À l'ordre $0$, on garde $f(a)$, et le théorème fondamental donne le reste : $f(x) - f(a) = \displaystyle\int_a^x f'(t)\,\mathrm{d}t$.

:::propriete id=prop-taylor titre="Formule de Taylor avec reste intégral"
Soit $f$ une fonction qui a $n + 1$ dérivées, continues sur l'intervalle entre $a$ et $x$. Alors
$$f(x) = \sum_{k=0}^{n} \dfrac{f^{(k)}(a)}{k!}(x-a)^k + \int_a^x \dfrac{(x-t)^n}{n!}f^{(n+1)}(t)\,\mathrm{d}t.$$
:::

:::demonstration de=prop-taylor
**Idée.** Intégrer par parties, encore et encore, en choisissant chaque fois la primitive qui s'annule en $t = x$.

1. À l'ordre $0$ : $f(x) = f(a) + \displaystyle\int_a^x 1 \times f'(t)\,\mathrm{d}t$. C'est le théorème fondamental.
2. Une primitive de $1$, nulle en $x$, est $t - x$. Par parties : $\displaystyle\int_a^x f'(t)\,\mathrm{d}t = \big[(t-x)f'(t)\big]_a^x - \int_a^x (t-x)f''(t)\,\mathrm{d}t$.
3. Le crochet vaut $0 - (a - x)f'(a) = f'(a)(x-a)$. Donc $f(x) = f(a) + f'(a)(x-a) + \displaystyle\int_a^x (x-t)f''(t)\,\mathrm{d}t$ : c'est l'ordre $1$.
4. On passe d'un ordre au suivant de la même façon. Une primitive de $\dfrac{(x-t)^{k-1}}{(k-1)!}$, nulle en $x$, est $-\dfrac{(x-t)^k}{k!}$. Le crochet donne $\dfrac{f^{(k)}(a)}{k!}(x-a)^k$, et il reste $\displaystyle\int_a^x \dfrac{(x-t)^k}{k!}f^{(k+1)}(t)\,\mathrm{d}t$.
5. De proche en proche, on arrive à l'ordre $n$.
:::

C'est une égalité, pas une approximation. Elle calcule même des intégrales : $\displaystyle\int_0^2 (2 - t)e^t\,\mathrm{d}t$ est le reste d'ordre $1$ de $e^x$ en $0$, pris en $2$ ; il vaut $e^2 - (1 + 2) = e^2 - 3$.

:::point id=P3 type=nombre reponse="12.5"
On sait que $f(2) = 5$, $f'(2) = 3$ et $\displaystyle\int_2^4 (4 - t)f''(t)\,\mathrm{d}t = 1{,}5$. Combien vaut $f(4)$ ?
:::

## Garantir {#S5}

:::propriete id=prop-borne titre="Majoration du reste"
Si, de plus, $\lvert f^{(n+1)}(t) \rvert \leq M$ pour tout $t$ entre $a$ et $x$, alors
$$\lvert R_n(x) \rvert \leq M\dfrac{\lvert x - a \rvert^{n+1}}{(n+1)!}.$$
:::

:::demonstration de=prop-borne
**Idée.** Recouvrir la dérivée inconnue par son plafond.

1. Prenons $x > a$. Pour $t$ entre $a$ et $x$, $(x-t)^n$ est positif, donc $\lvert R_n(x) \rvert \leq \displaystyle\int_a^x \dfrac{(x-t)^n}{n!}M\,\mathrm{d}t$.
2. Cette intégrale vaut $\dfrac{M}{n!} \times \dfrac{(x-a)^{n+1}}{n+1} = M\dfrac{(x-a)^{n+1}}{(n+1)!}$.
3. Si $x < a$, le même calcul de $x$ vers $a$ donne la même borne, avec $\lvert x - a \rvert$.
:::

La garantie est un nombre que l'erreur ne dépasse pas. Elle n'est pas l'erreur : un plafond $M$ plus grossier donne une garantie plus large, et encore vraie.

:::exemple titre="La garantie de racine de 4,4"
Borne l'erreur de $\sqrt{4{,}4} \approx 2{,}0975$, à l'ordre $2$.

--- solution ---

1. L'ordre est $2$ : on plafonne la dérivée troisième, $\dfrac{3}{8x^2\sqrt{x}}$.
2. Elle diminue quand $x$ augmente. Le pire est au départ, en $4$ : $M = \dfrac{3}{256}$.
3. La garantie est $\dfrac{3}{256} \times \dfrac{0{,}4^3}{6} = 0{,}000125$. L'erreur réelle est $0{,}000118$.
:::

:::attention
$M$ se prend au pire endroit du trajet. Quand on avance vers la droite, c'est à l'arrivée pour $e^x$, et au départ pour $\sqrt{x}$ ou $\ln x$. Regarde le sens de variation de la dérivée avant de choisir.
:::

:::propriete id=prop-ln titre="Garantie pour le logarithme"
Pour $0 \leq x \leq 1$ et $n \geq 1$, le polynôme de Taylor d'ordre $n$ de $\ln(1 + x)$ en $0$ se trompe d'au plus $\dfrac{x^{n+1}}{n+1}$.
:::

:::demonstration de=prop-ln
**Idée.** Lire la dérivée suivante, et la plafonner.

1. Les dérivées de $\ln(1+t)$ sont $\dfrac{1}{1+t}$, $-\dfrac{1}{(1+t)^2}$, $\dfrac{2}{(1+t)^3}$, $-\dfrac{6}{(1+t)^4}$. Sans son signe, celle de rang $n + 1$ est $\dfrac{n!}{(1+t)^{n+1}}$.
2. Pour $t \geq 0$, le dénominateur est au moins $1$ : $M = n!$.
3. La borne est $n!\,\dfrac{x^{n+1}}{(n+1)!} = \dfrac{x^{n+1}}{n+1}$.
:::

À l'ordre $3$, $\ln 1{,}2 \approx 0{,}18267$, avec une erreur d'au plus $\dfrac{0{,}2^4}{4} = 0{,}0004$. La vraie valeur est $0{,}18232$.

:::point id=P4 type=nombre reponse="0.25"
Entre $1$ et $1{,}5$, la dérivée troisième de $f$ ne dépasse pas $12$ en valeur absolue. On remplace $f(1{,}5)$ par le polynôme d'ordre $2$ au point $1$. Quelle erreur maximale peux-tu garantir ?
:::

## Trop loin du point {#S6}

Au degré $3$, le polynôme de $e^x$ en $0$ donne $-12{,}3$ pour $e^{-5}$, qui vaut $0{,}0067$. Le polynôme est bon près de $0$, et $-5$ en est loin : dans la garantie, l'écart est élevé à la puissance $4$.

Pour $\ln x$, le polynôme d'ordre $2$ en $1$ est $(x - 1) - \dfrac{(x-1)^2}{2}$.

| $x$ | Polynôme | $\ln x$ | Écart |
|---|---|---|---|
| $1{,}25$ | $0{,}219$ | $0{,}223$ | $0{,}004$ |
| $1{,}5$ | $0{,}375$ | $0{,}405$ | $0{,}030$ |
| $2$ | $0{,}5$ | $0{,}693$ | $0{,}193$ |
| $3$ | $0$ | $1{,}099$ | $1{,}099$ |

Rien, dans le polynôme, ne prévient. C'est la garantie qui parle. $\sqrt{9}$ depuis $4$, à l'ordre $2$ : au plus $0{,}24$. $e^2$ depuis $0$, à l'ordre $2$ : au plus $12$, ce qui n'apprend rien.

Le remède est de raccourcir le chemin. $e^{-5} = \left(e^{-0{,}5}\right)^{10}$ : un polynôme bon en $-0{,}5$ donne $0{,}60677$, et $0{,}60677^{10} \approx 0{,}00676$. On peut aussi changer de point d'appui, ou ajouter des termes. Ajouter des termes guérit-il toujours ? Pas toujours : c'est l'objet du dernier chapitre de ce module.

## Comme un quant {#S7}

Cinq réflexes, dans l'ordre. **Un point d'appui** où l'on sait tout, tout près. **Les dérivées** en ce point, divisées par les factorielles. **L'écart**, pas $x$. **Un plafond** de la dérivée suivante, pris au pire endroit. **Une phrase** : la valeur, et l'erreur que l'on garantit.

Ces réflexes servent partout. Pour un titre de sensibilité $8$ et de convexité $80$, deux points de hausse des taux coûtent $16 - 1{,}6 = 14{,}4$ %, deux points de baisse rapportent $16 + 1{,}6 = 17{,}6$ %. Pour estimer une dérivée, $\dfrac{f(a+h) - f(a-h)}{2h}$ fait disparaître le terme de courbure : diviser $h$ par $2$ divise l'erreur par $4$ environ. Et pour calculer un polynôme, la **méthode de Horner** met $x$ en facteur à chaque étage : une multiplication par degré.

Les fonctions $\sin$ et $\cos$ viennent au chapitre suivant.

:::resume
- Polynôme de Taylor en $a$, à l'ordre $n$ : la somme des $\dfrac{f^{(k)}(a)}{k!}(x-a)^k$, pour $k$ de $0$ à $n$. En $x = a$, il rend $f(a)$.
- Reste : $R_n(x) = f(x) - P_n(x)$, le vrai moins le gardé. Si $f$ a $n+1$ dérivées continues, il vaut exactement $\displaystyle\int_a^x \dfrac{(x-t)^n}{n!}f^{(n+1)}(t)\,\mathrm{d}t$.
- Garantie : $\lvert R_n(x) \rvert \leq M\dfrac{\lvert x - a \rvert^{n+1}}{(n+1)!}$, où $M$ plafonne $\lvert f^{(n+1)} \rvert$ sur tout le trajet.
- En $0$, à l'ordre $3$ : $e^x$ donne $1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6}$ ; $\dfrac{1}{1+x}$ donne $1 - x + x^2 - x^3$ ; $\ln(1+x)$ donne $x - \dfrac{x^2}{2} + \dfrac{x^3}{3}$.
- Pour $\ln(1 + x)$ avec $0 \leq x \leq 1$ : erreur d'au plus $\dfrac{x^{n+1}}{n+1}$ à l'ordre $n$.
- Trop loin : rapprocher le point d'appui, ou couper le chemin.
:::

:::references
- [exo7-analyse] couvre : développements limités, dérivée et accroissements finis, intégrales ; en français.
- [mit-18-01sc] couvre : la partie du cours sur les séries et la formule de Taylor ; en anglais.
:::
