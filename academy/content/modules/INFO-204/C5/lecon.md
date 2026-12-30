## Un seul prix {#S1}

:::presentation
Tout le monde écrit des erreurs. Ce qui distingue un bon programmeur, c'est le temps qu'il met à les trouver, et le fait qu'elles ne reviennent pas. Ce chapitre donne une méthode en quatre temps : refaire l'erreur, couper le problème en deux, faire la liste des bords, puis corriger en laissant un test. Les programmes et les chiffres sont inventés.
:::

:::objectifs
- Refaire une erreur à la demande, même liée au hasard.
- Trouver une ligne fausse parmi des milliers en quelques essais.
- Lister les cas limites d'une fonction avant de l'écrire.
- Corriger la cause, et garder le test qui l'aurait vue.
:::

## Refaire l'erreur {#S2}

:::methode titre="Le rapport d'erreur"
1. **L'entrée** : le fichier ou les valeurs exactes.
2. **L'obtenu** : ce que le programme a affiché, recopié sans le résumer.
3. **L'attendu** : ce qu'il aurait dû afficher, et pourquoi.
4. **Le décor** : la version du programme, la date, la graine du hasard.
:::

:::attention
Une liste donnée comme valeur par défaut est partagée par tous les appels. Écris `liste=None`, puis crée la liste dans la fonction.
:::

:::point id=P1 type=nombre reponse="5"
Une erreur arrive environ 1 fois sur 8. Sur 40 lancements, combien en attends-tu en moyenne ?
:::

## Couper le problème en deux {#S3}

Un fichier de 4 096 prix, dont un seul est perdu. La moyenne ne dit pas lequel : on le trouve en posant toujours la même question à une moitié.

:::python
```python
import math
import random

h = random.Random(4)
prix = [100.0]
for _ in range(4095):
    prix.append(round(prix[-1] * (1 + h.gauss(0, 0.01)), 2))
prix[2718] = float('nan')              # une ligne mal collée

def moyenne(x):
    return sum(x) / len(x)

def malade(x):                         # le symptôme, en une question
    return math.isnan(moyenne(x))

print('moyenne du fichier :', moyenne(prix))
debut, fin, essais = 0, len(prix), 0
while fin - debut > 1:
    milieu = (debut + fin) // 2
    essais += 1
    if malade(prix[debut:milieu]):
        fin = milieu
    else:
        debut = milieu
    if essais <= 3 or fin - debut == 1:
        print(f'essai {essais:2d} : de {debut} à {fin - 1}')
print(f'ligne {debut} : {prix[debut]}')

def moyenne_sure(x):
    if not x:
        raise ValueError('aucun prix')
    for i, v in enumerate(x):
        if math.isnan(v):
            raise ValueError(f'prix manquant, ligne {i}')
    return sum(x) / len(x)

print()
for nom, x in (('fichier', prix), ('vide', []), ('un seul', [100.0])):
    try:
        print(f'{nom:8s} {moyenne_sure(x)}')
    except ValueError as erreur:
        print(f'{nom:8s} refusé : {erreur}')
```
:::

La moyenne ne donne aucun indice : trois lettres pour 4 096 prix. Mais la question « cette moitié est-elle malade ? » a toujours une réponse nette, et douze réponses suffisent pour tomber sur la ligne 2 718.

La seconde fonction ne calcule pas mieux. Elle refuse mieux : elle dit ce qui manque, et où. Regarde aussi le dernier cas : un seul prix a bien une moyenne. C'est le calcul des rendements qui, lui, n'aurait rien à dire.

:::point id=P2 type=nombre reponse="7"
Un fichier de 128 lignes en contient une de fausse. Combien d'essais suffisent, en coupant en deux ?
:::

## Les cas limites {#S4}

:::definition id=def-limite titre="Un cas limite"
C'est une entrée permise, ou presque, située au bord de ce que la fonction sait traiter : vide, un seul élément, zéro, négatif, manquant, très grand, en désordre, en double.
:::

:::point id=P3 type=nombre reponse="9"
Tu gardes de la ligne 12 à la ligne 20, les deux comprises. Combien de lignes gardes-tu ?
:::

## Corriger, puis garder {#S5}

:::methode titre="Cinq gestes"
1. **Refais** l'erreur à la demande.
2. **Réduis**-la au plus petit cas qui échoue.
3. **Écris un test** sur ce cas, et regarde-le échouer.
4. **Corrige la cause**, et regarde-le passer.
5. **Relance tous les tests**, puis cherche la même faute ailleurs.
:::

:::point id=P4 type=nombre reponse="87.5"
Une formule fausse a été copiée à huit endroits. Tu en corriges un. Quelle part est encore fausse, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="« Le risque a doublé cette nuit »"
Ce matin, le risque affiché a doublé. Personne n'a touché au portefeuille. Que fais-tu dans la première demi-heure ?

--- solution ---

« Je préviens d'abord que le chiffre est en cours de vérification. Puis je coupe en deux : le programme d'hier avec les données d'aujourd'hui, et le programme d'aujourd'hui avec les données d'hier.

Si seules les données changent le résultat, je cherche la ligne : je refais le calcul sur la moitié des titres, puis sur la moitié de la moitié. Si c'est le programme, je fais pareil avec les versions de la semaine.

Supposons un titre dont le prix a été divisé par deux : une division de l'action, que le fichier ne signalait pas. Je corrige le prix, j'ajoute un contrôle qui refuse toute baisse de moitié sans explication, et j'écris trois lignes à l'équipe. »
:::

## Récapitulatif {#S7}

:::resume
- Entrée, obtenu, attendu : sans eux, pas de recherche.
- Couper en deux : douze essais pour 4 096 lignes.
- Vide, un seul, zéro, manquant, énorme.
- `nan` n'est égal à rien, pas même à lui-même.
- Le test d'abord, rouge. La correction ensuite.
:::

:::references
- [python-tutoriel-fr] couvre : les exceptions et les valeurs par défaut des fonctions.
- [mit-6-100l] couvre : la recherche d'erreurs par moitiés. En anglais.
:::
