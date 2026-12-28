## Ton premier programme {#S1}

:::mission ref=K01 kp=INFO-101.C1:interets retour=S4 titre="1 000 € pendant dix ans"
Exemple fictif : tu bloques 1 000 €. **Offre A** : 5 % par an, ajoutés chaque année à ta somme. **Offre B** : 1 600 € rendus à la fin, d'un coup. Choisis au jugé. Bientôt, un programme que tu auras écrit te répondra.
--- apres ---
Deux lignes de Python t'ont suffi. La différence tient aux intérêts gagnés sur les intérêts : 129 € en dix ans, assez pour renverser le choix.
:::

:::predire ref=K02 kp=INFO-101.C1:afficher titre="Deux lignes de Python"
Tu n'as jamais programmé ? Lis ces deux lignes comme du français, et devine. `print` veut dire « affiche ».
--- apres ---
Un **programme** est une suite de lignes. Python les lit de haut en bas et fait ce que chacune demande.
:::

:::carte ref=K03 kp=INFO-101.C1:afficher lire=def-sortie titre="À toi : ta première ligne"
**Entre guillemets**, un texte : Python le recopie. **Sans guillemets**, un calcul : Python le fait. Touche le code pour écrire. « Lancer » montre ce qui s'affiche, autant de fois que tu veux ; « Vérifier » corrige.
:::

:::carte ref=K04 kp=INFO-101.C1:afficher lire=def-programme titre="De haut en bas"
Python lit une ligne, fait ce qu'elle dit, puis passe à la suivante. Chaque `print` commence une nouvelle ligne à l'écran.
:::

:::piege ref=K05 kp=INFO-101.C1:afficher titre="Le calcul qui ne se fait pas"
`*` veut dire « multiplié par ». Ce programme tourne sans se plaindre. Son résultat, lui, n'aide personne.
--- apres ---
Python ne devine pas ce que tu veux. Il fait exactement ce qui est écrit, guillemets compris.
:::

:::carte ref=K06 kp=INFO-101.C1:afficher titre="Une page blanche"
Cette fois, rien n'est écrit. La ligne qui commence par `#` est une note pour toi : Python la saute, et tu peux l'effacer.
:::

:::recap refs=K07 kp=INFO-101.C1:afficher titre="Sans regarder"
:::

## Des noms pour tes nombres {#S2}

:::predire ref=K08 kp=INFO-101.C1:noms titre="Trente-cinq, et après ?"
Un billet de train coûte 35 €. Le mot `train` apparaît trois fois, jamais de la même façon.
--- apres ---
Le signe `=` ne compare rien. Il **range** : à droite la valeur, à gauche le nom. Un tel nom s'appelle une **variable**.
:::

:::carte ref=K09 kp=INFO-101.C1:noms lire=def-nom titre="Le début de ton budget"
Voici les premières lignes d'un programme que tu vas agrandir jusqu'à la fin du chapitre. Trois nombres ont un nom. Il manque le calcul.
:::

:::exemple ref=K10 kp=INFO-101.C1:noms pourquoi_apres=2 titre="D'une phrase à un programme"
« Je donne 5 cours de 3 heures, à 18 € de l'heure. Combien vais-je gagner ? » (exemple fictif)
--- etape but="Donner un nom à chaque nombre" ---
```python
cours = 5
heures = 3
prix = 18
```
--- etape but="Calculer avec les noms" ---
```python
total = cours * heures * prix
```
--- etape but="Afficher" ---
`print(total)` affiche 270.
:::

:::piege ref=K11 kp=INFO-101.C1:noms confiance=oui titre="Le loyer augmente trop tard"
Dans un tableur, tu changes une case et tout se recalcule. Voici presque la même situation, en Python.
--- apres ---
`=` veut dire « range **maintenant** ». Le calcul est fait une fois, avec les valeurs du moment. Pour que `reste` suive, il faut le recalculer plus bas.
:::

:::carte ref=K12 kp=INFO-101.C1:noms titre="Chaque chose avant qu'on s'en serve"
Python ne regarde jamais plus bas. Quand il arrive sur une ligne, il ne connaît que ce qui a été rangé au-dessus.
:::

:::carte ref=K13 kp=INFO-101.C1:noms lire=def-phrase titre="Une phrase avec un trou"
« 320 » tout seul ne dit rien. La lettre `f`, collée devant les guillemets, permet des trous dans une phrase : `{loyer}` y met la valeur de `loyer`.
:::

