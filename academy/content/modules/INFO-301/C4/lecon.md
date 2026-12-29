## Un programme que l'on relit {#S1}

:::presentation
Un programme juste mais illisible devient vite un programme faux : personne n'ose le changer, ou quelqu'un le change sans le comprendre. Ce chapitre montre les habitudes des équipes sérieuses : des noms clairs, des types, un linter, et une relecture.
:::

:::objectifs
- Choisir des noms et une forme que tout le monde lit de la même façon.
- Annoter une fonction avec ses types, et savoir ce que Python en fait.
- Comprendre un avertissement de linter et corriger sa cause.
- Relire un changement, du but au détail.
:::

La règle de style de Python s'appelle **PEP 8**. Elle part d'une remarque simple : on lit le code bien plus souvent qu'on ne l'écrit.

## Des noms et une forme {#S2}

:::definition id=def-style titre="Les conventions de Python"
- Variables et fonctions : `prix_moyen`, en minuscules, avec des tirets bas.
- Constantes : `SEANCES_PAR_AN`, en majuscules.
- Classes : `Portefeuille`, une majuscule au début de chaque mot.
- Quatre espaces par niveau, 79 caractères par ligne au plus. Une équipe peut choisir une limite plus grande, jusqu'à 99.
:::

Un nombre sans nom est un **nombre magique**. `0.005` ne dit rien. `TAUX` dit tout, et ne se change qu'à un endroit.

:::point id=P1 type=nombre reponse="5"
Une ligne est décalée de 3 niveaux de 4 espaces, puis contient 72 caractères. De combien dépasse-t-elle la limite de 79 ?
:::

## Annoncer les types {#S3}

:::definition id=def-types titre="Annotation de type"
`def moyenne(p: list[float]) -> float:` annonce une liste de nombres en entrée, et un nombre en sortie. Python enregistre l'annonce, sans la vérifier. Un **vérificateur de types** lit tout le programme et compare les annonces aux appels, sans rien lancer.
:::

```python
def double(x: int) -> int:
    return x * 2

print(double(4))
print(double("ab"))
```

Un type utile entre tous : « un nombre, **ou** `None` ». Il oblige à prévoir la réponse absente.

:::point id=P2 type=nombre reponse="1"
Dans `def f(a: int, b, c: str = "x") -> bool`, combien de paramètres n'ont pas d'annotation ?
:::

## Écouter le linter {#S4}

:::definition id=def-linter titre="Linter"
Un linter lit le programme, sans l'exécuter, et signale les lignes suspectes : un nom jamais lu, un mot de Python remplacé, une valeur par défaut partagée, un `except` trop large. Un **formateur** va plus loin : il réécrit la forme à ta place.
:::

:::propriete id=prop-defaut titre="Une valeur par défaut est créée une seule fois"
Python calcule les valeurs par défaut au moment où il lit la définition. Tous les appels qui ne donnent rien reçoivent **le même** objet.
:::

:::demonstration de=prop-defaut
Avec `def ajoute(x, liste=[])`, la liste vide $L$ est créée à la lecture de la ligne. Au premier appel, `ajoute(1)` écrit dans $L$, qui contient alors 1. Au deuxième, `ajoute(2)` reçoit encore $L$ : elle contient 1, puis 2.
:::

:::methode titre="Une liste ou un dictionnaire par défaut"
1. Écris `liste=None` dans la définition.
2. Dans la fonction : `if liste is None:`, puis `liste = []`.
:::

:::point id=P3 type=nombre reponse="4"
`def ajoute(x, liste=[])` ajoute `x` et rend la liste. On l'appelle 4 fois sans donner de liste. Combien d'éléments contient la liste rendue au dernier appel ?
:::

## Relire {#S5}

:::definition id=def-relire titre="Liste de contrôle d'une relecture"
1. **Le but** : que doit faire ce changement ?
2. **Les essais** : passent-ils ? Y en a-t-il un nouveau ?
3. **Le calcul** : les bornes, la liste vide, le zéro, l'unité, le temps.
4. **La clarté** : les noms, les fonctions trop longues, les copies.
5. **La forme** : c'est le travail de la machine.
:::

:::point id=P4 type=nombre reponse="11"
Une fonction rend les écarts entre prix voisins. On lui donne 12 prix. Combien de valeurs doit-elle rendre ?
:::

## Comme en entretien {#S6}

:::exemple titre="Relire quatre lignes"
Que dirais-tu de ce code ?

`def f(l, r=[]):` puis, dans la boucle, `if x: r.append(x * 1.2)`, et enfin `return r`.

--- solution ---

D'abord le calcul : `r=[]` est partagée entre les appels, et `if x` saute les zéros. Ensuite la clarté : que veut dire 1,2 ? Un nom comme `TVA` ou `HAUSSE` le dirait. `f`, `l` et `r` ne disent rien. Je poserais deux questions : « Que rend le deuxième appel ? » et « Un prix de 0 doit-il disparaître ? »
:::

:::methode titre="Avec du code écrit par une IA"
1. Demande-lui des morceaux courts, avec leurs essais.
2. Lis chaque ligne. Si tu ne peux pas l'expliquer, demande, ou récris.
3. Ajoute toi-même un cas limite auquel elle n'a pas pensé.
4. Passe le linter et le vérificateur de types, comme pour ton propre code.
:::

**Ton tour.** Reprends un programme que tu as écrit il y a un mois. Combien de temps te faut-il pour l'expliquer à voix haute ?

## Récapitulatif {#S7}

:::resume
- Un nom dit ce que c'est, une constante remplace un nombre magique.
- Python lit les types sans les vérifier : un outil le fait.
- Jamais de liste vide par défaut, jamais de `except:` seul.
- `is None`, pas `== None`, ni `if not x`.
- Relire : le but, les essais, le calcul, la clarté.
:::

:::references
- [pep-8] couvre : noms, longueur des lignes, espaces et commentaires ; gratuit, en anglais.
- [python-tutoriel-fr] couvre : valeurs par défaut et annotations de fonctions ; gratuit, en français.
:::
