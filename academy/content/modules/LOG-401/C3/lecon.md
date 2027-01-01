## Tenir six semaines {#S1}

:::presentation
Un fournisseur s'arrête. Pourquoi ? Peu importe, pour l'instant. Deux durées comptent : combien de temps tu tiens sans lui, et combien de temps il lui faut pour repartir. Des chercheurs du MIT ont bâti là-dessus une méthode, essayée chez Ford. Ce chapitre apprend à mesurer les deux, à chiffrer l'écart, et à classer dix composants. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Calculer combien de temps on tient.
- Construire une durée de reprise, étape par étape.
- Chiffrer l'écart entre les deux.
- Classer des composants selon ce que leur arrêt coûterait.
:::

## Combien de temps on tient {#S2}

:::definition id=def-survie titre="Le temps de survie"
La durée pendant laquelle l'entreprise livre ses clients **sans** un fournisseur donné. On compte le stock, ce qui est déjà en route, et ce que l'on peut ralentir.
:::

:::propriete id=prop-min titre="La pièce la plus courte décide"
Un produit utilise plusieurs pièces. Si la pièce $i$ dure $t_i$ jours, on peut le fabriquer pendant $\min(t_1, t_2, \ldots)$ jours, et pas un de plus.
:::

:::demonstration de=prop-min
Jusqu'au plus petit des $t_i$, aucune pièce ne manque : on fabrique. Juste après, la pièce correspondante manque, et le produit en a besoin : on ne fabrique plus. Les autres pièces peuvent rester aussi nombreuses que l'on veut, elles n'y changent rien.
:::

:::exemple titre="Ralentir dès le matin"
Il reste 840 capteurs, et l'usine en utilise 70 par jour. Combien de jours tient-on à pleine vitesse, puis à 60 % ?

--- solution ---

À pleine vitesse, $840 \div 70 = 12$ jours. À 60 %, on en utilise $70 \times 0{,}60 = 42$ par jour : $840 \div 42 = 20$ jours. Huit jours gagnés avec les mêmes pièces.
:::

:::attention
Vérifie le stock avec tes yeux. Un fichier peut compter des pièces abîmées, perdues ou déjà promises.
:::

:::point id=P1 type=nombre unite="jours" reponse="20"
Il reste 900 pièces. 300 autres arriveront encore. L'usine en utilise 60 par jour. Combien de jours tient-elle ?
:::

## Combien de temps pour repartir {#S3}

:::definition id=def-reprise titre="Le temps de reprise"
La durée entre l'arrêt et le moment où tu reçois de nouveau **de bonnes pièces**, du même fournisseur ou d'un autre. La remise en marche n'en est qu'une étape.
:::

:::methode titre="Construire une durée de reprise"
1. Demander la liste des étapes, avec leur durée.
2. Chercher celles qui peuvent se faire en même temps.
3. Additionner le long du chemin le plus long.
4. Ajouter les essais, puis le transport.
5. Faire la même chose pour un autre fournisseur, et garder le plus court.
:::

:::exemple titre="Des reprises réelles"
Un incendie touche une usine de Renesas le 19 mars 2021. Les inondations de 2011, en Thaïlande, arrêtent une usine Honda 174 jours, et une usine Toshiba 114 jours. Que retenir de ces durées ?

--- solution ---

Chez Renesas, la production revient à 100 % le 24 juin, soit 97 jours plus tard. Trois usines, trois durées : de trois à six mois. Un plan qui suppose « deux ou trois semaines » serait bien optimiste. Et la même inondation donne des reprises différentes selon les machines et la hauteur de l'eau.
:::

:::attention
Le fournisseur n'a pas intérêt à annoncer une longue reprise : tu pourrais partir. Explique que tu cherches un plan, et non un coupable.
:::

:::point id=P2 type=nombre unite="jours" reponse="55"
Il faut trouver un nouveau fournisseur (5 jours), attendre un outil (30 jours), l'installer (12 jours), puis essayer (8 jours). Chaque étape attend la précédente. Combien de jours ?
:::

## L'écart entre les deux {#S4}

:::definition id=def-ecart titre="L'écart"
Le temps de reprise, moins le temps de survie. S'il est positif, c'est le nombre de jours d'arrêt. S'il est négatif, c'est une marge.
:::

