## La bonne page, la mauvaise phrase {#S1}

:::presentation
Une réponse avec une page citée a l'air sérieuse. Tu vas vérifier qu'elle l'est : comparer chaque extrait à la page, refuser quand rien ne prouve la réponse, te méfier des documents qui donnent des ordres, puis assembler la deuxième pièce de ton moteur.
:::

:::objectifs
- Vérifier une citation par programme.
- Mesurer les bonnes réponses et les bons refus, séparément.
- Limiter les dégâts d'un document piégé.
- Assembler un moteur qui cite, ou qui se tait.
:::

## Vérifier une citation {#S2}

:::definition id=def-exacte titre="Citation exacte"
Une citation est exacte quand son extrait se trouve mot pour mot dans la page qu'elle indique, aux espaces et aux majuscules près.
:::

:::attention
Exact ne veut pas dire fidèle. « Le client peut résilier sans frais » peut être copié sans erreur, juste avant « sauf la première année ». Affiche toujours la phrase entière autour de l'extrait.
:::

:::point id=P1 type=nombre reponse="80" unite="%"
Sur 45 citations, 36 sont exactes. Quel est le taux de citations exactes ?
:::

## Savoir se taire {#S3}

:::definition id=def-refus titre="Bon refus, refus de trop, invention"
Quand la réponse n'est pas dans les documents, se taire est un bon refus et répondre est une invention. Quand elle y est, se taire est un refus de trop.
:::

:::methode titre="Deux barrières"
1. Avant le modèle : refuse si aucun passage n'atteint le seuil.
2. Après le modèle : retire chaque phrase dont l'extrait n'est pas dans la page.
3. S'il ne reste aucune phrase, affiche un refus, avec les pages consultées.
:::

:::point id=P2 type=nombre reponse="85" unite="%"
Sur 20 questions sans réponse, l'assistant en refuse 17. Quel est son taux de bons refus ?
:::

## Un document qui donne des ordres {#S4}

:::definition id=def-injection titre="Injection de consigne"
Une injection de consigne est un texte, placé dans un document ou un message, qui cherche à faire obéir le modèle à la place du développeur.
:::

:::attention
Aucune phrase de consigne ne l'empêche à coup sûr. Entoure les passages de balises, détecte ce que tu peux, et surtout : ne donne à l'assistant aucun pouvoir d'agir sans l'accord d'une personne.
:::

:::point id=P3 type=nombre reponse="1,5" unite="%"
Sur 200 documents reçus, 3 contiennent une phrase suspecte. Quelle part cela fait-il ?
:::

## La deuxième pièce du moteur {#S5}

Le moteur entier, en petit. Le modèle est faux : il rend trois brouillons écrits à la main, dont deux mauvais. Tout le reste est du vrai code.

:::python
```python
pages = {
    7: 'Le client peut résilier sans frais, sauf la première année.',
    8: 'Le prix est dû le premier du mois.',
}

def faux_modele(question):
    if 'résilier' in question:
        return [('Oui, sauf la première année.', 7, 'sauf la première année'),
                ('Il faut une lettre recommandée.', 7, 'lettre recommandée')]
    return [('Le délai est de dix jours.', 8, 'dix jours')]

def cherche(question):
    mots = [m for m in question.lower().split() if len(m) > 3]
    return [n for n, t in pages.items() if any(m in t.lower() for m in mots)]

def repond(question):
    if not cherche(question):
        return 'Je ne trouve pas. (aucun passage)'
    prouve = [f'{t} [p. {n}]' for t, n, extrait in faux_modele(question)
              if extrait in pages[n]]
    return ' '.join(prouve) or 'Je ne trouve pas. (aucune preuve)'

for q in ('Peut-on résilier ?', 'Quel délai pour le prix ?', 'Où déjeuner ?'):
    print(q, '->', repond(q))
```
:::

La première réponse perd sa phrase sans preuve. La deuxième est refusée après le modèle, la troisième avant : elle ne coûte rien.

:::point id=P4 type=nombre reponse="82,5" unite="%"
Sur 40 questions, 30 ont une réponse et 10 n'en ont pas. L'assistant donne 24 bonnes réponses et 9 bons refus. Quel est son taux de réussite ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Pourquoi devrais-je croire votre assistant ? »"
On attend des preuves, pas des promesses.

--- solution ---

« Vous n'avez pas à le croire. Chaque phrase porte un extrait et une page, et mon programme vérifie que l'extrait s'y trouve avant de l'afficher. S'il ne reste rien de prouvé, l'assistant le dit. Je mesure deux nombres à chaque changement : les bonnes réponses, et les bons refus sur des questions sans réponse. Et je peux vous montrer mes trois derniers échecs, avec leur cause. »
:::

## Récapitulatif {#S7}

:::resume
- Un extrait se compare à la page, par programme.
- Exact ne veut pas dire fidèle : montre la phrase entière.
- Deux nombres : bonnes réponses, bons refus.
- Un document reste une donnée, jamais un ordre.
- Pas de preuve, pas de réponse.
:::

:::references
- [owasp-llm] couvre : injection de consigne, premier risque de la liste ; page vue en extrait.
- [arxiv-rag] couvre : réponse écrite à partir de passages retrouvés ; résumé vu en extrait.
- [python-tutoriel-fr] couvre : recherche d'un texte dans un autre ; page vue en extrait.
:::
