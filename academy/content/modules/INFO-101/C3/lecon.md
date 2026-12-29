## Comparer des valeurs {#S1}

:::presentation
Jusqu'ici, tes programmes exécutent toutes leurs lignes, de la première à la dernière. Un programme d'analyse doit aussi **décider** : envoyer une alerte quand un cours franchit un seuil, classer une séance en hausse ou en baisse, refuser un ordre d'achat quand les liquidités manquent, écarter un prix négatif qui ne peut être qu'une erreur de saisie. Ces décisions reposent sur deux outils : les **expressions booléennes**, qui répondent par vrai ou faux à une question posée sur tes données, et l'**instruction conditionnelle** `if`, qui n'exécute un bloc de code que si la réponse est vraie.

Ce chapitre t'apprend à écrire ces conditions sans ambiguïté, à prévoir quelle branche d'un programme s'exécute, et à corriger les erreurs typiques d'un bloc conditionnel : deux-points oublié, décalage incorrect, `=` à la place de `==`, `elif` mal placé. Retiens dès maintenant le point le plus important : une condition mal écrite ne produit souvent **aucun** message d'erreur. Le programme tourne, et il laisse passer l'ordre qu'il fallait bloquer. C'est pourquoi tu apprendras aussi à tester chaque branche, en particulier aux valeurs frontières.
:::

:::objectifs
- Écrire une comparaison avec `==`, `!=`, `<`, `<=`, `>`, `>=` et prévoir sa valeur, `True` ou `False`.
- Combiner des conditions avec `and`, `or` et `not` en respectant leurs priorités, et transformer une négation avec les lois de De Morgan.
- Écrire une instruction `if`, `if ... else` ou `if ... elif ... else` correctement indentée, et prévoir quelle branche s'exécute.
- Lire le message d'une erreur de syntaxe ou d'indentation dans un bloc conditionnel et localiser la ligne fautive.
- Repérer une erreur de logique (conditions mal ordonnées, `==` écrit à la place de `=`) en testant chaque branche, y compris aux valeurs frontières.
:::

Au chapitre C2, tu as rencontré le type `bool`. Il n'a que deux valeurs, `True` (vrai) et `False` (faux), qui s'écrivent avec une majuscule et sans guillemets. Ce chapitre montre d'où viennent ces valeurs et à quoi elles servent : une comparaison produit un `bool`, et une instruction `if` utilise ce `bool` pour choisir quelles lignes exécuter.

:::definition id=def-comparaison titre="Comparaison et expression booléenne"
Une **comparaison** relie deux valeurs par un opérateur de comparaison. Sa valeur est `True` si la relation est vraie et `False` sinon. Plus généralement, une **expression booléenne** est une expression dont la valeur est de type `bool`.

| En Python | Se lit | En mathématiques |
|---|---|---|
| `a == b` | a est égal à b | $a = b$ |
| `a != b` | a est différent de b | $a \neq b$ |
| `a < b` | a est strictement inférieur à b | $a < b$ |
| `a <= b` | a est inférieur ou égal à b | $a \leq b$ |
| `a > b` | a est strictement supérieur à b | $a > b$ |
| `a >= b` | a est supérieur ou égal à b | $a \geq b$ |

Les opérateurs de deux caractères s'écrivent sans espace entre les deux caractères, et toujours dans cet ordre : `<=` et `>=`, jamais `=<` ni `=>`.
:::

Une comparaison est une expression comme une autre : tu peux l'afficher, ou ranger sa valeur dans une variable.

:::python
```python
prix = 102.5
seuil = 100
print(prix > seuil)
print(prix == seuil)
print(prix != seuil)
au_dessus = prix >= seuil
print(au_dessus, type(au_dessus))
```
```sortie
True
False
True
True <class 'bool'>
```
:::

Dans la dernière affectation, Python calcule d'abord le côté droit, `prix >= seuil`, qui vaut `True`, puis range cette valeur sous le nom `au_dessus`. La variable `au_dessus` contient donc un `bool`, pas un nombre.

:::attention
Ne confonds pas `=` et `==`. Un seul signe `=` est une **affectation** : `seuil = 100` range la valeur 100 sous le nom `seuil`. Deux signes `==` forment une **comparaison** : `seuil == 100` demande si `seuil` vaut 100, et ne modifie rien. Écrire `if prix = 100:` provoque une `SyntaxError`. Écrire `seuil == 100` seul sur une ligne ne provoque aucune erreur, mais ne range rien : la ligne calcule `True` ou `False` puis jette le résultat. La section « Erreurs dans un bloc conditionnel » revient sur ces deux erreurs.
:::

Quatre règles complètent la définition. Vérifie chacune dans l'interpréteur interactif (`python` dans le terminal, puis tape l'expression).

