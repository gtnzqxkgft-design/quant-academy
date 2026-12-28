## Combien de contrats ? {#S1}

:::presentation
Le revenu d'une coopérative de sauniers varie avec le soleil. Un contrat paie quand il pleut. Combien en acheter pour que le revenu soit le plus régulier ? Il faut mesurer comment deux hasards bougent ensemble, puis calculer le risque d'un total. Ce sont aussi les outils de base de la gestion de portefeuille.
:::

:::objectifs
- Calculer une covariance et une corrélation, et dire ce que chacune mesure.
- Expliquer pourquoi une corrélation nulle ne prouve pas l'indépendance.
- Calculer le risque d'un total et d'un portefeuille à deux actifs.
- Trouver le nombre de contrats qui rend le risque le plus petit.
- Additionner deux lois normales indépendantes.
:::

## Bouger ensemble {#S2}

:::definition id=def-covariance titre="Covariance"
La **covariance** de $X$ et $Y$ est la moyenne du produit des écarts à leurs moyennes :
$$\operatorname{Cov}(X \,; Y) = E\big((X - E(X))(Y - E(Y))\big) = E(XY) - E(X)E(Y).$$
Son unité est le produit des deux unités. En particulier, $\operatorname{Cov}(X \,; X) = V(X)$.
:::

:::exemple titre="Quatre saisons"
Quatre saisons également probables. Écarts du revenu, en k€ : $40$ ; $40$ ; $-40$ ; $-40$. Écarts du contrat : $-4$ ; $-28$ ; $28$ ; $4$. Trouver la covariance.

--- solution ---

1. Les produits valent $-160$, $-1\,120$, $-1\,120$ et $-160$.
2. Leur moyenne est $-640$ : le contrat gagne quand le revenu baisse.
:::

:::definition id=def-correlation titre="Corrélation"
Si les écarts-types ne sont pas nuls, la **corrélation** est $\rho = \dfrac{\operatorname{Cov}(X \,; Y)}{\sigma_X\,\sigma_Y}$. Elle n'a pas d'unité, et ne change pas quand on change d'unité ou d'origine.
:::

Dans l'exemple, les écarts-types valent $40$ et $20$, donc $\rho = \frac{-640}{800} = -0{,}8$.

:::propriete id=prop-borne titre="Entre −1 et 1"
On a toujours $-1 \leq \rho \leq 1$. Si $\rho = 1$ ou $\rho = -1$, les points $(X \,; Y)$ sont sur une même droite, avec la probabilité $1$.
:::

:::demonstration de=prop-borne
Pour tout $t$, $V(X + tY) = V(Y)\,t^2 + 2\operatorname{Cov}(X \,; Y)\,t + V(X) \geq 0$. Ce trinôme ne change jamais de signe, donc son discriminant n'est pas positif : $\operatorname{Cov}(X \,; Y)^2 \leq V(X)\,V(Y)$. Si $\rho = \pm 1$, il s'annule pour un certain $t$ : $X + tY$ a une variance nulle, donc elle est constante.
:::

:::attention
La corrélation mesure l'alignement, pas la pente. Si $Y = \frac{X}{100} + 5$, alors $\rho = 1$.
:::

:::point id=P1 type=nombre reponse="-2"
$E(X) = 4$, $E(Y) = 7$ et $E(XY) = 26$. Que vaut la covariance de $X$ et $Y$ ?
:::

:::point id=P2 type=nombre reponse="0.6"
$V(X) = 16$, $V(Y) = 25$ et $\operatorname{Cov}(X \,; Y) = 12$. Que vaut la corrélation ?
:::

## Zéro ne veut pas dire « rien » {#S3}

:::propriete id=prop-independantes titre="Indépendantes, donc covariance nulle"
Si $X$ et $Y$ sont indépendantes, alors $E(XY) = E(X)E(Y)$, donc $\operatorname{Cov}(X \,; Y) = 0$. La réciproque est fausse.
:::

:::demonstration de=prop-independantes
La densité du couple est $f_X(x)\,f_Y(y)$. L'intégrale double de $xy\,f_X(x)\,f_Y(y)$ se sépare en un produit de deux intégrales : $E(X)$ et $E(Y)$.
:::

