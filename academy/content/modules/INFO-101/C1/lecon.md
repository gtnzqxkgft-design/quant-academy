## Ton premier programme {#S1}

:::presentation
Tu n'as jamais programmé, et tu vas écrire ta première ligne tout de suite. Dans l'app, Python est déjà là : tu tapes, tu touches « Lancer », tu lis ce qui sort.

En six étapes, tu construis un petit programme qui te sert : ton budget du mois, puis ce que devient l'argent mis de côté. Les nombres des exemples sont fictifs ; à la fin, tu mets les tiens.

Tu vas te tromper souvent, et c'est prévu. Un message d'erreur n'est pas une note : il te dit où regarder.
:::

:::objectifs
- Écrire et lancer un programme de quelques lignes, puis dire ce qu'il affiche avant de le lancer.
- Donner un nom à un nombre, calculer avec ce nom, afficher une phrase qui contient le résultat.
- Lire un message d'erreur : la ligne, le genre d'erreur, ce qui a été fait avant.
- Repérer un résultat faux quand Python ne dit rien.
- Calculer ce que devient une somme placée plusieurs années.
- Expliquer comment le même programme se lance sur un ordinateur, avec un fichier et un terminal.
:::

:::definition id=def-programme titre="Programme"
Un **programme** est une suite de lignes écrites dans un langage que la machine sait lire. Ici, ce langage est Python.

Python lit les lignes **de haut en bas**, une seule fois, et fait ce que chacune demande avant de passer à la suivante.
:::

:::definition id=def-sortie titre="Afficher : print"
`print(...)` affiche ce qu'on lui donne entre les parenthèses, puis passe à la ligne. Chaque `print` produit une ligne.

- **Entre guillemets**, c'est un texte. Python le recopie sans le lire : `print("450 + 30")` affiche `450 + 30`.
- **Sans guillemets**, c'est un calcul. Python le fait : `print(450 + 30)` affiche `480`.

Tout ce qui s'affiche s'appelle la **sortie** du programme.
:::

Quatre signes suffisent pour commencer : `+`, `-`, `*` pour multiplier et `/` pour diviser. Une ligne qui commence par `#` est une note pour toi : Python la saute.

:::python
```python
# Un an de téléphone
print("Par an")
print(12 * 15)
```
```sortie
Par an
180
```
:::

:::exemple titre="Lire un programme avant de le lancer"
Qu'affiche ce programme ? Réponds avant de lire la suite.

```python
print("Pain et lait")
print("3 + 2")
print(3 + 2)
```

--- solution ---

Trois `print`, donc trois lignes. Les deux premières sont entre guillemets : Python les recopie. La troisième est un calcul : Python le fait.

```text
Pain et lait
3 + 2
5
```
:::

Dire ce qu'un programme affiche **avant** de le lancer est l'exercice le plus utile de ce cours. Si ta prévision et la sortie diffèrent, tu viens de trouver ce que tu n'avais pas compris.

## Des noms pour tes nombres {#S2}

Un budget écrit avec des nombres seuls se lit mal, et se corrige encore plus mal : si le loyer change, il faut retrouver chaque endroit où il est écrit. On donne donc un nom à chaque nombre.

:::definition id=def-nom titre="Donner un nom : la variable"
`loyer = 450` range la valeur 450 sous le nom `loyer`. Cette ligne n'affiche rien. Plus bas, quand Python lit `loyer` sans guillemets, il met la valeur à la place.

Un tel nom s'appelle une **variable**. Il s'écrit sans espace, sans accent de préférence, et Python distingue les majuscules : `loyer` et `Loyer` sont deux noms différents.

Le signe `=` ne veut pas dire « est égal à ». Il veut dire « **range maintenant** le résultat de droite sous le nom de gauche ».
:::

:::attention
Python ne revient jamais en arrière. Dans `reste = 900 - loyer`, il prend la valeur de `loyer` **à ce moment-là**. Si une ligne plus basse change `loyer`, `reste` garde l'ancien résultat, tant que tu ne le recalcules pas. Un tableur, lui, recalcule tout seul : c'est une grande différence.
:::

:::exemple titre="D'une phrase à un programme"
« Je travaille 12 heures par semaine, payées 11 € de l'heure. Combien en 4 semaines ? » Écris un programme qui répond.

