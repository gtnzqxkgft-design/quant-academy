## Douze nombres, une seule idée {#S1}

:::presentation
L'optimisation classique réclame un rendement espéré pour chaque actif, alors qu'un gérant n'a souvent qu'une ou deux convictions. Le modèle de Black et Litterman part des rendements que le marché suppose déjà, puis les corrige avec tes opinions, selon la confiance que tu leur accordes. Sans opinion, il rend le portefeuille du marché.
:::

:::objectifs
- Calculer les rendements implicites d'un portefeuille.
- Écrire une opinion absolue ou relative.
- La mélanger au marché selon sa précision.
- Mesurer son effet sur les parts.
:::

Les actifs, les parts et les opinions de ce chapitre sont inventés. Les rendements sont comptés au-delà de l'argent sans risque.

## Ce que le marché suppose {#S2}

:::propriete id=prop-implicite titre="Optimisation inverse"
Si le marché détient les parts $w$, avec une prudence $\gamma$ et des covariances $\Sigma$, les rendements qui rendent ces parts optimales sont

$$\Pi = \gamma\,\Sigma w$$
:::

:::demonstration de=prop-implicite
Le portefeuille optimal maximise $\mu^{T}w - \frac{\gamma}{2}w^{T}\Sigma w$. Annuler la dérivée donne $\mu - \gamma\Sigma w = 0$. Si l'on connaît $w$ et que l'on cherche $\mu$, on lit $\mu = \gamma\Sigma w$.
:::

Aucun rendement passé n'intervient. Les actifs qui comptent le plus dans le risque du marché reçoivent les plus grands rendements implicites.

:::point id=P1 type=nombre reponse="0.12"
Un investisseur de prudence 3 a tout placé dans un actif de volatilité 20 %. Quel rendement en attend-il, en nombre décimal ?
:::

## Écrire une opinion {#S3}

:::definition id=def-vue titre="Vue"
Une vue est une ligne de poids $p$, une valeur $q$ et une incertitude $\omega^2$ : « $p^{T}\mu$ vaut $q$, à peu près ».
- **Absolue** : A rapportera 7 %. Poids $(1 \,; 0 \,; 0)$, valeur 7 %.
- **Relative** : A fera 2 points de mieux que B. Poids $(1 \,; -1 \,; 0)$, valeur 2 %.
:::

:::attention
Compare ta vue à celle du marché, $p^{T}\Pi$. Dire « A fera 1 point de mieux que B » est une mauvaise nouvelle pour A si le marché en attend 3.
:::

:::point id=P2 type=nombre reponse="3"
Rendements implicites : 9 % pour A, 6 % pour B. Quel écart entre A et B le marché attend-il, en points ?
:::

## Mélanger marché et opinion {#S4}

Le modèle suppose que les vrais rendements sont autour de $\Pi$, avec une incertitude $\tau\Sigma$ où $\tau$ est un petit nombre.

:::propriete id=prop-melange titre="Une vue"
Pour une seule vue, on pose $a = \tau\,p^{T}\Sigma p$, l'incertitude du marché sur cette vue. La confiance vaut $c = \frac{a}{a + \omega^2}$. Les rendements corrigés sont

$$\mu = \Pi + c\,(q - p^{T}\Pi)\,\frac{\Sigma p}{p^{T}\Sigma p}$$
:::

La vue se propage : un actif lié à ceux de la vue voit aussi son rendement changer, dans la proportion $\frac{\Sigma p}{p^{T}\Sigma p}$.

:::exemple titre="Une vue absolue"
Le marché attend 6 % de A. Ta vue est de 9 %, avec une incertitude deux fois plus grande que celle du marché. Que retiens-tu ?

--- solution ---

Confiance : $1 \div (1 + 2) = \frac{1}{3}$. Rendement corrigé : $6 + \frac{1}{3} \times 3 = 7$ %.
:::

:::point id=P3 type=nombre reponse="5" unite="%"
Le marché attend 4 %, ta vue est de 8 %, ta confiance de 25 %. Quel rendement corrigé obtiens-tu, en % ?
:::

## L'effet sur les parts {#S5}

:::propriete id=prop-parts titre="Le marché plus tes paris"
Sans contrainte, et en gardant la matrice $\Sigma$, les nouvelles parts valent

$$w + \frac{c\,(q - p^{T}\Pi)}{\gamma\,p^{T}\Sigma p}\;p$$

On ajoute au marché un multiple des poids de la vue, et rien d'autre.
:::

:::demonstration de=prop-parts
Les parts optimales sont $\frac{1}{\gamma}\Sigma^{-1}\mu$. On remplace $\mu$ : le terme $\frac{1}{\gamma}\Sigma^{-1}\Pi$ redonne $w$, et $\Sigma^{-1}\Sigma p = p$.
:::

:::attention
Une vue sans incertitude annule le rôle du marché. On retrouve alors les paris énormes de l'optimisation classique.
:::

:::point id=P4 type=nombre reponse="0"
Tu n'as aucune opinion. De combien de points ton portefeuille s'écarte-t-il de celui du marché ?
:::

## Comme un quant {#S6}

:::methode titre="Utiliser ses opinions sans se brûler"
1. Calcule les rendements implicites, et vérifie qu'ils sont raisonnables.
2. Écris chaque vue avec un nombre, et compare-la au marché.
3. Donne-lui une incertitude tirée de tes résultats passés.
4. Vérifie que seules les parts concernées bougent.
5. Écris ce que tu appelles « le marché » : c'est un choix.
:::

**Ton tour.** Avec NumPy, prends trois actifs, $\gamma = 2$ et des parts de marché. Calcule `Pi = 2 * S @ w`. Ajoute la vue « A fera 2 points de mieux que B », puis vérifie que la part de C ne bouge pas.

## Récapitulatif {#S7}

:::resume
- Rendements implicites : $\Pi = \gamma\Sigma w$.
- Une vue : des poids, une valeur, une incertitude.
- Seule compte la différence avec le marché.
- Plus la vue est précise, plus on la suit.
- Sans vue : le portefeuille du marché.
:::

:::references
- [mit-18-s096] couvre : la théorie du portefeuille ; en anglais. Le modèle de Black et Litterman n'y est pas détaillé.
:::
