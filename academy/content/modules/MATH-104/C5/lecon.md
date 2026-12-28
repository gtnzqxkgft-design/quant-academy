## Jusqu'à l'infini {#S1}

:::presentation
Jusqu'ici, une accumulation avait un début et une fin. Que se passe-t-il si elle ne s'arrête jamais ? Parfois, le total dépasse tout nombre ; parfois, il reste sagement en dessous d'un plafond. Dans ce chapitre, tu apprends à rendre ce verdict, à calculer le total quand il existe, et à conclure même quand tu ne sais pas calculer. Puis tu t'en sers : pour une vraie moyenne, et pour donner un prix à un revenu qui coule sans fin.
:::

:::objectifs
- Dire si une intégrale jusqu'à l'infini converge ou diverge, et la calculer.
- Prouver une convergence par comparaison, sans primitive.
- Calculer la valeur moyenne d'une grandeur qui varie.
- Donner la valeur actuelle d'un revenu continu, fini ou perpétuel.
- Expliquer et estimer l'écart avec des versements annuels.
:::

Le rayon de la Terre, la période de l'iode 131, la tour de chute de Brême et la course de 2009 sont des données réelles. Le mur, le pont, le tunnel, l'éolienne et la sprinteuse sont des exemples fictifs.

Un mur sans fin a pour hauteur $e^{-x/2}$ mètres à $x$ mètres du départ. Combien de peinture faut-il ? Jusqu'à la distance $A$, la surface est $\int_0^A e^{-x/2}\,\mathrm{d}x = 2 - 2e^{-A/2}$. Pour $A = 6$, il en manque moins de $0{,}1$ m² pour arriver à $2$ ; pour $A = 11$, moins de $0{,}01$. Le mur est sans fin, sa surface non.

