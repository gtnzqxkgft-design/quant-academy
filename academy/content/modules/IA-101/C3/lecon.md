## Deviner sans explication {#S1}

:::presentation
Certaines règles sont pénibles à expliquer et faciles à montrer. Tu vas apprendre à guider une IA par des exemples, à les choisir sans la tromper, à imposer un format que l'on contrôle en comptant, puis à découper un gros travail en morceaux que quelqu'un relit vraiment.
:::

:::objectifs
- Remplacer une longue explication par deux ou trois exemples.
- Choisir des exemples qui couvrent les cas difficiles, et garder d'autres cas pour le test.
- Imposer un format et repérer les lignes qui ne le respectent pas.
- Découper un travail là où un contrôle est possible.
:::

## Montrer plutôt qu'expliquer {#S2}

:::definition id=def-exemple titre="Exemple dans une demande"
Un exemple est une entrée avec la sortie que tu attends. Le modèle continue le motif qu'il voit. Rien n'est appris pour la fois suivante : il faut le redonner à chaque demande.
:::

Un exemple montre en une ligne ce qu'une consigne mettrait cinq lignes à dire : l'ordre des mots, la longueur, le ton, la ponctuation. Il allonge en revanche la demande, donc son temps de lecture et son prix.

:::point id=P1 type=nombre reponse="160"
Une consigne de 80 mots, plus 4 exemples de 20 mots. Longueur totale, en mots ?
:::

## Choisir ses exemples {#S3}

:::definition id=met-exemples titre="Des exemples honnêtes"
1. Rassembler de vrais cas, avec leur bonne réponse relue par quelqu'un.
2. En montrer peu : chaque réponse possible au moins une fois, et le cas qui fait hésiter.
3. Garder à peu près les proportions de la réalité.
4. Tester sur des cas jamais montrés.
5. Ajouter un exemple seulement quand un cas rate.
:::

:::point id=P2 type=nombre reponse="70" unite="%"
Tu testes 12 cas : 9 réussis. Mais 2 d'entre eux, réussis, étaient déjà des exemples de ta demande. Score sur les nouveaux cas, en % ?
:::

## Un format que l'on contrôle {#S4}

Voici le filtre que beaucoup d'équipes placent derrière une IA. Il ne lit pas le sens. Il refuse ce qui n'a pas la bonne forme. Lance-le, puis ajoute une ligne à toi :

:::python
```python
recu = '''Durand ; Lyon ; 120
Petit ; Lille
Roux ; Nice ; 80
Blanc ; Metz ; environ 50'''

bonnes = []
refusees = []
for ligne in recu.split('\n'):
    cases = [c.strip() for c in ligne.split(';')]
    if len(cases) != 3:
        refusees.append((ligne, 'nombre de cases'))
    elif not cases[2].isdigit():
        refusees.append((ligne, 'montant'))
    else:
        bonnes.append(cases)

print('acceptées :', len(bonnes))
print('total :', sum(int(c[2]) for c in bonnes))
for ligne, raison in refusees:
    print('refusée,', raison, ':', ligne)
```
:::

Deux lignes acceptées, pour un total de 200. Deux refusées, chacune avec sa raison : il manque une case à la deuxième, et « environ 50 » n'est pas un nombre. Tu sais exactement quoi redemander.

:::point id=P3 type=nombre reponse="40"
Un tableau de 8 lignes et 5 colonnes. Combien de cases à contrôler ?
:::

## Découper et délimiter {#S5}

:::methode titre="Où couper"
1. Séparer ce qui se vérifie (des chiffres, des citations) de ce qui se rédige.
2. Donner des lots assez petits pour que tu relises chaque réponse.
3. Marquer le début et la fin de chaque document collé.
4. Contrôler entre deux étapes, pas seulement à la fin.
:::

:::definition id=def-injection titre="Injection"
Une injection est un ordre caché dans un texte que l'IA doit lire : un courriel, une page web, un document. Le modèle reçoit ta consigne et ce texte ensemble, et il peut les confondre.
:::

Aucune formule ne supprime ce risque. La protection la plus sûre est de ne pas laisser une IA agir seule à partir d'un texte venu de l'extérieur.

:::point id=P4 type=nombre reponse="10"
100 pages, par lots de 20. Tu relis chaque réponse en 2 minutes. Combien de minutes de relecture ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment traiteriez-vous 300 pages de contrats ? »"
On cherche quelqu'un qui livre un résultat contrôlé, pas quelqu'un qui aime les outils.

--- solution ---

« D'abord, je vérifie que j'ai le droit d'envoyer ces contrats à l'outil. Ensuite, je teste ma demande sur dix contrats dont je connais la réponse. Je travaille par lots, avec un format fixe : clause, page, citation exacte. Un petit programme refuse les lignes incomplètes. Une personne ouvre les pages citées pour les clauses qui engagent de l'argent, et un échantillon au hasard pour le reste. Je donne enfin le taux d'erreur trouvé. » Droit, test, format, contrôle, mesure.
:::

:::attention
Un bon score sur vingt messages reste un petit test. Il t'aide à comparer deux versions. Il ne garantit rien sur des milliers de messages.
:::

## Récapitulatif {#S7}

:::resume
- Un exemple montre une règle difficile à dire.
- Chaque réponse possible, plus le cas qui fait hésiter.
- Jamais les mêmes cas pour montrer et pour tester.
- Un format fixe se contrôle en comptant ; le contenu, en ouvrant la source.
- Couper là où l'on peut contrôler.
:::

:::references
- [owasp-llm] couvre : injection de consignes dans un texte lu par un modèle ; guide non relu en détail, en anglais.
:::
