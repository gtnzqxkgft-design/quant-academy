## Le saut {#S1}

:::presentation
Certaines choses changent sans à-coups : une altitude, une température, un impôt. D'autres sautent : un tarif de parking, un nombre entier. Dans ce chapitre, tu apprends à reconnaître un saut, à boucher un trou, à repérer les murs et les paliers d'une courbe. Puis tu récoltes : une fonction continue qui change de signe s'annule forcément. Avec cette seule idée, on prouve qu'une équation a une solution, on l'enferme d'aussi près que voulu, et l'on calcule le rendement d'une obligation.
:::

:::objectifs
- Calculer une limite à gauche, une limite à droite, et décider si une fonction est continue.
- Lire la définition avec $\varepsilon$ et $\delta$ comme une tolérance et un réglage.
- Boucher un trou en factorisant, et reconnaître un mur.
- Trouver les asymptotes verticales et horizontales d'une courbe.
- Prouver qu'une équation a une solution, puis l'approcher avec une erreur garantie.
:::

Le barème de l'impôt sur les sociétés est réel. Le parking, l'atelier, les transporteurs, les titres et la coureuse sont des exemples fictifs.

Un parking facture $1$ € plus $0{,}02$ € par minute jusqu'à $60$ minutes comprises, puis $2$ € plus $0{,}05$ € par minute, comptées depuis le début. Juste avant une heure, on paie presque $2{,}20$ €. Juste après, un peu plus de $5$ €. En un même point, le prix s'approche de deux valeurs différentes selon le côté d'où l'on vient.

:::definition id=def-gauche-droite titre="Limite à gauche, limite à droite"
La **limite à gauche** de $f$ en $a$ est la limite obtenue avec des $x$ plus petits que $a$. La **limite à droite** s'obtient avec des $x$ plus grands. Si les deux existent et sont égales, leur valeur commune est la limite de $f$ en $a$. On écrit $x \to a^-$ et $x \to a^+$.
:::

La limite ne regarde jamais le point $a$ lui-même. Si $f(x) = 2x + 1$ partout, sauf $f(3) = 4$, la limite en $3$ est $7$, pas $4$.

:::definition id=def-continue titre="Fonction continue"
$f$ est **continue en** $a$ si $f(a)$ existe, si la limite de $f$ en $a$ existe, et si les deux sont égales. $f$ est continue sur un intervalle si elle l'est en chacun de ses points.
:::

Les polynômes, les racines, l'exponentielle, le logarithme et la valeur absolue sont continus là où ils existent. Une somme, un produit, une composée de fonctions continues le sont aussi, ainsi qu'un quotient là où le dénominateur ne s'annule pas. Une pointe n'est pas un saut : $\lvert x \rvert$ est continue en $0$.

:::exemple titre="Recoller deux morceaux"
Soit $f(x) = 2x + k$ pour $x < 3$ et $f(x) = x^2 + 1$ pour $x \geq 3$. Quelle valeur de $k$ rend $f$ continue ?

--- solution ---

1. Limite à gauche en $3$ : $2 \times 3 + k = 6 + k$.
2. Limite à droite et valeur en $3$ : $3^2 + 1 = 10$.
3. $6 + k = 10$ donne $k = 4$. En dehors de $3$, chaque morceau est continu.
:::

:::finance faits="is_taux_reduit_pct,is_taux_normal_pct,is_plafond_taux_reduit_eur"
Une société qui remplit les conditions du taux réduit paie $15$ % sur ses $42\,500$ premiers euros de bénéfice et $25$ % sur ce qui dépasse. L'impôt vaut $0{,}15\,b$ jusqu'à $42\,500$ €, puis $6\,375 + 0{,}25\,(b - 42\,500)$. En $42\,500$, les deux formules donnent $6\,375$ € : l'impôt est continu. C'est le taux qui saute. Un euro de bénéfice de plus coûte $0{,}25$ € d'impôt, jamais des milliers.
:::

:::point id=P1 type=nombre reponse="4"
Soit $f(x) = 10 - x^2$ pour $x < 3$ et $f(x) = 4x - 7$ pour $x \geq 3$. De combien $f$ saute-t-elle en $3$, de la gauche vers la droite ?
:::

