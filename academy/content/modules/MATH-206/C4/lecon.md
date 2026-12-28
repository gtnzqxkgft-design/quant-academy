## La voile trop grande {#S1}

:::presentation
Tu calcules des limites depuis longtemps : la limite d'une somme, d'un produit, d'un quotient. Qui t'a dit que c'était permis ? Dans ce chapitre, tu démontres ces règles, et chaque preuve rend un service concret : elle dit quelle précision exiger de chaque pièce pour tenir une promesse sur le tout. Une voile solaire sert de terrain d'essai. À la fin, tu calcules des limites que les règles ne savent pas traiter.
:::

:::objectifs
- Partager une marge entre plusieurs suites, sans la couper en deux par réflexe.
- Démontrer les règles de la somme, du produit et du quotient.
- Coincer une suite entre deux autres, ou la pousser vers l'infini, et le prouver.
- Passer à la limite dans une inégalité, sans garder un signe strict.
- Traiter une somme dont le nombre de termes grandit.
:::

La sonde, sa voile et les personnages sont des exemples fictifs.

Une sonde déploie une voile de $12$ m sur $5$ m : $60$ m². Le fabricant améliore ses machines. La voile numéro $n$ mesure $x_n$ sur $y_n$ mètres, avec $x_n \to 12$ et $y_n \to 5$. Sa surface tend-elle vers $60$ ? Et si le client exige $0{,}5$ m² de marge, que faut-il exiger de chaque côté ?

:::propriete id=prop-bandes titre="Les morceaux d'une erreur"
Un rectangle devait mesurer $a$ sur $b$. Il mesure $a + h$ sur $b + k$. L'erreur sur sa surface vaut
$$(a + h)(b + k) - ab = bh + ak + hk.$$
:::

Avec $h$ et $k$ positifs, ce sont deux bandes et un petit coin. L'erreur $h$ d'un côté est multipliée par **l'autre** côté. Sur la voile, un centimètre de trop coûte $0{,}05$ m² sur le grand côté, et $0{,}12$ m² sur le petit.

:::exemple titre="Tenir un demi-mètre carré"
Quels excès permettre sur les côtés pour que la surface ne dépasse pas $60{,}5$ m² ?

--- solution ---

1. On donne $0{,}25$ m² à chaque bande.
2. $5h \leq 0{,}25$ donne $h \leq 0{,}05$ m.
3. $12k \leq 0{,}25$ donne $k \leq 0{,}0208$ m, arrondi à $0{,}02$ m vers le bas, pour laisser une place au coin.
4. On vérifie : $12{,}05 \times 5{,}02 = 60{,}491$.
:::

:::attention
Donner $0{,}25$ m à chaque côté, « parce que $0{,}25 + 0{,}25 = 0{,}5$ », confond des mètres et des mètres carrés. On obtient $12{,}25 \times 5{,}25 = 64{,}3125$ m².
:::

## Partager une marge {#S2}

:::propriete id=prop-somme titre="Limite d'une somme"
Si $u_n$ tend vers $a$ et $v_n$ vers $b$, alors, pour tous nombres fixés $\alpha$ et $\beta$, $\alpha u_n + \beta v_n$ tend vers $\alpha a + \beta b$.
:::

:::demonstration de=prop-somme
**Idée.** On donne la moitié de la marge à chaque suite, divisée par ce que coûte son erreur.

Soit $\varepsilon > 0$. La marge $\dfrac{\varepsilon}{2(\lvert \alpha \rvert + 1)}$ est strictement positive : il existe $N_1$ tel que $\lvert u_n - a \rvert$ soit au plus égal à elle pour tout $n \geq N_1$. De même, il existe $N_2$ pour $v_n$, avec la marge $\dfrac{\varepsilon}{2(\lvert \beta \rvert + 1)}$.

