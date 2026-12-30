## Tout le monde a une idée {#S1}

:::presentation
Un score dit qu'il y a un problème, jamais lequel. Tu vas ouvrir les réponses fausses, trouver la première étape qui casse, ranger les causes en familles, choisir celle qui rapporte le plus, puis réparer sans abîmer le reste.
:::

:::objectifs
- Lire une réponse fausse et nommer sa cause.
- Ranger cinquante erreurs en quelques familles.
- Choisir la réparation qui rapporte le plus.
- Vérifier ce qu'une réparation a cassé.
:::

## Lire les réponses fausses {#S2}

:::methode titre="Lire une erreur en trois minutes"
1. Relis la question et le corrigé : sont-ils clairs et à jour ?
2. Lis la réponse donnée.
3. Ouvre les passages envoyés au modèle.
4. Cherche la première étape qui casse.
5. Écris la cause en une phrase.
:::

:::attention
Tire les erreurs au hasard. Une liste rangée par document te ferait croire que le premier document est la cause de tout.
:::

:::point id=P1 type=nombre reponse="48"
Un outil donne 400 réponses, dont 12 % fausses. Combien de réponses fausses y a-t-il à lire ?
:::

## Ranger en familles {#S3}

:::definition id=def-famille titre="Famille d'erreurs"
Une famille d'erreurs réunit des réponses fausses qui ont la même cause, et donc la même réparation. Son nom dit quoi réparer.
:::

:::point id=P2 type=nombre reponse="42" unite="%"
Sur 50 erreurs, 21 viennent de la recherche. Quelle part cela fait-il ?
:::

## Par où commencer {#S4}

Cinquante erreurs inventées, rangées par cause. Pour chacune : combien d'erreurs, quelle part se répare, en combien de jours.

:::python
```python
from collections import Counter

causes = ['recherche'] * 24 + ['tableaux'] * 15 + ['style'] * 6 + ['modèle'] * 3 + ['autres'] * 2
compte = Counter(causes)
cumul = 0
for nom, n in compte.most_common():
    cumul += n
    print(f'{nom:10} {n:3}   cumul {100 * cumul // len(causes)} %')

reparable = {'recherche': (0.5, 4), 'tableaux': (0.8, 2), 'style': (1.0, 1)}
gain = {nom: compte[nom] * part / jours for nom, (part, jours) in reparable.items()}
for nom in sorted(gain, key=gain.get, reverse=True):
    print(nom, ':', gain[nom], 'erreurs réparées par jour')
```
:::

Deux familles font 78 % des erreurs. La plus grosse n'est pas la plus rentable : ici, les tableaux et le style se réparent plus vite que la recherche. Reste à peser la gravité, que ce calcul ne connaît pas.

:::attention
Une erreur grave passe avant dix erreurs sans conséquence. Écris le prix d'une erreur à côté de son nombre.
:::

:::point id=P3 type=nombre reponse="4" unite="points"
Sur 300 questions, une famille cause 18 erreurs. Ta correction en répare les deux tiers. Combien de points gagnes-tu ?
:::

## Réparer, puis vérifier {#S5}

:::methode titre="Une réparation propre"
1. Garde trois exemples de l'erreur.
2. Change une seule chose.
3. Rejoue la famille, avec des questions neuves.
4. Rejoue tout le jeu de test.
5. Lis les réponses que tu viens de casser.
6. Note le changement, sa date et son effet.
:::

:::attention
Écrire la bonne réponse dans la consigne fait monter le score et ne répare rien.
:::

:::point id=P4 type=nombre reponse="6" unite="points"
Sur 250 questions, ta correction en répare 20 et en casse 5. De combien de points le score monte-t-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez-moi comment vous avez amélioré un système. »"
On attend une histoire avec des nombres.

--- solution ---

« Mon outil était à 78 %. J'ai lu cinquante réponses fausses en une matinée, et je les ai rangées en cinq familles. Deux d'entre elles faisaient presque quatre erreurs sur cinq. J'ai commencé par les tableaux mal lus, parce qu'ils se réparaient en deux jours. J'ai rejoué tout le test : douze erreurs réparées, trois nouvelles, que j'ai lues une par une. Ensuite seulement, je suis passé à la recherche. »
:::

## Récapitulatif {#S7}

:::resume
- Lis avant de décider, et tire les erreurs au hasard.
- Cherche la première étape qui casse.
- Peu de familles, avec des noms qui disent quoi réparer.
- Nombre, gravité, temps : trois raisons de choisir.
- Une chose à la fois, puis lis ce que tu as cassé.
:::

:::references
- [arxiv-juge-llm] couvre : lecture des désaccords entre un correcteur et des personnes ; résumé lu. En anglais.
:::