- **Entiers et décimaux se comparent normalement** : `100 == 100.0` vaut `True`, `99 < 99.5` vaut `True`.
- **Un texte n'est jamais égal à un nombre** : `"100" == 100` vaut `False`, sans message d'erreur. En revanche, `"100" > 50` provoque une `TypeError`, car Python refuse de dire si un texte est plus grand qu'un nombre. Si une donnée arrive sous forme de texte, convertis-la d'abord avec `float()` ou `int()` (chapitre C2).
- **L'égalité de deux textes est exacte** : majuscules, accents et espaces comptent. `"achat" == "Achat"` vaut `False`, et `"achat " == "achat"` aussi, à cause de l'espace final.
- **Les comparaisons s'enchaînent comme en mathématiques** : `45 <= prix <= 50` signifie « `prix` est compris entre 45 et 50, bornes incluses », c'est-à-dire $\text{prix} \in [45 ; 50]$. Python le lit comme `45 <= prix and prix <= 50` (l'opérateur `and` est présenté dans la section suivante).

:::attention
Ne teste jamais l'égalité exacte de deux décimaux **issus d'un calcul**. Python range les décimaux en binaire, avec une minuscule erreur d'arrondi : `0.1 + 0.2 == 0.3` vaut `False`, car `0.1 + 0.2` vaut en réalité `0.30000000000000004`. Pour savoir si deux résultats calculés sont égaux, compare leur écart à une tolérance : `abs(a - b) < 1e-9` (la fonction `abs` donne la valeur absolue, et `1e-9` s'écrit en mathématiques $10^{-9}$). Les comparaisons `<` et `>` à un seuil restent utilisables ; seul le résultat d'un calcul qui tombe pile sur le seuil peut surprendre.
:::

:::point id=P1 type=texte reponse="False"
La variable `ticker` vaut `"XYZ"`. Que vaut l'expression `ticker == "xyz"` ? Réponds `True` ou `False`.
:::

## Combiner des conditions : and, or, not {#S2}

Une décision réelle dépend souvent de plusieurs critères. Un ordre d'achat à cours limité ne s'exécute que si le prix de marché ne dépasse pas la limite **et** si les liquidités suffisent ; une alerte se déclenche si la baisse dépasse 2 % **ou** si la hausse dépasse 2 %. Python combine des expressions booléennes avec trois opérateurs, qui s'écrivent en toutes lettres.

:::definition id=def-operateurs-logiques titre="Les opérateurs and, or et not"
Pour deux expressions booléennes A et B :

- `A and B` (« et ») vaut `True` si A et B valent toutes les deux `True`, et `False` dans les trois autres cas ;
- `A or B` (« ou ») vaut `True` si au moins l'une des deux vaut `True`, et `False` seulement si les deux valent `False` ;
- `not A` (« non ») vaut `True` si A vaut `False`, et `False` si A vaut `True`.

Table de vérité, qui donne le résultat dans chacun des quatre cas possibles :

| A | B | `A and B` | `A or B` | `not A` |
|---|---|---|---|---|
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |
:::

Le `or` de Python est **inclusif** : `A or B` est vrai aussi quand A et B sont vrais tous les deux. Le « ou » de la langue courante est souvent exclusif (« fromage ou dessert »), pas celui de Python.

:::propriete id=prop-priorites titre="Priorités des opérateurs" admis="python-tutoriel-fr"
Dans une expression sans parenthèses, Python effectue d'abord les calculs arithmétiques (`**`, puis `*`, `/`, `//`, `%`, puis `+`, `-`), ensuite les comparaisons, puis `not`, puis `and`, et enfin `or`. Ainsi `A or B and C` se lit `A or (B and C)`, et `not prix > 100` se lit `not (prix > 100)`.
:::

Tu n'as pas à retenir ces priorités pour écrire ton propre code : quand une condition mélange `and` et `or`, ajoute des parenthèses, qui rendent l'intention lisible. Mais tu dois savoir les appliquer pour **lire** le code des autres, et pour comprendre ce que fait une condition écrite sans parenthèses.

:::exemple titre="Évaluer une condition combinée pas à pas"
On a, dans un exemple fictif, `prix = 48.0`, `limite = 50.0`, `quantite = 25`, `liquidites = 1000.0` et `urgent = False`. Que vaut l'expression suivante ?

```python
prix <= limite and quantite * prix <= liquidites or urgent
```

--- solution ---

On applique les priorités, de la plus forte à la plus faible.

1. Calcul arithmétique : `quantite * prix` vaut $25 \times 48 = 1\,200$, donc `1200.0`.
2. Comparaisons : `prix <= limite` devient `48.0 <= 50.0`, qui vaut `True` ; `1200.0 <= liquidites` devient `1200.0 <= 1000.0`, qui vaut `False`.
3. `and` passe avant `or` : `True and False` vaut `False`.
4. `or` en dernier : `False or urgent` devient `False or False`, qui vaut `False`.