:::exemple titre="Un lien total, une corrélation nulle"
$X$ est uniforme sur $[-1 \,; 1]$ et $Y = \lvert X \rvert$. Trouver la covariance. Les variables sont-elles indépendantes ?

--- solution ---

1. $E(X) = 0$. Et $E(X\lvert X \rvert) = 0$, car la gauche et la droite se compensent.
2. La covariance est nulle. Pourtant $X$ donne $Y$ exactement : elles sont dépendantes.
:::

:::finance sans_donnees="un placement fictif, qui gagne quand le marché bouge beaucoup dans un sens ou dans l'autre"
Un placement qui gagne quand le marché monte beaucoup ou baisse beaucoup peut avoir une corrélation nulle avec lui. Il en dépend pourtant entièrement. Une corrélation nulle demande toujours de regarder le nuage de points.
:::

## Le risque d'un total {#S4}

:::propriete id=prop-variance-somme titre="Variance d'une somme"
$V(X + Y) = V(X) + V(Y) + 2\operatorname{Cov}(X \,; Y)$, soit $\sigma_X^2 + \sigma_Y^2 + 2\rho\,\sigma_X\sigma_Y$. Si $X$ et $Y$ sont indépendantes, les variances s'additionnent.
:::

:::demonstration de=prop-variance-somme
On pose $X' = X - E(X)$ et $Y' = Y - E(Y)$. Alors $V(X + Y) = E\big((X' + Y')^2\big) = E(X'^2) + E(Y'^2) + 2E(X'Y')$. Ce sont les deux variances, et deux fois la covariance.
:::

:::attention
On additionne des variances, jamais des écarts-types. Et pour deux variables indépendantes, $V(X - Y) = V(X) + V(Y)$ : retirer un hasard en ajoute un.
:::

:::propriete id=prop-portefeuille titre="Portefeuille à deux actifs"
Pour deux nombres $a$ et $b$, $V(aX + bY) = a^2V(X) + b^2V(Y) + 2ab\operatorname{Cov}(X \,; Y)$.
:::

:::demonstration de=prop-portefeuille
On applique la propriété précédente à $aX$ et $bY$. Leurs variances sont $a^2V(X)$ et $b^2V(Y)$, et leur covariance $ab\operatorname{Cov}(X \,; Y)$ : les deux nombres sortent de la moyenne.
:::

:::exemple titre="Moins risqué que le moins risqué"
$75$ % sur un actif de risque $20$ %, $25$ % sur un actif de risque $40$ %, corrélation $-0{,}12$. Trouver le risque du portefeuille.

--- solution ---

1. Chaque part avec son risque : $0{,}75 \times 20 = 15$ et $0{,}25 \times 40 = 10$.
2. La variance est $15^2 + 10^2 + 2 \times (-0{,}12) \times 15 \times 10 = 289$.
3. Le risque est $17$ %, moins que $20$ % et moins que la moyenne pondérée, $25$ %.
:::

:::point id=P3 type=nombre reponse="7"
$\sigma_X = 3$, $\sigma_Y = 5$ et $\rho = 0{,}5$. Quel est l'écart-type de $X + Y$ ?
:::

:::point id=P4 type=nombre reponse="14.1" tolerance="0.05"
Deux actifs ont chacun un risque de $20$ %, et une corrélation nulle. On place la moitié de l'argent sur chacun. Quel est le risque du portefeuille, en %, au dixième ?
:::

## Régler la couverture {#S5}

:::propriete id=prop-couverture titre="Le nombre qui rend le risque le plus petit"
La variance de $X + hY$ est la plus petite pour $h = -\dfrac{\operatorname{Cov}(X \,; Y)}{V(Y)} = -\rho\,\dfrac{\sigma_X}{\sigma_Y}$. Il reste alors l'écart-type $\sigma_X\sqrt{1 - \rho^2}$.
:::

:::demonstration de=prop-couverture
$V(X + hY) = V(Y)\,h^2 + 2\operatorname{Cov}(X \,; Y)\,h + V(X)$ est un trinôme en $h$, tourné vers le haut. Son minimum est en $h = -\frac{\operatorname{Cov}(X \,; Y)}{V(Y)}$. En remplaçant, on trouve $V(X) - \frac{\operatorname{Cov}(X \,; Y)^2}{V(Y)} = V(X)(1 - \rho^2)$.
:::

