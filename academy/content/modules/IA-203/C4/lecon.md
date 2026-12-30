## Six points sans rien faire {#S1}

:::presentation
Le même outil fait 82 % un jour, 88 % le lendemain. Tu vas mesurer cette part de hasard avec une formule, puis avec des tirages. Tu compareras ensuite deux versions sur les mêmes questions, et tu décideras avec une règle écrite à l'avance.
:::

:::objectifs
- Calculer la marge d'un pourcentage.
- Obtenir un intervalle par tirages avec remise.
- Comparer deux versions sur les mêmes questions.
- Distinguer un écart prouvé d'un écart utile.
:::

## La marge d'un score {#S2}

:::definition id=def-marge titre="Marge d'un pourcentage"
Pour une part de réussite $p$ mesurée sur $n$ questions, la marge vaut environ $2\sqrt{\frac{p(1-p)}{n}}$. Dans dix-neuf cas sur vingt, la vraie part est à moins d'une marge du score mesuré.
:::

:::attention
Cette formule suppose des questions tirées au hasard, assez nombreuses, et un score qui n'est pas collé à 0 ou à 100 %.
:::

:::point id=P1 type=nombre reponse="8" unite="points"
Un outil réussit 80 % de 100 questions. Quelle est la marge, en points ?
:::

## Retirer au hasard {#S3}

:::definition id=def-tirages titre="Rééchantillonnage"
On tire au hasard, avec remise, autant de questions qu'on en a. On calcule le score du tirage, et on recommence mille fois. L'intervalle garde les scores du milieu. En anglais, cette méthode s'appelle le *bootstrap*.
:::

Cent questions, quatre-vingts réussites. Ce programme fabrique deux mille paquets et compare l'intervalle à la formule.

:::python
```python
import random

random.seed(1)
notes = [1] * 80 + [0] * 20
scores = []
for _ in range(2000):
    tirage = random.choices(notes, k=100)
    scores.append(sum(tirage))
scores.sort()
print('tirages :', scores[50], 'à', scores[-51], '%')

p, n = 0.8, 100
marge = 100 * 2 * (p * (1 - p) / n) ** 0.5
print('formule :', round(100 * p - marge), 'à', round(100 * p + marge), '%')
```
:::

Les deux méthodes donnent presque le même intervalle. Les tirages ont un avantage : ils marchent aussi pour une médiane ou un score F1.

:::point id=P2 type=nombre reponse="10"
Tu fais 200 tirages et tu gardes les 90 % du milieu. Combien de scores enlèves-tu de chaque côté ?
:::

## Les mêmes questions {#S4}

:::definition id=def-paires titre="Comparaison appariée"
Les deux versions répondent aux mêmes questions. On compte celles que la nouvelle gagne et celles qu'elle perd. Les égalités ne disent rien.
:::

:::exemple titre="Six questions, toutes gagnées"
Deux versions diffèrent sur six questions, et la nouvelle les gagne toutes. Est-ce de la chance ?

--- solution ---

Si elles se valaient, chaque question serait un pile ou face. Six fois du même côté : $0.5^6 \approx 0.016$, moins de deux chances sur cent. C'est un bon signe. Sur des questions neuves, on le confirme.
:::

:::point id=P3 type=nombre reponse="7" unite="points"
Sur 200 questions communes, la version B en gagne 22 et en perd 8. De combien de points son score est-il plus haut ?
:::

## Décider {#S5}

:::methode titre="Une comparaison honnête"
1. Écris l'écart qui mérite un changement, coût compris.
2. Choisis le nombre de questions, et n'arrête pas avant.
3. Lance les deux versions sur les mêmes questions.
4. Compte les gagnées et les perdues, donne l'intervalle.
5. Applique la règle. Sans preuve, garde l'ancienne version.
:::

:::attention
Vingt réglages essayés, et l'un d'eux gagnera par chance. Rejoue toujours le gagnant sur des questions qu'il n'a jamais vues.
:::

:::point id=P4 type=nombre reponse="3"
Tu essaies 60 réglages qui ne changent rien. Le test se trompe 5 fois sur 100. Combien de fausses bonnes nouvelles faut-il attendre ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre nouvelle version est-elle meilleure ? »"
Un oui ou un non trop rapide te coûtera la suite.

--- solution ---

« Sur les deux cents mêmes questions, elle en gagne vingt-deux et en perd huit. C'est sept points de mieux, et le hasard seul donnerait rarement un tel partage. Nous avions décidé avant le test qu'il fallait cinq points pour accepter son prix. Je propose donc de la mettre en ligne pour un utilisateur sur dix, et de regarder si l'écart tient sur leurs vraies questions. »
:::

## Récapitulatif {#S7}

:::resume
- Un score sans marge ne dit presque rien.
- Quatre fois plus de questions, deux fois plus précis.
- Les tirages n'ajoutent pas d'information.
- On compare sur les mêmes questions : gagnées, perdues.
- Prouvé ne veut pas dire utile.
:::

:::references
- [mit-18-05] couvre : intervalle de confiance, rééchantillonnage, tests ; programme du cours vu en extrait. En anglais.
:::
