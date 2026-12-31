## Livré demain {#S1}

:::presentation
Promettre « demain » se décide avec une carte et une calculatrice. Ce chapitre mesure la part de clients que l'on peut servir en un jour, le prix de chaque point gagné, le stock que l'on ajoute sans le voir, et la promesse à faire selon le produit. Les cas sont fictifs.
:::

:::objectifs
- Passer d'une nuit de camion à un rayon sur la carte.
- Mesurer la part des commandes à portée d'un jour.
- Chiffrer le prix d'une commande livrée plus vite.
- Estimer le stock de sécurité avec plusieurs entrepôts.
- Choisir les produits à rapprocher des clients.
:::

## Qui peut-on livrer demain ? {#S2}

:::definition id=def-couverture titre="Couverture en un jour"
La **couverture en un jour** est la part des commandes dont le client se trouve assez près d'un entrepôt pour être livré le lendemain. On compte des commandes, pas des villes ni des kilomètres carrés.
:::

:::methode titre="D'une nuit à un rayon"
1. Les heures entre le départ et l'arrivée promise, moins le chargement et le déchargement.
2. Ces heures, multipliées par la vitesse moyenne : des kilomètres de route.
3. Ces kilomètres, divisés par le détour habituel des routes : un rayon en ligne droite.
4. Les commandes dans ce rayon, divisées par toutes les commandes.
:::

:::attention
Un délai moyen ne dit pas combien de clients sont servis à temps. La même moyenne peut cacher des clients livrés le soir même et d'autres au bout de trois jours.
:::

:::point id=P1 type=nombre reponse="80" unite="%"
Commandes par jour : 50 à Aube et 30 à Brise, à une nuit de camion, puis 20 à Cime, trop loin. Quelle part peut être livrée demain ?
:::

## Le prix du dernier pour cent {#S3}

:::propriete id=prop-dernier titre="Chaque point coûte plus que le précédent"
Si l'on ouvre d'abord les entrepôts qui couvrent le plus de clients, chaque ouverture ajoute moins de points que la précédente. À prix égal par entrepôt, le point coûte donc de plus en plus cher.
:::

:::demonstration de=prop-dernier
Supposons que la troisième ouverture gagne plus de points que la deuxième. Le troisième site couvre alors beaucoup de clients encore hors de portée. Ces clients étaient déjà hors de portée à l'étape d'avant, et peut-être d'autres avec eux. Ce site aurait donc gagné au moins autant de points en deuxième position : on l'aurait choisi plus tôt. C'est contraire à la règle suivie.
:::

:::exemple titre="Une commande plus rapide, à quel prix ?"
Un magasin en ligne reçoit 30 000 commandes par an. Un entrepôt de plus coûte 90 000 € par an et fait passer la couverture de 75 à 85 %.

--- solution ---

Il gagne dix points, soit $3\,000$ commandes. Chacune coûte $90\,000 \div 3\,000 = 30$ € de plus. À comparer avec la marge d'une commande, et avec ce que les clients acceptent de payer.
:::

:::python
```python
def prix_du_point(parts, loyer):
    for k in range(1, len(parts)):
        gain = parts[k] - parts[k - 1]
        print(k + 1, gain, round(loyer / gain, 1))

prix_du_point([45, 70, 83, 90, 94], 60)
```
```sortie
2 25 2.4
3 13 4.6
4 7 8.6
5 4 15.0
```
:::

:::point id=P2 type=nombre reponse="2"
Passer de 70 à 90 % de clients livrés en un jour coûte 40 milliers d'euros par an. Combien coûte un point, en milliers d'euros ?
:::

## Plus d'entrepôts, plus de stock {#S4}

:::propriete id=prop-stock titre="La racine, dans l'autre sens"
Si les ventes des régions varient sans lien entre elles, et de la même façon, il faut avec $n$ entrepôts environ $\sqrt{n}$ fois le stock de sécurité d'un entrepôt unique, pour le même service.
:::

:::demonstration de=prop-stock
Notons $\sigma$ l'écart type des ventes d'une région. Pour des ventes sans lien, les variances s'ajoutent : l'écart type du total vaut $\sqrt{n}\,\sigma$. Au centre, le stock de sécurité est proportionnel à $\sqrt{n}\,\sigma$. Séparés, les $n$ stocks sont chacun proportionnels à $\sigma$, donc $n\,\sigma$ en tout. Le rapport vaut $n \div \sqrt{n} = \sqrt{n}$.
:::

:::attention
Si toutes les régions montent et descendent ensemble, comme pour un jouet à Noël, regrouper le stock n'aide presque plus. La règle exagère alors le stock à ajouter.
:::

:::point id=P3 type=nombre reponse="2000"
Un entrepôt garde 1 000 palettes de sécurité. On passe à quatre entrepôts, avec le même service. Combien de palettes de sécurité faut-il en tout, environ ?
:::

## Promettre à qui, et quoi {#S5}

:::definition id=def-tenue titre="Promesse tenue"
Une promesse est **tenue** quand le produit était en stock **et** que le camion est arrivé à l'heure. Si les deux n'ont pas de lien, on multiplie leurs deux parts.
:::

:::methode titre="Une promesse par famille de produits"
1. Classer les produits selon le nombre de commandes.
2. Rapprocher des clients ceux qui partent souvent.
3. Garder les autres au centre, où leur stock se partage.
4. Repérer ceux dont un jour d'attente coûte très cher au client.
5. Écrire la date sur la page, avant le paiement.
:::

:::exemple titre="Tout copier, ou trier ?"
Au centre, 400 palettes de sécurité pour les produits rapides, 600 pour les lents. On ouvre quatre régions.

--- solution ---

Tout copier demande $1\,000 \times 2 = 2\,000$ palettes. Copier seulement les rapides demande $400 \times 2 + 600 = 1\,400$ palettes. On évite 600 palettes, et les produits les plus demandés partent quand même de tout près.
:::

:::point id=P4 type=nombre reponse="1300"
Au centre, 300 palettes de sécurité pour les produits rapides et 700 pour les lents. On copie seulement les rapides dans quatre régions. Combien de palettes en tout ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Peut-on promettre demain ? »"
On te donne une carte des commandes et trois réseaux possibles.

--- solution ---

« Je mesure d'abord la part des commandes à une nuit de camion, aujourd'hui, puis avec chaque réseau. Je chiffre la route, les loyers et le stock de sécurité en plus. Je divise le coût en plus par les commandes gagnées : cela donne le prix d'une commande plus rapide. Je propose ensuite ce prix à quelques clients, et je regarde combien l'acceptent. Je finis par une promesse différente selon les produits. »
:::

## Récapitulatif {#S7}

:::resume
- Une promesse est un cercle : compter les commandes dedans.
- Chaque point coûte plus que le précédent.
- Stock de sécurité : multiplié par la racine du nombre d'entrepôts.
- Rapprocher les produits rapides, garder les lents au centre.
- Tenue : en stock et à l'heure.
:::

:::references
- [scmr-entrepots] couvre : les distances et les délais aux États-Unis, selon le nombre d'entrepôts.
- [mit-esd-260j] couvre : les réseaux et les stocks d'une chaîne logistique.
:::
