## Monter ou descendre {#S1}

:::presentation
Une règle simple, répétée mois après mois : perdre une part, ajouter un montant fixe. Où cela mène-t-il ? Dans ce chapitre, tu apprends à prouver qu'une suite se fixe, même sans formule, puis à trouver le nombre vers lequel elle va, et à dire quand elle y sera. La même méthode suit un parc de vélos, une rumeur, une dette, la température d'une piscine et le capital d'une fondation. Elle finit par coincer $\pi$ entre deux polygones.
:::

:::objectifs
- Trouver le sens d'une suite avec son pas ou son quotient.
- Reconnaître un majorant, un minorant, une suite bornée.
- Prouver qu'une suite converge sans connaître sa limite.
- Trouver la limite d'une règle répétée, et savoir quand on n'a que des candidats.
- Suivre l'écart au plateau, et donner une date.
- Prendre un nombre en étau entre deux suites adjacentes.
:::

La ville, sa piscine, ses vélos et tous les comptes de ce chapitre sont des exemples fictifs. Un nombre de vélos à virgule est une moyenne.

La piscine a perdu des abonnés cinq mois de suite : $85$, $72$, $61$, $52$, $45$. La formule $u_n = n^2 - 16n + 100$ donne exactement ces nombres. Elle donne aussi $u_{20} = 180$. Les premiers termes ne prouvent rien : il faut surveiller tous les rangs.

:::definition id=def-monotone titre="Suite croissante, décroissante, monotone"
Une suite $(u_n)$ est **croissante** si $u_{n+1} \geq u_n$ pour tout $n$, **décroissante** si $u_{n+1} \leq u_n$ pour tout $n$. Elle est **monotone** si elle est l'une ou l'autre. Quand cela n'est vrai qu'à partir d'un rang, on le dit : « croissante à partir du rang $8$ ».
:::

L'outil est le **pas** $u_{n+1} - u_n$ : on étudie son signe. Pour la piscine, il vaut $2n - 15$ : négatif jusqu'à $n = 7$, positif dès $n = 8$. Le creux est au mois $8$, avec $36$ abonnés.

Quand les termes sont des produits ou des puissances, le quotient est plus commode. Si tous les termes sont **strictement positifs**, $u_{n+1} > u_n$ équivaut à $\dfrac{u_{n+1}}{u_n} > 1$.

:::exemple titre="La meilleure semaine d'une affiche"
La semaine $n$, avec $n \geq 1$, une affiche amène $u_n = n \times 0{,}85^n$ centaines d'abonnés. Quelle est la meilleure semaine ?

--- solution ---

1. Les termes sont strictement positifs. $\dfrac{u_{n+1}}{u_n} = 0{,}85 \times \dfrac{n+1}{n}$.
2. Ce quotient dépasse $1$ quand $0{,}85(n+1) > n$, soit $n < \dfrac{0{,}85}{0{,}15} \approx 5{,}67$.
3. La suite monte jusqu'à $u_6$, puis descend. $u_6 \approx 2{,}26$ : environ $226$ abonnés la sixième semaine.
:::

:::attention
Avec des termes négatifs, le quotient ment. $u_n = -3 \times 2^n$ a pour quotient $2$, et pourtant elle descend : $-3$, $-6$, $-12$.
:::

:::point id=P1 type=nombre reponse="3"
Soit $u_n = 3n^2 - 20n$, pour $n \geq 0$. À partir de quel rang cette suite est-elle croissante ?
:::

## Un plafond {#S2}

La suite $\sqrt{n}$ avance de moins de $0{,}01$ par étape dès $n = 2\,500$. Pourtant elle dépasse $100$ après le rang $10\,000$, et n'importe quel nombre $A$ dès que $n > A^2$. Ralentir ne suffit pas pour s'arrêter.

:::definition id=def-bornee titre="Majorant, minorant, suite bornée"
$M$ est un **majorant** de $(u_n)$ si $u_n \leq M$ pour tout $n$. $m$ est un **minorant** si $u_n \geq m$ pour tout $n$. Une suite est **majorée** si elle a un majorant, **minorée** si elle a un minorant, **bornée** si elle a les deux.
:::

Un majorant n'est jamais seul : tout nombre plus grand en est un aussi. La suite $50 - \dfrac{30}{n}$ est majorée par $50$, par $60$ et par $1\,000$, mais pas par $49$, qu'elle dépasse après le rang $30$.

