## Les listes : ranger plusieurs valeurs sous un seul nom {#S1}

:::presentation
Jusqu'ici, chaque variable de tes programmes contenait une seule valeur : un prix, une quantité, un rendement. Une année de cotations d'un ETF compte environ 250 séances ; personne n'écrit 250 variables `prix1`, `prix2`, et ainsi de suite. Ce chapitre t'apprend les quatre outils qui permettent de traiter une série entière : la **liste**, qui range plusieurs valeurs sous un seul nom ; la **boucle `for`**, qui répète une action pour chaque valeur ; la **fonction**, qui donne un nom à un calcul pour le réutiliser ; et le **module `csv`**, qui lit un fichier de données.

C'est une introduction : les modules INFO-102 et INFO-103 reprennent les boucles, les fonctions et les fichiers en profondeur. Mais à la fin de ce chapitre, tu sauras lire les cours de SPY en 2025 depuis un fichier et calculer leurs rendements avec ton propre code. C'est exactement ce que demande le mini-projet PRJ-M01.
:::

:::objectifs
- Créer une liste, lire un élément par son indice (positif ou négatif), connaître sa longueur avec `len` et ajouter un élément avec `append`.
- Parcourir une liste avec une boucle `for`, directement ou par ses indices avec `range`, et prévoir la valeur d'un accumulateur avec un tableau de trace.
- Écrire une fonction simple avec `def` et `return`, l'appeler, et distinguer « renvoyer une valeur » de « l'afficher ».
- Calculer la liste des rendements simples d'une série de prix.
- Lire un fichier CSV avec le module `csv` et convertir une colonne en nombres décimaux.
:::

Commençons par un problème concret. Tu suis le cours de clôture d'une action pendant quatre semaines (exemple fictif) : 40,00 €, puis 41,20 €, puis 40,17 €, puis 41,37 €. Avec ce que tu connais déjà, il faudrait quatre variables. Avec une liste, une seule suffit :

```python
prix = [40.0, 41.2, 40.17, 41.37]
```

:::definition id=def-liste titre="Liste, élément, indice"
Une **liste** est une valeur de type `list` qui contient une suite ordonnée de valeurs, appelées ses **éléments**. On l'écrit entre crochets, éléments séparés par des virgules : `[40.0, 41.2, 40.17]`. La liste vide s'écrit `[]`.

- Chaque élément a une position, son **indice**. Le premier élément a l'indice **0**, le deuxième l'indice 1, et ainsi de suite. Si `prix` est une liste, `prix[0]` est son premier élément.
- `len(prix)` donne le nombre d'éléments de la liste, sa **longueur**. Si la liste a $n$ éléments, ses indices vont de $0$ à $n - 1$.
- Un indice **négatif** compte à partir de la fin : `prix[-1]` est le dernier élément, `prix[-2]` l'avant-dernier.
- `prix.append(x)` ajoute la valeur `x` **à la fin** de la liste `prix`. La liste elle-même est modifiée : sa longueur augmente de 1.
:::

Pourquoi commencer à 0 ? On peut lire l'indice comme un décalage depuis le début : le premier élément est à 0 pas du début, le deuxième à 1 pas. Cette convention est celle de Python et de la plupart des langages ; elle demande un temps d'adaptation, puis elle simplifie beaucoup de calculs, comme tu le verras avec les rendements.

:::python
```python
prix = [40.0, 41.2, 40.17, 41.37]
print(len(prix))
print(prix[0], prix[1], prix[-1])
prix.append(42.0)
print(len(prix), prix[-1])
print(prix)
```
```sortie
4
40.0 41.2 41.37
5 42.0
[40.0, 41.2, 40.17, 41.37, 42.0]
```
:::

Lis la sortie ligne par ligne. La liste a 4 éléments. `prix[1]` est le **deuxième** élément, 41.2, pas le premier. `prix[-1]` est le dernier, 41.37. Après `append`, la liste a 5 éléments et le dernier est le nouveau venu, 42.0. Enfin, `print` d'une liste affiche les crochets, les virgules et une espace après chaque virgule.

:::attention
Le dernier élément d'une liste de $n$ éléments a l'indice $n - 1$, pas $n$. Écrire `prix[4]` sur une liste de 4 éléments arrête le programme avec `IndexError: list index out of range` (« indice de liste hors limites »). Si tu vois ce message, demande-toi d'abord : « combien d'éléments contient la liste, et quel indice ai-je demandé ? » Pour le dernier élément, écris `prix[-1]` : c'est juste quelle que soit la longueur.
:::

