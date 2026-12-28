## Trois limites, une seule à agrandir {#S1}

:::presentation
Dans la réalité, une contrainte est rarement une égalité : c'est un plafond (budget, risque, heures de machine) ou un plancher (poids positif, réserve minimale). Certaines limites gênent, les autres dorment. Ce chapitre apprend à les distinguer, à donner un prix à chacune, et à contrôler la réponse d'un solveur.
:::

:::objectifs
- Dire si une limite est active ou dormante.
- Écrire les quatre conditions KKT et s'en servir.
- Trouver le prix de chaque limite dans un petit problème de production.
- Construire un portefeuille sans vente à découvert.
- Contrôler la réponse d'un solveur.
:::

## Active ou dormante {#S2}

:::definition id=def-active titre="Limite active, limite dormante"
Une limite $g(x) \leq c$ est active au point $x$ si $g(x) = c$. Elle est dormante si $g(x) < c$. Une limite dormante à l'optimum ne change rien : son prix est nul.
:::

:::exemple titre="Une colline, deux limites"
Maximiser $10x - x^2$ sous $x \leq 3$, puis sous $x \leq 8$.

--- solution ---
Le sommet est en $5$. Avec $x \leq 3$, il est interdit : le maximum est en $3$, où la pente vaut $4$. Avec $x \leq 8$, il est permis : le maximum est en $5$, la limite dort et son prix est nul.
:::

:::point id=P1 type=nombre reponse="4"
On maximise $18x - x^2$ sous la limite $x \leq 7$. Quel est le prix de cette limite ?
:::

## Quatre contrôles {#S3}

:::propriete id=prop-kkt titre="Conditions KKT (Karush, Kuhn, Tucker)"
On maximise $f$ sous les limites linéaires $g_i(x) \leq c_i$. Si $x^*$ est un maximum local, il existe des prix $\lambda_i$ tels que :
$$\nabla f(x^*) = \sum_i \lambda_i \nabla g_i(x^*), \quad g_i(x^*) \leq c_i, \quad \lambda_i \geq 0, \quad \lambda_i(c_i - g_i(x^*)) = 0.$$
Pour un minimum avec des planchers $g_i(x) \geq c_i$, les conditions ont la même forme : les prix sont encore positifs ou nuls.
:::

:::attention
Ce résultat est admis ici. Quand les limites ne sont pas linéaires, il faut une condition de plus sur leurs gradients, appelée qualification des contraintes.
:::

:::exemple titre="Un plancher"
Minimiser $x^2 + y^2$ sous $2x + y \geq 10$.

--- solution ---
Sans limite, le minimum est l'origine, interdite. On suppose le plancher actif : $2x = 2\lambda$, $2y = \lambda$ et $2x + y = 10$ donnent $(4 \,; 2)$, avec $\lambda = 4 \geq 0$. Les quatre conditions sont remplies.
:::

:::point id=P2 type=vecteur reponse="(6 ; 2)"
En quel point $x^2 + y^2$ est-elle minimale, sous la limite $3x + y \geq 20$ ?
:::

## L'atelier {#S4}

:::exemple titre="Deux machines et un hangar"
Une table rapporte $40$ €, une chaise $30$ €. Scie : $2x + y \leq 100$. Ponceuse : $x + y \leq 80$. Hangar : $x \leq 45$.

--- solution ---
L'optimum est le coin $(20 \,; 60)$, de bénéfice $2\,600$ €. Les deux machines sont pleines, le hangar dort. Les prix vérifient $2a + b = 40$ et $a + b = 30$ : $a = 10$ € pour une heure de scie, $b = 20$ € pour une heure de ponceuse, et $0$ € pour une place de hangar. Contrôle : $100 \times 10 + 80 \times 20 = 2\,600$.
:::

:::point id=P3 type=nombre reponse="15" unite="€"
Une heure de machine a un prix de $12$ €. On en loue $5$ de plus à $9$ € l'heure. Combien gagne-t-on en plus, à peu près, une fois la location payée, en € ?
:::

## Interdit de vendre à découvert {#S5}

:::propriete id=prop-exclusion titre="Qui entre dans le portefeuille le moins risqué ?"
Soit $w$ le portefeuille de variance minimale sous $\sum w_i = 1$ et $w_i \geq 0$, de variance $V$. Tout actif détenu a une covariance avec le portefeuille égale à $V$. Tout actif exclu a une covariance supérieure ou égale à $V$.
:::

:::demonstration de=prop-exclusion
On minimise $\frac12 w^\top \Sigma w$. Les conditions s'écrivent $\Sigma w = \nu \mathbf{1} + \mu$, avec $\mu_i \geq 0$ et $\mu_i w_i = 0$. La composante $i$ de $\Sigma w$ est la covariance de l'actif $i$ avec le portefeuille. En multipliant par $w$, on obtient $V = \nu + 0$. Si $w_i > 0$, alors $\mu_i = 0$ et la covariance vaut $V$ ; sinon, elle vaut $V + \mu_i \geq V$.
:::

:::point id=P4 type=nombre reponse="2"
Tout ton argent est dans l'actif A, de variance $4$. L'actif B a une covariance de $6$ avec A. Combien vaut l'écart « covariance moins variance » ?
:::

## Contrôler une machine {#S6}

:::propriete id=prop-suffit titre="Un cas où les conditions suffisent"
Si $f$ est concave et dérivable, et si les limites sont linéaires, tout point qui vérifie les conditions KKT est un maximum global.
:::

:::demonstration de=prop-suffit
Soit $y$ un point permis. Par concavité, $f(y) \leq f(x^*) + \nabla f(x^*) \cdot (y - x^*)$. Or $\nabla f(x^*) \cdot (y - x^*) = \sum_i \lambda_i (g_i(y) - g_i(x^*))$, car les limites sont linéaires. Si $\lambda_i > 0$, alors $g_i(x^*) = c_i$ et $g_i(y) \leq c_i$ : chaque terme est négatif ou nul.
:::

:::methode titre="Contrôler la réponse d'un solveur"
1. Le point respecte-t-il toutes les limites ?
2. Tous les prix sont-ils positifs ou nuls ?
3. Chaque limite dormante a-t-elle un prix nul ?
4. La pente de $f$ est-elle la somme des prix multipliés par les pentes des limites ?
5. La fonction est-elle concave (pour un maximum) ou convexe (pour un minimum) ?
:::

## Comme un quant {#S7}

:::finance sans_donnees="fonds fictif, pour montrer le geste"
Un fonds travaille avec de nombreuses limites : capital, risque, taille par actif, vente à découvert interdite. Les prix donnés par le solveur disent laquelle freine vraiment le résultat. C'est cette liste, et non la seule composition du portefeuille, qui nourrit la discussion avec le responsable du risque.
:::

:::resume
- On rêve d'abord sans limites, puis on regarde ce qui est permis.
- Limite dormante : prix nul. Limite active : prix positif ou nul.
- Un prix négatif : on relâche la limite et on recommence.
- Un actif exclu a une covariance avec le portefeuille au moins égale à la variance du portefeuille.
- Fonction concave et limites linéaires : les conditions KKT suffisent.
:::

:::references
- [mit-18-02] couvre : les multiplicateurs de Lagrange, point de départ de ce chapitre ; cours gratuit, en anglais.
- [mit-18-06] couvre : les systèmes linéaires et les matrices symétriques ; cours gratuit, en anglais.
- [bkm-investments] couvre : le portefeuille de variance minimale et les limites sur les poids.
:::
