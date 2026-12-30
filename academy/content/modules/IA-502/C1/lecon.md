## Cinq amis en ligne {#S1}

:::presentation
Tu as construit les pièces une par une : lire, découper, chercher, rédiger, vérifier. Il reste à les brancher, et c'est là que les projets se perdent. Tu apprends à écrire ce que chaque pièce promet, à mesurer la chaîne entière, et à trouver la pièce qui casse.
:::

:::objectifs
- Écrire et vérifier le contrat d'une pièce.
- Calculer, puis mesurer, la réussite de bout en bout.
- Trouver la pièce la plus faible par remplacement.
- Mettre en place trois contrôles, à trois rythmes.
:::

## Des pièces qui se parlent {#S2}

:::definition id=def-contrat titre="Contrat d'une pièce"
Le contrat dit ce que la pièce reçoit, ce qu'elle rend, et ce qu'elle fait quand elle échoue. Deux pièces qui respectent le même contrat peuvent se remplacer.
:::

:::point id=P1 type=nombre reponse="5"
Un document de 40 pages. Le découpage promet 3 morceaux par page. Il en sort 115. Combien en manque-t-il ?
:::

## Cinq fois presque juste {#S3}

:::propriete id=prop-chaine titre="La chaîne et ses maillons"
Des pièces à la suite réussissent avec les chances $p_1, \dots, p_n$. Si leurs erreurs n'ont aucun lien, la chaîne réussit avec la chance $p_1 \times \dots \times p_n$. Dans tous les cas, elle ne fait jamais mieux que sa pièce la plus faible.
:::

:::demonstration de=prop-chaine
La chaîne réussit si toutes les pièces réussissent. Sans lien entre elles, la chance de réussir toutes à la fois est le produit des chances. Avec ou sans lien, « toutes réussissent » entraîne « la pièce $i$ réussit » : la chance de la chaîne est donc au plus $p_i$, pour chaque $i$. Si toutes les erreurs tombent sur les mêmes questions, elle vaut exactement la plus petite des chances.
:::

:::point id=P2 type=nombre reponse="0.63" forme=probabilite
La recherche trouve la bonne page 7 fois sur 10. Avec la bonne page, la rédaction est juste 9 fois sur 10. Quelle est la chance d'une réponse juste ?
:::

## Trouver la pièce faible {#S4}

Voici un moteur complet, en miniature. Un guide inventé de six pages, douze questions, trois pièces écrites à la main. Le programme remplace chaque pièce par un travail sans faute, puis répare la plus coûteuse.

:::python
```python
import re

GUIDE = """Un vélo se loue avec une carte. La première demi-heure est gratuite.
Ensuite, chaque heure coûte deux euros. Le paiement se fait en ligne.
Un vélo perdu coûte trois cents euros. Il faut prévenir dans la journée.
Le casque est conseillé à tous. Il est obligatoire avant douze ans.
Les stations ferment à minuit. Elles ouvrent à six heures.
Un remboursement se demande en ligne. La réponse arrive sous trente jours."""

TEST = [                                   # question, bonne page, mots attendus
    ('Combien coûte un vélo perdu ?', 3, 'trois cents'),
    ('À quelle heure ferment les stations ?', 5, 'minuit'),
    ('Le casque est-il obligatoire ?', 4, 'douze ans'),
    ('Combien coûte chaque heure ?', 2, 'deux euros'),
    ('Sous combien de jours arrive la réponse ?', 6, 'trente'),
    ("Quelle est l'heure de fermeture ?", 5, 'minuit'),
    ('Qui a gagné le match hier ?', None, None),         # ici, il faut refuser
    ('Quand les stations ouvrent-elles ?', 5, 'six heures'),
    ('Puis-je être remboursé en ligne ?', 6, 'demande en ligne'),
    ('Que faire si je perds mon vélo ?', 3, 'prévenir'),
    ('Peut-on louer sans carte ?', 1, 'carte'),
    ('Comment payer ?', 2, 'en ligne'),
]
VIDES = set('un une l quelle est comment le la les de du des en à se il elle que qui si je mon a avec sous'.split())

def mots(texte, n):                        # les mots utiles, coupés à n lettres
    return {m[:n] for m in re.findall(r'\w+', texte.lower()) if m not in VIDES}

def lire(texte):                           # pièce 1 : des pages numérotées depuis 1
    return dict(enumerate(texte.split('\n'), 1))

def chercher(q, pages, n):                 # pièce 2 : la page qui partage le plus de mots, ou None
    notes = {p: len(mots(q, n) & mots(t, n)) for p, t in pages.items()}
    p = max(sorted(notes), key=notes.get)
    return p if notes[p] else None

def rediger(q, texte, n):                  # pièce 3 : la phrase la plus proche de la question
    return max(texte.split('. '), key=lambda phrase: len(mots(q, n) & mots(phrase, n)))

def essai(n=99, bonne_page=False, page_entiere=False):
    pages, justes = lire(GUIDE), 0
    for q, page, attendu in TEST:
        p = page if bonne_page else chercher(q, pages, n)
        r = None if p is None else pages[p] if page_entiere else rediger(q, pages[p], n)
        justes += (r is None) if attendu is None else (p == page and attendu in r)
    return justes

print('au départ                      ', essai(), 'sur', len(TEST))
print('avec la bonne page, à la main  ', essai(bonne_page=True))
print('avec toute la page en réponse  ', essai(page_entiere=True))
print('recherche réparée (4 lettres)  ', essai(n=4))
print('recherche et rédaction réparées', essai(n=4, page_entiere=True))
```
:::

