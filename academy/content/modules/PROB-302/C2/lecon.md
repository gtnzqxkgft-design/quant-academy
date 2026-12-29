## Mille mondes possibles {#S1}

:::presentation
Le chapitre précédent donnait une formule. Celui-ci répond à la question suivante : peut-on y croire ? Quatre conditions disent si la méthode vise juste, et une formule donne sa marge d'erreur, sans avoir à refaire l'expérience.
:::

:::objectifs
- Énoncer les conditions de Gauss-Markov, et reconnaître celle qui est violée.
- Démontrer que les moindres carrés sont sans biais.
- Calculer la variance d'un coefficient, et son erreur type.
- Dire ce que le théorème promet, et ce qu'il ne promet pas.
:::

Les études et les fonds de ce chapitre sont inventés.

## Quatre conditions {#S2}

:::definition id=def-conditions titre="Conditions de Gauss-Markov"
Pour $y = X\beta + \varepsilon$, sans colonne en trop dans $X$ :

1. **Linéarité** : la relation a bien cette forme.
2. **Exogénéité** : les erreurs sont nulles en moyenne, quelles que soient les valeurs de $X$.
3. **Variance constante** : toutes les erreurs ont la même variance $\sigma^2$. On dit *homoscédasticité*.
4. **Absence de lien** entre les erreurs de deux observations.
:::

La loi normale ne fait pas partie de la liste.

| Situation | Condition menacée |
|---|---|
| Une cause oubliée agit sur $x$ et sur $y$ | exogénéité |
| Le marché passe du calme à la crise | variance constante |
| Des rendements sur des périodes qui se chevauchent | absence de lien |
| Une relation courbe | linéarité |

:::point id=P1 type=nombre reponse="4"
Des rendements sur 5 jours, recalculés chaque jour. Combien de jours deux calculs voisins ont-ils en commun ?
:::

## Juste en moyenne {#S3}

:::propriete id=prop-sansbiais titre="Absence de biais"
Si les conditions 1 et 2 sont vraies, $E(\hat{\beta}) = \beta$ : en moyenne sur tous les échantillons possibles, on trouve la vraie valeur.
:::

:::demonstration de=prop-sansbiais
On remplace $y$ par $X\beta + \varepsilon$ dans la formule :
$$\hat{\beta} = (X^{T}X)^{-1}X^{T}(X\beta + \varepsilon) = \beta + (X^{T}X)^{-1}X^{T}\varepsilon$$
Pour $X$ donné, la moyenne de $\varepsilon$ est nulle, donc celle du dernier terme aussi.
:::

:::point id=P2 type=nombre reponse="3"
Un estimateur a un biais nul, et la vraie valeur est 3. Quelle est la moyenne de ses estimations ?
:::

## La marge {#S4}

:::propriete id=prop-variance titre="Variance des coefficients"
Si les quatre conditions sont vraies :
$$\mathrm{Var}(\hat{\beta}) = \sigma^2 (X^{T}X)^{-1}$$
Avec une seule variable, $\mathrm{Var}(\hat{\beta}_1) = \frac{\sigma^2}{S}$, où $S$ est la somme des $(x_i - \bar{x})^2$. L'**erreur type** en est la racine carrée.
:::

:::demonstration de=prop-variance
Posons $A = (X^{T}X)^{-1}X^{T}$. Alors $\hat{\beta} = \beta + A\varepsilon$, donc $\mathrm{Var}(\hat{\beta}) = A \, \mathrm{Var}(\varepsilon) \, A^{T}$. Les conditions 3 et 4 disent que $\mathrm{Var}(\varepsilon) = \sigma^2 I$. Il reste $\sigma^2 AA^{T} = \sigma^2 (X^{T}X)^{-1}$.
:::

:::point id=P3 type=nombre reponse="4"
$\sigma^2 = 36$ et $S = 9$. Quelle est la variance de la pente ?
:::

## Le bruit {#S5}

:::definition id=def-sigma titre="Estimer le bruit"
On estime $\sigma^2$ par la somme des carrés des résidus, divisée par $n - k - 1$. Ce diviseur corrige le fait que les résidus sont, en moyenne, un peu plus petits que les erreurs.
:::

:::point id=P4 type=nombre reponse="2"
Somme des carrés des résidus : 40. On a 23 observations, 2 variables et une constante. Que vaut l'estimation de $\sigma^2$ ?
:::

## Pourquoi ceux-là ? {#S6}

:::propriete id=prop-gm titre="Théorème de Gauss-Markov"
Sous les quatre conditions, parmi tous les estimateurs **linéaires** en $y$ et **sans biais**, celui des moindres carrés a la plus petite variance.
:::

Il existe des estimateurs biaisés plus proches de la vérité. On les compare par l'**erreur quadratique moyenne** : biais au carré, plus variance.

:::point id=P5 type=nombre reponse="2.25"
Deux estimateurs sans biais ont pour variances 9 et 4. Combien de fois la première est-elle plus grande que la seconde ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Votre coefficient est très significatif. Pourquoi devrais-je y croire ? »

--- solution ---

1. **D'abord, le biais.** D'où viennent les variations de $x$ ? Si une cause cachée les pousse, la précision ne prouve rien.
2. **Ensuite, la marge.** Les erreurs ont-elles la même variance, et sont-elles sans lien ? Sinon, l'erreur type affichée est fausse.
3. **Enfin, la taille.** Significatif ne veut pas dire important. Je donne l'effet, avec son unité.
:::

**Ton tour.** Cherche dans la presse une phrase du type « X fait augmenter Y ». Nomme une cause cachée qui pourrait agir sur les deux.

## Récapitulatif {#S8}

:::resume
- Sans biais : linéarité et exogénéité suffisent.
- Marge : $\sigma^2 (X^{T}X)^{-1}$.
- Quatre fois plus de données, deux fois plus précis.
- Gauss-Markov : meilleur parmi les linéaires sans biais.
- Un biais ne disparaît pas avec le nombre.
:::

:::references
- [mit-18-s096] couvre : les moindres carrés et le théorème de Gauss-Markov ; en anglais.
- [mit-18-05] couvre : les estimateurs, le biais et la variance ; en anglais.
:::
