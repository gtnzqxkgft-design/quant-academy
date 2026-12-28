## Additionner sans fin {#S1}

:::presentation
Des planches empilées au bord d'une table, sans colle : jusqu'où peuvent-elles dépasser ? La réponse est une somme sans fin. Dans ce chapitre, tu apprends à dire si une telle somme se fixe ou grandit sans limite, souvent sans la calculer. Les mêmes outils servent à la lumière entre deux vitres, à l'argent qui circule dans une ville, à une collection de figurines et à un contrat qui promet l'infini.
:::

:::objectifs
- Dire si une somme sans fin existe, en regardant ses sommes partielles.
- Calculer la somme d'une série géométrique, et ce qui manque quand on s'arrête.
- Ne plus confondre « les termes tendent vers $0$ » et « la série converge ».
- Juger une série d'après la puissance de $n$, ou en la comparant à une série connue, dans le bon sens.
- Employer la règle de d'Alembert, et savoir quand elle se tait.
:::

L'atelier, ses commandes, le contrat et la collection de ce chapitre sont des exemples fictifs.

Que vaut $1 - 1 + 1 - 1 + \dots$ ? En groupant $(1-1) + (1-1) + \dots$, on trouve $0$. En groupant $1 - (1-1) - (1-1) - \dots$, on trouve $1$. Une somme sans fin n'est pas une somme ordinaire : il faut dire ce que ce mot signifie.

:::definition id=def-serie titre="Série, somme partielle, somme"
Soit $a_1, a_2, a_3, \dots$ une suite de **termes**. La **somme partielle** $S_N$ additionne tous les termes jusqu'au rang $N$ inclus. La **série** $\sum a_n$ **converge** si $S_N$ tend vers un nombre $S$ quand $N$ tend vers $+\infty$. Ce nombre est sa **somme** : $S = \displaystyle\sum_{n=1}^{+\infty} a_n$. Sinon, la série **diverge**.
:::

Le premier rang n'est pas toujours $1$ : on le lit sous le $\Sigma$. Changer ou retirer un nombre fini de termes change la somme, mais pas le fait de converger. Pour $1 - 1 + 1 - 1 + \dots$, les sommes partielles valent $1, 0, 1, 0, \dots$ : pas de limite, donc pas de somme.

:::exemple titre="Une cascade"
Que vaut $\displaystyle\sum_{n=1}^{+\infty} \dfrac{1}{n(n+1)}$ ?

--- solution ---

1. $\dfrac{1}{n(n+1)} = \dfrac{1}{n} - \dfrac{1}{n+1}$.
2. $S_N = \left(1 - \dfrac{1}{2}\right) + \left(\dfrac{1}{2} - \dfrac{1}{3}\right) + \dots + \left(\dfrac{1}{N} - \dfrac{1}{N+1}\right) = 1 - \dfrac{1}{N+1}$.
3. $\dfrac{1}{N+1}$ tend vers $0$ : la série converge et sa somme est $1$.
:::

:::attention
Deux limites à ne pas confondre. Avec $S_N = \dfrac{4N}{N+1}$, le **total** tend vers $4$, et le **terme** $a_n = S_n - S_{n-1}$ tend vers $4 - 4 = 0$.
:::

:::point id=P1 type=nombre reponse="3"
Pour une série qui commence au rang $1$, on a $S_N = \dfrac{6N}{2N + 1}$. Que vaut sa somme ?
:::

## Multiplier toujours par le même nombre {#S2}

Une série est **géométrique** si chaque terme est le précédent multiplié par un même nombre $q$, sa **raison**. C'est la seule grande famille dont on connaît à chaque fois la somme.

:::propriete id=prop-geometrique titre="Série géométrique"
Soit $a \neq 0$. La série $\displaystyle\sum_{n \geq 0} a q^n$ converge si et seulement si $-1 < q < 1$. Alors
$$\displaystyle\sum_{n=0}^{+\infty} a q^n = \dfrac{a}{1 - q}, \qquad R_N = S - S_N = \dfrac{a q^{N+1}}{1 - q}.$$
$R_N$ est le **reste** : ce qui manque après le rang $N$.
:::

:::demonstration de=prop-geometrique
Idée : la somme finie est connue, il ne reste qu'à voir ce que devient $q^{N+1}$.

