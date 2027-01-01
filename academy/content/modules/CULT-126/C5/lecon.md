## À l'heure, et décoiffés {#S1}

:::presentation
Ce chapitre protège une seule heure. Il montre ce que coûte une coupure, et pourquoi la montre ne le dit pas. Il corrige un nombre célèbre, les « 23 minutes ». Il regarde ce que les études trouvent quand on range les téléphones. Enfin, il prépare l'heure avant de la commencer, en trois minutes.
:::

:::objectifs
- Calculer le coût complet des coupures.
- Dire ce que mesurent, et ne mesurent pas, les 23 minutes.
- Décider où mettre son téléphone, avec de bonnes raisons.
- Préparer une heure avec une question et une feuille à part.
:::

## Ce que coûte une coupure {#S2}

:::definition id=def-coupure titre="Le coût d'une coupure"
**La durée de la coupure, plus le temps pour reprendre.** La seconde partie est souvent oubliée, parce que l'autre personne est déjà repartie.
:::

:::propriete id=prop-regrouper titre="Ce que l'on gagne à regrouper"
Avec $m$ coupures de durée $s$, et un temps de reprise $c$, les traiter **en une seule fois** fait gagner $(m - 1) \times c$.
:::

:::demonstration de=prop-regrouper
Séparées, les coupures coûtent $m \times (s + c) = m \times s + m \times c$. Regroupées, elles durent toujours $m \times s$ au total, mais on ne reprend qu'une fois : $m \times s + c$. La différence est $m \times c - c = (m - 1) \times c$. Les messages eux-mêmes prennent autant de temps. C'est le retour que l'on économise.
:::

:::python
```python
m = 4
s = 2
c = 3
print(m * (s + c))
print(m * s + c)
```
```sortie
20
11
```
:::

:::exemple titre="Plus vite, et plus tendus"
Une étude de 2008 compare des personnes interrompues et des personnes tranquilles, sur le même travail. Les personnes interrompues finissent plus vite, avec une qualité semblable. Faut-il donc laisser toutes les portes ouvertes ?

--- solution ---

Elles disent aussi plus de stress, plus de frustration et plus d'effort. Elles ont compensé en accélérant. Cela peut marcher pour une tâche courte. Personne n'a mesuré là ce que cela donne après un mois. Retiens la forme du résultat : le prix peut se trouver à un endroit que l'on n'avait pas pensé à mesurer.
:::

:::attention
Certaines coupures valent leur prix. Un enfant qui pleure n'est pas un problème d'organisation.
:::

:::point id=P1 type=nombre unite="min" reponse="35"
On te coupe 5 fois. Chaque coupure dure 3 minutes, et il t'en faut 4 pour reprendre. Combien de minutes perdues, en tout ?
:::

## Vingt-trois minutes, vraiment ? {#S3}

:::definition id=def-reprise titre="La reprise"
Le moment où l'on **retrouve où l'on en était, et ce que l'on allait faire**. Une ligne écrite avant de s'arrêter la rend plus courte. C'est un conseil de ce cours : essaie-le une semaine, et mesure.
:::

:::exemple titre="D'où vient le nombre ?"
Des chercheurs ont suivi des employés au bureau. Un travail interrompu et repris le même jour l'était après 23 minutes et 15 secondes, en moyenne. On lit souvent : « il faut 23 minutes pour se reconcentrer ». Où est l'erreur ?

--- solution ---

Dans ce qui se passe entre les deux. Les employés ne fixaient pas leur page en attendant que l'attention revienne. Ils faisaient autre chose. Le nombre mesure un détour, et non un démarrage. Dans la même observation, on changeait d'activité toutes les 10 minutes et demie, et 81,9 % des travaux interrompus étaient repris le jour même.
:::

:::attention
Quand un nombre est très précis, on a envie de le croire. Demande trois choses : qui a été observé, entre quel début et quelle fin, et où.
:::

:::point id=P2 type=nombre unite="fois" reponse="30"
Un employé fictif change d'activité toutes les 12 minutes. Combien de changements en 6 heures ?
:::

## Où est le téléphone ? {#S4}

:::definition id=def-loin titre="Mettre loin"
Rendre un geste **plus long** que l'envie. On ne s'interdit rien. On ajoute des pas, et pendant ces pas, on peut changer d'avis.
:::