--- solution ---

Chaque nombre de la phrase reçoit un nom, puis le calcul se fait avec les noms.

```python
heures = 12
paie = 11
total = heures * paie * 4
print(total)
```

Il affiche `528`. Si tu passes à 15 heures, tu changes un seul nombre, à la première ligne, et le reste suit.
:::

:::definition id=def-phrase titre="Une phrase avec un nombre dedans"
`print(f"Reste : {reste} €")` affiche une phrase à trous. La lettre `f`, collée devant les guillemets, annonce les trous ; ce qui est **entre accolades** est remplacé par sa valeur. Le reste est recopié.

On peut choisir le nombre de décimales : `{reste:.2f}` en montre deux, `{reste:.0f}` n'en montre aucune. Python arrondit seulement ce qu'il affiche.
:::

:::python
```python
revenu = 950
loyer = 450
repas = 180
reste = revenu - loyer - repas
print(f"Reste : {reste} €")
```
```sortie
Reste : 320 €
```
:::

## Lire un message d'erreur {#S3}

Tu vas faire des erreurs tous les jours, et un programmeur expérimenté aussi : il les lit seulement plus vite. Python dit presque toujours où regarder. Dans l'app, son message est expliqué en français ; ailleurs il est en anglais, et tu vas apprendre à le lire.

:::definition id=def-erreurs titre="Erreur de syntaxe, exception et traceback"
Python relit d'abord **tout** le texte, puis il l'exécute.

- **Erreur de syntaxe** (`SyntaxError`) : le texte est mal écrit, par exemple une parenthèse ou un guillemet jamais refermé. Python le voit à la relecture : rien n'est exécuté, rien ne s'affiche.
- **Exception** : le texte est bien écrit, mais une ligne est impossible à exécuter. Un nom qui n'existe pas (`NameError`), une division par zéro (`ZeroDivisionError`), un texte additionné à un nombre (`TypeError`). Ce qui précède a déjà été fait.

Le message affiché quand une exception arrête le programme s'appelle un **traceback**.
:::

Voici un programme de quatre lignes, et ce que Python répond sur un ordinateur.

```python
print("Budget")
loyer = 450
print(loier)
print("Fin")
```

```text
Budget
Traceback (most recent call last):
  File "budget.py", line 3, in <module>
    print(loier)
          ^^^^^
NameError: name 'loier' is not defined. Did you mean: 'loyer'?
```

Lis-le de bas en haut :

- la dernière ligne donne le **genre** d'erreur (`NameError`) et un **message** : « le nom loier n'est pas défini. Voulais-tu dire loyer ? » ;
- `line 3` donne le **numéro de la ligne** ;
- la ligne recopiée et les `^^^^^` montrent l'endroit exact.

`Budget` s'est affiché avant : les lignes 1 et 2 avaient déjà été exécutées. `Fin` n'apparaît pas : la ligne 4 n'a jamais été atteinte.

:::propriete id=prop-traceback titre="Où lire l'information dans un traceback" admis="python-tutoriel-fr"
Dans un traceback, la dernière ligne indique le genre de l'exception, puis un message qui la décrit. Les lignes situées au-dessus donnent le contexte : le fichier et le numéro de la ligne où l'exception s'est produite, suivis de l'instruction concernée.
:::

:::propriete id=prop-execution titre="Ordre d'exécution et arrêt sur erreur"
Quand tu lances un programme :

1. s'il contient une erreur de syntaxe, Python la signale **avant toute exécution** : aucune ligne n'est exécutée, pas même celles qui précèdent l'erreur ;
2. sinon, Python exécute les lignes dans l'ordre ;
3. si une ligne provoque une exception, le programme s'arrête sur cette ligne : ce qui précède est déjà fait et affiché, ce qui suit ne le sera pas.
:::

:::demonstration de=prop-execution
**L'idée.** Python travaille en deux temps. D'abord, il lit le texte en entier et le traduit dans une forme plus simple à exécuter ; cette traduction n'est possible que si tout le texte respecte sa grammaire. Ensuite seulement, il exécute la traduction, ligne après ligne. Le point 1 décrit un échec du premier temps ; les points 2 et 3 décrivent le second. Deux expériences, que tu peux refaire, montrent ces deux temps.