L'expression vaut `False` : le prix convient, mais les liquidités ne suffisent pas, et l'ordre n'est pas marqué urgent. Contrôle : avec `quantite = 20`, le montant vaut $960$, la deuxième comparaison devient vraie, et toute l'expression vaut `True`.
:::

La négation d'une condition composée se transforme selon deux règles que tu utiliseras dans tout le cursus, en programmation comme en probabilités.

:::propriete id=prop-de-morgan titre="Lois de De Morgan"
Pour deux expressions booléennes A et B, quelles que soient leurs valeurs :

- `not (A and B)` a la même valeur que `(not A) or (not B)` ;
- `not (A or B)` a la même valeur que `(not A) and (not B)`.

En mots : « il est faux que les deux soient vraies » signifie « au moins l'une est fausse » ; « il est faux qu'au moins l'une soit vraie » signifie « les deux sont fausses ».
:::

:::demonstration de=prop-de-morgan
**L'idée.** Chaque expression ne dépend que des valeurs de A et de B, et ce couple ne peut prendre que quatre valeurs : (`True`, `True`), (`True`, `False`), (`False`, `True`), (`False`, `False`). Pour prouver que deux expressions ont toujours la même valeur, il suffit donc de les calculer dans ces quatre cas et de constater qu'elles coïncident à chaque fois. Ce n'est pas une vérification sur quelques exemples : tous les cas possibles sont examinés, la démonstration est complète. On écrit V pour `True` et F pour `False`.

**Première loi.** Chaque colonne se calcule avec la table de vérité de la définition, à partir des colonnes précédentes.

| A | B | A and B | not (A and B) | not A | not B | (not A) or (not B) |
|---|---|---|---|---|---|---|
| V | V | V | F | F | F | F |
| V | F | F | V | F | V | V |
| F | V | F | V | V | F | V |
| F | F | F | V | V | V | V |

Ligne par ligne : la colonne 3 n'est vraie que sur la ligne 1 (les deux vraies), donc sa négation, colonne 4, est fausse sur la ligne 1 et vraie sur les trois autres. La colonne 7 est un `or` des colonnes 5 et 6 : elle est fausse seulement quand les deux sont fausses, c'est-à-dire quand A et B sont vraies, ligne 1. Les colonnes 4 et 7 coïncident sur les quatre lignes.

**Deuxième loi.**

| A | B | A or B | not (A or B) | not A | not B | (not A) and (not B) |
|---|---|---|---|---|---|---|
| V | V | V | F | F | F | F |
| V | F | V | F | F | V | F |
| F | V | V | F | V | F | F |
| F | F | F | V | V | V | V |

La colonne 3 n'est fausse que sur la ligne 4, donc la colonne 4 n'est vraie que sur la ligne 4. La colonne 7 est un `and` : elle n'est vraie que si not A et not B sont vraies, c'est-à-dire si A et B sont fausses, ligne 4. Les colonnes 4 et 7 coïncident sur les quatre lignes, ce qui démontre la deuxième loi.
:::

Application directe. Une séance est « normale » quand son rendement $r$ vérifie $-0{,}02 \leq r \leq 0{,}02$, c'est-à-dire `-0.02 <= r and r <= 0.02`. Une alerte doit se déclencher dans le cas contraire, `not (-0.02 <= r and r <= 0.02)`. Par la première loi, c'est `not (-0.02 <= r) or not (r <= 0.02)`, et comme « non inférieur ou égal » signifie « strictement supérieur », c'est `r < -0.02 or r > 0.02`. Les deux écritures sont justes ; la seconde se lit plus facilement.

:::propriete id=prop-court-circuit titre="Évaluation en court-circuit" admis="python-tutoriel-fr"
Python évalue `A and B` et `A or B` de gauche à droite et s'arrête dès que le résultat est connu. Si A vaut `False`, `A and B` vaut `False` sans que B soit évalué. Si A vaut `True`, `A or B` vaut `True` sans que B soit évalué.
:::

Cette règle a une conséquence pratique. Avec `quantite = 0`, la condition `quantite != 0 and valeur / quantite > 50` vaut `False` sans erreur : la première comparaison est fausse, donc la division n'est jamais calculée. Écrite dans l'autre ordre, `valeur / quantite > 50 and quantite != 0` s'arrête sur `ZeroDivisionError`. Place donc en premier la condition qui protège la suivante.

:::attention
La condition `secteur == "banque" or "assurance"` est **toujours** vraie, même quand `secteur` vaut `"industrie"`. Par les priorités, Python la lit `(secteur == "banque") or "assurance"`. Quand la comparaison est fausse, le `or` renvoie sa partie droite, le texte `"assurance"` ; or, dans une condition, Python considère comme faux `False`, les nombres nuls `0` et `0.0` et le texte vide `""`, et comme vrais `True`, les autres nombres et tous les textes non vides. Il faut répéter la comparaison : `secteur == "banque" or secteur == "assurance"`.
:::

