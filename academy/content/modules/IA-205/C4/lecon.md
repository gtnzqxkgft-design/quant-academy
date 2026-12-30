## Rien n'a changé, et pourtant {#S1}

:::presentation
Un programme classique donne la même réponse pendant dix ans. Un système d'IA répond à un monde qui bouge. Tu vas repérer ce qui change, le mesurer, régler des alertes que l'on écoute, et préparer les gestes qui suivent.
:::

:::objectifs
- Nommer les trois sources d'une dérive.
- Comparer deux périodes, sujet par sujet.
- Régler un seuil et une durée.
- Réagir dans le bon ordre.
:::

## Ce qui change sans prévenir {#S2}

:::definition id=def-derive titre="Dérive"
La qualité d'un système baisse alors que son code n'a pas changé. Trois sources : les questions posées, les documents devenus faux, le modèle remplacé par son fournisseur.
:::

:::attention
Un jeu de test figé ne voit pas les questions nouvelles. Il faut y ajouter, chaque mois, de vraies questions récentes.
:::

:::point id=P1 type=nombre reponse="8" unite="points"
La part de bonnes réponses est de 92 % en janvier, et de 84 % en mars. De combien de points a-t-elle baissé ?
:::

## Mesurer un changement {#S3}

:::methode titre="Comparer deux périodes"
1. Prends deux périodes comparables, avec assez de demandes.
2. Calcule la part de chaque sujet, dans chacune.
3. Calcule la justesse de chaque sujet, dans chacune.
4. Regarde le plus grand écart, hausse ou baisse.
5. Lis dix demandes de ce sujet avant de conclure.
:::

:::point id=P2 type=nombre reponse="20" unite="points"
Un sujet représentait 300 demandes sur 1 000 le mois dernier. Ce mois-ci, 500 sur 1 000. De combien de points sa part a-t-elle monté ?
:::

## Une alerte utile {#S4}

:::definition id=def-alerte titre="Alerte"
Un message envoyé à une personne parce qu'elle doit agir. Si personne n'a rien à faire, une ligne de journal suffit.
:::

:::attention
Trois réglages : un seuil tiré des jours normaux, une durée pour ignorer les pics isolés, un geste écrit dans le message.
:::

:::point id=P3 type=nombre reponse="34"
Une équipe reçoit 40 alertes en une semaine. 6 étaient utiles. Combien étaient inutiles ?
:::

## Quand ça sonne {#S5}

Un petit veilleur, sur deux semaines inventées :

:::python
```python
def parts(demandes):
    sujets = sorted(set(s for s, _ in demandes))
    return {s: 100 * sum(x == s for x, _ in demandes) // len(demandes) for s in sujets}


def justesse(demandes, sujet):
    notes = [ok for s, ok in demandes if s == sujet]
    return 100 * sum(notes) // len(notes)


mars = [('livraison', 1)] * 54 + [('livraison', 0)] * 6 + [('abonnement', 1)] * 34 + [('abonnement', 0)] * 6
avril = [('livraison', 1)] * 38 + [('livraison', 0)] * 2 + [('abonnement', 1)] * 33 + [('abonnement', 0)] * 27

print('parts en mars  :', parts(mars))
print('parts en avril :', parts(avril))
for sujet in ('livraison', 'abonnement'):
    avant, apres = justesse(mars, sujet), justesse(avril, sujet)
    suite = 'à lire' if avant - apres >= 5 else 'rien à faire'
    print(sujet, ':', avant, '% puis', apres, '% ->', suite)

taux = [1, 2, 1, 8, 2, 7, 9, 12]
for minute in range(2, len(taux)):
    if all(t > 5 for t in taux[minute - 2:minute + 1]):
        print('alerte à la minute', minute, ':', taux[minute], '% de pannes')
```
:::

Le pic de la minute 3 n'a réveillé personne. Les trois mesures hautes, elles, ont sonné une seule fois.

:::point id=P4 type=nombre reponse="5" unite="semaines"
La justesse est de 90 %. Elle perd 2 points par semaine. L'alerte sonne quand elle atteint 80 %. Dans combien de semaines ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Que se passe-t-il après la mise en ligne ? »"
Mesurer, alerter, réagir, apprendre.

--- solution ---

« Le travail commence. Chaque semaine, je compare la part de chaque sujet et sa justesse. En avril, l'abonnement est passé de 40 à 60 % des demandes, et sa justesse de 85 à 55 % : une nouvelle offre était sortie. J'ai ajouté ses documents et vingt questions de test. J'ai trois alertes seulement : pannes, attente, coût. Chacune sonne après trois mesures hautes, et dit quel geste faire. »
:::

## Récapitulatif {#S7}

:::resume
- Trois sources : questions, documents, modèle.
- Comparer par sujet, jamais en moyenne seule.
- Une alerte : un seuil, une durée, un geste.
- Vérifier, limiter, chercher, ajouter un essai.
- Trente réponses relues à la main chaque semaine.
:::

:::references
- [sre-astreinte] couvre : alertes qui demandent un geste, et fatigue due aux alertes inutiles ; chapitre vu en extrait. En anglais.
- [sre-surveillance] couvre : choix de quelques mesures de base ; chapitre vu en extrait. En anglais.
:::
