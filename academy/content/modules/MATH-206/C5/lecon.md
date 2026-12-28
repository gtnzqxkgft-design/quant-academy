## Écrire sans jamais s'arrêter {#S1}

:::presentation
Une station qui n'efface rien, une mémoire de deux gigaoctets, un bateau qui ne reviendra pas. Faut-il des calculs sans fin pour savoir si elle débordera ? Non. Dans ce chapitre, tu apprends à prouver qu'une suite a une limite sans la connaître, à prouver qu'une autre dépasse tout, et à coincer un nombre inconnu entre deux suites qui se referment.
:::

:::objectifs
- Trouver le sens de variation d'une suite, avec une différence ou un quotient.
- Majorer une somme dont le nombre de termes grandit.
- Démontrer et utiliser le théorème de la limite monotone.
- Distinguer un plafond, la borne supérieure et la limite.
- Prouver qu'un total dépasse n'importe quel nombre.
- Encadrer une limite par deux suites adjacentes, avec une erreur garantie.
:::

La station, ses réglages, la tempête, le lac, la batterie et le prix calculé sont des exemples fictifs.

La station a $2$ Go de mémoire. Deux réglages sont possibles. Le jour $n$, le réglage A écrit $\dfrac{1}{\sqrt{n}}$ Go, et le réglage B écrit $\dfrac{1}{n^2}$ Go. Dans les deux cas, on écrit chaque jour un peu moins que la veille, et la quantité quotidienne tend vers $0$.

:::definition id=def-total titre="Les totaux"
$A_n = 1 + \dfrac{1}{\sqrt{2}} + \dots + \dfrac{1}{\sqrt{n}}$ est le total écrit par A après $n$ jours. $B_n = 1 + \dfrac{1}{4} + \dots + \dfrac{1}{n^2}$ est le total écrit par B.
:::

Aucune des deux suites n'a de formule courte. Mais on passe très facilement d'un soir au suivant : $B_{n+1} = B_n + \dfrac{1}{(n + 1)^2}$.

A dépasse $2$ Go dès le troisième soir, avec $2{,}28$ Go, et $10$ Go le trente-troisième. B a écrit $1{,}55$ Go après $10$ jours, $1{,}63$ après $100$, $1{,}64$ après $1\,000$. Il semble se calmer. « Il semble » n'est pas une preuve : sur un disque de $1\,000$ Go, A semblerait tranquille pendant près de sept siècles, et déborderait au $250\,731$e jour.

## Ne jamais redescendre {#S2}

Pendant une tempête, la hauteur de neige contre la porte est $h_n = \dfrac{5^n}{n!}$ cm à l'heure $n$. Le nombre $n!$, lu « factorielle $n$ », est le produit $1 \times 2 \times \dots \times n$, et $0! = 1$. Les relevés montent : $1$ ; $5$ ; $12{,}5$ ; $20{,}8$ ; $26{,}0$. Pour savoir la suite, on ne les prolonge pas à l'œil, on regarde comment on passe d'une heure à la suivante :

$$\frac{h_{n+1}}{h_n} = \frac{5}{n + 1}$$

Ce facteur dépasse $1$ tant que $n < 4$, vaut $1$ pour $n = 4$, puis reste plus petit que $1$. La neige ne dépassera pas $26{,}1$ cm.

:::definition id=def-monotone titre="Croissante, décroissante, monotone"
Une suite $(u_n)$ est **croissante** si $u_{n+1} \geq u_n$ pour tout $n$, **décroissante** si $u_{n+1} \leq u_n$ pour tout $n$. Elle est **monotone** si elle est l'une ou l'autre. On ajoute « à partir du rang $N$ » si l'inégalité n'est vraie que pour $n \geq N$.
:::

Deux outils. La **différence** $u_{n+1} - u_n$ : on étudie son signe, et cela marche partout. Le **quotient** $\dfrac{u_{n+1}}{u_n}$ : on le compare à $1$, à condition que **tous les termes soient strictement positifs**. Il est commode avec les puissances et les factorielles.

:::exemple titre="Le lac sous la glace"
Le niveau d'un lac est $c_n = n^2 - 8n + 60$ cm le jour $n$. Dans quel sens varie-t-il ?

