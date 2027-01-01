## La semaine de la promotion {#S1}

:::presentation
Une promotion fait monter les ventes. De combien, vraiment ? Et que faut-il commander la prochaine fois ? Ce chapitre mesure l'effet d'une promotion, retire ce qu'elle a seulement déplacé, la fait entrer dans un calcul de prévision, puis traque l'erreur la plus discrète du métier : utiliser une donnée que l'on ne connaîtra pas à temps. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Mesurer l'effet d'une promotion par rapport à une base.
- Retirer le creux et les ventes prises aux autres articles.
- Combiner promotion, calendrier et météo.
- Écarter une donnée connue trop tard.
:::

## L'effet d'une promotion {#S2}

:::definition id=def-base titre="La base et le multiplicateur"
La **base** est ce que l'on aurait vendu la même semaine sans promotion. Le **multiplicateur** est le rapport entre les ventes réelles et cette base. Le **surplus** est leur différence.
:::

:::methode titre="Estimer une base"
1. Prendre plusieurs semaines voisines, sans événement, et faire leur moyenne.
2. La corriger si la semaine est spéciale : fête, vacances, canicule.
3. Quand c'est possible, regarder un magasin **témoin**, semblable, sans promotion.
4. Écrire la base à côté du résultat, pour que chacun puisse la discuter.
:::

:::exemple titre="Le magasin témoin"
Pendant une canicule, un magasin en promotion multiplie ses ventes de glaces par 3. Un magasin semblable, sans promotion, les multiplie par 2. Quel est l'effet de la promotion ?

--- solution ---

Sans promotion, le premier aurait fait 2, comme le second. La promotion a donc multiplié par $3 \div 2 = 1{,}5$. Écrire « ×3 » dans le cahier ferait commander deux fois trop, par temps frais.
:::

:::attention
Une seule promotion donne une seule mesure. Son multiplicateur dépend de la remise, de l'affiche, de la saison et du produit. Note tout cela avec le résultat.
:::

:::point id=P1 type=nombre unite="fois" reponse="2.4"
Une semaine normale, on vend 150 pièces. Pendant la promotion, on en vend 360. Quel est le multiplicateur ?
:::

## Ce qu'elle a pris ailleurs {#S3}

:::definition id=def-net titre="L'effet net"
C'est le surplus, moins ce que la promotion a seulement déplacé : le **creux** des semaines suivantes, et les ventes prises aux autres articles du magasin.
:::

:::exemple titre="Trois quarts, ou un tiers ?"
Une étude portant sur 173 marques attribue en moyenne les trois quarts de la réaction à une promotion au changement de marque. Une autre, qui compte en unités vendues, trouve environ un tiers. Laquelle utiliser dans un magasin ?

--- solution ---

La première décompose une élasticité, c'est-à-dire une réaction en pourcentage. La seconde compte des unités. Pour calculer un effet net en paquets, c'est la seconde façon de compter qu'il faut. Le mieux reste de mesurer dans son propre rayon.
:::

:::exemple titre="Beaucoup de ventes, peu de marge"
On vend d'habitude 100 pièces à 4 € de marge. En promotion, 300 pièces à 1 € de marge. Que gagne le magasin ?

--- solution ---

400 € une semaine normale, 300 € pendant la promotion. Les ventes ont triplé et le gain a baissé d'un quart. Il faut comparer des marges, et non des piles de cartons.
:::

:::attention
Une promotion trop régulière apprend aux clients à attendre. La base baisse, et le multiplicateur paraît de plus en plus beau. Surveille la base d'une année à l'autre.
:::

:::point id=P2 type=nombre unite="ventes" reponse="190"
Une promotion a fait vendre 400 pièces de plus que la base. Les semaines suivantes, on en a vendu 120 de moins que d'habitude. Les autres articles du rayon en ont vendu 90 de moins. Quel est l'effet net ?
:::

## Mettre la promotion dans le calcul {#S4}

:::definition id=def-variable titre="Une variable explicative"
C'est une information qui aide à prévoir les ventes : un prix, une promotion, une fête, la météo. Elle doit avoir une raison d'agir, et améliorer la prévision sur des semaines que le modèle n'a pas vues.
:::

:::propriete id=prop-logs titre="Des produits qui deviennent des sommes"
Si les ventes sont $V = B \times m \times n$, alors $\ln V = \ln B + \ln m + \ln n$ : en logarithmes, les effets s'ajoutent.
:::