1. Pour $q \neq 1$, on sait que $1 + q + \dots + q^N = \dfrac{1 - q^{N+1}}{1 - q}$. Donc $S_N = \dfrac{a(1 - q^{N+1})}{1 - q}$.
2. Si $-1 < q < 1$, alors $q^{N+1}$ tend vers $0$ : $S_N$ tend vers $\dfrac{a}{1 - q}$.
3. La différence $S - S_N$ vaut $\dfrac{a - a(1 - q^{N+1})}{1 - q} = \dfrac{a q^{N+1}}{1 - q}$.
4. Si $q \geq 1$ ou $q \leq -1$, les termes $a q^n$ ne tendent pas vers $0$. Or, si $S_N$ avait une limite $S$, le terme $S_N - S_{N-1}$ tendrait vers $S - S = 0$. La série diverge.
:::

En pratique : **premier terme additionné, divisé par $1 - q$**. Cela marche quel que soit le rang de départ, et cela donne aussi le reste.

:::exemple titre="La lumière entre deux vitres"
Chaque vitre laisse passer $90$ % de la lumière et renvoie $10$ %. Quelle part traverse les deux ?

--- solution ---

1. Passage direct : $0{,}9 \times 0{,}9 = 0{,}81$.
2. Chaque aller-retour entre les vitres multiplie la lumière par $0{,}1 \times 0{,}1 = 0{,}01$.
3. Total : $0{,}81(1 + 0{,}01 + 0{,}01^2 + \dots) = \dfrac{0{,}81}{0{,}99} \approx 0{,}818$, soit $81{,}8$ %.
:::

:::exemple titre="Une raison négative"
Un chariot avance de $12$ m, recule de $6$ m, avance de $3$ m, et ainsi de suite. Où finit-il ?

--- solution ---

1. $a = 12$ et $q = -\dfrac{1}{2}$, qui est bien entre $-1$ et $1$.
2. $\dfrac{12}{1 + \frac{1}{2}} = 8$ m. Contrôle : ses positions sont $12$, $6$, $9$, $7{,}5$, $8{,}25$.
:::

:::attention
Avec $q = 2$, la formule donnerait $1 + 2 + 4 + \dots = -1$. Sans la condition $-1 < q < 1$, elle ne veut rien dire.
:::

:::finance sans_donnees="modèle simplifié, nombres fictifs"
Un visiteur dépense $1$ € en ville. Si chacun redépense sur place $80$ % de ce qu'il reçoit, l'activité créée vaut $1 + 0{,}8 + 0{,}64 + \dots = \dfrac{1}{0{,}2} = 5$ €. Après trois achats, on n'en a que $2{,}44$ €. Le résultat dépend énormément de $q$ : avec $50$ %, le total n'est plus que de $2$ €.
:::

:::point id=P2 type=nombre reponse="0.75"
On calcule $\displaystyle\sum_{n=0}^{+\infty} 9 \times \left(\dfrac{1}{4}\right)^n$, mais on ne garde que les deux premiers termes. Combien manque-t-il ?
:::

## Des morceaux qui fondent, un total qui monte {#S3}

:::propriete id=prop-terme-nul titre="La limite des termes"
Si $\sum a_n$ converge, alors $a_n$ tend vers $0$. Donc, si $a_n$ ne tend **pas** vers $0$, la série diverge. La réciproque est fausse : $\sum \dfrac{1}{n}$ diverge.
:::

:::demonstration de=prop-terme-nul
Idée : un terme est la différence de deux totaux ; pour $\sum \dfrac{1}{n}$, on regroupe par paquets.

1. $a_n = S_n - S_{n-1}$. Si $S_n$ tend vers $S$, alors $S_{n-1}$ aussi, et $a_n$ tend vers $S - S = 0$.
2. Dans $1 + \dfrac{1}{2} + \dfrac{1}{3} + \dots$, le paquet $\dfrac{1}{3} + \dfrac{1}{4}$ dépasse $2 \times \dfrac{1}{4} = \dfrac{1}{2}$.
3. Le paquet de $\dfrac{1}{5}$ à $\dfrac{1}{8}$ dépasse $4 \times \dfrac{1}{8} = \dfrac{1}{2}$. Celui de $\dfrac{1}{9}$ à $\dfrac{1}{16}$ dépasse $8 \times \dfrac{1}{16} = \dfrac{1}{2}$, et ainsi de suite.
4. On ajoute au moins $\dfrac{1}{2}$ autant de fois qu'on veut : $S_N$ dépasse n'importe quel nombre.
:::