:::definition id=def-impropre titre="Intégrale impropre, convergence"
Soit $f$ continue sur $[a \, ; +\infty[$. On pose $\int_a^{+\infty} f(x)\,\mathrm{d}x = \lim_{A \to +\infty} \int_a^A f(x)\,\mathrm{d}x$ si cette limite existe **et est un nombre**. On dit alors que l'intégrale **converge**. Sinon, elle **diverge**. Une intégrale dont une borne est infinie est dite **impropre**.
:::

On ne remplace jamais $x$ par $+\infty$ dans une primitive : $+\infty$ n'est pas un nombre. On s'arrête en $A$, on calcule, puis on éloigne $A$.

:::propriete id=prop-exponentielle titre="Exponentielle décroissante"
Pour tout $k > 0$, $\int_0^{+\infty} e^{-kt}\,\mathrm{d}t$ converge et vaut $\dfrac{1}{k}$.
:::

:::demonstration de=prop-exponentielle
**Idée.** S'arrêter en $A$, calculer, éloigner $A$.

1. Une primitive de $e^{-kt}$ est $-\dfrac{1}{k}e^{-kt}$, donc $\int_0^A e^{-kt}\,\mathrm{d}t = \dfrac{1 - e^{-kA}}{k}$.
2. Comme $k > 0$, $-kA$ tend vers $-\infty$ et $e^{-kA}$ tend vers $0$.
3. L'intégrale converge et vaut $\dfrac{1}{k}$.
:::

L'aire sans fin est donc celle d'un rectangle de hauteur $1$ et de largeur $\dfrac{1}{k}$. L'activité de l'iode 131 baisse de moitié en $8{,}02$ jours, soit $k = \dfrac{\ln 2}{8{,}02}$ par jour. Au rythme du premier jour, tous les noyaux seraient partis en $\dfrac{1}{k} \approx 11{,}6$ jours.

:::attention
La condition $k > 0$ compte. Appliquer la formule à $e^{0{,}2t}$ donnerait $-5$ : une aire négative sous une courbe positive. En réalité, $\int_0^A e^{0{,}2t}\,\mathrm{d}t = 5e^{0{,}2A} - 5$, qui dépasse tout nombre : l'intégrale diverge.
:::

:::point id=P1 type=nombre reponse="3"
Calcule $\int_0^{+\infty} 9e^{-3t}\,\mathrm{d}t$.
:::

## Assez vite, ou pas {#S2}

Deux murs commencent en $x = 1$. Leurs hauteurs, $\dfrac{1}{x}$ et $\dfrac{1}{x^2}$, tendent toutes deux vers $0$. Jusqu'à $A$, le premier demande $\ln A$ de peinture : aucun stock ne suffira. Le second demande $1 - \dfrac{1}{A}$ : jamais plus de $1$.

:::propriete id=prop-puissances titre="Puissances de x"
$\int_1^{+\infty} \dfrac{\mathrm{d}x}{x^p}$ converge si $p > 1$, et vaut alors $\dfrac{1}{p-1}$. Elle diverge si $p \leq 1$.
:::

:::demonstration de=prop-puissances
**Idée.** Regarder si $A$ finit en bas ou en haut d'une fraction.

1. Si $p \neq 1$, une primitive de $x^{-p}$ est $\dfrac{x^{1-p}}{1-p}$, donc $\int_1^A x^{-p}\,\mathrm{d}x = \dfrac{1 - A^{1-p}}{p - 1}$.
2. Si $p > 1$, l'exposant $1 - p$ est négatif : $A^{1-p}$ tend vers $0$, et il reste $\dfrac{1}{p-1}$.
3. Si $p < 1$, l'exposant $1 - p$ est positif : $A^{1-p}$ dépasse tout nombre, l'intégrale diverge.
4. Si $p = 1$, l'intégrale jusqu'à $A$ vaut $\ln A$, qui dépasse tout nombre.
:::

On peut voir la divergence de $\dfrac{1}{x}$ sans logarithme. Entre $A$ et $2A$, la hauteur est au moins $\dfrac{1}{2A}$ et la largeur est $A$ : chaque doublement ajoute au moins $\dfrac{1}{2}$.

:::python
```python
A = 1
plancher = 0
for i in range(10):
    # entre A et 2A, l'aire sous 1/x vaut au moins 0.5
    A = 2 * A
    plancher = plancher + 0.5
print(A, plancher)
```
```sortie
1024 5.0
```
:::

:::attention
Tendre vers $0$ ne suffit pas pour que l'intégrale converge : $\dfrac{1}{x}$ le montre. En revanche, si $f$ tend vers un nombre **non nul**, l'intégrale diverge.
:::

Que faire quand on ne connaît pas de primitive ? On compare. Pour $x \geq 1$, on a $x^2 \geq x$, donc $e^{-x^2/2} \leq e^{-x/2}$. La seconde a une aire finie ; la première, dessous, aussi.

:::propriete id=prop-comparaison titre="Comparaison" admis="mit-18-01"
Soient $f$ et $g$ continues sur $[a \, ; +\infty[$ avec $0 \leq f \leq g$. Si $\int_a^{+\infty} g(x)\,\mathrm{d}x$ converge, alors $\int_a^{+\infty} f(x)\,\mathrm{d}x$ converge et ne la dépasse pas. Si $\int_a^{+\infty} f(x)\,\mathrm{d}x$ diverge, alors $\int_a^{+\infty} g(x)\,\mathrm{d}x$ diverge.
:::

Pourquoi ? Comme $f$ est positive, son aire jusqu'à $A$ monte quand $A$ grandit, et elle reste sous l'aire de $g$. Or une fonction croissante qui ne dépasse pas un plafond a une limite : ce dernier point est admis ici, il sera démontré dans un prochain module sur les suites. Les deux autres cas ne disent rien : être au-dessus d'une aire finie, ou sous une aire infinie, ne permet pas de conclure.

:::exemple titre="Un couvercle bien choisi"
Montre que $\int_4^{+\infty} \dfrac{\mathrm{d}x}{x^2 + \sqrt{x}}$ converge, et borne-la.

--- solution ---

1. $x^2 + \sqrt{x} \geq x^2$, donc $0 \leq \dfrac{1}{x^2 + \sqrt{x}} \leq \dfrac{1}{x^2}$.
2. $\int_4^A \dfrac{\mathrm{d}x}{x^2} = \dfrac{1}{4} - \dfrac{1}{A}$, qui tend vers $\dfrac{1}{4}$.
3. L'intégrale converge et vaut au plus $0{,}25$.
:::

:::attention
« Infini moins infini » n'est pas $0$. Les aires sous $\dfrac{1}{x}$ et $\dfrac{1}{x+1}$ sont infinies à partir de $1$, mais $\int_1^A \left(\dfrac{1}{x} - \dfrac{1}{x+1}\right)\mathrm{d}x = \ln\dfrac{A}{A+1} + \ln 2$ tend vers $\ln 2$. On garde les morceaux ensemble jusqu'à $A$, et on éloigne $A$ en dernier.
:::

:::point id=P2 type=nombre reponse="5"
Pour quel exposant $p$ l'intégrale $\int_1^{+\infty} \dfrac{\mathrm{d}x}{x^p}$ vaut-elle $\dfrac{1}{4}$ ?
:::

## La bonne moyenne {#S3}

Un tas de sable a pour hauteur $x^2$ décimètres, de $x = 0$ à $x = 3$ mètres. On l'aplatit au râteau. Tout le sable, $\int_0^3 x^2\,\mathrm{d}x = 9$, s'étale sur une largeur de $3$ : la hauteur devient $3$. Ce n'est ni le milieu entre les deux bouts, $4{,}5$, ni la hauteur au milieu, $2{,}25$.

:::definition id=def-moyenne titre="Valeur moyenne"
La **valeur moyenne** de $f$, continue sur $[a \, ; b]$ avec $a < b$, est le nombre $\dfrac{1}{b-a}\int_a^b f(x)\,\mathrm{d}x$. C'est la hauteur du rectangle de base $[a \, ; b]$ qui a la même aire. Elle a la même unité que $f$.
:::

La moyenne est comprise entre le minimum et le maximum de $f$ : c'est l'inégalité de la moyenne. Comme $f$ est continue, elle atteint aussi cette valeur au moins une fois. La moyenne des deux bouts, elle, n'est juste à coup sûr que pour une droite.

:::exemple titre="Le trafic du matin"
$t$ heures après $6$ h, il passe $10 + 12t - 3t^2$ voitures par minute à un péage. Quelle est la moyenne entre $6$ h et $10$ h ?

--- solution ---

1. $\int_0^4 (10 + 12t - 3t^2)\,\mathrm{d}t = \big[10t + 6t^2 - t^3\big]_0^4 = 72$.
2. $\dfrac{72}{4} = 18$ voitures par minute.
3. Contrôle : le trafic va de $10$ à $22$, et $18$ est entre les deux.
:::

:::attention
On ne fait pas la moyenne de deux moyennes sans regarder les durées. Une heure à $15$ voitures par minute, puis quatre heures à $5$, donnent $\dfrac{15 + 20}{5} = 7$, pas $10$.
:::

Il faut aussi dire **par rapport à quoi** on fait la moyenne. À la tour de Brême, une capsule tombe de $110$ m dans le vide et arrive à $167$ km/h. Selon le temps, sa vitesse moyenne est $83{,}5$ km/h ; selon la hauteur parcourue, environ $111$ km/h. Seule la première redonne la durée de la chute, $4{,}74$ s.

:::point id=P3 type=nombre reponse="5"
Quelle est la valeur moyenne de $3x^2 + 1$ sur $[0 \, ; 2]$ ?
:::

## De l'argent qui coule {#S4}

Un pont à péage rapporte $12$ M€ par an, jour et nuit. Le taux continu est de $5$ %. Les $12$ M€ de la trentième année, s'ils tombaient tous à la fin, vaudraient aujourd'hui $12e^{-1{,}5} \approx 2{,}7$ M€. Pour être exact, il faut réduire chaque instant selon sa propre date, puis additionner. Impôt, frais, risque et inflation sont ignorés.

:::definition id=def-flux titre="Valeur actuelle d'un revenu continu"
Un revenu coule au **débit** constant $c$ (par exemple en M€ par an) pendant $T$ années, et le taux continu est $r$. Pendant un court instant $\mathrm{d}t$ autour de la date $t$, on reçoit $c\,\mathrm{d}t$, qui vaut aujourd'hui $c\,e^{-rt}\,\mathrm{d}t$. La **valeur actuelle** du revenu est $\int_0^T c\,e^{-rt}\,\mathrm{d}t$.
:::

:::propriete id=prop-flux titre="Prix d'un revenu continu"
Pour $r > 0$, $\int_0^T c\,e^{-rt}\,\mathrm{d}t = \dfrac{c}{r}\left(1 - e^{-rT}\right)$. Pour un revenu perpétuel, l'intégrale converge et vaut $\dfrac{c}{r}$.
:::

:::demonstration de=prop-flux
**Idée.** La constante $c$ se met devant ; il reste l'exponentielle de la première section.

1. $\int_0^T c\,e^{-rt}\,\mathrm{d}t = \left[-\dfrac{c}{r}e^{-rt}\right]_0^T = \dfrac{c}{r}\left(1 - e^{-rT}\right)$.
2. Quand $T$ tend vers $+\infty$, $e^{-rT}$ tend vers $0$ puisque $r > 0$ : il reste $\dfrac{c}{r}$.
:::

:::finance sans_donnees="exemple fictif : un pont à péage qui rapporte 12 M€ par an, taux continu de 5 %"
Pour toujours, le pont vaut $\dfrac{12}{0{,}05} = 240$ M€ : vingt ans de recettes. Pour $30$ ans, $240\left(1 - e^{-1{,}5}\right) \approx 186{,}45$ M€. Tout ce qui vient après, jusqu'à la fin des temps, vaut donc $53{,}55$ M€. Cent ans valent $238{,}38$ M€ : presque l'éternité.
:::

Un banquier remplace le péage par $30$ versements de $12$ M€, un à la fin de chaque année, au même taux continu. Il trouve $181{,}83$ M€. Il n'y a pas d'erreur : il compte au 31 décembre l'argent encaissé tout au long de l'année.

:::propriete id=prop-ratio titre="Fin d'année contre continu"
Pour un même montant annuel, une même durée en années entières et un même taux continu $r > 0$, le prix des versements de fin d'année est celui du revenu continu multiplié par $\dfrac{r}{e^r - 1}$. Pour $r$ petit, ce rapport est proche de $1 - \dfrac{r}{2}$.
:::

:::demonstration de=prop-ratio
**Idée.** Comparer année par année : le rapport est le même chaque année.

1. Pendant l'année $k$, de $k - 1$ à $k$, le revenu continu vaut $\int_{k-1}^k c\,e^{-rt}\,\mathrm{d}t = \dfrac{c}{r}\left(e^{-r(k-1)} - e^{-rk}\right) = \dfrac{c}{r}e^{-rk}\left(e^r - 1\right)$.
2. Le versement de fin d'année vaut $c\,e^{-rk}$. Le rapport est $\dfrac{r}{e^r - 1}$, sans $k$ : il reste le même pour la somme de toutes les années.
3. L'approximation $1 - \dfrac{r}{2}$ se contrôle au calcul : à $4$ %, le rapport vaut $0{,}9801$ contre $0{,}98$ ; à $6$ %, $0{,}9703$ contre $0{,}97$.
:::

L'interprétation est simple : chaque euro attend en moyenne six mois de trop, et six mois coûtent $\dfrac{r}{2}$. D'où l'astuce des évaluateurs : placer chaque versement au **milieu** de son année. On trouve $186{,}43$ M€, à deux centièmes de l'intégrale.

:::attention
On réduit **avant** d'additionner. Calculer $360 \times e^{-1{,}5} \approx 80{,}3$ M€ revient à faire attendre trente ans même la recette de demain.
:::

:::point id=P4 type=nombre reponse="125"
Un revenu continu de $5$ M€ par an est versé pour toujours. Le taux continu est de $4$ %. Quelle est sa valeur actuelle, en M€ ?
:::

## Comme un quant {#S5}

**Quitter la Terre.** Le poids d'un objet de $1$ kg à la distance $x$ du centre de la Terre est $\dfrac{gR^2}{x^2}$. L'énergie pour partir sans retour est $\int_R^{+\infty} \dfrac{gR^2}{x^2}\,\mathrm{d}x = gR$, soit environ $62{,}5$ MJ par kilo et une vitesse de $11{,}2$ km/s. Si le poids décroissait en $\dfrac{1}{x}$, personne ne pourrait partir pour de bon.

**Un revenu qui grandit.** Si la recette est $c\,e^{gt}$, on regroupe les exposants : le prix perpétuel est $\dfrac{c}{r - g}$, à condition que $g < r$. Pour $g \geq r$, l'intégrale diverge, et la formule donne un nombre absurde. Une recette qui s'use au rythme $k$ vaut de même $\dfrac{c}{r + k}$.

**À la frontière.** En posant $u = \ln x$, $\int_2^{+\infty} \dfrac{\mathrm{d}x}{x\ln x}$ devient l'aire sous $\dfrac{1}{u}$ : elle diverge. $\int_2^{+\infty} \dfrac{\mathrm{d}x}{x(\ln x)^2}$ devient l'aire sous $\dfrac{1}{u^2}$ : elle vaut $\dfrac{1}{\ln 2}$.

**Borner une queue.** Pour $x \geq 3$, $e^{-x^2/2} \leq \dfrac{x}{3}e^{-x^2/2}$, que l'on sait intégrer. Donc $\int_3^{+\infty} e^{-x^2/2}\,\mathrm{d}x \leq \dfrac{e^{-4{,}5}}{3} \approx 0{,}0037$. La vraie valeur est $0{,}0034$.

:::resume
- $\int_a^{+\infty} f$ : s'arrêter en $A$, calculer, éloigner $A$. Un nombre : elle converge. Sinon, elle diverge.
- $\int_0^{+\infty} e^{-kt}\,\mathrm{d}t = \dfrac{1}{k}$ si $k > 0$. $\int_1^{+\infty} x^{-p}\,\mathrm{d}x = \dfrac{1}{p-1}$ si $p > 1$, et elle diverge si $p \leq 1$.
- Positive et sous une aire finie : elle converge. Au-dessus d'une aire infinie : elle diverge.
- Valeur moyenne : l'aire divisée par la largeur. Toujours demander « moyenne selon quoi ? ».
- Revenu continu : $\dfrac{c}{r}\left(1 - e^{-rT}\right)$ ; pour toujours, $\dfrac{c}{r}$.
- Des versements de fin d'année valent environ $\dfrac{r}{2}$ de moins.
:::

:::references
- [mit-18-01] couvre : intégrales impropres, comparaison, valeur moyenne, en vidéo ; en anglais.
- [exo7-analyse] couvre : intégrales, et le théorème de convergence des suites croissantes et majorées, admis ici ; en français.
- [openstax-finance] couvre : valeur actuelle et rentes ; en anglais.
:::
