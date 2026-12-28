## Couper un rectangle en deux {#S1}

:::presentation
Tu sais calculer une intégrale dès que tu connais une primitive. Mais un produit comme $8t\,e^{-t/2}$, un logarithme ou une fraction ne livrent pas la leur d'un coup d'œil. Ce chapitre te donne trois outils : échanger une surface contre une autre, changer la graduation de l'axe, couper une fraction en deux. Le plus difficile n'est pas de s'en servir, c'est de prendre le bon. Au bout, tu décides si une dose est acceptable, tu mesures le temps qu'il faut à un produit pour s'imposer, et tu calcules des intégrales dans le style des entretiens.
:::

:::objectifs
- Expliquer l'intégration par parties avec un rectangle, et la démontrer.
- Choisir le facteur que l'on dérive, et intégrer $\ln x$.
- Changer de variable en changeant la fonction, la largeur **et** les bornes.
- Couper une fraction comme $\dfrac{1}{x(x+1)}$ en deux morceaux.
- Choisir l'outil d'un coup d'œil, et contrôler le résultat.
:::

Le laboratoire, la pompe, la voiture, le cours et le produit nouveau sont des exemples fictifs. Le modèle de concentration est simplifié : ce n'est pas une règle de dosage.

Après une prise, la concentration dans le sang est $c(t) = 8t\,e^{-t/2}$ mg/L au bout de $t$ heures. L'**exposition** (*area under the curve*, l'aire sous la courbe) est $\int_0^6 c(t)\,\mathrm{d}t$, en mg·h/L. Il faut intégrer un produit.

L'idée qui vient d'abord est fausse : le produit de deux primitives n'est pas une primitive du produit. Avec $H(x) = \dfrac{x^2}{2}e^x$, on trouve $H'(x) = xe^x + \dfrac{x^2}{2}e^x$. Il y a un morceau de trop, car un produit grandit par **deux** bandes.

Une courbe monte de $(1 \, ; 1)$ à $(4 \, ; 6)$. La surface sous la courbe et la surface à sa gauche se partagent ce qui reste du grand rectangle quand on enlève le petit : $24 - 1 = 23$. Qui connaît l'une connaît l'autre.

:::propriete id=prop-parties titre="Intégration par parties"
Soient $u$ et $v$ deux fonctions dérivables sur $[a \, ; b]$, de dérivées continues. Alors
$$\int_a^b u(x)\,v'(x)\,\mathrm{d}x = \big[u(x)\,v(x)\big]_a^b - \int_a^b u'(x)\,v(x)\,\mathrm{d}x.$$
:::

:::demonstration de=prop-parties
**Idée.** Lire à l'envers la règle de dérivation du produit.

1. $(uv)' = u'v + uv'$. Cette fonction est continue, car $u$, $v$, $u'$ et $v'$ le sont.
2. $uv$ en est une primitive, donc $\big[uv\big]_a^b = \int_a^b u'v + \int_a^b uv'$.
3. On isole le second morceau : $\int_a^b uv' = \big[uv\big]_a^b - \int_a^b u'v$.
:::

On ne supprime pas une intégrale, on l'échange contre une autre. L'échange est utile si la nouvelle est plus simple. Et n'importe quelle primitive convient pour $v$ : ajouter une constante change le crochet et l'intégrale qui reste de la même quantité.

:::point id=P1 type=nombre reponse="8"
On sait que $u(0) = 1$, $u(2) = 4$, $v(0) = 2$, $v(2) = 5$, et que $\int_0^2 u'(x)v(x)\,\mathrm{d}x = 10$. Que vaut $\int_0^2 u(x)v'(x)\,\mathrm{d}x$ ?
:::

## Qui dériver ? {#S2}

On dérive le facteur qui se simplifie en dérivant, à condition de savoir remonter l'autre. Une puissance de $x$ descend d'un cran ; une exponentielle ne change presque pas. Un logarithme devient une simple fraction, alors qu'on ne sait pas encore le remonter : c'est lui que l'on dérive.

:::exemple titre="Une puissance et une exponentielle"
Calcule $\int_0^1 xe^x\,\mathrm{d}x$.

--- solution ---

1. $u = x$ et $v' = e^x$, donc $u' = 1$ et $v = e^x$.
2. $\big[xe^x\big]_0^1 = e$, et $\int_0^1 1 \times e^x\,\mathrm{d}x = e - 1$.
3. L'intégrale vaut $e - (e - 1) = 1$.
:::

