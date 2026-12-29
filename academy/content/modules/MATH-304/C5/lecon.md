## Trop court pour être une note {#S1}

:::presentation
Les séries de Fourier décrivent les signaux qui se répètent. Mais un claquement, un éclair ou une impulsion laser n'arrivent qu'une fois. La transformée de Fourier étend l'idée à ces signaux. Elle révèle aussi une règle profonde : ce qui est bref ne peut pas avoir une fréquence précise.
:::

:::objectifs
- Lire le spectre d'un signal.
- Calculer la transformée d'une porte, d'une exponentielle et d'une gaussienne.
- Utiliser les règles : décalage, dérivée, énergie.
- Relier la largeur d'un signal et celle de son spectre.
:::

## Lire un spectre {#S2}

:::definition id=def-spectre titre="Spectre, fréquence, pulsation"
Le spectre d'un signal indique, pour chaque fréquence, l'amplitude de l'onde correspondante. La fréquence $\nu$ se compte en hertz (tours par seconde), la pulsation $\omega = 2\pi \nu$ en radians par seconde.
:::

Un signal de période $T$ a un spectre fait de raies, espacées de $\dfrac{2\pi}{T}$. Quand la période devient très grande, les raies se rapprochent. Pour un signal qui ne se répète jamais, elles forment une courbe continue.

:::attention
Pour enregistrer une fréquence $\nu$, il faut plus de $2\nu$ mesures par seconde. Sinon, elle réapparaît sous une fausse fréquence, plus basse : c'est le repliement.
:::

:::point id=P1 type=nombre reponse="8"
Un signal se répète toutes les 0,25 s. Sa pulsation vaut $\pi$ fois un nombre. Lequel ?
:::

## La transformée de Fourier {#S3}

:::definition id=def-transformee titre="Transformée de Fourier"
Pour un signal $f$ d'aire finie,
$$\hat{f}(\omega) = \int_{-\infty}^{+\infty} f(t) \, \mathrm{e}^{-i\omega t} \, \mathrm{d}t, \qquad f(t) = \frac{1}{2\pi} \int_{-\infty}^{+\infty} \hat{f}(\omega) \, \mathrm{e}^{i\omega t} \, \mathrm{d}\omega.$$
La seconde formule reconstruit le signal, quand $\hat{f}$ est elle aussi d'aire finie.
:::

L'exponentielle $\mathrm{e}^{-i\omega t} = \cos(\omega t) - i \sin(\omega t)$ mesure les cosinus et les sinus en un seul calcul. Certains livres placent le facteur $2\pi$ ailleurs : vérifie toujours la convention.

:::exemple titre="La porte et l'exponentielle"
Porte : 1 entre $-1$ et 1. Exponentielle : $\mathrm{e}^{-at}$ pour $t \geq 0$, avec $a > 0$.

--- solution ---

Porte : $\displaystyle\int_{-1}^{1} \cos(\omega t) \, \mathrm{d}t = \frac{2 \sin \omega}{\omega}$, car la partie en sinus est impaire. Exponentielle : $\displaystyle\int_0^{+\infty} \mathrm{e}^{-(a + i\omega)t} \, \mathrm{d}t = \frac{1}{a + i\omega}$.
:::

:::propriete id=prop-regles titre="Trois règles"
- Décaler $f$ de $t_0$ multiplie $\hat{f}$ par $\mathrm{e}^{-i\omega t_0}$, un nombre de module 1.
- Dériver $f$ multiplie $\hat{f}$ par $i\omega$, si $f$ s'annule à l'infini.
- L'énergie se conserve : $\displaystyle\int |f(t)|^2 \, \mathrm{d}t = \frac{1}{2\pi} \int |\hat{f}(\omega)|^2 \, \mathrm{d}\omega$.
:::

:::demonstration de=prop-regles
Décalage : on pose $s = t - t_0$ dans l'intégrale. Dérivée : on intègre par parties, $\int f'(t) \, \mathrm{e}^{-i\omega t} \, \mathrm{d}t = 0 + i\omega \int f(t) \, \mathrm{e}^{-i\omega t} \, \mathrm{d}t$. La conservation de l'énergie est la version continue de l'égalité de Parseval. Elle est admise ici.
:::

