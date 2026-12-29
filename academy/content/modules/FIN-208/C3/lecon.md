## Trois mille tonnes, et une insomnie {#S1}

:::presentation
Un négociant gagne quelques euros par tonne, et le prix du blé peut bouger de cinquante. Sans protection, son métier serait un jeu de hasard. Ce chapitre montre comment des contrats à terme enlèvent presque tout ce hasard, et ce qu'ils laissent.
:::

:::objectifs
- Choisir le sens d'une couverture et compter les contrats.
- Additionner le résultat du blé et celui des contrats.
- Calculer la base, et le prix réellement obtenu.
- Dire ce qui reste à risque, et prévoir la trésorerie.
:::

Tous les prix de ce chapitre sont fictifs. Un contrat y porte sur 50 tonnes.

## Combien, et dans quel sens ? {#S2}

:::definition id=def-couverture titre="Couverture"
C'est une position prise sur le marché à terme pour compenser un risque que l'on a déjà. Celui qui possède du blé **vend** des contrats ; celui qui devra en acheter **achète** des contrats. On compte un contrat pour 50 tonnes.
:::

Trop de contrats ne protègent pas mieux : au-delà des tonnes possédées, c'est un pari.

:::point id=P1 type=nombre reponse="40"
Combien de contrats faut-il pour couvrir 2 000 tonnes ?
:::

## Deux jambes {#S3}

Le blé et les contrats forment les deux jambes d'une même opération.

| Par tonne | Départ | Fin | Résultat |
|---|---|---|---|
| Blé, acheté puis revendu | 200 € | 188 € | −12 € |
| Contrat, vendu puis racheté | 210 € | 197 € | +13 € |
| Total | | | +1 € |

Sur 3 000 tonnes : 3 000 € de gain, au lieu de 36 000 € de perte.

:::point id=P2 type=nombre reponse="-2" unite="€"
Le blé perd 8 € par tonne. Les contrats gagnent 6 €. Quel est le résultat total, par tonne ?
:::

## La base {#S4}

:::definition id=def-base titre="Base"
C'est le prix du blé d'ici, moins le prix du contrat à terme. Elle dépend du transport, de la date et de la qualité. Elle bouge, mais beaucoup moins que le prix du blé.
:::

:::propriete id=prop-base titre="Résultat d'un stock couvert"
Avec autant de contrats vendus que de tonnes en stock, le résultat par tonne est la variation de la base : base finale moins base de départ.
:::

:::demonstration de=prop-base
Notons $L_0$ et $L_1$ le prix d'ici, au départ et à la fin, et $F_0$ et $F_1$ le prix à terme. Le blé rapporte $L_1 - L_0$, les contrats vendus $F_0 - F_1$. La somme vaut $L_1 - L_0 + F_0 - F_1 = (L_1 - F_1) - (L_0 - F_0)$ : la base finale, moins la base de départ.
:::

:::point id=P3 type=nombre reponse="-10" unite="€"
Le blé de ton silo vaut 195 €. Le contrat vaut 205 €. Quelle est la base ?
:::

## Le prix obtenu {#S5}

:::propriete id=prop-obtenu titre="Prix obtenu avec une couverture"
Prix obtenu = prix du contrat au départ + base finale. La même règle donne le prix **payé** par un acheteur couvert.
:::

En effet, $L_1 + F_0 - F_1 = F_0 + (L_1 - F_1)$. Voilà pourquoi un négociant couvert ne cherche pas à deviner le prix du blé : il cherche à bien connaître la base.

:::point id=P4 type=nombre reponse="205" unite="€"
Tu as vendu des contrats à 215 €. Le jour de la vente, la base vaut −10 €. Quel prix obtiens-tu en tout ?
:::

## Ce qui reste {#S6}

:::definition id=def-marge titre="Appel de marge"
Les gains et les pertes d'un contrat à terme sont réglés chaque jour. Quand le prix monte, celui qui a vendu doit verser l'argent aussitôt, même si son blé a gagné autant.
:::

Une couverture laisse donc plusieurs risques :

- **la base** : le prix d'ici s'écarte du contrat ;
- **l'argent** : les appels de marge arrivent avant la vente du blé ;
- **la quantité** : la récolte est plus petite que prévu ;
- **la qualité et le client** : aucun contrat à terme ne les couvre.

:::attention
Une couverture se juge sur les deux jambes ensemble. Fermer les contrats parce qu'ils perdent, c'est redevenir exposé au prix.
:::

:::point id=P5 type=nombre reponse="2000" unite="€"
Tu as vendu 10 contrats. Le prix à terme monte de 4 €. Combien la bourse te réclame-t-elle ?
:::

## Comme en entretien {#S7}

:::exemple titre="La question d'entretien"
« Vous avez 3 000 tonnes de blé en stock. Expliquez-moi votre couverture, et ce qui peut mal tourner. » (exemple fictif)

--- solution ---

1. **Le risque.** Je possède du blé, donc je crains la baisse.
2. **La position.** Je vends 3 000 ÷ 50 = 60 contrats, sur l'échéance la plus proche de ma vente.
3. **Le résultat.** Il dépend de la base seulement. Si elle gagne 1 €, je gagne 3 000 €.
4. **L'argent.** Si le contrat monte de 25 €, je dois verser 75 000 € avant d'avoir vendu mon blé. Je négocie donc un crédit au départ.
5. **Les limites.** La base peut bouger, la qualité baisser, le client ne pas payer. Pour cela, il faut d'autres protections.
:::

**Ton tour.** Explique à quelqu'un, en une minute, pourquoi une entreprise bien couverte peut manquer d'argent.

## Récapitulatif {#S8}

:::resume
- Je possède : je vends des contrats. Je devrai acheter : j'en achète.
- Un contrat : 50 tonnes.
- Résultat total : blé plus contrats.
- Base : prix d'ici moins prix à terme.
- Prix obtenu : contrat plus base finale.
- Restent la base, l'argent, la quantité, la qualité, le client.
:::

:::references
- [trafigura-demystified] couvre : la couverture, la base et les appels de marge ; en anglais.
- [euronext-ble] couvre : la taille et les échéances du contrat à terme sur le blé ; en anglais.
:::
