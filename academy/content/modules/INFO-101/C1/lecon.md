## Programme, interpréteur et terminal {#S1}

:::presentation
Tout ce que tu feras en finance quantitative passera par des programmes : calculer des rendements, tester une stratégie, produire un rapport reproductible. Avant d'écrire le moindre calcul, il faut savoir où vit un programme, comment on le lance et comment on lit ce qu'il répond, y compris quand il répond par une erreur.

Ce chapitre installe ton poste de travail (Python 3.11 ou plus récent, un terminal, l'éditeur VS Code) et t'apprend le geste de base du programmeur : écrire un fichier, l'exécuter, lire la sortie, lire le message d'erreur, corriger une chose, recommencer. C'est un chapitre pratique : garde ton ordinateur ouvert et fais chaque manipulation au moment où tu la lis. Personne ne peut le faire à ta place, et c'est sur ce geste que reposent tous les modules d'informatique du cursus.
:::

:::objectifs
- Expliquer ce que sont un programme, un interpréteur et un terminal, et ce que fait la commande `python fichier.py`.
- Installer Python 3.11 ou plus récent et VS Code sous Windows ou macOS, puis vérifier l'installation.
- Te déplacer dans tes dossiers avec le terminal (`pwd`, `ls`, `cd`, `mkdir`).
- Créer, enregistrer et exécuter un script, puis lire sa sortie.
- Lire un traceback (fichier, numéro de ligne, type d'erreur, message) et savoir ce qui a été exécuté avant l'erreur.
- Utiliser les commandes du Lab Quant Academy : `python -m academy lab start` et `python -m academy lab check`.
:::

Un processeur n'exécute que des instructions très élémentaires, écrites en langage machine. Personne n'écrit ses analyses financières dans ce langage : on écrit dans un langage lisible par un humain, comme Python, et un logiciel se charge de faire exécuter ce texte par la machine. Retiens dès maintenant la chaîne complète, que tout le chapitre détaille : **tu écris un fichier texte, l'interpréteur Python le lit et l'exécute, le résultat s'affiche dans le terminal.**

:::definition id=def-programme titre="Programme, script et interpréteur"
Un **programme** est une suite d'instructions écrites dans un langage de programmation. En Python, on l'enregistre dans un fichier texte dont le nom se termine par l'extension `.py` ; un tel fichier s'appelle un **script** (par exemple `rendement.py`).

L'**interpréteur** Python est le logiciel qui lit un script et exécute ses instructions, de la première ligne à la dernière. C'est lui que tu installes quand tu « installes Python », et c'est lui que tu appelles dans le terminal avec la commande `python` (ou `python3` sous macOS, ou `py` sous Windows).
:::

Le texte d'un script n'est qu'un fichier comme un autre : tu pourrais l'ouvrir avec n'importe quel éditeur de texte. Ce qui en fait un programme, c'est qu'on le donne à lire à l'interpréteur.

:::definition id=def-terminal titre="Terminal, invite et dossier courant"
Un **terminal** (on dit aussi ligne de commande ou console) est une fenêtre où tu tapes des commandes au clavier au lieu de cliquer. Sous Windows, on utilise PowerShell (application « Terminal » ou « Windows PowerShell ») ; sous macOS, l'application « Terminal ».

L'**invite** est le texte que le terminal affiche en début de ligne quand il attend une commande, par exemple `PS C:\Users\toi>` sous Windows ou `toi@MacBook ~ %` sous macOS. On ne la tape jamais : dans ce cours, les commandes sont écrites sans elle.

Le terminal travaille toujours dans un dossier, appelé **dossier courant** (ou répertoire de travail). Quand tu tapes `python rendement.py`, Python cherche le fichier `rendement.py` dans le dossier courant, et nulle part ailleurs.
:::

Il existe un troisième endroit où l'on tape du code : l'**interpréteur interactif**. Si tu tapes seulement `python` (sans nom de fichier), l'invite devient `>>>` : Python attend alors une instruction Python, qu'il exécute dès que tu appuies sur Entrée. C'est pratique pour tester une ligne, mais rien n'y est enregistré. Pour en sortir, tape `exit()` puis Entrée. Dans ce cours, tu écris tes programmes dans des fichiers et tu les lances depuis l'invite du terminal.

:::point id=P1 type=texte reponse="interpréteur|l'interpréteur|un interpréteur|interpréteur python|l'interpréteur python"
Comment s'appelle le logiciel qui lit un script `.py` et exécute ses instructions une par une ? Réponds en un mot.
:::

## Installer Python et VS Code {#S2}

Le cursus utilise Python 3.11 ou plus récent : le code de Quant Academy et les labs en ont besoin, et les messages d'erreur que tu vas apprendre à lire ont la forme qu'ils ont dans ces versions. Une version plus ancienne déjà présente sur ton ordinateur ne suffit pas. Commence par regarder ce qui est installé.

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

:::attention
Sous Windows, si taper `python` ouvre le Microsoft Store ou affiche un message disant que la commande n'est pas reconnue, Python n'est pas installé, ou la case « Add python.exe to PATH » n'a pas été cochée. Essaie `py --version` ; si cela ne marche pas non plus, relance l'installateur et coche la case. Sous macOS, le message `command not found: python` signifie en général seulement qu'il faut taper `python3` ; si `python3 --version` échoue aussi, Python 3 n'est pas installé. Dans tous les cas, ferme et rouvre le terminal après une installation.
:::

**Convention pour la suite du cours.** J'écris toujours `python`. Sous macOS, tape `python3` à la place ; sous Windows, si seule la commande `py` fonctionne, tape `py`. Le reste de la commande ne change pas.

Le dépôt Quant Academy contient aussi un guide d'installation, `docs/quant_academy/INSTALLATION.md`, qui décrit la préparation complète de ton poste (environnement virtuel, notebooks, synchronisation). Ce chapitre t'apprend les gestes qui permettent de le suivre et de comprendre ce que tu fais.

:::point id=P2 type=texte reponse="python --version|python3 --version|py --version|python -V|python3 -V|py -V" strict=true
Quelle commande tapes-tu dans le terminal pour afficher la version de Python installée ? Écris-la sans l'invite, telle que tu la taperais sous Windows ou sous macOS.
:::

## Se déplacer dans ses dossiers {#S3}

Le terminal ne montre pas tes dossiers comme l'explorateur de fichiers : tu dois savoir où tu es et t'y déplacer avec des commandes. Cinq commandes suffisent pour tout le cursus. Elles fonctionnent telles quelles dans PowerShell (Windows) et dans le Terminal de macOS.

| Commande | Effet |
|---|---|
| `pwd` | affiche le chemin du dossier courant |
| `ls` | liste les fichiers et les dossiers du dossier courant (sous Windows, `dir` marche aussi) |
| `cd quant` | entre dans le sous-dossier `quant` du dossier courant |
| `cd ..` | remonte d'un niveau, vers le dossier qui contient le dossier courant |
| `mkdir quant` | crée un dossier `quant` dans le dossier courant |

:::definition id=def-chemin titre="Chemin d'un fichier"
Le **chemin** d'un fichier est la liste des dossiers à traverser pour l'atteindre, séparés par `\` sous Windows et par `/` sous macOS : `C:\Users\toi\quant\rendement.py` ou `/Users/toi/quant/rendement.py`. Un chemin qui part de la racine du disque est **absolu** ; un chemin qui part du dossier courant, comme `quant/rendement.py`, est **relatif**. PowerShell accepte aussi `/` comme séparateur.
:::

:::exemple titre="Créer son dossier de travail"
Tu viens d'ouvrir un terminal ; il est dans ton dossier personnel. Tu veux créer un dossier `quant` pour les scripts du cours, entrer dedans et vérifier que tu y es. Quelles commandes tapes-tu, dans quel ordre, et que doit afficher la dernière ?

--- solution ---

1. `mkdir quant` crée le dossier `quant` dans le dossier courant, c'est-à-dire dans ton dossier personnel.
2. `cd quant` fait de `quant` le nouveau dossier courant. L'invite change souvent pour l'indiquer.
3. `pwd` affiche le chemin du dossier courant : il doit se terminer par `quant`, par exemple `C:\Users\toi\quant` sous Windows ou `/Users/toi/quant` sous macOS.

Si `cd quant` répond que le dossier n'existe pas, tape `ls` : la liste montre ce que contient vraiment le dossier courant, et tu vois si tu t'es trompé de nom ou d'endroit.
:::

:::attention
Choisis des noms de dossiers et de fichiers sans espace ni accent : `quant`, `rendement_simple.py`. Un espace oblige à entourer le chemin de guillemets dans le terminal, et les accents posent parfois problème d'un système à l'autre.
:::

:::point id=P3 type=texte reponse="ls|dir|ls -l|Get-ChildItem|ls -a|ls -la|ls -al|get-childitem|gci" strict=true
Tu tapes `python rendement.py` et Python répond qu'il ne trouve pas le fichier. Quelle commande affiche la liste des fichiers du dossier courant, pour vérifier où tu es ?
:::

## Premier script : écrire, enregistrer, exécuter {#S4}

Tu as maintenant tout ce qu'il faut pour écrire ton premier programme. Fais les étapes dans l'ordre, sans en sauter.

:::methode titre="Écrire et lancer ton premier script"
1. Dans VS Code, menu File, puis Open Folder (Fichier, Ouvrir le dossier), et choisis ton dossier `quant`. Le panneau de gauche affiche son contenu.
2. Crée un fichier nommé `premier.py` (icône « New File » à côté du nom du dossier). L'extension `.py` indique à VS Code qu'il s'agit de Python.
3. Tape le code de l'encadré ci-dessous, puis enregistre avec Ctrl + S (Windows) ou Cmd + S (macOS). Tant qu'un point apparaît sur l'onglet du fichier, il n'est pas enregistré.
4. Ouvre le terminal intégré (Terminal, puis New Terminal). Il s'ouvre dans le dossier `quant` ; vérifie avec `ls` que `premier.py` est bien là.
5. Tape `python premier.py` et appuie sur Entrée. La sortie s'affiche sous la commande, puis l'invite revient : le programme est terminé.
:::

:::python
```python
print("Bonjour, Quant Academy")
print("Mon premier script Python fonctionne.")
print("Fin du programme")
```
```sortie
Bonjour, Quant Academy
Mon premier script Python fonctionne.
Fin du programme
```
:::

:::definition id=def-sortie titre="Sortie d'un programme"
La **sortie** (ou sortie standard) d'un programme est le texte qu'il écrit dans le terminal. En Python, l'instruction `print(...)` écrit dans la sortie ce qu'on lui donne entre les parenthèses, puis passe à la ligne : chaque `print` produit une ligne.
:::

Un texte écrit entre guillemets, comme `"Fin du programme"`, est recopié tel quel. Mais un programme ne fait pas qu'afficher du texte fixe : il calcule. Dans le script suivant, `nombre_actions = 12` range la valeur 12 sous le nom `nombre_actions` (tu étudieras ces **variables** au chapitre C2). Dans `print(f"...")`, le `f` placé juste avant les guillemets fait de la chaîne une **f-string** : ce qui est écrit entre accolades est calculé, puis remplacé par sa valeur dans le texte affiché.

:::exemple titre="Prévoir la sortie avant d'exécuter"
Sans l'exécuter, écris ce qu'affiche ce script, ligne par ligne. Vérifie ensuite en le lançant.

```python
nombre_actions = 12
prix = 150
print("Ligne de portefeuille (exemple fictif)")
print(f"Actions : {nombre_actions}")
print(f"Valeur : {nombre_actions * prix} EUR")
```

--- solution ---

Les deux premières lignes n'affichent rien : elles donnent des valeurs aux noms `nombre_actions` et `prix`. Les trois `print` produisent trois lignes, dans l'ordre où ils sont écrits :

```text
Ligne de portefeuille (exemple fictif)
Actions : 12
Valeur : 1800 EUR
```

Dans la dernière f-string, Python calcule `nombre_actions * prix`, c'est-à-dire $12 \times 150 = 1\,800$, et écrit `1800` à la place des accolades. Le texte hors des accolades, y compris l'espace avant `EUR`, est recopié tel quel.
:::

Prévoir la sortie avant d'exécuter est l'exercice le plus utile de ce module : si ta prévision et la sortie réelle diffèrent, tu viens de trouver ce que tu n'as pas compris.

:::finance faits="spy_cours_2024_12_31,spy_cours_2025_12_31,spy_var_2025_pct"
Ton premier calcul financier tient en quelques lignes. SPY est un ETF qui réplique l'indice S&P 500. Son cours ajusté des dividendes valait 577,70 USD le 2024-12-31 et 680,06 USD le 2025-12-31 (cours ajustés, pas les cours cotés ces jours-là). Le rendement simple sur une période est

$$r = \frac{P_1}{P_0} - 1,$$

où $P_0$ est le cours au début de la période, $P_1$ le cours à la fin, et $r$ le rendement, écrit en nombre décimal ($0{,}05$ signifie $5\,\%$). Ici $r = \dfrac{680{,}06}{577{,}70} - 1 \approx 0{,}1772$, soit une hausse de 17,72 % sur l'année 2025, dividendes réinvestis. Le script ci-dessous fait ce calcul. Ce chiffre décrit le passé ; il ne dit rien des rendements futurs.
:::

:::python
```python
cours_debut = 577.70   # SPY, cours ajusté du 2024-12-31, en USD
cours_fin = 680.06     # SPY, cours ajusté du 2025-12-31, en USD
rendement = cours_fin / cours_debut - 1
print("SPY, année 2025")
print(f"Rendement simple : {rendement * 100:.2f} %")
```
```sortie
SPY, année 2025
Rendement simple : 17.72 %
```
:::

Trois remarques sur ce script. Dans le code Python, un nombre décimal s'écrit avec un point (`577.70`), jamais avec une virgule. Tout ce qui suit un `#` sur une ligne est un **commentaire** : Python l'ignore, il sert au lecteur. Enfin, dans `{rendement * 100:.2f}`, la mention `:.2f` demande d'afficher le résultat avec deux décimales ; le chapitre C2 détaille ces formats.

:::attention
Trois erreurs de débutant donnent l'impression que « Python ne marche pas » :

- **Le fichier n'est pas enregistré.** Python exécute ce qui est écrit sur le disque, pas ce qui est affiché dans l'éditeur. Si la sortie ne change pas après une modification, enregistre (Ctrl + S ou Cmd + S) et relance.
- **Tu tapes une commande du terminal dans l'interpréteur interactif.** Si l'invite est `>>>`, taper `python premier.py` provoque une `SyntaxError`. Tape `exit()`, puis relance la commande à l'invite du terminal.
- **Ton fichier porte le nom d'un module de Python.** Un script appelé `csv.py` ou `random.py` empêche d'utiliser les vrais modules `csv` ou `random` dans ce dossier, car Python trouve ton fichier en premier. Donne à tes fichiers des noms qui décrivent ton travail : `rendement_spy.py`, `lecture_prix.py`.
:::

## Lire un message d'erreur {#S5}

Tu vas faire des erreurs, tous les jours, pendant toute ta carrière : un programmeur expérimenté n'en fait pas moins, il les lit plus vite. Les messages d'erreur de Python sont précis ; ils sont en anglais, et ils disent presque toujours où chercher. Il y a deux familles d'erreurs.

:::definition id=def-erreurs titre="Erreur de syntaxe, exception et traceback"
Une **erreur de syntaxe** (`SyntaxError`, ou sa variante `IndentationError`) signifie que le texte du fichier n'est pas du Python correctement écrit : parenthèse ou guillemet jamais refermé, décalage injustifié en début de ligne, mot mal placé.

Une **exception** est une erreur qui survient pendant l'exécution d'une instruction pourtant bien écrite : un nom qui n'existe pas (`NameError`), une division par zéro (`ZeroDivisionError`), une opération entre des valeurs incompatibles (`TypeError`).

Un **traceback** est le message que Python affiche quand une exception arrête le programme : il indique où l'erreur s'est produite et se termine par le type de l'exception et un message.
:::

Voici le script `prix.py` et ce que le terminal affiche quand on le lance :

```python
prix = 152
print("Début du calcul")
print(prx)
print("Fin")
```

```text
Début du calcul
Traceback (most recent call last):
  File "C:\Users\toi\quant\prix.py", line 3, in <module>
    print(prx)
          ^^^
NameError: name 'prx' is not defined. Did you mean: 'prix'?
```

Lis un traceback de bas en haut :

- la dernière ligne donne le **type** de l'erreur (`NameError`) et un **message** : « le nom 'prx' n'est pas défini. Voulais-tu dire 'prix' ? » ;
- la ligne `File "...", line 3, in <module>` donne le **fichier** et le **numéro de la ligne** où l'erreur s'est produite (`<module>` signifie : dans le corps du script, hors de toute fonction) ;
- la ligne suivante recopie l'instruction fautive, et les `^^^` désignent la partie exacte qui pose problème ;
- la première ligne, `Traceback (most recent call last):`, annonce simplement le traceback.

Remarque aussi la toute première ligne de la sortie : `Début du calcul` s'est affiché avant le traceback.

:::propriete id=prop-traceback titre="Où lire l'information dans un traceback" admis="python-tutoriel-fr"
Dans un traceback, la dernière ligne indique le type de l'exception, puis un message qui la décrit. Les lignes situées au-dessus donnent le contexte : le fichier et le numéro de la ligne où l'exception s'est produite, suivis de l'instruction concernée.
:::

Le `Début du calcul` affiché avant l'erreur n'est pas un hasard : il découle de la manière dont Python traite un fichier.

:::propriete id=prop-execution titre="Ordre d'exécution et arrêt sur erreur"
Quand tu lances `python fichier.py` :

1. si le fichier contient une erreur de syntaxe, Python la signale **avant toute exécution** : aucune ligne du fichier n'est exécutée, pas même celles qui précèdent l'erreur ;
2. sinon, Python exécute les instructions dans l'ordre, de la première à la dernière ;
3. si une instruction provoque une exception, le programme s'arrête sur cette ligne : tout ce qui précède a déjà été exécuté (et affiché), rien de ce qui suit ne l'est.
:::

:::demonstration de=prop-execution
**L'idée.** L'interpréteur travaille en deux temps. D'abord, il lit le fichier en entier et le traduit dans un format interne plus simple à exécuter (on dit qu'il le compile en *bytecode*) ; cette traduction n'est possible que si tout le texte respecte la grammaire de Python. Ensuite seulement, il exécute la traduction, instruction après instruction. Le point 1 décrit un échec du premier temps ; les points 2 et 3 décrivent le second. Deux expériences, que tu peux refaire, montrent ces deux temps à l'œuvre.

**Expérience 1 : une exception.** Le fichier `prix.py` ci-dessus respecte la grammaire : la traduction réussit. À l'exécution, la ligne 1 range 152 sous le nom `prix` ; la ligne 2 affiche `Début du calcul` ; la ligne 3 demande la valeur de `prx`, qui n'existe pas : `NameError`, le programme s'arrête. La ligne 4 n'est jamais exécutée : `Fin` n'apparaît pas. C'est le point 3.

**Expérience 2 : une erreur de syntaxe.** Remplace la ligne 3 par `print(prix` (parenthèse non refermée), enregistre et relance. Le terminal affiche :

```text
  File "C:\Users\toi\quant\prix.py", line 3
    print(prix
         ^
SyntaxError: '(' was never closed
```

`Début du calcul` n'apparaît plus, alors que la ligne 2 est correcte : la traduction a échoué, donc l'exécution n'a jamais commencé. C'est le point 1. Remarque l'absence de la ligne `Traceback (most recent call last):` : aucune instruction n'a été exécutée.

**Conclusion.** Une expérience ne démontre pas une règle à elle seule ; ce qui justifie la règle, c'est le fonctionnement en deux temps décrit au début, et les deux expériences en montrent les deux issues possibles.
:::

Le tableau suivant regroupe les messages que tu rencontreras le plus souvent dans ce module.

| Dernière ligne du message | Cause habituelle | Que faire |
|---|---|---|
| `SyntaxError: '(' was never closed` | une parenthèse ouverte n'est jamais refermée | va à la ligne indiquée : c'est là que la parenthèse a été ouverte |
| `SyntaxError: unterminated string literal (detected at line 2)` | il manque le guillemet de fin d'un texte | ajoute le guillemet sur la ligne indiquée (ici la ligne 2) |
| `IndentationError: unexpected indent` | des espaces en trop au début d'une ligne | supprime le décalage |
| `NameError: name 'prx' is not defined. Did you mean: 'prix'?` | faute de frappe, majuscule en trop, ou nom utilisé avant d'avoir reçu une valeur | compare avec le nom défini plus haut et lis la suggestion `Did you mean` (elle n'apparaît que si Python connaît un nom proche) |
| `ZeroDivisionError: division by zero` | division par une valeur nulle | cherche d'où vient ce zéro |
| `TypeError: ...` | opération entre des valeurs incompatibles, par exemple un texte plus un nombre | voir le chapitre C2 |

