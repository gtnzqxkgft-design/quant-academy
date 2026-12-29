## Un euro de publicité {#S1}

:::presentation
Une droite peut résumer des centaines de points : le loyer selon la surface, les ventes selon la publicité, un fonds selon son marché. Ce chapitre apprend à trouver la meilleure droite, à mesurer ce qu'elle explique, et à savoir si sa pente vient du hasard.
:::

:::objectifs
- Lire une droite et calculer un résidu.
- Calculer la droite des moindres carrés.
- Calculer et interpréter le $R^2$.
- Tester la pente et donner sa marge.
- Repérer ce qu'une droite cache.
:::

Tous les exemples de ce chapitre sont fictifs.

## Lire une droite {#S2}

:::definition id=def-droite titre="Droite de régression et résidu"
La droite $y = a + bx$ prévoit $y$ à partir de $x$. Le nombre $a$ est le niveau de départ, quand $x = 0$. La **pente** $b$ dit de combien $y$ change quand $x$ augmente de 1. Le **résidu** d'un point est l'observé moins le prévu.
:::

:::point id=P1 type=nombre reponse="19"
La droite est $y = 4 + 3x$. Que prévoit-elle pour $x = 5$ ?
:::

## Trouver la meilleure {#S3}

:::propriete id=prop-moindres titre="Droite des moindres carrés"
La droite qui rend la plus petite possible la somme des résidus au carré a pour pente
$$b = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}$$
et pour départ $a = \bar{y} - b\bar{x}$. Elle passe par le point moyen.
:::

:::demonstration de=prop-moindres
Soit $S = \sum (y_i - a - bx_i)^2$. Au minimum, la dérivée par rapport à $a$ est nulle : $\sum (y_i - a - bx_i) = 0$. En divisant par $n$, $\bar{y} = a + b\bar{x}$. On remplace $a$, puis on annule la dérivée par rapport à $b$ : $\sum (x_i - \bar{x})\left[(y_i - \bar{y}) - b(x_i - \bar{x})\right] = 0$, ce qui donne la formule. $S$ est convexe, donc c'est bien un minimum.
:::

:::point id=P2 type=nombre reponse="3"
La somme des produits des écarts vaut 12, celle des écarts de $x$ au carré vaut 4. Quelle est la pente ?
:::

## Ce que la droite explique {#S4}

:::definition id=def-r2 titre="Coefficient de détermination"
$R^2 = 1 - \frac{\text{somme des résidus au carré}}{\text{somme des écarts de } y \text{ à sa moyenne, au carré}}$. C'est la part des variations de $y$ que la droite explique, entre 0 et 1. Avec une seule variable, c'est aussi le carré de la corrélation.
:::

:::attention
Un $R^2$ élevé ne prouve ni que le modèle est vrai, ni qu'il prévoit bien. Un $R^2$ faible n'empêche pas un lien réel.
:::

:::point id=P3 type=nombre reponse="0.75"
Variations totales : 80. Variations inexpliquées : 20. Que vaut le $R^2$ ?
:::

## La pente est-elle réelle ? {#S5}

:::propriete id=prop-pente titre="Inférence sur la pente"
Si les résidus sont indépendants, normaux et de même dispersion, l'erreur-type de la pente est $e = \frac{s}{\sqrt{\sum (x_i - \bar{x})^2}}$, où $s$ est l'écart-type des résidus. Si la vraie pente est nulle, $\frac{b}{e}$ suit une loi de Student à $n - 2$ degrés de liberté. L'intervalle de confiance est $b \pm q \times e$, avec $q$ lu dans la table. Ce résultat est admis.
:::

On perd deux degrés, car la droite estime deux nombres. Des $x$ très écartés rendent le bas de la fraction plus grand, et la pente plus précise.

:::point id=P4 type=nombre reponse="3"
La pente vaut 6, et son erreur-type 2. Que vaut la statistique du test ?
:::

## Ce qu'une droite cache {#S6}

:::propriete id=prop-residus titre="Quatre vérifications"
- **Les résidus** ne doivent dessiner aucune forme.
- **Un point isolé** ne doit pas tenir la droite à lui seul.
- **On ne prolonge pas** la droite loin des données.
- **Un lien n'est pas une cause** : une troisième grandeur peut expliquer les deux.
:::

:::point id=P5 type=nombre reponse="50"
Une droite est calculée avec des budgets de 10 à 50. Jusqu'à quel budget peut-elle prévoir sans extrapoler ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Je régresse un fonds sur son marché. Alpha : 0,3 % par mois, erreur-type 0,2 %. Bêta : 0,9. Que me dites-vous ? » (exemple fictif)

--- solution ---

1. **Le bêta.** Quand le marché bouge de 1 %, le fonds bouge en moyenne de 0,9 %. Une grande partie de son résultat vient donc du marché.
2. **L'alpha.** 0,3 ÷ 0,2 = 1,5 erreur-type : le hasard reste une explication possible.
3. **La taille.** 0,3 % par mois serait beaucoup, si c'était vrai. Il faut plus de mois pour le savoir.
4. **Les vérifications.** Un seul mois exceptionnel tient-il tout le résultat ? Les frais sont-ils retirés ?
5. **Le doute de plus.** Combien de fonds avez-vous regardés avant de me montrer celui-ci ?
:::

**Ton tour.** Note, pendant dix jours, ton heure de coucher et ta forme du lendemain, de 1 à 10. Dessine le nuage. Vois-tu une droite ?

## Récapitulatif {#S8}

:::resume
- Résidu : observé moins prévu.
- Moindres carrés : la plus petite somme de résidus au carré.
- La droite passe par le point moyen.
- $R^2$ : la part expliquée.
- Pente ÷ erreur-type : le test.
- Regarder les résidus, ne pas prolonger, ne pas confondre lien et cause.
:::

:::references
- [mit-18-05] couvre : la régression linéaire et les moindres carrés ; en anglais.
- [bertsekas-tsitsiklis] couvre : la régression linéaire et ses hypothèses ; en anglais.
- [cfa-programme] couvre : la régression simple appliquée à la finance ; en anglais.
:::
