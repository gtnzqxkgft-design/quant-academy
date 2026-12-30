## Un essai qui dit toujours oui {#S1}

:::presentation
Quand une IA écrit le code, ta valeur est de savoir s'il est juste. Tu vas écrire les réponses attendues avant le code, choisir les entrées qui démasquent une erreur, repérer les essais qui ne prouvent rien, et vérifier un résultat que tu ne sais pas calculer.
:::

:::objectifs
- Écrire un essai : une entrée, une réponse attendue.
- Choisir trois essais qui séparent un bon code d'un mauvais.
- Repérer un essai qui ne peut pas échouer.
- Vérifier une propriété quand la réponse exacte est inconnue.
:::

## Une entrée, une réponse {#S2}

:::definition id=def-essai titre="Essai"
Un essai, ou test, est une entrée, une réponse attendue calculée sans le code, et une comparaison. En Python, `assert f(4) == 8` ne fait rien si c'est vrai, et arrête le programme si c'est faux.
:::

L'ordre compte. Écrite avant le code, la réponse vient de ta consigne. Écrite après, elle vient souvent du code lui-même, et l'essai ne protège plus rien.

:::point id=P1 type=nombre reponse="10"
`g(x)` doit renvoyer le carré de `x`, plus 1. Quelle réponse attendue écris-tu pour `g(3)` ?
:::

## Les essais qui démasquent {#S3}

:::definition id=def-demasquer titre="Démasquer"
Un essai démasque un code faux quand ce code donne une autre réponse que celle attendue. Un essai que le code faux réussit aussi n'apprend rien sur cette erreur.
:::

:::methode titre="Choisir ses essais"
1. Un cas banal, pour vérifier que l'idée est bonne.
2. Un cas pour chaque chemin du programme.
3. Les bords : vide, un seul, juste au seuil, négatif.
4. Une erreur que tu imagines, et l'entrée qui la montrerait.
:::

:::point id=P2 type=nombre reponse="0.125"
Un code est faux une fois sur deux, au hasard des entrées. Tu fais 3 essais au hasard. Quelle est la chance que l'erreur échappe aux trois ? Écris un nombre entre 0 et 1.
:::

## Les essais vides {#S4}

:::propriete id=prop-vide titre="Un essai doit pouvoir échouer"
Si un essai passe quel que soit le code, alors sa réussite n'apporte aucune information sur ton code.
:::

:::demonstration de=prop-vide
Prends un code juste et un code faux. L'essai passe avec les deux. En voyant « réussi », tu ne peux donc pas dire lequel tu as sous les yeux : tu en sais autant qu'avant de le lancer.
:::

Pour noter tes essais, casse le code exprès et regarde s'ils s'en aperçoivent :

:::python
```python
def mediane(l):
    l = sorted(l)
    n = len(l)
    if n % 2 == 1:
        return l[n // 2]
    return (l[n // 2 - 1] + l[n // 2]) / 2

# deux versions cassées exprès
def sans_ranger(l):
    n = len(l)
    if n % 2 == 1:
        return l[n // 2]
    return (l[n // 2 - 1] + l[n // 2]) / 2

def sans_le_cas_pair(l):
    return sorted(l)[len(l) // 2]

essais = [
    ([1, 2, 3], 2),
    ([5], 5),
    ([4, 4], 4),
]

for f in [mediane, sans_ranger, sans_le_cas_pair]:
    n = 0
    for entree, attendu in essais:
        if f(entree) == attendu:
            n = n + 1
    print(f.__name__, ':', n, 'essais réussis sur', len(essais))
```
:::

Les deux versions cassées réussissent tout : ces trois essais ne voient rien. Ajoute `([9, 1, 2], 2)` et `([1, 3], 2)` à la liste, puis relance. Chacun des deux nouveaux essais attrape une version.

:::point id=P3 type=nombre reponse="75" unite="%"
Tu casses un code de 8 façons. Tes essais en attrapent 6. Quelle part, en % ?
:::

## Vérifier sans connaître la réponse {#S5}

:::definition id=def-propriete titre="Propriété"
Une propriété est une phrase vraie pour toutes les entrées permises. On peut la vérifier sans connaître la réponse exacte : « rien n'est perdu », « le retour annule l'aller », « le double donne le double ».
:::

Une propriété vraie ne prouve pas que le résultat est juste : une liste vide est bien rangée. On en vérifie donc plusieurs, et on garde quelques réponses calculées à la main.

:::point id=P4 type=nombre reponse="11"
`chiffrer` ajoute 3. `dechiffrer` retire 2. Que donne `dechiffrer(chiffrer(10))` ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Testez cette fonction, là, au tableau »"
La fonction `partage(total, n)` divise une somme entre `n` personnes. Donne tes essais en une minute.

--- solution ---

« Un cas banal : 90 entre 3, j'attends 30. Un cas qui ne tombe pas juste : 100 entre 3 ; je demande d'abord quelle règle d'arrondi vous voulez. Les bords : une seule personne, puis zéro personne, où il faut un message clair. Enfin une propriété, vraie pour tout le monde : la somme des parts redonne le total. » Tu as posé une question, donné trois réponses attendues et une propriété.
:::

:::attention
Sur ordinateur, les équipes utilisent souvent un outil comme `pytest`, qui trouve et lance tous les essais d'un projet. Le nom change, le travail reste le même : choisir l'entrée, et connaître la réponse.
:::

## Récapitulatif {#S7}

:::resume
- La réponse attendue vient de toi, avant le code.
- Un essai qui n'a jamais échoué est suspect.
- Un bord vaut mieux que vingt cas au hasard.
- Casse ton code pour noter tes essais.
- Sans réponse connue, vérifie une propriété.
:::

:::references
- [python-tutoriel-fr] couvre : exceptions, bloc try et except, contrôle qualité ; page lue en extrait.
:::
