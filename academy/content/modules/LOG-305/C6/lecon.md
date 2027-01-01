## Le rideau du boulanger {#S1}

:::presentation
Un seul fournisseur coûte moins cher et connaît ta pièce par cœur. Deux fournisseurs coûtent plus cher et rassurent. Ce chapitre met des nombres sur les deux, trouve la probabilité d'arrêt qui fait basculer le choix, et vérifie que deux fournisseurs en font vraiment deux. Les données sont fictives, sauf l'incendie de 1997.
:::

:::objectifs
- Chiffrer ce que coûte une seconde source.
- Trouver à partir de quelle probabilité d'arrêt elle vaut son prix.
- Vérifier que deux fournisseurs sont indépendants.
- Choisir entre un stock, une seconde source, ou les deux.
:::

## Ce que coûte le deuxième {#S2}

:::definition id=def-sources titre="Une source, deux sources"
On a **une seule source** quand un seul fournisseur fabrique la pièce. Une **seconde source** est un fournisseur déjà agréé, qui fabrique une partie des pièces toute l'année. Un nom dans un carnet n'est pas une seconde source.
:::

:::methode titre="Chiffrer une seconde source"
1. Choisir la part confiée au deuxième, assez grande pour qu'il reste prêt.
2. Calculer le supplément de prix sur ces pièces.
3. Ajouter les frais fixes : agrément, moules, visites, contrôles.
4. Regarder si le premier augmente son prix parce qu'il fabrique moins.
:::

:::exemple titre="Vingt pour cent ailleurs"
100 000 pièces par an. Le deuxième en fait 20 %, à 0,40 € de plus. Le suivre coûte 5 000 € par an. Combien coûte-t-il ?

--- solution ---

$0{,}20 \times 100\,000 \times 0{,}40 + 5\,000 = 13\,000$ € par an, soit 13 centimes par pièce achetée.
:::

:::attention
Deux fournisseurs peuvent faire baisser les prix par la concurrence, ou les faire monter parce que chacun fabrique de petites quantités. On ne peut pas le savoir sans demander des prix.
:::

:::point id=P1 type=nombre unite="€" reponse="16000"
Tu achètes 80 000 pièces par an. Tu en confies 25 % à un deuxième fournisseur, qui coûte 0,50 € de plus par pièce, et 6 000 € de suivi par an. Combien coûte-t-il par an ?
:::

## La chance qui le justifie {#S3}

:::definition id=def-valeur titre="La valeur d'une seconde source"
C'est la perte moyenne qu'elle évite chaque année : la probabilité d'un arrêt, multipliée par la différence entre son coût **sans** et **avec** la seconde source.
:::

:::propriete id=prop-seuil titre="La probabilité seuil"
Une seconde source qui coûte $C$ par an, et réduit le coût d'un arrêt de $L_1$ à $L_2$, vaut son prix dès que la probabilité d'arrêt dépasse $\frac{C}{L_1 - L_2}$.
:::

:::demonstration de=prop-seuil
Avec une probabilité $p$, elle évite en moyenne $p (L_1 - L_2)$ par an. Elle vaut son prix si $p (L_1 - L_2) > C$. Comme $L_1 - L_2$ est positif, on peut diviser par cette différence sans changer le sens de l'inégalité : $p > \frac{C}{L_1 - L_2}$.
:::

:::exemple titre="Quinze ans sans incendie"
Une usine ne s'est jamais arrêtée en quinze ans. Peut-on dire que son risque est nul ?

--- solution ---

Non. Avec un risque de 4 % par an, la probabilité de quinze années calmes est $0{,}96^{15} \approx 0{,}54$. Plus d'une chance sur deux. Quinze ans ne suffisent pas à distinguer 4 % de zéro. On regarde donc l'usine elle-même.
:::

:::attention
Le calcul de la moyenne suppose que l'on survivra à la perte. Si un arrêt peut faire fermer l'entreprise, il est raisonnable de payer plus que la moyenne pour l'éviter.
:::

:::point id=P2 type=nombre unite="%" reponse="4"
Une seconde source coûte 12 000 € par an. Elle évite 300 000 € de pertes si le premier s'arrête. À partir de quelle probabilité d'arrêt par an vaut-elle son prix ?
:::

## Deux, vraiment deux ? {#S4}

:::definition id=def-commun titre="Le danger commun"
Deux fournisseurs sont **indépendants** si l'arrêt de l'un ne dit rien sur l'arrêt de l'autre. Ils ont un **danger commun** si un même événement peut les arrêter tous les deux : même matière, même rivière, même port, même propriétaire.
:::

