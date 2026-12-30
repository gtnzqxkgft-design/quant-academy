## Une pile et ses raisons {#S1}

:::presentation
Un entrepôt plein de choses utiles et de choses oubliées. Ce chapitre apprend à reconnaître pourquoi un stock existe, à mesurer à quelle vitesse il tourne, ce qu'il coûte, et quels articles méritent ton temps. Magasins, articles et montants sont des exemples fictifs.
:::

:::objectifs
- Donner la raison d'un stock, ou montrer qu'il n'en a pas.
- Calculer une rotation et une couverture en jours.
- Calculer un coût de garde.
- Classer les articles par valeur, et repérer les exceptions.
:::

## À quoi sert ce stock ? {#S2}

:::propriete id=prop-raisons titre="Quatre raisons d'un stock"
1. Un **écart de rythme** : on fabrique lentement, on vend d'un coup, ou l'inverse.
2. Un **délai** : les pièces voyagent.
3. Un **prix** : une remise, un camion plein.
4. Une **surprise** : une demande plus forte, un retard.
:::

:::point id=P1 type=nombre reponse="200"
Un atelier sort 300 pièces par jour. Le magasin en vend 200 par jour. Combien de pièces reste-t-il en stock au bout de deux jours ?
:::

## Rotation et couverture {#S3}

:::definition id=def-rotation titre="Rotation et couverture"
$$\text{rotation} = \frac{\text{coût des ventes de l'année}}{\text{stock moyen}} \qquad \text{couverture} = \frac{360}{\text{rotation}}$$

La rotation se lit en tours par an, la couverture en jours. Les deux se calculent au coût d'achat, sur un stock moyen mesuré plusieurs fois dans l'année.
:::

:::point id=P2 type=nombre reponse="6"
Le coût des ventes de l'année vaut 600 000 €. Le stock moyen vaut 100 000 €. Combien de fois le stock tourne-t-il ?
:::

## Ce que garder coûte {#S4}

:::definition id=def-garde titre="Taux de garde"
Ce que coûte un euro de stock pendant un an : argent bloqué, place, casse et vol, vieillissement. Il s'écrit en pourcentage de la valeur du stock.
:::

:::point id=P3 type=nombre reponse="10000" unite="€"
Le stock moyen vaut 50 000 €. Le taux de garde est de 20 % par an. Combien coûte la garde, par an ?
:::

## Lesquels surveiller {#S5}

:::methode titre="Classer les articles"
1. Pour chaque article : prix fois quantité achetée dans l'année.
2. Range du plus grand au plus petit.
3. Additionne depuis le haut. **A** : ceux qui portent l'essentiel. **B** : les suivants. **C** : la foule.
4. Ajoute à part les pièces qui arrêtent tout quand elles manquent.
5. Recommence à date fixe.
:::

:::point id=P4 type=nombre reponse="60000" unite="€"
Un article coûte 30 €. Tu en achètes 2 000 par an. Quelle valeur représente-t-il par an ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment baisser notre stock de 20 % sans perdre de clients ? »"
Trier, chercher la raison, annoncer la limite.

--- solution ---

« Je ne baisserais pas tout de 20 %. Je classerais d'abord les articles par valeur achetée. Sur les premiers, je chercherais la raison du stock : délai, rythme, remise ou surprise. Un délai se raccourcit avec le fournisseur, une remise se compare au coût de garde. Je laisserais les petits articles tranquilles. Ma limite : une pièce bon marché peut arrêter une usine, donc je ferais relire la liste par l'atelier. »
:::

## Récapitulatif {#S7}

:::resume
- Quatre raisons : rythme, délai, prix, surprise.
- Rotation : coût des ventes divisé par stock moyen. Couverture : 360 divisé par la rotation.
- Taux de garde : argent, place, casse, vieillissement.
- Classer par valeur annuelle, puis ajouter les pièces critiques.
:::

:::references
- [openclassrooms-supply-chain] couvre : le rôle des stocks et la planification, en français.
- [mit-esd-260j] couvre : la gestion des stocks vue par un responsable. En anglais.
:::