On construit souvent une liste en partant de la liste vide et en ajoutant les éléments un à un avec `append`. C'est ce que tu feras en lisant un fichier : tu ne connais pas d'avance le nombre de lignes.

:::exemple titre="Construire une liste avec append"
Prévois la valeur de `len(cours)` et de `cours[-1]` après ces quatre lignes.

```python
cours = []
cours.append(101.5)
cours.append(99.8)
cours.append(102.3)
```

--- solution ---

On suit la liste instruction par instruction.

1. `cours = []` : la liste est vide, de longueur 0.
2. Premier `append` : la liste devient `[101.5]`, longueur 1.
3. Deuxième `append` : `[101.5, 99.8]`, longueur 2. Le nouvel élément va **à la fin**.
4. Troisième `append` : `[101.5, 99.8, 102.3]`, longueur 3.

Donc `len(cours)` vaut 3 et `cours[-1]` vaut 102.3, le dernier élément ajouté. Remarque : `cours[3]` provoquerait une `IndexError`, puisque les indices vont de 0 à 2.
:::

:::point id=P1 type=nombre reponse="94"
La liste `prix` vaut `[98, 101, 97, 103]`. Que vaut `prix[0] + prix[2] - prix[-3]` ? Calcule d'abord chaque élément désigné.
:::

## La boucle for : répéter une action pour chaque élément {#S2}

Tu veux maintenant la somme des prix de la liste. Écrire `prix[0] + prix[1] + prix[2] + prix[3]` marche pour quatre prix, pas pour 250 ni pour une liste dont tu ne connais pas la longueur. Il faut une instruction qui dise : « pour chaque élément de la liste, fais ceci ». C'est la boucle `for`.

:::definition id=def-for titre="Boucle for"
L'instruction

```python
for nom in liste:
    instruction_1
    instruction_2
```

exécute le **corps** de la boucle (les lignes indentées sous la ligne `for`) une fois pour chaque élément de `liste`, dans l'ordre des indices. Avant chaque passage, appelé un **tour**, la variable `nom` reçoit l'élément suivant : au premier tour l'élément d'indice 0, au deuxième l'élément d'indice 1, et ainsi de suite. Après le dernier tour, le programme continue à la première ligne qui n'est plus indentée.
:::

Comme pour `if` au chapitre C3, la ligne `for` se termine par deux-points `:` et le corps est décalé de quatre espaces. C'est l'indentation, et elle seule, qui dit à Python où s'arrête le corps de la boucle.

Pour calculer une somme, on utilise un **accumulateur** : une variable créée **avant** la boucle, à 0, et mise à jour à chaque tour.

:::python
```python
prix = [40.0, 41.2, 40.17, 41.37]
total = 0
for p in prix:
    total = total + p
moyenne = total / len(prix)
print(f"Somme : {total:.2f}")
print(f"Moyenne : {moyenne:.2f}")
```
```sortie
Somme : 162.74
Moyenne : 40.69
```
:::

:::methode titre="Tableau de trace d'une boucle"
Pour prévoir ce que fait une boucle, fais un tableau avec une ligne par tour et une colonne par variable qui change (ici `p` et `total`) :

1. écris d'abord les valeurs **avant** la boucle (ligne « départ ») ;
2. pour chaque tour, écris la valeur que reçoit la variable de boucle, puis exécute le corps avec les valeurs de la ligne précédente ;
3. arrête-toi quand tous les éléments ont été utilisés ; la dernière ligne donne les valeurs après la boucle.
:::

:::exemple titre="Trace d'une boucle d'accumulation"
Avec `prix = [40.0, 41.2, 40.17, 41.37]`, fais le tableau de trace de la boucle ci-dessus et donne la valeur finale de `total`.

--- solution ---

| tour | `p` | `total` |
|---|---|---|
| départ | (pas encore définie) | 0 |
| 1 | 40.0 | 0 + 40.0 = 40.0 |
| 2 | 41.2 | 40.0 + 41.2 = 81.2 |
| 3 | 40.17 | 81.2 + 40.17 = 121.37 |
| 4 | 41.37 | 121.37 + 41.37 = 162.74 |