Avec les rôles inversés, il resterait $\dfrac{x^2}{2}e^x$ : l'égalité serait vraie, mais la puissance monterait. Ce n'est pas faux, c'est inutile.

:::propriete id=prop-ln titre="Une primitive du logarithme"
Sur $]0 \, ; +\infty[$, $x\ln x - x$ est une primitive de $\ln x$.
:::

:::demonstration de=prop-ln
**Idée.** Il y a un second facteur, invisible : $\ln x = 1 \times \ln x$.

1. Pour $k > 0$, sur l'intervalle entre $1$ et $k$, on prend $u = \ln x$ et $v' = 1$, donc $u' = \dfrac{1}{x}$ et $v = x$.
2. $\int_1^k \ln x\,\mathrm{d}x = \big[x\ln x\big]_1^k - \int_1^k 1\,\mathrm{d}x = k\ln k - k + 1$.
3. Contrôle : la dérivée de $x\ln x - x$ est $\ln x + 1 - 1 = \ln x$.
:::

:::attention
$\dfrac{1}{x}$ est la **dérivée** de $\ln x$, pas sa primitive. L'erreur se voit : $\left[\dfrac{1}{x}\right]_1^e$ est négatif, alors que $\ln x$ est positif sur $[1 \, ; e]$.
:::

:::exemple titre="L'exposition du laboratoire"
Calcule $\int_0^6 8t\,e^{-t/2}\,\mathrm{d}t$ et compare au seuil de $28$ mg·h/L.

--- solution ---

1. $u = 8t$ et $v' = e^{-t/2}$, donc $u' = 8$ et $v = -2e^{-t/2}$.
2. Le crochet vaut $\big[-16t\,e^{-t/2}\big]_0^6 = -96e^{-3}$.
3. Il reste $\int_0^6 -16e^{-t/2}\,\mathrm{d}t = \big[32e^{-t/2}\big]_0^6 = 32e^{-3} - 32$.
4. L'exposition vaut $-96e^{-3} - 32e^{-3} + 32 = 32 - 128e^{-3} \approx 25{,}63$ mg·h/L : sous le seuil.
:::

Multiplier le pic par la durée donnait environ $35$ mg·h/L et faisait refuser la dose. Si l'on attend $8$ heures, l'exposition atteint $29{,}07$ mg·h/L et dépasse le seuil : la durée fait partie de la question.

:::point id=P2 type=expression reponse="e"
Calcule $\int_0^1 (x + 1)e^x\,\mathrm{d}x$. Donne la valeur exacte.
:::

## Changer de graduation {#S3}

Une pompe débite $90$ mL par heure pendant $2$ heures : $180$ mL. En minutes, la durée devient $120$, et le débit $1{,}5$ mL par minute. La largeur est multipliée par $60$, la hauteur divisée par $60$, la surface ne change pas. Oublier la hauteur donnerait $10\,800$ mL.

L'exposition, elle, n'est pas un volume. Une concentration garde la même valeur que l'on compte en heures ou en minutes : seule la largeur change, et le résultat change d'unité. $25{,}63$ mg·h/L s'écrit $1\,538$ mg·min/L ; c'est la même exposition.

Changer de variable, c'est changer la graduation de l'axe. Avec $u = 2x + 1$, chaque tranche devient deux fois plus large : $\mathrm{d}u = 2\,\mathrm{d}x$. Avec $u = x^2 + 1$, l'étirement dépend de l'endroit : une tranche de $0{,}01$ devient $0{,}02$ près de $1$ et $0{,}06$ près de $3$. L'étirement est la dérivée : $\mathrm{d}u = u'(x)\,\mathrm{d}x$.

:::propriete id=prop-changement titre="Changement de variable"
Soient $u$ une fonction dérivable sur $[a \, ; b]$, de dérivée continue, et $f$ une fonction continue sur l'intervalle des valeurs de $u$. Alors
$$\int_a^b f(u(x))\,u'(x)\,\mathrm{d}x = \int_{u(a)}^{u(b)} f(u)\,\mathrm{d}u.$$
:::

:::demonstration de=prop-changement
**Idée.** Lire à l'envers la dérivée d'une composée.

1. Soit $F$ une primitive de $f$. La dérivée de $F(u(x))$ est $f(u(x))\,u'(x)$, qui est continue.
2. L'intégrale de gauche vaut donc $F(u(b)) - F(u(a))$.
3. C'est aussi $\big[F(u)\big]_{u(a)}^{u(b)}$, l'intégrale de droite.
:::

:::exemple titre="Trois changements à la fois"
Calcule $\int_0^1 8x(x^2 + 1)^3\,\mathrm{d}x$.

--- solution ---

1. $u = x^2 + 1$, donc $\mathrm{d}u = 2x\,\mathrm{d}x$ et $8x\,\mathrm{d}x = 4\,\mathrm{d}u$.
2. Pour $x = 0$, $u = 1$ ; pour $x = 1$, $u = 2$.
3. $\int_1^2 4u^3\,\mathrm{d}u = \big[u^4\big]_1^2 = 15$.
:::

:::attention
Garder les anciennes bornes est la faute la plus courante. L'autre piège : écrire $x$ en fonction de $u$ alors que deux valeurs de $x$ donnent le même $u$. Pour $\int_{-1}^1 x^2\,\mathrm{d}x$ avec $u = x^2$, $x = \sqrt{u}$ est faux à gauche de $0$. On coupe l'intervalle en $0$.
:::

Les livres anglais écrivent souvent $\int f(x)\,\mathrm{d}x$, sans bornes : ce signe désigne alors les primitives de $f$, et non un nombre.

:::finance sans_donnees="exemple fictif : un cours modélisé par une fonction dérivable, de 80 € à 100 €"
Un cours $S(t)$, strictement positif et de dérivée continue, passe de $80$ à $100$ €. La somme de ses hausses en proportion est $\int_0^1 \dfrac{S'(t)}{S(t)}\,\mathrm{d}t = \int_{80}^{100} \dfrac{\mathrm{d}u}{u} = \ln\dfrac{5}{4} \approx 0{,}223$. C'est le rendement logarithmique : il ne dépend que des deux bouts. Les cours réels sont trop irréguliers pour ce calcul ; il faudra un autre outil, bien plus loin dans le parcours.
:::

En mécanique, la même formule fabrique l'énergie cinétique : avec $u = v(t)$ et un départ à l'arrêt, $\int_0^T m\,v'(t)\,v(t)\,\mathrm{d}t = \dfrac{1}{2}m\,v(T)^2$. Pour $900$ kg et $20$ m/s : $180$ kJ.

:::point id=P3 type=vecteur reponse="(3 ; 15)"
Dans $\int_1^3 \dfrac{2x + 2}{x^2 + 2x}\,\mathrm{d}x$, on pose $u = x^2 + 2x$. Donne le couple (nouvelle borne du bas ; nouvelle borne du haut).
:::

## Couper une fraction {#S4}

$\dfrac{1}{2} - \dfrac{1}{3} = \dfrac{1}{6}$ et $\dfrac{1}{3} - \dfrac{1}{4} = \dfrac{1}{12}$ : un produit au dénominateur cache une différence.

:::propriete id=prop-fraction titre="Couper en deux fractions simples"
Pour $a > 0$ et $x > 0$ : $\dfrac{1}{x(x + a)} = \dfrac{1}{a}\left(\dfrac{1}{x} - \dfrac{1}{x + a}\right)$.
:::

:::demonstration de=prop-fraction
**Idée.** Mettre le côté droit au même dénominateur.

1. $\dfrac{1}{x} - \dfrac{1}{x + a} = \dfrac{(x + a) - x}{x(x + a)} = \dfrac{a}{x(x + a)}$.
2. On divise par $a$, qui n'est pas nul.
:::

:::exemple titre="Deux logarithmes"
Calcule $\int_1^3 \dfrac{\mathrm{d}x}{x(x + 1)}$.

--- solution ---

1. $\dfrac{1}{x(x+1)} = \dfrac{1}{x} - \dfrac{1}{x+1}$. Contrôle en $x = 1$ : $\dfrac{1}{2} = 1 - \dfrac{1}{2}$.
2. $\big[\ln x\big]_1^3 = \ln 3$ et $\big[\ln(x+1)\big]_1^3 = \ln 4 - \ln 2 = \ln 2$.
3. L'intégrale vaut $\ln 3 - \ln 2 = \ln\dfrac{3}{2} \approx 0{,}405$.
:::

Un produit nouveau se répand à la vitesse $p(1 - p)$ par an, où $p$ est la part des clients convaincus. Le temps pour passer de $20$ à $80$ % est $\int_{0{,}2}^{0{,}8} \dfrac{\mathrm{d}p}{p(1-p)}$. Comme $\dfrac{1}{p(1-p)} = \dfrac{1}{p} + \dfrac{1}{1-p}$, une primitive est $\ln\dfrac{p}{1-p}$, et la durée vaut $2\ln 4 \approx 2{,}77$ années. Passer de $1$ à $20$ % en demande $3{,}21$, et de $80$ à $99$ % autant : le modèle est symétrique, c'est le milieu qui va vite.

Devant une intégrale, trois questions, dans cet ordre. Une dérivée est-elle déjà là, à un nombre près ? On change de variable. Sinon, est-ce un produit de deux familles différentes, ou un logarithme seul ? Par parties. Sinon, une fraction dont le bas est un produit ? On la coupe. Si rien ne marche, on appelle $u$ ce qui gêne, et l'on regarde ce que cela donne.

:::point id=P4 type=ensemble forme=numeros reponse="{1 ; 3}"
Lesquelles de ces intégrales s'attaquent d'abord par parties ? Écris leurs numéros.

1. $\int_0^1 xe^{-2x}\,\mathrm{d}x$
2. $\int_0^1 x\sqrt{x^2+3}\,\mathrm{d}x$
3. $\int_1^2 x\ln x\,\mathrm{d}x$
4. $\int_1^2 \dfrac{\mathrm{d}x}{x(x+5)}$
:::

## Comme un quant {#S5}

**Choisir la bonne primitive.** Pour $\int_0^1 \ln(1+x)\,\mathrm{d}x$, on dérive le logarithme et l'on prend $v = 1 + x$ plutôt que $v = x$ : la fraction disparaît. On trouve $2\ln 2 - 1$.

**Donner la puissance à une seule lettre.** Dans $\int_0^1 x(1-x)^{50}\,\mathrm{d}x$, on pose $u = 1 - x$. Il reste $\dfrac{1}{51} - \dfrac{1}{52} = \dfrac{1}{2\,652}$.

**Lire la formule de droite à gauche.** Pour $\int_0^1 e^{\sqrt{x}}\,\mathrm{d}x$, on écrit $x = u^2$ : il apparaît $2u\,\mathrm{d}u$, et le résultat est $2$.

**Retourner l'intervalle.** Poser $u = a + b - x$ montre que $\int_a^b f(x)\,\mathrm{d}x = \int_a^b f(a + b - x)\,\mathrm{d}x$. En additionnant les deux écritures, une intégrale sans primitive simple peut devenir une constante : $\int_0^4 \dfrac{\sqrt{x}}{\sqrt{x} + \sqrt{4-x}}\,\mathrm{d}x = 2$.

**Relier au lieu de calculer.** Avec $I_n = \int_0^1 x^n e^x\,\mathrm{d}x$, on obtient $I_n = e - nI_{n-1}$. La formule est exacte, mais un programme qui l'applique vingt fois multiplie son erreur d'arrondi par $1$, par $2$, jusqu'à $20$ : il annonce environ $-129$ pour $I_{20}$, qui est pourtant compris entre $0$ et $\dfrac{e}{21} \approx 0{,}13$. Une borne simple vaut mieux qu'une confiance aveugle.

:::resume
- Par parties : $\int_a^b uv' = \big[uv\big]_a^b - \int_a^b u'v$. C'est la règle du produit, lue à l'envers.
- On dérive ce qui se simplifie : une puissance de $x$ face à une exponentielle, le logarithme face à une puissance.
- $x\ln x - x$ est une primitive de $\ln x$ sur $]0 \, ; +\infty[$.
- Changement de variable : la fonction, la largeur ($\mathrm{d}u = u'(x)\,\mathrm{d}x$) et les bornes changent ensemble.
- $\dfrac{1}{x(x+a)} = \dfrac{1}{a}\left(\dfrac{1}{x} - \dfrac{1}{x+a}\right)$ : on teste toujours la découpe sur une valeur.
- Trois erreurs à surveiller : dériver le mauvais facteur, garder les anciennes bornes, perdre un signe moins en ouvrant la parenthèse.
:::

:::references
- [mit-18-01] couvre : intégration par parties, changement de variable et décomposition des fractions, en vidéo ; en anglais.
:::