On pose $N = \max(N_1, N_2)$. Pour tout $n \geq N$, l'inégalité triangulaire donne
$$\lvert (\alpha u_n + \beta v_n) - (\alpha a + \beta b) \rvert \leq \lvert \alpha \rvert \lvert u_n - a \rvert + \lvert \beta \rvert \lvert v_n - b \rvert \leq \dfrac{\varepsilon}{2} + \dfrac{\varepsilon}{2} = \varepsilon.$$
:::

Le $+ 1$ évite de diviser par $0$ quand un coefficient est nul. Les erreurs s'**ajoutent**, même dans une différence : au pire, l'une est trop grande quand l'autre est trop petite.

:::attention
La règle vaut pour un nombre de termes **fixé d'avance**. $\dfrac{1}{n} + \dfrac{1}{n} + \dots + \dfrac{1}{n}$, avec $n$ termes, vaut $1$ pour tout $n$. Pourtant, chaque terme tend vers $0$.
:::

:::point id=P1 type=nombre reponse="0.03"
$u_n$ et $v_n$ convergent. On veut connaître $2u_n - 8v_n$ à $0{,}3$ près, avec la **même** marge sur $u_n$ et sur $v_n$. Quelle est la plus grande qui suffit dans tous les cas ?
:::

## Un petit fois un borné {#S3}

:::propriete id=prop-borne-zero titre="Bornée fois « tend vers 0 »"
Si $x_n$ est bornée et si $y_n$ tend vers $0$, alors $x_n y_n$ tend vers $0$. La suite $x_n$ n'a pas besoin d'avoir une limite.
:::

:::demonstration de=prop-borne-zero
**Idée.** Le plafond de $\lvert x_n \rvert$ grossit l'erreur, mais il est fixe.

Soit $P > 0$ avec $\lvert x_n \rvert \leq P$ pour tout $n$, et $\varepsilon > 0$. Il existe $N$ tel que $\lvert y_n \rvert \leq \dfrac{\varepsilon}{P}$ pour tout $n \geq N$. Alors $\lvert x_n y_n \rvert \leq P \times \dfrac{\varepsilon}{P} = \varepsilon$.
:::

:::propriete id=prop-produit titre="Limite d'un produit"
Si $x_n$ tend vers $a$ et $y_n$ vers $b$, alors $x_n y_n$ tend vers $ab$.
:::

:::demonstration de=prop-produit
**Idée.** On découpe l'erreur en deux bandes, sans coin :
$$x_n y_n - ab = x_n(y_n - b) + b(x_n - a).$$

La suite $x_n$ converge, donc elle est bornée, comme on l'a vu au chapitre *Aussi près qu'on veut, à partir d'un rang* : il existe $P > 0$ avec $\lvert x_n \rvert \leq P$ pour tout $n$. Alors
$$\lvert x_n y_n - ab \rvert \leq P\,\lvert y_n - b \rvert + \lvert b \rvert \lvert x_n - a \rvert.$$

Soit $\varepsilon > 0$. Il existe $N_1$ tel que $\lvert y_n - b \rvert \leq \dfrac{\varepsilon}{2P}$ dès $n \geq N_1$, et $N_2$ tel que $\lvert x_n - a \rvert \leq \dfrac{\varepsilon}{2(\lvert b \rvert + 1)}$ dès $n \geq N_2$. Pour $n \geq \max(N_1, N_2)$, chaque bande vaut au plus $\dfrac{\varepsilon}{2}$ : l'écart est au plus $\varepsilon$.
:::

:::attention
On ne peut pas demander $\lvert y_n - b \rvert \leq \dfrac{\varepsilon}{2\lvert x_n \rvert}$ : cette marge change avec $n$. La définition de la limite n'accepte qu'une marge **fixée**. C'est le plafond $P$ qui la fixe.
:::

:::exemple titre="La preuve comme mode d'emploi"
La voile vise $12$ m sur $5$ m, et $x_n$ ne dépasse jamais $12{,}5$ m. Quelles marges pour une surface à $0{,}5$ m² près ?

--- solution ---

