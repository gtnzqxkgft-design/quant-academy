## Le gâteau aux noix {#S1}

:::presentation
Un modèle ne garde rien entre deux appels. La mémoire d'un agent est donc un travail de ton programme : quoi laisser dans le message, quoi résumer, quoi ranger, quoi effacer. Tu termines avec la mémoire de ton tuteur : une maîtrise calculée sur des réponses.
:::

:::objectifs
- Séparer mémoire de travail et mémoire longue.
- Résumer sans perdre une contrainte.
- Choisir, dater et effacer une note.
- Calculer une maîtrise à partir de réponses.
:::

## Deux mémoires {#S2}

:::definition id=def-memoires titre="Mémoire de travail, mémoire longue"
La mémoire de travail est tout ce qui est écrit dans le message en cours. La mémoire longue est une base de notes, relue au début de chaque conversation par ton programme.
:::

:::attention
Une conversation fermée est perdue, sauf ce que ton programme a rangé.
:::

:::point id=P1 type=nombre reponse="15"
Le message tient en 8 000 jetons. La consigne en prend 2 000, chaque échange 400. Combien d'échanges tiennent ?
:::

## Résumer sans perdre {#S3}

:::methode titre="Résumer une longue conversation"
1. Range l'original.
2. Copie les contraintes dans une liste à part.
3. Garde intacts les derniers échanges.
4. Résume le reste, à partir de l'original.
5. Vérifie que chaque contrainte est encore présente.
:::

:::point id=P2 type=nombre reponse="85" unite="%"
Une conversation de 6 000 jetons est résumée en 900. Quelle part a été économisée, en % ?
:::

## Garder, dater, oublier {#S4}

:::propriete id=prop-note titre="Les trois questions d'une note"
Servira-t-elle plus tard ? Restera-t-elle vraie longtemps ? La personne est-elle d'accord ? Un seul non suffit pour ne pas la garder. Chaque note gardée porte une date, et peut être lue et effacée par la personne.
:::

:::attention
N'enregistre jamais un mot de passe, ni la santé de quelqu'un d'autre.
:::

:::point id=P3 type=nombre reponse="2"
Trois phrases : « je suis végétarien », « il fait beau aujourd'hui », « je parle espagnol ». Combien méritent une note pour l'an prochain ?
:::

## Une mémoire calculée {#S5}

Voici la mémoire de ton tuteur : un nombre par notion, déplacé par chaque réponse. L'ordre des réponses compte.

:::python
```python
def maj(m, juste, a=0.3):
    return m + a * (juste - m)


def choisit(m):
    if m < 0.4:
        return 'expliquer'
    if m < 0.8:
        return 'questionner'
    return 'faire réviser plus tard'


reponses = {'moyenne': [1, 1, 0, 1, 1, 1, 1], 'écart-type': [0, 1, 0, 0]}
for notion, suite in reponses.items():
    m = 0.2
    for juste in suite:
        m = maj(m, juste)
    print(notion, ':', round(m, 2), 'après', len(suite), 'réponses ->', choisit(m))
```
:::

Le départ, 0,2, et le pas, 0,3, sont des choix. Tu les régleras avec de vraies réponses : le bon réglage est celui qui prévoit le mieux la réponse suivante.

:::point id=P4 type=nombre reponse="0.58"
La maîtrise vaut 0,4. Une bonne réponse la fait avancer de 30 % du chemin qui reste jusqu'à 1. Que vaut-elle ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment votre tuteur se souvient-il de moi ? »"
Dis où c'est rangé, comment c'est calculé, comment on efface.

--- solution ---

« Le modèle ne retient rien. Mon programme garde deux choses : quelques notes que vous avez données, avec leur date, et vos réponses. Pour chaque notion, un score avance à chaque bonne réponse et recule à chaque erreur. Sous 0,4 le tuteur explique, sous 0,8 il questionne, au-dessus il programme une révision. Vous pouvez voir chaque score, son calcul, et tout effacer d'un geste. »
:::

## Récapitulatif {#S7}

:::resume
- Le modèle ne retient rien : ton programme range.
- Les contraintes à part, jamais résumées.
- On résume l'original, pas un résumé.
- Une note : utile, durable, permise, datée.
- La maîtrise se calcule sur des réponses.
:::

:::references
- [arxiv-react] couvre : la suite d'actions et de résultats qu'un agent relit à chaque tour ; résumé de l'article vu en extrait. En anglais.
- [owasp-llm] couvre : texte piégé qui entre dans ce que lit un modèle ; liste vue en extrait. En anglais.
:::
