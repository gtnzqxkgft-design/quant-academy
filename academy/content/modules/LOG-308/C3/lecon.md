## Un produit sans passé {#S1}

:::presentation
Comment prévoir un objet que personne n'a encore acheté ? On ne peut pas interroger son passé. On interroge celui de ses voisins, on écrit ce que l'on attend, puis on corrige dès les premières ventes. Ce chapitre suit un sac à dos, du premier papier à la seconde commande. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Choisir trois produits voisins et en tirer un niveau de ventes.
- Répartir ce niveau dans le temps avec un profil.
- Corriger la prévision après deux semaines.
- Partager la commande en deux.
:::

## Des produits voisins {#S2}

:::definition id=def-voisin titre="Un produit voisin"
Un produit déjà vendu, au même client, pour le même usage, à un prix proche, et sorti au même moment de l'année. On ramène ses ventes à un magasin, pour pouvoir comparer.
:::

:::methode titre="Prévoir avec trois voisins"
1. Lister les produits semblables, **y compris ceux qui se sont mal vendus**.
2. En garder au moins trois, et noter pourquoi.
3. Calculer leurs ventes moyennes par magasin.
4. Multiplier par le nombre de magasins du nouveau produit.
5. Écrire aussi le résultat avec le plus faible et avec le plus fort.
:::

:::exemple titre="Ce que disent les entreprises"
Une enquête a demandé à des entreprises la précision de leurs prévisions, un an après le lancement. Elles déclarent environ 63 % pour une variante d'un produit existant, et 40 % pour un produit entièrement nouveau. Qu'en tirer ?

--- solution ---

Plus les voisins sont loin, moins la prévision est bonne. Pour un produit entièrement nouveau, une prévision fausse de moitié n'a rien d'étrange. On prépare donc la correction dès le premier jour. Ces nombres sont déclarés par les entreprises elles-mêmes : ils donnent un ordre de grandeur, et non une mesure.
:::

:::attention
Un catalogue ne montre que les survivants. Une moyenne de succès donne une prévision trop haute.
:::

:::point id=P1 type=nombre unite="pièces" reponse="400"
Trois voisins ont vendu 11, 16 et 21 pièces par magasin. Le nouveau produit sera dans 25 magasins. Combien en prévoir ?
:::

## Le profil de vente {#S3}

:::definition id=def-profil titre="Le profil de vente"
La part de la saison vendue chaque semaine. La somme de toutes les parts fait 100 %. Le profil dit **quand**, le niveau dit **combien**.
:::

:::exemple titre="Le début n'est pas la suite"
Un produit vend 100 pièces la première semaine. Chez les voisins, elle représente 10 % d'une saison de 26 semaines. Combien annoncer pour la saison ?

--- solution ---

$100 \div 0{,}10 = 1\,000$ pièces. Multiplier 100 par 26 donnerait 2 600, comme si toutes les semaines étaient des semaines de lancement.
:::

:::attention
Un profil dépend de la date de sortie. Celui d'un produit sorti en mars ne convient pas à un produit sorti en août.
:::

:::point id=P2 type=nombre unite="ventes" reponse="90"
On prévoit 750 ventes sur la saison. Les voisins font 7 % la première semaine et 5 % la deuxième. Combien de ventes attendre en deux semaines ?
:::

## Corriger après deux semaines {#S4}

:::methode titre="Mélanger l'ancien et le nouveau"
1. Vérifier que le produit était bien en rayon. Sinon, écarter les jours vides.
2. Diviser les ventes par la part de la saison qu'elles représentent chez les voisins.
3. Choisir une confiance $w$ entre 0 et 1 pour ce résultat.
4. Nouvelle prévision : $w \times \text{avis des ventes} + (1 - w) \times \text{ancienne prévision}$.
5. Recommencer chaque semaine, avec une confiance plus grande.
:::

:::propriete id=prop-melange titre="Le mélange reste entre les deux avis"
Si $0 \leq w \leq 1$, la nouvelle prévision est comprise entre l'ancienne prévision et l'avis des ventes.
:::

