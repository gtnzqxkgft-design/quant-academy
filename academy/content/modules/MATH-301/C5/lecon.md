## Un taux tenu par un ressort {#S1}

:::presentation
Une grandeur loin de sa moyenne y revient, vite d'abord, puis lentement. Ce chapitre rassemble les équations différentielles linéaires utiles à un quant : le retour vers une moyenne, le second ordre, deux grandeurs liées, et l'équation de la chaleur, qui mène au prix des options.
:::

:::objectifs
- Résoudre $r' = a(b - r)$, et en tirer une demi-vie.
- Prévoir le comportement d'une solution à partir des racines.
- Séparer un système de deux équations.
- Vérifier une solution de l'équation de la chaleur.
:::

Les taux et les actions de ce chapitre sont fictifs.

## Revenir vers la moyenne {#S2}

:::propriete id=prop-retour titre="Retour vers la moyenne"
Si $r' = a(b - r)$, avec $a > 0$ et $r(0) = r_0$, alors
$$r(t) = b + (r_0 - b) \, e^{-at}$$
L'écart avec $b$ est divisé par deux tous les $\frac{\ln 2}{a}$ : c'est la **demi-vie**.
:::

:::demonstration de=prop-retour
Posons $e = r - b$. Alors $e' = r' = a(b - r) = -ae$, donc $e(t) = e(0) \, e^{-at}$. En remplaçant $e$ par $r - b$, on obtient la formule. L'écart est divisé par 2 quand $e^{-at} = \frac{1}{2}$, c'est-à-dire $at = \ln 2$.
:::

Toute équation $y' = -py + q$, avec $p > 0$, est de cette forme : la moyenne vaut $\frac{q}{p}$.

:::point id=P1 type=nombre reponse="3"
Un taux part de 9 %, et sa moyenne est de 1 %. Que vaut-il, en %, après deux demi-vies ?
:::

## Deux racines, un destin {#S3}

:::propriete id=prop-second titre="Second ordre"
On cherche les solutions de $y'' + by' + cy = 0$ sous la forme $e^{rt}$, où $r^2 + br + c = 0$.

- Deux racines réelles $r_1 \neq r_2$ : $y = Ae^{r_1 t} + Be^{r_2 t}$.
- Une racine double $r$ : $y = (A + Bt) \, e^{rt}$.
- Deux racines $p \pm iq$ : $y = e^{pt}(A\cos qt + B\sin qt)$.
:::

:::point id=P2 type=nombre reponse="3"
Quelle est la plus grande racine de l'équation caractéristique de $y'' - 5y' + 6y = 0$ ?
:::

## Deux grandeurs qui se tirent {#S4}

:::propriete id=prop-systeme titre="Système et valeurs propres"
Si la matrice $A$ a deux directions propres $V_1$ et $V_2$ distinctes, de valeurs propres $\lambda_1$ et $\lambda_2$, alors les solutions de $U' = AU$ sont
$$U(t) = \alpha \, e^{\lambda_1 t} V_1 + \beta \, e^{\lambda_2 t} V_2$$
Elles s'éteignent toutes si les deux valeurs propres ont une partie réelle négative.
:::

:::point id=P3 type=nombre reponse="5"
$u' = -u + v$ et $v' = u - v$, avec $u(0) = 8$ et $v(0) = 2$. Vers quelle valeur va $u$ ?
:::

## La chaleur et les options {#S5}

:::definition id=def-chaleur titre="Équation de la chaleur"
C'est l'équation $u_t = D \, u_{xx}$, avec $D > 0$. À gauche, la vitesse en un point ; à droite, la courbure en ce point. Une bosse descend, un creux se remplit.
:::

:::methode titre="Vérifier une solution"
1. Dériver une fois par rapport à $t$.
2. Dériver deux fois par rapport à $x$.
3. Multiplier par $D$, et comparer.
:::

L'équation de Black et Scholes, qui donne le prix d'une option, se ramène à celle-ci par un changement de variables.

:::point id=P4 type=nombre reponse="16"
Pour quel $k$ la fonction $e^{-kt}\sin(4x)$ vérifie-t-elle $u_t = u_{xx}$ ?
:::

## Comme un quant {#S6}

:::exemple titre="La question d'entretien"
« Vous dites que cet écart revient à sa moyenne. Et alors ? » (exemple fictif)

--- solution ---

1. **La vitesse.** Je mesure la demi-vie. Trop longue, l'argent est bloqué. Trop courte, les frais mangent tout.
2. **Le gain attendu.** L'écart actuel, moins celui qui restera, moins les frais.
3. **Le hasard.** Autour de la courbe régulière, il y a du bruit : l'écart peut doubler avant de revenir.
4. **La sortie.** Je fixe à l'avance le jour, ou la perte, où j'admets que la moyenne a changé.
:::

**Ton tour.** Verse une boisson chaude, et note sa température, ou l'instant où tu peux la boire. Au bout de combien de temps l'écart avec la pièce te semble-t-il divisé par deux ?

## Récapitulatif {#S7}

:::resume
- Retour : vitesse proportionnelle à l'écart.
- Demi-vie : $\frac{\ln 2}{a}$, quel que soit le départ.
- Racines négatives : extinction. Complexes : oscillation.
- Système : une exponentielle par direction propre.
- Chaleur : vitesse égale à la courbure.
:::

:::references
- [mit-18-06] couvre : les systèmes $U' = AU$ et la diagonalisation ; en anglais.
- [mit-18-02] couvre : les dérivées partielles ; en anglais.
:::
