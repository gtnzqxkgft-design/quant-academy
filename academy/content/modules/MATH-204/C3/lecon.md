## Appuyer, puis lâcher {#S1}

:::presentation
Un ressort, un pendule, un circuit radio, la suspension d'une voiture : tous obéissent à la même équation, avec une dérivée seconde. Ce chapitre la résout entièrement. Une équation du second degré suffit, et son discriminant raconte le mouvement.
:::

:::objectifs
- Passer d'une équation différentielle à son équation caractéristique.
- Écrire toutes les solutions dans les trois cas.
- Trouver les deux constantes avec une position et une vitesse.
- Dire si un oscillateur rebondit, revient au plus vite ou traîne.
:::

## Essayer une exponentielle {#S2}

:::definition id=def-caracteristique titre="Équation caractéristique"
Pour $a\,y'' + b\,y' + c\,y = 0$, avec $a$, $b$, $c$ constants, on essaie $y = e^{rx}$. Elle convient quand $a r^2 + b r + c = 0$. C'est l'**équation caractéristique**.
:::

Chaque dérivée fait sortir un facteur $r$ : $y' = r e^{rx}$ et $y'' = r^2 e^{rx}$. On met $e^{rx}$ en facteur, et il n'est jamais nul.

:::point id=P1 type=nombre reponse="3"
$y'' - 5y' + 6y = 0$. Quelle est la plus grande valeur de $r$ pour laquelle $e^{rx}$ convient ?
:::

## Deux racines {#S3}

:::propriete id=prop-superposition titre="Superposition"
Si $y_1$ et $y_2$ vérifient $a\,y'' + b\,y' + c\,y = 0$, alors $A y_1 + B y_2$ aussi, pour toutes les constantes $A$ et $B$.
:::

:::demonstration de=prop-superposition
On remplace $y$ par $A y_1 + B y_2$ et on regroupe : le résultat est $A$ fois le premier membre écrit pour $y_1$, plus $B$ fois le premier membre écrit pour $y_2$. Les deux valent $0$.
:::

:::methode titre="Trouver les constantes"
1. Écris $y(0)$ : une première équation en $A$ et $B$.
2. Dérive, puis écris $y'(0)$ : la seconde.
3. Résous le système, puis vérifie en remplaçant.
:::

:::point id=P2 type=nombre reponse="3"
$y = 2e^{x} + Be^{-x}$ et $y(0) = 5$. Que vaut $B$ ?
:::

## Une seule racine {#S4}

:::propriete id=prop-double titre="Racine double"
Si l'équation caractéristique a une racine double $r$, les solutions sont $(A + Bx)e^{rx}$.
:::

:::demonstration de=prop-double
Pour $y = xe^{rx}$, on a $y' = (1 + rx)e^{rx}$ et $y'' = (2r + r^2x)e^{rx}$. En remplaçant, on obtient $\left[(ar^2 + br + c)x + (2ar + b)\right]e^{rx}$. La première parenthèse est nulle, car $r$ est racine. La seconde aussi, car une racine double vaut $r = -\frac{b}{2a}$.
:::

:::point id=P3 type=nombre reponse="3"
$y'' - 6y' + 9y = 0$. Quelle est la racine double ?
:::

## Des racines complexes {#S5}

:::propriete id=prop-trois-cas titre="Les trois cas"
Soit $\Delta$ le discriminant de l'équation caractéristique.
- $\Delta > 0$, racines $r_1$ et $r_2$ : $Ae^{r_1x} + Be^{r_2x}$.
- $\Delta = 0$, racine $r$ : $(A + Bx)e^{rx}$.
- $\Delta < 0$, racines $\alpha \pm i\beta$ : $e^{\alpha x}(A\cos\beta x + B\sin\beta x)$.
:::

Le troisième cas vient de la formule d'Euler : $e^{(\alpha + i\beta)x} = e^{\alpha x}(\cos\beta x + i\sin\beta x)$. Comme l'équation a des coefficients réels, la partie réelle et la partie imaginaire sont chacune une solution.

:::attention
La partie réelle va dans l'exponentielle, la partie imaginaire dans le cosinus et le sinus. Échanger les deux est l'erreur la plus fréquente du chapitre.
:::

:::point id=P4 type=nombre reponse="3"
$r^2 + 4r + 13 = 0$ a pour racines $\alpha \pm i\beta$, avec $\beta > 0$. Que vaut $\beta$ ?
:::

## Le rythme propre {#S6}

:::definition id=def-pulsation titre="Pulsation propre"
Une masse $m$ sur un ressort de raideur $k$, sans frottement, vérifie $m x'' + k x = 0$. Elle oscille avec la **pulsation propre** $\omega = \sqrt{\frac{k}{m}}$, en radians par seconde. Un aller-retour dure $T = \frac{2\pi}{\omega}$.
:::

La durée ne dépend pas de la hauteur du lâcher. Un grand mouvement va plus loin, mais plus vite.

:::point id=P5 type=nombre reponse="5" unite="rad/s"
Une masse de $2$ kg est accrochée à un ressort de raideur $50$ N/m. Quelle est sa pulsation propre ?
:::

## L'amortisseur {#S7}

:::definition id=def-regimes titre="Les trois régimes"
Pour $m x'' + c x' + k x = 0$, la valeur $c = 2\sqrt{mk}$ est l'**amortissement critique**.
- En dessous : la masse oscille en s'éteignant.
- À cette valeur : elle revient au plus vite, sans osciller.
- Au-dessus : elle revient sans osciller, mais plus lentement.
:::

:::methode titre="Lire un mouvement amorti"
1. Compare $c$ à $2\sqrt{mk}$.
2. En dessous, l'amplitude suit $e^{-ct/(2m)}$.
3. La pulsation devient $\sqrt{\frac{k}{m} - \left(\frac{c}{2m}\right)^2}$, un peu plus petite que sans frottement.
:::

:::point id=P6 type=nombre reponse="6"
$x'' + cx' + 9x = 0$. Pour quelle valeur positive de $c$ l'amortissement est-il critique ?
:::

## Comme en examen {#S8}

:::exemple titre="Une suspension complète"
$x'' + 4x' + 13x = 0$, avec $x(0) = 3$ et $x'(0) = 0$. Trouve $x(t)$.

--- solution ---

1. Équation caractéristique : $r^2 + 4r + 13 = 0$, avec $\Delta = 16 - 52 = -36$.
2. Racines : $-2 \pm 3i$, donc $x = e^{-2t}(A\cos 3t + B\sin 3t)$.
3. Position : $x(0) = A = 3$.
4. Vitesse : $x'(0) = -2A + 3B = 0$, donc $B = 2$.
5. Réponse : $x = e^{-2t}(3\cos 3t + 2\sin 3t)$. Elle oscille et s'éteint.
:::

**Ton tour.** Refais cet exemple sur une feuille, sans regarder, avec $x(0) = 6$. Que deviennent $A$ et $B$ ? Pourquoi pouvais-tu le prévoir ?

## Récapitulatif {#S9}

:::resume
- On essaie $e^{rx}$ : il reste $ar^2 + br + c = 0$.
- $\Delta > 0$ : deux exponentielles.
- $\Delta = 0$ : $(A + Bx)e^{rx}$.
- $\Delta < 0$ : $e^{\alpha x}$ fois cosinus et sinus.
- Deux constantes : position et vitesse.
- Critique : $c = 2\sqrt{mk}$.
:::

:::references
- [mit-18-03] couvre : les équations du second ordre à coefficients constants, les racines complexes et l'amortissement ; en anglais.
:::
