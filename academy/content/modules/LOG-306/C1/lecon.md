## Un petit cœur sur le site {#S1}

:::presentation
Livrer un colis chez quelqu'un coûte surtout des minutes. Ce chapitre calcule le prix d'un arrêt, cherche où passent les minutes, montre pourquoi une ville serrée coûte moins cher, et mesure ce que change la promesse faite au client. Les données sont fictives, sauf celles des deux études citées.
:::

:::objectifs
- Calculer le coût d'un arrêt et le coût d'un colis.
- Découper une tournée en approche, route et temps à la porte.
- Calculer l'effet de la densité sur la distance entre deux arrêts.
- Dire ce que coûte une promesse de livraison.
:::

## Ce que coûte un arrêt {#S2}

:::definition id=def-arret titre="Le coût d'un arrêt"
C'est le coût de toute la tournée (conducteur, véhicule, énergie, assurance, route du dépôt comprise), partagé entre le nombre d'arrêts. Un **arrêt** est une adresse où l'on s'arrête, même pour plusieurs colis.
:::

:::methode titre="Calculer le coût d'un arrêt"
1. Additionner ce que coûte une heure : conducteur et véhicule.
2. Compter les arrêts faits en une heure, sur de vraies tournées.
3. Diviser le premier nombre par le second.
4. Pour le colis, diviser encore par le nombre de colis par arrêt.
:::

:::exemple titre="La brosse à dents"
Le conducteur coûte 28 € par heure, la camionnette 7 €. On fait 14 arrêts par heure. Une brosse à dents est vendue 3 €, livraison offerte. Que reste-t-il ?

--- solution ---

$\frac{28 + 7}{14} = 2{,}50$ € par arrêt. Il reste 0,50 € pour acheter la brosse, l'emballer et faire tourner le site. Ce client coûte de l'argent, sauf s'il achète autre chose en même temps.
:::

:::attention
Un colis ajouté à une journée qui a de la place coûte très peu. Mais un tarif s'applique à tous les colis, et il doit couvrir le coût moyen : sinon, on remplit des camionnettes à perte.
:::

:::point id=P1 type=nombre unite="€" reponse="3"
Une heure de tournée coûte 39 €, et l'on y fait 13 arrêts. Combien coûte un arrêt ?
:::

## Où passe la minute {#S3}

:::definition id=def-temps titre="Les trois morceaux d'une tournée"
L'**approche** est la route entre le dépôt et le quartier, aller et retour. La **route entre arrêts** relie deux portes. Le **temps à la porte** comprend la place à trouver, le colis à chercher, la marche, l'étage et la remise.
:::

:::propriete id=prop-arrets titre="Le nombre d'arrêts d'une journée"
Si la tournée dure $T$ minutes, l'approche $A$ minutes et chaque arrêt $m$ minutes, route comprise, on fait $n = \frac{T - A}{m}$ arrêts.
:::

:::demonstration de=prop-arrets
Il reste $T - A$ minutes après l'approche. Chaque arrêt en consomme $m$. Donc $n$ arrêts consomment $n \times m$ minutes, et la journée est pleine quand $n \times m = T - A$. On divise par $m$.
:::

:::exemple titre="À Londres, on marche"
Dans le centre de Londres, des chercheurs ont suivi 25 tournées de colis. La marche pouvait prendre 62 % de la durée. Que gagnerait-on avec une camionnette deux fois plus rapide ?

--- solution ---

Au mieux, la moitié du temps passé à rouler. Or il ne peut pas dépasser 38 % de la tournée, et il contient aussi les recherches de place. Le gain serait de 19 % au grand maximum, et en ville une camionnette ne peut pas rouler deux fois plus vite. Le temps à pied est la bonne cible.
:::

:::attention
Une petite perte répétée à chaque porte pèse plus qu'une grosse perte qui arrive une fois. Deux minutes de plus sur un arrêt de quatre minutes font perdre un arrêt sur trois.
:::

:::point id=P2 type=nombre unite="arrêts" reponse="70"
Une tournée dure 400 minutes, dont 50 minutes d'approche. Chaque arrêt prend 5 minutes. Combien d'arrêts ?
:::

## Plus serré, moins cher {#S4}

:::definition id=def-densite titre="La densité"
C'est le nombre d'arrêts par kilomètre carré, pour une même journée et un même transporteur. Trois transporteurs qui se partagent une rue ont chacun une densité trois fois plus faible.
:::

