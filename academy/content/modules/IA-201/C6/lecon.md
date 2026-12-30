## Quarante endroits {#S1}

:::presentation
Les modèles se remplacent, changent de prix ou disparaissent. Ton programme, lui, doit durer. Tu vas mettre tous les appels derrière une seule fonction, tester sans réseau avec un faux modèle, comparer deux modèles honnêtement, et basculer par petites parts avec un retour possible.
:::

:::objectifs
- Isoler les appels derrière une seule fonction.
- Tester son code avec un faux modèle, bons et mauvais jours compris.
- Comparer deux modèles sur les mêmes cas : qualité, coût, durée.
- Basculer progressivement, avec une règle de retour écrite d'avance.
:::

## La porte unique {#S2}

:::definition id=def-porte titre="Porte unique"
La porte unique est la seule fonction du programme qui appelle un modèle. Elle traduit les messages au format du fournisseur, gère délais et essais, tient le journal, et rend toujours la même forme de réponse.
:::

:::point id=P1 type=nombre reponse="9" unite="branchements"
Six programmes utilisent trois fournisseurs. Avec une porte commune entre eux, combien de branchements faut-il écrire ?
:::

Le principe tient en quelques lignes, parce qu'en Python une fonction se range dans un dictionnaire :

:::python
```python
journal = []

def modele_a(question):                      # deux faux modèles, deux formats
    return {'texte': 'Paris', 'jetons': 12}

def modele_b(question):
    return {'contenu': 'Paris.', 'usage': {'total': 9}}

def porte_a(question):
    r = modele_a(question)
    return r['texte'], r['jetons']

def porte_b(question):
    r = modele_b(question)
    return r['contenu'], r['usage']['total']

PORTES = {'a': porte_a, 'b': porte_b}

def demander(question, choix='a'):
    texte, jetons = PORTES[choix](question)
    journal.append((choix, jetons))
    return texte.strip(' .')

print(demander('Capitale de la France ?'))
print(demander('Capitale de la France ?', choix='b'))
print(journal)
```
:::

Les deux fournisseurs ne rangent pas leur réponse au même endroit. L'application reçoit pourtant deux fois la même chose, et le journal compte les jetons des deux côtés.

## Le faux modèle {#S3}

:::definition id=def-faux titre="Faux modèle"
Un faux modèle est une fonction qui prend une question et rend une réponse écrite d'avance. Il est rapide, gratuit, et donne toujours le même résultat. Il vérifie ton code, jamais la qualité d'un vrai modèle.
:::

:::point id=P2 type=nombre reponse="5" unite="minutes"
Tu lances 150 essais sur le vrai modèle, 2 secondes chacun, l'un après l'autre. Combien de minutes attends-tu ?
:::

## Le même examen {#S4}

:::methode titre="Comparer deux modèles"
1. Réunis des cas réels, avec la réponse attendue.
2. Fais passer les mêmes cas aux deux modèles, avec la même façon de noter.
3. Compare la qualité, le coût, la durée.
4. Lis les cas que l'ancien réussit et que le nouveau rate.
5. Si l'écart tient à quelques cas, ajoute des cas avant de conclure.
:::

:::point id=P3 type=nombre reponse="7" unite="points"
Sur les mêmes 200 cas, A en réussit 150 et B en réussit 164. Quel est l'écart, en points de pourcentage ?
:::

## Par petites parts {#S5}

:::propriete id=prop-paliers titre="Voir un défaut rare"
Un défaut qui touche une demande sur $k$ apparaît en moyenne une fois toutes les $k$ demandes. Pour espérer l'observer plusieurs fois, il faut donc plusieurs fois $k$ demandes.
:::

:::demonstration de=prop-paliers
Sur $n$ demandes, chacune touchée avec une probabilité $1/k$, le nombre moyen de cas est $n \times 1/k$. Il vaut 1 pour $n = k$, et 3 pour $n = 3k$. C'est une moyenne : même avec $n = k$, il arrive souvent de ne rien voir.
:::

:::point id=P4 type=nombre reponse="150" unite="demandes"
Tu reçois 3 000 demandes par jour. Tu en envoies 5 % au nouveau modèle. Combien en reçoit-il par jour ?
:::

:::attention
Écris la règle de retour en arrière avant de commencer : à partir de combien de demandes, et pour quel taux d'échecs, tu reviens à l'ancien modèle.
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre fournisseur double ses prix demain. Que faites-vous ? »"
On veut voir un plan, pas de la panique.

--- solution ---

« Tous nos appels passent par une seule fonction, donc le changement est petit. Aujourd'hui, je calcule l'effet sur la facture. Cette semaine, je fais passer nos cas de référence à deux autres modèles, et je compare qualité, coût et durée. Si l'un convient, je lui envoie une petite part des demandes, avec une règle de retour écrite. En attendant, je réduis ce qui pèse le plus : l'historique et les questions répétées. »
:::

## Récapitulatif {#S7}

:::resume
- Une seule fonction appelle le modèle.
- Faux modèle : il vérifie le code, pannes comprises.
- Mêmes cas, même note, puis coût et durée.
- Petite part d'abord, règle de retour écrite.
- Garde l'ancien quelques jours.
:::

:::references
- [python-tutoriel-fr] couvre : fonctions et dictionnaires ; page vue en extrait.
- [doc-claude-messages] couvre : forme d'un échange avec un modèle ; page vue en extrait.
- [doc-mistral-conversation] couvre : forme d'un échange chez un autre fournisseur ; page vue en extrait.
:::
