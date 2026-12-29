## Changer de langue {#S1}

:::presentation
Un logarithme change les multiplications en additions. La transformée de Laplace change les dérivées en multiplications. Une équation différentielle devient alors une équation du collège : on isole $Y$, on coupe une fraction, on revient. Et si une machine s'allume en cours de route, rien ne se complique.
:::

:::objectifs
- Traduire une constante, une exponentielle, un cosinus.
- Traduire une dérivée, départ compris.
- Couper une fraction et revenir à la fonction.
- Résoudre une équation dont le second membre s'allume en route.
:::

## Le dictionnaire {#S2}

:::definition id=def-transformee titre="Transformée de Laplace"
Pour une fonction $f$ définie à partir de $t = 0$ : $F(s) = \int_0^{\infty} f(t)\,e^{-st}\,\mathrm{d}t$. En finance, c'est le **prix aujourd'hui** d'un revenu $f(t)$, avec un taux continu $s$.
:::

:::propriete id=prop-table titre="Les mots les plus utiles"
- $1$ devient $\frac{1}{s}$, et $t$ devient $\frac{1}{s^2}$.
- $e^{at}$ devient $\frac{1}{s - a}$, pour $s > a$.
- $\cos\omega t$ devient $\frac{s}{s^2 + \omega^2}$, et $\sin\omega t$ devient $\frac{\omega}{s^2 + \omega^2}$.
:::

:::demonstration de=prop-table
$\int_0^{\infty} e^{at}e^{-st}\,\mathrm{d}t = \int_0^{\infty} e^{-(s - a)t}\,\mathrm{d}t = \frac{1}{s - a}$ si $s > a$. Avec $a = 0$, on trouve $\frac{1}{s}$. Une intégration par parties donne $\frac{1}{s^2}$ pour $t$. Enfin $a = i\omega$ donne $\frac{1}{s - i\omega} = \frac{s + i\omega}{s^2 + \omega^2}$ : la partie réelle est celle du cosinus, la partie imaginaire celle du sinus.
:::

:::attention
Si $s$ est plus petit que $a$, l'aire est infinie et la formule ne veut plus rien dire.
:::

:::point id=P1 type=nombre reponse="2"
Que vaut la transformée de la constante $10$ en $s = 5$ ?
:::

## Dériver, c'est multiplier {#S3}

:::propriete id=prop-derivee titre="Transformée d'une dérivée"
$y'$ devient $sY - y(0)$. Et $y''$ devient $s^2Y - s\,y(0) - y'(0)$.
:::

:::demonstration de=prop-derivee
Par parties : $\int_0^{\infty} y'e^{-st}\,\mathrm{d}t = \left[y\,e^{-st}\right]_0^{\infty} + s\int_0^{\infty} y\,e^{-st}\,\mathrm{d}t$. Le crochet vaut $0 - y(0)$ quand $s$ est assez grand. On recommence avec $y'$ à la place de $y$ : $s(sY - y(0)) - y'(0)$.
:::

:::point id=P2 type=nombre reponse="7"
En $s = 2$, la transformée de $y$ vaut $6$. On sait que $y(0) = 5$. Que vaut celle de $y'$ ?
:::

## Couper, puis revenir {#S4}

:::propriete id=prop-cacher titre="Cacher un facteur"
Si $\frac{N(s)}{(s - a)(s - b)} = \frac{A}{s - a} + \frac{B}{s - b}$ avec $a \neq b$, alors $A = \frac{N(a)}{a - b}$ et $B = \frac{N(b)}{b - a}$.
:::

:::demonstration de=prop-cacher
Multiplions tout par $s - a$ : $\frac{N(s)}{s - b} = A + B\,\frac{s - a}{s - b}$. En $s = a$, le dernier terme disparaît. Il reste $A = \frac{N(a)}{a - b}$. Même geste pour $B$.
:::