:::point id=P2 type=texte reponse="True"
La variable `prix` vaut 120 et la variable `volume` vaut 800. Que vaut l'expression `not (prix > 100 and volume > 1000)` ? Réponds `True` ou `False`.
:::

## L'instruction if, elif, else {#S3}

Une expression booléenne ne fait rien par elle-même : elle répond à une question. L'instruction `if` utilise cette réponse pour décider quelles lignes exécuter.

:::definition id=def-if titre="Instruction conditionnelle, bloc et indentation"
Une **instruction conditionnelle** s'écrit :

```python
if condition:
    instruction_1
    instruction_2
instruction_suivante
```

- La ligne d'en-tête commence par le mot `if`, suivi d'une condition (une expression booléenne), et se termine par deux-points `:`.
- Les lignes qui suivent, décalées vers la droite du même nombre d'espaces, forment le **bloc** de l'instruction. Ce décalage s'appelle l'**indentation** ; la convention est de 4 espaces (dans VS Code, la touche Tab les insère).
- Le bloc n'est exécuté que si la condition vaut `True`. La première ligne revenue au niveau du `if` (ici `instruction_suivante`) termine le bloc : elle est exécutée dans tous les cas.

Deux parties facultatives complètent le `if`. Une partie `else:` (« sinon ») porte un bloc exécuté quand la condition est fausse. Une ou plusieurs parties `elif condition:` (contraction de « else if », « sinon, si ») ajoutent d'autres cas, testés à la suite.
:::

En Python, l'indentation n'est pas une question de présentation : c'est elle qui dit quelles lignes appartiennent au bloc. Deux lignes identiques, l'une décalée et l'autre non, n'ont pas le même sens. La forme complète est la suivante.

```python
if condition_1:
    bloc_1
elif condition_2:
    bloc_2
elif condition_3:
    bloc_3
else:
    bloc_4
```

Les règles d'écriture : un seul `if`, au début ; autant de `elif` que nécessaire, y compris aucun ; au plus un `else`, toujours en dernier ; chaque ligne d'en-tête se termine par `:` et est suivie d'un bloc indenté d'au moins une ligne ; les mots `if`, `elif` et `else` d'une même instruction sont alignés sur la même colonne.

:::propriete id=prop-premiere-branche titre="Une seule branche s'exécute : celle de la première condition vraie"
Dans une instruction `if ... elif ... else`, Python teste les conditions dans l'ordre où elles sont écrites. Il exécute le bloc de la **première** condition vraie, puis passe directement à la ligne qui suit toute l'instruction, sans tester les conditions suivantes. Si aucune condition n'est vraie, il exécute le bloc `else` s'il y en a un, et sinon aucun bloc.
:::

:::demonstration de=prop-premiere-branche
**L'idée.** Le mot `elif` abrège « else if » : une chaîne `if ... elif ... else` est une suite de choix « si ..., sinon » emboîtés les uns dans les autres. Il suffit donc de connaître le fonctionnement d'un seul `if ... else`, puis de l'appliquer étage par étage.

1. Un `if A: ... else: ...` exécute exactement un de ses deux blocs : celui du `if` si A vaut `True`, celui du `else` si A vaut `False`. C'est la définition.
2. Par définition de `elif`, l'instruction `if A: X elif B: Y else: Z` (où X, Y, Z sont des blocs) a le même effet que :

```python
if A:
    X
else:
    if B:
        Y
    else:
        Z
```

3. Si A vaut `True`, le point 1 dit que X s'exécute et que toute la partie `else` est sautée. Or c'est dans cette partie que se trouve le test de B : B n'est même pas évalué, et ni Y ni Z ne s'exécutent.
4. Si A vaut `False`, la partie `else` s'exécute, c'est-à-dire `if B: Y else: Z`. Par le point 1 appliqué à B : Y s'exécute si B vaut `True`, Z sinon.
5. Avec davantage de `elif`, chacun est un `if` placé dans le `else` du précédent : on n'atteint le test d'une condition que si toutes les conditions précédentes sont fausses. Le bloc exécuté est donc celui de la première condition vraie, et seulement lui ; si aucune n'est vraie, c'est le `else` final, ou rien s'il n'y en a pas.
:::

:::exemple titre="Prévoir la branche exécutée"
Ce programme classe le rendement d'une séance, écrit en nombre décimal (`0.02` signifie 2 %).

```python
if rendement > 0.02:
    print("forte hausse")
elif rendement > 0:
    print("hausse")
elif rendement == 0:
    print("stable")
elif rendement >= -0.02:
    print("baisse")
else:
    print("forte baisse")
```