:::exemple titre="La même résine"
Chacun a 10 % de chances de s'arrêter. Tous deux achètent leur résine à une usine qui a 4 % de chances de s'arrêter. Quel est le risque de tout perdre ?

--- solution ---

S'ils étaient indépendants : $0{,}10 \times 0{,}10 = 1$ %. Mais un arrêt de la résine les arrête tous les deux : le risque est d'au moins 4 %. Un troisième fournisseur qui achète la même résine n'y changerait rien.
:::

:::attention
Multiplier les probabilités n'est permis que si les arrêts sont indépendants. C'est la question à poser avant le calcul : « Qu'ont-ils en commun ? »
:::

:::point id=P3 type=nombre unite="%" reponse="1"
Deux fournisseurs indépendants s'arrêtent avec 20 % et 5 % de chances par an. Quelle est la probabilité, en pourcentage, que les deux s'arrêtent ?
:::

## Un stock, ou un deuxième {#S5}

:::definition id=def-pont titre="Le stock comme un pont"
Un stock couvre une **durée**. Son coût augmente avec elle. Une seconde source couvre une **capacité**, et son coût ne dépend pas de la durée de l'arrêt. Quand on a les deux, le stock sert seulement à attendre que le deuxième accélère.
:::

:::python
```python
perte, semaine, deuxieme, retard = 50, 1.5, 12, 2

def rien(p, d):
    return p*d*perte

def stock(p, d):
    return min(semaine*s + p*perte*(d - s)
               for s in range(0, d + 1))

def seconde(p, d):
    return deuxieme + p*perte*min(d, retard)

print('arret rien stock seconde')
for nom, p, d in (('court', 0.5, 1),
                  ('long', 0.025, 20)):
    print(nom, rien(p, d), stock(p, d),
          seconde(p, d))
```
```sortie
arret rien stock seconde
court 25.0 1.5 37.0
long 25.0 25.0 14.5
```
:::

:::exemple titre="Même moyenne, autre réponse"
Dans ce programme, les deux usines font perdre en moyenne 25 milliers d'euros par an. L'une s'arrête une semaine, une année sur deux. L'autre s'arrête vingt semaines, une année sur quarante. Que choisir ?

--- solution ---

Contre les arrêts courts, une semaine de stock suffit : 1,5 millier d'euros au lieu de 25. Contre l'arrêt long, le stock n'aide pas : il faudrait le payer chaque année pour quelque chose de très rare. La seconde source fait tomber le coût à 14,5. La moyenne ne suffit donc pas : il faut connaître la durée.
:::

:::attention
En 1997, l'usine qui faisait 99 % d'une petite pièce de frein de Toyota a brûlé, avec deux ou trois jours de stock. Des dizaines d'autres fournisseurs se sont mis à la fabriquer ensemble. De longues relations ont remplacé le stock et la seconde source. C'est une force réelle, et elle ne s'achète pas le jour du feu.
:::

:::point id=P4 type=nombre unite="semaines" reponse="8"
Garder une semaine de stock coûte 3 000 € par an. Une seconde source coûte 24 000 € par an. Pour combien de semaines d'arrêt à couvrir coûtent-elles pareil ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le numéro de la marraine"
Quand j'avais sept ans, ma mère m'a fait apprendre deux numéros par cœur : le sien, et celui de ma marraine. « Si je ne réponds pas, tu fais l'autre. » Je trouvais cela long. Ai-je déjà eu besoin du second ?

--- solution ---

Une seule fois, vingt ans plus tard. Ma mère était au bloc opératoire, mon téléphone était à plat, et j'étais devant une cabine, dans une gare. Je ne savais plus aucun numéro, sauf ces deux-là. Ma marraine a décroché. Elle a dit : « Ne bouge pas, j'arrive. » Elle habitait à trois cents kilomètres. Elle est arrivée.
:::

## Récapitulatif {#S7}

:::resume
Une seconde source a un prix : un supplément et des frais. Sa valeur est la perte qu'elle évite, multipliée par la probabilité d'un arrêt. Vérifie que les deux fournisseurs n'ont pas un danger commun. Contre les arrêts courts et fréquents, un stock suffit ; contre les arrêts rares et longs, la seconde source l'emporte.
:::

:::references
- [tomlin-2006] couvre : le choix entre stock, seconde source et plan de secours selon la durée et la fréquence des arrêts.
- [aisin-1997] couvre : la part de l'usine et les jours de stock.
- [sloan-aisin] couvre : la réponse collective des fournisseurs après l'incendie.
:::