1. Première bande : $12{,}5\,\lvert y_n - 5 \rvert \leq 0{,}25$, donc $\lvert y_n - 5 \rvert \leq 0{,}02$ m.
2. Seconde bande : $5\,\lvert x_n - 12 \rvert \leq 0{,}25$, donc $\lvert x_n - 12 \rvert \leq 0{,}05$ m.
3. Pour une marge $m$ quelconque : $\dfrac{m}{25}$ sur $y_n$ et $\dfrac{m}{10}$ sur $x_n$.
:::

:::point id=P2 type=expression reponse="20" forme=limite
Le premier facteur saute sans fin entre $-1$ et $5$. Quelle est la limite de $\dfrac{2 + 3(-1)^n}{n} + \left(4 - \dfrac{1}{n}\right)\left(5 + \dfrac{2}{n}\right)$ quand $n$ tend vers $+\infty$ ?
:::

## Diviser sans s'approcher de zéro {#S4}

$\dfrac{1}{0{,}1} = 10$, mais $\dfrac{1}{0{,}09} \approx 11{,}11$. Un centième d'écart en bas, plus d'une unité d'écart sur le résultat. Diviser par un petit nombre grossit les erreurs. Avant tout calcul, on se met donc à l'abri de $0$.

:::propriete id=prop-loin titre="Une limite non nulle tient la suite à distance de 0"
Si $y_n$ tend vers $b$ et si $b \neq 0$, alors $\lvert y_n \rvert \geq \dfrac{\lvert b \rvert}{2}$ à partir d'un certain rang.
:::

:::demonstration de=prop-loin
**Idée.** On choisit nous-mêmes la marge : la moitié de la distance entre $b$ et $0$.

$\dfrac{\lvert b \rvert}{2} > 0$ : il existe $N_1$ tel que $\lvert y_n - b \rvert \leq \dfrac{\lvert b \rvert}{2}$ dès $n \geq N_1$. Alors $\lvert y_n \rvert \geq \lvert b \rvert - \lvert y_n - b \rvert \geq \dfrac{\lvert b \rvert}{2}$.
:::

:::propriete id=prop-quotient titre="Limite d'un quotient"
Si $x_n$ tend vers $a$, si $y_n$ tend vers $b$ et si $b \neq 0$, alors $\dfrac{x_n}{y_n}$ tend vers $\dfrac{a}{b}$.
:::

:::demonstration de=prop-quotient
**Idée.** $\dfrac{x_n}{y_n} = x_n \times \dfrac{1}{y_n}$ : avec la règle du produit, il suffit de traiter l'inverse.

Dès le rang $N_1$ précédent, $\lvert y_n \rvert \geq \dfrac{\lvert b \rvert}{2}$, donc
$$\left\lvert \dfrac{1}{y_n} - \dfrac{1}{b} \right\rvert = \dfrac{\lvert y_n - b \rvert}{\lvert b \rvert \lvert y_n \rvert} \leq \dfrac{2}{b^2}\,\lvert y_n - b \rvert.$$

Soit $\varepsilon > 0$. Il existe $N_2$ tel que $\lvert y_n - b \rvert \leq \dfrac{\varepsilon b^2}{2}$ dès $n \geq N_2$. Pour $n \geq \max(N_1, N_2)$, l'écart est au plus $\varepsilon$.
:::

Le facteur $\dfrac{2}{b^2}$ est le prix de la division. Pour $b = 0{,}1$, il vaut $200$. La règle parle encore, mais elle coûte cher. Pour $b = 0$, elle se tait.

:::attention
« Aucun terme n'est nul » ne suffit pas. $y_n = \dfrac{(-1)^n}{n}$ n'est jamais nulle, mais elle s'approche de $0$ autant qu'on veut, et son inverse n'a pas de limite.
:::

:::finance sans_donnees="Exemple fictif : la formule et ses nombres servent à voir l'effet d'un petit dénominateur, pas à estimer une société réelle."
Une valeur calculée par $\dfrac{F}{r - g}$, où $r$ est un rendement exigé et $g$ une croissance supposée sans fin, divise par un petit nombre. Avec $F = 9$ M€, $r = 7$ % et $g = 5$ %, on trouve $450$ M€. Avec $g = 5{,}5$ %, on trouve $600$ M€. Un demi-point d'hypothèse change la valeur d'un tiers.
:::