Qu'affiche-t-il quand `rendement` vaut `0.035`, puis `0.02`, puis `-0.02`, puis `-0.031` ?

--- solution ---

Pour chaque valeur, on teste les conditions dans l'ordre et on s'arrête à la première vraie.

- `0.035` : `0.035 > 0.02` est vraie dès la première condition. Le programme affiche `forte hausse`. La condition `0.035 > 0` est vraie elle aussi, mais elle n'est jamais testée.
- `0.02` : `0.02 > 0.02` est fausse, car l'inégalité est stricte ; `0.02 > 0` est vraie. Le programme affiche `hausse`.
- `-0.02` : les trois premières conditions sont fausses ; `-0.02 >= -0.02` est vraie (inégalité large). Le programme affiche `baisse`.
- `-0.031` : les quatre conditions sont fausses, donc le bloc `else` s'exécute : `forte baisse`.

Les valeurs `0.02` et `-0.02` sont des **frontières** : c'est le choix entre `>` et `>=` qui décide de leur branche. Quand tu écris un programme à partir d'une règle, cherche dans le texte de la règle à quelle catégorie appartient chaque frontière.
:::

L'ordre des conditions compte, et c'est la source de la plupart des erreurs de logique dans un bloc conditionnel.

:::exemple titre="Un elif mal placé"
Un analyste a écrit :

```python
if rendement > 0:
    print("hausse")
elif rendement > 0.02:
    print("forte hausse")
```

Qu'affiche ce programme quand `rendement` vaut `0.035` ? Existe-t-il une valeur de `rendement` pour laquelle il affiche `forte hausse` ?

--- solution ---

1. Avec `0.035`, la première condition, `0.035 > 0`, est vraie : le programme affiche `hausse`, puis s'arrête.
2. Pour atteindre le `elif`, il faut que la première condition soit fausse, c'est-à-dire que `rendement <= 0`. Mais alors `rendement > 0.02` est fausse elle aussi. Aucune valeur n'atteint le bloc `forte hausse` : ce bloc ne s'exécutera jamais.
3. Python n'affiche aucun message : le code est grammaticalement correct, c'est sa logique qui est fausse. La correction consiste à tester d'abord la condition la plus exigeante, `rendement > 0.02`, puis `rendement > 0`.
:::

Il faut aussi distinguer une chaîne `if ... elif` de plusieurs `if` successifs. Dans le programme suivant, les deux `if` sont **indépendants** : chacun est testé, quel que soit le résultat de l'autre.

```python
if rendement > 0:
    print("hausse")
if rendement > 0.02:
    print("forte hausse")
```

Avec `rendement = 0.035`, il affiche deux lignes, `hausse` puis `forte hausse`. Utilise `elif` quand les cas s'excluent (une séance a une seule catégorie) ; utilise des `if` successifs quand plusieurs règles peuvent s'appliquer en même temps (plusieurs alertes différentes, par exemple).

Enfin, un bloc peut lui-même contenir une instruction `if` : on parle de conditions **imbriquées**. Chaque niveau ajoute 4 espaces.

```python
if position > 0:
    if prix <= stop:
        print("vendre : stop atteint")
    else:
        print("conserver")
else:
    print("aucune position")
```

Ici, le prix n'est comparé au stop (le prix de vente de protection fixé à l'avance) que si l'on détient des titres. Le `else` de la ligne 4 est aligné avec le `if` de la ligne 2, auquel il appartient ; celui de la ligne 6 est aligné avec le `if` de la ligne 1.

Le script suivant (exemple fictif) calcule des frais de courtage par tranches. Les tranches sont testées de la plus basse à la plus haute : chaque `elif` n'est atteint que si les montants plus petits ont été écartés.

:::python
```python
montant = 2500.0
if montant < 1000:
    taux = 0.006
elif montant < 10000:
    taux = 0.004
else:
    taux = 0.0025
frais = montant * taux
print(f"Montant de l'ordre : {montant:.2f} EUR")
print(f"Taux appliqué : {taux * 100:.2f} %")
print(f"Frais : {frais:.2f} EUR")
```
```sortie
Montant de l'ordre : 2500.00 EUR
Taux appliqué : 0.40 %
Frais : 10.00 EUR
```
:::

Remarque que la variable `taux` reçoit une valeur dans **chaque** branche, y compris le `else`. Si une branche l'oubliait, l'instruction `frais = montant * taux` provoquerait une `NameError` pour les montants qui passent par cette branche, et pour eux seulement : encore une raison de tester chaque branche.

:::point id=P3 type=nombre reponse="2"
La variable `rendement` vaut `0.035`. Combien de lignes ce programme affiche-t-il ? Donne un entier.

