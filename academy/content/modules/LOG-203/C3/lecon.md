## Derrière le mur {#S1}

:::presentation
Un travail coûte rarement ce que l'on avait prévu. Le contrat dit qui paie la différence. Ce chapitre compare quatre façons de l'écrire : prix fixe, coûts remboursés, plafond, partage. Tu verras ce que chacune donne envie de faire, puis tu choisiras selon ce que l'on sait décrire. Les chantiers sont des exemples fictifs. Les montants de la NASA viennent de documents publics. Rien ici n'est un conseil juridique : un vrai contrat se relit avec un juriste.
:::

:::objectifs
- Dire qui paie un dépassement, selon le contrat.
- Calculer ce que chacun gagne ou perd.
- Repérer une récompense qui se détourne.
- Choisir un contrat selon ce que l'on sait décrire.
:::

## Qui paie la surprise ? {#S2}

:::definition id=def-fixe titre="Prix fixe"
L'acheteur paie **le prix convenu**, quel que soit le coût. La surprise est pour le fournisseur, qui garde aussi l'économie s'il y en a une. Le prix ne couvre que **ce qui est décrit** : chaque changement se renégocie.
:::

:::exemple titre="Un petit dépassement, un grand trou"
Prix 100, coût prévu 90. Le coût monte de 10 %. Que devient le gain ?

--- solution ---

Le coût passe à 99. Le gain passe de 10 à 1. Dix pour cent de coût en plus, neuf dixièmes du gain en moins. C'est pour cela qu'un fournisseur prudent demande une réserve.
:::

:::point id=P1 type=nombre reponse="-60000" unite="euros"
Prix fixe : 500 000 euros. Le fournisseur prévoyait 400 000 de coûts. Il en a eu 560 000. Son gain, avec son signe ?
:::

## Payer les coûts, plus une part {#S3}

:::definition id=def-rembourse titre="Coûts remboursés"
L'acheteur paie **les coûts réels**, prouvés, plus une **rémunération**. La surprise est pour l'acheteur. Il doit donc surveiller. On ajoute souvent un **plafond** : au-dessus, le fournisseur paie seul.
:::

:::attention
Une rémunération en **pourcentage des coûts réels** paie celui qui dépasse. Les règles d'achat de l'État fédéral américain interdisent cette formule. Une somme fixe évite le problème, sans donner envie d'économiser.
:::

:::exemple titre="Pourquoi quelqu'un choisit ce contrat"
Un laboratoire doit construire un moteur qui n'existe pas. Pourquoi ne pas demander un prix fixe ?

--- solution ---

Personne ne connaît le coût. Un fournisseur sérieux refusera, ou ajoutera une énorme réserve. Un imprudent acceptera, puis s'arrêtera au milieu. On paie donc les efforts, avec un plafond, des étapes et quelqu'un qui lit les comptes.
:::

:::point id=P2 type=nombre reponse="250000" unite="euros"
Coûts remboursés, plus 20 000 euros fixes. Coûts prévus : 200 000. Coûts réels : 230 000. Que paie l'acheteur, en tout ?
:::

## Partager la surprise {#S4}

:::propriete id=prop-partage titre="Le gain, quand on partage l'écart"
On vise un coût $C$, avec un gain prévu $F$. Le fournisseur porte une part $s$ de l'écart. Si le coût réel est $R$, son gain est $F - s \times (R - C)$, et l'acheteur paie $R$ plus ce gain.
:::

:::demonstration de=prop-partage
L'écart est $R - C$. Le fournisseur en supporte $s \times (R - C)$, qui se retranche de $F$. Si $R$ est **plus petit** que $C$, l'écart est négatif : on retranche un nombre négatif, donc le gain augmente. Avec $s = 0$, on retrouve les coûts remboursés avec somme fixe. Avec $s = 1$, l'acheteur paie $R + F - R + C = F + C$ : c'est un prix fixe. Le partage est donc tout ce qu'il y a entre les deux.
:::

:::exemple titre="Un partage qui n'en est pas un"
Le fournisseur propose un coût visé de 130. Il en dépense 110. On partage à moitié. Que s'est-il passé ?

--- solution ---

Si le vrai coût raisonnable était 110, il n'y a eu aucune économie. Et l'acheteur lui verse quand même la moitié de 20. Le coût visé doit venir de plusieurs devis, ou d'une personne qui n'y gagne rien.
:::

:::point id=P3 type=nombre reponse="30000" unite="euros"
Coût visé : 300 000 euros. Coût réel : 350 000. L'acheteur porte 60 % de l'écart. Combien paie-t-il pour ce dépassement ?
:::

## Quel contrat, pour quel travail ? {#S5}

:::methode titre="Choisir"
- Sait-on **décrire** le résultat ? Si oui, prix fixe.
- Sinon, coûts remboursés, avec plafond, étapes et contrôle.
- Peut-on **découper** ? Un contrat par morceau.
- Le fournisseur peut-il **porter** le risque qu'on lui donne ?
- Que donne envie de **négliger** la récompense choisie ?
:::

:::exemple titre="Ce que disent trois projets de fusée"
Falcon 9, l'équipage commercial, la grande fusée lunaire : que peut-on en tirer ?

--- solution ---

En 2011, un modèle de la NASA chiffre Falcon 9 à 3,98 milliards de dollars avec sa façon habituelle, et à 1,7 avec une façon commerciale. L'entreprise annonce environ 300 millions. En 2014, deux vaisseaux d'équipage à prix fixe : l'un vole en 2020, l'autre coûte plus de 2 milliards de pertes à son constructeur. En 2022, l'inspecteur général chiffre à 4,1 milliards chaque lancement de la grande fusée lunaire, en bonne partie à coûts remboursés, et juge cela intenable. Le prix fixe a protégé l'acheteur. Il n'a pas garanti le résultat.
:::

:::point id=P4 type=nombre reponse="140000" unite="euros"
Un travail coûte 100 000 euros avec 80 % de chances, 300 000 sinon. Quel est le coût moyen attendu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Prix fixe ou coûts remboursés ? »"
Il veut une réponse courte.

--- solution ---

« Prix fixe quand on sait décrire. Coûts remboursés, avec un plafond et quelqu'un qui regarde, quand on ne sait pas encore. Et si le projet passe de l'un à l'autre, je le coupe en deux. »
:::

## Récapitulatif {#S7}

:::resume
- Un contrat dit qui paie la surprise.
- Prix fixe : le fournisseur. Coûts remboursés : l'acheteur.
- Un pourcentage des coûts récompense la dépense.
- Partager, oui, mais vérifie le point de départ.
- On fixe ce que l'on sait décrire.
:::

:::references
- [far-16] couvre : les types de contrats, et la formule interdite.
- [nasa-nafcom] couvre : les deux estimations de 2011.
- [sciam-falcon9] couvre : l'explication de ces estimations.
- [nbc-starliner] couvre : les pertes sur un contrat à prix fixe.
- [defenceconnect-starliner] couvre : les montants signés en 2014.
- [oig-artemis] couvre : le coût par lancement, vu par l'inspecteur général.
:::
