## Une seule punaise {#S1}

:::presentation
Où placer un entrepôt qui livre plusieurs villes ? Ce chapitre calcule le centre pondéré, montre pourquoi il n'est pas le point le moins cher, passe de la ligne droite à la route, puis compare de vrais sites. Toutes les villes et tous les montants sont fictifs.
:::

:::objectifs
- Calculer un centre pondéré, sur une route et sur une carte.
- Trouver le point qui coûte le moins de palettes-kilomètres.
- Passer d'une distance sur la carte à un trajet réel.
- Comparer des sites, loyer compris, et défendre un choix.
:::

## Peser chaque ville {#S2}

:::definition id=def-centre titre="Centre pondéré"
Le **centre pondéré**, ou centre de gravité, est la moyenne des positions, pesée par les volumes. Pour des villes aux positions $x_i$ et aux volumes $w_i$ :

$$x = \frac{w_1 x_1 + w_2 x_2 + \dots}{w_1 + w_2 + \dots}$$

Sur une carte, on fait ce calcul deux fois : vers l'est, puis vers le nord.
:::

:::exemple titre="Trois villes sur une route"
20 palettes au km 0, 20 au km 50, 40 au km 100. Où est le centre ?

--- solution ---

$(0 + 1\,000 + 4\,000) \div 80 = 62{,}5$. Le centre est au km 62,5.
:::

:::point id=P1 type=nombre reponse="60" unite="km"
Une ville prend 20 palettes, au km 0. Une autre en prend 30, au km 100. À quel kilomètre se trouve le centre pondéré ?
:::

## Le point qui coûte le moins {#S3}

:::definition id=def-palette-km titre="Palettes-kilomètres"
Déplacer 20 palettes sur 100 km fait 2 000 **palettes-kilomètres**. Au premier ordre, le coût du transport suit ce nombre.
:::

:::propriete id=prop-majorite titre="La règle de la moitié"
Si un client représente **au moins la moitié** du volume, aucun point ne donne moins de palettes-kilomètres que chez lui.
:::

:::demonstration de=prop-majorite
On s'éloigne de ce client d'une distance $d$, dans n'importe quelle direction. Ses palettes, de volume $w$, font $d$ de plus. Pour chaque autre client, le trajet raccourcit **au plus** de $d$ : un côté d'un triangle est plus court que la somme des deux autres. Le total augmente donc d'au moins $w d - (W - w) d$, où $W$ est le volume total. Ce nombre est positif ou nul dès que $w \ge W \div 2$.
:::

:::propriete id=prop-mediane titre="Sur une route"
Sur une route, le point le moins cher est la ville où, en avançant, on atteint ou dépasse la moitié du volume. On l'appelle la **médiane pondérée**.
:::

:::demonstration de=prop-mediane
On avance d'un kilomètre vers l'est. Les palettes de l'ouest font un kilomètre de plus, celles de l'est un de moins. Tant qu'il y a plus de volume à l'est, avancer fait baisser le total. Dès qu'il y en a plus à l'ouest, avancer le fait monter. On s'arrête donc au moment où l'on dépasse la moitié.
:::

:::attention
Le centre pondéré ne donne **pas** ce point. Il rend minimale la somme des **carrés** des distances. Un client lointain y pèse donc trop.
:::

:::python
```python
def total(x, km, p):
    s = 0
    for i in range(len(km)):
        s = s + p[i] * abs(x - km[i])
    return s

km = [10, 30, 200]
p = [20, 40, 30]
print(total(30, km, p))
print(total(82, km, p))
```
```sortie
5500
7060
```
:::

:::point id=P2 type=nombre reponse="2000"
Un client prend 50 palettes. Un autre, à 100 km, en prend 20. L'entrepôt est chez le premier. Combien de palettes-kilomètres par tournée complète, à l'aller ?
:::

## La carte et le terrain {#S4}

:::definition id=def-detour titre="Coefficient de détour"
Le **coefficient de détour** est le rapport entre la distance par la route et la ligne droite. Il est supérieur à 1, et il change d'une région à l'autre : montagne, fleuve, côte. On le mesure sur quelques trajets connus.
:::

:::methode titre="De la carte au budget"
1. Mesurer la ligne droite.
2. Multiplier par le coefficient de détour.
3. Doubler si le camion rentre à vide.
4. Multiplier par le nombre de livraisons.
5. Vérifier deux ou trois trajets sur une vraie carte routière.
:::

:::point id=P3 type=nombre reponse="260" unite="km"
Un client est à 200 km en ligne droite. La route est 1,3 fois plus longue. Combien de kilomètres à l'aller, par la route ?
:::

## Comparer de vrais sites {#S5}

:::definition id=def-sites titre="Coût total d'un site"
C'est le transport vers les clients, plus le loyer, plus tout ce que ce site change : taxes, salaires, travaux. Ce qui coûte pareil partout peut être laissé de côté.
:::

:::propriete id=prop-plat titre="Le fond est plat"
Autour du meilleur point, un petit déplacement change très peu le total, quand les clients entourent l'entrepôt.
:::

:::exemple titre="Quatre clients en croix"
Quatre clients égaux sont à 100 km, au nord, au sud, à l'est et à l'ouest. On décale l'entrepôt de 20 km vers l'est. De combien monte la somme des distances ?

--- solution ---

Est : 80 km. Ouest : 120 km. Nord et sud : $\sqrt{100^2 + 20^2} \approx 102$ km. Total : 404 km, contre 400. La hausse est de 1 %.
:::

:::attention
Un bail dure des années. On calcule avec les volumes **prévus**, dans plusieurs futurs, et non avec ceux de l'an dernier.
:::

:::point id=P4 type=nombre reponse="122"
En milliers d'euros par an, le site A coûte 84 de transport et 45 de loyer. Le site B coûte 95 et 27. Quel est le total du moins cher ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Où mettriez-vous l'entrepôt ? »"
On te montre cinq villes et leurs volumes, puis on attend.

--- solution ---

« Je regarde d'abord si un client fait la moitié du volume. Sinon, je calcule un point de départ, et je cherche les terrains autour. Le coût y est presque plat : je compare donc surtout les loyers, l'accès et l'embauche. Je refais le calcul avec les volumes prévus dans cinq ans. Si le choix tient dans les deux cas, je le propose, avec ce qu'il coûte de plus que le meilleur point. »
:::

## Récapitulatif {#S7}

:::resume
- Centre pondéré : positions, pesées par les volumes.
- Il réduit les carrés des distances, pas les kilomètres.
- Un client de plus de la moitié : on s'installe chez lui.
- La route est plus longue que la ligne droite, et le camion rentre.
- Autour du meilleur point, le coût est plat.
:::

:::references
- [kuhn-1973-fermat] couvre : le point dont la somme des distances est la plus petite.
- [mit-scm-catalogue] couvre : la place de la conception de réseau dans une formation de logistique.
:::
