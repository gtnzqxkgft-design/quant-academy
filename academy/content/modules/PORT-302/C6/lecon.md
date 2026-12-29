## Juge et partie {#S1}

:::presentation
Mesurer un risque ne protège personne si nul n'a le droit de dire « stop ». Ce chapitre organise ce droit : des limites claires, une marche à suivre quand on les dépasse, des rôles séparés et un rapport qui permet de décider. C'est aussi ce que demandent les investisseurs avant de confier leur argent.
:::

:::objectifs
- Écrire un petit jeu de limites utiles.
- Traiter un dépassement, étape par étape.
- Séparer celui qui prend le risque, celui qui le mesure et celui qui fixe la règle.
- Rédiger un rapport d'une page.
:::

Les fonds et les montants sont inventés. Ce chapitre explique une organisation, il ne remplace pas un avis juridique.

## Fixer des limites {#S2}

:::definition id=def-limite titre="Limite de risque"
Un nombre à ne pas dépasser, avec sa base de calcul et le moment de la mesure. Une bonne limite est respectée la plupart du temps, et gêne quelquefois. Son **utilisation** est la mesure du jour divisée par la limite.
:::

| Limite | Danger visé | Exemple |
|---|---|---|
| Concentration | une seule entreprise | 8 % du fonds par ligne |
| Levier | trop d'emprunt | 3 fois le capital |
| VaR | trop de risque au quotidien | 50 k€ par jour |
| Stress test | une crise | 20 % du capital |
| Perte | l'acharnement | 10 % sous le plus haut |

Les nombres du tableau sont des exemples : chaque fonds choisit les siens.

:::attention
Trois limites de VaR regardent le même danger. Mieux vaut trois limites différentes.
:::

:::point id=P1 type=nombre reponse="50" unite="k€"
Une ligne ne peut pas dépasser 10 % d'un fonds de 500 k€. Quel est son montant maximal, en k€ ?
:::

## Traiter un dépassement {#S3}

:::definition id=def-procedure titre="Procédure de dépassement"
1. Vérifier les données et le calcul.
2. Prévenir le gérant et le responsable des risques.
3. Décider : réduire, ou demander une dérogation.
4. Revenir sous la limite dans le délai prévu.
5. Noter la cause et la suite donnée.

Le dépassement est **actif** si le gérant a passé un ordre, **passif** si le marché a bougé.
:::

Une **dérogation** est écrite, motivée, et elle a une date de fin.

:::exemple titre="Une ligne qui a doublé"
Un fonds de 900 k€ contient une ligne de 100 k€. Elle double, le reste ne bouge pas. La limite est de 15 %. Que constates-tu ?

--- solution ---

La ligne vaut 200 k€ et le fonds 1 000 k€ : elle pèse 20 %. Le dépassement est passif. Il se signale, et on fixe un délai pour revenir à 15 %.
:::

:::point id=P2 type=nombre reponse="20" unite="%"
La VaR vaut 108 k€, pour une limite de 90 k€. Quel est le dépassement, en % de la limite ?
:::

## Séparer les rôles {#S4}

:::definition id=def-separation titre="Trois rôles"
- Le **gérant** choisit les positions.
- La **gestion des risques** mesure, avec ses propres données, et donne l'alerte. Elle ne dépend pas du gérant.
- Le **comité des risques** réunit la direction. Il fixe les limites et décide de les changer.

Dans un petit fonds, une personne peut tenir plusieurs rôles, mais pas ceux de gérant et de contrôleur à la fois.
:::

:::finance sans_donnees="Principe d'organisation décrit sans donnée chiffrée ; les conditions exactes se lisent dans le texte officiel."
En France, l'Autorité des marchés financiers publie une instruction sur ce sujet. Le principe est une fonction de gestion des risques indépendante des équipes qui gèrent, avec des adaptations possibles selon la taille et l'activité. Les règles évoluent : on vérifie la version en vigueur avant de créer un fonds.
:::

:::point id=P3 type=nombre reponse="1"
Parmi ces trois acteurs, combien peuvent relever une limite : le gérant, la gestion des risques, le comité des risques ?
:::

## Rendre compte {#S5}

Un rapport de risque tient d'abord sur une page :

1. ce qui demande une décision ;
2. chaque limite, son utilisation et sa couleur ;
3. ce qui a changé, et pourquoi ;
4. le pire scénario testé.

:::attention
Une VaR qui baisse sans que les positions changent traduit un marché plus calme, pas un fonds plus prudent.
:::

:::point id=P4 type=nombre reponse="70" unite="%"
La VaR vaut 63 k€, pour une limite de 90 k€. Quelle part de la limite est utilisée, en % ?
:::

## Comme un quant {#S6}

:::methode titre="Écrire le règlement des risques d'un petit fonds"
1. Liste les façons de tout perdre.
2. Choisis une limite par danger, avec un nombre.
3. Écris la procédure de dépassement.
4. Nomme les personnes, et leur remplaçant.
5. Fais vérifier les prix par une source extérieure.
6. Relis le tout chaque année, et après chaque crise.
:::

**Ton tour.** Tu crées ton propre fonds avec 500 k€. Écris ses trois premières limites, et le nom de celui qui pourra te dire non.

## Récapitulatif {#S7}

:::resume
- Une limite : un nombre, une base, un moment.
- Actif ou passif, un dépassement se signale.
- Prendre, mesurer, décider : trois rôles.
- Des prix que le gérant ne contrôle pas.
- Un rapport commence par la décision à prendre.
:::

:::references
- [amf-doc-2012-01] couvre : l'organisation de la gestion des risques dans une société de gestion ; texte officiel, version à vérifier.
- [amf-creer-sgp] couvre : la création d'une société de gestion en France.
:::