:::definition id=def-converge titre="Converger, diverger"
Une suite **converge** si elle a pour limite un nombre. Sinon, elle **diverge** : c'est le cas quand elle tend vers $+\infty$ ou $-\infty$, et aussi quand elle n'a pas de limite, comme $(-1)^n$.
:::

:::propriete id=prop-monotone titre="Suites monotones bornées" admis="exo7-analyse"
Une suite croissante et majorée converge. Une suite décroissante et minorée converge. Une suite croissante et non majorée tend vers $+\infty$. Si $M$ est un majorant d'une suite qui converge, sa limite est inférieure ou égale à $M$.
:::

La preuve demande une description précise des nombres réels : elle viendra dans un prochain module. L'intérêt est immense : on sait qu'une limite existe **avant** de la connaître.

:::exemple titre="La rumeur converge"
Une part $u_n$ des habitants connaît un service. Chaque jour, $u_{n+1} = u_n + 0{,}5\,u_n(1 - u_n)$, avec $u_0 = 0{,}1$. Montre que cette suite converge.

--- solution ---

1. Supposons $0 < u_n < 1$. Le pas $0{,}5\,u_n(1 - u_n)$ est strictement positif : $u_{n+1} > u_n$.
2. $1 - u_{n+1} = 1 - u_n - 0{,}5\,u_n(1 - u_n) = (1 - u_n)(1 - 0{,}5u_n)$. Les deux facteurs sont strictement positifs : $u_{n+1} < 1$.
3. Donc $0 < u_{n+1} < 1$, et l'on peut recommencer. De proche en proche, c'est vrai à chaque rang.
4. La suite est croissante et majorée par $1$ : elle converge.
:::

:::attention
Un majorant n'est pas la limite. $3 - \dfrac{2}{n}$ est croissante et majorée par $10$, mais elle tend vers $3$.
:::

:::point id=P2 type=nombre reponse="901"
Quelqu'un affirme que $30$ est un majorant de la suite $\sqrt{n}$. Quel est le premier rang qui lui donne tort ?
:::

## Où va-t-elle s'arrêter ? {#S3}

Deux quartiers suivent la règle $u_{n+1} = 0{,}9u_n + 40$. L'un part de $100$ vélos et monte, l'autre part de $700$ et descend. Les deux vont vers $400$, le nombre que la règle laisse en place.

:::definition id=def-point-fixe titre="Point fixe"
Un **point fixe** de la règle $u_{n+1} = f(u_n)$ est un nombre $\ell$ tel que $f(\ell) = \ell$.
:::

:::propriete id=prop-limite-fixe titre="La limite est un point fixe"
Si $u_{n+1} = f(u_n)$ pour tout $n$, si $(u_n)$ **converge** vers $\ell$ et si $f$ est continue en $\ell$, alors $f(\ell) = \ell$.
:::

:::demonstration de=prop-limite-fixe
**Idée.** Regarder la même suite, décalée d'un rang.

1. $u_n$ tend vers $\ell$ et $f$ est continue en $\ell$ : $f(u_n)$ tend vers $f(\ell)$.
2. $u_{n+1}$ est la même suite avec un rang d'avance : elle tend aussi vers $\ell$.
3. Or $u_{n+1} = f(u_n)$. Une suite n'a qu'une limite : $f(\ell) = \ell$.
:::

Le mot important est « converge ». Une dette de $5\,000$ € coûte $1{,}5$ % par mois et l'on rembourse $60$ € : $u_{n+1} = 1{,}015u_n - 60$. Le point fixe est $4\,000$ €, et la dette monte : $5\,015$ €, puis $5\,030$ €. Résoudre $\ell = f(\ell)$ donne des candidats, rien de plus.

:::exemple titre="La limite de la rumeur"
La rumeur précédente converge. Vers quel nombre ?

--- solution ---

1. $\ell = \ell + 0{,}5\,\ell(1 - \ell)$ donne $\ell(1 - \ell) = 0$ : $\ell = 0$ ou $\ell = 1$.
2. La suite est croissante et part de $0{,}1$ : sa limite vaut au moins $0{,}1$.
3. La limite est donc $1$.
:::

La méthode a un ordre : un sens et une barrière, donc la convergence ; puis l'équation $\ell = f(\ell)$ ; puis le tri des candidats.