--- solution ---

1. $c_{n+1} = (n + 1)^2 - 8(n + 1) + 60 = n^2 - 6n + 53$.
2. $c_{n+1} - c_n = 2n - 7$.
3. C'est négatif pour $n \leq 3$ et positif pour $n \geq 4$ : la suite est croissante à partir du rang $4$.
:::

:::attention
Avec des termes négatifs, le quotient se trompe de sens. $-10$ ; $-12$ ; $-14{,}4$ : chaque terme est $1{,}2$ fois le précédent, et la suite est décroissante.
:::

:::point id=P1 type=nombre reponse="10"
À partir de quel rang la suite $u_n = n^2 - 20n + 130$ est-elle croissante ? Donne le plus petit.
:::

## Un plafond pour tous les jours {#S3}

:::definition id=def-majoree titre="Majorée, minorée, bornée"
Une suite $(u_n)$ est **majorée** s'il existe un réel $M$ tel que $u_n \leq M$ pour tout $n$. Elle est **minorée** s'il existe un réel $m$ tel que $u_n \geq m$ pour tout $n$. Elle est **bornée** si elle est les deux.
:::

L'ordre des mots compte : $M$ est choisi une fois, avant $n$. L'inégalité $A_n \leq n$ est vraie, et elle ne prouve pas que $(A_n)$ est majorée : $n$ change à chaque rang.

On veut prouver que $B_n \leq 2$. Par récurrence, cela coince. Si l'on sait seulement que $B_n \leq 2$, le lendemain donne $B_{n+1} \leq 2 + \dfrac{1}{(n + 1)^2}$, un cheveu au-dessus de $2$. Il faut comparer B à un réglage que l'on sait additionner.

Le réglage C écrit $\dfrac{1}{n(n + 1)}$ Go le jour $n$. Or $\dfrac{1}{k(k + 1)} = \dfrac{1}{k} - \dfrac{1}{k + 1}$. Quand on additionne, chaque nombre retiré est rendu juste après :

$$\left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \dots + \left(\frac{1}{n} - \frac{1}{n + 1}\right) = 1 - \frac{1}{n + 1}$$

:::propriete id=prop-plafond titre="B reste sous 2"
Pour tout $n \geq 1$, $B_n \leq 2 - \dfrac{1}{n}$.
:::

:::demonstration de=prop-plafond
**Idée.** Remplacer chaque jour par un nombre un peu plus grand, que l'on sait additionner.

1. Pour $k \geq 2$, $k^2 \geq k(k - 1)$, donc $\dfrac{1}{k^2} \leq \dfrac{1}{k(k - 1)} = \dfrac{1}{k - 1} - \dfrac{1}{k}$.
2. On additionne pour $k$ allant de $2$ à $n$ : à droite, il reste $1 - \dfrac{1}{n}$.
3. On ajoute le premier jour, qui vaut $1$ : $B_n \leq 2 - \dfrac{1}{n}$. Pour $n = 1$, on a l'égalité $1 = 1$.
:::

La récurrence fonctionne aussi, à condition de prouver cet énoncé **plus précis** : si $B_n \leq 2 - \dfrac{1}{n}$, alors $B_{n+1} \leq 2 - \dfrac{1}{n} + \dfrac{1}{n(n + 1)} = 2 - \dfrac{1}{n + 1}$. L'hypothèse dit combien de place il reste.

:::point id=P2 type=fraction reponse="1/2"
On donne $\dfrac{1}{(2k - 1)(2k + 1)} = \dfrac{1}{2}\left(\dfrac{1}{2k - 1} - \dfrac{1}{2k + 1}\right)$. Quel est le plus bas plafond des totaux $\dfrac{1}{1 \times 3} + \dfrac{1}{3 \times 5} + \dots + \dfrac{1}{(2n - 1)(2n + 1)}$ ?
:::

## Un plafond suffit {#S4}

:::propriete id=prop-monotone titre="Théorème de la limite monotone"
Toute suite croissante et majorée converge, vers la borne supérieure de l'ensemble de ses termes. Toute suite décroissante et minorée converge, vers la borne inférieure de l'ensemble de ses termes.
:::

