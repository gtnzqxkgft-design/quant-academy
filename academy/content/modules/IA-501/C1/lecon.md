## La nouvelle collègue {#S1}

:::presentation
« Il faut l'entraîner sur nos données. » C'est la phrase que l'on entend le plus, et elle est souvent fausse. Tu apprends à trouver ce qui manque vraiment, à chiffrer chaque solution, et à dire non avec un calcul.
:::

:::objectifs
- Associer un défaut à son remède : consigne, document ou ajustement.
- Calculer le nombre de demandes qui rembourse un ajustement.
- Prévoir l'entretien d'un modèle ajusté.
- Décider sur un test, avec une règle écrite d'avance.
:::

## Trois façons de l'aider {#S2}

:::definition id=def-ajustement titre="Ajustement"
On reprend un modèle déjà entraîné, et on continue à régler ses poids sur des exemples choisis. On lui donne ainsi une **habitude** : un ton, un format, une façon de classer. On ne lui donne pas une mémoire fiable.
:::

:::methode titre="Avant tout, lis cinquante erreurs"
1. **Consigne floue** : réécris, ajoute un exemple.
2. **Fait absent** : fournis le document, exige la citation.
3. **Habitude difficile à décrire** : pense à l'ajustement.
4. Compte les trois, et commence par le remède le moins cher.
:::

:::point id=P1 type=nombre reponse="35" unite="%"
100 erreurs lues : 45 faits absents, 35 mauvais formats, 20 consignes floues. Quelle part un ajustement peut-il viser, en % ?
:::

## Compter l'argent {#S3}

:::propriete id=prop-seuil titre="Le volume qui rembourse"
Un ajustement coûte $F$ au départ. Le millier de demandes coûte ensuite $a$, au lieu de $b$, avec $a < b$. Il devient moins cher à partir de $n = \frac{F}{b - a}$ milliers.
:::

:::demonstration de=prop-seuil
Il est moins cher quand $F + a\,n < b\,n$. On retire $a\,n$ de chaque côté : $F < (b - a)\,n$. Comme $b - a$ est positif, on divise sans changer le sens : $n > \frac{F}{b - a}$. Si $a$ est plus grand que $b$, il n'est jamais remboursé.
:::

:::point id=P2 type=nombre reponse="40"
Ajuster coûte 800 €. Le millier de demandes coûte ensuite 5 €, au lieu de 25 €. Après combien de milliers est-ce remboursé ?
:::

## Un modèle s'entretient {#S4}

:::attention
L'entretien coûte souvent plus cher que le premier ajustement. Compte-le dès le départ : combien de refontes par an, combien de jours, qui s'en charge.
:::

:::methode titre="À garder dans un coffre"
1. Les exemples, avec leur origine et leur date.
2. Le test, jamais montré au modèle.
3. Le code et les réglages.
4. Le nom et la version du modèle de départ.
:::

:::point id=P3 type=nombre reponse="2700" unite="€"
On refait l'ajustement 3 fois par an. Chaque fois : 2 jours à 400 €, et 100 € de calcul. Combien coûte l'entretien par an, en € ?
:::

## Décider sur un test {#S5}

Trois solutions répondent aux mêmes 400 demandes. Les prix sont inventés. La règle est écrite d'avance : on ajuste si le gain dépasse sa marge d'erreur, **et** si une réponse juste de plus coûte moins de 2 €.

:::python
```python
import numpy as np

rng = np.random.default_rng(5)
n = 400
difficulte = rng.random(n)                                   # la même pour les trois

# nom : (niveau, prix de départ, prix du millier, entretien par an)
solutions = {
    'consigne seule': (0.72, 0, 4, 0),
    'avec exemples':  (0.84, 0, 16, 0),
    'ajusté':         (0.90, 1500, 6, 4200),
}
juste = {nom: difficulte + rng.normal(0, 0.05, n) < s[0] for nom, s in solutions.items()}
for nom in solutions:
    print(f'{nom:15s} {juste[nom].mean():6.1%} de réponses justes')

d = juste['ajusté'] * 1.0 - juste['avec exemples']           # +1, 0 ou -1 par demande
gain, marge = d.mean(), 1.96 * d.std() / np.sqrt(n)
print(f"\nl'ajusté gagne {gain:.1%}, à {marge:.1%} près\n")

print('milliers par mois   exemples     ajusté   prix d\'une juste de plus')
for v in (1, 10, 100):                                       # coût de la première année
    c = {nom: s[1] + 12 * v * s[2] + s[3] for nom, s in solutions.items()}
    plus = (c['ajusté'] - c['avec exemples']) / (12_000 * v * gain)
    prix = f'{plus:.2f} €' if plus > 0 else 'moins cher'
    print(f"{v:17d} {c['avec exemples']:8d} € {c['ajusté']:8d} € {prix:>16s}")
```
:::

Le même modèle, le même gain de 7 points, et trois décisions. À mille demandes par mois, une réponse juste de plus coûte plus de 6 € : on garde les exemples. À dix mille, elle coûte environ 50 centimes : la règle dit oui. À cent mille, l'ajusté est meilleur **et** moins cher. La qualité ne décide pas seule : le volume parle aussi.

:::point id=P4 type=nombre reponse="5" unite="€"
L'ajusté coûte 2 000 € de plus par an, et donne 400 réponses justes de plus. Combien coûte une réponse juste de plus, en € ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Le concurrent a son propre modèle »"
La directrice en veut un aussi.

--- solution ---

« Peut-être. Je commence par lire cinquante erreurs de notre outil. Si ce sont des faits absents, je branche nos documents : deux semaines. Si c'est notre ton, j'essaie dix exemples dans la demande. S'il reste un écart, j'ajuste un petit modèle, et je le compare à notre meilleure consigne sur 400 demandes jamais vues. J'écris la règle avant : au moins cinq points de mieux, remboursé en un an. Et je vous présente le résultat, même s'il dit non. »
:::

## Récapitulatif {#S7}

:::resume
- Phrase floue : réécrire. Fait absent : fournir. Habitude : ajuster.
- Remboursé à partir de $F / (b - a)$.
- L'entretien se compte dès le départ.
- L'adversaire : ta meilleure consigne.
- La règle s'écrit avant le test.
:::

:::references
- [arxiv-lora] couvre : adapter un grand modèle avec peu de paramètres. En anglais.
- [google-regles-ml] couvre : commencer par la solution la plus simple. En anglais.
:::