**Expérience 1 : une exception.** Le programme de quatre lignes ci-dessus respecte la grammaire : la traduction réussit. À l'exécution, la ligne 1 affiche `Budget`, la ligne 2 range 450, la ligne 3 demande `loier`, qui n'existe pas : le programme s'arrête, et `Fin` n'apparaît pas. C'est le point 3.

**Expérience 2 : une erreur de syntaxe.** Remplace la ligne 4 par `print("Fin"`, sans la dernière parenthèse. Python répond :

```text
  File "budget.py", line 4
    print("Fin"
         ^
SyntaxError: '(' was never closed
```

`Budget` n'apparaît plus, alors que la ligne 1 est correcte : la traduction a échoué, l'exécution n'a pas commencé. La faute de frappe de la ligne 3 n'est pas signalée non plus : elle ne se voit qu'à l'exécution. C'est le point 1.

**Conclusion.** Une expérience ne démontre pas une règle à elle seule ; ce qui justifie la règle, c'est le travail en deux temps décrit au début, et les deux expériences en montrent les deux issues.
:::

| Dernière ligne du message | Cause habituelle | Que faire |
|---|---|---|
| `SyntaxError: '(' was never closed` | une parenthèse ouverte n'est jamais refermée | va à la ligne indiquée : c'est là qu'elle a été ouverte |
| `SyntaxError: unterminated string literal` | il manque le guillemet de fin d'un texte | ajoute le guillemet sur la ligne indiquée |
| `IndentationError: unexpected indent` | des espaces en trop au début d'une ligne | supprime le décalage |
| `NameError: name 'loier' is not defined` | faute de frappe, majuscule en trop, ou nom utilisé avant d'avoir reçu une valeur | compare avec le nom écrit plus haut |
| `ZeroDivisionError: division by zero` | division par une valeur nulle | cherche d'où vient ce zéro |
| `TypeError: ...` | opération entre des valeurs incompatibles, par exemple un texte plus un nombre | regarde ce que contient chaque nom |

:::methode titre="Réparer en quatre gestes"
1. Lis le genre d'erreur : il oriente la recherche.
2. Va à la ligne indiquée.
3. Corrige **une seule** chose : celle que le message désigne.
4. Relance, et lis le nouveau résultat. Une autre erreur peut apparaître plus loin : c'est normal, le programme va plus loin qu'avant.
:::

:::exemple titre="Deux erreurs dans le même programme"
Ce programme contient deux erreurs. Que se passe-t-il au premier lancer, puis au deuxième, après la première correction ?

```python
print("Achats")
veste = 40
sac = 46
print(f"Veste : {veste} €")
print(f"Sac : {sak} €")
print("Fin"
```

--- solution ---

**Premier lancer.** La parenthèse de la ligne 6 n'est jamais refermée : c'est une erreur de syntaxe, vue à la relecture. Rien ne s'affiche, pas même `Achats`. La faute de la ligne 5 n'est pas encore signalée, bien qu'elle soit plus haut.

**Deuxième lancer**, une fois la parenthèse ajoutée. Les lignes 1 à 4 s'exécutent et affichent deux lignes, puis la ligne 5 échoue : `NameError`, le nom `sak` n'existe pas.

**Troisième lancer**, avec `sac` à la ligne 5 : quatre lignes s'affichent, de `Achats` à `Fin`.
:::

:::point id=P4 type=nombre reponse="0"
Un programme de cinq lignes ne contient que des `print`, qui affichent chacun une ligne. À la ligne 4, la parenthèse ouverte par `print(` n'est jamais refermée. Combien de lignes le programme affiche-t-il avant le message d'erreur ?
:::

:::point id=P5 type=nombre reponse="6"
Un message se termine par `NameError: name 'quantite' is not defined`, et indique `line 7`. Le programme n'a ni ligne vide ni note. Combien de lignes ont été exécutées entièrement avant l'erreur ?
:::

Reste le cas le plus gênant : Python ne dit rien, et le résultat est faux. Il a fait ce que tu as écrit, pas ce que tu voulais. Aucun message ne t'aidera ; deux habitudes, si : vérifie de tête un cas simple, et demande-toi si le nombre est possible.

