## Coupé au mauvais endroit {#S1}

:::presentation
Avant de chercher, il faut couper. Tu vas choisir une taille de passage par la mesure, répéter quelques mots pour ne perdre aucune phrase, couper entre deux idées plutôt qu'au milieu, et attacher à chaque passage de quoi retrouver son origine.
:::

:::objectifs
- Calculer le nombre de passages, avec ou sans mots répétés.
- Comparer plusieurs tailles sur des questions dont on connaît la page.
- Couper entre des paragraphes, et protéger un tableau.
- Garder le document, le titre, la page et la date de chaque passage.
:::

## La bonne taille {#S2}

:::definition id=def-passage titre="Passage"
Un passage est un morceau de document assez court pour être envoyé avec d'autres, et assez long pour se comprendre seul. C'est l'unité que l'on range, que l'on retrouve et que l'on cite.
:::

:::methode titre="Choisir une taille"
1. Écris vingt questions dont tu connais la page.
2. Découpe le document avec trois tailles différentes.
3. Compte les bonnes pages retrouvées pour chacune.
4. À score égal, garde la plus petite.
:::

:::point id=P1 type=nombre reponse="40" unite="passages"
Un texte de 12 000 mots est coupé en passages de 300 mots, bout à bout. Combien de passages ?
:::

## Répéter un peu {#S3}

:::definition id=def-recouvrement titre="Recouvrement"
Le recouvrement est le nombre de mots communs à deux passages voisins. Avec des passages de $t$ mots et un recouvrement de $v$ mots, chaque nouveau passage avance de $t - v$ mots.
:::

:::propriete id=prop-compte titre="Compter avec recouvrement"
Un texte de $l$ mots, coupé en passages de $t$ mots avec un recouvrement de $v$, donne $1 + \dfrac{l - t}{t - v}$ passages, si le dernier finit exactement à la fin.
:::

:::demonstration de=prop-compte
Le premier passage couvre $t$ mots. Il en reste $l - t$. Chaque passage suivant apporte $t - v$ mots nouveaux, puisque $v$ sont déjà dans le précédent. Il en faut donc $(l - t) \div (t - v)$ de plus. Si la division ne tombe pas juste, on arrondit au-dessus : le dernier passage est plus court.
:::

:::point id=P2 type=nombre reponse="150" unite="mots"
Des passages de 200 mots, dont 50 répétés. De combien de mots avance-t-on d'un passage au suivant ?
:::

## Couper au bon endroit {#S4}

Voici deux découpages du même contrat. Le premier compte les mots. Le second respecte les paragraphes, et colle à chacun son titre et sa page.

:::python
```python
pages = {
    7: 'Résilier|Le client peut résilier sans frais, sauf la première année.|Il écrit une lettre.',
    8: 'Payer|Le prix est dû le premier du mois.|Un retard coûte cinq euros.',
}

def bout_a_bout(texte, t):
    mots = texte.split()
    return [' '.join(mots[i:i + t]) for i in range(0, len(mots), t)]

print('Tous les 6 mots :')
for passage in bout_a_bout(pages[7].split('|')[1], 6):
    print('  -', passage)

print('Par paragraphe :')
for page, contenu in pages.items():
    titre, *paragraphes = contenu.split('|')
    for p in paragraphes:
        print('  -', titre, 'p.', page, ':', p)
```
:::

Le premier découpage isole « Le client peut résilier sans frais, » et perd l'exception. Le second garde la phrase entière, et « Il écrit une lettre » reste compréhensible grâce au titre « Résilier ».

:::point id=P3 type=nombre reponse="2" unite="passages"
Un tableau de 18 lignes de données. Un passage contient 10 lignes au plus, et on recopie la ligne de titres dans chacun. Combien de passages ?
:::

## Garder l'origine {#S5}

:::attention
Un numéro de page perdu au découpage ne revient jamais tout seul. Range avec chaque passage le nom du document, le titre, la page et la date. Si le passage court sur deux pages, garde les deux.
:::

:::point id=P4 type=nombre reponse="3" unite="page"
Page 1 : 400 mots. Page 2 : 500 mots. Page 3 : 450 mots. Un passage commence au mot 1 250. Sur quelle page ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quelle taille de passage choisissez-vous ? »"
On vérifie que tu mesures avant de répondre.

--- solution ---

« Je n'ai pas de nombre tout fait. J'écris vingt questions dont je connais la page, puis j'essaie 200, 400 et 800 mots. Je compte les bonnes pages retrouvées. À score égal, je garde la plus petite, qui coûte moins cher. Et je coupe entre les paragraphes, avec une taille maximum : un passage qui finit par "sauf" est dangereux, même s'il a la bonne longueur. »
:::

## Récapitulatif {#S7}

:::resume
- Un passage se comprend seul et ne parle que d'une chose.
- La taille se mesure sur des questions connues.
- Quelques mots répétés protègent les phrases coupées.
- On coupe au titre, puis au paragraphe, puis à la phrase.
- Document, titre, page et date suivent chaque passage.
:::

:::references
- [arxiv-rag] couvre : principe d'une réponse appuyée sur des passages courts ; article vu en extrait.
- [python-tutoriel-fr] couvre : tranches de liste et textes ; page vue en extrait.
:::
