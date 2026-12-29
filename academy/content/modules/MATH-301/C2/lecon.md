## Une équation sans solution écrite {#S1}

:::presentation
Souvent, deux grandeurs sont liées par une équation que personne ne sait résoudre : un prix et un taux, un temps et la position d'une planète. Ce chapitre apprend à trouver la dérivée quand même, à vérifier que l'on en a le droit, et à lire une fonction à l'envers.
:::

:::objectifs
- Calculer la pente d'une courbe donnée par une relation.
- Vérifier la condition du théorème des fonctions implicites.
- Dériver une fonction inverse, à une ou plusieurs variables.
- Dire comment un taux réagit quand un prix bouge.
:::

## Dériver sans isoler {#S2}

:::propriete id=prop-implicite titre="Pente d'une relation"
Si $F(x \,; y) = 0$ définit $y$ en fonction de $x$ près d'un point où $F_y \neq 0$, alors en ce point
$$\frac{\mathrm{d}y}{\mathrm{d}x} = -\frac{F_x}{F_y}$$
:::

:::demonstration de=prop-implicite
Le long de la courbe, $F$ reste égale à 0. Un petit pas $h$ en $x$ et $k$ en $y$ change $F$ d'environ $F_x h + F_y k$. Ce changement est nul, donc $k = -\frac{F_x}{F_y} h$. En divisant par $h$, on obtient la pente.
:::

:::point id=P1 type=nombre reponse="-3"
En un point de la courbe $F = 0$, on a $F_x = 6$ et $F_y = 2$. Quelle est la pente de la courbe ?
:::

## Quand la formule se bloque {#S3}

:::propriete id=prop-conditions titre="Théorème des fonctions implicites"
Soit $F$ une fonction dont les dérivées partielles sont continues, et un point $(a \,; b)$ tel que $F(a \,; b) = 0$. Si $F_y(a \,; b) \neq 0$, alors, **près de ce point**, la relation $F(x \,; y) = 0$ définit une unique fonction $y(x)$, et cette fonction est dérivable.
:::

Le théorème est admis. Il est local : il ne parle que d'un petit voisinage du point. Quand $F_y = 0$ mais $F_x \neq 0$, on échange les rôles et l'on écrit $x$ en fonction de $y$.

:::point id=P2 type=nombre reponse="4"
On donne $F(x \,; y) = y^2 - 8y + x$. Pour quelle valeur de $y$ a-t-on $F_y = 0$ ?
:::

## Lire une fonction à l'envers {#S4}

:::propriete id=prop-inverse titre="Dérivée d'une fonction inverse"
Si $f$ a une dérivée continue, et si $f'(a) \neq 0$, alors $f$ est inversible près de $a$, et la dérivée de l'inverse au point $f(a)$ vaut $\frac{1}{f'(a)}$. À plusieurs variables, la jacobienne de l'inverse est la matrice inverse de $J_f(a)$, quand son déterminant n'est pas nul.
:::

:::attention
$f'$ se calcule en $a$, l'**entrée** de $f$, et non au point $f(a)$.
:::

:::exemple titre="Le logarithme"
Comment retrouver la dérivée de $\ln$, si l'on ne connaît que l'exponentielle ?

--- solution ---

La relation $y = \ln x$ s'écrit $e^y = x$. La dérivée de $e^y$ par rapport à $y$ est $e^y$, c'est-à-dire $x$. La dérivée de l'inverse est donc $\frac{1}{x}$.
:::

:::point id=P3 type=nombre reponse="0.2"
La dérivée de $f$ en $a$ vaut 5. Combien vaut la dérivée de sa fonction inverse au point $f(a)$ ?
:::

## Le taux caché dans un prix {#S5}

Le **taux actuariel** d'une obligation est le taux $y$ qui redonne son prix. Le prix diminue quand le taux augmente : $\frac{\mathrm{d}P}{\mathrm{d}y}$ est négatif, et
$$\frac{\mathrm{d}y}{\mathrm{d}P} = \frac{1}{\mathrm{d}P / \mathrm{d}y}$$
Le taux et le prix varient donc en sens contraires. La **volatilité implicite** d'une option suit la même idée : c'est la volatilité qui, dans le modèle, redonne le prix du marché.

:::point id=P4 type=nombre reponse="0.25"
Un point de taux en plus fait perdre 4 € à une obligation. Son prix baisse de 1 €. De combien de points son taux a-t-il monté, à peu près ?
:::

## Comme un quant {#S6}

:::exemple titre="La question d'entretien"
« Comment calculez-vous la volatilité implicite d'une option ? » (exemple fictif)

--- solution ---

1. **Le problème.** Le modèle donne un prix à partir d'une volatilité. Je connais le prix, je cherche la volatilité : c'est une fonction inverse, sans formule.
2. **La condition.** Le prix augmente avec la volatilité. La dérivée n'est pas nulle, donc une seule réponse.
3. **Le calcul.** Je pars d'une volatilité, je compare les deux prix, je divise l'écart par la sensibilité, et je recommence.
4. **Le danger.** Quand la sensibilité est presque nulle, une minuscule erreur de prix donne une volatilité absurde.
:::

**Ton tour.** Trouve, chez toi, deux réglages qui donnent le même résultat, par exemple le feu et la durée de cuisson. Si tu réduis un peu l'un, de combien faut-il augmenter l'autre ?

## Récapitulatif {#S7}

:::resume
- Pente d'une relation : $-\frac{F_x}{F_y}$.
- Condition : $F_y \neq 0$, et seulement près du point.
- Fonction inverse : un divisé par la dérivée, à la bonne entrée.
- Plusieurs variables : la matrice inverse.
- Obligation : prix et taux vont en sens contraires.
:::

:::references
- [mit-18-02] couvre : les dérivées partielles et les fonctions liées par une relation ; en anglais.
- [mit-18-06] couvre : l'inverse d'une matrice et son déterminant ; en anglais.
:::