:::finance sans_donnees="exemple fictif : prix inventés pour montrer une erreur causée par une donnée manquante"
Un analyste calcule ce qu'a rapporté une action (exemple fictif) : prix de fin divisé par prix de départ, moins 1. Dans son fichier, le prix de départ manque, et la case vide a été remplacée par 0. Le calcul s'arrête sur `ZeroDivisionError: division by zero`.

Le message désigne la ligne du calcul, mais la cause est dans les données : un prix manquant n'est pas un prix nul. La bonne réaction n'est pas de faire taire l'erreur, mais de remonter à la source du zéro. En finance, un programme qui s'arrête sur une erreur visible est moins dangereux qu'un programme qui continue avec un nombre faux.
:::

## Faire travailler ton épargne {#S4}

Ton budget dit ce qui reste. Que devient cet argent si une banque te verse des intérêts, et si tu n'y touches pas ?

:::definition id=def-interets titre="Des intérêts sur les intérêts"
À 3 % par an, 200 € deviennent 200 € plus 3 % de 200 €, soit 103 % de 200 € : on multiplie par 1,03. En Python, la virgule des décimales est un **point** : `200 * 1.03`.

L'année suivante, les 3 % se comptent sur la **nouvelle** somme : on multiplie encore par 1,03. Ce sont des intérêts **composés**.

Dix années de suite, c'est dix fois la même multiplication. Python l'écrit avec deux étoiles : `1.03 ** 10` est une **puissance**, et se calcule avant la multiplication qui l'entoure.
:::

:::propriete id=prop-interets titre="Une somme placée plusieurs années"
Une somme $C$ placée à un taux annuel $t$ (écrit en nombre décimal), intérêts ajoutés chaque année, vaut $C \times (1 + t)^n$ après $n$ années.
:::

:::demonstration de=prop-interets
Au bout d'une année, la somme vaut $C + tC = C(1 + t)$ : une année multiplie par $1 + t$. Si elle vaut $C(1 + t)^k$ après $k$ années, l'année suivante la multiplie encore par $1 + t$, et elle vaut $C(1 + t)^k \times (1 + t) = C(1 + t)^{k+1}$. La formule, vraie pour $k = 1$, se transmet donc d'une année à la suivante : elle est vraie pour tout $n \geq 1$.
:::

:::exemple titre="Compter les intérêts deux fois"
Exemple fictif. 500 € sont placés à 4 % par an pendant deux ans. Combien obtient-on, et pourquoi pas 540 € ?

--- solution ---

```python
somme = 500
somme = somme * 1.04
somme = somme * 1.04
print(f"{somme:.2f} €")
```

La deuxième ligne lit `somme`, la multiplie, puis range le résultat sous le même nom : 520. La troisième repart de 520 et donne `540.80 €`. Les 80 centimes de plus sont les intérêts des 20 € gagnés la première année. Sur deux ans, c'est peu ; sur trente ans, c'est près de la moitié des intérêts.
:::

:::attention
Pour Python, la virgule sépare deux choses. `print(200 * 1,5)` ne plante pas : il affiche `200 5`, le calcul `200 * 1`, puis le nombre `5`. Écris `1.5`.
:::

:::finance faits="spy_cours_2024_12_31,spy_cours_2025_12_31,spy_var_2025_pct"
Le même calcul, à l'envers, dit ce qu'un placement a rapporté. SPY est un fonds qui suit environ 500 grandes sociétés américaines. Son cours, corrigé des dividendes, valait 577,70 dollars le 2024-12-31 et 680,06 dollars le 2025-12-31. On divise la fin par le début : $680{,}06 / 577{,}70 \approx 1{,}1772$. Un dollar est devenu 1,1772 dollar : le **rendement** est de 17,72 %. Ce nombre décrit le passé ; il ne dit rien des années suivantes.
:::

:::python
```python
debut = 577.70
fin = 680.06
gain = fin / debut - 1
print(f"{gain * 100:.2f} %")
```
```sortie
17.72 %
```
:::

## Sur un ordinateur {#S5}