Deux messages ne viennent pas de ton code. Si le terminal répond que `python` n'est pas reconnu ou `command not found`, c'est le terminal qui ne trouve pas Python : reviens à la section « Installer Python et VS Code ». Si le message contient `can't open file` et `[Errno 2] No such file or directory`, Python est bien lancé mais ne trouve pas ton fichier : tu n'es pas dans le bon dossier ou le nom est mal tapé ; `pwd`, `ls` et `cd` règlent le problème.

:::methode titre="Déboguer en quatre gestes"
1. Lis la dernière ligne du message : le type d'erreur oriente toute la recherche.
2. Repère le fichier et le numéro de ligne, puis va à cette ligne dans VS Code (les numéros sont affichés à gauche du code).
3. Corrige **une seule** chose : celle que le message désigne.
4. Enregistre, relance, et lis le nouveau résultat. Une autre erreur peut apparaître plus loin : c'est normal, chaque correction fait avancer l'exécution.
:::

:::exemple titre="Lire un traceback et décider quoi corriger"
Le script `rendement.py` affiche ceci quand tu le lances :

```text
Début du calcul
Traceback (most recent call last):
  File "C:\Users\toi\quant\rendement.py", line 4, in <module>
    rendement = prix_fin / prix_debut - 1
                ~~~~~~~~~^~~~~~~~~~~~
ZeroDivisionError: division by zero
```

