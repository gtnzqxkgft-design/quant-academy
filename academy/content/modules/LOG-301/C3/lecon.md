## Une heure sur la table {#S1}

:::presentation
Un meilleur plan est accompagné de prix : ce que vaut une unité de plus de chaque ressource. Ce chapitre les calcule, s'en sert pour juger un produit et une offre, montre jusqu'où ils tiennent, puis les utilise pour prouver qu'un plan est le meilleur. L'atelier et ses prix sont des exemples fictifs.
:::

:::objectifs
- Calculer et lire le prix d'une limite.
- Juger un produit par la valeur de ses heures.
- Dire jusqu'où un prix tient.
- Prouver qu'un plan est le meilleur, avec des prix.
:::

## Le prix d'une limite {#S2}

L'atelier de ce chapitre fait deux produits. Le meilleur plan est de 30 A et 40 B, pour 3 000 €.

| | A | B | Disponible |
|---|---|---|---|
| Machine (h) | 2 | 1 | 100 |
| Montage (h) | 1 | 3 | 150 |
| Marge (€) | 40 | 45 | |

:::definition id=def-prix-fictif titre="Prix fictif"
Le **prix fictif** d'une limite est ce que gagne le meilleur objectif quand on relâche cette limite d'une unité, sans rien changer d'autre. On dit aussi **valeur marginale** ou **prix dual**. Il est nul quand la limite n'est pas atteinte.
:::

:::exemple titre="L'heure de machine"
La machine passe de 100 à 105 heures. Quel est le prix fictif d'une heure ?

--- solution ---

$2a + b = 105$ et $a + 3b = 150$ donnent 33 A et 39 B, pour 3 075 €. On gagne 75 € en 5 heures : 15 € l'heure. Le même calcul pour le montage donne 10 €.
:::

:::attention
Ce prix n'est ni un coût, ni une moyenne. La moyenne est de 30 € par heure de machine. L'électricité en coûte peut-être 8. L'heure **de plus**, elle, vaut 15 €.
:::

Une limite du type « au moins » a un prix négatif ou nul, dans un problème de marge : une obligation ne peut pas améliorer le meilleur plan.

:::point id=P1 type=nombre reponse="120" unite="€"
Une heure de machine vaut 15 €, une heure de montage 10 €. On reçoit 4 heures de machine et 6 heures de montage de plus. Combien gagne-t-on ?
:::

## Juger un produit {#S3}

:::definition id=def-valeur-heures titre="Valeur des ressources consommées"
La **valeur des ressources** d'un produit est la somme de ce qu'il consomme, chaque ressource comptée à son prix fictif. Son **gain réel** est sa marge moins cette valeur.
:::

:::propriete id=prop-equilibre titre="Ce qui entre, ce qui reste dehors"
Dans un meilleur plan, un produit fabriqué a un gain réel nul. Un produit que l'on ne fabrique pas a un gain réel négatif ou nul.
:::

:::exemple titre="Faut-il lancer C ?"
C rapporte 44 €. Il prend 2 h de machine et 2 h de montage.

--- solution ---

Ses heures valent $2 \times 15 + 2 \times 10 = 50$ €. Son gain réel est de $-6$ €. On ne le lance pas à ce prix. Il faudrait le vendre 6 € de plus, ou descendre le montage à moins d'une heure et vingt-quatre minutes.
:::

:::python
```python
def gain_reel(marge, heures, prix):
    return marge - sum(h * p for h, p in zip(heures, prix))

prix = [15, 10]
print("A", gain_reel(40, [2, 1], prix))
print("B", gain_reel(45, [1, 3], prix))
print("C", gain_reel(44, [2, 2], prix))
```
```sortie
A 0
B 0
C -6
```
:::

:::point id=P2 type=nombre reponse="50" unite="€"
Un produit prend 2 heures de machine à 15 € et 2 heures de montage à 10 €. Combien valent ces heures ?
:::

## Jusqu'où ce prix tient {#S4}

:::propriete id=prop-portee titre="Des marches qui descendent"
Quand on augmente une seule ressource, la meilleure marge suit une ligne brisée. Le prix fictif est la pente de cette ligne. Il est constant par morceaux, et ne remonte jamais.
:::

