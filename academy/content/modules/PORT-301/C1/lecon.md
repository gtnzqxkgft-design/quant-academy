## Une question bien posée {#S1}

:::presentation
Un gérant hésite entre des centaines d'actifs. L'optimisation moyenne-variance lui donne un partage précis, à trois conditions : des rendements espérés, des covariances et des règles. Ce chapitre construit la solution pas à pas, d'abord à la main avec Lagrange, puis avec des bornes, comme dans un vrai mandat.
:::

:::objectifs
- Trouver le portefeuille de variance minimale avec un multiplicateur de Lagrange.
- Atteindre un rendement visé avec le moins de risque possible.
- Traiter l'interdiction de vendre à découvert et les parts maximales.
- Vérifier la réponse d'un programme.
:::

Les actifs, les rendements et les variances de ce chapitre sont inventés. Les variances sont données sans unité, pour garder des nombres simples.

## La variance minimale {#S2}

On note $w_i$ la part de l'actif $i$, et $\Sigma$ la matrice des covariances. La variance du portefeuille est $w^{T}\Sigma w$.

:::propriete id=prop-minimale titre="Portefeuille de variance minimale"
Sous la seule contrainte $\sum w_i = 1$, les parts sont proportionnelles à $\Sigma^{-1}u$, où $u$ est le vecteur rempli de 1 :

$$w = \frac{\Sigma^{-1}u}{u^{T}\Sigma^{-1}u}$$

Pour des actifs sans lien, $w_i$ est proportionnel à $\frac{1}{\sigma_i^2}$. Pour deux actifs de variances $a$ et $b$ et de covariance $c$, la part du premier est $\frac{b - c}{a + b - 2c}$.
:::

:::demonstration de=prop-minimale
Le lagrangien est $w^{T}\Sigma w - \lambda(u^{T}w - 1)$. Annuler les dérivées donne $2\Sigma w = \lambda u$, donc $w = \frac{\lambda}{2}\Sigma^{-1}u$. La contrainte $u^{T}w = 1$ fixe $\frac{\lambda}{2} = \frac{1}{u^{T}\Sigma^{-1}u}$.

Comme la variance est convexe, ce point est bien le minimum. En multipliant $2\Sigma w = \lambda u$ par $w^{T}$, on lit aussi $\lambda = 2\,w^{T}\Sigma w$ : le double de la variance minimale.
:::

:::point id=P1 type=nombre reponse="75" unite="%"
Deux actifs sans lien ont des variances de 2 et 6. Quelle part du premier donne la plus petite variance, en % ?
:::

## Viser un rendement {#S3}

On ajoute une seconde contrainte : $\sum w_i \mu_i = m$, où $\mu_i$ est le rendement espéré de l'actif $i$. Lagrange donne alors deux multiplicateurs, et

$$w = \alpha\,\Sigma^{-1}u + \beta\,\Sigma^{-1}\mu$$

:::propriete id=prop-deux-fonds titre="Deux fonds suffisent"
Tout portefeuille efficient, sans autre règle que la somme des parts, est un mélange de deux portefeuilles efficients différents.
:::

On peut aussi doser le risque par une **prudence** $\gamma$ : maximiser $\mu^{T}w - \frac{\gamma}{2}w^{T}\Sigma w$. Avec un seul actif risqué, qui rapporte $m$ de plus que l'argent sans risque, la part vaut $\frac{m}{\gamma\sigma^2}$.

:::point id=P2 type=nombre reponse="50" unite="%"
Deux actifs rapportent 10 % et 2 %. Quelle part du premier donne un rendement de 6 %, en % ?
:::

## Respecter des règles {#S4}

:::definition id=def-contrainte titre="Contraintes courantes"
- Pas de vente à découvert : $w_i \geq 0$. Un poids négatif serait une vente à découvert.
- Part maximale : $w_i \leq m_i$.
- Tout l'argent est placé : $\sum w_i = 1$.

Une contrainte est **active** quand la solution est exactement sur sa limite.
:::

:::definition id=def-multiplicateur titre="Prix d'une contrainte"
Le multiplicateur d'une contrainte mesure le gain obtenu en la relâchant un peu. Il vaut 0 quand la contrainte est inactive.
:::

:::exemple titre="Une part bloquée"
Trois actifs sans lien ont des variances de 1, 2 et 2. Aucune part ne dépasse 40 %. Que proposes-tu ?

--- solution ---

Sans la règle, les inverses 1 ; 0,5 ; 0,5 donnent 50 %, 25 % et 25 %. Le premier dépasse 40 % : on le bloque. Le reste, 60 %, se partage entre deux actifs identiques : 30 % chacun.
:::

:::attention
Mettre une part négative à zéro, puis étirer les autres, ne donne pas en général le meilleur portefeuille. On refait le calcul avec les actifs qui restent.
:::

:::point id=P3 type=nombre reponse="0" unite="%"
Deux actifs. Le calcul libre donne −15 % pour le premier. La vente à découvert est interdite. Quelle est sa part, en % ?
:::

## Résoudre et vérifier {#S5}

Avec des bornes, il n'y a plus de formule simple. Un programme part d'un portefeuille permis, descend la pente de la variance par petits pas, et revient dans les règles après chaque pas. La variance étant convexe, il arrive au même minimum depuis n'importe quel départ, si les actifs ne sont pas des copies les uns des autres.

:::methode titre="Quatre contrôles"
1. Les parts font 100 %.
2. Chaque règle est respectée.
3. Un autre départ donne la même réponse.
4. Ajouter une règle n'améliore jamais le résultat.
:::

:::point id=P4 type=nombre reponse="20" unite="%"
Un programme donne 45 % et 35 % pour deux actifs. Quelle doit être la part du troisième et dernier actif, en % ?
:::

## Comme un quant {#S6}

:::methode titre="Du client au portefeuille"
1. Traduis chaque phrase du client en égalité ou en inégalité.
2. Estime les rendements et les covariances.
3. Résous, puis vérifie.
4. Lis les multiplicateurs : quelle règle coûte le plus ?
5. Méfie-toi des grosses parts : elles viennent souvent d'une erreur d'estimation.
:::

**Ton tour.** Avec NumPy, choisis une matrice de covariance de trois actifs, puis calcule `np.linalg.solve(S, [1, 1, 1])`. Divise le résultat par sa somme : tu as le portefeuille de variance minimale.

## Récapitulatif {#S7}

:::resume
- Un but, des règles, puis un calcul.
- Sans lien : parts proportionnelles à $\frac{1}{\sigma^2}$.
- Deux portefeuilles efficients donnent tous les autres.
- Part bloquée : on recalcule le reste.
- Un multiplicateur est le prix d'une règle.
:::

:::references
- [mit-18-s096] couvre : la théorie du portefeuille et l'optimisation moyenne-variance ; en anglais.
:::
