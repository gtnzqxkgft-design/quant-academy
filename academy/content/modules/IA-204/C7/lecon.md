## Trois heures du matin {#S1}

:::presentation
Un agent utile agit, et certaines actions ne se reprennent pas. Tu vas décider où placer un accord humain, écrire une demande que l'on peut juger, protéger l'attention de la personne, puis assembler ton tuteur.
:::

:::objectifs
- Choisir les actions qui demandent un accord.
- Écrire une demande claire, avec sa preuve.
- Mesurer si les accords sont encore lus.
- Assembler un tuteur dont les décisions se vérifient.
:::

## Quelles actions ? {#S2}

:::propriete id=prop-accord titre="La règle de l'accord"
Une action demande un accord si elle est grave, ou si l'on ne peut pas revenir en arrière. Lire et préparer vont seuls. Une corbeille ou un délai rend une action réparable, et réduit le nombre d'accords.
:::

:::attention
La certitude annoncée par le modèle n'entre pas dans la règle.
:::

:::point id=P1 type=nombre reponse="2"
Quatre actions : lire un dossier, préparer un brouillon, payer une facture, supprimer un dossier pour toujours. Combien demandent un accord ?
:::

## Une demande qui se juge {#S3}

:::methode titre="Écrire une demande d'accord"
1. L'action, en une phrase, avec un verbe précis.
2. Ce qui change : combien, à qui.
3. La raison, avec la preuve d'origine.
4. Ce qui se passe en cas de refus.
5. Deux boutons de même taille.
:::

:::point id=P2 type=nombre reponse="2"
« Rembourser la cliente Dupré. Accepter ? » Une bonne demande dit qui, combien et pourquoi. Combien de ces informations manquent ?
:::

## L'attention s'use {#S4}

Cent demandes par jour ne sont pas lues. Garde l'accord pour ce qui est grave, laisse passer le reste, contrôle-le au hasard, et mesure l'attention avec quelques demandes fausses, sans danger.

:::point id=P3 type=nombre reponse="20"
Une personne reçoit 40 demandes par jour. Il lui faut 30 secondes pour bien lire chacune. Combien de minutes cela prend-il ?
:::

## Ton tuteur, pièce par pièce {#S5}

Voici le squelette de ton tuteur. Le code décide, et chaque décision laisse une ligne dans le journal. Le modèle n'écrira que les phrases.

:::python
```python
def maj(m, juste, a=0.3):
    return m + a * (juste - m)


def action(m):
    return 'expliquer' if m < 0.4 else 'questionner' if m < 0.8 else 'faire réviser'


notes = {'moyenne': 0.7, 'médiane': 0.2, 'écart-type': 0.35}
reponses = iter([1, 1, 0, 1, 1, 1])
journal = []

for tour in range(6):
    notion = min(notes, key=notes.get)
    avant = notes[notion]
    juste = next(reponses)
    notes[notion] = maj(avant, juste)
    journal.append((notion, action(avant), 'juste' if juste else 'faux', round(notes[notion], 2)))

for ligne in journal:
    print(*ligne, sep=' | ')
print({n: round(m, 2) for n, m in notes.items()})
```
:::

Six tours au plus, et une question après chaque action : la maîtrise ne bouge que sur une réponse.

:::attention
Les réponses d'une personne lui appartiennent. Les effacer ou les envoyer demande son accord.
:::

:::point id=P4 type=nombre reponse="2"
Sous 0,4 le tuteur explique (1), sous 0,8 il questionne (2), au-dessus il fait réviser (3). La maîtrise vaut 0,55. Quelle action choisit-il : 1, 2 ou 3 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Où est l'humain, dans votre système ? »"
La règle, la demande, la mesure.

--- solution ---

« Mon agent lit et prépare seul. Payer, envoyer, supprimer : il s'arrête et demande. La demande tient en deux lignes, avec la preuve. Au début, il y en avait cent par jour, et plus personne ne lisait. J'ai ajouté une corbeille et un délai d'envoi, et il en reste douze. Chaque semaine, je glisse une fausse demande : l'équipe en repère neuf sur dix. Si ce nombre baisse, je réduis encore. »
:::

## Récapitulatif {#S7}

:::resume
- Grave ou définitif : un accord.
- Quoi, combien, à qui, pourquoi.
- Peu de demandes, vraiment lues.
- L'attention se mesure avec de fausses demandes.
- Le code décide, le modèle écrit, le journal garde tout.
:::

:::references
- [mcp-specification] couvre : possibilité pour une personne de refuser un appel d'outil, confirmation des actions sensibles ; version du 28 juillet 2026, vue en extrait. En anglais.
- [owasp-llm] couvre : risques des applications fondées sur un modèle de langage ; liste vue en extrait. En anglais.
:::
