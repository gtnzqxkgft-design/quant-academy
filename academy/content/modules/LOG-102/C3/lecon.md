## Avant que l'étagère soit vide {#S1}

:::presentation
Le chapitre précédent disait combien commander. Celui-ci dit quand. On calcule un niveau d'alerte, on regarde ce qui arrive quand le camion est en retard, puis on ajoute une réserve. Le calcul de la réserve avec les probabilités vient dans un autre module. Articles et montants sont des exemples fictifs.
:::

:::objectifs
- Calculer le niveau de stock qui déclenche une commande.
- Chiffrer les ventes perdues quand le délai s'allonge.
- Fixer une réserve simple et dire ce qu'elle coûte.
- Choisir entre une commande à niveau et une commande à date fixe.
:::

## Le niveau d'alerte {#S2}

:::definition id=def-alerte titre="Niveau d'alerte"
Le niveau de stock qui déclenche une commande. Sans incertitude, il vaut

$$\text{ventes par jour} \times \text{délai en jours}$$

On le compare à la position de stock : ce qui est sur l'étagère, plus ce qui est déjà commandé.
:::

:::point id=P1 type=nombre reponse="240"
Tu vends 40 pièces par jour. La livraison prend 6 jours. À quel niveau de stock commandes-tu ?
:::

## Quand le délai s'allonge {#S3}

:::propriete id=prop-retard titre="Les ventes perdues"
Si l'alerte couvre $t$ jours et que la livraison en met $L$, avec $L > t$, alors les ventes perdues valent

$$\text{ventes par jour} \times (L - t)$$
:::

:::demonstration de=prop-retard
Le stock de l'alerte vaut $d \times t$ pour des ventes de $d$ par jour. Pendant l'attente, les clients demandent $d \times L$ pièces. La différence, $d \times (L - t)$, n'est pas servie.
:::

:::point id=P2 type=nombre reponse="120"
Tu vends 40 pièces par jour. Ton alerte couvre 6 jours, le camion en met 9. Combien de ventes manques-tu ?
:::

## La réserve {#S4}

:::definition id=def-reserve titre="Stock de sécurité"
Les pièces ajoutées au niveau d'alerte pour les jours où les ventes ou le délai débordent. Elles restent presque toute l'année sur l'étagère : on paie leur garde en entier, alors qu'on ne paie en moyenne que la moitié du lot.
:::

:::point id=P3 type=nombre reponse="320"
Tu vends 40 pièces par jour. La livraison prend 6 jours. Tu gardes une réserve de 80 pièces. À quel niveau de stock commandes-tu ?
:::

## À niveau ou à date {#S5}

:::methode titre="Deux façons de commander"
1. **À niveau** : même quantité, dès que l'alerte sonne. Pour les articles chers ou importants.
2. **À date** : un jour fixe, une quantité qui remonte le stock. Pour grouper beaucoup de produits dans un camion.
3. À date, il faut couvrir l'intervalle plus le délai de livraison : la réserve est donc plus grande.
:::

:::point id=P4 type=nombre reponse="20" unite="jours"
Tu commandes tous les 14 jours. La livraison prend 6 jours. Combien de jours de ventes ta commande doit-elle couvrir, stock compris ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Un article tombe en rupture chaque mois. Que faites-vous ? »"
On cherche la cause avant d'ajouter du stock.

--- solution ---

« Je compare le délai promis et le délai constaté. S'il est de 7 jours au lieu de 5, mon alerte est trop basse de deux jours de ventes : je la corrige aujourd'hui. Ensuite, je regarde si les ventes ont changé depuis le dernier réglage. Puis j'ajoute une réserve selon le coût d'une rupture. Ma limite : une moyenne cache les mauvais jours. Je demanderais donc le détail des douze derniers mois. »
:::

## Récapitulatif {#S7}

:::resume
- Alerte : ventes par jour, fois délai, plus la réserve.
- On compte aussi ce qui est déjà en route.
- Un délai qui s'allonge sans correction, ce sont des clients qui repartent.
- La réserve coûte toute l'année : elle suit le coût d'une rupture.
- À niveau : la date bouge. À date : la quantité bouge.
:::

:::references
- [mit-esd-260j] couvre : les règles de réapprovisionnement et le stock de sécurité. En anglais.
- [mit-15-761] couvre : la gestion des opérations et des stocks. En anglais.
:::
