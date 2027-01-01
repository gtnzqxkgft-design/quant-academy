## Un livre de poèmes {#S1}

:::presentation
Le chapitre précédent a mesuré l'argent qui se perd quand le magasin a trop peur des invendus. Celui-ci le récupère. Le fournisseur reprend les invendus, ou partage la recette, et chacun gagne plus qu'avant. Encore faut-il bien régler les deux prix. L'exemple des parapluies est fictif.
:::

:::objectifs
- Calculer ce que risque un magasin quand on lui reprend ses invendus.
- Régler le prix de reprise pour obtenir la bonne commande.
- Vérifier que les deux entreprises y gagnent.
- Comprendre le partage de la recette et le coût des retours.
:::

## Reprendre, c'est partager la peur {#S2}

:::definition id=def-reprise titre="Le contrat de reprise"
Le fournisseur vend la pièce $g$ et rachète chaque invendu $b$, avec $b$ plus petit que $g$. Le magasin ne perd plus que $g - b$ sur un invendu. Le reste du risque passe chez le fournisseur, à qui la pièce n'a coûté que sa fabrication.
:::

:::methode titre="Lire une offre de reprise"
1. Calculer le gain sur une vente : prix client moins prix payé.
2. Calculer la perte sur un invendu : prix payé moins prix de reprise.
3. Comparer les deux, avant et après l'offre.
4. Demander comment on compte les invendus, et qui paie le transport du retour.
:::

:::exemple titre="De douze euros à deux"
Le magasin paie 12 € et vend 20 €. L'usine reprend à 10 €. Qu'est-ce qui change pour lui ?

--- solution ---

Il gagne toujours 8 € sur une vente. Il perdait 12 € sur un invendu ; il n'en perd plus que 2. Il commande donc plus de pièces.
:::

:::attention
Une reprise n'est pas une générosité. Le fournisseur paie pour être présent en rayon, et il gagne si les ventes supplémentaires valent plus que les retours.
:::

:::point id=P1 type=nombre unite="€" reponse="8"
Le magasin paie une pièce 18 €. L'usine reprend les invendus à 10 €. Combien perd-il sur un invendu ?
:::

## Ni trop, ni trop peu {#S3}

:::definition id=def-reglage titre="Un prix de reprise bien réglé"
Le prix de reprise est **bien réglé** quand le magasin, en pensant seulement à son profit, commande la quantité bonne pour la chaîne entière.
:::

:::propriete id=prop-reglage titre="Le bon prix de reprise"
Le magasin couvre une proportion $\frac{p - g}{p - b}$ des cas. La chaîne voudrait $\frac{p - c}{p}$. Les deux sont égales quand $b = p - \frac{p (p - g)}{p - c}$.
:::

:::demonstration de=prop-reglage
Une vente manquée coûte $p - g$ au magasin, un invendu $g - b$. La somme des deux est $p - b$, donc il couvre $\frac{p - g}{p - b}$ des cas. On veut $\frac{p - g}{p - b} = \frac{p - c}{p}$. En multipliant en croix, $p (p - g) = (p - c)(p - b)$. On divise par $p - c$ : $p - b = \frac{p (p - g)}{p - c}$, ce qui donne $b$.
:::

:::attention
Avec $b = g$, le magasin ne risque rien et commande toute la demande possible. Avec $b = 0$, il reste trop prudent. Le bon réglage est entre les deux, et il ne dépend pas du nombre de clients.
:::

:::point id=P2 type=nombre reponse="160"
Prix payé 18 €, prix client 30 €, reprise 15 €. La demande va de 0 à 200, chaque nombre ayant autant de chances. Combien le magasin commande-t-il ?
:::

## Que chacun y gagne {#S4}

:::definition id=def-partage titre="Taille du gâteau, taille des parts"
Les contrats bien réglés donnent tous le même profit total. Le prix de gros décide seulement du **partage** : plus il est haut, plus la part du fournisseur est grande. Ce choix se négocie.
:::

