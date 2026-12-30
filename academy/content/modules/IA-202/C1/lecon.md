## Le cours que personne n'a lu {#S1}

:::presentation
Un modèle ne connaît pas tes documents. Tu vas construire la chaîne qui les lit avant lui : découper, ranger, retrouver, donner, vérifier. Tu verras aussi comment trouver l'étape qui a raté, et pourquoi cette méthode réduit les inventions sans les supprimer.
:::

:::objectifs
- Décrire la chaîne complète, de la page à la réponse citée.
- Calculer ce que pèsent les passages dans une demande.
- Dire à quelle étape une mauvaise réponse est née.
- Distinguer une phrase soutenue, ajoutée ou contraire au passage.
:::

## De la page à la réponse {#S2}

:::definition id=def-chaine titre="Répondre à partir de documents"
Avant d'appeler le modèle, un programme cherche dans tes documents les passages proches de la question. Il les place dans la demande, avec leur page. Le modèle répond à partir d'eux et cite la page. On parle de RAG, de l'anglais *retrieval-augmented generation*.
:::

Deux étapes se font une fois : découper, ranger dans un index. Trois se font à chaque question : retrouver, répondre, vérifier.

:::point id=P1 type=nombre reponse="120" unite="passages"
Un cours de 40 pages est découpé en 3 passages par page. Combien de passages dans l'index ?
:::

## Ce que le modèle reçoit {#S3}

:::methode titre="Écrire la demande"
1. La consigne : répondre avec les passages, donner la page, refuser sinon.
2. Les passages, chacun précédé de sa page.
3. La question.
:::

:::point id=P2 type=nombre reponse="1180" unite="jetons"
Une consigne de 150 jetons, 5 passages de 200 jetons, une question de 30 jetons. Combien de jetons en tout ?
:::

Voici la chaîne entière, sans modèle : un index, une recherche par mots communs, et un refus quand rien ne convient.

:::python
```python
cours = {
    12: 'Quand le prix baisse, le rendement monte. Un coupon est fixe.',
    13: 'Une action est une part de société. Un dividende est possible.',
}

index = []
for page, texte in cours.items():
    for phrase in texte.split('. '):
        index.append((page, phrase.strip('.')))

def mots(texte):
    return {m.strip('.,?').lower() for m in texte.split() if len(m) > 3}

def chercher(question, combien=2):
    notes = [(len(mots(question) & mots(p)), page, p) for page, p in index]
    notes.sort(key=lambda n: -n[0])
    return [n for n in notes[:combien] if n[0] > 0]

for question in ('Que fait le rendement quand le prix baisse ?',
                 'Qui a inventé le train ?'):
    print(question)
    trouves = chercher(question)
    for note, page, phrase in trouves:
        print('  [p.', page, ']', phrase, ':', note, 'mots communs')
    if not trouves:
        print('  Je ne trouve pas.')
```
:::

La première question partage quatre mots avec un passage de la page 12. La seconde n'en partage aucun : le programme refuse, sans même appeler un modèle.

## Où est la panne ? {#S4}

:::propriete id=prop-deux-taux titre="Deux taux qui se multiplient"
Si la recherche trouve le bon passage dans une part $a$ des cas, et si la réponse est juste dans une part $b$ des cas où il est là, alors la part de réponses justes est $a \times b$, quand rien n'est juste sans le bon passage.
:::

:::demonstration de=prop-deux-taux
Sur $n$ questions, $a \times n$ ont leur passage. Parmi elles, une part $b$ reçoit une réponse juste, soit $b \times a \times n$. Les autres questions n'en donnent aucune. On divise par $n$ : il reste $a \times b$. Avec 60 % et 90 %, on obtient 54 %, même si chaque étape semble correcte.
:::

:::point id=P3 type=nombre reponse="8" unite="erreurs"
Sur 20 réponses fausses, 12 n'avaient pas reçu le bon passage. Les autres l'avaient, entier. Combien d'erreurs viennent de la réponse elle-même ?
:::

## Moins d'inventions, pas zéro {#S5}

:::attention
Une page citée n'est pas une preuve. Le modèle peut ajouter un chiffre, oublier une condition, renverser une phrase, et citer quand même la bonne page. Affiche toujours le passage à côté de la réponse.
:::

:::point id=P4 type=nombre reponse="5" unite="%"
Tu relis 80 réponses. Dans 4 d'entre elles, une phrase n'est dans aucun passage. Quel pourcentage ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre assistant se trompe une fois sur quatre. »"
La question vérifie que tu sais chercher une cause avant de changer un outil.

--- solution ---

« Je prends vingt réponses fausses. Pour chacune, je trouve la bonne page à la main, puis je regarde si elle était entière, si elle avait été envoyée, et ce que la réponse en a fait. En une matinée, je sais si le problème vient du découpage, de la recherche ou de la lecture. Je répare l'étape la plus fréquente, et je relance les mêmes questions pour vérifier que le taux baisse. »
:::

## Récapitulatif {#S7}

:::resume
- Découper, ranger, retrouver, donner, vérifier.
- Chaque passage garde sa page.
- Quelques bons passages valent mieux que beaucoup.
- Une réponse fausse : le bon passage était-il envoyé ?
- Citer n'est pas prouver.
:::

:::references
- [arxiv-rag] couvre : principe d'une réponse appuyée sur des passages retrouvés ; article vu en extrait.
- [owasp-llm] couvre : consignes cachées dans un document ; page vue en extrait.
- [python-tutoriel-fr] couvre : listes, dictionnaires et ensembles ; page vue en extrait.
:::