:::propriete id=prop-densite titre="La distance suit la racine"
Quand la densité est multipliée par $k$, la distance entre deux arrêts voisins est divisée par $\sqrt{k}$, si les arrêts sont répartis de la même façon.
:::

:::demonstration de=prop-densite
Prends la carte des arrêts, et réduis-la en divisant toutes les longueurs par $\sqrt{k}$. Les mêmes arrêts tiennent alors dans une surface divisée par $\sqrt{k} \times \sqrt{k} = k$. La densité est donc multipliée par $k$. Et chaque distance, elle, a été divisée par $\sqrt{k}$.
:::

:::python
```python
from math import sqrt

route, vitesse, porte = 1200, 400, 2

print('densite metres minutes')
for k in (1, 4, 9, 16, 100):
    metres = route / sqrt(k)
    minutes = metres / vitesse + porte
    print(k, round(metres),
          round(minutes, 1))
```
```sortie
densite metres minutes
1 1200 5.0
4 600 3.5
9 400 3.0
16 300 2.8
100 120 2.3
```
:::

:::exemple titre="La dernière ville du tableau"
Dans ce programme, la densité passe de 16 à 100, et l'on ne gagne qu'une demi-minute. Pourquoi si peu ?

--- solution ---

La route est déjà courte : 300 mètres, moins d'une minute. Il reste les deux minutes à la porte, que la densité ne touche pas. Passé un certain point, grossir ne suffit plus : il faut des casiers, des codes et des colis bien rangés.
:::

:::attention
Un coût moyen calculé en centre-ville ne vaut que pour le centre-ville. Avant de promettre le même prix partout, refais le calcul avec l'approche et la distance de chaque zone.
:::

:::point id=P3 type=nombre unite="m" reponse="350"
Deux arrêts sont séparés de 700 mètres. La densité est multipliée par 4. Quelle est la nouvelle distance entre deux arrêts ?
:::

## Ce que la promesse change {#S5}

:::definition id=def-promesse titre="La promesse de livraison"
C'est ce que l'on annonce au client : un délai, un créneau, un lieu, un prix. Plus elle est courte ou précise, moins on peut regrouper les arrêts, et plus chaque arrêt coûte cher.
:::

:::exemple titre="Trois heures ou neuf heures"
Une étude de 2009 a simulé des tournées. Un créneau de trois heures y coûte de 30 à 45 % de plus qu'une livraison sans présence, à faire dans une journée de neuf heures. Un arrêt coûte 3 € sans créneau. Combien faut-il demander au client pressé ?

--- solution ---

Entre $0{,}30 \times 3 = 0{,}90$ € et $0{,}45 \times 3 = 1{,}35$ € de plus, si ces résultats s'appliquent à ta ville. Ce n'est pas garanti : il faut le mesurer sur tes propres tournées.
:::

:::attention
Si toutes les livraisons sont au même prix, chacun choisit la plus rapide, même sans en avoir besoin. Montrer un prix, ou un avantage à attendre, suffit souvent à regrouper.
:::

:::point id=P4 type=nombre unite="€" reponse="3"
Un arrêt coûte 4,50 €. On y dépose en moyenne 1,5 colis. Combien coûte un colis ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La dernière ferme"
La factrice faisait six kilomètres de plus, chaque matin, pour la ferme du bout. Souvent, il n'y avait qu'un prospectus. Ma grand-mère y vivait seule. Un jour, on a proposé de mettre une boîte aux lettres au carrefour : tout le monde y gagnait. La factrice a refusé. Avait-elle tort ?

--- solution ---

Sur la feuille, oui. Un matin de février, les volets étaient fermés à neuf heures. Elle a frappé, puis elle a appelé. C'était une hanche. Ma grand-mère a marché de nouveau en avril. La factrice ne l'a jamais raconté comme un exploit. Elle disait : « J'avais un prospectus. »
:::

## Récapitulatif {#S7}

:::resume
Le coût d'un arrêt est le coût de la tournée partagé entre ses arrêts. Une journée se découpe en approche, route et temps à la porte. Une densité quatre fois plus forte divise la distance par deux, mais ne change pas la porte. Une promesse rapide ou précise empêche de regrouper, et coûte plus cher.
:::

:::references
- [allen-londres-2018] couvre : la part de la marche dans 25 tournées suivies à Londres.
- [boyer-dernier-km-2009] couvre : le coût d'un créneau de trois heures, et l'effet de la densité des clients.
:::