:::point id=P3 type=nombre reponse="3"
$\frac{12}{s(s + 4)} = \frac{A}{s} + \frac{B}{s + 4}$. Que vaut $A$ ?
:::

## Du début à la fin {#S5}

:::methode titre="Résoudre avec Laplace"
1. Traduis chaque terme, sans oublier le départ.
2. Isole $Y$ : c'est une fraction en $s$.
3. Coupe-la, puis relis chaque morceau dans le dictionnaire.
4. Contrôle deux points : le départ et l'arrivée.
:::

:::point id=P4 type=nombre reponse="4"
$y' + 5y = 20$, avec $y(0) = 0$. Vers quelle valeur va $y$ après un long moment ?
:::

## Quand ça oscille {#S6}

Un dénominateur $s^2 + \omega^2$ annonce une oscillation. Le $s$ du haut va au cosinus, le nombre du haut va au sinus, à condition d'y faire apparaître $\omega$. Un dénominateur qui se factorise annonce, lui, des exponentielles.

:::point id=P5 type=nombre reponse="3"
$\frac{12}{s^2 + 16}$ est la transformée d'un sinus. Quelle est son amplitude ?
:::

## L'interrupteur {#S7}

:::definition id=def-echelon titre="Échelon et impulsion"
L'**échelon** $u(t - a)$ vaut $0$ avant $a$, puis $1$. Il décrit un interrupteur. L'**impulsion** décrit un coup sec, donné en un instant : sa transformée vaut $1$ quand le coup est donné à $t = 0$.
:::

:::propriete id=prop-retard titre="Règle du retard"
Si $f(t)$ devient $F(s)$, alors la même fonction, démarrée $a$ secondes plus tard, devient $e^{-as}F(s)$.
:::

:::demonstration de=prop-retard
Avant $a$, tout est nul : l'intégrale est $\int_a^{\infty} f(t - a)e^{-st}\,\mathrm{d}t$. On pose $v = t - a$ : $\int_0^{\infty} f(v)e^{-s(v + a)}\,\mathrm{d}v = e^{-as}F(s)$.
:::

:::point id=P6 type=nombre reponse="0"
$y' + 2y = 8\,u(t - 6)$, avec $y(0) = 0$. Que vaut $y(5)$ ?
:::

## Comme en examen {#S8}

:::exemple titre="Allumer, puis éteindre"
$y' + y = 5$ pendant $2$ secondes, puis $y' + y = 0$. Au départ, $y = 0$. Que vaut $y$ à $t = 3$ ?

--- solution ---

1. Le second membre est $5 - 5u(t - 2)$.
2. $(s + 1)Y = \frac{5}{s} - \frac{5e^{-2s}}{s}$.
3. $\frac{5}{s(s + 1)}$ vient de $5(1 - e^{-t})$. La règle du retard donne l'autre morceau.
4. Après $2$ secondes : $y = 5(1 - e^{-t}) - 5(1 - e^{-(t - 2)})$.
5. $y(3) = 5(e^{-1} - e^{-3}) \approx 1{,}59$. Avant d'éteindre, $y(2) = 5(1 - e^{-2}) \approx 4{,}32$ : ça redescend bien.
:::

**Ton tour.** Un radiateur chauffe pendant une heure, puis s'éteint pendant une heure, puis recommence. Écris son second membre avec des échelons. Dessine la courbe de température **avant** de calculer.

## Récapitulatif {#S9}

:::resume
- $1 \to \frac{1}{s}$, $e^{at} \to \frac{1}{s - a}$.
- $y' \to sY - y(0)$.
- Produit en bas : coupe, en cachant un facteur.
- $s^2 + \omega^2$ : ça oscille.
- Retard de $a$ : multiplie par $e^{-as}$.
- Contrôle le départ et l'arrivée.
:::

:::references
- [mit-18-03] couvre : la transformée de Laplace, les fractions partielles, l'échelon et l'impulsion ; en anglais.
:::
