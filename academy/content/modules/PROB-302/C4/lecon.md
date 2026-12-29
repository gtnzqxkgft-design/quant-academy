## Deux fois les mêmes lignes {#S1}

:::presentation
Une erreur type suppose deux choses : la même dispersion partout, et des erreurs sans lien. En finance, les deux sont souvent fausses. Ce chapitre apprend à le voir, à le mesurer, et à le réparer.
:::

:::objectifs
- Repérer une variance qui change, à l'œil et par un test.
- Calculer une erreur type de White.
- Mesurer la mémoire des erreurs, et son coût.
- Calculer une erreur type de Newey-West, et choisir le bon remède.
:::

Les fonds et les études de ce chapitre sont inventés.

## L'éventail {#S2}

:::definition id=def-hetero titre="Hétéroscédasticité"
La variance des erreurs change d'une observation à l'autre. Les coefficients restent sans biais, mais les erreurs types habituelles sont fausses.
:::

:::propriete id=prop-bp titre="Test de Breusch-Pagan"
On explique les carrés des résidus par les $q$ variables du modèle. Si la variance est constante, $n \times R^2$ suit à peu près une loi du khi-deux à $q$ degrés de liberté. Pour une variable, le seuil à 5 % est 3,84.
:::

:::point id=P1 type=nombre reponse="5"
100 observations, et un $R^2$ de 0,05 sur les carrés des résidus. Statistique du test ?
:::

## White {#S3}

:::propriete id=prop-white titre="Erreurs types de White"
Avec une seule variable, la variance de la pente s'estime par
$$\frac{\sum (x_i - \bar{x})^2 e_i^2}{S^2}$$
où $S$ est la somme des $(x_i - \bar{x})^2$. Chaque observation apporte son propre $e_i^2$, au lieu d'un $\sigma^2$ commun. L'erreur type en est la racine.
:::

C'est la version la plus simple. Sur un petit échantillon, les logiciels proposent des versions corrigées, un peu plus larges.

:::attention
Les erreurs robustes ne corrigent aucun biais. Le coefficient ne bouge pas.
:::

:::point id=P2 type=nombre reponse="2"
La somme des $(x_i - \bar{x})^2 e_i^2$ vaut 18, et $S = 3$. Variance de la pente ?
:::

## La mémoire {#S4}

:::definition id=def-memoire titre="Autocorrélation"
Les erreurs sont **autocorrélées** quand chacune est liée aux précédentes. $\rho$ désigne ici la corrélation entre une erreur et celle d'avant.
:::

:::propriete id=prop-dw titre="Statistique de Durbin-Watson"
Elle vaut à peu près $2(1 - \rho)$ : proche de 2 sans mémoire, proche de 0 avec une forte mémoire dans le même sens, proche de 4 en sens inverse.
:::

:::propriete id=prop-neff titre="Le coût de la mémoire"
Si le lien s'affaiblit à chaque pas d'un même facteur $\rho$, la variance d'une moyenne est multipliée par environ $\frac{1 + \rho}{1 - \rho}$ sur une longue série.
:::

La ressemblance peut aussi venir d'un **groupe** : élèves d'une classe, employés d'une entreprise. Avec $m$ observations par groupe et une corrélation $\rho$ dans le groupe, la variance d'une moyenne est multipliée par $1 + (m - 1)\rho$.

:::point id=P3 type=nombre reponse="1.5"
La corrélation entre deux résidus voisins vaut 0,25. Durbin-Watson, à peu près ?
:::

## Newey-West {#S5}

:::propriete id=prop-nw titre="Erreurs types de Newey-West"
Pour une moyenne, on remplace la variance $\gamma_0$ par
$$\gamma_0 + 2 \sum_{l=1}^{L} \left( 1 - \frac{l}{L + 1} \right) \gamma_l$$
où $\gamma_l$ est la covariance entre deux erreurs séparées de $l$ périodes. On divise ensuite par $n$, puis on prend la racine.
:::

| Situation | Remède |
|---|---|
| Dispersion qui change, observations séparées | White |
| Suite dans le temps, périodes qui se chevauchent | Newey-West |
| Observations qui partagent un groupe | erreurs par groupe |

:::point id=P4 type=nombre reponse="0.5"
Avec un seul retard, $L = 1$, quel est le poids de la covariance entre voisins ?
:::

## Comme un quant {#S6}

:::exemple titre="La question d'entretien"
« Votre stratégie a un $t$ de 3 sur des rendements annuels recalculés chaque mois. Convaincu ? »

--- solution ---

1. **Je regarde les données.** Deux calculs voisins partagent onze mois. Les erreurs ont donc une longue mémoire.
2. **Je corrige la marge.** Newey-West, avec au moins onze retards, ou des périodes qui ne se chevauchent pas.
3. **Je compare.** Si le $t$ tombe à 1,2, je le dis.
4. **Je garde le doute.** Même corrigé, un test ne protège pas d'une cause cachée.
:::

**Ton tour.** Prends un graphique de rendements sur un an. Demande-toi combien de périodes vraiment séparées il contient.

## Récapitulatif {#S7}

:::resume
- Éventail : coefficient sans biais, marge fausse.
- White : chaque observation garde sa dispersion.
- Mémoire : moins d'information que de lignes.
- Newey-West : ajouter les covariances entre voisins.
- Groupes : compter les groupes, pas les lignes.
:::

:::references
- [mit-18-s096] couvre : la régression et l'analyse des séries financières ; en anglais.
- [mit-18-05] couvre : la covariance, la corrélation et les tests ; en anglais.
:::
