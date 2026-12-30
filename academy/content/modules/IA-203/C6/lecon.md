## Vendredi, tout marchait {#S1}

:::presentation
Tu sais mesurer et réparer. Il reste à empêcher les retours en arrière : écrire un seuil avant de regarder, suivre chaque famille, lancer un test à chaque changement. À la fin, ton moteur aura un tableau de résultats que tout le monde peut refaire.
:::

:::objectifs
- Fixer un seuil selon le risque.
- Repérer une régression cachée par une moyenne.
- Organiser un test court et un test complet.
- Présenter des résultats que d'autres peuvent refaire.
:::

## Un seuil avant de publier {#S2}

:::definition id=def-seuil titre="Seuil de publication"
C'est le score minimum exigé pour mettre une version en ligne. Il est écrit avant le test, et dépend de qui relit et du coût d'une erreur.
:::

:::attention
Un seuil déplacé après le résultat ne protège plus personne.
:::

:::point id=P1 type=nombre reponse="4"
Le seuil est de 85 % sur 200 questions, et 166 réponses sont justes. Combien de réponses justes manque-t-il pour publier ?
:::

## Ce que la moyenne cache {#S3}

:::definition id=def-regression titre="Régression"
Une régression est une réponse qui était juste et qui ne l'est plus après un changement. On la cherche question par question, puis famille par famille.
:::

:::point id=P2 type=nombre reponse="1"
Sur 100 questions, les contrats gagnent 6 réponses justes et les factures en perdent 5. De combien de points le score général monte-t-il ?
:::

## Un test à chaque changement {#S4}

Ce programme compare deux versions, famille par famille, et décide. Les nombres sont inventés.

:::python
```python
avant = {'contrats': (126, 150), 'factures': (42, 50)}
apres = {'contrats': (138, 150), 'factures': (36, 50)}
seuils = {'contrats': 85, 'factures': 80}


def score(couple):
    justes, total = couple
    return 100 * justes / total


def general(resultats):
    justes = sum(j for j, _ in resultats.values())
    total = sum(n for _, n in resultats.values())
    return 100 * justes / total


print('général :', general(avant), '->', general(apres))
bloque = []
for nom in seuils:
    a, b = score(avant[nom]), score(apres[nom])
    print(nom, ':', a, '->', b, '| seuil', seuils[nom])
    if b < seuils[nom]:
        bloque.append(nom)
print('publication bloquée par', bloque if bloque else 'personne')
```
:::

Le score général monte de trois points, et pourtant la publication est bloquée. C'est exactement le rôle des seuils par famille.

:::methode titre="Un test qui protège"
1. Un test court à chaque changement : une minute, les questions les plus graves.
2. Un test complet avant chaque publication.
3. Un passage régulier, même sans changement : le modèle peut changer sans toi.
4. Chaque erreur signalée devient une question du test.
:::

:::point id=P3 type=nombre reponse="30" unite="€"
Un test de 100 questions coûte 0,02 € par question. On le lance 15 fois dans le mois. Combien coûte-t-il en tout ?
:::

## La troisième pièce du moteur {#S5}

:::definition id=def-reproductible titre="Résultat reproductible"
Un résultat est reproductible quand une autre personne retrouve les mêmes nombres, à la marge près, avec tes fichiers et une seule commande.
:::

:::attention
Un dépôt public ne contient ni vrai contrat, ni nom de personne, ni clé d'accès. Teste avec des documents inventés.
:::

:::point id=P4 type=nombre reponse="87" unite="%"
Sur 100 questions, 70 ont une réponse et 30 n'en ont pas. L'outil donne 63 bonnes réponses et 24 bons refus. Quel est son score général ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Montrez-moi votre projet. »"
Tu as deux minutes et un écran.

--- solution ---

« Voici le tableau. Cent questions que j'ai corrigées à la main, dont vingt sans réponse dans les documents. L'outil répond juste à 66 des 80 premières, et refuse 18 des 20 autres. La marge est d'environ sept points. Voici dix réponses fausses, avec leur cause. Et voici la commande : vous pouvez tout refaire chez vous. Ma prochaine étape, ce sont les tableaux mal lus, parce qu'ils font le plus d'erreurs. »
:::

## Récapitulatif {#S7}

:::resume
- Le seuil s'écrit avant de voir le score.
- Une moyenne qui monte peut cacher une famille qui tombe.
- Court à chaque changement, complet avant de publier.
- Une erreur signalée devient une question du test.
- Un bon résultat se refait avec une seule commande.
:::

:::references
- [arxiv-juge-llm] couvre : jeux de questions communs pour comparer des versions ; résumé lu. En anglais.
:::