À chaque tour, le côté droit de `total = total + p` utilise la valeur de `total` de la ligne précédente. La boucle fait 4 tours, un par élément ; `total` vaut finalement 162.74, et la moyenne vaut $\dfrac{162{,}74}{4} = 40{,}685$, affichée `40.69` avec deux décimales.
:::

Le tableau de trace montre une régularité : après chaque tour, `total` contient la somme des éléments déjà vus. C'est ce qui garantit que le programme est juste, quelle que soit la longueur de la liste.

:::propriete id=prop-accumulation titre="Ce que contient l'accumulateur après chaque tour"
Soit une liste `valeurs` de $n$ éléments, notés $v_0, v_1, \dots, v_{n-1}$ ($v_i$ est l'élément d'indice $i$). On exécute `total = 0` puis la boucle `for v in valeurs:` dont le corps est `total = total + v`. Pour tout entier $k$ de $0$ à $n$, après $k$ tours, `total` vaut

$$S_k = v_0 + v_1 + \dots + v_{k-1},$$

la somme des $k$ premiers éléments, avec $S_0 = 0$. En particulier, après la boucle, `total` vaut $S_n$, la somme de tous les éléments.
:::

:::demonstration de=prop-accumulation
**Idée.** On montre que la phrase « après $k$ tours, `total` vaut $S_k$ » est vraie avant le premier tour, puis qu'un tour la conserve : si elle est vraie après $k$ tours, elle l'est après $k + 1$ tours. Elle est alors vraie tour après tour jusqu'au dernier. C'est un raisonnement par récurrence ; en programmation, une telle phrase s'appelle un **invariant de boucle**.

1. Avant le premier tour ($k = 0$), `total` vaut 0 par l'instruction `total = 0`, et $S_0 = 0$ : la phrase est vraie.
2. Supposons qu'après $k$ tours (avec $k < n$), `total` vaut $S_k$.
3. Au tour numéro $k + 1$, la variable `v` reçoit l'élément d'indice $k$, c'est-à-dire $v_k$ (le premier tour prend l'indice 0, le deuxième l'indice 1, donc le tour $k + 1$ prend l'indice $k$).
4. L'affectation `total = total + v` calcule d'abord le côté droit avec l'ancienne valeur : $S_k + v_k = v_0 + \dots + v_{k-1} + v_k = S_{k+1}$. Ce résultat devient la nouvelle valeur de `total`.
5. Donc après $k + 1$ tours, `total` vaut $S_{k+1}$ : la phrase est conservée.
6. La boucle fait exactement $n$ tours, un par élément. Après le dernier, `total` vaut $S_n = v_0 + v_1 + \dots + v_{n-1}$.
:::

:::attention
Deux erreurs cassent cet invariant :

- **Créer l'accumulateur dans la boucle.** Si `total = 0` est indenté sous `for`, il est remis à 0 à chaque tour : à la fin, `total` ne contient que le dernier élément.
- **Oublier de le créer.** Sans `total = 0` avant la boucle, le premier tour essaie de lire `total` qui n'existe pas encore : `NameError: name 'total' is not defined`.
:::

Pour un rendement, il faut deux prix **consécutifs** : celui de la veille et celui du jour. Parcourir les éléments un à un ne suffit plus ; on parcourt les **indices**, avec `range`.

:::definition id=def-range titre="range"
Pour deux entiers $a \leq b$, `range(a, b)` produit les entiers $a, a + 1, \dots, b - 1$ : il commence à $a$ et s'arrête **juste avant** $b$. `range(b)` est une écriture courte de `range(0, b)`. Ainsi `for i in range(1, len(prix)):` fait prendre à `i` les valeurs $1, 2, \dots$ jusqu'au dernier indice de `prix`, et le corps peut utiliser `prix[i - 1]` et `prix[i]`.
:::

:::propriete id=prop-range titre="Nombre de tours d'une boucle sur range"
Pour deux entiers $a \leq b$, la boucle `for i in range(a, b):` fait exactement $b - a$ tours. En particulier, si la liste `prix` contient $n \geq 1$ éléments, la boucle `for i in range(1, len(prix)):` fait $n - 1$ tours : une série de $n$ prix donne $n - 1$ rendements.
:::

:::demonstration de=prop-range
**Idée.** On compte les entiers de $a$ à $b - 1$ en les décalant pour qu'ils commencent à 0.