:::point id=P3 type=fraction reponse="1/4"
$y_n$ tend vers $-8$. Avec la marge $\dfrac{\lvert -8 \rvert}{2}$, à partir d'un certain rang, $\dfrac{1}{\lvert y_n \rvert}$ est au plus égal à combien ?
:::

## Coincer, puis pousser {#S5}

:::propriete id=prop-encadrement titre="Théorème des gendarmes"
Si, à partir d'un certain rang, $v_n \leq u_n \leq w_n$, et si $v_n$ et $w_n$ tendent vers le **même** nombre $\ell$, alors $u_n$ tend vers $\ell$.
:::

:::demonstration de=prop-encadrement
**Idée.** Quand les deux gendarmes sont dans le couloir, $u_n$ y est aussi.

Soit $N_0$ le rang de l'encadrement, et $\varepsilon > 0$. Il existe $N_1$ tel que $v_n \geq \ell - \varepsilon$ dès $n \geq N_1$, et $N_2$ tel que $w_n \leq \ell + \varepsilon$ dès $n \geq N_2$. Pour $n \geq \max(N_0, N_1, N_2)$ :
$$-\varepsilon \leq v_n - \ell \leq u_n - \ell \leq w_n - \ell \leq \varepsilon.$$
Donc $\lvert u_n - \ell \rvert \leq \varepsilon$.
:::

:::exemple titre="Une partie entière coincée"
Trouve la limite de $\dfrac{E(0{,}7n)}{n}$, où $E(x)$ est le plus grand entier au plus égal à $x$.

--- solution ---

1. $0{,}7n - 1 < E(0{,}7n) \leq 0{,}7n$.
2. On divise par $n$, strictement positif : $0{,}7 - \dfrac{1}{n} < \dfrac{E(0{,}7n)}{n} \leq 0{,}7$.
3. Les deux bouts tendent vers $0{,}7$ : la limite est $0{,}7$.
:::

:::propriete id=prop-comparaison titre="Comparaison"
Si $u_n \geq v_n$ à partir d'un certain rang, et si $v_n$ tend vers $+\infty$, alors $u_n$ tend vers $+\infty$. Si $u_n \leq w_n$ à partir d'un certain rang, et si $w_n$ tend vers $-\infty$, alors $u_n$ tend vers $-\infty$.
:::

:::demonstration de=prop-comparaison
**Idée.** Un plancher dépassé par $v_n$ est dépassé par $u_n$.

Soit $A$ un nombre quelconque. Il existe un rang à partir duquel $v_n \geq A$, et un rang à partir duquel $u_n \geq v_n$. Dès le plus grand des deux, $u_n \geq A$. Le second cas s'obtient en changeant tous les signes.
:::

:::exemple titre="Des sauts de plus en plus grands"
$u_n = n + 5(-1)^n\sqrt{n}$ tend-elle vers $+\infty$ ?

--- solution ---

1. Au pire, $(-1)^n = -1$ : $u_n \geq n - 5\sqrt{n}$.
2. Pour $n \geq 100$, $\sqrt{n} \geq 10$, donc $5\sqrt{n} \leq \dfrac{\sqrt{n} \times \sqrt{n}}{2} = \dfrac{n}{2}$.
3. Donc $u_n \geq \dfrac{n}{2}$, qui tend vers $+\infty$ : $u_n$ aussi.
:::

:::attention
Une majoration par une suite qui part vers $+\infty$ ne dit rien : $0 \leq n^2$ pour tout $n$, et la suite nulle ne bouge pas.
:::

:::point id=P4 type=expression reponse="4" forme=limite
$E(x)$ est le plus grand entier au plus égal à $x$. Quelle est la limite de $u_n = \dfrac{3n + 2E\left(\frac{n}{2}\right)}{n}$ ?
:::

