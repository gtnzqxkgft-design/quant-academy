## Rester dans le couloir {#S1}

:::presentation
Que veut dire « tendre vers » ? Le mot paraît évident, et c'est ce qui le rend trompeur. Ici, tu vas le jouer avant de le lire : quelqu'un choisit une marge, tu réponds par un rang. Ce petit jeu est toute la définition d'une limite, celle qui bloque la plupart des étudiants dans les livres. Ensuite viennent les règles qui évitent de rejouer à chaque fois, puis les cas où elles se taisent. À la fin, tu sauras combien coûte un chiffre de précision de plus, et si une infinité de pertes ruine forcément.
:::

:::objectifs
- Trouver le rang à partir duquel une suite reste aussi près que voulu d'un nombre.
- Lire la définition d'une limite avec $\varepsilon$ et $N$, et l'employer dans une preuve.
- Reconnaître une suite qui n'a pas de limite, ou qui tend vers l'infini.
- Calculer une limite par les règles, par deux gendarmes, ou en factorisant le terme le plus fort.
- Classer logarithmes, puissances et exponentielles par vitesse de croissance.
:::

Les données du fonds SPY sont réelles. Le capteur, la bille, la plateforme, les fonds, le médicament et la simulation sont des exemples fictifs.

Un capteur affiche $5 + \dfrac{3}{n}$ degrés à sa mesure numéro $n$. L'écart avec $5$ vaut $\dfrac{3}{n}$. Si tu acceptes $0{,}1$ degré d'erreur, tu peux lui faire confiance à partir de la mesure $30$, et pour toujours, car l'écart ne fait plus que diminuer. Si tu exiges $0{,}01$ degré, il faut attendre la mesure $300$. Quelle que soit ton exigence, il existe un rang qui convient.

:::definition id=def-tend titre="Tendre vers un nombre"
Une suite **tend vers** un nombre si, quelle que soit la marge choisie autour de ce nombre, tous ses termes finissent par y entrer et y rester. Ce nombre s'appelle sa **limite**.
:::

La marge dessine un couloir autour de la limite. Les termes du début ne comptent pas : ils peuvent être n'importe où. Une suite n'a jamais deux limites, car un couloir étroit autour de l'une n'a aucun point commun avec un couloir étroit autour de l'autre.

:::exemple titre="Trouver un rang"
À partir de quel rang $u_n = 2 + \dfrac{5}{n^2}$ est-elle à $0{,}05$ près de $2$ ?

--- solution ---

1. L'écart vaut $\dfrac{5}{n^2}$.
2. $\dfrac{5}{n^2} \leq 0{,}05$ équivaut à $n^2 \geq 100$, donc à $n \geq 10$.
3. Quand $n$ grandit, l'écart diminue : tous les termes conviennent à partir du dixième.
:::

:::attention
Se rapprocher ne suffit pas. $1 + \dfrac{1}{n}$ se rapproche de $0$ à chaque étape, sans jamais passer sous $1$ : sa limite est $1$. Revenir souvent ne suffit pas non plus : une suite qui vaut $\dfrac{1}{n}$, sauf aux multiples de $10$ où elle vaut $1$, n'a aucune limite.
:::

Une bille qui tombe dans l'huile s'approche d'une vitesse limite sans jamais l'atteindre tout à fait. Dire « elle y est » veut dire : mon chronomètre ne voit plus la différence. Un ordinateur a lui aussi une marge : en Python, `1 + 1e-16 == 1` affiche `True`.

:::point id=P1 type=nombre reponse="100"
À partir de quel rang $\dfrac{1}{\sqrt{n}}$ est-elle, pour toujours, à $0{,}1$ près de $0$ ?
:::

## La phrase, mot à mot {#S2}

Imagine une partie. Tu affirmes qu'une suite tend vers $\ell$. Ton adversaire en doute : il choisit une marge, aussi petite qu'il veut. Tu réponds par un rang. Il désigne un terme au-delà de ce rang. On mesure l'écart avec $\ell$ : s'il ne dépasse pas la marge, tu gagnes. La suite tend vers $\ell$ si tu peux gagner **toutes** les parties.

:::definition id=def-limite titre="Limite d'une suite, avec ε et N"
La suite $u_n$ tend vers $\ell$ si, **pour toute** marge $\varepsilon > 0$, **il existe** un rang $N$ tel que, **pour tout** $n \geq N$, $\lvert u_n - \ell \rvert \leq \varepsilon$. On écrit $\lim u_n = \ell$, ou $u_n \to \ell$.
:::

La phrase se lit dans l'ordre du jeu. L'adversaire choisit $\varepsilon$ ; tu choisis $N$, **en connaissant** $\varepsilon$ ; il choisit $n$, au-delà de $N$. Échanger les deux premiers morceaux change tout : un même rang devrait alors servir pour toutes les marges, et seules les suites qui finissent par ne plus bouger y arriveraient.

