## Une vitesse entre deux instants {#S1}

:::presentation
À quelle vitesse vas-tu en ce moment ? La question paraît simple. Pourtant, une vitesse est une distance divisée par une durée, et un instant ne dure pas. Ce chapitre règle le problème avec l'outil des deux précédents : on calcule une moyenne sur un temps de plus en plus court, et l'on regarde vers quoi elle tend. Ce nombre s'appelle un nombre dérivé. C'est une vitesse, une pente, un coût de la pièce suivante, une inflation : le même calcul, partout.
:::

:::objectifs
- Calculer un taux d'accroissement et le lire comme une vitesse, une pente ou un coût par pièce.
- Calculer un nombre dérivé par la définition, en trois gestes.
- Donner l'unité et le sens d'un nombre dérivé.
- Écrire l'équation d'une tangente.
- Reconnaître un point sans dérivée, et lire $f'$ sur la courbe de $f$.
:::

L'inflation en France est réelle. La fusée, le train, l'atelier, le réservoir et l'option sont des exemples fictifs.

Un train passe à $30$ km de la gare à $14$ h $10$, et à $66$ km à $14$ h $28$. Il a parcouru $36$ km en $18$ minutes : $120$ km/h de moyenne. À $14$ h $10$ précisément, on ne sait rien.

:::definition id=def-taux titre="Taux d'accroissement"
Le **taux d'accroissement** de $f$ entre $a$ et $b$ est $\dfrac{f(b) - f(a)}{b - a}$. En écrivant $b = a + h$, il devient $\dfrac{f(a+h) - f(a)}{h}$. C'est la pente de la **corde** qui joint les points d'abscisses $a$ et $b$ de la courbe.
:::

Le nom change avec les unités. Des mètres sur des secondes : une vitesse moyenne. Des euros sur des pièces : un coût moyen par pièce ajoutée. Le nombre $h$ peut être négatif : on compare alors avec un point situé avant $a$, et les deux signes moins se compensent.

:::exemple titre="Un taux, en avançant puis en reculant"
Calcule le taux de $x^2$ entre $3$ et $3 + h$, pour $h = 0{,}5$ puis $h = -0{,}5$.

--- solution ---

1. $h = 0{,}5$ : $\dfrac{3{,}5^2 - 9}{0{,}5} = \dfrac{3{,}25}{0{,}5} = 6{,}5$.
2. $h = -0{,}5$ : $\dfrac{2{,}5^2 - 9}{-0{,}5} = \dfrac{-2{,}75}{-0{,}5} = 5{,}5$.
3. Les deux nombres encadrent la pente au point lui-même.
:::

:::point id=P1 type=nombre reponse="6"
Quel est le taux d'accroissement de $f(x) = x^2 - x$ entre $2$ et $5$ ?
:::

## La vitesse d'un instant {#S2}

Pour la pente de $x^2$ en $5$, le taux vaut $\dfrac{(5+h)^2 - 25}{h}$. Avec $h = 0{,}1$, on trouve $10{,}1$ ; avec $h = 0{,}01$, $10{,}01$. Avec $h = 0$, on tombe sur $\dfrac{0}{0}$. On ne peut pas arriver, mais on voit où l'on va.

:::definition id=def-derivee titre="Nombre dérivé"
Si le taux d'accroissement de $f$ entre $a$ et $a + h$ a pour limite un nombre quand $h$ tend vers $0$, ce nombre s'appelle le **nombre dérivé** de $f$ en $a$. On écrit $f'(a) = \lim_{h \to 0} \dfrac{f(a+h) - f(a)}{h}$.
:::

:::methode titre="Calculer un nombre dérivé par la définition"
1. Écris $f(a + h) - f(a)$ et développe.
2. Divise par $h$ et simplifie : $h$ n'est jamais nul, on en a le droit.
3. Seulement à la fin, fais tendre $h$ vers $0$.
:::

:::propriete id=prop-trois-derivees titre="Trois dérivées à connaître"
En tout $a$ : la dérivée de $x^2$ est $2a$. En tout $a \neq 0$ : celle de $\dfrac{1}{x}$ est $-\dfrac{1}{a^2}$. En tout $a > 0$ : celle de $\sqrt{x}$ est $\dfrac{1}{2\sqrt{a}}$.
:::

:::demonstration de=prop-trois-derivees
**Idée.** Transformer chaque différence pour faire apparaître $h$ en facteur.