Pour la machine, avec 150 heures de montage :

| Heures de machine | Ce que l'on fabrique | Prix de l'heure |
|---|---|---|
| de 0 à 50 | des B seulement | 45 € |
| de 50 à 300 | des A et des B | 15 € |
| au-delà de 300 | des A seulement | 0 € |

:::exemple titre="Une panne"
La machine tombe de 100 à 40 heures. Combien perd-on ?

--- solution ---

De 100 à 50 heures, on perd $50 \times 15 = 750$ €. De 50 à 40 heures, $10 \times 45 = 450$ €. En tout, 1 200 €. Il reste 40 B, soit 1 800 €.
:::

:::attention
Si **toutes** les ressources grandissent dans la même proportion, la marge grandit de même, et les prix ne changent pas. L'essoufflement vient d'une ressource qui grandit seule.
:::

:::point id=P3 type=nombre reponse="3000" unite="€"
Une heure de machine vaut 15 €, jusqu'à 300 heures, puis zéro. On passe de 100 à 320 heures. Combien gagne-t-on ?
:::

## Prouver avec des prix {#S5}

:::propriete id=prop-dualite titre="Le plafond"
Soit des prix positifs, un par ressource, tels que chaque produit ait une valeur de ressources **au moins égale** à sa marge. Alors aucun plan ne rapporte plus que la valeur totale des ressources disponibles.
:::

:::demonstration de=prop-dualite
Prenons un plan possible quelconque. Sa marge est la somme des marges de ses produits. Chacune est au plus la valeur des ressources que le produit consomme. Donc la marge est au plus la valeur de toutes les ressources **consommées**. Et l'on n'en consomme jamais plus que ce qui est disponible, à des prix positifs. La marge est donc au plus la valeur des ressources **disponibles**.
:::

:::exemple titre="La preuve pour notre atelier"
Avec 15 € et 10 €, prouver que 3 000 € est le mieux possible.

--- solution ---

Une A consomme $2 \times 15 + 10 = 40$ €, sa marge. Une B consomme $15 + 3 \times 10 = 45$ €, sa marge. Les prix couvrent donc les deux produits. Toutes les heures valent $100 \times 15 + 150 \times 10 = 3\,000$ €. Aucun plan ne dépasse 3 000 €, et le plan de 30 A et 40 B les atteint.
:::

:::propriete id=prop-dualite-forte titre="Les deux se rejoignent"
Si un programme linéaire a un meilleur plan, il existe des prix dont le plafond est exactement égal à la valeur de ce plan. Chercher ces prix est un second programme linéaire : le **dual** du premier. Nous admettons ce théorème.
:::

:::attention
Un plafond ne vaut que si **tous** les produits sont couverts. Avec 10 € et 10 €, une A ne vaut que 30 € d'heures, pour 40 € de marge : le total de 2 500 € ne prouve rien.
:::

:::point id=P4 type=nombre reponse="3000" unite="€"
100 heures à 15 € et 150 heures à 10 €. Ces prix couvrent la marge de chaque produit. Quel plafond donnent-ils ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Où mettre le prochain euro ? »"
On te dit : « J'ai un budget pour un seul atelier cette année. Lequel ? »

--- solution ---

« Je regarde le prix fictif de chaque atelier, et ce que coûte une heure de plus chez lui. L'écart entre les deux donne le gain par heure. Je lis jusqu'où ce gain tient, puis je relance le modèle avec l'investissement complet, car il est grand. Enfin, je vous montre les prix d'après : ils disent quel atelier bloquera l'an prochain. »
:::

## Récapitulatif {#S7}

:::resume
- Prix fictif : ce que vaut une unité de plus.
- Il est nul s'il en reste.
- Un produit doit rembourser ses heures.
- Le prix tient près du plan, puis baisse.
- Des prix qui couvrent tout donnent un plafond.
- Plan égal au plafond : c'est prouvé.
:::

:::references
- [mit-15-053] couvre : la sensibilité et les prix fictifs, séance 6.
- [mit-15-093j] couvre : la dualité, séances 5 et 6, et la sensibilité, séance 7.
:::
