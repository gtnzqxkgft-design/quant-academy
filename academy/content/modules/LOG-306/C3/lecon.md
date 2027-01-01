## Plus qu'un en magasin {#S1}

:::presentation
Une commande en ligne peut partir d'un entrepôt ou d'un magasin. Ce chapitre compare les deux, mesure les dégâts d'un stock faux, règle une réserve, et juge le site et les magasins ensemble. Les données sont fictives, sauf celles des deux études citées.
:::

:::objectifs
- Comparer le coût d'un départ de l'entrepôt et d'un départ du magasin.
- Calculer les chances de trouver tous les articles d'une commande.
- Dire ce que gagne et ce que perd une réserve.
- Mesurer un service sur toutes les ventes, pas sur un seul canal.
:::

## D'où part la commande {#S2}

:::definition id=def-omnicanal titre="Expédier depuis un magasin"
On prépare une commande en ligne avec le stock d'un magasin. La livraison est courte, et l'on vend des articles qui dormaient. Mais la préparation est lente, et le stock affiché est moins sûr qu'à l'entrepôt. On parle de vente **omnicanale** quand le site et les magasins partagent le même stock.
:::

:::methode titre="Choisir le lieu de départ"
1. Garder les lieux qui ont **tous** les articles, pour n'envoyer qu'un colis.
2. Écarter ceux dont le stock affiché est trop faible pour être sûr.
3. Calculer le coût : préparation, plus livraison.
4. Ajouter la valeur d'un article qui, sinon, serait soldé.
:::

:::exemple titre="Le manteau des Pyrénées"
Un manteau de 120 € sera soldé à 60 € dans deux semaines, là où il est. L'expédier de ce magasin à une cliente lointaine coûte 11 €. L'entrepôt n'en a plus. Que gagne-t-on à l'expédier ?

--- solution ---

$120 - 11 = 109$ €, contre 60 € en attendant les soldes, et seulement s'il se vend. On gagne au moins 49 €, même avec un départ plus cher que d'habitude.
:::

:::attention
Le temps d'un vendeur est presque gratuit quand le magasin est vide, et très cher quand des clients attendent. Un coût moyen cache cette différence. Beaucoup de règles limitent donc les préparations aux heures calmes.
:::

:::point id=P1 type=nombre unite="€" reponse="1.5"
De l'entrepôt : 1,50 € pour préparer, 6 € pour livrer. Du magasin : 4 € pour préparer, 2 € pour livrer. De combien le magasin est-il moins cher ?
:::

## Le stock qui n'existe pas {#S3}

:::definition id=def-ecart titre="Le stock affiché et le stock réel"
L'**affiché** est le nombre écrit dans l'ordinateur. Le **réel** est ce qu'il y a sur l'étagère. L'écart vient des vols, des erreurs de réception et de caisse, et des articles mal rangés.
:::

:::propriete id=prop-complet titre="Les chances d'une commande complète"
Si chaque article est vraiment là avec la probabilité $p$, et si les erreurs sont indépendantes, une commande de $n$ articles est complète avec la probabilité $p^n$.
:::

:::demonstration de=prop-complet
Le premier article est là dans une part $p$ des cas. Parmi ces cas, le deuxième est là dans une part $p$, puisque les erreurs sont indépendantes : il reste $p \times p = p^2$. On recommence pour chaque article. Après $n$ articles, il reste $p^n$.
:::

:::exemple titre="L'étude des 370 000 fiches"
En 2008, deux chercheurs ont publié la vérification de près de 370 000 fiches, dans 37 magasins d'une même enseigne : 65 % étaient fausses. Cela veut-il dire que 65 % des commandes échoueraient ?

--- solution ---

Non. Une fiche qui dit 14 au lieu de 13 est fausse, mais l'article est là. Ce qui compte pour une commande, c'est que le stock réel soit au moins égal à la quantité demandée. Les fiches fausses font surtout mal quand le nombre affiché est petit.
:::

:::attention
Le produit $p^n$ suppose des erreurs indépendantes. Si un rayon entier a été mal reçu, elles vont ensemble, et le calcul change. Compare-le à tes vraies commandes.
:::

:::point id=P2 type=nombre unite="%" reponse="81"
Chaque article a 90 % de chances d'être vraiment là. Une commande en demande 2. Quelle est la probabilité, en pourcentage, de trouver les deux ?
:::