:::demonstration de=prop-monotone
**Idée.** Un cheveu sous le plus bas des plafonds, un terme dépasse. Comme rien ne redescend, tous les suivants dépassent aussi.

1. Soit $(u_n)$ croissante et majorée. L'ensemble de ses termes n'est pas vide, et il est majoré : il a une borne supérieure $\ell$, d'après la propriété admise au chapitre *Le trou à la place de racine de 2*.
2. Soit $\varepsilon > 0$. $\ell - \varepsilon$ est plus petit que le plus petit des majorants : ce n'est pas un majorant. Il existe un rang $N$ tel que $u_N > \ell - \varepsilon$.
3. Soit $n \geq N$. La suite est croissante, donc $u_n \geq u_N > \ell - \varepsilon$.
4. $\ell$ majore tous les termes, donc $\ell - \varepsilon < u_n \leq \ell$.
5. La distance de $u_n$ à $\ell$ est au plus $\varepsilon$ dès le rang $N$ : $(u_n)$ tend vers $\ell$.
6. Si $(u_n)$ est décroissante et minorée, on applique ce qui précède à $(-u_n)$.
:::

$(B_n)$ est croissante et majorée par $2$ : elle converge. Le théorème ne donne pas sa limite. Il donne mieux qu'un nombre deviné : la certitude qu'il y a quelque chose à calculer.

Les deux hypothèses servent. $\sqrt{n}$ est croissante sans plafond, et s'enfuit. $(-1)^n$ a un plafond sans être croissante, et saute éternellement. Mais une suite peut converger sans être monotone : $1 + \left(-\dfrac{1}{2}\right)^n$ tend vers $1$ en sautant de part et d'autre.

:::exemple titre="Exister sans formule"
Soit $D_n = \dfrac{1}{1 \times 2} + \dfrac{1}{2 \times 4} + \dfrac{1}{3 \times 8} + \dots + \dfrac{1}{n \times 2^n}$. Montre que $(D_n)$ converge.

--- solution ---

1. $D_{n+1} - D_n = \dfrac{1}{(n + 1) \times 2^{n+1}} > 0$ : la suite est croissante.
2. $\dfrac{1}{k \times 2^k} \leq \dfrac{1}{2^k}$, donc $D_n \leq \dfrac{1}{2} + \dfrac{1}{4} + \dots + \dfrac{1}{2^n} = 1 - \dfrac{1}{2^n} < 1$.
3. Croissante et majorée par $1$, elle converge. Sa limite est comprise entre $D_1 = \dfrac{1}{2}$ et $1$.
:::

:::attention
Un plafond n'est pas la limite. $4 - \dfrac{6}{n + 2}$ est majorée par $5$, par $4{,}5$ et par $4$ ; elle tend vers $4$, le plus bas de tous. Et si tous les termes sont **strictement** inférieurs à $2$, on conclut seulement que la limite est inférieure **ou égale** à $2$ : c'est le cas d'égalité pour $2 - \dfrac{1}{n}$.
:::

En physique, un colis lâché d'un avion accélère, et l'air le freine de plus en plus. Sa vitesse augmente sans dépasser une certaine valeur : elle a donc une limite. L'équilibre entre le poids et le frottement donne ensuite sa valeur.

:::finance sans_donnees="exemple fictif : versements annuels inconnus, compris entre 0 et 100 €, taux de 5 %"
Une rente verse chaque année, pour toujours, un montant inconnu compris entre $0$ et $100$ €. Au taux de $5$ %, la valeur des $n$ premiers versements augmente avec $n$, et reste sous celle d'une rente éternelle de $100$ €, soit $\dfrac{100}{0{,}05} = 2\,000$ €. La valeur totale existe donc, sans que l'on connaisse les versements.
:::

:::point id=P3 type=nombre reponse="2"
$(u_n)$ est décroissante et, pour tout $n \geq 1$, $u_n \geq 2 - \dfrac{1}{n}$. Quel est le plus grand plancher que l'on puisse garantir pour sa limite ?
:::

## Sans plafond {#S5}

Le total de A n'a pas de formule. Mais on sait le **minorer**. Parmi les $n$ premiers jours, le plus maigre est le dernier, avec $\dfrac{1}{\sqrt{n}}$ Go. Donc