## Un réglage, une tolérance {#S2}

Une plaque carrée doit faire $9$ dm², à $0{,}61$ près. De combien peut-on se tromper sur le côté, réglé à $3$ dm ? Avec $0{,}1$ d'erreur, l'aire reste entre $8{,}41$ et $9{,}61$ : c'est accepté. Le client choisit la tolérance sur le résultat, l'atelier répond par une précision sur le réglage.

:::definition id=def-eps-delta titre="Limite en un point, avec ε et δ"
$f$ tend vers $\ell$ quand $x$ tend vers $a$ si, **pour toute** tolérance $\varepsilon > 0$, **il existe** une précision $\delta > 0$ telle que, **pour tout** $x \neq a$ à moins de $\delta$ de $a$, $\lvert f(x) - \ell \rvert \leq \varepsilon$. On écrit $\lim_{x \to a} f(x) = \ell$.
:::

C'est la phrase des suites, avec une précision $\delta$ à la place du rang $N$. Pour les suites, on allait assez **loin** ; ici, on va assez **près**.

:::propriete id=prop-affine titre="Une droite est continue"
Toute fonction $f(x) = mx + p$ est continue en tout point $a$.
:::

:::demonstration de=prop-affine
**Idée.** Une droite grossit les écarts toujours du même facteur, $\lvert m \rvert$.

1. $f(x) - f(a) = (mx + p) - (ma + p) = m(x - a)$.
2. Si $m = 0$, l'écart est nul : tout $\delta$ convient.
3. Sinon, on se donne $\varepsilon > 0$ et l'on choisit $\delta = \dfrac{\varepsilon}{\lvert m \rvert}$. Si $\lvert x - a \rvert \leq \delta$, alors $\lvert f(x) - f(a) \rvert = \lvert m \rvert \times \lvert x - a \rvert \leq \varepsilon$.
:::

Quand la courbe n'est pas une droite, les deux côtés ne se valent pas. Pour rester à $1$ près de $4$, $x^2$ accepte $x$ entre $1{,}73$ et $2{,}24$ : on peut s'écarter de $2$ de $0{,}27$ à gauche, de $0{,}24$ à droite. On garde le plus petit des deux.

La fonction $\dfrac{x^2 - 9}{x - 3}$ n'a pas de valeur en $3$. Mais elle vaut $5{,}99$ en $2{,}99$ et $6{,}01$ en $3{,}01$ : elle a une limite. Il manque un seul point.

:::exemple titre="Boucher un trou"
Trouve la limite de $\dfrac{x^2 - 9}{x - 3}$ en $3$.

--- solution ---

1. $x^2 - 9 = (x - 3)(x + 3)$.
2. Pour $x \neq 3$, on simplifie par $x - 3$, qui n'est pas nul : il reste $x + 3$.
3. $x + 3$ tend vers $6$.
:::

:::attention
Un trou, c'est quand le haut et le bas s'annulent ensemble. Si seul le bas s'annule, c'est un mur : $\dfrac{x - 1}{x^2 - 1}$ a un trou en $1$, où sa limite vaut $\dfrac{1}{2}$, et un mur en $-1$. Et $\dfrac{0}{0}$ ne vaut ni $0$ ni $1$ : il faut calculer.
:::

En physique, presque tout varie sans saut. Une exception célèbre : la chaleur reçue par un bloc de glace, en fonction de sa température, saute à $0$ °C, parce que la glace fond sans se réchauffer.

:::point id=P2 type=expression variables=m reponse="m/8"
On veut que $8x - 3$ reste à une distance d'au plus $m$ de $13$. À quelle distance de $2$, au plus, $x$ doit-il rester ? Réponds en fonction de `m`.
:::

## Vers l'infini {#S3}

Pour $f(x) = \dfrac{2x - 1}{x - 3}$, on trouve $f(3{,}001) = 5\,002$ et $f(2{,}999) = -4\,998$. Près de $3$, les valeurs dépassent tout nombre. Très loin, elles s'approchent de $2$.

:::definition id=def-infinie titre="Limite infinie en un point"
$f$ tend vers $+\infty$ quand $x$ tend vers $a$ par la droite si, pour tout plancher $A$, il existe $\delta > 0$ tel que $f(x) \geq A$ pour tout $x$ entre $a$ et $a + \delta$, $a$ exclu. On définit de même la limite à gauche, et la limite $-\infty$ avec un plafond.
:::

