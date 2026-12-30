## Cinquante tables pour un hôtel {#S1}

:::presentation
Le client commande des tables. L'usine, elle, a besoin de plateaux, de pieds et de vis. Ce chapitre descend de la table à la vis, retire les stocks à chaque étage, puis remonte le temps pour trouver la date de chaque commande. Il finit par les données fausses, qui gâchent un calcul juste. Articles et montants sont des exemples fictifs.
:::

:::objectifs
- Calculer les besoins sur trois étages.
- Retirer les stocks au bon étage.
- Trouver la semaine de chaque commande.
- Repérer la donnée fausse derrière un résultat étrange.
:::

## De la table à la vis {#S2}

:::definition id=def-nomenclature titre="Nomenclature"
La recette d'un produit : la liste de ses pièces, étage par étage, avec leur nombre. Les quantités se multiplient d'un étage au suivant.

- **Demande indépendante** : ce que le client achète. On la prévoit.
- **Demande dépendante** : ce qui entre dans le produit. On la calcule.
:::

:::point id=P1 type=nombre reponse="480"
Tu dois faire 30 tables. Une table a 4 pieds, un pied tient avec 4 vis. Combien de vis faut-il ?
:::

## Retirer ce que l'on a {#S3}

:::methode titre="Le besoin net"
À chaque étage, en partant du haut :

1. Besoin brut : ce que demande l'étage du dessus.
2. On retire le stock et ce qui est déjà commandé.
3. Si le résultat est négatif, le besoin net est nul.
4. On descend avec le besoin net, pas avec le besoin brut.
:::

:::point id=P2 type=nombre reponse="60"
Tu dois livrer 30 tables à 4 pieds. Tu as déjà 5 tables finies et 40 pieds montés. Combien de pieds restent à fabriquer ?
:::

## Remonter le temps {#S4}

:::definition id=def-chemin titre="Chemin le plus long"
Pour chaque pièce, on additionne les délais jusqu'à la livraison. Le chemin le plus long fixe la date de la toute première commande. Les autres chemins ont de la marge : un petit retard n'y change rien.
:::

:::point id=P3 type=nombre reponse="8"
Livraison en semaine 12. Le montage prend 1 semaine et la fabrication des pieds 3 semaines. Quelle semaine commence la fabrication des pieds ?
:::

## Quand l'écran se trompe {#S5}

:::propriete id=prop-ecart titre="Un stock faux, un manque égal"
Si l'écran affiche plus de pièces qu'il n'y en a, le nombre de pièces manquantes à la fin est exactement l'erreur de l'écran.
:::

:::demonstration de=prop-ecart
Notons $B$ le besoin, $E$ le stock affiché et $V$ le stock réel, avec $V < E < B$. Le logiciel commande $B - E$. L'atelier dispose alors de $V + (B - E)$ pièces. Il lui en manque $B - V - (B - E) = E - V$.
:::

:::point id=P4 type=nombre reponse="120"
Il te faut 700 vis. L'écran en affiche 320, l'étagère en contient 200. Le logiciel commande selon l'écran. Combien de vis manqueront à la fin ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Expliquez le calcul des besoins à quelqu'un qui n'est jamais entré dans une usine. »"
Une table, une phrase par étage.

--- solution ---

« On me commande 50 tables, dont 10 sont déjà faites : il m'en reste 40. Il leur faut 160 pieds, j'en ai 60 : j'en fabrique 100. Il leur faut 400 vis, j'en ai 120 : j'en commande 280. Ensuite je recule depuis la date du client, étape par étape. Ma limite : si le stock affiché est faux, tout ce qui suit l'est aussi. Je vérifierais donc quelques étagères avant de lancer le calcul. »
:::

## Récapitulatif {#S7}

:::resume
- On prévoit le produit vendu, on calcule ses pièces.
- Les étages se multiplient.
- On retire le stock à chaque étage, avant de descendre.
- On part de la date du client et on recule ; le chemin le plus long décide.
- Recette, stock, délai : une seule donnée fausse suffit à gâcher le résultat.
:::

:::references
- [odoo-documentation] couvre : les nomenclatures et le réapprovisionnement dans un logiciel réel.
- [mit-15-761] couvre : la gestion des opérations et des stocks. En anglais.
:::