:::point id=P5 type=expression reponse="+inf" forme=limite
Quelle est la limite de $n\left(2 + (-1)^n\right)$ quand $n$ tend vers $+\infty$ ?
:::

## Passer à la limite {#S6}

:::propriete id=prop-passage titre="Les inégalités larges passent à la limite"
Si $u_n \leq v_n$ à partir d'un certain rang, si $u_n$ tend vers $a$ et $v_n$ vers $b$, alors $a \leq b$.
:::

:::demonstration de=prop-passage
**Idée.** Si $a$ dépassait $b$, on pourrait séparer les deux suites par un fossé.

Supposons $a > b$ et posons $\varepsilon = \dfrac{a - b}{3}$, strictement positif. À partir d'un certain rang, $u_n \geq a - \varepsilon$ et $v_n \leq b + \varepsilon$. Alors $u_n - v_n \geq (a - b) - 2\varepsilon = \varepsilon > 0$ : c'est contraire à $u_n \leq v_n$. Donc $a \leq b$.
:::

:::attention
Une inégalité stricte devient **large**. $60 - \dfrac{1}{n} < 60$ pour tout $n$, et la limite vaut $60$.
:::

Conséquence : une suite convergente dont les termes sont dans $[p\,; q]$ a sa limite dans $[p\,; q]$. Un intervalle **fermé** garde les limites de ses suites. Un intervalle ouvert peut les perdre : $\dfrac{1}{n}$ quitte $]0\,; 1]$ à la limite.

:::propriete id=prop-racines titre="Les racines n-ièmes qui tendent vers 1"
Pour tout nombre fixé $C > 0$, $C^{1/n}$ tend vers $1$. Et $n^{1/n}$ tend vers $1$ aussi.
:::

:::demonstration de=prop-racines
**Idée.** On nomme l'écart $h$, et l'inégalité de Bernoulli le fait sortir de la puissance.

**Pour $C \geq 1$.** On écrit $C = (1 + h)^n$ avec $h \geq 0$. Bernoulli donne $C \geq 1 + nh$, donc $0 \leq h \leq \dfrac{C - 1}{n}$ : $h$ tend vers $0$, et $C^{1/n} = 1 + h$ tend vers $1$. Si $0 < C < 1$, on prend l'inverse, avec la règle du quotient.

**Pour $n^{1/n}$.** On écrit $\sqrt{n} = (1 + h)^n$ avec $h \geq 0$. Bernoulli donne $\sqrt{n} \geq nh$, donc $0 \leq h \leq \dfrac{1}{\sqrt{n}}$. Or $n^{1/n} = (1 + h)^2$, donc
$$1 \leq n^{1/n} \leq \left(1 + \dfrac{1}{\sqrt{n}}\right)^2,$$
et les gendarmes concluent.
:::

:::python
```python
for n in [1, 2, 3, 10, 100, 1000]:
    print(n, round(n**(1/n), 4))
```
```sortie
1 1.0
2 1.4142
3 1.4422
10 1.2589
100 1.0471
1000 1.0069
```
:::

:::finance faits="spy_cours_2015_12_31,spy_cours_2025_12_31,spy_cagr_2015_2025_pct"
Entre fin 2015 et fin 2025, le cours ajusté du fonds SPY est passé de $172{,}32$ à $680{,}06$ dollars : le coefficient vaut environ $3{,}95$, soit $14{,}72$ % par an. La même multiplication étalée sur cent ans ne ferait que $1{,}38$ % par an. C'est la limite de $C^{1/n}$ en action : un coefficient fixe, réparti sur assez d'années, donne un taux aussi petit qu'on veut. C'est un constat sur le passé, pas une prévision.
:::

## Comme un quant {#S7}

:::propriete id=prop-moyenne titre="Théorème de la moyenne"
Si $u_n$ tend vers $\ell$, alors la moyenne $c_n = \dfrac{u_1 + u_2 + \dots + u_n}{n}$ tend aussi vers $\ell$. La réciproque est fausse.
:::