Quel est le type de l'erreur, à quelle ligne s'est-elle produite, quelles lignes ont été exécutées, et que vas-tu vérifier ?

--- solution ---

1. Dernière ligne : le type est `ZeroDivisionError`, le message `division by zero` (division par zéro).
2. Ligne `File ... line 4` : l'erreur s'est produite à la ligne 4 de `rendement.py`, dans l'instruction `rendement = prix_fin / prix_debut - 1`. Les `~~~^~~~` désignent la division : c'est elle qui échoue.
3. `Début du calcul` est affiché : les lignes 1 à 3 ont été exécutées ; la ligne 4 a échoué ; rien après elle n'a été exécuté.
4. Une division par zéro dans `prix_fin / prix_debut` signifie que `prix_debut` vaut 0. Il faut donc remonter à l'endroit où `prix_debut` reçoit sa valeur et comprendre pourquoi ce prix est nul. Supprimer la ligne 4 ferait disparaître le message, pas le problème.
:::

:::exemple titre="Deux erreurs dans le même fichier"
Le script `suivi.py` contient deux erreurs.

```python
print("Suivi de portefeuille (exemple fictif)")
prix_achat = 40
prix_actuel = 46
print(f"Prix d'achat : {prix_achat} EUR")
print(f"Prix actuel : {prix_actul} EUR")
print("Fin du suivi"
```

