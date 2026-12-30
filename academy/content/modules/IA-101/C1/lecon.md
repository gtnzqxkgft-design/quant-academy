## Rien que du vrai {#S1}

:::presentation
Un modèle de langage écrit la suite d'un texte. Tu vas en construire un tout petit, à la main, avec cinq phrases. Il suffit pour comprendre pourquoi une IA peut écrire une phrase fausse avec assurance, pourquoi elle change d'avis, et pourquoi une longue réponse est plus risquée qu'une courte.
:::

:::objectifs
- Calculer la chance de chaque mot suivant à partir de lectures.
- Dire ce que règle la température, et choisir la bonne pour une tâche.
- Expliquer comment une phrase fausse naît de lectures vraies.
- Estimer le risque d'erreur d'une réponse longue ou d'une suite d'étapes.
:::

## Compter les suites {#S2}

:::definition id=def-boucle titre="Écrire mot après mot"
1. Regarder le dernier mot écrit.
2. Retrouver ce qui le suivait dans les lectures.
3. Donner à chaque suite une chance : son nombre de fois, divisé par le total.
4. Choisir un mot.
5. L'ajouter, puis recommencer.
:::

Un vrai modèle tient compte de tout le texte qui précède, et il travaille par morceaux de mots, appelés **jetons**. Il ne garde pas de tableau de comptes : ses chances sortent de milliards de nombres réglés pendant son entraînement. On l'ajuste ensuite pour qu'il suive des consignes.

:::point id=P1 type=nombre reponse="30" unite="%"
Après « compte », on a lu 7 fois « courant » et 3 fois « joint ». Chance d'écrire « joint », en % ?
:::

## Choisir ou tirer au sort {#S3}

:::definition id=def-temperature titre="Température"
La température règle la part du hasard. À zéro, le modèle prend toujours le mot le plus probable. Plus elle monte, plus les mots rares ont leur chance.
:::

Beaucoup d'outils ne montrent pas ce réglage, et certains modèles ne le proposent plus. L'idée reste utile : une même demande peut donner plusieurs réponses.

:::point id=P2 type=nombre reponse="10"
Un mot a une chance de 20 %. Combien de fois sort-il, en moyenne, sur 50 essais ?
:::

## Fluide et faux {#S4}

Voici le petit modèle, en entier. Tu n'as pas besoin de comprendre chaque ligne. Lance-le, puis remplace `milan` par `séville`.

:::python
```python
import random

lu = '''rome est la capitale de l'italie .
madrid est la capitale de l'espagne .
lisbonne est la capitale du portugal .
milan est une ville d'italie .
séville est une ville d'espagne .'''

suites = {}
for phrase in lu.split('\n'):
    mots = phrase.split()
    for a, b in zip(mots, mots[1:]):
        suites.setdefault(a, []).append(b)

def ecrire(mot, h):
    phrase = [mot]
    while mot != '.':
        mot = h.choice(suites[mot])
        phrase.append(mot)
    return ' '.join(phrase)

h = random.Random(4)
for i in range(5):
    print(ecrire('milan', h))

vraie = "milan est une ville d'italie ."
n = 0
for i in range(5000):
    n = n + (ecrire('milan', h) == vraie)
print('vraies :', n, 'sur 5000')
```
:::

Aucune des cinq premières phrases n'est vraie : Milan y devient la capitale du Portugal, puis de l'Espagne. Sur 5 000 phrases, 1 018 sont vraies, soit une sur cinq, comme dans ton calcul à la main. Un vrai modèle a lu énormément plus de textes : il se trompe bien moins souvent, surtout sur ce qui est écrit partout. Mais quand un fait est rare, il comble le vide de la même façon.

:::definition id=def-hallucination titre="Hallucination"
Une hallucination est une affirmation plausible et fausse, écrite par un modèle avec la même assurance qu'une affirmation vraie.
:::

:::point id=P3 type=nombre reponse="8" unite="%"
Tu vérifies 50 réponses : 4 contiennent un fait inventé. Quelle part, en % ?
:::

## Le risque s'accumule {#S5}

:::propriete id=prop-cumul titre="Tout juste, ou presque"
Si chaque affirmation est juste avec une chance $p$, et si elles ne dépendent pas l'une de l'autre, alors $n$ affirmations sont toutes justes avec une chance $p^n$.
:::

:::demonstration de=prop-cumul
Deux affirmations sont justes ensemble avec une chance $p \times p$. Chaque affirmation de plus multiplie encore par $p$.
:::

En vrai, les erreurs se tiennent souvent : si la première étape est fausse, les suivantes le sont aussi. Le calcul donne donc un ordre de grandeur, pas une promesse.

:::point id=P4 type=nombre reponse="64" unite="%"
Deux étapes de suite, justes chacune 8 fois sur 10. Chance que tout soit juste, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Pourquoi votre IA s'est-elle trompée ? »"
La question vient d'un directeur, pas d'un informaticien.

--- solution ---

« Elle écrit la suite la plus vraisemblable, pas la plus vraie. Sur un sujet dont on parle peu, elle comble le vide avec quelque chose de crédible. Nous avons donc deux protections : elle doit citer un document, et une personne contrôle les chiffres qui comptent. Sur nos cent dernières réponses, voici combien étaient à corriger. » Tout est là : la cause, les protections, et une mesure.
:::

:::attention
Le mot « comprendre » fait débat. Ce chapitre explique comment le texte est produit. Il ne dit pas tout ce qui se passe à l'intérieur d'un grand modèle.
:::

## Récapitulatif {#S7}

:::resume
- Chance d'un mot : ses fois, sur toutes les fois.
- Température basse pour une seule bonne réponse, haute pour varier.
- Des enchaînements, pas des faits : une phrase fluide peut être fausse.
- Tout juste : on multiplie. Plus c'est long, plus c'est risqué.
- Vérifier hors de la conversation.
:::

:::references
- [cnil-ia-generative-qr] couvre : logique probabiliste, résultats inexacts mais plausibles, besoin de vérifier ; page lue en extrait.
- [arxiv-hallucinations] couvre : des erreurs naissent même de lectures sans faute, surtout sur les faits rares ; article non relu en entier, en anglais.
:::