```python
if rendement > 0:
    print("hausse")
if rendement > 0.02:
    print("forte hausse")
```
:::

## Erreurs dans un bloc conditionnel {#S4}

Tu connais, depuis le chapitre C1, deux familles d'erreurs : les **erreurs de syntaxe** (dont les `IndentationError`), détectées avant toute exécution, et les **exceptions**, qui arrêtent le programme sur la ligne fautive pendant l'exécution. Les blocs conditionnels en produisent de nouvelles, et en ajoutent une troisième famille, plus dangereuse.

:::definition id=def-erreur-logique titre="Erreur de logique"
Une **erreur de logique** est une erreur qui ne produit aucun message : le programme s'exécute jusqu'au bout, mais il ne fait pas ce que son auteur voulait. Python ne peut pas la détecter, car il ne connaît pas ton intention ; seul un test, qui compare la sortie à la sortie attendue, la révèle.
:::

Le tableau suivant regroupe les messages que provoquent les erreurs les plus fréquentes dans un bloc conditionnel. Ils ont été vérifiés avec Python 3.11 à 3.14 ; seule la dernière ligne du message est recopiée.

| Ce qui est écrit | Dernière ligne du message | Ligne indiquée par `File ..., line` |
|---|---|---|
| `if prix > seuil` (deux-points oublié) | `SyntaxError: expected ':'` | celle du `if` |
| `if prix = seuil:` | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` | celle du `if` |
| `if prix > seuil:` suivi d'une ligne non décalée | `IndentationError: expected an indented block after 'if' statement on line 3` | la ligne qui suit le `if` ; le message rappelle le numéro du `if` (ici 3) |
| une ligne décalée sans raison | `IndentationError: unexpected indent` | la ligne décalée |
| une ligne décalée d'un nombre d'espaces qui ne correspond à aucun bloc | `IndentationError: unindent does not match any outer indentation level` | la ligne mal alignée |
| un `elif` ou un `else` séparé de son `if` par une ligne non décalée | `SyntaxError: invalid syntax` | celle du `elif` ou du `else` |
| `else if condition:` au lieu de `elif condition:` | `SyntaxError: expected ':'` | celle du `else` |
| `if prix > seuil:` avec `prix` de type `str` et `seuil` de type `int` | `TypeError: '>' not supported between instances of 'str' and 'int'` | celle du `if`, pendant l'exécution |

Trois remarques pour lire ce tableau.

- Dans le deuxième message, Python propose `==` ou `:=`. Le second est un opérateur avancé que tu n'utiliseras pas dans ce module : la correction est `==`.
- Pour un bloc manquant, la ligne signalée n'est **pas** celle du `if` : c'est la ligne suivante, là où Python attendait un décalage. Le numéro du `if` apparaît à la fin du message (`on line 3`).
- Un `elif` ou un `else` n'a de sens que juste après le bloc d'un `if`. Une ligne non décalée placée entre les deux termine l'instruction `if` ; le `elif` qui suit n'a plus de `if` auquel se rattacher. Python signale alors le `elif`, alors que la ligne à corriger est souvent celle qui le précède. Le même message apparaît pour un `elif` placé après le `else` (Python 3.14 précise alors la cause).

:::exemple titre="Lire les messages successifs d'un script"
Ce script, enregistré sous le nom `volume.py` (exemple fictif), compare le volume échangé dans la séance à son volume moyen. Les lignes sont numérotées de 1 à 8.

```python
volume = 1800
moyenne = 1200
if volume > 1.5 * moyenne:
print("Volume anormalement élevé")
elif volume < 0.5 * moyenne
    print("Volume anormalement faible")
else:
    print("Volume normal")
```

Prévois le message du premier lancement, puis celui du deuxième lancement après une seule correction, puis la sortie finale.

--- solution ---

**Premier lancement.** Python lit le fichier dans l'ordre. La ligne 3 est un `if` correct, mais la ligne 4 n'est pas décalée : le bloc manque.

```text
  File "C:\Users\toi\quant\volume.py", line 4
    print("Volume anormalement élevé")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 3
```

Avec Python 3.11 et 3.12, la ligne de repère sous l'instruction ne contient qu'un seul `^` ; le reste du message est identique. Rien n'est affiché avant le message : c'est une erreur de syntaxe, aucune ligne n'a été exécutée. On ajoute 4 espaces au début de la ligne 4.

**Deuxième lancement.** La ligne 5 n'a pas de deux-points :

```text
  File "C:\Users\toi\quant\volume.py", line 5
    elif volume < 0.5 * moyenne
                               ^
