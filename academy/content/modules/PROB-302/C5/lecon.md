## Le policier et le voleur {#S1}

:::presentation
Un coefficient peut être précis, significatif, et faux. Ce chapitre montre d'où vient l'erreur, comment en estimer la taille, quelles variables ajouter ou laisser dehors, et comment une poussée du hasard permet parfois de retrouver la vérité.
:::

:::objectifs
- Calculer le signe et la taille d'un biais de variable oubliée.
- Choisir les variables à ajouter, et celles à laisser dehors.
- Repérer des variables jumelles, et mesurer leur coût.
- Expliquer l'idée d'un instrument, et ses deux conditions.
:::

Les études et les fonds de ce chapitre sont inventés.

## La variable oubliée {#S2}

:::propriete id=prop-omise titre="Biais de variable oubliée"
Le vrai modèle est $y = \beta_0 + \beta_1 x + \beta_2 z + \varepsilon$. Si l'on oublie $z$, le coefficient de $x$ tourne autour de
$$\beta_1 + \beta_2 \delta$$
où $\delta$ est la pente de $z$ quand on l'explique par $x$. Le **biais** est $\beta_2 \delta$.
:::

:::demonstration de=prop-omise
Écrivons $z = \delta_0 + \delta x + v$, où $v$ n'a pas de lien avec $x$. On remplace $z$ dans le vrai modèle : le terme en $x$ devient $(\beta_1 + \beta_2 \delta)x$, et $\beta_2 v$ rejoint l'erreur.
:::

| Effet de $z$ sur $y$ | Lien avec $x$ | Biais |
|---|---|---|
| + | + | trop haut |
| + | − | trop bas |
| − | + | trop bas |
| − | − | trop haut |

:::point id=P1 type=nombre reponse="3"
$z$ est oubliée. Son effet sur $y$ vaut 6, et elle monte de 0,5 quand $x$ monte de 1. Biais ?
:::

## Que faut-il ajouter ? {#S3}

:::definition id=def-controle titre="Cause commune, conséquence"
Une **cause commune** agit sur $x$ et sur $y$ : il faut l'ajouter. Une **conséquence** de $x$ est un chemin de l'effet : l'ajouter efface une partie de ce que l'on mesure. Une variable qui n'agit que sur $y$ est facultative : elle réduit le bruit.
:::

:::attention
Choisir l'échantillon d'après un résultat crée des liens qui n'existent pas. C'est le biais de sélection.
:::

:::point id=P2 type=nombre reponse="12"
$x$ agit directement sur $y$ pour 7, et pour 5 en passant par une autre variable. Quel est l'effet total ?
:::

## Les variables jumelles {#S4}

:::propriete id=prop-vif titre="Facteur d'inflation de la variance"
On explique $x_j$ par les autres variables, et l'on note $R_j^2$ le résultat. Par rapport au cas sans aucun lien, la variance de $\hat{\beta}_j$ est multipliée par
$$\text{VIF} = \frac{1}{1 - R_j^2}$$
:::

La multicolinéarité ne crée aucun biais. Trois réponses possibles : garder une seule des jumelles si elles mesurent la même chose, les combiner, ou accepter la marge.

:::point id=P3 type=nombre reponse="4"
Une variable est expliquée à 75 % par les autres. Quel est son VIF ?
:::

## Quand x n'est pas innocent {#S5}

:::definition id=def-endogene titre="Endogénéité"
$x$ est **endogène** quand il est lié à l'erreur du modèle. Trois sources : une variable oubliée, une causalité inverse, une erreur de mesure sur $x$.
:::

:::propriete id=prop-attenuation titre="Atténuation"
Avec une seule variable, mesurée avec une erreur de variance $U$ sans lien avec le reste, le coefficient tourne, sur un grand échantillon, autour de $\beta \times \frac{V}{V + U}$, où $V$ est la variance du vrai $x$. Il est tiré vers zéro.
:::

:::point id=P4 type=nombre reponse="4"
Le vrai coefficient vaut 5, et la part du signal est de 0,8. Autour de quelle valeur le coefficient affiché tourne-t-il ?
:::

## Un coup de pouce du hasard {#S6}

:::propriete id=prop-iv titre="Variable instrumentale"
Un instrument $z$ doit remplir deux conditions : **pertinence**, il fait bouger $x$ ; **exclusion**, il n'agit sur $y$ que par $x$, et n'est lié à aucune cause cachée. L'effet de $x$ est alors
$$\frac{\text{effet de } z \text{ sur } y}{\text{effet de } z \text{ sur } x}$$
:::

Le résultat parle de ceux que l'instrument a fait changer d'avis, pas forcément de tout le monde.

:::point id=P5 type=nombre reponse="40"
Un instrument fait monter $y$ de 8 et $x$ de 0,2. Quel est l'effet de $x$ sur $y$ ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Votre signal prédit les rendements avec un $t$ de 4. Que vérifiez-vous d'abord ? »

--- solution ---

1. **Les facteurs connus.** Je les ajoute : le signal peut n'être qu'un déguisement.
2. **La date de l'information.** La variable était-elle connue avant le rendement ? Sinon, la causalité est inversée.
3. **La sélection.** Les entreprises disparues sont-elles dans les données ?
4. **L'usage.** Pour prévoir, un lien stable suffit. Pour décider, il me faut une cause.
:::

**Ton tour.** Prends une affirmation du type « ceux qui font X réussissent mieux ». Dessine trois flèches possibles entre X et la réussite.

## Récapitulatif {#S8}

:::resume
- Biais d'une variable oubliée : son effet, fois son lien avec $x$.
- Ajouter les causes communes, pas les conséquences.
- Jumelles : sans biais, mais imprécises.
- Mesure bruitée de $x$ : pente tirée vers zéro.
- Instrument : pertinent, et sans autre chemin.
:::

:::references
- [mit-18-s096] couvre : la régression et ses hypothèses, appliquées à la finance ; en anglais.
- [cfa-programme] couvre : les erreurs de spécification et la multicolinéarité ; en anglais.
:::
