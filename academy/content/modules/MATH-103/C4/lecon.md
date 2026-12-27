## Les briques {#S1}

:::presentation
Calculer une dérivée par la définition prend cinq lignes. Dans ce chapitre, tu démontres une fois pour toutes quelques règles, puis tu dérives n'importe quelle formule en une ligne. Il y a peu de règles : puissances et sommes, produit, quotient, composée, exponentielle, logarithme. La vraie difficulté est de choisir la bonne, dans le bon ordre, et de vérifier le résultat. Au bout du chemin : une recette dont le prix et le volume bougent ensemble, un thé qui refroidit, un neurone artificiel qui apprend.
:::

:::objectifs
- Dériver un polynôme terme par terme.
- Dériver un produit et un quotient, et savoir d'où viennent ces règles.
- Dériver une fonction dans une autre, sans oublier la vitesse du dedans.
- Dériver des exponentielles et des logarithmes.
- Choisir la première règle à appliquer et contrôler le résultat par un taux d'accroissement.
:::

Tous les cas de ce chapitre sont des exemples fictifs aux valeurs plausibles.

La pente de $x^3$ vaut $3$ en $1$, $12$ en $2$, $27$ en $3$, $48$ en $4$. En divisant par $3$ : $1$, $4$, $9$, $16$. La pente en $a$ semble être $3a^2$.

:::propriete id=prop-puissance titre="Dérivée d'une puissance"
Pour tout entier $n \geq 1$, la dérivée de $x^n$ est $nx^{n-1}$. La même règle vaut pour $\dfrac{1}{x^n} = x^{-n}$, dont la dérivée est $-nx^{-n-1}$, et pour $\sqrt{x} = x^{1/2}$.
:::

:::demonstration de=prop-puissance
**Idée.** Dans le développement de $(a+h)^n$, seuls les termes qui contiennent $h$ une seule fois comptent.

1. $(a+h)^n$ est un produit de $n$ parenthèses. En prenant $a$ partout, on obtient $a^n$.
2. En prenant $h$ dans une seule parenthèse et $a$ dans les autres, on obtient $a^{n-1}h$. Il y a $n$ façons de choisir cette parenthèse : $na^{n-1}h$.
3. Tous les autres termes contiennent $h^2$ au moins.
4. Donc $\dfrac{(a+h)^n - a^n}{h}$ vaut $na^{n-1}$ plus des termes qui contiennent encore $h$. Quand $h$ tend vers $0$, il reste $na^{n-1}$. (Pour les exposants négatifs, voir la règle du quotient.)
:::

:::propriete id=prop-somme titre="Somme et multiple"
Si $u$ et $v$ sont dérivables et si $k$ est un nombre, $(u + v)' = u' + v'$ et $(ku)' = ku'$. La dérivée d'une constante est $0$.
:::

:::demonstration de=prop-somme
**Idée.** Le taux d'une somme est la somme des taux.

1. $\dfrac{u(a+h) + v(a+h) - u(a) - v(a)}{h} = \dfrac{u(a+h) - u(a)}{h} + \dfrac{v(a+h) - v(a)}{h}$, qui tend vers $u'(a) + v'(a)$.
2. $\dfrac{ku(a+h) - ku(a)}{h} = k \times \dfrac{u(a+h) - u(a)}{h}$, qui tend vers $ku'(a)$.
3. Une constante a un taux nul.
:::

:::exemple titre="Un polynôme, terme par terme"
Dérive $f(x) = 4x^3 - 5x^2 + 7x - 2$.

--- solution ---

1. $4 \times 3x^2 = 12x^2$.
2. $-5 \times 2x = -10x$.
3. $7 \times 1 = 7$, et $-2$ disparaît.
4. $f'(x) = 12x^2 - 10x + 7$.
:::

:::point id=P1 type=nombre reponse="7"
Soit $f(x) = 2x^5 - x^3 + 6$. Que vaut $f'(1)$ ?
:::

## Le produit et le quotient {#S2}

