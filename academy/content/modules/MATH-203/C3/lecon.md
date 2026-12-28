## L'enclos {#S1}

:::presentation
Presque tous les vrais choix se font sous une contrainte : un budget, un temps, un total de 100 %. Ce chapitre donne une méthode pour trouver l'optimum quand la contrainte est une égalité, et montre que le nombre auxiliaire de cette méthode, le multiplicateur, est le prix de la contrainte.
:::

:::objectifs
- Remplacer une variable grâce à la contrainte, quand c'est possible.
- Écrire et résoudre les conditions de Lagrange.
- Interpréter le multiplicateur, et s'en servir pour prévoir.
- Calculer le portefeuille de variance minimale.
:::

:::exemple titre="Quarante mètres de clôture"
Maximiser $xy$ sous la contrainte $2x + 2y = 40$.

--- solution ---
$y = 20 - x$ : on maximise $20x - x^2$, dont la dérivée $20 - 2x$ s'annule en $x = 10$. La dérivée seconde est négative : c'est un maximum. L'enclos est un carré de $100$ m².
:::

:::point id=P1 type=nombre reponse="225"
Quelle est la plus grande valeur de $xy$ quand $x + y = 30$ ?
:::

## Le sentier dans la montagne {#S2}

:::propriete id=prop-lagrange titre="Condition de Lagrange"
Soit $f$ et $g$ deux fonctions à dérivées continues. Si $f$ a un extremum local en $x^*$ parmi les points tels que $g(x) = c$, et si $\nabla g(x^*) \neq 0$, alors il existe un nombre $\lambda$, le multiplicateur, tel que
$$\nabla f(x^*) = \lambda \nabla g(x^*).$$
:::

:::demonstration de=prop-lagrange
Deux variables. Puisque $\nabla g(x^*) \neq 0$, la contrainte est, près de $x^*$, une courbe $t \mapsto X(t)$ avec $X(0) = x^*$ et une vitesse $X'(0)$ non nulle (théorème des fonctions implicites, admis). La fonction $f(X(t))$ a un extremum en $0$ : sa dérivée $\nabla f(x^*) \cdot X'(0)$ est nulle. De même, $g(X(t)) = c$ est constante, donc $\nabla g(x^*) \cdot X'(0) = 0$. Les deux gradients sont perpendiculaires au même vecteur non nul du plan : ils sont parallèles.
:::

## La méthode {#S3}

:::definition id=def-lagrangien titre="Lagrangien"
Le lagrangien du problème « optimiser $f$ sous la contrainte $g = c$ » est
$$L(x \,; \lambda) = f(x) - \lambda(g(x) - c).$$
Annuler ses dérivées par rapport à $x$ donne $\nabla f = \lambda \nabla g$ ; annuler sa dérivée par rapport à $\lambda$ redonne la contrainte.
:::

:::exemple titre="Le point d'une droite le plus proche de l'origine"
Minimiser $x^2 + y^2$ sous la contrainte $x + 2y = 10$.

--- solution ---
$2x = \lambda$ et $2y = 2\lambda$, donc $y = 2x$. La contrainte donne $5x = 10$ : le point est $(2 \,; 4)$, avec $\lambda = 4$ et une valeur de $20$. $f$ est convexe et la contrainte est une droite : c'est le minimum.
:::

:::point id=P2 type=vecteur reponse="(2 ; 6)"
En quel point $x^2 + y^2$ est-elle minimale, sous la contrainte $x + 3y = 20$ ?
:::

## Le prix de la contrainte {#S4}

:::propriete id=prop-prix titre="Le multiplicateur est une dérivée"
Notons $V(c)$ la valeur optimale de $f$ sous la contrainte $g = c$, et supposons que le point optimal $x^*(c)$ dépend de $c$ de façon dérivable. Alors $V'(c) = \lambda$. Pour une petite variation de la contrainte :
$$V(c + h) \approx V(c) + \lambda h.$$
:::

:::demonstration de=prop-prix
$V(c) = f(x^*(c))$, donc $V'(c) = \nabla f \cdot x^{*\prime}(c) = \lambda \nabla g \cdot x^{*\prime}(c)$. Or $g(x^*(c)) = c$ pour tout $c$ ; en dérivant, $\nabla g \cdot x^{*\prime}(c) = 1$.
:::

:::point id=P3 type=nombre reponse="6"
À l'optimum, le multiplicateur vaut $12$. La contrainte augmente de $0{,}5$. De combien la valeur optimale augmente-t-elle, à peu près ?
:::

## Vérifier {#S5}

:::attention
Les conditions de Lagrange donnent des candidats : maximum, minimum, ou ni l'un ni l'autre. On conclut par la convexité, en comparant les candidats, ou en testant des voisins qui respectent la contrainte.
:::

:::propriete id=prop-suffisant titre="Un cas où la condition suffit"
Si $f$ est convexe et dérivable, et si la contrainte est linéaire, tout point qui vérifie les conditions de Lagrange est un minimum global.
:::

:::demonstration de=prop-suffisant
Soit $y$ un autre point de la contrainte linéaire $a \cdot x = c$. Par convexité, $f(y) \geq f(x^*) + \nabla f(x^*) \cdot (y - x^*)$. Or $\nabla f(x^*) = \lambda a$, et $a \cdot (y - x^*) = c - c = 0$.
:::

## Le portefeuille le moins risqué {#S6}

:::propriete id=prop-variance titre="Portefeuille de variance minimale"
Le portefeuille qui minimise $\frac12 w^\top \Sigma w$ sous la contrainte $\sum w_i = 1$ vérifie $\Sigma w = \lambda \mathbf{1}$. Si les actifs ne sont pas corrélés, chaque poids est proportionnel à $\frac{1}{\sigma_i^2}$.
:::

:::demonstration de=prop-variance
Le gradient de la variance divisée par deux est $\Sigma w$, celui de la contrainte est $\mathbf{1}$. Sans corrélation, $\Sigma$ est diagonale et chaque ligne donne $\sigma_i^2 w_i = \lambda$.
:::

:::point id=P4 type=nombre reponse="80" unite="%"
Deux actifs non corrélés ont des volatilités de $10$ % et $20$ %. Quel est le poids du premier dans le mélange le moins risqué, en % ?
:::

## Comme un quant {#S7}

:::finance sans_donnees="actifs fictifs, pour montrer le geste"
Avec un rendement imposé en plus du total, il y a deux contraintes, donc deux multiplicateurs. Celui du rendement dit combien de variance coûte un peu plus de rendement : c'est la pente de la frontière efficiente. En entreprise, le multiplicateur d'une ressource rare indique jusqu'à quel prix on accepte d'en acheter une unité de plus.
:::

:::resume
- Une contrainte simple : on remplace une variable.
- À l'optimum, $\nabla f = \lambda \nabla g$ : les lignes se touchent.
- On résout les pentes nulles avec la contrainte.
- $\lambda$ est le prix d'une petite variation de la contrainte.
- Variance minimale sans corrélation : poids proportionnels à $\frac{1}{\sigma^2}$.
:::

:::references
- [mit-18-02] couvre : les multiplicateurs de Lagrange, avec des lignes de niveau ; cours gratuit, en anglais.
- [mit-18-06] couvre : les systèmes linéaires et les matrices symétriques ; cours gratuit, en anglais.
- [bkm-investments] couvre : le portefeuille de variance minimale et la frontière efficiente.
:::
