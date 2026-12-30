## Douze fois « le » {#S1}

:::presentation
Tu vas programmer un vrai moteur de recherche, sans aucun modèle. Il compte les mots, donne plus de poids aux mots rares, calme les répétitions, corrige la longueur, puis trie. Tu sauras aussi dire où il échoue, et pourquoi.
:::

:::objectifs
- Calculer la fréquence d'un mot, et sa rareté.
- Noter et classer des passages.
- Construire un index qui évite de tout relire.
- Reconnaître les questions qui le mettent en échec.
:::

## Compter un mot {#S2}

:::definition id=def-frequence titre="Fréquence"
La fréquence d'un mot dans un passage est le nombre de fois où il apparaît, divisé par le nombre de mots du passage.
:::

Un mot répété cinquante fois n'est pas cinquante fois plus utile. On plafonne donc sa note, par exemple avec $\dfrac{2n}{n+1}$ : 1 pour une fois, 1,5 pour trois fois, et jamais plus de 2.

:::point id=P1 type=nombre reponse="3" unite="%"
Un passage de 200 mots contient 6 fois « coupon ». Quelle est la fréquence de ce mot ?
:::

## Les mots rares comptent plus {#S3}

:::definition id=def-rarete titre="Rareté"
Si un mot est présent dans $d$ passages sur $n$, sa rareté est $\log_2 \dfrac{n}{d}$ : le nombre de fois qu'il faut doubler $d$ pour atteindre $n$.
:::

:::propriete id=prop-rarete titre="Deux conséquences"
Un mot présent partout a une rareté nulle. Et quand le nombre de passages double sans que le mot gagne un passage, sa rareté augmente de 1.
:::

:::demonstration de=prop-rarete
Si $d = n$, alors $\log_2 1 = 0$. Si $n$ devient $2n$, le quotient $\dfrac{2n}{d}$ vaut deux fois $\dfrac{n}{d}$. Il faut un doublement de plus pour l'atteindre, donc la rareté passe de $\log_2 \dfrac{n}{d}$ à $1 + \log_2 \dfrac{n}{d}$.
:::

:::point id=P2 type=nombre reponse="6"
Un mot est dans 16 passages sur 1 024. Quelle est sa rareté ?
:::

## Noter un passage {#S4}

:::methode titre="Noter et trier"
1. Nettoie la question et les passages de la même façon.
2. Pour chaque mot de la question, multiplie son nombre par sa rareté.
3. Additionne, puis corrige la longueur si les passages sont très inégaux.
4. Trie, et écarte les notes nulles.
:::

:::point id=P3 type=nombre reponse="13"
« Coupon » a une rareté de 5, « prix » une rareté de 1. Un passage contient 2 fois « coupon » et 3 fois « prix ». Quelle est sa note ?
:::

## Le moteur et ses limites {#S5}

Voici le moteur entier, comparé au moteur naïf du début :

:::python
```python
from math import log2

passages = {
    12: 'le coupon est fixe',
    13: 'le prix et le taux et le temps',
    14: 'le taux monte quand le prix baisse',
    15: 'le dividende est variable',
}

index = {}
for page, texte in passages.items():
    for mot in set(texte.split()):
        index.setdefault(mot, []).append(page)

def rarete(mot):
    return log2(len(passages) / len(index[mot])) if mot in index else 0

def classer(question, valeur):
    notes = {}
    for page, texte in passages.items():
        mots = texte.split()
        notes[page] = sum(mots.count(m) * valeur(m) for m in question.split())
    return sorted(notes.items(), key=lambda x: -x[1])

for question in ('le coupon', 'taux prix'):
    print(question)
    print('  naïf      ', classer(question, lambda m: 1)[:2])
    print('  avec poids', classer(question, rarete)[:2])
```
:::

Pour « le coupon », le moteur naïf met la page 13 en tête, à cause de ses trois « le ». Avec la rareté, « le » vaut 0 et la page 12 passe devant. Pour « taux prix », les deux moteurs sont d'accord.

:::attention
La recherche par mots ne connaît ni les synonymes, ni les fautes de frappe. « Aucun résultat » veut dire « aucun mot commun », jamais « l'information n'existe pas ».
:::

:::point id=P4 type=nombre reponse="4" unite="mots"
Combien de mots différents dans l'index de ces deux passages : « le prix monte » et « le prix baisse » ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Par quelle recherche commencez-vous ? »"
On vérifie que tu ne cours pas vers l'outil à la mode.

--- solution ---

« Par une recherche par mots, avec BM25. Elle s'installe en une heure, ne coûte presque rien, et je peux expliquer chaque résultat : tel mot, présent tant de fois, rare dans la base. J'écris vingt questions dont je connais la page, et je compte ses réussites. Ce chiffre devient mon point de comparaison. J'ajoute une recherche par le sens si les échecs viennent des synonymes, et je vérifie que le score monte vraiment. »
:::

## Récapitulatif {#S7}

:::resume
- Fréquence : quelle part du passage ?
- Rareté : combien de doublements jusqu'au total ?
- Note : nombre fois rareté, mot par mot.
- L'index inversé évite de tout relire.
- Synonymes et fautes : le point faible.
:::

:::references
- [stanford-ir-livre] couvre : index inversé, fréquence, rareté et BM25 ; sommaire vu en extrait.
- [python-tutoriel-fr] couvre : dictionnaires, ensembles et tri ; page vue en extrait.
:::