Quand le bas tend vers $0$ et que le haut tend vers un nombre non nul, le quotient part à l'infini. Le signe se lit dans deux questions : quel est le signe du haut ? quel est le signe du bas, **de ce côté** ?

:::definition id=def-asymptotes titre="Asymptotes"
La droite $x = a$ est **asymptote verticale** à la courbe de $f$ si $f$ tend vers $+\infty$ ou $-\infty$ en $a$, d'un côté au moins. La droite $y = \ell$ est **asymptote horizontale** si $f(x)$ tend vers $\ell$ quand $x$ tend vers $+\infty$ ou $-\infty$.
:::

:::exemple titre="Toutes les asymptotes"
Trouve les asymptotes de la courbe de $f(x) = \dfrac{5 - 2x^2}{x^2 - x - 6}$.

--- solution ---

1. $x^2 - x - 6 = (x + 2)(x - 3)$ s'annule en $-2$ et en $3$. Le haut y vaut $-3$ et $-13$ : il n'est pas nul. Deux asymptotes verticales : $x = -2$ et $x = 3$.
2. En factorisant $x^2$ : $\dfrac{5/x^2 - 2}{1 - 1/x - 6/x^2}$ tend vers $-2$. Asymptote horizontale : $y = -2$.
3. À droite de $3$, le haut est négatif et le bas positif : $f$ tend vers $-\infty$.
:::

:::attention
Une courbe peut couper son asymptote horizontale, même une infinité de fois. $2 + \dfrac{x}{x^2 + 1}$ vaut $2$ en $0$ et tend pourtant vers $2$ à l'infini. L'asymptote ne parle que de ce qui se passe très loin.
:::

:::finance sans_donnees="exemple fictif : un titre qui verse 3 € par an pour toujours"
Un titre qui verse $3$ € par an, pour toujours, vaut $\dfrac{3}{r}$ quand le taux est $r$. À $4$ %, il vaut $75$ € ; à $1$ %, $300$ €. Quand $r$ tend vers $0$ par le haut, son prix tend vers $+\infty$ : la droite $r = 0$ est une asymptote verticale. Près d'elle, une petite baisse de taux fait bondir le prix.
:::

:::point id=P3 type=droite reponse="y = 7/2"
Donne l'équation de l'asymptote horizontale de la courbe de $\dfrac{7x^2 - x}{2x^2 + 5}$.
:::

## Forcément une solution {#S4}

Une randonneuse part de $400$ m d'altitude et arrive à $1\,100$ m. Elle est forcément passée par $700$ m, au moins une fois : l'altitude ne saute pas.

:::propriete id=prop-tvi titre="Théorème des valeurs intermédiaires" admis="exo7-analyse"
Si $f$ est continue sur $[a \, ; b]$, elle prend au moins une fois toute valeur comprise entre $f(a)$ et $f(b)$. En particulier, si $f(a)$ et $f(b)$ sont de signes contraires, l'équation $f(x) = 0$ a au moins une solution entre $a$ et $b$.
:::

Le théorème dit « au moins une ». Si, en plus, $f$ est croissante, il y en a exactement une, car une fonction qui monte toujours ne repasse pas par la même hauteur.

:::exemple titre="Prouver sans résoudre"
Montre que $x^3 + x = 1$ a une solution entre $0$ et $1$.

--- solution ---

1. On pose $f(x) = x^3 + x - 1$, continue car c'est un polynôme.
2. $f(0) = -1$ et $f(1) = 1$ sont de signes contraires.
3. $f$ s'annule donc entre $0$ et $1$. Comme $f$ est croissante, cette solution est unique.
:::

:::attention
Sans la continuité, tout s'effondre : $\dfrac{1}{x}$ vaut $-1$ en $-1$ et $1$ en $1$, et ne s'annule jamais. Et deux valeurs de même signe ne prouvent pas l'absence de solution : $x^2 - 1$ est positif en $-2$ et en $2$.
:::

