## Une ligne que personne n'a demandée {#S1}

:::presentation
Une IA modifie ton programme en quelques secondes, et t'annonce que tout va bien. Ton travail est de vérifier ce qui a vraiment bougé. Tu vas lire un différentiel, séparer ce que tu as demandé du reste, prévoir l'effet de chaque ligne, puis décider.
:::

:::objectifs
- Lire un différentiel et écrire la nouvelle version.
- Repérer une ligne que tu n'as pas demandée.
- Trouver une entrée où les deux versions répondent autrement.
- Accepter, refuser ou revenir en arrière, avec une raison.
:::

## Lire les signes {#S2}

:::definition id=def-diff titre="Différentiel"
Un différentiel montre le passage d'une version à la suivante, ligne par ligne. `-` marque une ligne enlevée, `+` une ligne ajoutée. Une ligne sans signe n'a pas changé.
:::

Une ligne modifiée n'a pas de signe à elle : elle apparaît comme une ligne enlevée, suivie d'une ligne ajoutée.

:::point id=P1 type=nombre reponse="15" unite="€"
La ligne `- return m * 0.02` est remplacée par `+ return m * 0.03`. Que renvoie la fonction pour `m = 500` ?
:::

## Demandé, ou en trop {#S3}

:::methode titre="Trier un différentiel"
1. Relis ta demande, en une phrase.
2. Marque chaque ligne changée : demandée, ou en trop.
3. Pour une ligne en trop, cherche son effet sur le résultat.
4. Renvoie la demande si le tri te prend plus de quelques minutes.
:::

:::point id=P2 type=nombre reponse="7" unite="lignes"
Ta demande devait changer 2 lignes. Le différentiel en change 9. Combien de lignes dois-tu te faire expliquer ?
:::

## Ce qui change pour de vrai {#S4}

:::definition id=def-temoin titre="Entrée témoin"
Une entrée témoin est une entrée pour laquelle l'ancienne et la nouvelle version donnent deux résultats différents. Si tu n'en trouves aucune, le changement est peut-être sans effet, ou tu n'as pas encore cherché au bon endroit.
:::

La machine peut chercher à ta place. Voici deux versions d'un même tarif, comparées sur tous les paniers de 0 à 200 € :

:::python
```python
def avant(p):
    # 10 € de remise au-dessus de 100 €
    if p > 100:
        return p - 10
    return p

def apres(p):
    # la version proposée par l'IA
    if p >= 100:
        return p - 10
    return p

temoins = []
for p in range(201):
    if avant(p) != apres(p):
        temoins.append(p)

print('paniers comparés :', 201)
print('paniers témoins :', temoins)
for p in temoins:
    print(p, '€ : avant', avant(p), ', après', apres(p))
```
:::

Sur 201 paniers, un seul paie un autre prix : celui de 100 €. Change maintenant `p - 10` en `p * 0.9` dans la deuxième version, et relance. La liste des témoins devient très longue : c'est un autre tarif.

:::point id=P3 type=nombre reponse="5"
Une version calcule `(x + 5) * 2`. La nouvelle calcule `x * 2 + 5`. Pour `x = 10`, de combien le résultat baisse-t-il ?
:::

## Accepter, refuser, revenir {#S5}

:::propriete id=prop-suspect titre="Les lignes suspectes"
Si tous les essais passaient avant un changement, et qu'un essai échoue après, alors le changement a révélé ou causé la panne : on commence par fouiller ses lignes.
:::

:::demonstration de=prop-suspect
Entre les deux essais, rien d'autre n'a bougé : mêmes entrées, même machine, mêmes autres lignes. Seul le changement distingue les deux situations. Le défaut peut être dans ses lignes, ou dans une ligne plus ancienne que ce changement utilise pour la première fois : d'où « révélé ou causé ».
:::

Cela suppose que le programme donne toujours le même résultat pour la même entrée. S'il dépend de l'heure, d'internet ou du hasard, relance l'essai avant d'accuser quelqu'un.

:::point id=P4 type=nombre reponse="10" unite="lignes"
Trois changements de 10 lignes sont essayés un par un. Les deux premiers passent, le troisième échoue. Combien de lignes fouilles-tu d'abord ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Que regardez-vous en premier dans un changement ? »"
On te tend un différentiel de douze lignes. Réponds en quatre phrases.

--- solution ---

« Je relis d'abord la demande, pour savoir ce que je dois trouver. Ensuite je cherche ce qui n'était pas demandé, surtout dans les prix, les droits d'accès et les suppressions. Puis je choisis une entrée au bord, et je calcule les deux résultats. Si je ne trouve pas pourquoi une ligne est là, je la fais expliquer avant d'accepter. » Quatre gestes, dans l'ordre, et chacun se vérifie.
:::

:::attention
Une IA qui explique son propre code peut se tromper avec assurance. Son explication t'aide à chercher ; seul un essai prouve quelque chose.
:::

## Récapitulatif {#S7}

:::resume
- `-` part, `+` arrive, sans signe ne bouge pas.
- Tout ce qui n'est pas demandé s'explique, ou se refuse.
- Cherche l'entrée où les deux versions diffèrent.
- Un changement, un essai, une version enregistrée.
- Accepter, c'est signer.
:::

:::references
- [python-tutoriel-fr] couvre : fonctions, conditions et boucles utilisées dans les programmes ; page lue en extrait.
:::
