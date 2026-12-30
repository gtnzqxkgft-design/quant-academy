## À un dixième près {#S1}

:::presentation
Le client accepte une certaine largeur. La machine en prend une autre. Un indice de capabilité compare les deux. Ce chapitre en apprend deux : Cp, qui compare les largeurs, et Cpk, qui regarde aussi si l'on vise au centre. Il finit sur les conditions : sans machine stable, ces nombres ne veulent rien dire. Les pièces et les machines sont des exemples fictifs.
:::

:::objectifs
- Lire une tolérance et calculer sa largeur.
- Calculer Cp et Cpk.
- Distinguer une machine décentrée d'une machine trop dispersée.
- Vérifier les conditions avant de donner un indice.
:::

## Ce que le client accepte {#S2}

:::definition id=def-tolerance titre="Tolérance"
L'intervalle entre la plus petite valeur acceptée, $B$, et la plus grande, $H$. Pour une cote $c \pm e$ : $B = c - e$, $H = c + e$, et la largeur vaut $H - B = 2e$.
:::

:::attention
Une tolérance vient de l'usage de la pièce. Plus elle est serrée, plus la pièce coûte. Une tolérance recopiée sans raison se paie sur chaque pièce.
:::

:::point id=P1 type=nombre reponse="0.2" unite="mm"
Un perçage est demandé à 20 mm ± 0,1. Quelle est la largeur de la tolérance ?
:::

## La place disponible {#S3}

:::definition id=def-cp titre="Indice Cp"
Pour une machine d'écart-type $s$ :

$$C_p = \frac{H - B}{6s}$$

Six écarts-types, trois de chaque côté de la moyenne, contiennent presque toutes les pièces d'une machine stable dont les relevés dessinent une cloche. À $C_p = 1$, elles tiennent juste. Au-dessous de 1, elles débordent.
:::

:::attention
Cp n'est pas un pourcentage de bonnes pièces. Il ne contient pas la moyenne : une machine peut avoir un Cp de 2 et viser hors de la tolérance.
:::

:::point id=P2 type=nombre reponse="1.25"
La tolérance est large de 0,3 mm. L'écart-type de la machine est de 0,04 mm. Combien vaut Cp ?
:::

## La place du côté étroit {#S4}

:::definition id=def-cpk titre="Indice Cpk"
Pour une moyenne $m$, on garde le plus petit des deux côtés :

$$C_{pk} = \min\left(\frac{H - m}{3s},\ \frac{m - B}{3s}\right)$$
:::

:::propriete id=prop-cpk titre="Cpk ne dépasse pas Cp"
On a toujours $C_{pk} \le C_p$. Ils sont égaux quand la moyenne est au centre de la tolérance.
:::

:::demonstration de=prop-cpk
Les deux distances $H - m$ et $m - B$ ont pour somme $H - B$. La plus petite vaut donc au plus $(H - B)/2$. En la divisant par $3s$, on obtient au plus $(H - B)/(6s) = C_p$. Il y a égalité quand les deux distances sont égales, donc quand $m$ est au milieu.
:::

:::methode titre="Lire les deux ensemble"
1. Cp grand, Cpk petit : la machine est décentrée. On la règle.
2. Cp petit : la machine varie trop. Régler ne suffit pas : on cherche ce qui la fait varier, ou on change de procédé.
3. Cp et Cpk grands : on surveille avec la carte de contrôle.
:::

:::point id=P3 type=nombre reponse="1"
Tolérance de 9,4 à 10,6. La moyenne est de 10,3, l'écart-type de 0,1. Combien vaut Cpk ?
:::

## Avant de croire le nombre {#S5}

:::methode titre="Trois conditions"
1. **Stable** : la carte de contrôle n'a pas de signal. Sinon, l'indice décrit une machine qui n'existe déjà plus.
2. **En cloche** : les parts ci-dessous supposent une loi proche de la loi normale.
3. **Assez de pièces** : avec vingt pièces, l'indice est une estimation grossière. On le dit.
:::

:::propriete id=prop-parts titre="Part hors tolérance, machine centrée"
Pour une loi normale centrée dans la tolérance, avec les limites à $k$ écarts-types de la moyenne, la part qui sort vaut environ 32 % pour $k = 1$, 4,6 % pour $k = 2$ et 0,27 % pour $k = 3$.
:::

:::point id=P4 type=nombre reponse="27" unite="pièces"
Une machine stable et centrée a ses limites à trois écarts-types : 0,27 % des pièces sortent. Combien de pièces hors tolérance sur 10 000 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Le client demande un Cpk de 1,33. Vous êtes à 0,9. Que faites-vous ? »"
On montre un ordre : du gratuit au plus cher.

--- solution ---

« Je regarde d'abord la carte de contrôle : si la machine n'est pas stable, l'indice ne vaut rien. Ensuite, je calcule Cp. S'il est de 1,6, la place existe : je recentre, et je mesure de nouveau. S'il est de 0,9 lui aussi, la machine varie trop : je cherche ce qui la fait varier, l'outil, la matière, la température. En dernier, je parle au client de sa tolérance, ou d'une autre machine. En attendant, je trie : il ne doit rien recevoir de mauvais. »
:::

## Récapitulatif {#S7}

:::resume
- La tolérance vient du client. L'écart-type vient de la machine.
- Cp : la largeur acceptée, divisée par six écarts-types.
- Cpk : la distance au côté le plus proche, divisée par trois écarts-types.
- Décentrée, on règle. Trop dispersée, on cherche pourquoi elle varie.
- Pas d'indice sans machine stable.
:::

:::references
- [nist-capabilite] couvre : les indices de capabilité et leurs conditions. En anglais.
- [nist-cartes-controle] couvre : vérifier d'abord que le procédé est stable. En anglais.
- [mit-16-660j] couvre : l'amélioration d'un système de production ou de service. En anglais.
:::