Prévois ce qui se passe au premier lancement, puis au deuxième, après la première correction.

--- solution ---

**Premier lancement.** La ligne 6 ouvre une parenthèse qui n'est jamais refermée : c'est une erreur de syntaxe, détectée avant toute exécution. Le terminal affiche seulement :

```text
  File "C:\Users\toi\quant\suivi.py", line 6
    print("Fin du suivi"
         ^
SyntaxError: '(' was never closed
```

Rien n'est affiché par le programme, pas même la ligne 1. La faute de frappe de la ligne 5 n'est pas encore signalée, bien qu'elle soit située avant : elle ne peut être découverte qu'à l'exécution.

**Deuxième lancement**, après avoir ajouté `)` à la fin de la ligne 6. La traduction réussit, l'exécution commence : les lignes 1 à 4 s'exécutent et affichent deux lignes, puis la ligne 5 échoue.

```text
Suivi de portefeuille (exemple fictif)
Prix d'achat : 40 EUR
Traceback (most recent call last):
  File "C:\Users\toi\quant\suivi.py", line 5, in <module>
    print(f"Prix actuel : {prix_actul} EUR")
                           ^^^^^^^^^^
NameError: name 'prix_actul' is not defined. Did you mean: 'prix_actuel'?
```

**Troisième lancement**, après avoir écrit `prix_actuel` à la ligne 5 : le script affiche ses quatre lignes, de `Suivi de portefeuille (exemple fictif)` à `Fin du suivi`.
:::