Cette série s'appelle la série **harmonique**. Elle grandit avec une lenteur extrême, comme $\ln N$ : après $10\,000$ termes, elle ne vaut que $9{,}79$. La pile de planches dépasse de la moitié de cette somme. Il faut $4$ planches pour une longueur, $31$ pour deux, $227$ pour trois : à chaque fois, environ $e^2 \approx 7{,}4$ fois plus.

:::python
```python
pile = 0
longueur = 1
for n in range(1, 1001):
    pile = pile + 1 / (2 * n)
    if pile > longueur:
        print(longueur, n)
        longueur = longueur + 1
```
```sortie
1 4
2 31
3 227
```
:::

:::propriete id=prop-riemann titre="Séries de Riemann"
La série $\displaystyle\sum \dfrac{1}{n^p}$ converge si $p > 1$ et diverge si $p \leq 1$.
:::

:::demonstration de=prop-riemann
Idée : dessiner des barres de largeur $1$ et de hauteur $\dfrac{1}{n^p}$, et les comparer à l'aire sous $\dfrac{1}{x^p}$.

1. Soit $p > 0$. La fonction $\dfrac{1}{x^p}$ descend. Entre $n - 1$ et $n$, elle est au-dessus de $\dfrac{1}{n^p}$ ; entre $n$ et $n + 1$, elle est au-dessous.
2. Donc $\int_1^{N+1} \dfrac{\mathrm{d}x}{x^p} \leq S_N \leq 1 + \int_1^{N} \dfrac{\mathrm{d}x}{x^p}$.
3. Si $p > 1$, l'aire de $1$ à l'infini est finie : $S_N$ est croissante et majorée, donc elle converge.
4. Si $0 < p \leq 1$, l'aire dépasse tout nombre, et $S_N$ aussi. Si $p \leq 0$, les termes ne tendent pas vers $0$.
:::

:::exemple titre="Combien manque-t-il ?"
On remplace $\displaystyle\sum_{n=1}^{+\infty} \dfrac{1}{n^2}$ par ses $100$ premiers termes. Quelle est l'erreur ?

--- solution ---

1. Les barres suivantes tiennent sous la courbe à partir de $x = 100$ : il manque au plus $\int_{100}^{+\infty} \dfrac{\mathrm{d}x}{x^2} = \dfrac{1}{100}$.
2. Elles couvrent aussi l'aire à partir de $x = 101$ : il manque au moins $\dfrac{1}{101}$.
3. L'erreur est donc entre $0{,}0099$ et $0{,}01$. La valeur exacte de la somme est $\dfrac{\pi^2}{6} \approx 1{,}6449$ : on l'admet, elle s'obtient par un tout autre chemin.
:::

:::attention
Le reste n'est pas le premier terme oublié. Après $100$ termes de $\sum \dfrac{1}{n^2}$, le suivant vaut environ $0{,}0001$, mais il manque près de $0{,}01$ : cent fois plus.
:::

:::point id=P3 type=fraction reponse="1/2"
On additionne $\dfrac{1}{101} + \dfrac{1}{102} + \dots + \dfrac{1}{200}$. En remplaçant chaque terme par le plus petit, quel total minimal obtient-on ?
:::

## Comparer à une série connue {#S4}

La plupart des séries n'ont pas de formule. On les compare à une géométrique ou à une série de Riemann.

:::propriete id=prop-comparaison titre="Comparaison de séries à termes positifs"
On suppose $0 \leq a_n \leq b_n$, au moins à partir d'un certain rang. Si $\sum b_n$ converge, alors $\sum a_n$ converge. Si $\sum a_n$ diverge, alors $\sum b_n$ diverge. De plus, pour des termes strictement positifs, si $\dfrac{a_n}{b_n}$ tend vers un nombre **strictement positif**, les deux séries convergent toutes les deux, ou divergent toutes les deux.
:::