Dans l'app, Python se cache derrière le bouton « Lancer ». Sur un ordinateur, tu fais les mêmes gestes toi-même. Rien ne presse : lis cette partie quand tu veux, et fais les manipulations le jour où tu as un ordinateur sous la main.

:::definition id=def-interpreteur titre="Script et interpréteur"
Sur un ordinateur, un programme Python est un fichier de texte dont le nom finit par `.py`, par exemple `budget.py`. On l'appelle un **script**.

L'**interpréteur** Python est le logiciel qui lit ce fichier et exécute ses lignes. C'est lui que tu installes quand tu « installes Python ». Pour lui donner ton fichier, tu écris une commande : `python budget.py`.
:::

:::definition id=def-terminal titre="Terminal et dossier courant"
Un **terminal** est une fenêtre où tu tapes des commandes au lieu de cliquer. Sous Windows, l'application s'appelle « Terminal » ou « PowerShell » ; sous macOS, « Terminal ». Le petit texte affiché en début de ligne quand il attend ta commande s'appelle l'**invite** : tu ne la tapes pas.

Le terminal travaille à chaque instant dans **un seul dossier**, le dossier courant. Quand tu tapes `python budget.py`, Python cherche le fichier dans ce dossier, et nulle part ailleurs.
:::

Six commandes suffisent. Elles marchent sous Windows (PowerShell) et sous macOS.

| Commande | Ce qu'elle fait |
|---|---|
| `pwd` | dit dans quel dossier tu es |
| `ls` | montre ce que contient ce dossier (`dir` marche aussi sous Windows) |
| `mkdir quant` | crée un dossier `quant` |
| `cd quant` | entre dans le dossier `quant` |
| `cd ..` | remonte d'un dossier |
| `python budget.py` | lance le programme |