:::point id=P4 type=nombre reponse="0"
Un script de cinq lignes ne contient que des instructions `print`, qui affichent chacune une ligne. À la ligne 4, la parenthèse ouverte par `print(` n'est jamais refermée. Combien de lignes le programme affiche-t-il avant le message d'erreur ?
:::

:::finance sans_donnees="exemple fictif : prix inventés pour montrer une erreur causée par une donnée manquante"
Un analyste calcule le rendement simple $r = \dfrac{P_1}{P_0} - 1$ d'une action (exemple fictif). Dans son fichier de prix, la case du prix de départ $P_0$ est vide, et son script a remplacé la case vide par 0. Le calcul `prix_fin / prix_debut - 1` s'arrête alors sur `ZeroDivisionError: division by zero`, comme dans l'exemple ci-dessus.

Le traceback désigne la ligne du calcul, mais la vraie cause est dans les données : un prix manquant n'est pas un prix nul. La bonne réaction n'est pas de faire taire l'erreur, mais de remonter à la source du zéro et de traiter la donnée manquante explicitement, ce que tu apprendras dans les modules consacrés aux données. Retiens le principe : en finance, un programme qui s'arrête sur une erreur visible est moins dangereux qu'un programme qui continue avec un chiffre faux.
:::

:::point id=P5 type=nombre reponse="6"
Le traceback d'un script se termine par `NameError: name 'quantite' is not defined`, et sa ligne `File` indique `line 7`. Le script contient une instruction par ligne, sans ligne vide, sans commentaire, sans condition, sans boucle ni fonction. Combien de lignes du script ont été exécutées entièrement avant l'erreur ?
:::