Un rectangle de $10$ cm sur $6$ cm grandit de $0{,}1$ cm en longueur et de $0{,}2$ cm en largeur. Son aire gagne $2{,}62$ cm² : une bande de $10 \times 0{,}2$, une bande de $6 \times 0{,}1$, et un coin de $0{,}02$. Quand les augmentations sont minuscules, le coin devient négligeable devant les bandes.

:::propriete id=prop-produit titre="Dérivée d'un produit"
Si $u$ et $v$ sont dérivables, $(uv)' = u'v + uv'$.
:::

:::demonstration de=prop-produit
**Idée.** Faire bouger un facteur à la fois, en ajoutant une étape au milieu.

1. On retranche et on ajoute $u(a+h)v(a)$ : $u(a+h)v(a+h) - u(a)v(a) = u(a+h)\,[v(a+h) - v(a)] + v(a)\,[u(a+h) - u(a)]$.
2. On divise par $h$ : les crochets deviennent les taux d'accroissement de $v$ et de $u$, qui tendent vers $v'(a)$ et $u'(a)$.
3. $u$ est dérivable, donc continue : $u(a+h)$ tend vers $u(a)$.
4. À la limite : $u(a)v'(a) + v(a)u'(a)$.
:::

:::attention
La dérivée d'un produit n'est pas le produit des dérivées. Avec $x \times x$, on trouverait $1 \times 1 = 1$ au lieu de $2x$.
:::

:::finance sans_donnees="exemple fictif : 500 objets par mois à 20 €"
Tu vends $500$ objets par mois à $20$ €. Le prix augmente de $2$ € par mois, les ventes baissent de $30$ objets par mois. Recette = prix × quantité, donc sa dérivée vaut $2 \times 500 + 20 \times (-30) = 1\,000 - 600 = 400$ € par mois. La hausse du prix rapporte plus que ne coûtent les ventes perdues.
:::

:::propriete id=prop-quotient titre="Dérivée d'un quotient"
Si $u$ et $v$ sont dérivables et si $v$ ne s'annule pas, $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$.
:::

:::demonstration de=prop-quotient
**Idée.** Un quotient $q = \dfrac{u}{v}$ vérifie $q \times v = u$ : on dérive ce produit. (On admet ici que $q$ est dérivable.)

1. $(qv)' = u'$ donne $q'v + qv' = u'$.
2. Donc $q' = \dfrac{u' - qv'}{v} = \dfrac{u' - \frac{u}{v}v'}{v}$.
3. En multipliant le haut et le bas par $v$ : $q' = \dfrac{u'v - uv'}{v^2}$.
:::

:::exemple titre="Un quotient"
Dérive $f(x) = \dfrac{2x + 1}{x - 3}$.

--- solution ---

1. $u = 2x + 1$, $u' = 2$, $v = x - 3$, $v' = 1$.
2. $u'v - uv' = 2(x - 3) - (2x + 1) = -7$.
3. $f'(x) = \dfrac{-7}{(x-3)^2}$, négative partout où $f$ existe.
:::

:::point id=P2 type=expression variables=x reponse="(x^2 + 2*x)/(x + 1)^2"
Dérive $f(x) = \dfrac{x^2}{x + 1}$.
:::

## L'une dans l'autre {#S3}

Une action monte de $3$ \$ par jour, et un dollar vaut $0{,}85$ €. En euros, elle monte de $3 \times 0{,}85 = 2{,}55$ € par jour. Deux vitesses qui s'enchaînent se multiplient, comme deux roues dentées.

:::propriete id=prop-composee titre="Dérivée d'une fonction composée" admis="exo7-analyse"
Si $u$ est dérivable en $x$ et si $f$ est dérivable en $u(x)$, alors la dérivée de $f(u(x))$ est $f'(u(x)) \times u'(x)$.
:::

