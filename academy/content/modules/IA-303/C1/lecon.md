## « Il nous faut de l'IA » {#S1}

:::presentation
Beaucoup de projets d'IA meurent parce qu'ils réglaient un problème que personne n'avait. Choisir le bon travail compte plus que choisir le bon modèle. Quatre questions, une grille, et beaucoup d'écoute.
:::

:::objectifs
- Poser quatre questions à chaque idée.
- Noter des idées sans se laisser tromper par la note.
- Reconnaître un problème qui n'a pas besoin d'IA.
- Choisir un premier projet.
:::

## Quatre questions {#S2}

:::definition id=def-quatre titre="Les quatre questions"
**Fréquence** : combien de fois ce travail revient-il ? **Valeur** : que gagne-t-on à chaque fois ? **Gravité** : que se passe-t-il quand l'outil se trompe ? **Données** : a-t-on de quoi le construire, et de quoi le vérifier ?
:::

:::point id=P1 type=nombre reponse="10" unite="heures"
Une tâche revient 40 fois par jour et prend 3 minutes. Combien d'heures par semaine de 5 jours prend-elle ?
:::

## Noter pour comparer {#S3}

:::methode titre="La grille"
1. Une note de 1 à 5 pour chaque critère.
2. Un poids pour chaque critère, choisi avant de noter.
3. Une barrière : danger, ou aucune donnée, et l'idée sort.
4. On additionne, on range, et l'on discute les écarts.
:::

:::point id=P2 type=nombre reponse="19" unite="points"
Une idée a 5 en fréquence (poids 3) et 4 en données (poids 1). Quel est son total ?
:::

:::python
```python
poids = {'fréquence': 3, 'valeur': 2, 'données': 1}
idees = {
    'ranger les courriels': {'fréquence': 5, 'valeur': 3, 'données': 5, 'sécurité': 4},
    'discours du président': {'fréquence': 1, 'valeur': 3, 'données': 4, 'sécurité': 4},
    'dose de médicament': {'fréquence': 5, 'valeur': 5, 'données': 4, 'sécurité': 1},
    'résumer les avis': {'fréquence': 3, 'valeur': 4, 'données': 5, 'sécurité': 5},
}


def note(idee):
    if idee['sécurité'] == 1:
        return 0
    return sum(poids[k] * idee[k] for k in poids)


for nom in sorted(idees, key=lambda k: -note(idees[k])):
    print(note(idees[nom]), nom)

poids['fréquence'], poids['valeur'] = 1, 3
print('avec d\'autres poids :', max(idees, key=lambda k: note(idees[k])))
```
:::

Avec d'autres poids, la première place change. La grille ouvre la discussion, elle ne la ferme pas.

## Et sans IA ? {#S4}

:::attention
Compare toujours à la solution la plus simple : une règle, une page d'aide, une étape supprimée. Une IA doit faire mieux qu'elle, et assez mieux pour payer son prix.
:::

:::point id=P3 type=nombre reponse="150"
500 demandes arrivent par semaine. Une règle simple en règle 70 %. Combien en reste-t-il ?
:::

## Le premier projet {#S5}

:::definition id=def-premier titre="Un bon premier projet"
Il est petit, il revient souvent, une erreur s'y répare, et une équipe l'attend. Il tient en quelques semaines, avec un nombre à améliorer et une date.
:::

:::point id=P4 type=nombre reponse="2"
Trois idées : 1. décider seul des licenciements ; 2. proposer des réponses aux courriels, relues avant l'envoi ; 3. préparer une fusion. Quel est le numéro du meilleur premier projet ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment avez-vous choisi votre projet ? »"
L'écoute, la liste, le renoncement, le nombre.

--- solution ---

« J'ai passé une journée avec l'équipe qui répond aux clients. J'en ai tiré huit idées. Trois sont tombées tout de suite : une page de suivi réglait la plus fréquente, sans IA. J'ai noté les cinq autres avec eux. Nous avons gardé la plus petite : proposer une réponse, relue avant l'envoi. L'objectif tenait en une ligne : passer de six à trois minutes par demande avant fin mars. »
:::

## Récapitulatif {#S7}

:::resume
- Fréquence, valeur, gravité, données.
- Des poids choisis avant, une barrière pour le danger.
- La solution la plus simple d'abord.
- Un premier projet petit, fréquent, réparable, attendu.
- Un départ, une arrivée, une date.
:::

:::references
- [google-regles-ml] couvre : première règle, commencer sans apprentissage automatique quand c'est possible ; guide lu en extrait.
:::
