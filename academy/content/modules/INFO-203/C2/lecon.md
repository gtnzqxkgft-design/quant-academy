## Jouer dix mille fois {#S1}

:::presentation
Beaucoup de questions de finance n'ont pas de formule : la valeur d'une option compliquée, la probabilité qu'un portefeuille perde un quart de sa valeur. On fait alors jouer l'ordinateur des milliers de fois, et on regarde la moyenne. La partie difficile n'est pas de simuler, mais de dire à quel point on peut croire le résultat.
:::

:::objectifs
- Estimer une probabilité ou un gain moyen à partir de scénarios.
- Calculer l'erreur standard de l'estimation.
- Donner une fourchette, et choisir le nombre de tirages.
- Réduire l'erreur sans augmenter le nombre de tirages.
:::

Les prix et les gains de ce chapitre sont inventés.

## Une moyenne sur des scénarios {#S2}

:::definition id=def-mc titre="Méthode de Monte-Carlo"
On tire $n$ scénarios $X_1, \dots, X_n$ au hasard, on calcule le gain $g(X_i)$ de chacun, et on fait la moyenne :

$$\hat{\mu}_n = \frac{1}{n}\sum_{i=1}^{n} g(X_i)$$

Cette moyenne estime l'espérance de $g(X)$. Une probabilité s'obtient de la même façon, avec un gain de 1 quand l'événement arrive et de 0 sinon.
:::

:::attention
On calcule le gain de chaque scénario, puis la moyenne. Le gain calculé sur le prix moyen est un autre nombre.
:::

:::point id=P1 type=nombre reponse="0.032" forme=probabilite
Sur 10 000 scénarios, 320 franchissent un seuil. Quelle probabilité estimes-tu ?
:::

## De combien se trompe-t-on ? {#S3}

:::propriete id=prop-erreur titre="Erreur standard"
Si les tirages sont indépendants et ont un écart-type $\sigma$, l'écart-type de leur moyenne vaut $\sigma \div \sqrt{n}$. On remplace $\sigma$ par l'écart-type mesuré sur les tirages.
:::

:::demonstration de=prop-erreur
La variance d'une somme de $n$ tirages indépendants vaut $n\sigma^2$. Celle de la moyenne, qui est cette somme divisée par $n$, vaut $n\sigma^2 \div n^2 = \sigma^2 \div n$. On prend la racine : $\sigma \div \sqrt{n}$.
:::

Pour une probabilité $p$, l'écart-type d'un tirage vaut $\sqrt{p(1-p)}$. Pour un événement rare observé $m$ fois, l'erreur relative vaut environ $1 \div \sqrt{m}$ : avec 25 cas, on se trompe couramment de 20 %.

:::point id=P2 type=nombre reponse="1"
Les gains ont un écart-type de 20. Quelle est l'erreur standard de la moyenne de 400 tirages ?
:::

## Une fourchette {#S4}

:::propriete id=prop-intervalle titre="Fourchette à 95 %"
Quand $n$ est grand, la moyenne suit à peu près une loi normale. La fourchette va de $\hat{\mu}_n - 1{,}96\,e$ à $\hat{\mu}_n + 1{,}96\,e$, où $e$ est l'erreur standard. Si l'on recommençait tout, environ 95 fourchettes sur 100 contiendraient la vraie valeur.
:::

Pour une précision $d$, on choisit $n$ tel que $1{,}96\,\sigma \div \sqrt{n} = d$. Beaucoup arrondissent 1,96 à 2 : $n = (2\sigma \div d)^2$.

:::attention
La fourchette ne mesure que le bruit des tirages. Elle ne dit rien d'un modèle mal choisi, ni d'une faute dans le programme.
:::

:::point id=P3 type=nombre reponse="53.92" tolerance="0.01"
L'estimation vaut 50 et l'erreur standard 2. Quelle est la borne haute de la fourchette à 95 % ?
:::

## Mieux, avec le même hasard {#S5}

:::definition id=def-controle titre="Deux façons de réduire l'erreur"
- **Miroirs** : à chaque tirage normal $z$, on ajoute $-z$. On garde la moyenne de chaque paire. L'erreur baisse quand le gain monte toujours, ou descend toujours, avec $z$.
- **Variable de contrôle** : on simule en même temps une quantité $S$ dont on connaît la vraie moyenne $v$, et on garde $g - b(S - v)$. Le coefficient $b$ se règle sur les données ; avec $b = 1$, on retire tout l'écart.
:::

:::point id=P4 type=nombre reponse="4"
Le prix moyen simulé est 52, le vrai est 50, et le gain moyen simulé vaut 6. Que vaut le gain corrigé, avec un coefficient 1 ?
:::

## Comme un quant {#S6}

:::exemple titre="Une option en six lignes"
Dans un an, l'action vaudra $100 + 20z$, où $z$ est un tirage normal de moyenne 0 et d'écart-type 1. Combien vaut, en moyenne, le droit d'acheter à 100 ?

--- solution ---

On tire 10 000 valeurs de $z$, on calcule les prix, puis les gains, puis la moyenne : environ 8.

Ici, on connaît la réponse exacte : $20 \div \sqrt{2\pi} \approx 7{,}98$. L'erreur standard vaut environ 0,12. La simulation est cohérente, on peut l'utiliser sur un cas sans formule.
:::

**Ton tour.** Refais ce calcul avec 100, 10 000 et 1 000 000 de tirages. Note l'erreur à chaque fois : est-elle divisée par 10 ?

## Récapitulatif {#S7}

:::resume
- Le gain de chaque scénario, puis la moyenne.
- Erreur standard : $\sigma \div \sqrt{n}$.
- 10 fois plus précis : 100 fois plus de tirages.
- Fourchette à 95 % : $\pm 1{,}96$ erreur.
- Avant de tirer plus : un miroir, un contrôle.
:::

:::references
- [mit-6-041] couvre : la loi des grands nombres et le théorème central limite ; en anglais.
- [hull-options] couvre : la simulation de Monte-Carlo pour les options, dans le chapitre sur les procédures numériques ; ouvrage non vérifié en ligne.
:::