SyntaxError: expected ':'
```

Cette erreur existait dès le départ, mais Python s'arrête à la première erreur de syntaxe qu'il rencontre : chaque correction fait apparaître la suivante. On ajoute `:` à la fin de la ligne 5.

**Troisième lancement.** Le script s'exécute. `1.5 * moyenne` vaut `1800.0`, et `1800 > 1800.0` est fausse, car l'inégalité est stricte ; `1800 < 600.0` est fausse ; le bloc `else` affiche `Volume normal`. Si la règle voulait classer « anormalement élevé » un volume égal à une fois et demie la moyenne, c'est `>=` qu'il fallait écrire : une erreur de logique que seul un test à la frontière révèle.
:::

Les erreurs de logique d'un bloc conditionnel se ramènent souvent à l'une de ces trois causes : des conditions dans le mauvais ordre (l'exemple « Un elif mal placé » de la section précédente), une frontière du mauvais côté (`>` au lieu de `>=`), et `==` écrit à la place de `=`. La dernière mérite un exemple, car elle ne laisse aucune trace.

```python
frais = 0
if montant > 1000:
    frais == montant * 0.002
print(frais)
```

L'auteur voulait des frais de 0,2 % du montant pour un ordre de plus de 1 000 EUR (règle fictive). Mais la ligne 3 **compare** `frais` à `montant * 0.002` et jette le résultat : `frais` vaut toujours 0, et le programme affiche `0` sans aucun message, quel que soit `montant`.

:::methode titre="Tester un bloc conditionnel"
1. Pour chaque branche, choisis une valeur qui doit y mener, prévois la sortie, puis exécute et compare.
2. Ajoute les valeurs frontières, exactement égales aux seuils, et décide à partir du texte de la règle dans quelle branche chacune doit tomber.
3. Si une branche n'est jamais atteinte, quelle que soit la valeur, regarde l'ordre des conditions : une condition plus large placée avant elle l'intercepte.
4. Après chaque correction, refais **tous** les tests, pas seulement celui qui échouait.
:::

:::point id=P4 type=nombre reponse="5"
Quel numéro de ligne la ligne `File ..., line ...` du message indique-t-elle quand on lance ce script de six lignes ? Donne un entier.

```python
rendement = -0.01
if rendement > 0:
    print("hausse")
print("contrôle terminé")
elif rendement < 0:
    print("baisse")
```
:::

## Application : règles de décision en finance {#S5}

Une règle de décision transforme des données de marché en catégories ou en actions. Les seuils d'une telle règle sont des choix de l'analyste, pas des lois du marché : ce qui compte, c'est qu'ils soient écrits noir sur blanc, frontières comprises, pour que le code puisse les appliquer sans ambiguïté.

:::finance faits="sp500_var_2022_pct,sp500_var_2023_pct,sp500_var_2024_pct,sp500_var_2025_pct"
Le S&P 500 est un indice de prix des grandes entreprises américaines ; ses variations ci-dessous ne comptent pas les dividendes. De clôture de fin d'année à clôture de fin d'année, il a varié de -19,44 % en 2022 (du 2021-12-31 au 2022-12-30), de +24,23 % en 2023 (jusqu'au 2023-12-29), de +23,31 % en 2024 (jusqu'au 2024-12-31) et de +16,39 % en 2025 (jusqu'au 2025-12-31).

Classons chaque année avec une règle choisie pour l'exemple, qui n'est pas une norme de marché : « année de baisse » si la variation $v$, en %, vérifie $v < 0$ ; « hausse modérée » si $0 \leq v < 20$ ; « forte hausse » si $v \geq 20$. La règle se traduit par une chaîne `if ... elif ... else` à trois branches, dans laquelle chaque frontière (0 et 20) appartient à la catégorie du dessus. On obtient : 2022, année de baisse ; 2023 et 2024, forte hausse ; 2025, hausse modérée. Ce classement décrit le passé et ne dit rien des années à venir.
:::

:::python
```python
variation = -19.44   # S&P 500, variation de l'année 2022, en %
if variation < 0:
    regime = "année de baisse"
elif variation < 20:
    regime = "hausse modérée"
else:
    regime = "forte hausse"