:::demonstration de=prop-melange
Notons $A$ l'ancienne prévision et $V$ l'avis des ventes. Le mélange vaut $wV + (1 - w)A = A + w(V - A)$. Si $w = 0$, on reste en $A$. Si $w = 1$, on arrive en $V$. Entre les deux, on parcourt une fraction $w$ du chemin de $A$ vers $V$ : on ne sort pas de l'intervalle.
:::

:::python
```python
# parts de la saison chez les voisins
parts = [0.08, 0.07, 0.07, 0.06]
ventes = [110, 88, 91, 70]
avant = 800
confiance = [0.3, 0.5, 0.65, 0.75]

v = p = 0
for i in range(4):
    v = v + ventes[i]
    p = p + parts[i]
    w = confiance[i]
    n = w * v / p + (1 - w) * avant
    print(i + 1, round(v / p),
          round(n))
```
```sortie
1 1375 972
2 1320 1060
3 1314 1134
4 1282 1162
```
:::

:::attention
Les ventes notées s'arrêtent quand le rayon est vide. Un produit en rupture paraît mal aimé, alors qu'il a manqué.
:::

:::point id=P3 type=nombre unite="ventes" reponse="600"
En deux semaines, on a vendu 78 pièces. Chez les voisins, ces deux semaines font 13 % de la saison. Quelle saison cela annonce-t-il ?
:::

## Ne pas tout commander d'avance {#S5}

:::definition id=def-engager titre="La part engagée"
La part de la prévision que l'on commande avant d'avoir vu la moindre vente. Le reste se décide après les premières ventes, avec la prévision corrigée.
:::

:::exemple titre="Des vêtements de ski, commandés en deux fois"
Un fabricant de vêtements de ski, Sport Obermeyer, engageait 40 % de sa production avant les premières commandes des magasins. Il demandait leur avis à plusieurs acheteurs. Plus ils étaient en désaccord sur un vêtement, plus l'erreur réelle était grande. Que fabriquer d'abord ?

--- solution ---

Les vêtements sur lesquels les avis se ressemblent : le risque d'en faire trop y est petit. Les autres attendent les premières commandes. Pour ce fabricant, une vente manquée coûtait en général trois à quatre fois plus qu'un vêtement invendu : il ne fallait donc pas non plus commander trop peu.
:::

:::attention
Commander en deux fois ne sert que si le fournisseur livre avant la fin de la saison. Compare son délai au profil de vente.
:::

:::point id=P4 type=nombre unite="pièces" reponse="340"
On prévoyait 900 pièces, et l'on en a commandé 40 %. Après deux semaines, la prévision passe à 700. Combien commander encore ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La recette sans quantités"
Mon père n'avait jamais fait la soupe de ma mère. Il en avait mangé pendant quarante ans. Le premier hiver sans elle, il a ouvert le cahier. Elle avait écrit : « Comme d'habitude. » Comment a-t-il fait ?

--- solution ---

Il a appelé ses deux belles-sœurs. L'une mettait trois carottes, l'autre cinq. Il en a mis quatre. Il a goûté, il a ajouté du sel, il a goûté encore. Le troisième dimanche, il a posé la cuillère, et il est resté longtemps devant la fenêtre. Puis il nous a servis. Dans le cahier, sous « Comme d'habitude », il a écrit : « Quatre. »
:::

## Récapitulatif {#S7}

:::resume
Sans passé, pars de trois voisins, échecs compris, ramenés à un magasin. Leur profil dit quand arrivent les ventes : écris ce que tu attends, et date-le. Après deux semaines, divise les ventes par leur part de la saison et mélange avec l'ancienne prévision. Commande en deux fois. Un désaccord entre acheteurs annonce une grande erreur.
:::

:::references
- [kahn-nouveaux-produits] couvre : la précision déclarée des prévisions de nouveaux produits.
- [fisher-raman-1996] couvre : la commande en deux fois et le désaccord entre acheteurs.
- [hyndman-prevision] couvre : la prévision par analogie.
:::
