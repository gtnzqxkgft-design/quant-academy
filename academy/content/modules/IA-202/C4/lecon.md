## Le bon passage, sans le bon mot {#S1}

:::presentation
« Arrêter mon abonnement » et « résilier son contrat » disent la même chose sans partager un mot. Tu vas comparer des textes par leur sens : les transformer en listes de nombres, mesurer leur direction, construire un index, et reconnaître ce que cette recherche rate.
:::

:::objectifs
- Expliquer ce qu'est un *embedding*, sans jargon.
- Calculer et programmer un cosinus.
- Chiffrer la place et le coût d'un index.
- Régler un seuil sur des exemples.
:::

## Un texte devient des nombres {#S2}

:::definition id=def-embedding titre="Embedding"
Un *embedding* est une liste de nombres produite par un modèle à partir d'un texte. Tous les textes donnent une liste de même taille, et deux textes de sens voisin donnent deux listes proches.
:::

:::attention
Un nombre pris seul dans la liste ne veut rien dire de clair. Et la liste ne permet pas de relire le texte : garde toujours le passage, son document et sa page à côté.
:::

:::point id=P1 type=nombre reponse="100000" unite="nombres"
Un modèle donne 500 nombres par texte. Tu lui confies 200 passages. Combien de nombres à ranger ?
:::

## Mesurer une direction {#S3}

:::definition id=def-cosinus titre="Cosinus de deux listes"
Le cosinus de $u$ et $v$ est leur produit terme à terme, additionné, puis divisé par le produit des deux longueurs. Il vaut 1 pour deux directions identiques, et 0 pour deux directions sans rapport.
:::

:::propriete id=prop-longueur titre="La longueur ne compte pas"
Multiplier une liste par un nombre positif ne change pas son cosinus avec une autre.
:::

:::demonstration de=prop-longueur
Si chaque terme de $u$ est multiplié par $k > 0$, le produit terme à terme est multiplié par $k$. La longueur de $u$ aussi, car $\sqrt{k^2 s} = k \sqrt{s}$. Le haut et le bas de la fraction sont multipliés par le même nombre : elle ne change pas.
:::

:::point id=P2 type=nombre reponse="11"
$u = (2, 3)$ et $v = (4, 1)$. Combien vaut le produit terme à terme, additionné ?
:::

## Construire l'index {#S4}

:::methode titre="Construire un index par le sens"
1. Transforme chaque passage en liste, une seule fois.
2. Range la liste avec le texte, le document et la page.
3. Transforme la question avec le même modèle.
4. Garde les passages les plus proches, au-dessus du seuil.
:::

Les listes de ce programme sont inventées, à la main, sur trois axes : arrêter, payer, commencer. Un vrai modèle en donnerait des centaines.

:::python
```python
from math import sqrt

index = {
    'p. 7  Résilier son contrat': [9, 1, 0],
    'p. 8  Le prix est dû le premier du mois': [0, 9, 1],
    "p. 2  Abonnement : comment s'inscrire": [1, 2, 9],
}

def taille(u):
    return sqrt(sum(x * x for x in u))

def cosinus(u, v):
    return sum(a * b for a, b in zip(u, v)) / (taille(u) * taille(v))

def cherche(q, seuil):
    notes = {p: cosinus(q, v) for p, v in index.items()}
    for p in sorted(notes, key=notes.get, reverse=True):
        print('  ', f'{notes[p]:.2f}', p)
    page = max(notes, key=notes.get)
    print('   ->', page if notes[page] >= seuil else 'Je ne trouve pas.')

print('Comment arrêter mon abonnement ?')
cherche([8, 1, 2], 0.9)
print('La recette des crêpes ?')
cherche([4, 5, 4], 0.9)
```
:::

La première question trouve la page 7, sans aucun mot commun avec elle. La seconde a quand même un « plus proche passage » : seul le seuil permet de se taire.

:::point id=P3 type=nombre reponse="30" unite="passages"
Ton index contient 500 passages. Tu ajoutes un document de 30 passages, sans changer de modèle. Combien de passages transformes-tu ?
:::

## Ce que le sens rate {#S5}

:::attention
Trois points faibles : les codes et les noms propres, la négation, et les questions hors sujet, qui trouvent toujours un voisin. Un seuil se règle sur des exemples, et il est à refaire si tu changes de modèle.
:::

:::point id=P4 type=nombre reponse="2" unite="passages"
Le seuil est 0,70. Les notes sont 0,82, 0,74, 0,69 et 0,40. Combien de passages gardes-tu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment savez-vous que la recherche par le sens apporte quelque chose ? »"
On veut une mesure, pas une conviction.

--- solution ---

« Je garde vingt questions dont je connais la page. La recherche par mots en trouve treize dans ses cinq premiers résultats. J'ajoute la recherche par le sens, et je recompte sur les mêmes questions. Je regarde aussi lesquelles changent : elle gagne sur les synonymes, elle perd sur les références de produit. C'est ce qui me fait garder les deux. »
:::

## Récapitulatif {#S7}

:::resume
- Un texte devient une liste de nombres de taille fixe.
- Le cosinus compare deux directions.
- Même modèle pour la question et les passages.
- Il existe toujours un plus proche : il faut un seuil.
- Codes et négations : le point faible.
:::

:::references
- [stanford-ir-livre] couvre : comparaison de textes par leurs vecteurs et cosinus ; sommaire vu en extrait.
- [arxiv-rag] couvre : passages retrouvés dans un index de vecteurs, puis donnés à un modèle ; résumé vu en extrait.
:::