## Le Lab Quant Academy {#S6}

Les labs sont les exercices où tu écris du vrai code, sur ton ordinateur. L'application ne lance jamais ton code : c'est toi qui l'exécutes, dans ton terminal, avec deux commandes. Il faut pour cela avoir le dépôt Quant Academy sur ton ordinateur (le guide `INSTALLATION.md` explique comment l'obtenir). Les commandes du Lab se tapent depuis le dossier racine du dépôt, celui qui contient le dossier `academy` : vérifie-le avec `ls` avant de commencer.

Dans `python -m academy lab start ...`, l'option `-m` demande à Python d'exécuter le paquet `academy` (le code de Quant Academy) comme un programme, au lieu d'un fichier isolé ; les mots qui suivent lui disent quoi faire.

:::methode titre="Faire un lab, du début à la fin"
1. Ouvre un terminal dans le dossier racine du dépôt Quant Academy.
2. `python -m academy lab start INFO-101.C1.L01` copie le fichier de départ du lab dans `travail/INFO-101.C1.L01.py` et affiche ce chemin. Si le fichier existe déjà, la commande ne l'écrase jamais : ton travail est conservé.
3. Lis l'énoncé du lab dans l'application, ouvre le fichier dans VS Code, écris ton code et enregistre.
4. Exécute-le toi-même autant de fois que nécessaire avec `python travail/INFO-101.C1.L01.py`. Lis la sortie et les tracebacks, corrige une chose à la fois.
5. Quand la sortie te paraît correcte, lance `python -m academy lab check INFO-101.C1.L01`. Les tests du lab s'exécutent sur ton fichier ; pour chaque test qui échoue, un message en français dit ce qui ne va pas, sans donner le code. L'essai est enregistré dans ta progression et un reçu s'affiche : si la synchronisation n'a pas fonctionné, colle ce reçu dans l'écran Lab de l'application.
:::