:::python
```python
def contrat(p, g, b, c, m):
    q = m*(p - g)/(p - b)
    v = q - q*q/(2*m)
    mag = p*v - g*q + b*(q - v)
    usine = (g - c)*q - b*(q - v)
    return round(q), round(mag), round(usine)

print('gros reprise q mag usine')
for g, b in ((12, 0), (12, 10), (14, 12.5),
             (16, 15), (12, 12)):
    print(g, b, *contrat(20, g, b, 4, 100))
```
```sortie
gros reprise q mag usine
12 0 40 160 320
12 10 80 320 320
14 12.5 80 240 400
16 15 80 160 480
12 12 100 400 200
```
:::

:::exemple titre="Trois contrats qui marchent"
Dans ce tableau, quels contrats l'usine et le magasin peuvent-ils signer tous les deux ?

--- solution ---

Sans reprise, ils gagnent 160 et 320 €. Le contrat à 12 et 10 € ne rapporte rien de plus à l'usine. Celui à 16 et 15 € ne rapporte rien de plus au magasin. Celui à 14 et 12,50 € donne 80 € de plus à chacun. Le remboursement total, lui, fait tomber l'usine à 200 €.
:::

:::attention
Un magasin trop rassuré peut cesser de faire des efforts. Le contrat doit lui laisser quelque chose à perdre.
:::

:::point id=P3 type=nombre unite="€" reponse="960"
Un magasin achète 160 pièces à 18 €. Il en vend 96 à 30 €, et en rend 64 à 15 €. Que gagne-t-il ?
:::

## Partager la recette, payer les retours {#S5}

:::definition id=def-revenu titre="Le partage de la recette"
Le magasin paie la pièce très peu cher, puis reverse une part de chaque vente. Il risque peu sur un invendu, donc il remplit ses rayons. Le fournisseur doit pouvoir vérifier les ventes.
:::

:::exemple titre="Douze étiquettes « Sorti »"
En 1998, une grande chaîne américaine de location de films signe avec des studios. Les cassettes deviennent bien moins chères, et les studios touchent une part des locations. Que se passe-t-il ?

--- solution ---

La chaîne commande plus de copies des nouveaux films. Dans les villes d'essai, les locations ont monté jusqu'à 75 %, selon un article de l'université de Wharton. Sa part du marché américain serait passée de 25 à 31 % en un an. D'autres choses ont pu jouer aussi.
:::

:::attention
Reprendre coûte : transport, tri, parfois destruction. En France, environ 18 % des livres reçus par les librairies suivies repartent. Une partie de ces trajets peut être évitée ; une autre permet à des livres inconnus d'être vus.
:::

:::point id=P4 type=nombre unite="€" reponse="7"
Un magasin paie une pièce 8 €, la vend 25 €, et garde 60 % de ce prix. Combien gagne-t-il sur une vente ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le manteau d'essai"
Ma grand-mère n'achète plus rien pour elle. « À mon âge, dit-elle, ce serait gâcher. » Je veux lui offrir un manteau rouge. Elle le refusera. Que dire, pour qu'elle l'essaie ?

--- solution ---

Je lui ai dit que le magasin le reprenait, jusqu'au 31. Ce n'était pas tout à fait vrai. Elle l'a gardé sur une chaise, avec l'étiquette, pendant deux semaines. Elle le regardait en passant. Le 30, elle est allée chercher le pain avec, « pour voir ». Elle est revenue une heure et demie plus tard. Elle avait fait tout le tour du quartier. Elle a dit : « Il gratte un peu. » Et elle a coupé l'étiquette.
:::

## Récapitulatif {#S7}

:::resume
Reprendre les invendus partage le risque, et le magasin ose commander. Trop peu, il a encore peur ; trop, il ne compte plus. Un prix bien réglé donne la quantité bonne pour la chaîne, et le prix de gros décide des parts. On peut aussi partager la recette. Dans tous les cas, il faut pouvoir compter.
:::

:::references
- [cachon-contrats-2003] couvre : le contrat de reprise et le partage de la recette dans le modèle de la vente unique.
- [pasternack-1985] couvre : ni l'absence de reprise, ni le remboursement total ne conviennent ; un prix intermédiaire le peut.
- [cachon-lariviere-2005] couvre : le partage de la recette, ses forces et ses limites.
- [wharton-blockbuster] couvre : l'histoire de la chaîne de location de films.
- [libraires-retours-2024] couvre : la part des livres retournés en France.
:::