:::python
```python
def perte(tient, repart, marge):
    trou = max(0, repart - tient)
    return trou * marge

dix = [('puce', 20, 97, 4000),
       ('axe', 30, 15, 80000),
       ('joint', 5, 12, 20000)]
for nom, t, d, m in dix:
    print(nom, perte(t, d, m))
```
```sortie
puce 308000
axe 0
joint 140000
```
:::

:::exemple titre="Deux façons de réduire un trou"
On tient 16 jours, et il repart en 40. Un jour d'arrêt coûte 9 000 €. On peut ajouter 6 jours de stock, ou l'aider à repartir 6 jours plus tôt. Que gagne-t-on ?

--- solution ---

Le trou est de 24 jours : 216 000 €. Dans les deux cas, il passe à 18 jours : 162 000 €. On gagne 54 000 €. Jour pour jour, les deux gestes se valent. On compare donc leurs prix.
:::

:::attention
Un écart juste égal à zéro n'est pas une sécurité. Les reprises prennent du retard plus souvent que de l'avance.
:::

:::point id=P3 type=nombre unite="€" reponse="120000"
Un fournisseur repart en 50 jours. On tient 20 jours. Un jour d'arrêt coûte 4 000 € de marge. Combien perd-on ?
:::

## Classer les composants {#S5}

:::definition id=def-classement titre="Le classement"
Une liste triée par **perte possible** : l'écart en jours, multiplié par le coût d'un jour. Ceux dont l'écart est négatif ne coûtent rien aujourd'hui, et restent sous surveillance.
:::

:::exemple titre="Le prix, l'écart, la perte"
Trois composants. A : 2 millions d'euros d'achats, trou de zéro jour. B : 40 000 € d'achats, trou de 20 jours à 1 000 €. C : 3 000 € d'achats, trou de 9 jours à 15 000 €. Lequel passe en premier ?

--- solution ---

A ne coûte rien. B coûte $20 \times 1\,000 = 20\,000$ €. C coûte $9 \times 15\,000 = 135\,000$ €. C passe en premier, alors qu'il est tout en bas de la liste des achats. C'est exactement ce que cette méthode cherche à faire apparaître.
:::

:::attention
Quand on réduit un stock, on réduit un temps de survie. Celui qui décide des stocks doit voir ce classement avant, et non après.
:::

:::point id=P4 type=nombre unite="€" reponse="72000"
Tu peux couvrir 10 jours d'arrêt pour un seul composant. A : 25 jours d'écart à 6 000 € par jour. B : 8 jours d'écart à 9 000 € par jour. Combien sauves-tu avec le meilleur choix ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Onze soupes"
Quand ma grand-mère est morte, il restait onze soupes dans son congélateur. Chacune avait une étiquette, avec son écriture : « poireaux, mars », « courge, pour Louis ». On a décidé d'en manger une par mois, tous ensemble. À la fin, que s'est-il passé ?

--- solution ---

À la neuvième, on s'est mis à en parler tout bas. À la dixième, mon frère a demandé si quelqu'un savait la faire. Personne. Alors on a essayé, chaque dimanche. Trop salée. Trop claire. La onzième est restée dans le bac, pour comparer. Un soir, Louis a goûté, et il a reposé sa cuillère : « C'est elle. » On a mis l'étiquette « poireaux, novembre ». C'est l'écriture de mon frère. La onzième y est toujours. On n'en a plus besoin. On la garde.
:::

## Récapitulatif {#S7}

:::resume
Le temps de survie dit combien de temps tu tiens : la pièce la plus courte décide. Le temps de reprise va jusqu'aux bonnes pièces reçues, étape par étape. Leur écart, multiplié par le coût d'un jour, donne la perte. Classe les composants par perte, et refais le classement quand les stocks changent.
:::

:::references
- [simchi-levi-hbr-2014] couvre : mesurer des durées et un effet plutôt qu'une probabilité.
- [simchi-levi-ford-2015] couvre : la méthode essayée chez Ford.
- [renesas-naka-2021] couvre : un incendie et le retour à 100 % de la production.
- [mit-indice-risque-2014] couvre : les durées de reprise après les inondations de 2011.
:::
