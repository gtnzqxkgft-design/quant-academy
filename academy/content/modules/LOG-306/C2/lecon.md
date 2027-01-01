## Vous étiez absent {#S1}

:::presentation
Une livraison manquée coûte un arrêt, et ne livre rien. Ce chapitre calcule son prix, trie ses causes, compare le domicile au point relais, et compte aussi le chemin que fait le client. Les données sont fictives, sauf celles des études britanniques citées.
:::

:::objectifs
- Calculer le coût moyen d'un colis quand certains passages échouent.
- Trier les échecs par cause, et choisir par où commencer.
- Comparer le coût du domicile et celui du point relais.
- Compter les kilomètres et le temps des clients.
:::

## Ce que coûte un échec {#S2}

:::definition id=def-echec titre="La livraison manquée"
Un **échec** est un passage où le colis n'est pas remis. Il coûte un second passage, le retour au dépôt, le stockage, les réponses au client, et parfois la perte de ce client.
:::

:::propriete id=prop-passages titre="Le nombre moyen de passages"
Si chaque passage échoue avec la probabilité $p$, et si l'on repasse jusqu'à réussir, il faut en moyenne $\frac{1}{1 - p}$ passages par colis.
:::

:::demonstration de=prop-passages
Tous les colis ont un premier passage. Une part $p$ en demande un deuxième, une part $p^2$ un troisième, et ainsi de suite. Le nombre moyen de passages est donc $S = 1 + p + p^2 + \ldots$ Multiplie par $p$ : $pS = p + p^2 + \ldots = S - 1$. Donc $S - pS = 1$, et $S = \frac{1}{1 - p}$.
:::

:::python
```python
def passages(p, k):
    return sum(p**i for i in range(k))

print('echec', 'deux', 'cinq', 'sans fin')
for p in (0.1, 0.25, 0.5, 0.8):
    print(p, round(passages(p, 2), 2),
          round(passages(p, 5), 2),
          round(1/(1 - p), 2))
```
```sortie
echec deux cinq sans fin
0.1 1.1 1.11 1.11
0.25 1.25 1.33 1.33
0.5 1.5 1.94 2.0
0.8 1.8 3.36 5.0
```
:::

:::exemple titre="Le tableau a deux moitiés"
Dans ce programme, `passages(p, 2)` s'arrête au deuxième passage. Quand peut-on se contenter du calcul simple, $1 + p$ ?

--- solution ---

Quand les échecs sont rares : à 10 %, les trois colonnes disent presque la même chose. À 80 %, le calcul simple donne 1,8 passage, et la réalité 5. Plus les échecs sont fréquents, plus il faut compter les suivants.
:::

:::attention
Ces calculs supposent que chaque passage a les mêmes chances. Si la cause est un interphone en panne, le second passage échouera comme le premier. Avant de repasser, change quelque chose.
:::

:::point id=P1 type=nombre unite="€" reponse="5"
Un passage coûte 4 €. 25 % des colis échouent une fois, puis réussissent au second passage. Combien coûte un colis, en moyenne ?
:::

## Pourquoi cela rate {#S3}

:::definition id=def-cause titre="Trois familles de causes"
**Personne** : le client n'est pas là. **Accès** : il est peut-être là, mais on ne peut pas entrer ou sonner. **Adresse** : on ne trouve pas le lieu. Chaque famille a son remède.
:::

:::methode titre="Réduire les échecs"
1. Noter la vraie raison de chaque échec, avec un écran simple.
2. Compter chaque cause, et son prix.
3. Comparer ce que coûterait chaque remède.
4. Essayer le meilleur rapport entre l'effet et l'effort, puis mesurer.
:::

:::exemple titre="Une case de plus"
Sur 400 échecs à 5 €, 140 viennent d'un code manquant. Demander le code dans le formulaire évite quatre de ces échecs sur cinq. Que gagne-t-on par mois ?

--- solution ---

$140 \times 0{,}8 = 112$ échecs évités, soit $112 \times 5 = 560$ € par mois. Les 180 absents coûtent plus cher, mais leur remède demande un autre horaire ou un autre lieu.
:::

:::attention
En Grande-Bretagne, des chercheurs ont relevé de 12 à 60 % de premières livraisons manquées quand rien n'avait été convenu avec le client. Un taux lu ailleurs ne remplace pas le tien.
:::

