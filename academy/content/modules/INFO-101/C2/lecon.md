## Variables et affectation {#S1}

:::presentation
Un programme manipule des valeurs : un prix, une quantité d'actions, le nom d'un titre, le résultat d'un test. Ce chapitre explique comment Python **nomme** ces valeurs (les variables), de quelle **nature** elles sont (les types) et comment il **calcule** avec elles (les expressions). Tout le reste du cursus repose là-dessus : un rendement, une moyenne ou un backtest ne sont que des expressions écrites sur des variables du bon type.

L'objectif est précis : savoir prévoir, avant d'exécuter, ce que contient chaque variable et ce qu'affiche chaque ligne. C'est cette capacité, et non la mémoire de quelques commandes, qui te permettra ensuite de trouver seul l'erreur dans un programme.
:::

:::objectifs
- Créer et modifier des variables, et suivre leurs valeurs ligne par ligne avec un tableau de trace.
- Reconnaître les types `int`, `float`, `str` et `bool`, et prévoir le type du résultat d'une opération.
- Convertir une valeur avec `int()`, `float()`, `str()` et `bool()`, et prévoir quand la conversion échoue.
- Prévoir la valeur d'une expression qui utilise les priorités et les opérateurs `/`, `//`, `%` et `**`.
- Afficher un résultat avec une f-string et un format (`:.2f`, `:.1%`).
:::

Au chapitre précédent, tu as lancé des scripts qui affichent du texte. Pour calculer, un programme doit garder des valeurs en mémoire et les retrouver plus loin : c'est le rôle des variables. Voici un script de quatre lignes qui calcule la valeur d'une position de 15 actions achetées 52,40 EUR (exemple fictif).

:::python
```python
prix = 52.4
quantite = 15
valeur = prix * quantite
print(valeur)
```
```sortie
786.0
```
:::

La première ligne ne dit pas « prix est égal à 52.4 » au sens des mathématiques. Elle donne un ordre : « range la valeur 52.4 et attache-lui le nom `prix` ». Ensuite, chaque fois que Python rencontre le nom `prix`, il le remplace par la valeur rangée.

:::definition id=def-variable titre="Variable et affectation"
Une **variable** est un nom qui désigne une valeur rangée en mémoire. L'instruction d'**affectation** `nom = expression` s'exécute en deux temps :

1. Python calcule la valeur de l'expression écrite à droite du signe `=`, avec les valeurs que les variables ont **à cet instant** ;
2. il attache le nom écrit à gauche à cette valeur. Si le nom désignait déjà une valeur, l'ancienne est oubliée.

Une variable doit avoir reçu une valeur avant d'être utilisée : sinon Python s'arrête avec une `NameError`.
:::

Comme le côté droit est calculé avant d'être rangé, une variable peut apparaître des deux côtés du signe `=`. L'instruction `quantite = quantite + 5` se lit : « prends la valeur actuelle de `quantite`, ajoute 5, et range le résultat dans `quantite` ». Python offre une écriture courte pour ces mises à jour : `quantite += 5` signifie exactement `quantite = quantite + 5`. De même, `-=`, `*=`, `/=` et `//=` existent.

:::attention
Le signe `=` de Python n'est pas l'égalité des mathématiques. `x = x + 1` est absurde en mathématiques, mais en Python c'est une mise à jour. Autre conséquence : `valeur = prix * quantite` calcule une valeur **une seule fois**, au moment où la ligne s'exécute. Si `prix` change ensuite, `valeur` ne change pas. Une variable Python n'est pas une cellule de tableur qui se recalcule toute seule.
:::

Un nom de variable obéit à quelques règles :