Dans les livres, $\forall$ se lit « pour tout » et $\exists$ « il existe » : la définition s'écrit $\forall \varepsilon > 0, \; \exists N, \; \forall n \geq N, \; \lvert u_n - \ell \rvert \leq \varepsilon$.

:::propriete id=prop-inverse titre="Une première limite"
$\dfrac{1}{n}$ tend vers $0$.
:::

:::demonstration de=prop-inverse
**Idée.** Jouer la partie sans connaître la marge, seulement son nom.

1. On se donne une marge $\varepsilon > 0$. L'écart avec $0$ vaut $\dfrac{1}{n}$.
2. $\dfrac{1}{n} \leq \varepsilon$ équivaut à $n \geq \dfrac{1}{\varepsilon}$, car les deux nombres sont positifs.
3. On choisit pour $N$ un entier au moins égal à $\dfrac{1}{\varepsilon}$. Pour tout $n \geq N$, $\dfrac{1}{n} \leq \dfrac{1}{N} \leq \varepsilon$.
4. La marge était quelconque : la preuve est finie.
:::

Prendre $\varepsilon = 0{,}001$ et trouver un rang ne prouve rien : on n'a battu qu'un seul adversaire.

:::definition id=def-infini titre="Tendre vers l'infini"
La suite $u_n$ tend vers $+\infty$ si, pour tout plancher $A$, il existe un rang $N$ tel que, pour tout $n \geq N$, $u_n \geq A$. Elle tend vers $-\infty$ si elle passe de même sous tout plafond, pour toujours.
:::

:::attention
Trois suites sans limite, ni finie ni infinie. $(-1)^n$ reste entre $-1$ et $1$ : être bornée ne suffit pas. $n(1 + (-1)^n)$ dépasse tous les nombres mais retombe à $0$ un terme sur deux. $(-3)^n$ grandit en changeant de signe.
:::

:::finance faits="spy_2025_moyenne_pct,spy_2025_ecart_type_pct,spy_2025_nb_rendements"
En 2025, le rendement moyen d'un jour de bourse du fonds SPY a été de $0{,}0727$ %, avec un écart-type de $1{,}2275$ %, sur $250$ jours. L'erreur typique d'une moyenne vaut environ l'écart-type divisé par la racine du nombre de jours : $\dfrac{1{,}2275}{\sqrt{250}} \approx 0{,}078$ %, plus que la moyenne elle-même. Elle tend bien vers $0$, mais lentement : pour descendre à $0{,}01$ %, il faudrait $122{,}75^2 \approx 15\,068$ jours, soit environ $60$ ans, en supposant que rien ne change entre-temps.
:::

:::point id=P2 type=expression variables=m reponse="10/m - 1"
On veut que $\dfrac{10}{n+1}$ soit à une marge $m$ près de $0$, avec $m$ positif et plus petit que $10$. À partir de quelle valeur de $n$ est-ce vrai ? Réponds en fonction de `m`.
:::

## Calculer sans revenir à la phrase {#S3}

Rejouer la partie pour chaque suite serait épuisant. On prouve donc une fois pour toutes quelques règles.

:::propriete id=prop-operations titre="Limites et opérations"
Si $u_n \to a$ et $v_n \to b$, où $a$ et $b$ sont des nombres :
1. $u_n + v_n \to a + b$ et $u_n - v_n \to a - b$ ;
2. $u_n \times v_n \to a \times b$ ;
3. si $b \neq 0$, $\dfrac{u_n}{v_n} \to \dfrac{a}{b}$.
:::

:::demonstration de=prop-operations
**Idée.** Partager la marge entre les deux suites. Voici la preuve pour la somme.

1. On se donne une marge $\varepsilon > 0$ pour la somme. On demande à chaque suite la marge $\dfrac{\varepsilon}{2}$.
2. $u_n$ la respecte à partir d'un rang $N_1$, $v_n$ à partir d'un rang $N_2$. On prend pour $N$ le plus grand des deux.
3. Pour $n \geq N$, l'écart de la somme est au plus la somme des écarts : $\lvert (u_n + v_n) - (a + b) \rvert \leq \lvert u_n - a \rvert + \lvert v_n - b \rvert \leq \dfrac{\varepsilon}{2} + \dfrac{\varepsilon}{2} = \varepsilon$.

Pour la différence, la preuve est la même. Pour le produit, on écrit $u_n v_n - ab = u_n(v_n - b) + b(u_n - a)$ : chaque morceau est un nombre qui reste borné, multiplié par un écart qui tend vers $0$. Le quotient se traite de façon voisine.
:::