:::point id=P2 type=nombre unite="échecs" reponse="120"
On livre 2 000 colis par mois. Le taux d'échec passe de 15 % à 9 %. Combien d'échecs évite-t-on par mois ?
:::

## Chez soi, ou au relais {#S4}

:::definition id=def-relais titre="Le point relais"
C'est un lieu où l'on dépose les colis de plusieurs clients en un seul arrêt : un commerce, un bureau de poste, des casiers. Le client vient chercher le sien quand il veut.
:::

:::methode titre="Comparer domicile et relais"
1. Domicile : coût d'un passage, multiplié par le nombre moyen de passages.
2. Relais : coût de l'arrêt partagé entre ses colis, plus la part du commerçant.
3. Ajouter ce que le client paie, en temps et en trajet.
4. Regarder qui ne peut pas utiliser chaque solution.
:::

:::exemple titre="Où est passé l'écart ?"
Domicile : 4,80 €. Relais : un arrêt de 6 € pour 30 colis, et 0,60 € au commerçant. Quel est l'écart, et d'où vient-il ?

--- solution ---

$\frac{6}{30} + 0{,}60 = 0{,}80$ €, soit 4 € d'écart. Il vient de trois choses : un seul arrêt au lieu de trente, presque aucun échec, et un dernier trajet fait par le client, sans salaire.
:::

:::attention
Dans une étude du Sud de l'Angleterre, un réseau de relais devenait vraiment utile au-dessus de 20 % de premières livraisons manquées. Ce seuil dépend de la région et des relais. Il ne se recopie pas.
:::

:::point id=P3 type=nombre unite="€" reponse="0.75"
Un arrêt au relais coûte 10 € pour 40 colis. Le commerçant reçoit 0,50 € par colis. Combien coûte un colis ?
:::

## Le chemin du client {#S5}

:::definition id=def-expres titre="Le trajet fait exprès"
C'est un trajet que l'on n'aurait pas fait sans le colis. Seuls ces trajets ajoutent des kilomètres. Un client qui passe devant le relais en rentrant n'en ajoute presque pas.
:::

:::exemple titre="Combien de voitures, au plus ?"
40 clients viennent au relais. À domicile, la camionnette ferait 15 km. Un trajet exprès en voiture fait 4 km. À partir de combien de voitures le relais fait-il plus de kilomètres ?

--- solution ---

$15 \div 4 = 3{,}75$. Avec trois voitures, 12 km : le relais gagne. Avec quatre, 16 km : il perd. Quatre clients sur quarante suffisent à changer la réponse.
:::

:::attention
La même étude a montré que les kilomètres économisés par les relais étaient surtout ceux des clients, qui allaient avant au dépôt du transporteur. Le transporteur, lui, économisait surtout du travail. Le résultat dépend donc de ce que l'on faisait avant.
:::

:::point id=P4 type=nombre unite="km" reponse="30"
50 clients viennent à un relais. 20 % prennent leur voiture exprès, pour 3 km aller-retour. Combien de kilomètres font-ils en tout ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La confiture du numéro 17"
Ma mère m'envoyait un colis par mois. Trois mois sans rien. Je n'osais pas lui dire, et elle n'osait pas demander si c'était bon. Elle écrivait « 17 ». J'habitais au 11. Ses 1 ressemblaient à des 7. Où étaient les colis ?

--- solution ---

Chez le monsieur du 17. Il avait gardé les trois, empilés dans l'entrée, sans les ouvrir. Il avait mis un mot sur sa porte : « Je cherche quelqu'un qui a une maman. » Je suis monté avec un pot d'abricots. Il en mange toujours. Ma mère met maintenant deux pots, et elle écrit les deux numéros.
:::

## Récapitulatif {#S7}

:::resume
Un échec coûte un passage de plus, et tout ce qui l'entoure. Si chaque passage échoue avec la probabilité p, il en faut 1 divisé par 1 moins p. Trier les causes montre le remède. Le point relais remplace trente arrêts par un seul, mais le client fait le dernier trajet : compte-le aussi.
:::

:::references
- [song-points-relais-2009] couvre : le taux de premières livraisons manquées, le seuil d'utilité des relais, et qui économise des kilomètres.
- [edwards-echecs-2010] couvre : l'effet des seconds passages sur les émissions.
:::
