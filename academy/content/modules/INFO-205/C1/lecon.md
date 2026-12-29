## Cent actions, puis dix mille {#S1}

:::presentation
Deux programmes peuvent donner la même réponse, l'un en une seconde, l'autre en une semaine. Ce chapitre t'apprend à le prévoir avant de lancer le calcul, en comptant, puis à le vérifier par une mesure.
:::

:::objectifs
- Compter les opérations d'un programme.
- Prévoir ce que devient le temps quand la taille grandit.
- Retrouver une croissance à partir de quelques mesures.
- Repérer les boucles cachées dans une seule ligne.
:::

## Compter les opérations {#S2}

:::definition id=def-complexite titre="Complexité"
La complexité dit comment le nombre d'opérations grandit avec la taille $n$. Des boucles qui se suivent **s'ajoutent**, des boucles emboîtées **se multiplient**. On garde le terme qui domine, sans son facteur : $3n^2 + 50n$ s'écrit $O(n^2)$, lu « grand O de $n$ au carré ».
:::

:::point id=P1 type=nombre reponse="36"
Deux boucles emboîtées de 6 tours chacune. Combien de tours en tout ?
:::

## Quand la taille double {#S3}

:::definition id=def-croissance titre="Les croissances à connaître"
Du plus lent à grandir au plus rapide : $\log n$ (on divise à chaque tour), $n$ (une boucle), $n \log n$ (un bon tri), $n^2$ (deux boucles emboîtées), $2^n$ (tous les groupes possibles). Si $n$ double, $n^2$ est multiplié par 4.
:::

:::point id=P2 type=nombre reponse="4"
Un programme en $n^2$. La taille double. Par combien le temps est-il multiplié ?
:::

## Mesurer au lieu de deviner {#S4}

:::definition id=def-mesure titre="Le test du doublement"
On chronomètre pour $n$, puis $2n$, puis $4n$, et l'on calcule les rapports. Rapport proche de 2 : $n$. De 4 : $n^2$. De 8 : $n^3$. Presque 1 : $\log n$. Chaque mesure doit durer assez longtemps pour être fiable.
:::

:::python
```python
def compte(n):
    t = 0
    for i in range(n):
        for j in range(n):
            t += 1
    return t

print(compte(20) / compte(10))
```
:::

:::point id=P3 type=nombre reponse="4"
Un programme met 2 s pour 1 000 lignes et 8 s pour 2 000 lignes. Quel est le rapport entre les deux temps ?
:::

## Les coûts cachés {#S5}

:::definition id=def-cache titre="Boucles cachées"
Certaines lignes courtes parcourent tout : `v in liste`, `sum(x)`, `x.count(v)`, `x.insert(0, v)`. Un ensemble ou un dictionnaire trouve une valeur presque tout de suite, quelle que soit la taille.
:::

:::attention
Une ligne en $n$ placée dans une boucle de $n$ tours donne $n^2$.
:::

:::point id=P4 type=nombre reponse="500"
Une liste contient 500 valeurs. On cherche une valeur absente avec `in`. Combien de comparaisons ?
:::

## Comme un quant {#S6}

:::exemple titre="Une moyenne sur 250 jours"
Comment calculer une moyenne glissante sur 250 jours pour des années de prix ?

--- solution ---

On ne relit pas la fenêtre chaque jour. On garde la somme : le nouveau prix entre, le plus ancien sort. Deux opérations par jour, quelle que soit la fenêtre.
:::

:::methode titre="Avant d'accélérer un programme"
1. Est-il vraiment trop lent ?
2. Quelle partie prend le plus de temps ? Mesure.
3. Une boucle est-elle cachée ?
4. Un ensemble ou un dictionnaire éviterait-il une recherche ?
5. Le résultat est-il resté le même ? Relance les tests.
:::

**Ton tour.** Prends un programme que tu as écrit et compte ses tours pour 10, puis pour 1 000 lignes.

## Récapitulatif {#S7}

:::resume
- À la suite : on ajoute. Emboîtées : on multiplie.
- On garde le terme dominant.
- Doubler $n$ : $n^2$ est multiplié par 4.
- Le rapport des temps révèle la croissance.
- `in` dans une liste cache une boucle.
:::

:::references
- [python-tutoriel-fr] couvre : les listes, les ensembles et les dictionnaires.
- [mit-6-100l] couvre : l'efficacité des programmes ; en anglais.
:::