## Garder une réserve {#S4}

:::definition id=def-reserve titre="La réserve"
C'est le nombre de pièces que l'on ne vend pas en ligne, dans chaque magasin. Avec une réserve de 2, un article affiché à 2 n'est plus proposé sur le site ; affiché à 5, il l'est encore pour 3 pièces.
:::

:::python
```python
def gain(n, p, marge, cout):
    livrees = n * (1 - p)
    annulees = n * p
    return livrees*marge - annulees*cout

essais = ((0, 500, 0.15), (1, 480, 0.09),
          (2, 440, 0.05), (3, 380, 0.03),
          (4, 300, 0.02))
print('reserve gain')
for s, n, p in essais:
    print(s, round(gain(n, p, 20, 15)))
```
```sortie
reserve gain
0 7375
1 8088
2 8030
3 7201
4 5790
```
:::

:::exemple titre="Ni zéro, ni quatre"
Dans ce programme, chaque pièce de réserve fait baisser les commandes et les annulations. Pourquoi le meilleur gain est-il au milieu ?

--- solution ---

La première pièce évite beaucoup d'annulations et perd peu de ventes. La quatrième n'évite presque plus rien, et perd 80 commandes. On s'arrête quand la pièce suivante coûte plus de ventes qu'elle n'évite d'ennuis : ici, à une pièce, et deux font presque aussi bien.
:::

:::attention
Le résultat dépend du coût d'une annulation, qui est mal connu : il contient la perte d'un client. Essaie plusieurs valeurs. Si la meilleure réserve reste la même, tu peux décider.
:::

:::point id=P3 type=nombre unite="commandes" reponse="40"
Un magasin expédie 500 commandes par mois. Une réserve fait passer les annulations de 12 % à 4 %, avec le même nombre de commandes. Combien d'annulations évite-t-on ?
:::

## Un seul client, deux portes {#S5}

:::definition id=def-retrait titre="Le retrait en magasin"
Le client paie sur le site, et vient chercher son article. Il évite la livraison, et il est sûr que l'article l'attend. Une partie des clients achète autre chose sur place.
:::

:::exemple titre="La surprise de 2014"
Deux chercheurs ont suivi une grande enseigne qui avait ouvert le retrait en magasin. Les ventes en ligne ont baissé, et celles des magasins ont monté. Comment l'expliquent-ils ?

--- solution ---

Par deux effets. Des clients du site, maintenant sûrs que l'article était en rayon, sont allés l'acheter en magasin. Et ceux qui venaient retirer un colis achetaient autre chose. Juger le service sur les seules ventes du site aurait conduit à le fermer.
:::

:::attention
Ce que l'on mesure guide ce que l'on fait. Si une vente en ligne préparée par le magasin ne compte pas pour lui, elle passera en dernier. Change la mesure avant de changer les gens.
:::

:::point id=P4 type=nombre unite="€" reponse="30000"
Après l'ouverture du retrait, les ventes en ligne baissent de 20 000 €, et celles des magasins montent de 50 000 €. De combien les ventes totales augmentent-elles ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le tiroir de ma grand-mère"
Sur la porte de sa réserve, une liste : « confiture 9, haricots 14, cerises 2 ». Elle la tenait depuis quarante ans, au crayon. Après l'enterrement, nous avons ouvert la porte. Il y avait tout, et la liste était juste, sauf une ligne. Laquelle ?

--- solution ---

Les cerises. Il en restait trois. Le troisième bocal portait mon prénom, et une date : mon anniversaire, dans deux mois. Elle l'avait sorti du compte. Il n'était pas en stock. Il était promis.
:::

## Récapitulatif {#S7}

:::resume
Un magasin livre de près, mais prépare lentement, avec un stock moins sûr. Les chances de trouver n articles sont p puissance n. Une réserve fait perdre quelques ventes et évite des annulations : on cherche le meilleur gain. Le site et les magasins se jugent ensemble, car le client passe de l'un à l'autre.
:::

:::references
- [dehoratius-raman-2008] couvre : la part des fiches de stock fausses, et l'effet de contrôles plus fréquents.
- [gallino-moreno-2014] couvre : l'effet du retrait en magasin sur les ventes en ligne et en magasin.
:::
