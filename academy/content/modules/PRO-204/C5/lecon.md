## Tirer le cordon {#S1}

:::presentation
On a beaucoup copié Toyota, souvent sans effet. Ce chapitre prend trois idées de son système de production et les sépare de leur décor : produire au rythme du client, s'arrêter pour ne pas transmettre un défaut, améliorer avec ceux qui font le travail. Il finit par la question la plus utile : comment savoir si l'on copie une idée, ou seulement sa photo. Les ateliers et les montants sont des exemples fictifs.
:::

:::objectifs
- Calculer le rythme demandé par le client.
- Comparer le prix d'un arrêt et celui du silence.
- Chiffrer une petite amélioration sur une année.
- Reconnaître une copie de forme, et mesurer un effet face à un témoin.
:::

## Produire ce qui est demandé {#S2}

:::definition id=def-rythme titre="Rythme demandé"
Le temps de travail d'une journée, divisé par le nombre de pièces demandées ce jour-là. En anglais et en allemand, les usines disent *takt*.
:::

:::propriete id=prop-attente titre="Temps passé dans l'atelier"
Dans un atelier régulier, une pièce y reste en moyenne

$$\text{durée} = \frac{\text{pièces en attente}}{\text{pièces livrées par jour}}$$

Diviser par deux les pièces en attente divise par deux cette durée, si l'atelier livre autant.
:::

:::attention
Le juste-à-temps ne commence pas par vider le stock. Un stock protège souvent d'un problème : panne, retard, défaut. On règle le problème, puis on baisse le stock, un peu à la fois.
:::

:::point id=P1 type=nombre reponse="3" unite="minutes"
Un atelier travaille 450 minutes par jour. On lui demande 150 pièces. Une pièce toutes les combien de minutes ?
:::

## S'arrêter tout de suite {#S3}

:::definition id=def-arret titre="S'arrêter au défaut"
Une machine, ou une personne, arrête le travail dès qu'elle voit un défaut. La pièce suivante n'aura pas le même, et la cause est encore visible. Toyota nomme cette idée *jidoka*.
:::

:::methode titre="Comparer l'arrêt et le silence"
1. Prix de l'arrêt : minutes d'arrêt, fois prix de la minute.
2. Prix du silence : pièces fausses jusqu'à ce qu'on le voie, fois prix d'une pièce fausse.
3. Compte aussi ce que coûte un défaut qui arrive chez le client.
:::

:::attention
Moins d'arrêts n'est pas toujours une bonne nouvelle. Si les défauts, eux, ne baissent pas, c'est que l'on n'ose plus s'arrêter.
:::

:::point id=P2 type=nombre reponse="100" unite="€"
Un arrêt de 4 minutes coûte 50 € la minute. Il évite 5 défauts, à 60 € l'un. Combien fait-il gagner ?
:::

## Ceux qui font {#S4}

:::definition id=def-standard titre="Standard de travail"
La meilleure façon connue aujourd'hui de faire un travail, écrite par ceux qui le font. On la change dès qu'un essai montre mieux.
:::

:::methode titre="Une idée, du début à la fin"
1. L'essayer dans la semaine, à un seul endroit.
2. Mesurer avant et après.
3. Si elle marche, l'écrire dans le standard.
4. Dire à son auteur ce qu'elle a donné, même si elle n'a rien donné.
:::

:::point id=P3 type=nombre reponse="60" unite="minutes"
Une idée fait gagner 6 secondes par pièce. On fait 600 pièces par jour. Combien de minutes gagnées par jour ?
:::

## Copier la forme, ou l'idée {#S5}

:::definition id=def-temoin titre="Effet face à un témoin"
L'effet d'une méthode est la baisse là où on l'applique, moins la baisse là où on ne l'applique pas, sur la même période et dans un endroit semblable.
:::

:::exemple titre="Une méthode qui a voyagé"
Ces idées sont parties de l'automobile vers les bureaux, les entrepôts et les hôpitaux. Ont-elles un effet sur la santé des patients ?

--- solution ---

Une revue de 22 études n'a pas trouvé d'effet démontré sur la santé des patients ni sur leur satisfaction. Elle voit des effets possibles, mais irréguliers, sur le déroulement des soins. Cela ne prouve pas que la méthode ne sert à rien. Cela dit qu'il faut mesurer chez soi.
:::

:::attention
Un tableau, une couleur, un mot japonais ne règlent aucun problème. Commence par ton problème : le délai, les défauts, la fatigue. Puis choisis l'idée qui lui répond.
:::

:::point id=P4 type=nombre reponse="10" unite="%"
Une équipe donne 30 idées dans l'année. 12 sont essayées, 3 sont gardées. Quelle part des idées est gardée ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Que feriez-vous de vos cent premiers jours dans notre usine ? »"
On montre qu'on part du problème, et des gens.

--- solution ---

« La première semaine, je regarde le travail se faire, à plusieurs postes, et je demande ce qui gêne. Je relève trois chiffres : le délai, les défauts, les pièces qui attendent. Le premier mois, je choisis un seul problème, avec l'équipe, et on essaie une seule idée à un seul endroit, avec un endroit semblable pour comparer. Au bout de cent jours, je veux un résultat mesuré, petit, et une équipe qui a envie de recommencer. Je n'achète aucun tableau avant. »
:::

## Récapitulatif {#S7}

:::resume
- Le rythme demandé est le temps du jour, divisé par les pièces demandées.
- Les pièces qui attendent allongent le délai et cachent les problèmes.
- S'arrêter au premier défaut coûte moins cher que se taire deux heures.
- Le standard est écrit par ceux qui font, et changé dès qu'on trouve mieux.
- On mesure un effet face à un témoin.
:::

:::references
- [toyota-systeme-production] couvre : le système de production, présenté par l'entreprise elle-même. En anglais.
- [revue-lean-sante] couvre : ce que 22 études disent de ces méthodes dans les soins. En anglais.
- [mit-16-660j] couvre : l'amélioration d'un système de production ou de service. En anglais.
:::
