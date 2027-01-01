## Quatre peintres dans l'escalier {#S1}

:::presentation
Dans une enchère inversée, les vendeurs baissent leur prix et le moins cher gagne. C'est rapide, et cela fait parfois économiser beaucoup. C'est aussi une machine à choisir celui qui s'est trompé. Ce chapitre montre comment une enchère fonctionne, pourquoi son vainqueur est souvent à plaindre, et quand il vaut mieux s'en passer.
:::

:::objectifs
- Prévoir à peu près où s'arrête une enchère inversée.
- Comprendre la malédiction du vainqueur, et la simuler.
- Reconnaître une offre intenable et chiffrer son risque.
- Choisir les achats qui se prêtent à une enchère.
:::

## L'enchère à l'envers {#S2}

:::definition id=def-inversee titre="Enchère inversée"
Un acheteur, plusieurs vendeurs. Dans une enchère **ouverte**, chacun voit les prix baisser et peut répondre. Dans une enchère **fermée**, chacun envoie une seule offre. Le moins cher gagne, ou celui qui a le meilleur score si la règle le dit.
:::

:::propriete id=prop-deuxieme titre="Le prix du deuxième"
Si chaque vendeur connaît son coût et abandonne quand le prix l'atteint, une enchère ouverte s'arrête près du **deuxième coût le plus bas**.
:::

:::demonstration de=prop-deuxieme
Tant que le prix dépasse le deuxième coût, au moins deux vendeurs peuvent encore baisser : l'enchère continue. Dès qu'il l'atteint, le deuxième abandonne. Le dernier vendeur est seul, et n'a plus aucune raison de baisser. Le prix s'arrête donc à peu près là, à un pas d'enchère près.
:::

:::exemple titre="Quatre vendeurs"
Leurs coûts sont 18, 20, 23 et 27 €. Où s'arrête l'enchère, et que gagne le vainqueur ?

--- solution ---

Elle s'arrête vers 20 €. Le vainqueur fabrique à 18 €, et gagne 2 €. Si le vendeur à 20 € n'était pas venu, elle se serait arrêtée vers 23 €.
:::

:::attention
Inventer un faux concurrent pour faire baisser le prix est une tromperie. Les vendeurs finissent par l'apprendre, et les bons ne reviennent pas.
:::

:::point id=P1 type=nombre unite="€" reponse="3"
Les coûts de quatre vendeurs sont 41, 44, 47 et 52 €. L'enchère est ouverte. Combien le vainqueur gagne-t-il par pièce, à peu près ?
:::

## La malédiction du vainqueur {#S3}

:::definition id=def-malediction titre="La malédiction du vainqueur"
Quand plusieurs personnes estiment le même coût avec une petite erreur, celle qui gagne est souvent celle qui s'est trompée **le plus** dans le sens qui fait gagner. Les estimations sont justes en moyenne ; celle du vainqueur ne l'est pas.
:::

:::python
```python
import random
random.seed(2)
vrai, erreur, marge, T = 100, 15, 5, 4000
print('vendeurs gain pertes')
for n in (1, 2, 3, 5, 10):
    gains = []
    for _ in range(T):
        est = [vrai + random.uniform(-erreur, erreur)
               for _ in range(n)]
        gains.append(min(est) + marge - vrai)
    pertes = sum(g < 0 for g in gains) / T
    print(n, round(sum(gains)/T, 1),
          f'{pertes:.0%}')
```
```sortie
vendeurs gain pertes
1 5.1 33%
2 -0.1 56%
3 -2.6 71%
5 -5.0 86%
10 -7.2 98%
```
:::

:::exemple titre="Lire le tableau"
Chaque vendeur ajoute 5 € à une estimation honnête. Que se passe-t-il quand ils sont dix ?

--- solution ---

Le vainqueur perd en moyenne 7,20 € par pièce, et il perd de l'argent 98 fois sur 100. Tout seul, il en aurait gagné 5. Ses calculs n'ont pas changé : seul le nombre de concurrents a changé.
:::

:::attention
L'idée vient de trois ingénieurs du pétrole, en 1971. Sur le terrain, elle est difficile à prouver, parce que l'on connaît rarement le vrai coût. Au laboratoire, des joueurs débutants y tombent souvent.
:::

:::point id=P2 type=nombre unite="€" reponse="3"
Le vrai coût est de 100 €. Quatre vendeurs l'estiment à 92, 97, 104 et 107 €, et ajoutent chacun 5 €. Combien le vainqueur perd-il par pièce ?
:::