:::exemple titre="La coopérative"
Revenu : écart-type $40$ k€. Contrat : écart-type $20$ k€, corrélation $-0{,}8$. Combien de contrats acheter, et quel risque reste-t-il ?

--- solution ---

1. $h = 0{,}8 \times \frac{40}{20} = 1{,}6$ contrat.
2. Il reste $40\sqrt{1 - 0{,}64} = 24$ k€, soit $60$ % du risque de départ.
3. Avec $3{,}2$ contrats, on revient à $40$ k€ ; avec $4$, on dépasse $53$ k€.
:::

:::propriete id=prop-normales titre="Somme de normales indépendantes"
Si $X$ suit $\mathcal{N}(\mu_1 \,; \sigma_1^2)$ et $Y$ suit $\mathcal{N}(\mu_2 \,; \sigma_2^2)$, **indépendantes**, alors $X + Y$ suit $\mathcal{N}(\mu_1 + \mu_2 \,; \sigma_1^2 + \sigma_2^2)$ et $X - Y$ suit $\mathcal{N}(\mu_1 - \mu_2 \,; \sigma_1^2 + \sigma_2^2)$.
:::

:::demonstration de=prop-normales
**Idée.** Pour deux normales centrées réduites indépendantes, la densité du couple est $\frac{1}{2\pi}e^{-(x^2 + y^2)/2}$. Elle ne dépend que de la distance au centre : vue de n'importe quelle direction, c'est la même cloche. Une combinaison $aZ_1 + bZ_2$ est une de ces vues, étirée par $\sqrt{a^2 + b^2}$. La preuve par le calcul viendra dans un prochain cours.
:::

:::attention
Sans indépendance, la somme de deux normales peut ne pas être normale. Exemple : $Y = X$ si une pièce tombe sur pile, $Y = -X$ sinon. Alors $X + Y$ vaut $0$ une fois sur deux.
:::

:::point id=P5 type=nombre reponse="3"
Une position a un risque de $60$. Un contrat a un risque de $10$ et une corrélation de $-0{,}5$ avec elle. Combien de contrats rendent le risque le plus petit ?
:::

## Comme un quant {#S6}

1. **Diviser son risque par deux** demande une corrélation de $\sqrt{0{,}75} \approx 0{,}87$. Avec $0{,}9$, on n'efface encore que $56$ % du risque.
2. **La première saison et le total de quatre saisons** indépendantes de même risque : covariance $\sigma^2$, écarts-types $\sigma$ et $2\sigma$, donc $\rho = \frac12$.
3. **Deux normales indépendantes, sachant $X > 0$** : $X + Y > 0$ occupe $135$ degrés sur $180$, donc $\frac34$.
4. **Le plus petit et le plus grand de deux uniformes** : leur somme est $X + Y$, donc $\frac{1}{18} + \frac{1}{18} + 2\operatorname{Cov} = \frac16$, et $\operatorname{Cov} = \frac{1}{36}$.
5. **Corrélations $0{,}8$ et $0{,}6$ à travers un même $Y$** : celle de $X$ et $W$ est entre $0$ et $0{,}96$. La corrélation ne se transmet pas.

:::resume
- Covariance : moyenne du produit des écarts. Son signe donne le sens du lien.
- Corrélation : la covariance sans unité, entre $-1$ et $1$.
- Indépendantes entraîne corrélation nulle, jamais l'inverse.
- $V(X + Y) = V(X) + V(Y) + 2\operatorname{Cov}(X \,; Y)$.
- Portefeuille : les parts au carré, et le terme croisé.
- Couverture : $h = -\rho\,\frac{\sigma_X}{\sigma_Y}$ ; il reste $\sigma_X\sqrt{1 - \rho^2}$.
- Normales indépendantes : les moyennes et les variances s'additionnent.
:::

:::references
- [mit-6-041] couvre : covariance, corrélation et sommes de variables ; en anglais.
- [bertsekas-tsitsiklis] couvre : covariance et corrélation, avec des exercices corrigés ; en anglais.
- [mit-18-05] couvre : covariance et corrélation ; en anglais.
:::
