## Une vitesse que personne n'a mesurée {#S1}

:::presentation
Une voiture parcourt 12 km en 6 minutes. Personne n'a mesuré sa vitesse, et pourtant on sait qu'elle a roulé à 120 km/h à un instant au moins. Ce chapitre démontre cette affirmation. Tout part d'un résultat simple, le théorème de Rolle. On en tire les accroissements finis, puis une façon de majorer une erreur que l'on ne peut pas calculer.
:::

:::objectifs
- Démontrer le théorème de Rolle, et dire à quoi sert chaque hypothèse.
- En déduire le théorème des accroissements finis.
- Majorer une erreur avec une dérivée.
- Contrôler l'erreur d'une tangente avec la formule de Taylor.
:::

## Même hauteur aux deux bouts {#S2}

:::definition id=def-derivee titre="Dérivée en un point"
$f$ est dérivable en $c$ si le quotient $\frac{f(x) - f(c)}{x - c}$ a une limite finie quand $x$ tend vers $c$, avec $x \ne c$. Cette limite se note $f'(c)$.
:::

Une fonction dérivable en $c$ est continue en $c$ : $f(x) - f(c)$ est le produit de ce quotient, qui a une limite finie, par $x - c$, qui tend vers 0.

:::propriete id=prop-extremum titre="Extremum intérieur"
Si $f$ atteint un maximum ou un minimum en un point $c$ **intérieur** à l'intervalle, et si $f$ est dérivable en $c$, alors $f'(c) = 0$.
:::

:::demonstration de=prop-extremum
Prenons un maximum.

1. Pour tout $x$ de l'intervalle, $f(x) - f(c) \le 0$, par définition du maximum.
2. Comme $c$ est intérieur, il y a des points de l'intervalle des deux côtés de $c$, aussi proches que l'on veut.
3. Pour $x > c$, le quotient $\frac{f(x) - f(c)}{x - c}$ est négatif ou nul. Sa limite l'est aussi : $f'(c) \le 0$.
4. Pour $x < c$, le dénominateur est négatif, donc le quotient est positif ou nul. Sa limite l'est aussi : $f'(c) \ge 0$.
5. Les deux ensemble donnent $f'(c) = 0$.

Pour un minimum, on applique ce résultat à $-f$.
:::

Au bord, l'étape 2 ne marche plus : $f(x) = x$ sur $[0\,;\,1]$ est maximale en 1, où sa dérivée à gauche vaut 1.

Un essai avant le théorème : $f(x) = (x - 1)(x - 6)$ vaut 0 en 1 et en 6. Sa dérivée $2x - 7$ s'annule en 3,5, entre les deux.