$$A_n \geq n \times \frac{1}{\sqrt{n}} = \sqrt{n}$$

Après $100$ jours, au moins $10$ Go. Après un million de jours, au moins $1\,000$ Go. Aucun disque ne suffit.

:::propriete id=prop-infini titre="Croissante et non majorée"
Toute suite croissante et non majorée tend vers $+\infty$.
:::

:::demonstration de=prop-infini
**Idée.** C'est la preuve précédente, sans plafond.

1. Soit $M$ un réel. $M$ n'est pas un majorant : il existe un rang $N$ tel que $u_N > M$.
2. Soit $n \geq N$. La suite est croissante, donc $u_n \geq u_N > M$.
3. $M$ était quelconque : la suite tend vers $+\infty$.
:::

Une suite croissante n'a donc que deux destins : converger, ou tendre vers $+\infty$. Sans « croissante », c'est faux. La suite qui vaut $n$ un rang sur deux, et $0$ les autres fois, n'est pas majorée et ne tend pas vers $+\infty$.

:::attention
« Ce que j'ajoute tend vers $0$ » ne dit rien du total. Le réglage qui écrit $\sqrt{n + 1} - \sqrt{n}$ Go le jour $n$ n'ajoute plus que $0{,}005$ Go au jour $9\,999$. Son total vaut $\sqrt{n + 1} - 1$ : déjà $99$ Go ce jour-là, et il tend vers $+\infty$.
:::

:::point id=P4 type=nombre reponse="200"
Le jour $n$, un réglage écrit $\dfrac{n}{n + 1}$ Go. Minore chaque jour par le plus maigre de tous. À partir de quel jour es-tu sûr d'avoir au moins $100$ Go ?
:::

## Deux suites qui se referment {#S6}

$(B_n)$ converge vers un nombre $\ell$. Lequel ? Pour $m > n$, la même chaîne donne $B_m - B_n \leq \dfrac{1}{n} - \dfrac{1}{m} \leq \dfrac{1}{n}$. Tout ce que B écrira après le jour $n$ tient dans $\dfrac{1}{n}$ Go. On pose $P_n = B_n + \dfrac{1}{n}$.

$$P_{n+1} - P_n = \frac{1}{(n + 1)^2} + \frac{1}{n + 1} - \frac{1}{n} = \frac{-1}{n(n + 1)^2} < 0$$

Le total monte, son plafond descend, et l'écart $\dfrac{1}{n}$ tend vers $0$.

:::definition id=def-adjacentes titre="Suites adjacentes"
Deux suites $(u_n)$ et $(v_n)$ sont **adjacentes** si l'une est croissante, l'autre décroissante, et si $v_n - u_n$ tend vers $0$.
:::

:::propriete id=prop-adjacentes titre="Théorème des suites adjacentes"
Deux suites adjacentes convergent vers la même limite $\ell$. Si $(u_n)$ est la croissante, alors $u_n \leq \ell \leq v_n$ pour tout $n$.
:::

:::demonstration de=prop-adjacentes
**Idée.** Chacune sert de barrière à l'autre.

1. Les suites partent du rang $1$. L'écart $v_n - u_n$ est décroissant. S'il était strictement négatif à un rang, il resterait ensuite au plus égal à cette valeur, et ne tendrait pas vers $0$. Donc $u_n \leq v_n$ pour tout $n$.
2. On en déduit $u_1 \leq u_n \leq v_n \leq v_1$. $(u_n)$ est croissante et majorée par $v_1$, $(v_n)$ est décroissante et minorée par $u_1$ : elles convergent, vers $\ell$ et $\ell'$.
3. La limite de $v_n - u_n$ est $\ell' - \ell$. C'est aussi $0$. Donc $\ell = \ell'$.
4. $\ell$ est la borne supérieure des $u_n$ et la borne inférieure des $v_n$ : $u_n \leq \ell \leq v_n$.
:::

Les trois conditions servent. $1 - \dfrac{1}{n}$ et $3 + \dfrac{1}{n}$ ont les bons sens, mais restent séparées. $n$ et $n + \dfrac{1}{n}$ se rapprochent, mais partent ensemble vers $+\infty$.