:::definition id=def-chemin titre="Chemin d'un fichier"
Le **chemin** d'un fichier est la liste des dossiers à traverser pour l'atteindre, séparés par `\` sous Windows et par `/` sous macOS : `C:\Users\toi\quant\rendement.py` ou `/Users/toi/quant/rendement.py`. Un chemin qui part de la racine du disque est **absolu** ; un chemin qui part du dossier courant, comme `quant/rendement.py`, est **relatif**. PowerShell accepte aussi `/` comme séparateur.
:::

:::exemple titre="Ranger, puis lancer"
Tu viens d'ouvrir un terminal ; il est dans ton dossier personnel. Tu veux un dossier `quant` pour tes programmes, et lancer `budget.py`. Dans quel ordre ?

--- solution ---

1. `mkdir quant` crée le dossier.
2. `cd quant` y entre. L'invite change souvent pour le montrer.
3. Tu enregistres `budget.py` dans ce dossier, depuis ton éditeur.
4. `ls` montre la liste : `budget.py` doit y être.
5. `python budget.py` le lance.

Si Python répond qu'il ne trouve pas le fichier, `pwd` et `ls` te disent où tu es et ce qu'il y a : ton programme n'est pas en cause.
:::

:::attention
Choisis des noms de fichiers et de dossiers sans espace ni accent, et ne donne pas à un fichier le nom d'un outil de Python : un script appelé `csv.py` ou `random.py` prend la place du vrai.
:::

:::point id=P1 type=texte reponse="interpréteur|l'interpréteur|un interpréteur|interpréteur python|l'interpréteur python"
Comment s'appelle le logiciel qui lit un programme `.py` et exécute ses lignes une par une ? Réponds en un mot.
:::

:::point id=P3 type=texte reponse="ls|dir|ls -l|Get-ChildItem|ls -a|ls -la|ls -al|get-childitem|gci" strict=true
Tu tapes `python rendement.py` et Python répond qu'il ne trouve pas le fichier. Quelle commande affiche la liste des fichiers du dossier courant, pour vérifier où tu es ?
:::

**Installer Python.** Les labs de ce cours demandent Python 3.11 ou plus récent. Commence par regarder ce qui est déjà installé.

:::methode titre="Vérifier ce qui est déjà installé"
1. Ouvre un terminal. Sous Windows : clic droit sur le bouton Démarrer, puis « Terminal » (ou cherche « PowerShell » dans le menu Démarrer). Sous macOS : Cmd + Espace, tape « Terminal », puis Entrée.
2. Tape `python --version` puis Entrée. Sous macOS, tape `python3 --version`. Sous Windows, si `python` ne répond pas, essaie aussi `py --version`.
3. Si la réponse est `Python 3.11` ou plus (par exemple `Python 3.13.1`), Python est installé : passe à l'installation de VS Code. Sinon (message d'erreur, ou version inférieure à 3.11), installe Python.
:::

:::methode titre="Installer Python sous Windows"
1. Va sur le site officiel python.org, rubrique Downloads, et télécharge la version stable la plus récente pour Windows (3.11 ou plus). N'installe pas Python depuis un autre site.
2. Lance le fichier téléchargé. Si le premier écran propose la case « Add python.exe to PATH », coche-la, puis choisis l'installation par défaut.
3. Ferme tous les terminaux ouverts et ouvres-en un nouveau : un terminal ouvert avant l'installation ne voit pas le nouveau programme. Tape `python --version`, puis `py --version`. L'une des deux doit afficher une version 3.11 ou plus.

Les écrans d'installation changent d'une version à l'autre (python.org peut aussi proposer un outil appelé « Python install manager »). Si ce que tu vois ne correspond pas exactement, lis chaque écran : le critère de réussite ne change pas, c'est la version affichée à l'étape 3.
:::

:::methode titre="Installer Python sous macOS"
1. Sur python.org, rubrique Downloads, télécharge l'installateur macOS de la version stable la plus récente (un fichier `.pkg`).
2. Ouvre-le et suis les étapes par défaut.
3. Ouvre un nouveau terminal et tape `python3 --version`. Sous macOS, la commande s'appelle `python3` : la commande `python` seule n'existe souvent pas.

Si `python3 --version` affiche une version antérieure à 3.11 (par exemple 3.9), c'est en général le Python fourni avec les outils de développement d'Apple. Quelle que soit son origine, il est trop ancien : installe celui de python.org, puis ouvre un nouveau terminal.
:::

:::methode titre="Installer VS Code"
1. Télécharge Visual Studio Code sur son site officiel (code.visualstudio.com) et installe-le avec les options par défaut.
2. Ouvre VS Code, clique sur l'icône Extensions dans la barre de gauche, cherche « Python » et installe l'extension publiée par Microsoft. Elle colore le code et souligne certaines erreurs pendant que tu tapes.
3. Ouvre le terminal intégré avec le menu Terminal, puis « New Terminal » (« Nouveau terminal » si VS Code est en français). C'est un terminal ordinaire, affiché sous ton code : tu y tapes les mêmes commandes que dans l'application Terminal.
:::

**Convention pour la suite du cours.** Les commandes sont écrites avec `python`. Sous macOS, tape `python3` ; sous Windows, si seule la commande `py` répond, tape `py`. Le reste de la commande ne change pas.

:::methode titre="Écrire et lancer un script"
1. Dans VS Code, ouvre ton dossier `quant` (menu « Fichier », « Ouvrir le dossier »).
2. Crée un fichier `budget.py` et tape ton programme.
3. Enregistre avec Ctrl + S (Windows) ou Cmd + S (macOS). Tant qu'un point apparaît sur l'onglet, le fichier n'est pas enregistré, et Python lit l'ancienne version.
4. Ouvre le terminal de VS Code et tape `python budget.py`.
:::

:::attention
Trois situations où Python semble ne pas marcher, alors que ton programme n'y est pour rien :

- **La sortie ne change pas après une correction** : le fichier n'est pas enregistré.
- **Le terminal répond que `python` n'est pas reconnu, ou `command not found`** : Python n'est pas installé, ou s'appelle `python3` ou `py` sur cet ordinateur.
- **L'invite est devenue `>>>`** : tu as tapé `python` sans nom de fichier. Tu es dans le **mode interactif** : Python attend une ligne de Python, pas une commande du terminal. Tape `exit()` pour en sortir.
:::

:::point id=P2 type=texte reponse="python --version|python3 --version|py --version|python -V|python3 -V|py -V" strict=true
Quelle commande tapes-tu dans le terminal pour afficher la version de Python installée ? Écris-la sans l'invite, telle que tu la taperais sous Windows ou sous macOS.
:::

**Les labs.** Ce sont des exercices plus longs, faits dans de vrais fichiers. Ils demandent un ordinateur et le dépôt Quant Academy (le guide `docs/quant_academy/INSTALLATION.md` explique comment l'obtenir). Les commandes se tapent depuis le dossier racine du dépôt, celui qui contient le dossier `academy`.

:::methode titre="Faire un lab, du début à la fin"
1. Ouvre un terminal dans le dossier racine du dépôt Quant Academy.
2. `python -m academy lab start INFO-101.C1.L01` copie le fichier de départ du lab dans `travail/INFO-101.C1.L01.py` et affiche ce chemin. Si le fichier existe déjà, la commande ne l'écrase jamais : ton travail est conservé.
3. Lis l'énoncé du lab dans l'ancienne version de l'app, ouvre le fichier dans VS Code, écris ton code et enregistre.
4. Exécute-le toi-même autant de fois que nécessaire avec `python travail/INFO-101.C1.L01.py`. Lis la sortie et les tracebacks, corrige une chose à la fois.
5. Quand la sortie te paraît correcte, lance `python -m academy lab check INFO-101.C1.L01`. Les tests du lab s'exécutent sur ton fichier ; pour chaque test qui échoue, un message en français dit ce qui ne va pas, sans donner le code. L'essai est enregistré dans ta progression et un reçu s'affiche : si la synchronisation n'a pas fonctionné, colle ce reçu dans l'écran Lab de l'ancienne version.
:::

Ce chapitre a deux labs : `INFO-101.C1.L01` (ton premier script, pour prendre en main les deux commandes) et `INFO-101.C1.L02` (réparer un script qui contient trois erreurs). Le corrigé d'un lab n'apparaît qu'après un essai réussi, ou après deux essais en échec avec tous les indices consultés.

## Comme en entretien {#S6}

Dans un entretien, on te montre souvent quelques lignes et on te demande ce qu'elles font. Personne n'attend que tu récites Python : on regarde comment tu lis. Dis à voix haute ce que contient chaque nom, ligne après ligne, puis conclus en une phrase.

:::exemple titre="Échanger deux valeurs"
`a` vaut 3 et `b` vaut 8. On veut les échanger. Pourquoi `a = b`, puis `b = a`, ne marche-t-il pas ?

--- solution ---

Après `a = b`, les deux noms contiennent 8 : le 3 est perdu. La ligne `b = a` range donc 8 dans `b`. Il faut mettre le 3 à l'abri avant de l'écraser.

```python
a = 3
b = 8
garde = a
a = b
b = garde
print(a, b)
```

Le programme affiche `8 3`. En deux phrases : « La première ligne écrase la valeur dont la deuxième a besoin. Je la garde donc sous un troisième nom avant de commencer. »
:::

:::resume
- Python lit de haut en bas, une ligne à la fois. Entre guillemets, il recopie ; sans guillemets, il calcule.
- `nom = valeur` range une valeur maintenant. Ce qui a déjà été calculé ne se recalcule pas tout seul.
- `print(f"Reste : {reste} €")` met une valeur dans une phrase.
- Erreur de syntaxe : rien n'est exécuté. Exception : tout ce qui précède est déjà fait.
- Corrige une seule chose à la fois, celle que le message désigne, puis relance.
- Sans message d'erreur, un résultat peut être faux : vérifie de tête un cas simple.
- Une somme placée $n$ années au taux $t$ : `somme * (1 + t) ** n`. La virgule des décimales est un point.
- Sur un ordinateur : un fichier `budget.py`, enregistré, puis `python budget.py` dans le terminal, depuis le dossier du fichier.
:::

:::references
- [python-tutoriel-fr] couvre : le lancement de l'interpréteur et l'exécution d'un fichier de code, puis la différence entre erreurs de syntaxe et exceptions et la lecture de leurs messages ; en français, à lire après ce chapitre, car ce tutoriel suppose que tu as déjà un peu programmé.
- [mit-6-0001] couvre : en anglais, une introduction à la programmation en Python conçue pour des débutants ; ses premières séances reprennent ce qu'est un programme, comment Python l'exécute et les premières catégories d'erreurs.
:::