:::demonstration de=prop-logs
Le logarithme d'un produit est la somme des logarithmes : $\ln(ab) = \ln a + \ln b$ pour $a$ et $b$ positifs. On l'applique deux fois : $\ln(B \times m \times n) = \ln(B \times m) + \ln n = \ln B + \ln m + \ln n$. Une régression sur $\ln V$, avec une colonne « promotion » qui vaut 0 ou 1, estime donc $\ln m$, et l'exponentielle redonne le multiplicateur.
:::

:::python
```python
from math import exp, log

# ventes : (promo, fete, ventes)
s = [(0, 0, 400), (1, 0, 720),
     (0, 1, 500), (1, 1, 900)]
v = {(p, f): x for p, f, x in s}

promo = log(v[1, 0]) - log(v[0, 0])
fete = log(v[0, 1]) - log(v[0, 0])
print(round(exp(promo), 2),
      round(exp(fete), 2))
deux = log(v[0, 0]) + promo + fete
print(round(exp(deux)), v[1, 1])
```
```sortie
1.8 1.25
900 900
```
:::

:::attention
Plus on ajoute de variables, plus l'erreur sur le passé baisse, même si elles n'ont aucun sens. Juge chacune sur des semaines cachées.
:::

:::point id=P3 type=nombre unite="ventes" reponse="600"
La base est de 250 ventes. La promotion multiplie par 2 et le jour férié par 1,2. Combien de ventes prévoir, si les deux tombent la même semaine ?
:::

## La donnée connue trop tard {#S5}

:::definition id=def-fuite titre="La fuite de données"
Il y a **fuite** quand le modèle utilise, pendant le test, une information qu'il n'aura pas au moment de décider. Le test est alors trop beau, et la réalité déçoit.
:::

:::methode titre="Interroger chaque colonne"
1. À quelle date cette valeur est-elle connue ?
2. À quelle date passe-t-on la commande ?
3. Si la valeur arrive après, la retirer, ou la remplacer par ce que l'on savait ce jour-là.
4. Refaire le test, avec cette valeur-là.
5. Se méfier d'une variable trop forte : elle peut être une conséquence des ventes.
:::

:::exemple titre="La météo, trois semaines avant"
Avec la vraie température, un modèle se trompe de 6 pièces. Avec la température annoncée trois semaines avant, de 14. Sans température, de 12. Que garder ?

--- solution ---

On commande trois semaines avant : on n'aura que l'annonce. Il faut comparer 14 et 12, et retirer la température. Elle pourra resservir pour une décision de la veille, comme répartir le stock entre deux magasins.
:::

:::attention
Le prix prévu, le calendrier et les promotions décidées d'avance sont des informations sûres. Le nombre de clients, la météo réelle ou les ventes d'un produit voisin la même semaine ne le sont pas.
:::

:::point id=P4 type=nombre unite="jours" reponse="9"
Un fournisseur livre en 20 jours. Il faut 3 jours pour décider. Une information arrive 14 jours avant la vente. Combien de jours trop tard arrive-t-elle ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le bon client"
Un vieux monsieur venait chaque jeudi acheter un seul yaourt. Ma tante tenait la caisse. Un jour, elle lui a fait remarquer que le lot de huit était en promotion. Il a dit : « Je sais, madame. » Pourquoi n'en prenait-il qu'un ?

--- solution ---

Pour revenir. Elle l'a compris toute seule, le soir, en comptant la caisse. Le jeudi suivant, elle a mis une chaise à côté du tapis roulant. « C'est pour la promotion », a-t-elle dit. Il s'est assis. Il a pris l'habitude d'acheter son yaourt en une heure.
:::

## Récapitulatif {#S7}

:::resume
Mesure une promotion par rapport à sa base, celle d'un magasin témoin si tu peux. Retire le creux et les ventes prises aux autres articles, et compare des marges. Multiplie les effets en première idée. Pour chaque variable, demande si tu la connaîtras le jour de la commande. Trop beau, le test cache souvent une fuite.
:::

:::references
- [bell-promotions-1999] couvre : la part du changement de marque dans la réaction à une promotion.
- [van-heerde-2003] couvre : la même question, comptée en unités vendues.
- [hyndman-prevision] couvre : les variables explicatives dans une prévision.
:::