Certains labs lisent un fichier de données. `lab start` le copie alors dans le dossier `travail/donnees/`, et le script l'ouvre avec un chemin relatif comme `donnees/spy_2025.csv`, qui part du dossier courant. Les tests, eux, exécutent ton fichier depuis le dossier `travail`. Pour l'exécuter toi-même dans les mêmes conditions, place-toi d'abord dans ce dossier, puis lance le fichier par son seul nom : par exemple `cd travail`, puis `python INFO-101.C4.L02.py` pour le lab `INFO-101.C4.L02`, puis `cd ..` pour revenir à la racine avant `lab check`. Lancé depuis la racine, le même script s'arrêterait sur `FileNotFoundError`, car le chemin relatif y désignerait un dossier `donnees` qui n'existe pas.

Le corrigé d'un lab n'apparaît qu'après un essai réussi, ou après deux essais en échec avec tous les indices consultés. Ce chapitre contient deux labs : `INFO-101.C1.L01` (ton premier script, pour prendre en main les deux commandes) et `INFO-101.C1.L02` (réparer un script qui contient trois erreurs). À partir du chapitre C2, chaque chapitre a ses labs, et l'examen du module en contient un.

## Récapitulatif {#S7}

:::resume
- Un script est un fichier texte `.py` ; l'interpréteur Python le lit et l'exécute ; la commande est `python fichier.py` (`python3` sous macOS, `py` possible sous Windows), tapée dans le dossier qui contient le fichier.
- Vérifie ton installation avec `python --version` : il faut 3.11 ou plus. Après une installation, ouvre un nouveau terminal.
- `pwd`, `ls`, `cd`, `cd ..` et `mkdir` suffisent pour se déplacer et s'organiser. L'invite `>>>` signale l'interpréteur interactif : on en sort avec `exit()`.
- Enregistre toujours le fichier avant de le relancer.
- Un traceback se lit de bas en haut : type et message sur la dernière ligne, fichier et numéro de ligne au-dessus.
- Une erreur de syntaxe empêche toute exécution ; une exception arrête le programme sur la ligne fautive, après avoir exécuté tout ce qui la précède.
- Corrige une seule chose à la fois, relance, relis.
- Labs : `python -m academy lab start ID`, puis `python -m academy lab check ID`, depuis le dossier racine du dépôt.
:::

:::references
- [python-tutoriel-fr] couvre : le lancement de l'interpréteur et l'exécution d'un fichier de code, puis la différence entre erreurs de syntaxe et exceptions et la lecture de leurs messages ; en français, à lire après ce chapitre, car ce tutoriel suppose que tu as déjà un peu programmé.
- [mit-6-0001] couvre : en anglais, une introduction à la programmation en Python conçue pour des débutants ; ses premières séances reprennent ce qu'est un programme, comment Python l'exécute et les premières catégories d'erreurs.
:::