Une fois la solution enfermée, on coupe l'intervalle en deux. Le signe au milieu dit quelle moitié garder. On recommence : c'est la **dichotomie**.

:::propriete id=prop-dichotomie titre="Erreur de la dichotomie"
En partant d'un intervalle de longueur $L$, après $n$ coupes, la solution est enfermée dans un intervalle de longueur $\dfrac{L}{2^n}$.
:::

:::demonstration de=prop-dichotomie
**Idée.** Oublier la fonction et suivre seulement la longueur.

1. Une coupe au milieu donne deux moitiés de longueur $\dfrac{L}{2}$. Le signe au milieu désigne une moitié où le théorème des valeurs intermédiaires s'applique encore : la solution y est.
2. Chaque coupe divise de nouveau la longueur par $2$ : $\dfrac{L}{4}$, $\dfrac{L}{8}$, et $\dfrac{L}{2^n}$ après $n$ coupes.
3. La solution est dans cet intervalle : en donnant n'importe lequel de ses points, on se trompe de moins de $\dfrac{L}{2^n}$.
:::

:::python
```python
a = 0
b = 1
for i in range(10):
    m = (a + b) / 2
    if m**3 + m - 1 < 0:
        a = m
    else:
        b = m
print(a, b)
```
```sortie
0.681640625 0.6826171875
```
:::

Dix coupes donnent une longueur de $\dfrac{1}{1\,024}$, moins d'un millième. On cherche un mot dans un dictionnaire, un nombre dans une liste triée, de la même façon.

Une obligation fictive verse $6$ € par an pendant trois ans, puis rembourse $100$ €. À $5$ %, elle vaut $102{,}72$ € ; à $9$ %, $92{,}41$ €. Le marché l'échange à $98$ €. Le prix varie sans saut avec le taux : un taux entre $5$ et $9$ % donne donc exactement ce prix. La dichotomie le trouve : $6{,}76$ %. C'est ainsi que l'on calcule un rendement.

:::point id=P4 type=nombre reponse="7"
Une solution est enfermée dans un intervalle de longueur $4$. Combien de coupes en deux faut-il pour une longueur d'au plus $0{,}05$ ?
:::

## Comme un quant {#S5}

**Couper en deux.** Pour trouver un entier parmi un million avec des questions à réponse oui ou non, vingt questions suffisent, car $2^{20} = 1\,048\,576$. Doubler le nombre de cas ne coûte qu'une question de plus.

**Étudier une différence.** Pour prouver que deux quantités sont égales quelque part, on suit leur différence et l'on cherche un changement de signe. À chaque instant, deux points opposés de l'équateur ont la même température : en faisant un demi-tour, l'écart entre un point et son opposé change de signe. De même, une fonction continue qui transforme $[0 \, ; 1]$ en des nombres de $[0 \, ; 1]$ laisse au moins un nombre en place, car $f(x) - x$ est positif ou nul en $0$, négatif ou nul en $1$.

**Moyenne et continuité.** Une coureuse fait $10$ km en $40$ minutes. Il existe forcément un kilomètre, commençant en un certain point, couru en exactement $4$ minutes : la durée du kilomètre qui commence au point $x$ varie sans saut, et elle est tantôt au-dessus, tantôt au-dessous de sa moyenne.

:::resume
- La limite en $a$ existe si les limites à gauche et à droite sont égales. La valeur $f(a)$ n'y joue aucun rôle.
- Continue en $a$ : la limite existe et vaut $f(a)$.
- Avec $\varepsilon$ et $\delta$ : le client fixe la tolérance sur le résultat, on répond par une précision sur le réglage.
- $\dfrac{0}{0}$ : factoriser et simplifier. Bas nul, haut non nul : asymptote verticale, et l'on cherche les signes.
- Continue et de signes contraires aux deux bouts : elle s'annule au moins une fois.
- Dichotomie : après $n$ coupes, l'erreur est au plus $\dfrac{L}{2^n}$.
:::

:::references
- [exo7-analyse] couvre : limites de fonctions, continuité, théorème des valeurs intermédiaires et dichotomie ; en français.
- [mit-18-01] couvre : limites, continuité et asymptotes, en vidéo ; en anglais.
- [openstax-finance] couvre : prix et rendement d'une obligation ; en anglais.
:::
