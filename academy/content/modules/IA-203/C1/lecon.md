## Trois sur trois {#S1}

:::presentation
Trois questions réussies ne prouvent rien. Tu vas construire un vrai jeu de test : des questions du vrai usage, les cas rares et les cas sans réponse, un paquet pour régler, un autre pour juger, et un corrigé que deux personnes comprennent de la même façon.
:::

:::objectifs
- Tirer des questions de test de l'usage réel.
- Couvrir les cas fréquents, rares et sans réponse.
- Séparer ce qui sert à régler de ce qui sert à juger.
- Écrire un corrigé et mesurer l'accord de deux correcteurs.
:::

## Des questions du vrai usage {#S2}

:::definition id=def-jeu titre="Jeu de test"
Un jeu de test est une liste de questions, chacune avec sa réponse attendue, choisie pour ressembler à ce que les utilisateurs demanderont vraiment.
:::

:::attention
Celui qui a lu le document emploie les mots du document. Fais écrire au moins une partie des questions par quelqu'un qui ne l'a pas lu.
:::

:::point id=P1 type=nombre reponse="30"
60 % des vraies questions portent sur les contrats. Ton jeu de test aura 50 questions. Combien sur les contrats ?
:::

## Fréquents, rares, sans réponse {#S3}

:::definition id=def-familles titre="Couverture"
Un jeu de test couvre l'usage quand il contient les questions fréquentes, les questions rares mais graves, et des questions dont la réponse n'existe pas.
:::

:::attention
Un score général cache les petites familles. Donne toujours un score par famille, et un seuil à part pour celles où une erreur coûte cher.
:::

:::point id=P2 type=nombre reponse="12"
Un jeu de 80 questions contient 15 % de questions sans réponse. Combien cela fait-il de questions ?
:::

## Régler d'un côté, juger de l'autre {#S4}

:::definition id=def-paquets titre="Paquet de réglage, paquet de test"
Le paquet de réglage sert à essayer et à corriger, autant de fois qu'on veut. Le paquet de test ne s'ouvre qu'une fois, à la fin, pour juger.
:::

:::attention
Le meilleur de vingt réglages a toujours un peu de chance pour lui. Un paquet de test qui sert à corriger une consigne devient un paquet de réglage : il en faut un nouveau.
:::

:::point id=P3 type=nombre reponse="30"
Sur 120 questions, 75 % servent à régler. Combien en reste-t-il pour juger ?
:::

## Écrire le corrigé {#S5}

Un jeu de test tient dans une liste. Ce programme le mélange, le sépare, cherche les fuites, puis donne le score de chaque famille. Les notes sont inventées.

:::python
```python
import random

questions = [(f'q{i}', 'facile' if i % 4 else 'dure') for i in range(40)]
random.seed(3)
random.shuffle(questions)
reglage, test = questions[:28], questions[28:]
print(len(reglage), 'pour régler,', len(test), 'pour juger')
print('fuites :', [q for q in test if q in reglage])

notes = {}
for nom, famille in questions:
    juste = famille == 'facile' or nom in ('q0', 'q8', 'q20', 'q32')
    notes.setdefault(famille, []).append(juste)
for famille in sorted(notes):
    n = notes[famille]
    print(famille, sum(n), 'sur', len(n))
total = sum(sum(n) for n in notes.values())
print('ensemble', total, 'sur', len(questions))
```
:::

L'ensemble donne 34 sur 40, soit 85 %. Les questions dures, elles, sont à 4 sur 10. Les deux nombres sont vrais ; un seul dit où travailler.

:::methode titre="Une ligne de corrigé"
1. Écris la question telle qu'un utilisateur la poserait.
2. Écris la réponse attendue et la page qui la prouve.
3. Écris ce qui compte comme juste : « 90 jours » vaut-il « trois mois » ?
4. Fais noter dix réponses par une seconde personne, et règle les désaccords.
5. Date le corrigé : il vit avec le document.
:::

:::point id=P4 type=nombre reponse="90" unite="%"
Deux personnes notent les 50 mêmes réponses et sont d'accord 45 fois. Quel est leur taux d'accord ?
:::

## Comme en entretien {#S6}

:::exemple titre="« 94 %, c'est bien. Comment l'avez-vous mesuré ? »"
On te demande ta méthode, pas ton score.

--- solution ---

« J'ai réuni cent vingt questions, la plupart posées par de vraies personnes, avec des cas rares et des cas sans réponse. Deux personnes ont écrit et vérifié le corrigé. J'ai réglé l'outil sur quatre-vingt-dix questions, et je l'ai jugé une seule fois sur les trente autres. Le score de réglage était plus haut, et je vous donne les deux. Voici aussi le score de chaque famille : c'est là qu'on voit ce qu'il reste à faire. »
:::

## Récapitulatif {#S7}

:::resume
- De vraies questions, aux mêmes parts que l'usage.
- Fréquentes, rares mais graves, sans réponse.
- Un paquet pour régler, un paquet fermé pour juger.
- Un corrigé écrit avant, daté, compris pareil par deux personnes.
- Un score par famille, jamais une moyenne seule.
:::

:::references
- [arxiv-juge-llm] couvre : questions de test et notation des réponses de modèles ; résumé lu. En anglais.
:::