:::estompe ref=K14 kp=INFO-101.C1:noms montrer=1 titre="La dépense oubliée"
Un budget faux est pire que pas de budget. Le tien ignore les transports.
--- etape but="Lire ce qui est déjà rangé" ---
Un revenu et deux dépenses ont un nom.
--- etape but="Donner un nom à la dépense qui manque" ---
`bus = 40`, au-dessus du calcul.
--- etape but="S'en servir" ---
`frais = loyer + repas + bus`.
:::

:::recap refs=K15,K07 kp=INFO-101.C1:noms titre="Sans regarder"
:::

## Lire un message d'erreur {#S3}

:::predire ref=K16 kp=INFO-101.C1:messages titre="Une lettre en moins"
Tout le monde fait des fautes de frappe. La question est de savoir ce que Python en fait.
--- apres ---
Il avance tant qu'il peut, et s'arrête sur la première ligne impossible. Ce qui précède est déjà fait.
:::

:::carte ref=K17 kp=INFO-101.C1:messages lire=prop-traceback titre="Le message dit où regarder"
Un message d'erreur n'est pas une note. Il donne trois choses : le **numéro de la ligne**, le **genre** d'erreur, et souvent une piste. Une erreur de Python ne compte jamais contre toi.
:::

:::predire ref=K18 kp=INFO-101.C1:messages confiance=oui titre="La parenthèse de la fin"
Cette fois, aucun nom n'est mal tapé. Il manque un seul signe, à la dernière ligne.
--- apres ---
Python travaille en deux temps : il **relit** tout, puis il **exécute**. Un texte mal écrit l'arrête au premier temps. On appelle cela une **erreur de syntaxe**.
:::

:::classer ref=K19 kp=INFO-101.C1:messages titre="Avant de commencer, ou en route ?"
Pour chaque ligne, demande-toi : le texte est-il mal écrit, ou est-ce le calcul qui est impossible ?
--- apres ---
Rien ne s'est affiché : cherche un signe oublié. Le début s'est affiché : cherche un nom ou une valeur, à la ligne indiquée.
:::

:::estompe ref=K20 kp=INFO-101.C1:messages montrer=2 titre="Deux fautes, une à la fois"
Une réparation, toujours les mêmes gestes. Garde-les pour toute ta vie de programmeur.
--- etape but="Lancer et lire" ---
Le genre d'erreur, puis la ligne.
--- etape but="Corriger une seule chose" ---
Celle que le message désigne. Rien d'autre.
--- etape but="Relancer" ---
Un nouveau message, plus bas, est une bonne nouvelle : le programme va plus loin.
:::

:::piege ref=K21 kp=INFO-101.C1:controler titre="Aucun message, et pourtant"
Mille euros de revenu, quatre cents de loyer, cent cinquante de repas. Python ne signale rien.
--- apres ---
Un programme qui s'arrête se voit. Un programme qui continue avec un nombre faux, non. Refais toujours un cas simple de tête.
:::

:::pont ref=K22 kp=INFO-101.C1:controler domaine=finance titre="Le prix qui manquait"
Exemple fictif. Un fichier de prix, deux cents actions, une case vide. Ton programme divise le prix de fin par le prix de départ.
--- apres ---
Une erreur visible coûte dix minutes. Un gain inventé, noyé parmi deux cents lignes, peut coûter une décision.
:::

:::recap refs=P5,P4 kp=INFO-101.C1:messages titre="Sans regarder"
:::

## Faire travailler ton épargne {#S4}

:::predire ref=K23 kp=INFO-101.C1:interets titre="Trois pour cent, en une multiplication"
Ton budget laisse quelque chose. Tu places 200 € à 3 % par an (exemple fictif), et tu n'y touches pas.
--- apres ---
Une seule multiplication, `1.03`, garde ta somme **et** ajoute les intérêts. En Python, la virgule des décimales est un point.
:::

:::carte ref=K24 kp=INFO-101.C1:interets titre="La deuxième année"
`somme = somme * 1.04` se lit de droite à gauche : prends la valeur, multiplie-la, range le résultat **sous le même nom**. L'ancienne valeur est remplacée. À la fin, `:.2f` demande deux décimales.
:::

:::predire ref=K25 kp=INFO-101.C1:interets titre="Deux étoiles"
Pour trente ans, trente lignes ? Python a un signe pour cela. Trouve ce qu'il fait à partir de deux exemples.
--- apres ---
C'est une **puissance** : `1.04 ** 30` multiplie trente fois par 1.04. Python la calcule avant `*`.
:::