1. `range(a, b)` produit les entiers $i$ tels que $a \leq i \leq b - 1$, et la boucle fait un tour par entier produit.
2. Retirons $a$ à chacun : $i - a$ prend les valeurs $0, 1, \dots, b - 1 - a$.
3. Les entiers de $0$ à $m$ sont au nombre de $m + 1$. Ici $m = b - 1 - a$, donc il y en a $b - a$.
4. Avec $a = 1$ et $b = n$ (la longueur de la liste), on obtient $n - 1$ tours : un rendement pour chaque couple de prix consécutifs, $(P_0, P_1)$, $(P_1, P_2)$, jusqu'à $(P_{n-2}, P_{n-1})$.
:::

:::point id=P2 type=nombre reponse="6"
On exécute `compteur = 0`, puis `for i in range(2, 8):` avec le corps `compteur = compteur + 1`. Que vaut `compteur` après la boucle ?
:::

## Les fonctions : nommer un calcul pour le réutiliser {#S3}

Tu utilises des fonctions depuis le premier chapitre : `print`, `len`, `float`, `type`. Tu leur donnes des valeurs entre parenthèses et elles font un travail. Tu vas maintenant écrire les tiennes. Une fonction évite de recopier le même calcul à plusieurs endroits, donc de recopier aussi ses erreurs ; et elle donne un nom au calcul, ce qui rend le programme lisible.

:::definition id=def-fonction titre="Définition et appel d'une fonction"
La **définition**

```python
def nom(parametre_1, parametre_2):
    instructions
    return expression
```

crée une fonction appelée `nom`. Les **paramètres** sont des noms de variables qui ne valent rien tant que la fonction n'est pas appelée. Le **corps** est le bloc indenté. Définir une fonction n'exécute pas son corps.