:::point id=P2 type=nombre reponse="20"
Un signal vaut 5 de $t = -1$ à $t = 3$, et 0 ailleurs. Combien vaut $\hat{f}(0)$ ?
:::

## La cloche de Gauss {#S4}

:::propriete id=thm-gauss titre="Transformée d'une gaussienne"
Si $f(t) = \mathrm{e}^{-\frac{t^2}{2\sigma^2}}$, alors
$$\hat{f}(\omega) = \sigma \sqrt{2\pi} \, \mathrm{e}^{-\frac{\sigma^2 \omega^2}{2}}.$$
Une cloche de largeur $\sigma$ donne une cloche de largeur $\dfrac{1}{\sigma}$.
:::

:::demonstration de=thm-gauss
Prenons $\sigma = 1$. Alors $f'(t) = -t f(t)$. On transforme les deux côtés. À gauche, on obtient $i\omega \hat{f}(\omega)$. À droite, multiplier par $t$ revient à prendre $i$ fois la dérivée de la transformée, donc $-i \hat{f}'(\omega)$. Il reste $\hat{f}'(\omega) = -\omega \hat{f}(\omega)$, dont la solution est $\hat{f}(0) \, \mathrm{e}^{-\frac{\omega^2}{2}}$. Et $\hat{f}(0) = \sqrt{2\pi}$, l'aire sous la cloche. Pour un autre $\sigma$, on change de variable.
:::

:::point id=P3 type=nombre reponse="5"
Une cloche a une largeur $\sigma = 0{,}2$. Quelle est la largeur de son spectre ?
:::

## Durée contre précision {#S5}

:::propriete id=thm-largeurs titre="Inégalité des largeurs"
Soit $\Delta t$ l'écart type du temps, pondéré par $|f(t)|^2$, et $\Delta \omega$ celui de la pulsation, pondéré par $|\hat{f}(\omega)|^2$. Alors
$$\Delta t \times \Delta \omega \geq \frac{1}{2}.$$
L'égalité n'a lieu que pour une cloche de Gauss.
:::

Cette inégalité est admise ici. En physique quantique, la quantité de mouvement d'une particule est proportionnelle à la pulsation de son onde dans l'espace. La même inégalité devient le principe d'incertitude de Heisenberg.

En pratique, retiens l'ordre de grandeur : pour connaître une fréquence à $\Delta \nu$ près, il faut observer pendant environ $\dfrac{1}{\Delta \nu}$ secondes.

:::point id=P4 type=nombre reponse="10"
Une impulsion a une durée $\Delta t = 0{,}05$ s. Quelle est la plus petite valeur possible de $\Delta \omega$, en radians par seconde ?
:::

## Comme en examen {#S6}

:::exemple titre="Deux flous de suite"
Flouter une image par une cloche de largeur $\sigma$ multiplie sa transformée par $\mathrm{e}^{-\frac{\sigma^2 \omega^2}{2}}$. On enchaîne $\sigma = 3$ et $\sigma = 4$.

--- solution ---

Les exposants s'ajoutent : $-\dfrac{(9 + 16) \omega^2}{2}$. C'est un seul flou de largeur $\sqrt{25} = 5$. Voilà pourquoi la somme de deux variables normales indépendantes est normale, avec des variances qui s'ajoutent.
:::

:::exemple titre="Une intégrale sans primitive"
Calcule $I = \displaystyle\int_{-\infty}^{+\infty} \left(\frac{\sin \omega}{\omega}\right)^2 \mathrm{d}\omega$.

--- solution ---

L'énergie de la porte vaut 2. Dans le spectre, elle vaut $\dfrac{1}{2\pi} \times 4 I$. Donc $I = \pi$.
:::

## Récapitulatif {#S7}

:::resume
- Signal périodique : des raies. Signal unique : un spectre continu.
- $\hat{f}(0)$ est l'aire du signal.
- Dériver multiplie par $i\omega$.
- Une cloche $\sigma$ donne une cloche $\frac{1}{\sigma}$.
- Bref dans le temps, large en fréquence.
:::

:::references
- [boas-methods] couvre : les transformées de Fourier et le théorème de Parseval ; ouvrage non vérifié en ligne.
- [mit-8-03sc] couvre : l'analyse de Fourier des ondes et des impulsions, et le lien entre durée et largeur du spectre.
:::