:::carte ref=K26 kp=INFO-101.C1:interets lire=def-interets titre="Huit ans en une ligne"
Une année multiplie par `1.03`. Huit années multiplient huit fois. `:.0f` arrondit l'affichage à l'euro, sans changer la valeur rangée.
:::

:::piege ref=K27 kp=INFO-101.C1:controler confiance=oui titre="Un et demi"
À l'école, on écrit 1,5. Les Français font cette faute pendant des années.
--- apres ---
Aucun message, deux nombres au lieu d'un : une faute qui se voit seulement si tu regardes la sortie. Écris `1.5`.
:::

:::carte ref=K28 kp=INFO-101.C1:interets titre="A ou B ? Ton programme répond"
Tu as tout ce qu'il faut pour départager les deux offres du début. Cette fois, tu écris les deux lignes seul, noms compris.
:::

:::recap refs=K29,K15 kp=INFO-101.C1:interets titre="Sans regarder"
:::

## Sur un ordinateur {#S5}

:::carte ref=K30 kp=INFO-101.C1:interets titre="Ton programme, tes nombres"
Budget et épargne, réunis. Mets tes nombres, vrais ou inventés, sans changer les noms. Une dépense de plus ? Compte-la dans `autres`. Seuls tes calculs sont vérifiés.
:::

:::carte ref=K31 kp=INFO-101.C1:ordinateur lire=def-interpreteur titre="Ce que cache le bouton « Lancer »"
Sur un ordinateur, ton programme est un fichier : `budget.py`. Tu ouvres une fenêtre où l'on tape des commandes, le **terminal**, et tu écris `python budget.py`. Le logiciel qui lit le fichier est l'**interpréteur** Python.
:::

:::carte ref=K32 kp=INFO-101.C1:ordinateur lire=def-terminal titre="Le terminal est toujours quelque part"
Il travaille dans **un seul dossier** à la fois. `ls` montre ce qu'il contient, `cd photos` entre dans le dossier `photos`, `cd ..` remonte, `mkdir photos` crée ce dossier.
:::

:::classer ref=K33 kp=INFO-101.C1:ordinateur titre="Qui est en cause ?"
Quand « ça ne marche pas », ton programme n'est pas toujours coupable.
--- apres ---
Un dernier cas : la ligne commence par `>>>`. Tu as tapé `python` sans nom de fichier, et Python attend une ligne de programme. Tape `exit()` pour en sortir.
:::

:::travail duree=60 titre="Le même programme, sur un ordinateur"
Le jour où tu as un ordinateur, installe Python (site python.org), puis un éditeur comme VS Code. Dans le terminal, `python --version` dit si Python est là (`python3 --version` sur un Mac). Tape ton programme, enregistre-le, lance-le. Pas d'ordinateur aujourd'hui ? Range cette carte pour plus tard.
--- grille ---
- `python --version` répond par un numéro : 3.11 ou plus.
- `budget.py` est dans un dossier `quant` que tu as créé.
- `python budget.py` affiche les mêmes lignes que dans l'app.
- Tu as enlevé une parenthèse exprès, et retrouvé la ligne donnée par le message.
:::

:::recap refs=P1,P3,P2 kp=INFO-101.C1:ordinateur titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K34 kp=INFO-101.C1:messages titre="Laquelle en premier ?"
On te montre un programme et on te demande ce qui va se passer. Personne n'attend que tu récites Python : on écoute comment tu lis.
:::

:::carte ref=K35 kp=INFO-101.C1:noms titre="L'échange raté"
Un classique, posé à des débutants comme à des ingénieurs. Suis les valeurs une par une, sans te presser.
:::

:::carte ref=K36 kp=INFO-101.C1:noms titre="L'échange réussi"
Même idée, à toi de la réparer. Trois lignes suffisent. Tu choisis le nom qui manque.
:::

:::carte ref=K37 kp=INFO-101.C1:controler titre="Un prix manque ce matin"
Il n'y a pas de Python dans cette question. Elle dit pourtant si l'on peut te confier un programme.
:::

:::carte ref=K38 kp=INFO-101.C1:interets titre="De tête, devant quelqu'un"
On te laisse vingt secondes. Un ordre de grandeur suffit, à condition de dire d'où il vient.
:::