Avec l'infini, certaines règles restent sûres : une suite qui tend vers $+\infty$ plus une suite qui tend vers $4$ tend vers $+\infty$ ; un nombre divisé par une suite qui tend vers $+\infty$ donne $0$. D'autres cas ne se laissent pas prévoir : $\infty - \infty$, $0 \times \infty$, $\dfrac{\infty}{\infty}$, $\dfrac{0}{0}$. On les appelle **formes indéterminées** : tout y est possible, il faut calculer.

:::propriete id=prop-qn titre="Limite de q puissance n"
Si $-1 < q < 1$, $q^n \to 0$. Si $q = 1$, $q^n \to 1$. Si $q > 1$, $q^n \to +\infty$. Si $q \leq -1$, $q^n$ n'a pas de limite.
:::

:::demonstration de=prop-qn
**Idée.** Le logarithme fait descendre l'exposant, et l'on trouve un rang.

1. Si $q > 1$, on se donne un plancher $A > 0$. $q^n \geq A$ équivaut à $n\ln(q) \geq \ln(A)$, donc à $n \geq \dfrac{\ln(A)}{\ln(q)}$, car $\ln(q) > 0$. Un rang existe pour chaque plancher.
2. Si $-1 < q < 1$ et $q \neq 0$, alors $\dfrac{1}{\lvert q \rvert} > 1$, donc $\dfrac{1}{\lvert q \rvert^n}$ dépasse tout nombre et $\lvert q \rvert^n$ passe sous toute marge. Si $q = 0$, tous les termes sont nuls.
3. Si $q = 1$, tous les termes valent $1$. Si $q \leq -1$, les termes sont tour à tour au-dessus de $1$ et en dessous de $-1$, au sens large : aucun couloir de marge $0{,}5$ ne les garde.
:::

:::propriete id=prop-gendarmes titre="Théorème des gendarmes"
Si $v_n \leq u_n \leq w_n$ à partir d'un certain rang, et si $v_n$ et $w_n$ tendent vers le même nombre $\ell$, alors $u_n$ tend vers $\ell$.
:::

:::demonstration de=prop-gendarmes
**Idée.** Quand les deux gendarmes sont dans le couloir, celui qui marche entre eux y est aussi.

1. On se donne une marge $\varepsilon > 0$. À partir d'un certain rang, $v_n \geq \ell - \varepsilon$ et $w_n \leq \ell + \varepsilon$, et l'encadrement est vrai.
2. Alors $\ell - \varepsilon \leq v_n \leq u_n \leq w_n \leq \ell + \varepsilon$ : $u_n$ est dans le couloir, pour toujours.
:::

:::exemple titre="Un numérateur qui hésite"
Trouve la limite de $\dfrac{5n + (-1)^n}{n + 2}$.

--- solution ---

1. $(-1)^n$ n'a pas de limite, la règle du quotient ne s'applique pas directement. Mais $-1 \leq (-1)^n \leq 1$.
2. Donc $\dfrac{5n - 1}{n + 2} \leq \dfrac{5n + (-1)^n}{n+2} \leq \dfrac{5n + 1}{n + 2}$.
3. Les deux bouts tendent vers $5$ : la suite aussi.
:::

:::attention
Deux gendarmes qui ne vont pas au même endroit ne prouvent rien : $-1 \leq (-1)^n \leq 1$, et pourtant $(-1)^n$ n'a pas de limite. Et quand un dénominateur tend vers $0$, regarde son signe : $\dfrac{(-1)^n}{n} \to 0$, mais son inverse, $(-1)^n n$, n'a aucune limite.
:::

:::point id=P3 type=expression forme=limite reponse="5/2"
On sait que, pour tout $n \geq 1$, $\dfrac{10n - 1}{4n} \leq u_n \leq \dfrac{5n + 4}{2n}$. Quelle est la limite de $u_n$ ?
:::

## Quand les règles se taisent {#S4}

Dans $\dfrac{3n^2 + 5n}{2n^2 + 7}$, le haut et le bas tendent vers $+\infty$. La forme $\dfrac{\infty}{\infty}$ ne dit rien. On regarde d'abord des nombres.

:::python
```python
for n in [10, 100, 1000, 10000]:
    print(n, round((3*n**2 + 5*n) / (2*n**2 + 7), 4))
```
```sortie
10 1.6908
100 1.5245
1000 1.5025
10000 1.5002
```
:::

La réponse se voit. Pour la prouver, on met en facteur le terme le plus fort, en haut et en bas.

:::exemple titre="Factoriser le terme le plus fort"
Trouve la limite de $\dfrac{3n^2 + 5n}{2n^2 + 7}$.

--- solution ---

