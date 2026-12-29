## Équilibré, vraiment ? {#S1}

:::presentation
Un portefeuille 60 % actions et 40 % obligations semble équilibré. Pourtant, presque tout son risque vient des actions. Ce chapitre partage le risque au lieu de partager l'argent, sans utiliser aucun rendement espéré. Il compare trois méthodes simples, puis montre pourquoi elles s'accompagnent souvent d'un emprunt.
:::

:::objectifs
- Calculer la part du risque portée par chaque ligne.
- Construire un portefeuille avec l'inverse de la volatilité.
- Vérifier et chercher une parité de risque.
- Comparer les méthodes, avec ou sans levier.
:::

Les actifs et les nombres de ce chapitre sont inventés.

## Qui porte le risque ? {#S2}

On note $w_i$ la part de l'actif $i$, et $\Sigma$ la matrice des covariances.

:::definition id=def-part titre="Part du risque"
La sensibilité de la ligne $i$ est $m_i = (\Sigma w)_i$. Sa part du risque vaut

$$c_i = \frac{w_i m_i}{w^{T}\Sigma w}$$

Les parts $c_i$ font 100 %. Pour deux lignes, avec $x = w_1\sigma_1$ et $y = w_2\sigma_2$ : $c_1 = \frac{x^2 + \rho xy}{x^2 + y^2 + 2\rho xy}$.
:::

:::exemple titre="Le portefeuille 60 / 40"
Actions : 60 %, volatilité 15 %. Obligations : 40 %, volatilité 5 %. Aucun lien. Quelle part du risque vient des actions ?

--- solution ---

$x = 0{,}6 \times 15 = 9$ et $y = 0{,}4 \times 5 = 2$. La part des actions vaut $81 \div (81 + 4) \approx 95$ %.
:::

:::point id=P1 type=nombre reponse="60" unite="%"
Trois lignes apportent 6, 3 et 1 au risque total. Quelle part vient de la première, en % ?
:::

## L'inverse de la volatilité {#S3}

:::definition id=def-inverse titre="Inverse de la volatilité"
Chaque part est proportionnelle à $\frac{1}{\sigma_i}$. Pour deux actifs de volatilités $a$ et $b$, la part du premier vaut $\frac{b}{a + b}$.
:::

Ne pas confondre avec la variance minimale d'actifs sans lien, dont les parts suivent $\frac{1}{\sigma_i^2}$.

:::attention
Cette méthode ignore les corrélations. Deux actifs jumeaux reçoivent deux parts, et leur risque compte double.
:::

:::point id=P2 type=nombre reponse="25" unite="%"
Deux actifs ont des volatilités de 15 % et 5 %. Quelle part du premier donne l'inverse de la volatilité, en % ?
:::

## La parité de risque {#S4}

:::definition id=def-parite titre="Parité de risque"
On cherche des parts positives telles que toutes les $c_i$ soient égales, donc $w_i m_i$ identique pour toutes les lignes.
:::

:::propriete id=prop-deux titre="Cas de deux actifs"
Pour deux actifs, la parité de risque est toujours l'inverse de la volatilité, quelle que soit la corrélation, sauf si elle vaut −1. Pour plus de deux actifs, c'est vrai seulement si toutes les corrélations sont égales.
:::

:::demonstration de=prop-deux
Pour deux actifs, les termes sont $x^2 + \rho xy$ et $y^2 + \rho xy$. Ils sont égaux quand $x^2 = y^2$, donc $w_1\sigma_1 = w_2\sigma_2$. Avec la même corrélation $\rho$ partout et tous les $w_i\sigma_i$ égaux à $k$, chaque terme vaut $k^2(1 + (n - 1)\rho)$ : ils sont tous égaux.
:::

Dans le cas général, un programme répète le même geste : donner à chaque ligne une part proportionnelle à $\frac{1}{m_i}$, ou une moyenne entre l'ancienne part et celle-ci, jusqu'à ce que les risques soient égaux.

:::point id=P3 type=nombre reponse="25" unite="%"
Un portefeuille à parité de risque contient 4 lignes. Quelle part du risque chacune porte-t-elle, en % ?
:::

## Comparer, puis ajouter du levier {#S5}

Pour deux actifs sans lien, de volatilités 10 % et 30 % :

| Méthode | Part du calme | Part de l'agité | Volatilité |
|---|---|---|---|
| Parts égales | 50 % | 50 % | 15,8 % |
| Inverse de la volatilité | 75 % | 25 % | 10,6 % |
| Variance minimale | 90 % | 10 % | 9,5 % |

Un portefeuille à parité de risque est calme. Pour viser une volatilité plus haute, on l'agrandit : levier = volatilité visée ÷ volatilité actuelle. Avec un rendement $m$, un levier $L$ et un emprunt au taux $f$, le rendement devient $Lm - (L - 1)f$.

:::attention
Le levier ne change pas le rapport entre rendement et risque. Il rend le fonds sensible à une hausse des taux, qui touche à la fois ses obligations et son emprunt.
:::

:::point id=P4 type=nombre reponse="2"
Un portefeuille a une volatilité de 6 %. Tu vises 12 %. Quel levier faut-il ?
:::

## Comme un quant {#S6}

:::methode titre="Partager le risque en pratique"
1. Regroupe d'abord les actifs jumeaux.
2. Méfie-toi des volatilités trop basses.
3. Calcule les parts du risque, et vérifie qu'elles font 100 %.
4. Compare avec les parts égales et la variance minimale.
5. Teste une hausse brutale des taux si tu utilises du levier.
:::

**Ton tour.** Avec NumPy, prends trois actifs et leur matrice $\Sigma$. Pars de parts égales et répète dix fois : `m = S @ w`, puis `w = np.sqrt(w / m)`, puis `w = w / w.sum()`. Affiche `w * (S @ w)` : les nombres deviennent égaux.

## Récapitulatif {#S7}

:::resume
- Une ligne compte par part × volatilité.
- Inverse de la volatilité : simple, aveugle aux liens.
- Parité de risque : des parts du risque égales.
- Ce n'est pas le portefeuille le moins risqué.
- Le levier change la taille, pas la qualité.
:::

:::references
- [mit-18-s096] couvre : la théorie du portefeuille et la mesure de son risque ; en anglais.
:::