1. Pour $x^2$ : $\dfrac{(a+h)^2 - a^2}{h} = \dfrac{2ah + h^2}{h} = 2a + h$, qui tend vers $2a$.
2. Pour $\dfrac{1}{x}$ : $\dfrac{1}{a+h} - \dfrac{1}{a} = \dfrac{-h}{a(a+h)}$. En divisant par $h$ : $\dfrac{-1}{a(a+h)}$, qui tend vers $-\dfrac{1}{a^2}$.
3. Pour $\sqrt{x}$ : en multipliant et divisant par $\sqrt{a+h} + \sqrt{a}$, le taux devient $\dfrac{1}{\sqrt{a+h} + \sqrt{a}}$, qui tend vers $\dfrac{1}{2\sqrt{a}}$.
:::

$f'(a)$ se compte en **unité de** $f$ **par unité de** $x$. Si $V(t)$ est un volume en litres et $t$ un temps en minutes, $V'(10) = -3$ se lit : « à la dixième minute, il se vide de $3$ litres par minute ».

:::attention
Un coût marginal n'est pas un coût moyen. Si $100$ pièces ont coûté $1\,000$ € et si $C'(100) = 7$, la pièce suivante coûte environ $7$ €, pas $10$ €. L'accepter à $8{,}50$ € rapporte.
:::

:::finance faits="inflation_france_2023_pct,inflation_france_2024_pct,inflation_france_2025_pct"
En France, l'inflation a été de $4{,}9$ % en $2023$, de $2{,}0$ % en $2024$ et de $0{,}9$ % en $2025$. L'inflation est la pente des prix. Elle a baissé, mais elle est restée positive : les prix ont donc continué de monter, de moins en moins vite.
:::

:::point id=P2 type=nombre reponse="7"
Soit $f(x) = x^2 - x$. Calcule $f'(4)$ par la définition.
:::

## La droite qui colle {#S3}

Agrandis une courbe autour d'un point : elle finit par ressembler à une droite.

:::definition id=def-tangente titre="Tangente"
Si $f$ a un nombre dérivé en $a$, la **tangente** à sa courbe au point d'abscisse $a$ est la droite de pente $f'(a)$ qui passe par $(a \, ; f(a))$. Son équation est $y = f(a) + f'(a)(x - a)$.
:::

:::exemple titre="La tangente à la courbe de 1/x en 2"
Écris l'équation de la tangente à la courbe de $\dfrac{1}{x}$ au point d'abscisse $2$.

--- solution ---

1. Hauteur : $f(2) = \dfrac{1}{2}$.
2. Pente : $f'(2) = -\dfrac{1}{2^2} = -\dfrac{1}{4}$.
3. Équation : $y = \dfrac{1}{2} - \dfrac{1}{4}(x - 2) = -\dfrac{x}{4} + 1$.
4. Contrôle : en $x = 2$, on trouve bien $\dfrac{1}{2}$.
:::

:::attention
La tangente ne s'écrit pas $y = f'(a)x + f(a)$ : cette droite ne passe pas par le bon point, sauf si $a = 0$. Et une tangente peut traverser la courbe : celle de $x^3$ en $0$ est l'axe horizontal, et la courbe passe de dessous à dessus.
:::

En physique, la vitesse est la dérivée de la position, et l'accélération celle de la vitesse. Pour une hauteur $3t^2$, la vitesse est $6t$ et l'accélération vaut $6$ m/s² à tout instant. À $t = 4$ s, la fusée du début montait à $24$ m/s.

:::point id=P3 type=droite reponse="y = -2x - 1"
Écris l'équation de la tangente à la courbe de $x^2$ au point d'abscisse $-1$.
:::

## Là où il n'y a pas de tangente {#S4}

Pour $f(x) = \lvert x - 2 \rvert$ en $2$, le taux vaut $\dfrac{\lvert h \rvert}{h}$ : $1$ si $h > 0$, $-1$ si $h < 0$. Les deux côtés ne s'accordent pas.

:::definition id=def-derivable titre="Fonction dérivable en un point"
$f$ est **dérivable en** $a$ si son taux d'accroissement entre $a$ et $a + h$ a une limite quand $h$ tend vers $0$, et si cette limite est un nombre. Elle ne l'est pas en une pointe, en un saut, ni là où la tangente est verticale.
:::

En $0$, le taux de $\sqrt{x}$ vaut $\dfrac{1}{\sqrt{h}}$, qui tend vers $+\infty$ : la tangente est verticale, et la fonction n'est pas dérivable en $0$.

:::propriete id=prop-derivable-continue titre="Dérivable, donc continue"
Si $f$ est dérivable en $a$, alors $f$ est continue en $a$. La réciproque est fausse.
:::