Le moteur part de 7 réponses justes sur 12. Avec la bonne page donnée à la main, il monte à 9 : la recherche coûte deux questions. Avec toute la page en réponse, il monte à 8 : le choix de la phrase en coûte une.

Couper les mots à quatre lettres rapproche « fermeture » et « ferment » : la recherche atteint alors ce que donnait la main, 9. Les deux réparations ensemble donnent 11, soit quatre questions de plus, et non trois. « Que faire si je perds mon vélo ? » butait sur les deux pièces à la fois.

Il reste « Comment payer ? » : le guide dit « paiement », et les quatre premières lettres diffèrent. C'est le prochain travail, et tu le sais grâce au test. Attention aussi à un défaut caché : répondre par la page entière fait monter le score, mais donne une réponse plus longue à lire.

:::point id=P3 type=nombre reponse="22" unite="%"
50 questions. Le moteur en réussit 24. Avec la bonne page donnée à la main, il en réussit 35. De combien de points la recherche pourrait-elle faire monter le score, en % ?
:::

## Essayer de bout en bout {#S5}

:::methode titre="Trois contrôles, trois rythmes"
1. **À chaque modification** : de petits tests, avec un faux modèle. Quelques secondes.
2. **À chaque version** : le banc d'essai, avec le vrai modèle. Quelques minutes.
3. **Chaque jour, en service** : le journal, et un échantillon relu.
:::

:::attention
Des pièces justes peuvent être mal branchées. Garde toujours un essai de bout en bout : un vrai fichier, une vraie question, et la page citée que l'on vérifie.
:::

:::point id=P4 type=nombre reponse="5" unite="minutes"
80 questions, 15 secondes chacune, 4 à la fois. Combien de minutes dure le banc d'essai ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre moteur se trompe une fois sur quatre »"
Vous avez deux semaines. Que faites-vous le premier jour ?

--- solution ---

« Je prends les réponses fausses, et j'en lis trente. Puis je fais une expérience : la bonne page donnée à la main, le reste inchangé. Si le score bondit, je travaille la recherche. S'il ne bouge pas, je regarde si la page est bien lue, puis comment la réponse est rédigée. À la fin de la journée, j'ai un petit tableau : une ligne par pièce, et ce que chacune peut rapporter. Les neuf jours suivants vont à la première ligne du tableau. »
:::

## Récapitulatif {#S7}

:::resume
- Un contrat : reçu, rendu, échec.
- La chaîne vaut au plus sa pièce la plus faible.
- On remplace une pièce à la fois pour la juger.
- Deux réparations peuvent valoir plus que leur somme.
- Un essai de bout en bout, dès le premier jour.
:::

:::references
- [google-regles-ml] couvre : mettre d'abord en place une chaîne simple et complète, puis l'améliorer. En anglais.
:::