:::propriete id=prop-rolle titre="Théorème de Rolle"
Soit $a < b$. Si $f$ est continue sur $[a\,;\,b]$, dérivable sur $]a\,;\,b[$, et si $f(a) = f(b)$, alors il existe $c$ dans $]a\,;\,b[$ tel que $f'(c) = 0$.
:::

:::demonstration de=prop-rolle
1. $f$ est continue sur un segment : elle atteint un maximum $M$ et un minimum $m$.
2. Si $M = m$, $f$ est constante. Sa dérivée est nulle en tout point de $]a\,;\,b[$, et n'importe lequel convient.
3. Sinon, $M$ et $m$ sont différents. L'un des deux au moins n'est donc pas égal à la valeur commune $f(a) = f(b)$.
4. Cet extremum n'est atteint ni en $a$ ni en $b$. Il l'est en un point $c$ de $]a\,;\,b[$.
5. $f$ est dérivable en $c$, qui est intérieur. La propriété précédente donne $f'(c) = 0$.
:::

:::exemple titre="Que se passe-t-il sans chaque hypothèse ?"
Trouve, pour chaque hypothèse, une fonction qui respecte les deux autres et dont la dérivée ne s'annule pas.

--- solution ---

1. **Sans la continuité au bord** : $f(x) = x$ sur $[0\,;\,1[$ et $f(1) = 0$. La dérivée vaut 1 à l'intérieur.
2. **Sans la dérivabilité à l'intérieur** : $f(x) = \lvert x \rvert$ sur $[-1\,;\,1]$. La dérivée vaut $-1$ ou 1, et n'existe pas en 0.
3. **Sans l'égalité des valeurs** : $f(x) = x$ sur $[0\,;\,1]$. La dérivée vaut 1.
:::

:::attention
La réciproque de la propriété sur l'extremum est fausse. La dérivée de $x^3$ est nulle en 0, et pourtant $x^3$ est négative avant 0 et positive après.
:::

:::point id=P1 type=nombre reponse="5.5"
$f(x) = (x - 2)(x - 9)$. En quel point la dérivée s'annule-t-elle ?
:::

## La pente moyenne est atteinte {#S3}

Un essai : $f(x) = \sqrt{x}$ sur $[1\,;\,9]$. La pente entre les bornes vaut $\frac{3 - 1}{8} = \frac{1}{4}$. La dérivée $\frac{1}{2\sqrt{x}}$ prend cette valeur en $x = 4$, qui est bien dans l'intervalle.

:::propriete id=prop-af titre="Théorème des accroissements finis"
Soit $a < b$. Si $f$ est continue sur $[a\,;\,b]$ et dérivable sur $]a\,;\,b[$, alors il existe $c$ dans $]a\,;\,b[$ tel que $f(b) - f(a) = f'(c)(b - a)$.
:::

:::demonstration de=prop-af
1. Posons $p = \frac{f(b) - f(a)}{b - a}$. C'est possible, car $b - a$ n'est pas nul.
2. Posons $g(x) = f(x) - px$.
3. $g$ est continue sur $[a\,;\,b]$ et dérivable sur $]a\,;\,b[$, comme différence de deux fonctions qui le sont.
4. $g(b) - g(a) = f(b) - f(a) - p(b - a) = 0$, par le choix de $p$. Donc $g(a) = g(b)$.
5. Le théorème de Rolle donne $c$ dans $]a\,;\,b[$ avec $g'(c) = 0$.
6. Or $g'(c) = f'(c) - p$. Donc $f'(c) = p$, et l'on multiplie par $b - a$.
:::

Les hypothèses comptent encore. Pour $\lvert x \rvert$ sur $[-1\,;\,3]$, la pente entre les bornes vaut 0,5, et la dérivée ne vaut que $-1$ ou 1. Pour une fonction égale à 3 sur $[1\,;\,5[$ et à 13 en 5, la pente vaut 2,5, et la dérivée est nulle à l'intérieur.

**Retour aux caméras.** La position de la voiture est une fonction dérivable du temps. Sa pente moyenne est de 120 km/h : la vitesse a donc pris cette valeur à un instant au moins.

:::attention
Le théorème dit que $c$ existe. Il ne dit ni où il se trouve, ni qu'il est unique. Deux fonctions différentes ont en général des points différents.
:::

:::point id=P2 type=nombre reponse="9"
$f(x) = \sqrt{x}$ sur $[4\,;\,16]$. En quel $c$ la dérivée est-elle égale à la pente entre les bornes ?
:::

## Borner sans connaître {#S4}

On ne connaît pas $c$. Mais si une borne sur la dérivée est vraie partout, elle est vraie en $c$.

:::propriete id=prop-ineg titre="Inégalité des accroissements finis"
Si $f$ est dérivable sur un intervalle $I$ et si $\lvert f'(t) \rvert \le M$ pour tout $t$ de $I$, alors $\lvert f(y) - f(x) \rvert \le M \lvert y - x \rvert$ pour tous $x$ et $y$ de $I$.
:::

:::demonstration de=prop-ineg
1. Si $x = y$, les deux côtés valent 0.
2. Sinon, le segment entre $x$ et $y$ est contenu dans $I$, car $I$ est un intervalle. $f$ y est dérivable, donc continue.
3. Les accroissements finis donnent $c$ entre $x$ et $y$ avec $f(y) - f(x) = f'(c)(y - x)$.
4. On prend les valeurs absolues, et l'on utilise $\lvert f'(c) \rvert \le M$.
:::

:::propriete id=prop-sens titre="Signe de la dérivée et sens de variation"
Soit $f$ dérivable sur un intervalle $I$. Si $f' > 0$ sur $I$, $f$ est strictement croissante. Si $f' = 0$ sur $I$, $f$ est constante.
:::

:::demonstration de=prop-sens
Prenons $x < y$ dans $I$. Les accroissements finis donnent $c$ entre les deux avec $f(y) - f(x) = f'(c)(y - x)$. Le facteur $y - x$ est strictement positif. Si $f'(c) > 0$, le produit est strictement positif, donc $f(x) < f(y)$. Si $f'(c) = 0$, le produit est nul, donc $f(x) = f(y)$.
:::

L'hypothèse « intervalle » est nécessaire. Une fonction égale à 5 sur $]0\,;\,1[$ et à 8 sur $]2\,;\,3[$ a une dérivée nulle partout où elle est définie, sans être constante.

La borne aussi est nécessaire. Sur $]0\,;\,1]$, la dérivée de $\sqrt{x}$ dépasse tout nombre fixé près de 0. Aucun $M$ ne convient : entre $h^2$ et $4h^2$, la fonction gagne $h$ pour une distance de $3h^2$, et le rapport $\frac{1}{3h}$ grandit sans limite quand $h$ tend vers 0.

:::methode titre="Majorer une erreur"
1. Écris l'erreur comme un écart $f(y) - f(x)$.
2. Calcule la dérivée, et cherche où elle est la plus grande en valeur absolue entre $x$ et $y$.
3. Multiplie cette borne par la distance entre $x$ et $y$.
4. Regarde le sens de variation pour savoir de quel côté est la vraie valeur.
:::

:::exemple titre="Remplacer une racine par 10"
Quelle erreur fait-on au plus en remplaçant $\sqrt{102}$ par 10 ?

--- solution ---

1. L'erreur est $\sqrt{102} - \sqrt{100}$.
2. La dérivée $\frac{1}{2\sqrt{x}}$ diminue quand $x$ grandit. Entre 100 et 102, elle vaut au plus $\frac{1}{20} = 0{,}05$.
3. L'erreur est d'au plus $0{,}05 \times 2 = 0{,}1$.
4. La racine est croissante, donc $10 < \sqrt{102} \le 10{,}1$.
:::

:::point id=P3 type=nombre reponse="2"
La dérivée de $f$ reste entre $-0{,}4$ et $0{,}4$. Deux points sont à une distance de 5. Quel est le plus grand écart possible entre les deux valeurs de $f$ ?
:::

## Mieux qu'une constante : la tangente {#S5}

Remplacer $f(b)$ par $f(a)$ donne une erreur de l'ordre de la distance. La tangente en $a$ fait mieux. Pour $x^2$ près de 1, l'erreur de la tangente $2x - 1$ est exactement $(x - 1)^2$.

:::propriete id=prop-taylor titre="Formule de Taylor avec reste, à l'ordre 1"
Soit $a < b$. Si $f$ est dérivable sur $[a\,;\,b]$, si $f'$ est continue sur $[a\,;\,b]$ et dérivable sur $]a\,;\,b[$, alors il existe $c$ dans $]a\,;\,b[$ tel que
$$f(b) = f(a) + f'(a)(b - a) + \frac{f''(c)}{2}(b - a)^2.$$
:::

:::demonstration de=prop-taylor
1. Pour un nombre $K$, posons $g(x) = f(b) - f(x) - f'(x)(b - x) - \frac{K}{2}(b - x)^2$.
2. En $x = b$, tous les termes se compensent : $g(b) = 0$.
3. On choisit $K$ pour que $g(a) = 0$. C'est possible, car le coefficient de $K$, soit $-\frac{(b - a)^2}{2}$, n'est pas nul.
4. $g$ est continue sur $[a\,;\,b]$ et dérivable sur $]a\,;\,b[$, car $f$ et $f'$ le sont.
5. Rolle donne $c$ dans $]a\,;\,b[$ avec $g'(c) = 0$.
6. On dérive : $g'(x) = -f'(x) - f''(x)(b - x) + f'(x) + K(b - x) = (K - f''(x))(b - x)$.
7. En $c$, $(K - f''(c))(b - c) = 0$. Comme $c < b$, le facteur $b - c$ n'est pas nul, donc $K = f''(c)$.
8. On reporte cette valeur dans $g(a) = 0$ : c'est la formule annoncée.
:::

La formule reste vraie si $b < a$, avec $c$ entre les deux. La démonstration est la même.

Si $\lvert f'' \rvert \le M$ entre $a$ et $b$, l'erreur de la tangente est d'au plus $\frac{M}{2}(b - a)^2$.

**Sans la dérivée seconde partout à l'intérieur**, la formule peut échouer. Prends $f(x) = x\lvert x \rvert$ entre $-1$ et 1. On a $f(-1) = -1$, $f'(-1) = 2$ et $f(1) = 1$. Il faudrait $1 = -1 + 2 \times 2 + \frac{f''(c)}{2} \times 4$, donc $f''(c) = -1$. Or la dérivée seconde vaut $-2$ à gauche de 0, 2 à droite, et n'existe pas en 0.

:::propriete id=prop-taylor-n titre="Formule générale (admise)"
Si $f$ est $n + 1$ fois dérivable sur un intervalle qui contient $a$ et $b$, avec $a \ne b$, il existe $c$ entre $a$ et $b$ tel que
$$f(b) = f(a) + f'(a)(b - a) + \dots + \frac{f^{(n)}(a)}{n!}(b - a)^n + \frac{f^{(n+1)}(c)}{(n+1)!}(b - a)^{n+1}.$$
Ici $f^{(n)}$ est la dérivée prise $n$ fois, et $n!$ (« factorielle $n$ ») est le produit des entiers de 1 à $n$.
:::

La démonstration suit le même chemin, avec une fonction $g$ plus longue. On l'admet.

:::point id=P4 type=nombre reponse="0.03"
La dérivée seconde de $f$ reste entre $-6$ et 6. Quelle est l'erreur au plus de la tangente à une distance 0,1 du point de contact ?
:::

## Comme en entretien {#S6}

:::methode titre="Démontrer « exactement une solution »"
1. **Au moins une** : trouve deux points où une fonction continue change de signe.
2. **Au plus une** : suppose qu'il y en a deux. Rolle donne un zéro de la dérivée entre elles. Montre que la dérivée ne s'annule pas.
:::

:::exemple titre="Répéter une fonction jusqu'à un point fixe"
$f(L) = L$, et $\lvert f' \rvert \le 0{,}5$ sur tous les réels. On part de $x_0$, à une distance 0,8 de $L$, et l'on pose $x_{n+1} = f(x_n)$. Que dire de la distance à $L$ ?

--- solution ---

1. $x_{n+1} - L = f(x_n) - f(L)$, car $f(L) = L$.
2. L'inégalité des accroissements finis donne $\lvert x_{n+1} - L \rvert \le 0{,}5 \lvert x_n - L \rvert$.
3. Après trois étapes, la distance est d'au plus $0{,}8 \times 0{,}5^3 = 0{,}1$.
4. Après $n$ étapes, elle est d'au plus $0{,}8 \times 0{,}5^n$, qui tend vers 0. La suite converge vers $L$.

**À dire** : « La dérivée borne le rapport des distances. L'erreur décroît comme une suite géométrique. »
:::

:::exemple titre="Deux fonctions, un seul point"
$f$ et $g$ sont continues sur $[a\,;\,b]$ et dérivables à l'intérieur, et $g'$ ne s'annule pas. Trouve un même $c$ tel que $\frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)}$.

--- solution ---

1. $g(b) - g(a)$ n'est pas nul : sinon, Rolle donnerait un zéro de $g'$.
2. Posons $q = \frac{f(b) - f(a)}{g(b) - g(a)}$ et $h(x) = f(x) - q\,g(x)$.
3. $h(b) - h(a) = f(b) - f(a) - q(g(b) - g(a)) = 0$.
4. $h$ est continue sur le segment et dérivable à l'intérieur. Rolle donne $c$ avec $f'(c) - q\,g'(c) = 0$.
5. Comme $g'(c)$ n'est pas nul, on divise : $\frac{f'(c)}{g'(c)} = q$.
:::

**Ton tour.** Écris la démonstration de Rolle sans regarder la leçon. À côté de chaque ligne, note l'hypothèse qu'elle utilise. Laquelle sert à l'étape 1 ? Laquelle sert à la dernière ?

## Récapitulatif {#S7}

:::resume
- Extremum intérieur : dérivée nulle. La réciproque est fausse.
- Rolle : même valeur aux bornes, donc une dérivée nulle.
- Accroissements finis : la dérivée prend la pente moyenne.
- Écart : au plus la borne de la dérivée, fois la distance.
- Le signe de la dérivée donne le sens, sur un **intervalle**.
- Tangente : l'erreur est d'au plus $\frac{M}{2}$ fois le carré de la distance.
:::

:::references
- [exo7-analyse] couvre : la dérivée, l'extremum local, le théorème de Rolle et les accroissements finis ; en français.
- [mit-18-100a] couvre : la dérivation dans un cours complet d'analyse réelle ; en anglais.
:::
