## Deux variables inutiles ? {#S1}

:::presentation
Tu sais calculer un coefficient et son erreur type. Ce chapitre s'en sert pour décider : garder une variable, tester un groupe entier, donner une fourchette, et prévoir avec une marge honnête.
:::

:::objectifs
- Tester un coefficient, contre zéro ou contre une autre valeur.
- Construire un intervalle, et dire de quoi il parle.
- Tester plusieurs coefficients à la fois.
- Prévoir une moyenne et une observation, sans confondre les deux marges.
:::

Les fonds et les études de ce chapitre sont inventés.

## Un coefficient {#S2}

:::propriete id=prop-t titre="Test d'un coefficient"
Pour tester l'hypothèse « $\beta_j$ vaut $c$ », on calcule
$$t = \frac{\hat{\beta}_j - c}{\text{erreur type}}$$
Si l'hypothèse est vraie, et si les erreurs suivent une loi normale, $t$ suit une loi de Student à $n - k - 1$ degrés de liberté. Sur un grand échantillon, le résultat reste valable en pratique sans la loi normale.
:::

| Degrés de liberté | Seuil à 5 %, deux côtés |
|---|---|
| 5 | 2,57 |
| 30 | 2,04 |
| 1 000 | 1,96 |

:::attention
Un coefficient non significatif n'est pas un coefficient nul. C'est un coefficient que l'étude ne sait pas distinguer de zéro.
:::

:::point id=P1 type=nombre reponse="3"
Coefficient 6, erreur type 2. Que vaut $t$, contre zéro ?
:::

## Une fourchette {#S3}

:::definition id=def-ic titre="Intervalle de confiance d'un coefficient"
Le coefficient, plus ou moins le seuil multiplié par l'erreur type. Une valeur hors de l'intervalle à 95 % est une valeur que le test rejette au seuil de 5 %.
:::

:::point id=P2 type=nombre reponse="2"
Coefficient 5, erreur type 1,5, seuil 2. Quelle est la borne basse ?
:::

## Un groupe {#S4}

:::propriete id=prop-f titre="Test F d'un groupe"
On compare un petit modèle, sans les $q$ variables du groupe, à un grand modèle qui les contient. Avec $S_0$ et $S_1$ leurs sommes des carrés des résidus :
$$F = \frac{(S_0 - S_1)/q}{S_1/(n - k - 1)}$$
Un grand $F$ rejette l'hypothèse « tous les coefficients du groupe sont nuls ». Ici, $k$ compte les variables du grand modèle.
:::

Pour une seule variable, $F = t^2$. Pour le modèle entier, on peut écrire $F$ avec le $R^2$ :
$$F = \frac{R^2/k}{(1 - R^2)/(n - k - 1)}$$

:::point id=P3 type=nombre reponse="4"
Le gain par variable vaut 12, et le bruit estimé vaut 3. Que vaut $F$ ?
:::

## Une prévision {#S5}

:::propriete id=prop-prevoir titre="Deux marges pour une prévision"
Avec une seule variable, au point $x$, la variance de la **droite** est
$$\sigma^2 \left( \frac{1}{n} + \frac{(x - \bar{x})^2}{S} \right)$$
Pour une **nouvelle observation**, on ajoute $\sigma^2$ : le hasard propre à ce point.
:::

La première part diminue avec le nombre de données. La seconde ne diminue pas.

:::point id=P4 type=nombre reponse="12"
Variance du bruit : 10. Variance de la droite au point étudié : 2. Quelle est la variance d'une nouvelle observation ?
:::

## Comme un quant {#S6}

:::exemple titre="La question d'entretien"
« Deux variables ont chacune un petit $t$, mais le $F$ est grand. Comment est-ce possible ? »

--- solution ---

1. **Ce que dit chaque $t$.** Une fois l'autre variable connue, celle-ci ajoute peu.
2. **Ce que dit $F$.** Retirer les deux à la fois abîme le modèle.
3. **L'explication.** Elles sont très corrélées. Le modèle connaît bien leur effet commun, mal leur partage.
4. **La décision.** J'en garde une, ou je les combine, puis je vérifie sur d'autres données.
:::

**Ton tour.** Dans une étude chiffrée, cherche un coefficient et son erreur type. Écris la fourchette, puis une phrase honnête.

## Récapitulatif {#S7}

:::resume
- $t$ : écart à la valeur testée, en erreurs types.
- Intervalle : coefficient, plus ou moins la marge.
- $F$ : gain par variable, divisé par le bruit.
- Petits $t$, grand $F$ : variables jumelles.
- Prévoir un individu : ajouter $\sigma^2$.
:::

:::references
- [mit-18-s096] couvre : l'inférence dans le modèle linéaire ; en anglais.
- [mit-18-05] couvre : les tests et les intervalles de confiance ; en anglais.
:::