:::point id=P3 type=nombre reponse="40"
Une suite vérifie $u_0 = 50$ et $u_{n+1} = 0{,}5u_n + 20$. On sait qu'elle converge. Quelle est sa limite ?
:::

## L'écart qui fond {#S4}

Avec $600$ vélos, $6$ % de pertes et $90$ achats par mois, le point fixe est $1\,500$. Il manque d'abord $900$ vélos, puis $846$ : le manque a été multiplié par $0{,}94$.

:::propriete id=prop-ecart titre="L'écart au point fixe est géométrique"
Soit $u_{n+1} = q\,u_n + b$ avec $q \neq 1$, et $\ell = \dfrac{b}{1 - q}$ son point fixe. Alors $u_n = \ell + (u_0 - \ell)\,q^n$ pour tout $n$. Si $-1 < q < 1$, la suite converge vers $\ell$, quel que soit $u_0$.
:::

:::demonstration de=prop-ecart
**Idée.** Soustraire la ligne du point fixe à la ligne de la règle.

1. $u_{n+1} = q\,u_n + b$ et $\ell = q\,\ell + b$.
2. En soustrayant, les $b$ disparaissent : $u_{n+1} - \ell = q(u_n - \ell)$.
3. L'écart est multiplié par $q$ à chaque étape : $u_n - \ell = q^n(u_0 - \ell)$.
4. Si $-1 < q < 1$, $q^n$ tend vers $0$, donc $u_n$ tend vers $\ell$.
:::

Si $q > 1$, l'écart grandit : au-dessus du point fixe, la suite monte sans plafond ; au-dessous, elle descend sans plancher. Seul un départ exactement en $\ell$ reste en place.

:::exemple titre="Une date pour la directrice"
Le parc suit $u_n = 1\,500 - 900 \times 0{,}94^n$. Quand atteint-il $1\,400$ vélos ?

--- solution ---

1. Il doit manquer au plus $100$ vélos : $900 \times 0{,}94^n \leq 100$, soit $0{,}94^n \leq \dfrac{1}{9}$.
2. $\ln 0{,}94$ est négatif : diviser par lui retourne l'inégalité. $n \geq \dfrac{\ln(1/9)}{\ln 0{,}94} \approx 35{,}5$.
3. Au bout de $36$ mois.
:::

:::python
```python
u = 600
for mois in range(1, 61):
    u = 0.94 * u + 90
    if mois % 12 == 0:
        print(mois, round(u))
```
```sortie
12 1072
24 1296
36 1403
48 1454
60 1478
```
:::

En physique, un régulateur corrige un écart avec une force $k$ : $T_{n+1} = T_n - k(T_n - 28)$. L'écart est multiplié par $1 - k$. Avec $k = 0{,}5$, il fond. Avec $k = 1{,}8$, il change de côté à chaque minute et fond quand même. Avec $k = 2{,}2$, il grossit : $38$, $16$, $42{,}4$ °C.

:::finance sans_donnees="exemple fictif : la fondation, son taux et ses retraits"
Une fondation possède $500$ k€, placés à $3$ % par an, et retire $18$ k€ à la fin de chaque année. Le point fixe est $\dfrac{18}{0{,}03} = 600$ k€. Elle est $100$ k€ au-dessous : $u_n = 600 - 100 \times 1{,}03^n$. La caisse se vide pendant la 61e année. Avec un retrait d'au plus $15$ k€, elle durerait sans fin. Taux constant, ni impôt ni frais.
:::

## Prise en étau {#S5}