:::demonstration de=prop-comparaison
Idée : des termes positifs donnent des sommes partielles croissantes ; il ne manque qu'un plafond.

1. Oublions les premiers termes : ils ne changent pas le fait de converger. Les sommes partielles de $\sum a_n$ montent et restent sous celles de $\sum b_n$.
2. Si $\sum b_n$ converge, sa somme est un plafond pour les sommes partielles de $\sum a_n$ : croissantes et majorées, elles convergent.
3. Si $\sum a_n$ diverge, ses sommes partielles dépassent tout nombre. Celles de $\sum b_n$, plus grandes, aussi.
4. Si $\dfrac{a_n}{b_n}$ tend vers $c > 0$, alors à partir d'un rang $\dfrac{c}{2} b_n \leq a_n \leq 2c\, b_n$. On applique les points 2 et 3.
:::

:::exemple titre="Garder le plus gros morceau"
Les séries $\displaystyle\sum \dfrac{n+1}{n^3+2}$ et $\displaystyle\sum \dfrac{1}{\sqrt{n}+1}$ convergent-elles ?

--- solution ---

1. $\dfrac{n+1}{n^3+2}$ se comporte comme $\dfrac{n}{n^3} = \dfrac{1}{n^2}$ : le quotient des deux tend vers $1$. L'exposant $2$ dépasse $1$ : elle converge.
2. $\dfrac{1}{\sqrt{n}+1}$ se comporte comme $\dfrac{1}{n^{0{,}5}}$. L'exposant $0{,}5$ ne dépasse pas $1$ : elle diverge.
:::

:::attention
Être **sous** une série qui diverge ne prouve rien. $\dfrac{1}{n^2}$ et $\dfrac{1}{2n}$ sont toutes les deux sous $\dfrac{1}{n}$ : la première série converge, la seconde diverge.
:::

:::propriete id=prop-absolue titre="Convergence absolue"
Si $\sum \lvert a_n \rvert$ converge, on dit que $\sum a_n$ **converge absolument**, et alors $\sum a_n$ converge.
:::

:::demonstration de=prop-absolue
Idée : ajouter $\lvert a_n \rvert$ pour rendre les termes positifs.

1. À chaque rang, $0 \leq a_n + \lvert a_n \rvert \leq 2\lvert a_n \rvert$.
2. $\sum 2\lvert a_n \rvert$ converge, donc $\sum (a_n + \lvert a_n \rvert)$ converge par comparaison.
3. $\sum a_n$ est la différence de deux séries qui convergent : elle converge.
:::

Ainsi $\sum \dfrac{(-1)^n}{n^2}$ converge. Pour $1 - \dfrac{1}{2} + \dfrac{1}{3} - \dots$, ce théorème se tait, car sans les signes on retrouve l'harmonique. Le chapitre *Séries entières* donnera l'outil.

:::point id=P4 type=nombre reponse="2"
Quel est le plus petit entier $k$ pour lequel $\displaystyle\sum \dfrac{\sqrt{n}}{n^k + 1}$ converge ?
:::

## Le quotient décide {#S5}

Rappel : $n! = n \times (n-1) \times \dots \times 1$ et $0! = 1$. Donc $\dfrac{(n+1)!}{n!} = n + 1$.

Les termes $\dfrac{10^n}{n!}$ valent $10$, $50$, $167$, $417$… et montent jusqu'à $2\,756$, aux rangs $9$ et $10$. Puis ils fondent : $41$ au rang $20$, moins de $0{,}004$ au rang $30$. Pour passer au rang $n + 1$, on multiplie par $\dfrac{10}{n+1}$. C'est ce quotient qu'il faut regarder.

:::propriete id=prop-dalembert titre="Règle de d'Alembert"
On suppose les termes non nuls, et que $\left\lvert \dfrac{a_{n+1}}{a_n} \right\rvert$ tend vers $L$. Si $L < 1$, la série converge absolument. Si $L > 1$ (ou si le quotient tend vers $+\infty$), elle diverge. Si $L = 1$, la règle ne dit rien.
:::

:::demonstration de=prop-dalembert
Idée : à partir d'un rang, les termes passent sous une suite géométrique.