:::demonstration de=prop-moyenne
**Idée.** On coupe la somme en deux : un début fixe, que la division par $n$ écrase, et une suite d'écarts minuscules.

Soit $\varepsilon > 0$. Il existe $N$ tel que $\lvert u_k - \ell \rvert \leq \dfrac{\varepsilon}{2}$ pour tout $k > N$. Notons $B = \lvert u_1 - \ell \rvert + \dots + \lvert u_N - \ell \rvert$ : c'est un nombre fixe. Pour $n > N$,
$$\lvert c_n - \ell \rvert \leq \dfrac{B}{n} + \dfrac{(n - N)}{n} \times \dfrac{\varepsilon}{2} \leq \dfrac{B}{n} + \dfrac{\varepsilon}{2}.$$
Comme $\dfrac{B}{n}$ tend vers $0$, il passe sous $\dfrac{\varepsilon}{2}$ à partir d'un certain rang. Dès lors, l'écart est au plus $\varepsilon$.

Pour la réciproque, $u_n = (-1)^n$ n'a pas de limite, alors que sa moyenne tend vers $0$.
:::

:::exemple titre="Un capteur qui a mal commencé"
Cent mesures à $50$, puis toujours $2$. À partir de quel rang la moyenne est-elle à $0{,}01$ près de $2$ ?

--- solution ---

1. L'excès total est $100 \times 48 = 4\,800$. Pour $n \geq 100$, $c_n = 2 + \dfrac{4\,800}{n}$.
2. $\dfrac{4\,800}{n} \leq 0{,}01$ équivaut à $n \geq 480\,000$.
3. La moyenne converge, mais lentement : elle n'oublie rien, elle dilue.
:::

:::exemple titre="Le nombre de termes grandit"
Trouve la limite de $S_n = \dfrac{n}{n^2 + 1} + \dfrac{n}{n^2 + 2} + \dots + \dfrac{n}{n^2 + n}$.

--- solution ---

1. Il y a $n$ termes : la règle de la somme ne s'applique pas.
2. Le plus grand est le premier, le plus petit est le dernier : $n \times \dfrac{n}{n^2 + n} \leq S_n \leq n \times \dfrac{n}{n^2 + 1}$.
3. Les deux bouts valent $\dfrac{1}{1 + \frac{1}{n}}$ et $\dfrac{1}{1 + \frac{1}{n^2}}$ : ils tendent vers $1$. Donc $S_n$ tend vers $1$.
:::

:::exemple titre="La plus grande base emporte tout"
Trouve la limite de $\left(2^n + 5^n\right)^{1/n}$.

--- solution ---

1. $5^n \leq 2^n + 5^n \leq 2 \times 5^n$.
2. On prend la racine $n$-ième : $5 \leq \left(2^n + 5^n\right)^{1/n} \leq 5 \times 2^{1/n}$.
3. $2^{1/n}$ tend vers $1$ : la limite est $5$.
:::

:::resume
- Somme : chaque suite reçoit une part de la marge, divisée par son coefficient. Nombre de termes **fixe**.
- Produit : $x_n y_n - ab = x_n(y_n - b) + b(x_n - a)$, avec un plafond $P$ de $\lvert x_n \rvert$.
- Quotient : d'abord un rang où $\lvert y_n \rvert \geq \dfrac{\lvert b \rvert}{2}$, puis un facteur $\dfrac{2}{b^2}$ sur l'erreur.
- Gendarmes : les deux bouts tendent vers le même nombre ; on attend le plus grand des trois rangs.
- Comparaison : un minorant qui part vers $+\infty$ pousse, un majorant qui part vers $+\infty$ ne dit rien.
- À la limite, « strictement plus petit » devient « plus petit ou égal ».
- $C^{1/n}$ et $n^{1/n}$ tendent vers $1$. La moyenne d'une suite convergente tend vers la même limite.
:::

:::references
- [exo7-analyse] couvre : suites, limites, opérations sur les limites, théorème des gendarmes ; exercices corrigés, en français.
:::