1. $3n^2 + 5n = n^2\left(3 + \dfrac{5}{n}\right)$ et $2n^2 + 7 = n^2\left(2 + \dfrac{7}{n^2}\right)$.
2. En simplifiant par $n^2$, il reste $\dfrac{3 + 5/n}{2 + 7/n^2}$.
3. Le haut tend vers $3$, le bas vers $2$, qui n'est pas nul : la limite est $\dfrac{3}{2}$.
:::

La forme $\infty - \infty$ se traite de la même façon : $n^2 - n = n(n - 1) \to +\infty$, $(n + 3) - n = 3$, et $n - n^2 = -n(n - 1) \to -\infty$. Trois fois la même forme, trois réponses.

:::definition id=def-infini-fonction titre="Limite d'une fonction à l'infini"
La fonction $f$ tend vers $\ell$ quand $x$ tend vers $+\infty$ si, pour toute marge $\varepsilon > 0$, il existe un nombre $B$ tel que, pour tout $x \geq B$, $\lvert f(x) - \ell \rvert \leq \varepsilon$. On écrit $\lim_{x \to +\infty} f(x) = \ell$.
:::

C'est la même phrase, avec un nombre $B$ à la place du rang. Les règles de calcul, les gendarmes et la factorisation sont les mêmes. Par exemple, $\dfrac{6x - \sqrt{x}}{2x + 5} = \dfrac{6 - 1/\sqrt{x}}{2 + 5/x} \to 3$.

:::propriete id=prop-croissances titre="Croissances comparées" admis="exo7-analyse"
Pour tout exposant $k > 0$ et toute base $q > 1$, quand $n$ tend vers $+\infty$ :
$$\dfrac{\ln(n)}{n^k} \to 0 \qquad \dfrac{n^k}{q^n} \to 0.$$
Le logarithme est petit devant toute puissance, et toute puissance est petite devant toute exponentielle de base plus grande que $1$.
:::

Au rang $1\,000$, $1{,}01^n$ vaut environ $20\,959$ et $n^2$ un million. L'exponentielle a l'air battue. Mais elle gagne $1$ % à chaque étape, quand le carré gagne environ $\dfrac{2}{n}$, de moins en moins : elle passe devant pour toujours au rang $1\,466$.

:::point id=P4 type=expression forme=limite reponse="6"
Quelle est la limite de $\dfrac{(2n + 1)(3n - 4)}{n^2 + 5}$ ?
:::

## Comme un quant {#S5}

Trois réflexes suffisent pour les questions qui surprennent.

**Traduire.** Une question sur les termes d'une suite convergente se règle avec la définition. Une suite tend vers $3$ : combien de termes dépassent $3{,}01$ ? Avec la marge $0{,}01$, tous les termes sont entre $2{,}99$ et $3{,}01$ à partir d'un rang $N$. Il en reste donc un nombre fini.

**Estimer, puis prouver.** Pour $\sqrt{n^2 + 6n} - n$, remarque que $n^2 + 6n$ est presque $(n + 3)^2$ : la réponse doit être $3$. La preuve multiplie et divise par la somme $\sqrt{n^2 + 6n} + n$ : il vient $\dfrac{6}{\sqrt{1 + 6/n} + 1} \to 3$.

**Écrire sans calculer.** Un fonds perd $\dfrac{1}{4}$, puis $\dfrac{1}{9}$, puis $\dfrac{1}{16}$… Il lui reste $\dfrac{1 \times 3}{2 \times 2} \times \dfrac{2 \times 4}{3 \times 3} \times \dfrac{3 \times 5}{4 \times 4} \times \dots$ : presque tout se barre, il reste $\dfrac{n+1}{2n} \to \dfrac{1}{2}$. Un autre perd $\dfrac{1}{2}$, puis $\dfrac{1}{3}$, puis $\dfrac{1}{4}$… Il lui reste $\dfrac{1}{n} \to 0$. Des pertes de plus en plus petites peuvent tout prendre, si elles ne diminuent pas assez vite.

:::resume
- $u_n \to \ell$ : pour toute marge $\varepsilon > 0$, il existe un rang $N$ tel que, pour tout $n \geq N$, $\lvert u_n - \ell \rvert \leq \varepsilon$. La marge d'abord, le rang ensuite.
- Il faut rester dans le couloir : y entrer ou y revenir ne suffit pas.
- Les règles de calcul s'appliquent quand chaque morceau a pour limite un nombre, et que le dénominateur ne tend pas vers $0$.
- Deux gendarmes de même limite entraînent la suite qu'ils encadrent.
- Forme indéterminée : mettre en facteur le terme le plus fort.
- À la fin : logarithmes, puis puissances, puis exponentielles.
:::

:::references
- [exo7-analyse] couvre : la définition d'une limite de suite, les opérations, les gendarmes et les croissances comparées ; en français.
- [mit-18-01] couvre : l'idée de limite et les limites de fonctions, en vidéo ; en anglais.
:::