L'idée de la preuve tient en une ligne : $\dfrac{f(u(x+h)) - f(u(x))}{h} = \dfrac{f(u(x+h)) - f(u(x))}{u(x+h) - u(x)} \times \dfrac{u(x+h) - u(x)}{h}$. Le premier quotient tend vers $f'(u(x))$, le second vers $u'(x)$. La preuve complète demande un soin de plus, quand $u(x+h) - u(x)$ peut être nul.

:::methode titre="Dériver une composée"
1. Trouve la dernière opération : c'est le dehors. Tout le reste est le dedans.
2. Dérive le dehors, sans toucher au dedans.
3. Multiplie par la dérivée du dedans.
:::

:::exemple titre="Trois composées"
Dérive $(3x + 1)^5$, puis $\sqrt{x^2 + 9}$, puis $\dfrac{1}{5x - 2}$.

--- solution ---

1. $5(3x+1)^4 \times 3 = 15(3x+1)^4$.
2. $\dfrac{1}{2\sqrt{x^2+9}} \times 2x = \dfrac{x}{\sqrt{x^2+9}}$.
3. $-\dfrac{1}{(5x-2)^2} \times 5 = \dfrac{-5}{(5x-2)^2}$.
:::

En montagne, la température baisse d'environ $0{,}6$ °C tous les $100$ m. En montant de $300$ m par heure, on perd $0{,}006 \times 300 = 1{,}8$ °C par heure. Les mètres se simplifient : l'unité confirme le calcul.

:::point id=P3 type=expression variables=x reponse="2/racine(4*x + 1)"
Dérive $f(x) = \sqrt{4x + 1}$.
:::

## Exponentielle et logarithme {#S4}

En chaque point de la courbe de $e^x$, la pente est égale à la hauteur.

:::propriete id=prop-exp titre="Dérivée de l'exponentielle" admis="exo7-analyse"
La dérivée de $e^x$ est $e^x$. Si $u$ est dérivable, la dérivée de $e^{u}$ est $u'e^{u}$.
:::

L'essentiel se voit sur le taux : $\dfrac{e^{a+h} - e^a}{h} = e^a \times \dfrac{e^h - 1}{h}$. Le second facteur ne dépend pas de $a$. On admet qu'il tend vers $1$ : avec $h = 0{,}001$, il vaut $1{,}0005$. C'est cette propriété qui distingue $e$ de toutes les autres bases. Pour $10^x = e^{x \ln 10}$, la dérivée est $\ln(10) \times 10^x$.