Un cercle de rayon $1$ a un demi-tour de longueur $\pi$. L'hexagone intérieur a un demi-tour de $3$, l'hexagone extérieur de $3{,}4641$. Si $a$ est le demi-tour du dehors et $b$ celui du dedans, doubler les côtés donne $a' = \dfrac{2ab}{a+b}$, puis $b' = \sqrt{a'b}$.

| Côtés | Dedans | Dehors |
|---|---|---|
| $6$ | $3$ | $3{,}4641$ |
| $12$ | $3{,}1058$ | $3{,}2154$ |
| $24$ | $3{,}1326$ | $3{,}1597$ |
| $48$ | $3{,}1394$ | $3{,}1461$ |
| $96$ | $3{,}1410$ | $3{,}1427$ |

:::definition id=def-adjacentes titre="Suites adjacentes"
Deux suites $(u_n)$ et $(v_n)$ sont **adjacentes** si l'une est croissante, l'autre décroissante, et si $v_n - u_n$ tend vers $0$.
:::

:::propriete id=prop-adjacentes titre="Deux suites, une limite"
Deux suites adjacentes convergent vers la même limite $\ell$. Si $(u_n)$ est la croissante, $u_n \leq \ell \leq v_n$ pour tout $n$.
:::

:::demonstration de=prop-adjacentes
**Idée.** Chacune sert de barrière à l'autre.

1. $(v_n - u_n)$ est décroissante et tend vers $0$ : elle ne passe jamais sous $0$. Donc $u_n \leq v_n$.
2. $u_n \leq v_n \leq v_0$ et $v_n \geq u_n \geq u_0$ : $(u_n)$ est majorée, $(v_n)$ est minorée.
3. $(u_n)$ est croissante, $(v_n)$ décroissante : chacune converge.
4. La différence de leurs limites est la limite de $v_n - u_n$, c'est-à-dire $0$. Les limites sont égales.
5. $(u_n)$ monte vers $\ell$ et $(v_n)$ descend vers $\ell$ : $u_n \leq \ell \leq v_n$.
:::

:::attention
L'écart ne suffit pas. $(-1)^n$ et $(-1)^n + \dfrac{1}{n}$ sont de plus en plus proches, et aucune ne converge.
:::

:::exemple titre="Une négociation"
La ville offre $900$ € par vélo, le fabricant en demande $1\,500$ €. À chaque tour, la ville monte d'un tiers de l'écart, le fabricant descend d'un sixième. Vers quel prix vont-ils ?

--- solution ---

1. Les offres montent, les demandes descendent. L'écart perd $\dfrac{1}{3} + \dfrac{1}{6} = \dfrac{1}{2}$ à chaque tour : il tend vers $0$. Les suites sont adjacentes.
2. À chaque tour, la ville bouge deux fois plus que le fabricant. Sur les $600$ € d'écart, elle en parcourt $400$.
3. Accord vers $1\,300$ €, et non au milieu.
:::

:::point id=P4 type=nombre reponse="400"
Soit $u_n = 3 - \dfrac{1}{n}$ et $v_n = 3 + \dfrac{3}{n}$, pour $n \geq 1$. Quel est le plus petit rang où leur écart ne dépasse pas $0{,}01$ ?
:::

## Comme un quant {#S6}

Trois réflexes, dans l'ordre. **Un sens et une barrière** : la suite converge, même si l'on ne sait pas vers quoi. **Un point fixe** : c'est là qu'elle va, si elle va quelque part. **Un écart** : c'est lui qui donne les dates.

Quand une suite n'est pas monotone, regarde un terme sur deux. $u_0 = 1$ et $u_{n+1} = \dfrac{1}{1 + u_n}$ donnent $1$ ; $0{,}5$ ; $0{,}667$ ; $0{,}6$ ; $0{,}625$. Un rang sur deux descend, l'autre monte, et l'écart fond : la limite est $\dfrac{\sqrt{5} - 1}{2} \approx 0{,}618$.

Une dernière question reste ouverte : une suite croissante dont les pas valent $\dfrac{1}{n}$ a-t-elle un plafond ? La réponse est au chapitre suivant.

:::resume
- Sens : signe de $u_{n+1} - u_n$ ; ou quotient comparé à $1$, seulement si les termes sont strictement positifs.
- Croissante et majorée, donc elle converge ; décroissante et minorée aussi. Un majorant n'est pas la limite.
- Règle $u_{n+1} = f(u_n)$ : si la suite converge et si $f$ est continue, sa limite vérifie $\ell = f(\ell)$. L'équation seule ne donne que des candidats.
- Règle $u_{n+1} = q\,u_n + b$ : $u_n = \ell + (u_0 - \ell)\,q^n$, avec $\ell = \dfrac{b}{1 - q}$. Elle converge si $-1 < q < 1$.
- Adjacentes : une monte, une descend, l'écart tend vers $0$ ; alors même limite, prise entre les deux.
:::

:::references
- [exo7-analyse] couvre : nombres réels, suites, limites et théorème de convergence, fonctions continues ; en français.
:::