print(f"Variation : {variation:+.2f} % ({regime})")
```
```sortie
Variation : -19.44 % (année de baisse)
```
:::

Le format `:+.2f` affiche le signe, `+` ou `-`, devant le nombre. Remplace `-19.44` par chacune des trois autres variations, relance, et vérifie que tu retrouves le classement du paragraphe précédent. Remarque que la deuxième condition s'écrit `variation < 20` et non `0 <= variation < 20` : quand Python l'évalue, il sait déjà que `variation < 0` est fausse.

:::finance faits="spy_2025_min_pct,spy_2025_max_pct"
Une règle de surveillance du risque signale les séances extrêmes. En 2025, le plus faible rendement journalier de SPY (ETF qui réplique le S&P 500, cours ajustés des dividendes) a été de -5,85 %, lors de la séance du 2025-04-04, et le plus fort de +10,50 %, lors de la séance du 2025-04-09, moins d'une semaine plus tard.

Avec un seuil d'alerte de 5 % en valeur absolue, choisi pour l'exemple, la condition s'écrit `rendement <= -0.05 or rendement >= 0.05`, où `rendement` est écrit en nombre décimal. Par la première loi de De Morgan, elle a la même valeur que `not (-0.05 < rendement and rendement < 0.05)`, c'est-à-dire `not (-0.05 < rendement < 0.05)`. Les deux séances citées déclenchent l'alerte, l'une par la première partie du `or`, l'autre par la seconde. Une alerte ne dit pas quoi faire : elle signale qu'une séance sort de l'ordinaire et mérite d'être examinée.
:::

Les deux derniers exercices du chapitre mettent ces outils en pratique, dans l'app : réparer une alerte de prix qui contient deux fautes signalées par Python et une faute de logique, puis écrire la décision d'exécution d'un ordre à cours limité. Dans les deux cas, ton programme est relancé avec d'autres valeurs que celles de départ : un programme qui ne marche que pour l'exemple fourni échoue.

:::point id=P5 type=nombre reponse="3"
La variable `v` vaut 20. Quel nombre ce programme affiche-t-il ?

```python
if v < 0:
    print(1)
elif v < 20:
    print(2)
else:
    print(3)
```
:::

## Comme en entretien : FizzBuzz {#S6}

Un petit exercice est devenu un classique des entretiens de programmation. Pour un entier `n`, il faut afficher `Fizz` si `n` est un multiple de 3, `Buzz` si c'est un multiple de 5, `FizzBuzz` si c'est un multiple des deux, et le nombre lui-même dans les autres cas. Il ne demande aucune astuce : il vérifie que tu sais ranger des questions dans le bon ordre.

Un nombre est un multiple de 3 quand le reste de sa division par 3 est nul, ce qui s'écrit `n % 3 == 0`. Donner un nom à chaque réponse rend la suite facile à lire.

:::python
```python
n = 15
trois = n % 3 == 0
cinq = n % 5 == 0
if trois and cinq:
    print("FizzBuzz")
elif trois:
    print("Fizz")
elif cinq:
    print("Buzz")
else:
    print(n)
```
```sortie
FizzBuzz
```
:::

Le cas `trois and cinq` est le plus exigeant : il doit passer en premier. Placé après `elif trois`, il ne serait jamais atteint, car tout multiple de 15 est aussi un multiple de 3 et serait arrêté par cette question plus large.

:::point id=P6 type=texte reponse="Buzz"
Dans le programme ci-dessous, `n` vaut 20. Quel mot affiche-t-il ?

```python
if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")
else:
    print(n)
```
:::

## Récapitulatif {#S7}

:::resume
- Une comparaison (`==`, `!=`, `<`, `<=`, `>`, `>=`) vaut `True` ou `False`. `=` range une valeur, `==` compare.
- Un texte n'est jamais égal à un nombre ; comparer un texte et un nombre avec `<` ou `>` provoque une `TypeError`. Ne teste pas l'égalité exacte de deux décimaux calculés : compare leur écart à une tolérance.
- `and` exige que les deux conditions soient vraies, `or` qu'au moins une le soit (ou inclusif), `not` inverse. Priorités : calculs, comparaisons, `not`, `and`, `or` ; en cas de doute, mets des parenthèses.
- De Morgan : `not (A and B)` vaut `(not A) or (not B)` ; `not (A or B)` vaut `(not A) and (not B)`.
- `A and B` n'évalue pas B si A est fausse ; `A or B` n'évalue pas B si A est vraie. Place en premier la condition qui protège la suivante.
- `if condition:` puis un bloc indenté de 4 espaces ; `elif` et `else` sont alignés sur le `if`. Seul le bloc de la première condition vraie s'exécute ; l'ordre des conditions compte.
- Messages typiques : `expected ':'`, `Maybe you meant '=='`, `expected an indented block` (signalé sur la ligne qui suit l'en-tête), `unexpected indent`, `invalid syntax` sur un `elif` détaché de son `if`.
- Une erreur de logique ne produit aucun message : teste chaque branche et chaque frontière.
:::

:::references
- [python-tutoriel-fr] couvre : l'instruction `if` avec ses parties `elif` et `else`, les opérateurs de comparaison, les opérateurs booléens `and`, `or` et `not`, leurs priorités et leur évaluation de gauche à droite qui s'arrête dès que le résultat est connu, puis les erreurs de syntaxe et les exceptions ; en français, à lire après ce chapitre, car ce tutoriel suppose que tu as déjà un peu programmé.
- [mit-6-0001] couvre : en anglais, pour des débutants, les expressions booléennes, les opérateurs de comparaison et les branchements avec if, elif et else, présentés dans les premières séances du cours.
:::
