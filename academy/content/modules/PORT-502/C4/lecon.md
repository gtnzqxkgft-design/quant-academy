## Trois placements, un seul pari {#S1}

:::presentation
Un portefeuille peut contenir dix noms et un seul pari. Pour le voir, on remplace les noms par des **facteurs** : la croissance de l'économie, les taux, la hausse des prix. On répartit ensuite le risque, pas seulement l'argent.
:::

:::objectifs
- Calculer l'exposition d'un portefeuille à un facteur.
- Mesurer le risque que chaque facteur apporte.
- Repérer un pari caché derrière des noms différents.
- Équilibrer le risque entre deux facteurs, avec ou sans emprunt.
:::

:::attention
Toutes les expositions de ce chapitre sont fictives. Le facteur « taux » désigne ici le gain d'une dette d'État longue : il perd quand les taux montent.
:::

## Mesurer une exposition {#S2}

:::definition id=def-exposition titre="Exposition"
L'exposition $b$ d'un placement à un facteur dit de combien il bouge, en moyenne, quand le facteur bouge de 1 %. Celle d'un portefeuille est la moyenne des expositions, pondérée par les parts : $b_p = \sum w_i\, b_i$.
:::

| Placement | Croissance | Taux |
|---|---|---|
| Actions | 1 | 0 |
| Dettes d'entreprises | 0,5 | 0,6 |
| Dette d'État longue | 0 | 1 |

Avec un tableau $B$ d'expositions, une ligne par placement, et des parts $w$, toutes les expositions se calculent d'un coup : $b_p = B^{T} w$.

:::point id=P1 type=nombre reponse="0.7"
Moitié actions (exposition 1), moitié dettes d'entreprises (exposition 0,4). Exposition du portefeuille à la croissance ?
:::

## Le risque de chaque facteur {#S3}

:::propriete id=prop-decomp titre="Le risque se décompose"
Avec des facteurs indépendants d'écarts types $s_k$, des expositions $b_k$ et un risque propre d'écart type $e$, indépendant des facteurs : $\sigma_p^2 = \sum b_k^2\, s_k^2 + e^2$.
:::

:::demonstration de=prop-decomp
Le rendement du portefeuille s'écrit comme une constante, plus la somme des $b_k f_k$, plus le risque propre. Les termes sont indépendants : leurs variances s'ajoutent. Celle de $b_k f_k$ vaut $b_k^2\, s_k^2$, car multiplier par $b_k$ multiplie la variance par $b_k^2$.
:::

:::exemple titre="Deux facteurs"
Croissance : exposition 0,4, écart type 20 %. Taux : exposition 1,2, écart type 5 %.

--- solution ---

Risques : 8 % et 6 %. Total : $\sqrt{64 + 36} = 10$ %. La croissance fait 64 % de la variance, malgré une exposition trois fois plus petite.
:::

Quand les facteurs sont liés, on ajoute un terme de covariance pour chaque paire : c'est le modèle de risque complet, $b^{T} F\, b$, où $F$ est la matrice de covariance des facteurs.

:::point id=P2 type=nombre reponse="12" unite=%
Exposition : 0,6. Écart type du facteur : 20 %. Risque apporté, en % ?
:::

## Les faux abris {#S4}

Trois pièges courants :

- des **dettes fragiles**, qui se comportent comme des actions pendant une récession ;
- des **actions d'autres pays**, qui suivent souvent la même économie mondiale ;
- des **fonds non cotés**, dont le prix rarement calculé cache les secousses.

Pour un fonds opaque, on régresse ses rendements sur ceux des facteurs. Les pentes donnent les expositions, avec leur erreur type.

:::point id=P3 type=nombre reponse="0.8"
Quatre fonds à parts égales. Exposition à la croissance : 1 ; 0,9 ; 0,7 ; 0,6. Exposition du portefeuille ?
:::

## Équilibrer {#S5}

:::methode titre="Donner le même risque à deux facteurs"
1. Fixer le risque voulu pour chaque facteur.
2. Diviser par l'écart type du facteur : on obtient l'exposition.
3. Traduire les expositions en positions.
4. Si leur somme dépasse 1, le reste s'emprunte.
:::

L'équilibre n'est pas une protection. Un portefeuille rempli d'obligations achetées à crédit souffre quand les taux montent vite. Et l'emprunt coûte plus cher à ce moment-là.

:::point id=P4 type=nombre reponse="0.6"
Croissance : exposition 0,2, écart type 15 %. Taux : écart type 5 %. Quelle exposition aux taux apporte autant de risque ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre portefeuille est-il diversifié ? »"
On te montre dix lignes.

--- solution ---

Je ne compte pas les lignes. Je demande ce qui se passe pour chacune pendant une récession, puis pendant une hausse des taux. J'estime les expositions, je calcule le risque par facteur, et je donne la part du plus gros. Si un seul facteur fait 90 % de la variance, le portefeuille n'est pas diversifié, même avec dix lignes.
:::

## Récapitulatif {#S7}

:::resume
- Exposition : la part du mouvement d'un facteur que l'on suit.
- Risque d'un facteur : exposition fois écart type ; les carrés s'ajoutent.
- Deux noms, un facteur : un seul pari.
- Équilibrer le risque demande peu de nerveux et beaucoup de calmes.
:::

:::references
- [bkm-investments] couvre : modèles à plusieurs facteurs ; ouvrage non ouvert.
- [cfa-programme] couvre : place de l'allocation dans la gestion de portefeuille ; en anglais.
- [openstax-finance] couvre : diversification et risque d'un portefeuille ; en anglais.
:::