:::propriete id=prop-ln titre="Dérivée du logarithme"
Pour $x > 0$, la dérivée de $\ln x$ est $\dfrac{1}{x}$. Si $u$ est dérivable et positive, la dérivée de $\ln u$ est $\dfrac{u'}{u}$.
:::

:::demonstration de=prop-ln
**Idée.** Dériver les deux côtés de $e^{\ln x} = x$. (On admet que $\ln$ est dérivable.)

1. À gauche, la règle de la composée donne $e^{\ln x} \times (\ln x)' = x \times (\ln x)'$.
2. À droite, la dérivée de $x$ est $1$.
3. Donc $(\ln x)' = \dfrac{1}{x}$. La seconde formule est la règle de la composée.
:::

$\ln(3x)$ et $\ln x$ ont la même dérivée, $\dfrac{1}{x}$, car $\ln(3x) = \ln 3 + \ln x$. Avant de dériver un logarithme, sépare-le.

:::finance sans_donnees="exemple fictif : un prix en hausse de 3 % et un volume en hausse de 2 %"
$\dfrac{f'}{f}$ est la dérivée de $\ln f$ : c'est le taux de croissance de $f$ à l'instant considéré. Pour une recette $uv$, $\dfrac{(uv)'}{uv} = \dfrac{u'}{u} + \dfrac{v'}{v}$. Si le prix augmente de $3$ % par an et le volume de $2$ %, la recette augmente de $5$ % par an à cet instant. Sur une année entière, $1{,}03 \times 1{,}02 = 1{,}0506$ : un peu plus, à cause du coin du rectangle.
:::

Un thé à $15 + 70e^{-0{,}05t}$ degrés refroidit à la vitesse $-3{,}5e^{-0{,}05t}$ : toujours $0{,}05$ fois l'écart avec la pièce. Un neurone artificiel calcule $p = \dfrac{1}{1 + e^{-x}}$, dont la dérivée est $p(1 - p)$. Elle vaut au plus $\dfrac{1}{4}$, quand $p = 0{,}5$, et presque $0$ quand le neurone est sûr de lui.

:::methode titre="Choisir la règle"
1. Quelle est la dernière opération ? Somme, produit, quotient ou fonction appliquée à tout le reste : c'est la première règle.
2. Applique-la, puis recommence pour chaque morceau.
3. Contrôle en un point : compare $f'(1)$ à $\dfrac{f(1{,}001) - f(1)}{0{,}001}$.
:::

:::exemple titre="Deux règles emboîtées"
Dérive $f(x) = xe^{-x^2}$ et contrôle en $1$.

--- solution ---

1. Dernière opération : un produit. $u = x$, $v = e^{-x^2}$.
2. $v$ est une composée : $v' = -2xe^{-x^2}$.
3. $f'(x) = e^{-x^2} - 2x^2e^{-x^2} = (1 - 2x^2)e^{-x^2}$.
4. $f'(1) = -e^{-1} \approx -0{,}3679$. Le taux entre $1$ et $1{,}001$ vaut environ $-0{,}3682$ : accord.
:::

:::python
```python
x = 1
h = 0.001
taux = ((3 * (x + h) + 1)**5 - (3 * x + 1)**5) / h
print(round(taux), 15 * (3 * x + 1)**4)
```
```sortie
3846 3840
```
:::

La pente exacte est $3\,840$. L'écart de $6$ vient de $h$, qui n'est pas nul.

:::point id=P4 type=expression variables=x reponse="ln(x) + 1"
Dérive $f(x) = x \ln x$, pour $x > 0$.
:::

## Comme un quant {#S5}

**Dedans, dehors.** Si $f(1) = 2$ et $f'(1) = 3$, la dérivée de $f(x^2)$ en $1$ vaut $2 \times 1 \times 3 = 6$, et celle de $f(x)^2$ vaut $2 \times 2 \times 3 = 12$.

**Enchaîner des vitesses.** Un ballon reçoit $100$ cm³ par seconde. Comme $V = \dfrac{4}{3}\pi r^3$, on a $V' = 4\pi r^2 \times r'$. Pour $r = 5$ cm : $r' = \dfrac{1}{\pi} \approx 0{,}32$ cm/s. La dérivée du volume est la surface.

**Changer d'écriture.** $x^x = e^{x \ln x}$ a pour dérivée $x^x(\ln x + 1)$. En $2$ : $4(\ln 2 + 1)$.

**Dériver une égalité.** Si $g$ défait ce que fait $f$, alors $g'(f(x)) \times f'(x) = 1$. Pour $f(x) = x^3 + 2x$, $f(1) = 3$ et $f'(1) = 5$ : $g'(3) = \dfrac{1}{5}$.

**Chercher un motif.** Les dérivées successives de $xe^x$ sont $(x+1)e^x$, $(x+2)e^x$, $(x+3)e^x$. Après cent dérivations : $(x + 100)e^x$.

:::resume
- $(x^n)' = nx^{n-1}$ ; $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$ ; $(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$ ; une constante donne $0$.
- $(uv)' = u'v + uv'$ ; $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$.
- Composée : la dérivée du dehors, prise au dedans, fois la dérivée du dedans.
- $(e^u)' = u'e^u$ ; $(\ln u)' = \dfrac{u'}{u}$.
- La première règle est celle de la dernière opération.
- Contrôle toujours une dérivée en un point.
:::

:::references
- [exo7-analyse] couvre : règles de dérivation, dérivée d'une composée, exponentielle et logarithme ; en français.
- [mit-18-01] couvre : produit, quotient, composée, dérivées de l'exponentielle et du logarithme, en vidéo ; en anglais.
:::