:::exemple titre="Deux résultats qui ont l'air de se contredire"
En Inde, un essai tiré au sort avec près de 17 000 étudiants trouve que ranger les téléphones pendant les cours fait monter un peu les notes. Mais quand on réunit 56 résultats sur un téléphone simplement posé à côté, une seule capacité sur six est touchée. Comment tenir les deux ?

--- solution ---

Les deux études ne mesurent pas la même chose. Dans la seconde, le téléphone est là, et on n'y touche pas. Dans la première, on ne peut plus le prendre. Notre lecture : ranger aide surtout parce qu'on ne le prend pas. L'effet en Inde est petit, 0,086 écart-type, plus fort chez les élèves les plus faibles, et l'étude n'a pas vu d'effet sur le bien-être.
:::

:::attention
Petit effet ne veut pas dire inutile. Une boîte ne coûte presque rien. Mais si quelqu'un te promet que ta vie va changer, c'est lui qui a quelque chose à vendre.
:::

:::point id=P3 type=nombre unite="min" reponse="15"
Téléphone à côté : 14 regards dans l'heure. Dans une autre pièce : 4. Chaque regard coûte 1,5 minute. Combien de minutes gagnées ?
:::

## Préparer l'heure {#S5}

:::definition id=def-heure titre="Une heure préparée"
Une heure dont on connaît **la première question** avant de s'asseoir, avec ce qu'il faut **à portée de main**, et le reste **hors de portée**.
:::

:::methode titre="Trois minutes avant de commencer"
1. Écris une seule question en haut de la feuille.
2. Pose l'eau et les outils.
3. Mets le téléphone dans une autre pièce.
4. Prends une feuille à part, pour les idées qui passent.
5. Décide de l'heure de la pause, puis assieds-toi.
:::

:::exemple titre="Une heure, avec des traits"
Un élève fictif fait un trait chaque fois qu'il quitte sa feuille. En une heure, il en compte 8 : 6 venaient de lui, 2 de quelqu'un d'autre. Que doit-il changer en premier ?

--- solution ---

$6 \div 8 = 75$ % des coupures viennent de lui. Il allait demander à sa famille de faire moins de bruit. Il commence par ses propres gestes : le téléphone dans l'entrée, et une feuille pour le dentiste. Deux jours plus tard, il compte à nouveau. C'est la seule façon de savoir si cela a marché chez lui.
:::

:::attention
Ranger son bureau pendant une heure, ce n'est pas préparer l'heure. C'est la dépenser. Trois minutes, pas plus.
:::

:::point id=P4 type=nombre unite="%" reponse="84"
Une séance dure 50 minutes. Tu en perds 8. Quelle part de la séance reste utile, en pour cent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="L'heure de chacun"
Nous étions cinq enfants, et ma mère travaillait. Une fois par mois, chacun avait son heure avec elle. Seul. Elle fermait la porte de la cuisine, et elle accrochait un carton à la poignée : « Occupée. Très. » Les autres pouvaient crier, se battre, ou mettre le feu. Elle n'ouvrait pas. J'attendais la mienne pendant trois semaines. Que faisions-nous, pendant cette heure ?

--- solution ---

Presque rien. Une fois, nous avons coupé des haricots. Une fois, j'ai pleuré, et elle n'a pas demandé pourquoi avant la fin. Une fois, nous avons regardé la pluie, et elle a dit que c'était la meilleure de l'année. J'ai cru longtemps que j'étais son préféré. Nous l'avons tous cru, tous les cinq. Nous l'avons découvert à un mariage, et nous avons ri jusqu'aux larmes. Elle a quatre-vingts ans. Nous nous sommes partagé les semaines. Le mercredi, c'est moi. J'apporte des haricots. Avant de s'asseoir, elle va chercher quelque chose dans le tiroir, et elle l'accroche à la porte.
:::

## Récapitulatif {#S7}

:::resume
Une coupure coûte sa durée et le temps de reprendre. Regroupe-les. Les « 23 minutes » mesurent un détour, pas un cerveau qui redémarre. Mets le téléphone assez loin pour avoir le temps de changer d'avis. Avant de t'asseoir, écris une question, pose de l'eau, et garde une feuille pour les idées qui passent.
:::

:::references
- [mark-2008-interruptions] couvre : les personnes interrompues, plus rapides et plus tendues.
- [gallup-mark-2006] couvre : les 23 minutes 15 secondes et le travail au bureau.
- [telephones-odisha] couvre : l'essai des téléphones rangés en Inde.
- [parry-2024] couvre : le téléphone posé à côté, 56 résultats réunis.
:::