:::demonstration de=prop-derivable-continue
**Idée.** Si la pente est un nombre, un petit pas ne peut pas produire un saut.

1. On note $T$ le taux entre $a$ et $a + h$. Alors $f(a + h) - f(a) = T \times h$.
2. Quand $h$ tend vers $0$, $T$ tend vers $f'(a)$, un nombre : le produit $T \times h$ tend vers $0$.
3. Donc $f(a + h)$ tend vers $f(a)$ : $f$ est continue en $a$.
4. La réciproque est fausse : $\lvert x \rvert$ est continue en $0$ et n'y est pas dérivable.
:::

:::finance sans_donnees="exemple fictif : une option d'achat au prix de 50 €"
Une option d'achat à $50$ € rapporte, à sa date, $S - 50$ si le titre vaut $S > 50$, et $0$ sinon. La pente du gain est $0$ au-dessous de $50$ €, $1$ au-dessus, et n'existe pas en $50$. Le vendeur se protège en détenant une part du titre égale à cette pente : à la pointe, il hésite entre rien et un titre entier.
:::

:::definition id=def-fonction-derivee titre="Fonction dérivée"
La **fonction dérivée** de $f$, notée $f'$, associe à chaque $x$ où $f$ est dérivable le nombre dérivé $f'(x)$. Pour $f(x) = x^2$, $f'(x) = 2x$.
:::

La courbe de $f$ donne des hauteurs, celle de $f'$ donne des pentes. Un avion à $5$ km d'altitude peut descendre : $f$ positive, $f'$ négative. Pour $\dfrac{x^3}{3} - 4x$, la tangente est horizontale en $-2$ et en $2$ : un sommet et un creux.

:::python
```python
for h in [1, 0.1, 0.01, 0.001]:
    taux = ((1 + h)**3 - 1) / h
    print(h, round(taux, 4))
```
```sortie
1 7.0
0.1 3.31
0.01 3.0301
0.001 3.003
```
:::

La limite est $3$. Mais avec `h = 1e-16`, le programme affiche `0.0` : l'ordinateur garde environ seize chiffres et arrondit $1 + h$ à $1$. En pratique, on prend $h$ petit, mais pas trop.

:::point id=P4 type=nombre reponse="-4"
En quelle abscisse la fonction $f(x) = \lvert 3x + 12 \rvert$ n'est-elle pas dérivable ?
:::

## Comme un quant {#S5}

**Revenir à la définition.** $x\lvert x \rvert$ a-t-elle une dérivée en $0$ ? Le taux vaut $\lvert h \rvert$, qui tend vers $0$ : oui, et elle vaut $0$. Une valeur absolue ne fait pas toujours une pointe.

**Choisir la bonne inconnue.** Pour trouver les tangentes à $y = x^2$ qui passent par $(0 \, ; -4)$, on cherche le point de contact $a$, pas la droite. La tangente en $a$ est $y = 2ax - a^2$ ; elle passe par le point si $a^2 = 4$.

**Calculer avec une lettre.** La tangente à $y = \dfrac{1}{x}$ en $a > 0$ coupe les axes en $2a$ et en $\dfrac{2}{a}$. L'aire du triangle vaut $\dfrac{1}{2} \times 2a \times \dfrac{2}{a} = 2$, quel que soit le point.

**Se méfier d'une réponse.** La formule symétrique $\dfrac{f(a+h) - f(a-h)}{2h}$ donne $0$ pour $\lvert x \rvert$ en $0$, où il n'y a pas de dérivée. Un programme répond toujours quelque chose.

**Traduire une phrase.** « La dette augmente, mais de moins en moins vite » : $D' > 0$, et la dérivée de $D'$ est négative.

:::resume
- Taux d'accroissement : $\dfrac{f(a+h) - f(a)}{h}$, la pente d'une corde.
- Nombre dérivé $f'(a)$ : sa limite quand $h$ tend vers $0$. On développe, on simplifie par $h$, puis on passe à la limite.
- Unité : celle de $f$ par celle de $x$.
- Tangente en $a$ : $y = f(a) + f'(a)(x - a)$.
- Dérivable donc continue ; la réciproque est fausse.
- $f$ donne la hauteur, $f'$ la pente : leurs signes sont indépendants.
:::

:::references
- [exo7-analyse] couvre : dérivée en un point, tangente, dérivable et continue, dérivées usuelles ; en français.
- [mit-18-01] couvre : dérivée par la définition, interprétation comme vitesse et comme pente, en vidéo ; en anglais.
:::