## L'offre intenable {#S4}

:::definition id=def-intenable titre="Offre intenable"
C'est une offre dont le prix ne couvre pas les coûts du vendeur. Un prix bas n'est pas forcément intenable : une meilleure machine ou un trajet plus court l'expliquent parfois. La différence, c'est que le vendeur sait le montrer.
:::

:::methode titre="Examiner une offre très basse"
1. Calculer soi-même un coût minimum : matière, travail, machine, transport.
2. Comparer avec l'offre, puis avec les autres offres.
3. Demander au vendeur d'expliquer l'écart, ligne par ligne.
4. S'il ne sait pas, ajouter au prix le coût moyen d'un abandon.
:::

:::exemple titre="Le bon marché qui coûte cher"
Une offre à 60 000 €, avec 25 % de chances d'abandon. Remplacer le vendeur en urgence coûterait 40 000 € de plus. Une offre sérieuse est à 72 000 €. Laquelle choisir ?

--- solution ---

L'offre basse revient en moyenne à $60\,000 + 0{,}25 \times 40\,000 = 70\,000$ €. Elle reste un peu moins chère, à condition de ne pas se tromper sur les 25 %. À 30 %, les deux sont à égalité.
:::

:::attention
Une pénalité de retard ne protège pas contre un vendeur ruiné : une entreprise fermée ne paie rien.
:::

:::point id=P3 type=nombre unite="€" reponse="92000"
Une offre est à 80 000 €. Le vendeur a 30 % de chances d'abandonner, ce qui coûterait 40 000 € de plus. Que coûte cette offre en moyenne ?
:::

## Quand faire une enchère {#S5}

:::definition id=def-quand titre="Un achat fait pour l'enchère"
Une enchère convient quand la pièce se décrit complètement, que plusieurs vendeurs savent la faire, et que l'on peut changer de fournisseur sans dommage. Ce sont souvent les achats de la case **levier**. Elle convient mal aux pièces à inventer et aux fournisseurs uniques.
:::

:::exemple titre="Un prix sur les semaines"
A demande 50 € et livre en 6 semaines. B demande 54 € et livre en 2 semaines. Une semaine d'attente coûte 1,50 € par pièce. Qui gagne ?

--- solution ---

A revient à $50 + 9 = 59$ €, B à $54 + 3 = 57$ €. B gagne. Annoncé avant l'enchère, ce calcul pousse aussi A à livrer plus vite.
:::

:::attention
Une étude de 2007 sur des enchères en ligne montre que plus le prix tombe pendant l'enchère, plus la relation avec les fournisseurs se dégrade. Ce coût n'apparaît pas dans le calcul des économies.
:::

:::point id=P4 type=nombre unite="€" reponse="59"
Une pièce coûte 50 € et arrive en 6 semaines. Chaque semaine d'attente coûte 1,50 € par pièce. Quel est son prix, attente comprise ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Dix minutes, pas plus"
Ma grand-mère cherche quelqu'un pour l'accompagner à un enterrement. Personne n'est très libre. Mon oncle dit : « Une heure. » Ma cousine : « Une demi-heure, avant le travail. » Moi, j'ai dit dix minutes, pour faire sourire. Elle a répondu : « Toi, alors. » Combien de temps suis-je resté ?

--- solution ---

Jusqu'au soir. Après la cérémonie, elle a voulu voir la mer, qui n'était pas du tout à côté. Elle a enlevé ses chaussures. Elle m'a dit que le monsieur, elle avait failli l'épouser, en 1961. Puis elle a dit : « Tes dix minutes sont passées, non ? » J'ai regardé ma montre. J'ai répondu qu'elle était arrêtée.
:::

## Récapitulatif {#S7}

:::resume
Dans une enchère inversée, le prix s'arrête près du deuxième coût. Le vainqueur est souvent celui qui s'est le plus trompé, et sa perte finit chez l'acheteur. Refais le calcul des offres très basses, ajoute le risque au prix, annonce la règle avant, et garde l'enchère pour les achats faciles à décrire.
:::

:::references
- [capen-1971] couvre : la malédiction du vainqueur, observée sur des enchères de pétrole.
- [jap-2007] couvre : l'effet des fortes baisses de prix sur la relation avec les fournisseurs.
- [sloan-encheres-piege] couvre : la comparaison entre enchères ouvertes et fermées.
:::