- il ne contient que des lettres, des chiffres et le tiret bas `_` (pas d'espace, pas de tiret `-`) ;
- il ne commence pas par un chiffre : `prix2` est valide, `2prix` provoque une `SyntaxError` ;
- les majuscules comptent : `Prix` et `prix` sont deux variables différentes ;
- il n'est pas un mot réservé du langage, comme `if`, `for`, `class` ou `True`.

L'usage en Python est d'écrire les noms en minuscules, sans accents (Python les accepte, mais ils compliquent la saisie et le partage du code), avec des mots séparés par `_` : `prix_achat`, `nb_actions`, `quantite`. Choisis des noms qui disent ce que la variable contient ; tu reliras ton code dans trois mois.

:::methode titre="Faire un tableau de trace"
Pour prévoir ce que fait un programme, dessine un tableau : une colonne par variable, une ligne par instruction exécutée. Pour chaque instruction :

1. calcule le côté droit avec les valeurs de la ligne **précédente** du tableau ;
2. écris le résultat dans la colonne de la variable affectée ;
3. recopie les autres colonnes sans les changer.

C'est lent au début, puis cela devient un réflexe. C'est la méthode de base pour trouver une erreur : on compare ce que le tableau prévoit à ce que le programme affiche.
:::

:::exemple titre="Trace d'un programme de quatre lignes"
Que valent `a` et `b` après l'exécution de ces quatre lignes ?

```python
a = 3
b = 10
a = a + b
b = a - b
```

--- solution ---

| instruction | `a` | `b` |
|---|---|---|
| `a = 3` | 3 | pas encore définie |
| `b = 10` | 3 | 10 |
| `a = a + b` | 13 | 10 |
| `b = a - b` | 13 | 3 |

À la troisième ligne, le côté droit utilise les valeurs de la ligne précédente : 3 + 10 = 13, rangé dans `a`. À la quatrième ligne, `a` vaut déjà 13 : 13 − 10 = 3, rangé dans `b`. À la fin, `a` vaut 13 et `b` vaut 3 : `b` a reçu l'ancienne valeur de `a`.
:::

:::point id=P1 type=nombre reponse="17"
On exécute `x = 5`, puis `x = x * 2`, puis `x += 7`. Que vaut `x` à la fin ?
:::

## Les quatre types de base {#S2}

Chaque valeur a un **type**, qui dit de quelle sorte de valeur il s'agit et quelles opérations sont permises sur elle. La fonction `type()` donne le type d'une valeur.

:::definition id=def-types titre="Les types int, float, str et bool"
- `int` (de *integer*, entier) : un nombre entier, positif, négatif ou nul, sans limite de taille. Exemples : `42`, `-7`, `0`.
- `float` (nombre à virgule flottante) : un nombre décimal, écrit avec un **point** et non une virgule. Exemples : `52.4`, `0.05`, `3.0`, `-1.5`. L'écriture `2e6` signifie $2 \times 10^6$ et donne le `float` `2000000.0`.
- `str` (de *string*, chaîne de caractères) : un texte, écrit entre guillemets `"..."` ou entre apostrophes `'...'`. Exemples : `"XYZ"`, `"52.4"`, `""` (la chaîne vide).
- `bool` (booléen) : une des deux valeurs `True` (vrai) ou `False` (faux). C'est le résultat d'une comparaison comme `prix > 50`.
:::

Les comparaisons s'écrivent `<`, `<=`, `>`, `>=`, `==` (égal) et `!=` (différent). Attention : `==` compare, alors que `=` affecte. Les valeurs `3`, `3.0` et `"3"` sont trois valeurs différentes : un `int`, un `float` et une chaîne. Les deux premières représentent le même nombre, la troisième est un texte d'un caractère.

:::python
```python
prix = 52.4
quantite = 15
ticker = "XYZ"
en_hausse = prix > 50
print(type(prix), type(quantite), type(ticker), type(en_hausse))
print(3 == 3.0, 3 == "3")
```
```sortie
<class 'float'> <class 'int'> <class 'str'> <class 'bool'>
True False
```
:::

En Python, le type appartient à la valeur, pas au nom. Après `x = 3`, puis `x = "trois"`, la variable `x` désigne d'abord un `int`, puis un `str`. C'est commode, mais cela oblige à savoir à chaque ligne quel type contient chaque variable : c'est une source fréquente d'erreurs de débutant.

La règle suivante permet de prévoir le type du résultat d'un calcul sans le faire.

:::propriete id=prop-type-resultat titre="Type du résultat d'une opération arithmétique" admis=python-tutoriel-fr
Soient deux nombres `a` et `b`.

1. La division `a / b` donne **toujours** un `float`, même quand elle tombe juste : `6 / 3` vaut `2.0`.
2. Si `a` et `b` sont deux `int`, alors `a + b`, `a - b`, `a * b`, `a // b` et `a % b` sont des `int`, ainsi que `a ** b` quand `b` est positif ou nul.
3. Dès qu'un des deux opérandes est un `float`, le résultat de ces opérations est un `float` : Python convertit l'`int` en `float` avant de calculer. Ainsi `7 * 2.0` vaut `14.0`. (Seule exception, hors programme : un nombre négatif élevé à une puissance non entière, comme `(-8.0) ** 0.5`, donne un nombre complexe.)
:::

Pourquoi cette règle ? La division de deux entiers ne tombe pas toujours juste (`7 / 2` vaut `3.5`). Pour `/`, Python choisit donc un type de résultat qui dépend seulement de l'opérateur et des types des opérandes, jamais des valeurs : `6 / 3` et `7 / 2` ont le même type. C'est ce qui rend le comportement prévisible. L'opérateur `**` entre deux `int` est la seule exception à retenir : son type dépend du signe de l'exposant, car `2 ** 3` vaut l'`int` `8` mais `2 ** -1` vaut le `float` `0.5` (un exposant négatif donne en général un résultat non entier). Ces règles sont celles du langage : vérifie-les toi-même avec `type()` dans l'interpréteur interactif.

:::point id=P2 type=texte reponse="float"
Quel est le type de la valeur de l'expression `8 / 4` ? Réponds par le nom du type Python.
:::

Un `float` est stocké en binaire avec un nombre limité de chiffres. La plupart des décimaux, comme 0,1, n'ont pas d'écriture binaire exacte : Python garde la valeur représentable la plus proche. L'écart est minuscule, mais il se voit.

:::python
```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(abs((0.1 + 0.2) - 0.3) < 1e-9)
```
```sortie
0.30000000000000004
False
True
```
:::

:::attention
Ne compare jamais deux `float` avec `==` : compare plutôt l'écart, comme `abs(x - y) < 1e-9` (`abs` donne la valeur absolue). Pour des montants qui doivent tomber juste au centime, les logiciels comptables calculent souvent en centimes, avec des `int`, qui sont exacts.
:::

Les chaînes ont leurs propres opérations : `+` colle deux chaînes bout à bout (concaténation), `*` répète une chaîne un nombre entier de fois, et `len()` donne le nombre de caractères. Le même symbole fait donc des choses différentes selon le type des opérandes.

:::exemple titre="Chaînes et nombres"
Prévois ce qu'affiche chaque ligne, ou l'erreur qu'elle provoque.

```python
a = "52"
b = 3
print(a * b)
print(a + str(b))
print(int(a) + b)
print(a + b)
```

--- solution ---

- `a * b` : une chaîne multipliée par un entier est répétée, ici 3 fois : la ligne affiche `525252`.
- `a + str(b)` : `str(3)` est la chaîne `"3"`, et `+` entre deux chaînes les colle : la ligne affiche `523`.
- `int(a) + b` : `int("52")` est l'entier 52, donc 52 + 3 = 55 : la ligne affiche `55`.
- `a + b` : Python refuse d'additionner une chaîne et un entier. L'exécution s'arrête sur `TypeError: can only concatenate str (not "int") to str`, qui se lit « on ne peut concaténer qu'une chaîne (pas un int) à une chaîne ».
:::

## Conversions entre types {#S3}

Les données arrivent souvent sous forme de texte : un fichier CSV, une page web ou un relevé de courtier contient des caractères, pas des nombres. Avant de calculer, il faut **convertir**. Python fournit une fonction de conversion par type.

:::definition id=def-conversions titre="Fonctions de conversion"
- `int(x)` convertit en entier. Appliquée à un `float`, elle **supprime** la partie décimale (troncature vers zéro) : `int(3.9)` vaut `3` et `int(-3.9)` vaut `-3`. Appliquée à une chaîne, la chaîne doit représenter un entier : `int("42")` vaut `42`, mais `int("3.5")` provoque une `ValueError`.
- `float(x)` convertit en `float` : `float(3)` vaut `3.0` et `float("52.4")` vaut `52.4`. La chaîne doit utiliser le point décimal : `float("52,4")` provoque une `ValueError`.
- `str(x)` donne le texte qui représente `x` : `str(52.4)` vaut `"52.4"`.
- `bool(x)` vaut `False` pour `0`, `0.0` et la chaîne vide `""`, et `True` pour tout autre nombre et toute autre chaîne, y compris `"0"` et `"False"`.
:::

Une conversion impossible n'est pas silencieuse : Python s'arrête et nomme le problème. Par exemple `float("118,40")` donne `ValueError: could not convert string to float: '118,40'`, c'est-à-dire « impossible de convertir la chaîne en float ». C'est une bonne nouvelle : une erreur qui arrête le programme se corrige en une minute, alors qu'un résultat faux qui ne déclenche aucune erreur peut passer inaperçu.

Pour les nombres écrits à la française, avec une virgule, on remplace d'abord la virgule par un point. La méthode `replace` d'une chaîne fait exactement cela : `texte.replace(",", ".")` renvoie une **nouvelle** chaîne où chaque virgule est remplacée par un point (la chaîne `texte` elle-même ne change pas).

:::finance sans_donnees="exemple fictif : une ligne de relevé de compte-titres"
Un courtier français exporte ton relevé de compte-titres. Pour une ligne, le fichier contient le prix `"118,40"` et la quantité `"25"` : deux chaînes de caractères, avec la virgule décimale française (exemple fictif). Pour obtenir la valeur de la position, il faut convertir le prix en `float` après avoir remplacé la virgule, et la quantité en `int`.

Sans conversion, deux pièges t'attendent. Le premier est bruyant : `prix_texte * quantite_texte` provoque une `TypeError`, car on ne multiplie pas deux chaînes. Le second est silencieux : si la quantité a été convertie mais pas le prix, `prix_texte * 25` ne provoque aucune erreur et fabrique la chaîne `"118,40"` répétée 25 fois. Le programme continue avec une valeur absurde. En finance, ce genre d'erreur silencieuse coûte plus cher qu'un plantage.
:::

:::python
```python
prix_texte = "118,40"
quantite_texte = "25"
prix = float(prix_texte.replace(",", "."))
quantite = int(quantite_texte)
valeur = prix * quantite
print(f"Valeur de la position : {valeur:.2f} EUR")
```
```sortie
Valeur de la position : 2960.00 EUR
```
:::

La dernière ligne utilise une f-string, présentée dans la section « Afficher un résultat : print et f-strings » : retiens pour l'instant qu'elle affiche `valeur` avec deux décimales.

:::exemple titre="Enchaîner des conversions"
Que vaut `int(float("7.9")) + int("8")` ? Et pourquoi `int("7.9")` provoque-t-il une erreur ?

--- solution ---

On évalue de l'intérieur vers l'extérieur :

1. `float("7.9")` convertit la chaîne en `float` : `7.9`.
2. `int(7.9)` supprime la partie décimale : `7` (et non 8 : `int` n'arrondit pas).
3. `int("8")` convertit la chaîne en entier : `8`.
4. `7 + 8` vaut `15`, un `int`.

En revanche, `int("7.9")` demande de lire directement la chaîne comme un entier ; or `"7.9"` contient un point, ce n'est pas l'écriture d'un entier : `ValueError`. Il faut passer par `float` d'abord.
:::

:::point id=P3 type=nombre reponse="-6"
Que vaut `int(-6.8)` ?
:::

## Expressions : opérateurs et priorités {#S4}

Une **expression** est un morceau de code qui a une valeur : `3`, `prix`, `prix * quantite + frais`. Python calcule une expression en appliquant des opérateurs. Voici les sept opérateurs arithmétiques.

| opérateur | nom | exemple | valeur |
|---|---|---|---|
| `+` | addition | `7 + 2` | `9` |
| `-` | soustraction | `7 - 2` | `5` |
| `*` | multiplication | `7 * 2` | `14` |
| `/` | division | `7 / 2` | `3.5` |
| `//` | division entière (quotient) | `7 // 2` | `3` |
| `%` | reste de la division entière (modulo) | `7 % 2` | `1` |
| `**` | puissance | `7 ** 2` | `49` |

Les opérateurs `//` et `%` répondent à deux questions concrètes : « combien de paquets complets ? » et « combien reste-t-il ? ». Avec 250 actions à livrer par lots de 30, `250 // 30` vaut 8 lots complets et `250 % 30` vaut 10 actions restantes, car $250 = 30 \times 8 + 10$.

:::definition id=def-division-entiere titre="Division entière et reste"
Soient deux entiers $a$ (le dividende) et $b$ (le diviseur), avec $b \neq 0$.

- `a // b` est le **quotient entier** $q = \left\lfloor \dfrac{a}{b} \right\rfloor$ : le plus grand entier inférieur ou égal au quotient exact $\dfrac{a}{b}$ (les crochets $\lfloor \; \rfloor$ désignent cette « partie entière par défaut »).
- `a % b` est le **reste** $r = a - b \times q$, c'est-à-dire `a - b * (a // b)`.
:::

:::propriete id=prop-reste titre="Encadrement du reste"
Si $b > 0$, alors pour tout entier $a$, avec $q$ = `a // b` et $r$ = `a % b` :
$$a = b \times q + r \quad \text{et} \quad 0 \leq r < b.$$
Autrement dit, `a % b` est toujours un entier compris entre `0` et `b - 1`, même quand `a` est négatif.
:::

:::demonstration de=prop-reste
L'idée : $q$ est le plus grand nombre entier de parts de taille $b$ que l'on peut retirer de $a$ ; ce qui reste est donc positif ou nul, mais plus petit qu'une part entière.

1. Par définition de la partie entière par défaut : $q \leq \dfrac{a}{b} < q + 1$.
2. On multiplie les trois membres par $b$. Comme $b > 0$, le sens des inégalités ne change pas : $b q \leq a < b q + b$.
3. On retranche $b q$ aux trois membres : $0 \leq a - b q < b$.
4. Par définition du reste, $a - b q = r$. Donc $0 \leq r < b$.
5. Enfin, $r = a - b q$ s'écrit aussi $a = b q + r$, ce qui termine la démonstration.
:::

La définition de `//` et cette propriété expliquent un résultat qui surprend souvent : `-7 // 2` vaut `-4`, pas `-3`. Le quotient exact vaut $-3{,}5$, et le plus grand entier inférieur ou égal à $-3{,}5$ est $-4$. Le reste vaut alors $-7 - 2 \times (-4) = 1$, qui est bien compris entre $0$ et $b - 1 = 1$. Retiens : pour un quotient négatif, `//` arrondit vers le bas, alors que `int()` supprime les décimales (vers zéro).

:::exemple titre="Quotient et reste"
Une séance de travail dure 135 minutes. Écris une expression Python qui donne le nombre d'heures complètes, puis une qui donne les minutes restantes, et calcule-les. Que valent ensuite `-17 // 5` et `-17 % 5` ?

--- solution ---

- Heures complètes : `135 // 60`. On a $60 \times 2 = 120 \leq 135 < 180 = 60 \times 3$, donc le quotient est `2`.
- Minutes restantes : `135 % 60`, qui vaut $135 - 60 \times 2 = 15$. Contrôle : $60 \times 2 + 15 = 135$, et $0 \leq 15 < 60$.
- `-17 // 5` : le quotient exact vaut $-3{,}4$ ; le plus grand entier inférieur ou égal à $-3{,}4$ est $-4$. Donc `-17 // 5` vaut `-4`.
- `-17 % 5` : $-17 - 5 \times (-4) = -17 + 20 = 3$. Contrôle avec la propriété : $5 \times (-4) + 3 = -17$ et $0 \leq 3 < 5$.
:::

Quand une expression contient plusieurs opérateurs, l'ordre de calcul est fixé par des règles de priorité, proches de celles des mathématiques.

:::definition id=def-priorites titre="Priorités des opérateurs arithmétiques"
Python calcule une expression dans cet ordre :

1. ce qui est entre parenthèses ;
2. la puissance `**` ;
3. le signe moins placé devant une valeur (moins « unaire ») : `-x` ;
4. `*`, `/`, `//` et `%`, de gauche à droite ;
5. `+` et `-`, de gauche à droite.

Exception : deux `**` successifs se calculent de droite à gauche : `2 ** 3 ** 2` vaut `2 ** 9`, soit `512`.
:::

:::python
```python
print(7 / 2, 7 // 2, 7 % 2, 7 ** 2)
print(6 / 3, -7 // 2, -7 % 2)
print(-3 ** 2, (-3) ** 2, 2 ** 3 ** 2)
```
```sortie
3.5 3 1 49
2.0 -4 1
-9 9 512
```
:::

:::attention
`-3 ** 2` vaut `-9` et non `9` : la puissance passe avant le moins unaire, donc Python calcule `-(3 ** 2)`. Écris `(-3) ** 2` si tu veux 9. De même, `100 / 4 * 2` vaut `50.0` et non `12.5`, car `/` et `*` se calculent de gauche à droite. Dans le doute, ajoute des parenthèses : elles ne coûtent rien et rendent le code lisible.
:::

:::exemple titre="Évaluer une expression pas à pas"
Que vaut `2 + 3 * 4 ** 2 // 5 % 4` ? Donne sa valeur et son type.

--- solution ---

1. La puissance d'abord : `4 ** 2` vaut `16`. Il reste `2 + 3 * 16 // 5 % 4`.
2. Puis `*`, `//` et `%`, de gauche à droite : `3 * 16` vaut `48` ; puis `48 // 5` vaut `9`, car $5 \times 9 = 45 \leq 48 < 50$ ; puis `9 % 4` vaut `1`, car $9 = 4 \times 2 + 1$.
3. Enfin l'addition : `2 + 1` vaut `3`.

Tous les opérandes sont des `int` et l'expression ne contient pas de `/` : d'après la propriété sur le type du résultat, la valeur est l'`int` `3`.
:::

:::point id=P4 type=nombre reponse="10"
Que vaut `17 % 5 + 2 ** 3` ?
:::

:::point id=P5 type=nombre reponse="-3"
Que vaut `-9 // 4` ?
:::

## Afficher un résultat : print et f-strings {#S5}

La fonction `print` écrit dans le terminal les valeurs qu'on lui donne, séparées par une espace, puis passe à la ligne. Un `float` est écrit avec tous les chiffres nécessaires pour le retrouver exactement, ce qui donne parfois des affichages comme le `0.30000000000000004` vu dans la section « Les quatre types de base ». Pour un rapport, on veut au contraire choisir le nombre de décimales : c'est le rôle des f-strings.

:::definition id=def-fstring titre="f-string"
Une **f-string** est une chaîne précédée de la lettre `f`, comme `f"Prix : {prix} EUR"`. Chaque paire d'accolades contient une expression : Python la calcule et insère le texte de sa valeur à cet endroit. Après l'expression, le signe deux-points suivi d'un **format** règle l'affichage :

- `{x:.2f}` écrit le nombre `x` avec exactement 2 décimales, arrondi (avec `.1f`, une décimale ; avec `.0f`, aucune) ;
- `{x:.1%}` multiplie `x` par 100, l'écrit avec 1 décimale et ajoute le signe `%` (avec `.2%`, deux décimales).

Le format ne change que l'affichage : la valeur rangée dans `x` reste la même.
:::

Le programme suivant calcule le rendement d'un titre acheté 80,00 EUR et revendu 86,60 EUR (exemple fictif), puis l'affiche de quatre façons.

:::python
```python
prix_achat = 80.0
prix_vente = 86.6
rendement = prix_vente / prix_achat - 1
print(rendement)
print(f"Rendement : {rendement:.4f}")
print(f"Rendement : {rendement:.2%}")
print(f"Rendement : {rendement * 100:.2f} %")
```
```sortie
0.08250000000000002
Rendement : 0.0825
Rendement : 8.25%
Rendement : 8.25 %
```
:::

La première ligne montre la valeur brute, avec son minuscule écart binaire. Les trois suivantes arrondissent seulement l'affichage. Les deux dernières donnent le même nombre de deux façons : le format `%` multiplie lui-même par 100, alors que dans la dernière ligne c'est l'expression `rendement * 100` qui le fait, et `%` n'est alors qu'un caractère de texte.

:::exemple titre="Prévoir l'affichage d'une f-string"
Un capital de 2500 EUR est placé à un taux annuel de 4,2 % (exemple fictif). Qu'affiche ce programme ?

```python
capital = 2500
taux = 0.042
print(f"Intérêts : {capital * taux:.2f} EUR, soit {taux:.1%} par an")
```

--- solution ---

1. Première accolade : `capital * taux` vaut $2500 \times 0{,}042 = 105$. C'est un `float`, car `taux` en est un. Le format `.2f` l'écrit avec deux décimales : `105.00`.
2. Deuxième accolade : `taux` vaut $0{,}042$ ; le format `.1%` le multiplie par 100, ce qui donne $4{,}2$, l'écrit avec une décimale et ajoute `%` : `4.2%`.
3. Le reste du texte est recopié tel quel. La ligne affichée est : `Intérêts : 105.00 EUR, soit 4.2% par an`.
:::

:::attention
`round(x, 2)` arrondit une valeur à 2 décimales et renvoie un `float` ; `round(x)` renvoie un `int`. Deux surprises : en cas d'égalité exacte, Python arrondit vers le nombre pair, donc `round(2.5)` vaut `2` et `round(3.5)` vaut `4` ; et `round(2.675, 2)` vaut `2.67`, parce que le `float` stocké pour 2.675 est très légèrement inférieur à 2,675. Le format `:.2f` part de la même valeur stockée et affiche aussi `2.67`. Pour des montants qui doivent être exacts au centime, calcule en centimes avec des `int`.
:::

:::point id=P6 type=nombre reponse="7.5"
Quel nombre affiche l'instruction `print(f"{7.456:.1f}")` ?
:::

## Application : un petit portefeuille {#S6}

:::finance sans_donnees="exemple fictif : portefeuille de deux actions et de liquidités"
Un portefeuille (exemple fictif) contient 40 actions A cotées 25,50 EUR, 12 actions B cotées 118,40 EUR et 559,20 EUR de liquidités. Le **poids** d'une ligne est la part de la valeur totale qu'elle représente : $w_A = \dfrac{V_A}{V}$, où $V_A$ est la valeur de la ligne A (nombre d'actions multiplié par le cours) et $V$ la valeur totale du portefeuille, liquidités comprises. Les poids de toutes les lignes ont pour somme 1, soit 100 %.

Le programme ci-dessous calcule ces grandeurs. Chaque variable a un nom qui dit ce qu'elle contient ; le calcul se lit comme les définitions.
:::

:::python
```python
nb_a = 40
prix_a = 25.5
nb_b = 12
prix_b = 118.4
liquidites = 559.2
valeur_a = nb_a * prix_a
valeur_b = nb_b * prix_b
total = valeur_a + valeur_b + liquidites
print(f"Valeur totale : {total:.2f} EUR")
print(f"Poids de A : {valeur_a / total:.1%}")
print(f"Poids de B : {valeur_b / total:.1%}")
print(f"Poids des liquidités : {liquidites / total:.1%}")
```
```sortie
Valeur totale : 3000.00 EUR
Poids de A : 34.0%
Poids de B : 47.4%
Poids des liquidités : 18.6%
```
:::

Vérifie à la main : $40 \times 25{,}5 = 1020$, $12 \times 118{,}4 = 1420{,}8$, et $1020 + 1420{,}8 + 559{,}2 = 3000$. Le poids de A vaut $\dfrac{1020}{3000} = 0{,}34$, soit 34 %. Les trois poids affichés ont pour somme $34{,}0 + 47{,}4 + 18{,}6 = 100$, ce qui contrôle le calcul.

:::exemple titre="Une erreur de priorité dans un rendement"
Le rendement simple d'un titre acheté au prix $P_0$ et revendu au prix $P_1$ est $r = \dfrac{P_1 - P_0}{P_0}$, écrit en nombre décimal. Pour un titre acheté 50 EUR et revendu 54 EUR (exemple fictif), un analyste écrit :

```python
prix_debut = 50.0
prix_fin = 54.0
rendement = prix_fin - prix_debut / prix_debut
```

Que vaut `rendement` ? Corrige la ligne.

--- solution ---

1. La division passe avant la soustraction : Python calcule d'abord `prix_debut / prix_debut`, soit `1.0`.
2. Puis `prix_fin - 1.0`, soit `53.0`. Le programme ne signale aucune erreur, mais le « rendement » vaut 53, soit 5300 % : c'est une erreur silencieuse.
3. Correction : `rendement = (prix_fin - prix_debut) / prix_debut`. Les parenthèses forcent la soustraction d'abord : $\dfrac{54 - 50}{50} = 0{,}08$, soit 8 %.
4. Une écriture équivalente est `prix_fin / prix_debut - 1`, car $\dfrac{P_1 - P_0}{P_0} = \dfrac{P_1}{P_0} - 1$. Elle est juste sans parenthèses, puisque la division passe avant la soustraction.

Un contrôle d'ordre de grandeur aurait suffi : un titre qui passe de 50 à 54 EUR ne rapporte pas 5300 %.
:::

## Synthèse et références {#S7}

:::resume
- `nom = expression` calcule d'abord le côté droit, puis attache le nom à la valeur ; une variable n'est pas une formule qui se recalcule.
- Quatre types de base : `int` (entier), `float` (décimal approché, avec un point), `str` (texte entre guillemets), `bool` (`True` ou `False`). `type()` donne le type d'une valeur.
- `/` donne toujours un `float` ; un seul `float` parmi les opérandes rend le résultat `float` ; ne compare pas deux `float` avec `==`.
- `int()` supprime les décimales, `float()` exige un point décimal, `bool()` ne vaut `False` que pour zéro et la chaîne vide.
- `a // b` est la partie entière par défaut de $\dfrac{a}{b}$, `a % b` le reste, et $0 \leq r < b$ quand $b > 0$.
- Priorités : parenthèses, `**`, moins unaire, puis `*` `/` `//` `%`, puis `+` `-` ; de gauche à droite à priorité égale, sauf `**`.
- Une f-string insère des valeurs dans un texte ; `:.2f` fixe deux décimales, `:.1%` multiplie par 100 et ajoute `%`.
:::

:::references
- [mit-6-0001] couvre : les objets et leurs types (`int`, `float`, `bool`), les conversions de type, les opérateurs et leurs priorités, et l'affectation des variables, dans les premières séances du cours ; en anglais, pensé pour des débutants en programmation.
- [python-tutoriel-fr] couvre : les nombres et les opérateurs `/`, `//`, `%` et `**`, les chaînes de caractères et les f-strings, en français ; il s'adresse à des personnes qui programment déjà : lis-le après les exercices de ce chapitre, pas à sa place.
:::