L'**appel** `nom(valeur_1, valeur_2)` exécute la fonction : chaque paramètre reçoit, dans l'ordre, la valeur placée à la même position entre les parenthèses (on dit l'**argument**), puis le corps s'exécute. Quand Python atteint `return expression`, il calcule l'expression, termine l'appel et remplace l'appel par cette valeur, la **valeur renvoyée**.
:::

:::python
```python
def rendement_simple(p0, p1):
    return p1 / p0 - 1


r = rendement_simple(40.0, 41.2)
print(f"{r:.4f}")
print(f"{rendement_simple(41.2, 40.17) * 100:.2f} %")
```
```sortie
0.0300
-2.50 %
```
:::

Suis le premier appel. `rendement_simple(40.0, 41.2)` donne la valeur 40.0 au paramètre `p0` et 41.2 au paramètre `p1`, car ils sont dans cet ordre. Le corps calcule $\dfrac{41{,}2}{40} - 1 = 0{,}03$ et le renvoie ; la valeur 0.03 est rangée dans `r`. Au second appel, les paramètres reçoivent d'autres valeurs : la même fonction sert pour n'importe quel couple de prix. C'est la formule du rendement simple,

$$r = \frac{P_1}{P_0} - 1,$$

où $P_0$ est le prix au début de la période, $P_1$ le prix à la fin, et $r$ le rendement en nombre décimal ($0{,}03$ signifie $3\,\%$).

:::propriete id=prop-return titre="Ce que renvoie un appel de fonction" admis="python-tutoriel-fr"
1. Quand l'instruction `return expression` s'exécute, l'appel se termine immédiatement : les lignes du corps placées après ne s'exécutent pas.
2. Une fonction dont le corps se termine sans exécuter de `return` renvoie la valeur spéciale `None` (« rien »).
3. Les variables créées dans le corps d'une fonction, paramètres compris, n'existent que pendant l'appel : on ne peut pas les lire depuis le reste du programme.
:::

Ces trois règles sont des règles du langage : on les admet, et tu peux les vérifier toi-même en exécutant de petits exemples. Elles expliquent les deux erreurs les plus fréquentes avec les fonctions.

:::attention
**Afficher n'est pas renvoyer.** Si le corps d'une fonction se termine par `print(p1 / p0 - 1)` au lieu de `return p1 / p0 - 1`, le résultat s'affiche à l'écran, mais la fonction renvoie `None` (règle 2). La ligne `r = rendement_simple(40.0, 41.2)` range alors `None` dans `r`, et un calcul comme `r * 100` s'arrête avec `TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'`. Quand tu vois `NoneType` dans un message d'erreur, cherche une fonction qui affiche au lieu de renvoyer.

**Un `return` placé dans une boucle arrête tout.** Si `return total` est indenté sous `for`, la fonction se termine dès le premier tour (règle 1) : les éléments suivants ne sont jamais lus, et une fonction de somme renvoie seulement le premier élément.
:::

Quand une erreur se produit dans une fonction, le message d'erreur (chapitre 1) cite **deux** endroits du fichier : d'abord la ligne de l'appel, puis, plus bas, la ligne du corps de la fonction où l'opération a échoué. On le lit toujours de bas en haut : la ligne à examiner en premier est la dernière citée, juste au-dessus du type et du message de l'erreur.

:::exemple titre="Trace d'une fonction qui contient une boucle"
Que vaut `m` après l'exécution de ce programme ?

```python
def moyenne(valeurs):
    total = 0
    for v in valeurs:
        total = total + v
    return total / len(valeurs)


m = moyenne([12, 15, 9, 14])
```

--- solution ---

1. Les cinq premières lignes, de `def` à `return`, **définissent** la fonction ; rien n'est calculé.
2. La dernière ligne appelle `moyenne` : le paramètre `valeurs` reçoit la liste `[12, 15, 9, 14]`.
3. Dans le corps, `total` part de 0 puis vaut 12, 27, 36 et 50 après les quatre tours (tableau de trace, comme dans la section sur la boucle `for`).
4. Après la boucle, `return` calcule `total / len(valeurs)`, soit $\dfrac{50}{4} = 12{,}5$, et termine l'appel.
5. La valeur renvoyée, `12.5`, est rangée dans `m`. La variable `total` n'existe plus après l'appel (règle 3).

Attention à l'indentation : `return` est au niveau de `for`, pas dans son corps. S'il était indenté sous `for`, la fonction renverrait $\dfrac{12}{4} = 3$ dès le premier tour.
:::

:::point id=P3 type=nombre reponse="9"
On définit `def ecart(a, b):` avec le corps `return b - a`, puis on exécute `x = ecart(12, 21)`. Que vaut `x` ?
:::

## Application : les rendements d'une série de prix {#S4}

Tu as maintenant tout ce qu'il faut pour transformer une série de prix en série de rendements. Si $P_0, P_1, \dots, P_{n-1}$ sont $n$ prix successifs (des clôtures quotidiennes ou hebdomadaires), le rendement de la période qui va de la date $i - 1$ à la date $i$ est

$$r_i = \frac{P_i}{P_{i-1}} - 1, \qquad i = 1, 2, \dots, n - 1,$$

où $P_{i-1}$ est le prix au début de la période et $P_i$ le prix à la fin. Il y a un rendement par couple de prix consécutifs, donc $n - 1$ rendements (propriété « Nombre de tours d'une boucle sur range »). Le premier prix n'a pas de rendement : il n'y a pas de prix la veille pour le comparer.

:::finance sans_donnees="exemple fictif : quatre clôtures hebdomadaires d'une action, pour écrire la fonction de calcul des rendements avant de l'appliquer à des données réelles"
Un analyste ne regarde presque jamais une série de prix brute : il la transforme d'abord en série de rendements. Un prix dépend de l'unité de compte et de l'histoire du titre (une action à 40 € n'est pas « moins chère » qu'une action à 400 €) ; un rendement est un nombre sans unité, comparable d'un titre à l'autre et d'une période à l'autre. Les statistiques que tu calculeras dans PRJ-M01 et en FIN-101 (moyenne, écart-type, plus forte baisse) portent toutes sur des rendements. Le programme ci-dessous écrit cette transformation une fois pour toutes, dans une fonction, sur quatre prix inventés.
:::

:::python
```python
def rendement_simple(p0, p1):
    return p1 / p0 - 1


def rendements(prix):
    resultats = []
    for i in range(1, len(prix)):
        resultats.append(rendement_simple(prix[i - 1], prix[i]))
    return resultats


prix = [40.0, 41.2, 40.17, 41.37]
rdts = rendements(prix)
print(len(rdts))
for i in range(len(rdts)):
    print(f"Semaine {i + 1} : {rdts[i] * 100:.2f} %")
```
```sortie
3
Semaine 1 : 3.00 %
Semaine 2 : -2.50 %
Semaine 3 : 2.99 %
```
:::

Lis la fonction `rendements` avec les trois outils du chapitre : une liste vide `resultats` sert d'accumulateur ; la boucle parcourt les indices de 1 à `len(prix) - 1` ; à chaque tour, la fonction `rendement_simple` reçoit le prix de la veille `prix[i - 1]` et celui du jour `prix[i]`, et sa valeur est ajoutée à la fin de `resultats` ; le `return` placé **après** la boucle renvoie la liste complète. La seconde boucle affiche les rendements en pourcentage, numérotés à partir de 1 pour le lecteur, alors que les indices commencent à 0.

:::exemple titre="Prévoir une liste de rendements"
Trois prix successifs d'un titre valent 50, 55 et 44 € (exemple fictif). On appelle `rendements([50.0, 55.0, 44.0])` avec la fonction ci-dessus. Combien d'éléments contient la liste renvoyée, et que valent-ils ?

--- solution ---

1. La liste a $n = 3$ prix, donc `range(1, 3)` produit `i = 1` puis `i = 2` : deux tours, deux rendements.
2. Tour `i = 1` : `rendement_simple(50.0, 55.0)` vaut $\dfrac{55}{50} - 1 = 0{,}1$, soit $10\,\%$.
3. Tour `i = 2` : `rendement_simple(55.0, 44.0)` vaut $\dfrac{44}{55} - 1 = -0{,}2$, soit $-20\,\%$. Le prix de référence est celui de la veille, 55, pas le premier prix 50.
4. La liste renvoyée a 2 éléments, environ `[0.1, -0.2]`. Python peut afficher le premier sous la forme `0.10000000000000009`, à cause de l'arrondi binaire vu au chapitre C2 ; c'est pourquoi on affiche des rendements avec un format comme `:.2f`.

Remarque : la somme des deux rendements, $-10\,\%$, n'est pas le rendement sur l'ensemble des deux périodes, du premier au dernier prix, qui vaut $\dfrac{44}{50} - 1 = -12\,\%$. Les rendements se composent, ils ne s'additionnent pas : c'est l'objet du chapitre FIN-101.C3.
:::

:::point id=P4 type=nombre reponse="11"
Une liste contient les 12 cours de fin de mois d'une action sur une année. Combien de rendements mensuels la fonction `rendements` renvoie-t-elle ?
:::

## Lire un fichier CSV avec le module csv {#S5}

Les données réelles n'arrivent pas tapées dans ton programme : elles sont dans des fichiers. Le format le plus répandu pour une table de nombres est le CSV.

:::definition id=def-csv titre="Fichier CSV"
Un fichier **CSV** (*comma-separated values*, « valeurs séparées par des virgules ») est un fichier texte qui représente un tableau : une ligne du fichier par ligne du tableau, et sur chaque ligne les valeurs des colonnes séparées par des virgules. La première ligne est en général un **en-tête** qui donne le nom de chaque colonne. Exemple, le début d'un fichier `cours.csv` (exemple fictif) :

```text
date,prix
2025-03-03,101.5
2025-03-04,99.8
```

Un fichier CSV ne contient que du texte : `101.5` y est une suite de cinq caractères, pas un nombre. Le fichier `spy_2025.csv` utilisé par Quant Academy a la même structure, avec l'en-tête `date,SPY`.
:::

Pour lire ce fichier, la bibliothèque standard de Python fournit le module `csv`. Le programme suivant lit la colonne `SPY` et la range dans une liste de nombres. Il s'exécute sur un ordinateur, avec le fichier placé dans le même dossier que lui. Dans l'app, une liste de textes joue le rôle du fichier ouvert : `csv.reader` lit l'une comme l'autre, et le reste du programme ne change pas.

:::python
```python
import csv

cours = []
with open("spy_2025.csv", encoding="utf-8", newline="") as fichier:
    lecteur = csv.reader(fichier)
    entete = next(lecteur)
    for ligne in lecteur:
        cours.append(float(ligne[1]))

print(entete)
print(len(cours))
print(f"Premier cours : {cours[0]:.2f}")
print(f"Dernier cours : {cours[-1]:.2f}")
variation = cours[-1] / cours[0] - 1
print(f"Variation : {variation * 100:.2f} %")
```
```sortie
['date', 'SPY']
251
Premier cours : 577.70
Dernier cours : 680.06
Variation : 17.72 %
```
:::

Explication ligne par ligne :

1. `import csv` rend disponible le module `csv`. On place les `import` en tête de fichier.
2. `open("spy_2025.csv", encoding="utf-8", newline="")` ouvre le fichier en lecture. `encoding="utf-8"` dit comment les caractères sont codés dans le fichier : précise-le toujours, sinon le résultat dépend des réglages de ton ordinateur. `newline=""` laisse le module `csv` gérer lui-même les fins de ligne ; c'est l'usage recommandé avec ce module.
3. `with ... as fichier:` donne le nom `fichier` au fichier ouvert pendant tout le bloc indenté, puis le **ferme automatiquement** à la sortie du bloc, même en cas d'erreur.
4. `csv.reader(fichier)` crée un **lecteur** qui découpe chaque ligne du fichier aux virgules. Une boucle `for ligne in lecteur:` reçoit, à chaque tour, une ligne sous la forme d'une **liste de chaînes**, une par colonne : pour la deuxième ligne du fichier fictif `cours.csv` ci-dessus, ce serait `['2025-03-03', '101.5']`.
5. `next(lecteur)` lit **une** ligne et avance le lecteur. Appelé avant la boucle, il consomme l'en-tête, et la boucle commence à la première ligne de données.
6. `float(ligne[1])` convertit la chaîne de la deuxième colonne (indice 1) en nombre décimal, comme au chapitre C2, et `append` l'ajoute à la liste `cours`.

:::finance faits="spy_cours_2024_12_31,spy_cours_2025_12_31,spy_var_2025_pct,spy_2025_nb_rendements"
Le fichier `spy_2025.csv` contient les cours de clôture ajustés de SPY, l'ETF qui réplique le S&P 500, du 2024-12-31 au 2025-12-31 (cours ajustés des dividendes et des divisions d'actions, pas les cours cotés ces jours-là). Le programme retrouve les valeurs connues : 577,70 USD le 2024-12-31, 680,06 USD le 2025-12-31, soit une variation de 17,72 % sur l'année 2025, dividendes réinvestis. La liste `cours` contient un cours de plus que de rendements journaliers : ces cours donnent 250 rendements, que tu calculeras dans PRJ-M01 avec la fonction `rendements` de la section précédente. Ces chiffres décrivent le passé ; ils ne disent rien des rendements futurs.
:::

:::attention
Deux erreurs reviennent sans cesse avec les fichiers CSV :

- **Oublier de sauter l'en-tête.** Sans `next(lecteur)`, le premier tour de boucle reçoit `['date', 'SPY']`, et `float("SPY")` arrête le programme avec `ValueError: could not convert string to float: 'SPY'`. Le message cite la chaîne fautive : si c'est un nom de colonne, c'est l'en-tête.
- **Oublier de convertir.** `cours.append(ligne[1])` range des chaînes. Rien ne s'arrête tout de suite, mais plus loin `cours[1] / cours[0]` provoque `TypeError: unsupported operand type(s) for /: 'str' and 'str'`, et `ligne[1] * 2` répète la chaîne au lieu de doubler le nombre.
:::

:::methode titre="Lire une colonne de nombres dans un fichier CSV"
1. `import csv` en tête du fichier.
2. Crée la liste vide qui recevra les nombres.
3. Ouvre le fichier avec `with open(chemin, encoding="utf-8", newline="") as fichier:`.
4. Crée le lecteur `csv.reader(fichier)`, puis consomme l'en-tête avec `next`.
5. Dans une boucle `for`, convertis la bonne colonne avec `float(ligne[indice])` et ajoute-la avec `append`.
6. Contrôle le résultat : affiche la longueur de la liste, le premier et le dernier élément, et compare-les au fichier.
:::

:::exemple titre="Déboguer une lecture de fichier"
Le fichier `hebdo.csv` (exemple fictif) commence par la ligne `semaine,prix`. Ce programme s'arrête avec `ValueError: could not convert string to float: 'prix'`. Trouve la cause et corrige-le.

```python
import csv

cours = []
with open("hebdo.csv", encoding="utf-8", newline="") as fichier:
    lecteur = csv.reader(fichier)
    for ligne in lecteur:
        cours.append(float(ligne[1]))
```

--- solution ---

1. Le message dit que `float` a reçu la chaîne `'prix'`. Ce n'est pas un nombre écrit d'une façon inhabituelle : c'est le **nom** de la deuxième colonne.
2. Le nom de colonne vient de l'en-tête. Le premier tour de boucle a donc reçu la ligne `['semaine', 'prix']` : rien ne l'a consommée avant la boucle.
3. Correction : ajouter `next(lecteur)` entre la création du lecteur et la ligne `for`, au même niveau d'indentation que `lecteur = csv.reader(fichier)`.
4. Contrôle : la liste `cours` contient alors autant de nombres que le fichier a de lignes de données, soit une de moins que le nombre total de lignes.
:::

:::point id=P5 type=texte reponse="str|chaîne|chaine|chaîne de caractères|chaine de caracteres|une chaîne|string"
Une boucle `for ligne in lecteur:` reçoit chaque ligne d'un fichier CSV sous la forme d'une liste. Quel est le type Python de chacun de ses éléments, avant toute conversion ? Réponds par le nom du type.
:::

## Comme un quant : la pire chute {#S6}

Un rendement dit ce qu'un placement a rapporté entre deux dates. Il ne dit rien de ce qu'on a vécu entre les deux. Un investisseur demande donc aussi la **perte maximale** (*maximum drawdown*) : la pire baisse subie depuis un plus haut déjà atteint. Si $H$ est le plus haut prix vu jusqu'à une date et $P$ le prix ce jour-là, la chute du jour vaut

$$c = \frac{P}{H} - 1,$$

et la perte maximale est la plus basse de toutes ces valeurs. Une boucle suffit, avec deux variables qui gardent la mémoire du passé : le record, et la pire chute.

:::python
```python
def pire_chute(prix):
    haut = prix[0]
    pire = 0
    for x in prix:
        if x > haut:
            haut = x
        chute = x / haut - 1
        if chute < pire:
            pire = chute
    return pire


print(f"{pire_chute([100, 120, 90, 110]) * 100:.0f} %")
```
```sortie
-25 %
```
:::

Suis les quatre tours. Au deuxième, le record passe à 120. Au troisième, le prix de 90 donne une chute de $90 / 120 - 1 = -25\,\%$. Au quatrième, 110 est encore sous le record, mais la chute est moins forte : la pire reste celle du troisième tour. Pourtant, du premier au dernier prix, l'action gagne 10 %.

:::attention
Le record ne doit connaître que les jours **déjà passés**. Remplacer `haut` par `max(prix)`, le plus haut de toute la série, compare les premiers jours à un prix qui n'existait pas encore. Le résultat est faux, sans aucun message. Utiliser sans le vouloir une information du futur est l'une des erreurs les plus graves dans l'étude d'une stratégie.
:::

:::point id=P6 type=nombre reponse="-30"
Une action vaut successivement 80, 100, 70 et 90 (exemple fictif). Quelle est sa pire chute depuis un plus haut ? Donne le nombre de pour cent, avec son signe.
:::

## Récapitulatif {#S7}

:::resume
- Une liste `[a, b, c]` range des valeurs dans l'ordre ; les indices vont de 0 à `len(liste) - 1` ; `liste[-1]` est le dernier élément ; `liste.append(x)` ajoute `x` à la fin.
- `for x in liste:` exécute le corps indenté une fois par élément ; `for i in range(a, b):` fait prendre à `i` les valeurs de `a` à `b - 1`, soit $b - a$ tours.
- Un accumulateur se crée **avant** la boucle ; après $k$ tours, il contient le résultat des $k$ premiers éléments (invariant de boucle).
- `def nom(parametres):` définit une fonction ; l'appel donne les arguments aux paramètres dans l'ordre ; `return` termine l'appel et renvoie une valeur ; sans `return`, la fonction renvoie `None`. Afficher n'est pas renvoyer.
- Une série de $n$ prix donne $n - 1$ rendements simples $r_i = \dfrac{P_i}{P_{i-1}} - 1$.
- La pire chute se mesure depuis le plus haut **déjà atteint** : `chute = x / haut - 1`, en mettant `haut` à jour à chaque tour.
- Un fichier CSV se lit avec `csv.reader` sur un fichier ouvert par `with open(chemin, encoding="utf-8", newline="")` ; chaque ligne est une liste de chaînes ; `next` consomme l'en-tête ; `float` convertit chaque valeur.
:::

:::references
- [python-tutoriel-fr] couvre : en français, l'instruction `for`, la fonction `range`, la définition de fonctions avec `def` et `return` (et la valeur `None` d'une fonction sans `return`), les listes et la méthode `append`, ainsi que l'ouverture d'un fichier avec `open` dans un bloc `with` ; il ne détaille pas le module `csv` et suppose que tu programmes déjà : lis-le après les exercices de ce chapitre.
- [mit-6-0001] couvre : en anglais, pour des débutants, les boucles `for` et `range`, l'écriture et l'appel de fonctions, puis les listes, dans ses premières séances.
:::