Annoncer $u_n$, c'est se tromper d'au plus $v_n - u_n$. Annoncer le milieu, c'est se tromper d'au plus la moitié. C'est une **erreur garantie**, que l'on connaît sans connaître $\ell$.

:::python
```python
n = 0
b = 0
ecart = 1
while ecart > 0.001:
    n = n + 1
    b = b + 1 / n**2
    ecart = 1 / n
print(n)
print(round(b, 6), round(b + ecart, 6))
```
```sortie
1000
1.643935 1.644935
```
:::

Le programme affiche six décimales. Deux seulement sont certaines, $1{,}64$ : ce sont celles que les deux bornes ont en commun depuis la gauche. Un cours voisin, sur les séries, donne la valeur exacte de cette limite.

:::point id=P5 type=nombre reponse="30"
$(u_n)$ et $(v_n)$ sont adjacentes, avec $v_n - u_n = \dfrac{9}{n^2}$. On annonce $u_n$ à la place de la limite. À partir de quel rang est-on sûr que l'erreur est au plus $0{,}01$ ?
:::

## Comme un quant {#S7}

**Resserrer la mâchoire.** $\dfrac{1}{k^2} \geq \dfrac{1}{k(k + 1)}$ donne un meilleur plancher : $B_n + \dfrac{1}{n + 1} \leq \ell \leq B_n + \dfrac{1}{n}$. La largeur tombe à $\dfrac{1}{n(n + 1)}$. Dix jours donnent $1{,}6406 \leq \ell \leq 1{,}6498$, et cent jours une erreur sous un dix-millième.

**De plus en plus petits, de plus en plus nombreux.** $u_n = \dfrac{1}{n + 1} + \dots + \dfrac{1}{2n}$ a $n$ termes qui tendent tous vers $0$. Elle est croissante, car $u_{n+1} - u_n = \dfrac{1}{2n + 1} - \dfrac{1}{2n + 2}$, et elle reste entre $\dfrac{1}{2}$ et $1$ : elle converge.

**Exister d'abord, calculer ensuite.** $\dfrac{5^n}{n!}$ est décroissante dès le rang $4$ et positive : elle a une limite $\ell$. On passe alors à la limite dans $h_{n+1} = \dfrac{5}{n + 1} \times h_n$, et $\ell = 0 \times \ell = 0$. Dans l'autre ordre, on calculerait avec un nombre qui n'existe peut-être pas.

**Deux moyennes.** Avec $a_{n+1} = \sqrt{a_n b_n}$ et $b_{n+1} = \dfrac{a_n + b_n}{2}$, partant de deux nombres strictement positifs avec $a_1 \leq b_1$, on obtient deux suites adjacentes : $b_{n+1} - a_{n+1} = \dfrac{\left(\sqrt{b_n} - \sqrt{a_n}\right)^2}{2} \geq 0$, et l'écart est au moins divisé par $2$ à chaque tour.

**Un prix qui monte.** Un calcul donne $97{,}2$ €, puis $98{,}1$ €, puis $98{,}3$ €, et l'on sait qu'il restera sous $100$ €. Le prix est entre $98{,}3$ et $100$ €. Pour garantir dix centimes, il faut un second calcul, qui descend vers le même prix.

:::resume
- Sens de variation : signe de $u_{n+1} - u_n$, ou quotient comparé à $1$ si tous les termes sont strictement positifs.
- Majorée : **un** nombre $M$, le même pour tous les rangs.
- Croissante et majorée : la suite converge, vers le plus bas de ses plafonds. Décroissante et minorée : elle converge aussi.
- Tous les termes sous $2$ : la limite est au plus $2$, pas mieux.
- Croissante et non majorée : elle tend vers $+\infty$.
- Adjacentes : l'une monte, l'autre descend, l'écart tend vers $0$. Même limite, coincée entre les deux, avec une erreur garantie.
- Ajouter des quantités qui tendent vers $0$ ne dit rien du total.
:::

:::references
- [exo7-analyse] couvre : suites, sens de variation, théorème de convergence des suites monotones, suites adjacentes ; en français.
:::
