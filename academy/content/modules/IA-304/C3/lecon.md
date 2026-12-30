## L'alarme qui sonne {#S1}

:::presentation
Une fraude sur mille paiements : c'est rare, et cela coûte cher. Un détecteur donne un score à chaque paiement. À toi de choisir le seuil où l'on sonne, avec les prix de la banque et les bras de l'équipe.
:::

:::objectifs
- Calculer la part de vraies fraudes parmi les alertes.
- Prévoir ce que change un seuil.
- Trouver le seuil le moins cher.
- Tenir compte de l'équipe, du client et du fraudeur.
:::

## Quand c'est rare {#S2}

:::definition id=def-precision-rappel titre="Deux questions"
**Précision** : quand il sonne, combien de fois a-t-il raison ? **Rappel** : sur toutes les fraudes, combien en trouve-t-il ? Le taux de bonnes réponses ne répond à aucune des deux.
:::

:::point id=P1 type=nombre reponse="200"
Sur 200 000 paiements, une fraude sur mille. Combien de fraudes ?
:::

## Bouger le seuil {#S3}

:::attention
Baisser le seuil trouve plus de fraudes et lance plus d'alertes. Regarde toujours ce qui **s'ajoute** : les dernières fraudes coûtent beaucoup plus d'alertes que les premières.
:::

:::point id=P2 type=nombre reponse="20" unite="%"
Sur 200 alertes, 40 sont de vraies fraudes. Quelle est la précision ?
:::

## Le seuil le moins cher {#S4}

:::methode titre="Choisir un seuil"
1. Donne un prix à une fraude manquée.
2. Donne un prix à une alerte.
3. Pour chaque seuil, compte les deux erreurs.
4. Multiplie, additionne, garde le total le plus bas.
5. Refais le calcul quand les prix changent.
:::

:::point id=P3 type=nombre reponse="1900" unite="€"
Un seuil laisse 5 fraudes manquées à 300 € et lance 100 alertes à 4 €. Quel est son coût total ?
:::

:::python
```python
import random

rng = random.Random(4)
paiements = []
for _ in range(20000):
    fraude = rng.random() < 0.005
    score = rng.gauss(70, 15) if fraude else rng.gauss(25, 15)
    paiements.append((score, fraude))

FRAUDE, ALERTE = 300, 4
print('fraudes en tout :', sum(f for _, f in paiements))
resultats = {}
for seuil in (40, 50, 60, 70, 80):
    alertes = [f for s, f in paiements if s >= seuil]
    trouvees = sum(alertes)
    manquees = sum(f for _, f in paiements) - trouvees
    resultats[seuil] = manquees * FRAUDE + len(alertes) * ALERTE
    print(seuil, len(alertes), 'alertes', trouvees, 'trouvées', resultats[seuil], '€')
print('le moins cher :', min(resultats, key=resultats.get))
```
:::

Change `FRAUDE` et `ALERTE`, puis relance : le meilleur seuil se déplace, alors que le détecteur est le même.

## L'équipe, le client, le fraudeur {#S5}

:::definition id=def-derive titre="Un détecteur qui vieillit"
Les fraudeurs changent de méthode. Le détecteur, lui, a appris avec les fraudes d'hier. On suit donc le rappel dans le temps, et l'on vérifie des paiements **au hasard**, sans alerte, pour voir ce qu'il ne voit pas.
:::

:::point id=P4 type=nombre reponse="5"
Le seuil lance 450 alertes par jour. Une personne en traite 90. Combien de personnes faut-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre détecteur est-il bon ? »"
Deux questions, deux prix, une surveillance.

--- solution ---

« Une fraude sur mille paiements. Il en trouve 80 %, et une alerte sur quatorze est vraie. Cela paraît peu, mais une alerte coûte 4 € et une fraude 300 € : on reste gagnant jusqu'à soixante-quinze alertes par fraude. J'ai pris le seuil au coût le plus bas, puis vérifié que l'équipe pouvait suivre. Chaque mois, on contrôle deux cents paiements au hasard, pour trouver ce que le détecteur ne voit pas. »
:::

## Récapitulatif {#S7}

:::resume
- Rare : beaucoup d'alertes sont fausses.
- Précision : a-t-il raison ? Rappel : en oublie-t-il ?
- Le seuil se choisit avec deux prix.
- L'équipe a une capacité, le client une patience.
- Le fraudeur apprend : on surveille.
:::

:::references
- [ulb-fraude-cartes] couvre : un jeu réel et public, 492 fraudes sur 284 807 paiements ; notice lue en extrait. En anglais.
:::