1. Cas $L < 1$. On choisit $q$ entre $L$ et $1$. À partir d'un rang $m$, le quotient reste sous $q$.
2. Alors $\lvert a_{m+1} \rvert \leq q\lvert a_m \rvert$, puis $\lvert a_{m+2} \rvert \leq q^2\lvert a_m \rvert$, et ainsi de suite.
3. La série $\sum q^k \lvert a_m \rvert$ est géométrique, avec $0 < q < 1$ : elle converge. Par comparaison, $\sum \lvert a_n \rvert$ converge.
4. Cas $L > 1$. À partir d'un rang, chaque terme est plus grand que le précédent en valeur absolue : ils ne tendent pas vers $0$, la série diverge.
:::

:::exemple titre="Puissance contre puissance"
Que font $\displaystyle\sum \dfrac{n^2}{3^n}$, $\displaystyle\sum \dfrac{3^n}{n^2}$ et $\displaystyle\sum \dfrac{n!}{10^n}$ ?

--- solution ---

1. $\dfrac{(n+1)^2}{n^2} \times \dfrac{3^n}{3^{n+1}}$ tend vers $\dfrac{1}{3}$ : la première converge.
2. Pour la deuxième, le quotient tend vers $3$ : elle diverge.
3. Pour la troisième, il vaut $\dfrac{n+1}{10}$ et dépasse tout nombre : elle diverge, même si ses termes commencent par diminuer.
:::

:::attention
Deux confusions. Quand $L = 1$, tout est possible : $\sum \dfrac{1}{n}$ diverge, $\sum \dfrac{1}{n^2}$ converge, et leurs quotients tendent vers $1$. Et $L$ n'est pas la somme : pour $\sum \dfrac{n}{3^n}$, $L = \dfrac{1}{3}$, mais les trois premiers termes font déjà $\dfrac{2}{3}$.
:::

:::point id=P5 type=fraction reponse="4/5"
Pour $\displaystyle\sum \dfrac{n \times 4^n}{5^n}$, vers quoi tend le quotient de deux termes voisins $\dfrac{a_{n+1}}{a_n}$ ?
:::

## Comme un quant {#S6}

Devant une série, quatre questions, dans l'ordre. **Les termes tendent-ils vers $0$ ?** Sinon, c'est fini : elle diverge. **Est-elle géométrique, ou en cascade ?** Alors on calcule. **Y a-t-il des puissances $q^n$ ou des factorielles ?** D'Alembert. **Sinon**, on garde le plus gros morceau et on compare à $\dfrac{1}{n^p}$.

Un total infini peut être inutile. Un contrat verse $\dfrac{100}{n}$ € le jour $n$ : au bout d'un an, on a touché $648$ €, et il faut presque $34$ ans pour en toucher $1\,000$. À l'inverse, retirer peu de termes peut tout changer : la série harmonique privée des nombres qui contiennent un $9$ converge, sous $80$.

Enfin, une règle parle de ce qu'elle dit, pas plus. $\displaystyle\sum \dfrac{1}{n^{1 + 1/n}}$ a un exposant plus grand que $1$ à chaque rang, et elle diverge : l'exposant n'est pas fixe, et $n^{1/n}$ tend vers $1$.

:::resume
- $S_N$ : tous les termes jusqu'au rang $N$ inclus. La série converge si $S_N$ tend vers un nombre, sa somme.
- Géométrique, avec $-1 < q < 1$ : somme $= \dfrac{\text{premier terme}}{1 - q}$ ; reste $= \dfrac{\text{premier terme oublié}}{1 - q}$.
- Termes qui ne tendent pas vers $0$ : elle diverge. Termes qui tendent vers $0$ : on ne sait rien encore.
- $\sum \dfrac{1}{n^p}$ converge si $p > 1$, diverge si $p \leq 1$.
- Termes positifs : sous une série qui converge, elle converge ; au-dessus d'une série qui diverge, elle diverge.
- Signes mêlés : si $\sum \lvert a_n \rvert$ converge, $\sum a_n$ converge.
- D'Alembert : $L < 1$ converge, $L > 1$ diverge, $L = 1$ ne dit rien.
:::

:::references
- [mit-18-01sc] couvre : séries, critère de comparaison, critère du quotient et séries de Taylor ; en anglais.
- [exo7-analyse] couvre : limites de suites et intégrales impropres, pour revoir les deux outils employés ici ; en français.
:::
