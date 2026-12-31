## Lundi, 6 h 10 {#S1}

:::presentation
Trois absents, un lundi matin, et une première ligne qui démarre dans vingt minutes. Ce chapitre apprend à compter les places vides avant d'appeler, à écarter ce qui n'est pas permis, à changer le moins d'horaires possible, puis à vérifier que l'effort ne tombe pas toujours sur les mêmes. Les règles citées sont les limites générales du secteur privé en France, lues en décembre 2026. Un accord collectif peut en prévoir d'autres.
:::

:::objectifs
- Compter les places vides, poste par poste.
- Vérifier le repos, la journée et la semaine.
- Réparer un planning en changeant peu de choses.
- Mesurer l'équité, et dimensionner une réserve.
:::

## Voir le trou avant de le boucher {#S2}

:::definition id=def-besoin titre="Places vides"
Le nombre de **places vides** est le nombre de personnes nécessaires, moins le nombre de personnes présentes. Il est souvent plus petit que le nombre d'absents, parce que l'on avait prévu un peu plus que nécessaire.
:::

:::exemple titre="Trois absents, une place vide"
Quatre lignes de 3 personnes. 14 prévues, 3 absentes. Combien de remplaçants ?

--- solution ---

Il en faut $4 \times 3 = 12$. Il y en a $14 - 3 = 11$. Une seule place est vide : un seul coup de téléphone.
:::

Si personne ne peut venir, on arrête une ligne. On choisit une ligne qui n'est pas le goulot, et dont la commande peut attendre.

:::attention
Un absent par jour en moyenne ne veut pas dire un absent chaque jour. Dans une équipe de 20 personnes, chacune absente un jour sur 20 au hasard, il en manque trois ou plus environ un jour sur treize. Les maladies qui se transmettent rendent ces jours plus fréquents encore.
:::

:::point id=P1 type=nombre reponse="2" unite="personnes"
Il faut 10 personnes. 11 étaient prévues, 3 sont absentes. Combien de places restent vides ?
:::

## Ce qui est permis {#S3}

:::definition id=def-permis titre="Quatre limites générales"
- **La journée** : 10 heures de travail au plus.
- **La nuit** : 11 heures de repos de suite, au moins.
- **La semaine** : 48 heures au plus, six jours au plus, et 35 heures de repos de suite.
- **Douze semaines** : 44 heures par semaine en moyenne, au plus.
Des dérogations existent, par accord collectif, par l'inspection du travail, ou en cas d'urgence. L'accord de la personne ne suffit pas.
:::

:::exemple titre="La personne du soir"
Elle finit à 21 heures. Peut-elle reprendre à 6 heures ?

--- solution ---

De 21 heures à 6 heures, il y a $3 + 6 = 9$ heures. Il en faut 11. Elle peut reprendre à partir de $21 + 11 - 24 = 8$ heures.
:::

:::python
```python
def heures(fin, debut, faites):
    repos = 24 - fin + debut
    if repos < 11:
        return 0
    return min(10, 48 - faites)

print(heures(21, 6, 32))
print(heures(20, 7, 41))
```
```sortie
0
7
```
:::

:::point id=P2 type=nombre reponse="9" unite="heures"
Une personne finit à 22 heures. À quelle heure peut-elle reprendre, au plus tôt, le lendemain ?
:::

## Changer le moins possible {#S4}

:::methode titre="Réparer un planning"
1. Compte les places vides, poste par poste.
2. Appelle la réserve, prévenue d'avance.
3. Place d'abord les personnes qui ont le moins de choix.
4. Propose des échanges à des volontaires reposés.
5. S'il reste un trou, arrête une ligne qui peut attendre.
6. Affiche le changement, et note qui a dépanné.
:::

:::propriete id=prop-moins titre="Au moins combien de changements ?"
Une personne bouche au plus une place. Il faut donc changer les horaires d'au moins autant de personnes qu'il y a de places vides, une fois la réserve utilisée.
:::

:::exemple titre="Accueil, emballage, soudure"
Karim sait tenir l'accueil. Léo, l'accueil et l'emballage. Samia, les trois. Qui va où ?

--- solution ---

Karim n'a qu'une place : l'accueil. Il ne reste à Léo que l'emballage, et Samia soude. C'est la seule solution. Si l'on avait commencé par envoyer Samia à l'accueil, la soudure serait restée vide.
:::

:::attention
Un planning affiché est une promesse. Un plan qui change deux personnes vaut souvent mieux qu'un plan un peu moins cher qui en change quatorze. Dis ce que coûte ce choix.
:::

:::point id=P3 type=nombre reponse="2" unite="personnes"
Il manque 2 personnes le matin et 1 le soir. La réserve compte 1 personne. Au moins combien d'autres personnes doivent changer leurs horaires ?
:::

## Équité et réserve {#S5}

:::definition id=def-equite titre="Mesurer l'équité"
On compte les nuits, les week-ends et les remplacements de chacun, sur une période annoncée. L'**écart** entre la personne la plus chargée et la moins chargée dit si l'effort est partagé. La moyenne et le total ne le disent pas.
:::

:::exemple titre="Le plus petit total"
Deux plannings, notés en points de gêne. A : 5, 5, 5, 5. B : 2, 2, 2, 12. Lequel choisir ?

--- solution ---

B a le plus petit total, 18 contre 20. Mais une personne y porte les deux tiers de la gêne. L'écart est de 0 pour A, de 10 pour B. Un logiciel à qui l'on demande seulement le plus petit total choisira B. On peut lui demander que la personne la plus gênée le soit le moins possible : il choisira A.
:::

Une **réserve** est une ou plusieurs personnes formées à plusieurs postes, prévues en plus du besoin. Les jours calmes, elles forment, préparent et apprennent. On la dimensionne en comptant les mauvais jours : combien, et ce que chacun coûte.

:::point id=P4 type=nombre reponse="7" unite="nuits"
Quatre personnes ont fait 12, 5, 8 et 10 nuits. Quel est l'écart entre la plus chargée et la moins chargée ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Trois absents. Racontez. »"
On te dit : « Lundi, 6 h 10. Trois absents sur 14 prévus, quatre lignes de 3 personnes. »

--- solution ---

« Il me faut 12 personnes, j'en ai 11 : une place à boucher, pas trois. J'appelle la réserve. Si elle ne suffit pas, je cherche un volontaire qui a eu ses 11 heures de repos, en commençant par celui qui a le moins dépanné. Sinon, j'arrête la ligne dont la commande peut attendre, et je préviens le client avant 8 heures. Ce soir, je note qui a aidé, et je regarde si cela arrive trop souvent. »
:::

## Récapitulatif {#S7}

:::resume
- Compter les places vides, pas les absents.
- Repos 11 h, journée 10 h, semaine 48 h.
- L'accord de la personne ne suffit pas.
- Placer d'abord qui a le moins de choix.
- Changer peu, et l'expliquer.
- Surveiller l'écart, pas la moyenne.
:::

:::references
- [travail-emploi-repos-quotidien] couvre : le repos entre deux journées et ses dérogations.
- [repos-hebdo-service-public] couvre : le repos de la semaine.
- [service-public-duree-travail] couvre : les durées maximales.
- [equite-infirmieres] couvre : mesurer l'équité d'un planning.
:::
