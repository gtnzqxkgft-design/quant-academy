## Quinze plus vingt font 1520 {#S1}

:::presentation
Une IA propose un correctif en deux secondes, souvent avant d'avoir compris. Tu vas apprendre l'inverse : lire le message, réduire le problème à quelques lignes, séparer les causes possibles par un essai, et seulement alors demander la réparation.
:::

:::objectifs
- Lire un message d'erreur et trouver par où commencer.
- Réduire un bogue en coupant les données en deux.
- Séparer deux causes possibles par un essai.
- Décrire un bogue à l'IA avec l'entrée, l'attendu et l'obtenu.
:::

## Lire le message {#S2}

:::definition id=def-trace titre="Trace d'erreur"
La trace montre les appels en cours au moment de l'arrêt, du plus ancien au plus récent. La dernière ligne donne le type de l'erreur et un court message.
:::

La ligne citée en dernier est celle où Python s'est arrêté. Elle a reçu une valeur qu'elle ne sait pas traiter ; cette valeur vient souvent de plus haut.

:::point id=P1 type=nombre reponse="5"
Une liste contient 6 nombres. Quel est le plus grand numéro de place que tu peux lire sans erreur ?
:::

## Couper en deux {#S3}

:::propriete id=prop-moitie titre="Le nombre de coupes"
S'il y a une seule ligne fautive parmi $2^n$ lignes, et si elle fait échouer tout morceau qui la contient, alors $n$ coupes en deux suffisent à l'isoler.
:::

:::demonstration de=prop-moitie
On essaie une moitié. Si elle échoue, la ligne fautive est dedans ; sinon, elle est dans l'autre. Dans les deux cas, le nombre de lignes suspectes est divisé par 2. Après $n$ coupes, il reste $2^n \div 2^n = 1$ ligne.
:::

Le programme peut couper à ta place :

:::python
```python
def total(lignes):
    s = 0
    for t in lignes:
        s = s + float(t)
    return s

def echoue(lignes):
    try:
        total(lignes)
    except ValueError:
        return True
    return False

# un fichier inventé : une seule virgule de trop
lignes = ['12.5'] * 1024
lignes[700] = '12,5'

morceau = lignes
coupes = 0
while len(morceau) > 1:
    milieu = len(morceau) // 2
    if echoue(morceau[:milieu]):
        morceau = morceau[:milieu]
    else:
        morceau = morceau[milieu:]
    coupes = coupes + 1
    print('lignes suspectes :', len(morceau))

print('coupes :', coupes)
print('ligne fautive :', morceau[0])
```
:::

Dix coupes, et la virgule apparaît. Mets une deuxième virgule à la ligne 100 et relance : le programme en trouve une seule, la première. On répare, puis on recommence.

:::point id=P2 type=nombre reponse="12"
Un fichier de 4096 lignes contient une seule ligne fautive. Combien de coupes en deux pour l'isoler ?
:::

## Vérifier avant de corriger {#S4}

:::methode titre="Séparer deux causes"
1. Écris chaque cause possible en une phrase.
2. Choisis une nouvelle entrée, et calcule ce que chaque cause prédit.
3. Si les deux nombres sont égaux, change d'entrée.
4. Lance le programme : il élimine au moins une des deux.
:::

:::point id=P3 type=nombre reponse="72" unite="€"
Ta piste : la livraison est comptée à chaque article. Tu essaies 3 articles à 20 €, livraison 4 €. Que doit afficher le programme si ta piste est la bonne ?
:::

## Parler à l'assistant {#S5}

:::definition id=def-signalement titre="Signalement complet"
Un signalement complet donne l'entrée, le résultat attendu, le résultat obtenu et le plus petit code qui montre le problème. Une autre personne, ou une IA, peut alors refaire le bogue.
:::

:::point id=P4 type=nombre reponse="24" unite="minutes"
Au hasard, il te faudrait 10 correctifs de 4 minutes. En réduisant d'abord pendant 12 minutes, un seul correctif suffit. Combien de minutes gagnes-tu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Un total est faux depuis hier. Que faites-vous ? »"
Raconte ton enquête, dans l'ordre, en cinq phrases.

--- solution ---

« Je refais d'abord l'erreur chez moi, avec la même entrée. Je cherche ce qui a changé depuis hier : le code, les données ou la machine. Si c'est le code, je coupe la liste des versions en deux jusqu'à la première qui échoue. Je note alors deux causes possibles, et un essai qui les sépare. Une fois la cause prouvée, je corrige une seule chose, je relance tous les essais, et je garde le petit cas pour toujours. »
:::

:::attention
Avant de coller un message d'erreur dans une IA, relis-le : il contient parfois un nom de client, un chemin de fichier ou un mot de passe.
:::

## Récapitulatif {#S7}

:::resume
- Lis le message de bas en haut.
- La ligne de l'arrêt n'est pas toujours la cause.
- Coupe en deux jusqu'à quelques lignes.
- Un essai sépare deux causes.
- Entrée, attendu, obtenu : puis demande.
:::

:::references
- [python-tutoriel-fr] couvre : erreurs, exceptions et lecture d'une trace ; page lue en extrait.
:::
