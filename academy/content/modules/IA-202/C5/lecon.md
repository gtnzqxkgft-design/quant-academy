## Deux avis, une seule réponse {#S1}

:::presentation
Tu as deux moteurs, et ils ne se trompent pas aux mêmes endroits. Tu vas réunir leurs résultats, faire relire les meilleurs par un modèle plus attentif, puis choisir les quelques passages qui partent vraiment au modèle. À chaque étape, tu mesures ce qu'elle apporte et ce qu'elle coûte.
:::

:::objectifs
- Mettre deux notes sur la même échelle.
- Fusionner deux classements par les rangs.
- Placer une seconde lecture au bon endroit.
- Choisir les passages : droits, doublons, place, équilibre.
:::

## Deux moteurs, deux échelles {#S2}

:::methode titre="Ramener entre 0 et 1"
1. Repère la plus petite note $a$ et la plus grande $b$.
2. Remplace chaque note $x$ par $\dfrac{x - a}{b - a}$.
3. Vérifie le seuil avant : après, le meilleur vaut toujours 1.
:::

:::point id=P1 type=nombre reponse="0,5"
Les notes vont de 4 à 20. Que devient la note 12, ramenée entre 0 et 1 ?
:::

## Fusionner par les rangs {#S3}

:::definition id=def-rrf titre="Fusion par les rangs"
Chaque passage reçoit, pour chaque liste où il apparaît au rang $r$, une part $\dfrac{1}{c + r}$, où $c$ est un nombre fixé, souvent 60. Son total est la somme de ses parts.
:::

:::propriete id=prop-deux titre="Deux listes valent mieux qu'une"
Avec $c = 60$, un passage présent dans les 60 premiers des deux listes bat tout passage présent dans une seule.
:::

:::demonstration de=prop-deux
La meilleure note possible avec une seule liste est $\dfrac{1}{61}$. Un passage de rang au plus 60 dans les deux listes reçoit au moins $\dfrac{1}{120} + \dfrac{1}{120} = \dfrac{1}{60}$, ce qui est plus grand que $\dfrac{1}{61}$.
:::

:::point id=P2 type=nombre reponse="0,3"
Avec la règle $\dfrac{1}{4 + r}$, un passage est 1er par mots et 6e par le sens. Quel est son total ?
:::

## Relire les meilleurs {#S4}

:::definition id=def-relecture titre="Reclassement"
Reclasser, c'est faire lire la question et chaque passage trouvé à un second modèle, plus précis et plus lent, puis trier selon son avis. On ne reclasse que les premiers résultats.
:::

:::attention
Reclasser ne trouve rien de nouveau. Si la bonne page n'est pas dans les passages relus, elle ne reviendra pas.
:::

:::point id=P3 type=nombre reponse="200" unite="ms"
Tu relis 40 passages, à 5 ms chacun. Combien de temps ajoutes-tu ?
:::

## Choisir les passages envoyés {#S5}

Un programme complet, avec des classements inventés. Il retire les documents interdits, fusionne, puis garde deux passages au plus par document.

:::python
```python
mots = ['A p.3', 'A p.4', 'Direction p.1', 'A p.9', 'B p.2']
sens = ['Direction p.1', 'B p.2', 'A p.3', 'B p.6', 'A p.4']
interdits = {'Direction'}

def document(p):
    return p.split()[0]

def fusion(listes, c=60):
    s = {}
    for liste in listes:
        permis = [p for p in liste if document(p) not in interdits]
        for r, p in enumerate(permis, start=1):
            s[p] = s.get(p, 0) + 1 / (c + r)
    return sorted(s, key=s.get, reverse=True)

def equilibre(passages, n, par_document=2):
    r, compte = [], {}
    for p in passages:
        d = document(p)
        if compte.get(d, 0) < par_document and len(r) < n:
            r.append(p)
            compte[d] = compte.get(d, 0) + 1
    return r

print('fusion :', fusion([mots, sens]))
print('envoyés :', equilibre(fusion([mots, sens]), 4))
```
:::

Le document « Direction » était premier par le sens : il disparaît avant tout calcul. Les passages présents dans les deux listes passent devant ceux d'une seule.

:::point id=P4 type=nombre reponse="5" unite="passages"
Ta demande peut contenir 3 000 jetons. La consigne et la question en prennent 500. Combien de passages de 500 jetons y tiennent ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre assistant répond mal une fois sur cinq. Par où commencez-vous ? »"
On veut un diagnostic, pas une liste d'outils.

--- solution ---

« Je prends les échecs un par un, et je regarde où la bonne page s'est perdue. Absente des cinquante premiers : c'est la recherche. Présente mais trop bas : c'est le classement, et une seconde lecture peut aider. Envoyée au modèle, mais mal utilisée : c'est la consigne. Je répare la cause la plus fréquente, une seule à la fois, et je recompte sur les mêmes questions. »
:::

## Récapitulatif {#S7}

:::resume
- Deux échelles : ramène, ou garde les rangs.
- Présent dans les deux listes : bon signe.
- Large et rapide d'abord, précis et lent ensuite.
- Droits avant la recherche, doublons après.
- Une brique à la fois, mesurée.
:::

:::references
- [cormack-rrf] couvre : fusion de classements par l'inverse du rang ; résumé vu en extrait.
- [stanford-ir-livre] couvre : combinaison de signaux et mesure d'un classement ; sommaire vu en extrait.
:::
