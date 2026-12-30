# Écrire un chapitre : la consigne complète

Pour toute personne ou tout programme qui écrit un chapitre dans une copie du dépôt, avant relecture. Un chapitre à la fois, un commit par chapitre.

## 1. À qui on parle

Une personne qui a le niveau du lycée en maths et qui veut arriver au niveau d'un master en finance. **On n'apprend pas ici en lisant** : on essaie, on se trompe, puis on recommence. Beaucoup de débutants trouvent la comptabilité aride : chaque notion arrive donc par une décision à prendre (prêter, acheter, embaucher, refuser), jamais par une définition.

## 2. À lire avant d'écrire

1. La fiche du module, `academy/content/modules/<MODULE>/module.toml`, commentaires compris : objectifs, notions, démonstrations, précautions.
2. `docs/quant_academy/V2.md`, parties 3 et 5 (et 4.1 pour un cours de programmation), puis `docs/quant_academy/AUTHORING.md`, parties 0 et 5 à 8.
3. Deux modèles en entier : `FIN-103/C4` et `FIN-104/C3` pour la finance ; `MATH-103/C2` et `MATH-105/C4` pour les maths ; `INFO-101/C1` pour la programmation (partie 7).
4. Les chapitres déjà écrits du même module, pour ne pas réexpliquer ni reprendre leurs exercices.

## 3. Ce qu'on livre, par chapitre

Dans `academy/content/modules/<MODULE>/<Cn>/` : `lecon.md`, `cartes.md`, `cartes.toml`, `quiz.toml`, `exercices.toml`, `diagnostic.toml`, et `figures/` s'il y a des figures. Dans `module.toml`, seul le statut peut changer, de `fiche` à `brouillon`. Rien d'autre dans le dépôt, et jamais le dossier `data/` à la racine.

## 4. La forme

- **28 à 42 cartes**, 60 mots au plus par carte, une idée et une action par carte ; au moins 85 % des cartes demandent quelque chose ; jamais deux cartes à lire de suite.
- Pour chaque notion : une question avant toute explication (`predire`), l'idée, un exemple résolu, le même genre à trous (`estompe`), un exercice seul, un piège, un rappel plus loin (`recap`).
- **Au moins une carte `manipuler`** par chapitre dès qu'une grandeur dépend d'une autre : l'étudiant règle un curseur pour répondre à une question.
- Une mission d'ouverture (`mission`, avec `retour=`) : une décision concrète, corrigée à la fin. Son `--- apres ---` n'est lu qu'à la fin, sous la solution : ce que la mission apprend, jamais une annonce.
- Une dernière section « Comme en entretien » : **4 à 6 questions** de niveau 3 ou 4, dont la solution montre comment raisonner, puis comment le dire en deux phrases.
- `quiz.toml` : au moins 12 questions différentes, dont la moitié avec un nombre à trouver ; `exercices.toml` : au moins 10, du plus simple au plus dur ; `diagnostic.toml` : au moins 4 sur les prérequis.

## 5. Les fautes déjà commises, à ne plus refaire

1. **Une bonne réponse comptée fausse.** Pour chaque mauvaise réponse, cherche une lecture de l'énoncé qui la rendrait juste. S'il y en a une, précise l'énoncé.
2. **Une phrase fausse dans la leçon**, souvent un « toujours » ou un « jamais » de trop. Relis chaque phrase comme le ferait un professeur qui veut te prendre en défaut.
3. **La bonne réponse se devine à sa longueur.** Elle est la plus longue dans un quart des questions à choix au plus.
4. **Des mauvaises réponses absurdes.** Chacune est une erreur qu'un étudiant fait vraiment, et son `retour` pose la question qui l'aide à voir son erreur, sans donner la réponse.
5. **La même question deux fois.** Une question reprise dans un `recap` a au moins deux jeux de valeurs, avec des **réponses différentes** d'un jeu à l'autre.
6. **Une réponse visible** dans le texte de la carte, dans la figure, dans la carte juste avant, ou égale à un nombre de l'énoncé.
7. **Un code de module à l'écran** (`FIN-201`). Écris « tu le verras dans un prochain module ».
8. **Un nombre réel inventé.** Un nombre du monde réel vient de `academy/content/data/faits.toml` ou d'une source de `references.toml`. Sinon, écris « exemple fictif ». Aucun conseil d'investissement, aucune promesse d'emploi.
9. **Des virgules mal écrites.** Dans un texte : `0{,}25` entre dollars. Dans les valeurs d'un jeu, une réponse ou un calcul : `0.25`.
10. **Une abréviation ou un mot anglais non expliqué** la première fois qu'il apparaît.
11. **Un texte qui déborde de sa case dans une figure.** À 13 px, compte 8 px par lettre, et ouvre chaque figure pour la regarder.
12. **Le même retour partout.** « Relis la définition » n'aide personne. Chaque mauvaise réponse a son propre `retour`, qui parle de cette erreur-là.
13. **Des mauvaises réponses qui se trahissent** par « toujours », « jamais », « nécessairement », « garantit ». Écris-les aussi prudentes et aussi précises que la bonne.
14. **La consigne donne la réponse.** « Ne divise jamais un montant TTC par un montant hors taxe » juste avant la question sur ce piège : l'étudiant n'a plus rien à trouver.
15. **Le même plan recopié d'un chapitre à l'autre.** Chaque chapitre part de sa propre décision, et ses cartes viennent de ce qu'il faut comprendre, pas d'un gabarit.
16. **Le quiz reprend les nombres des exercices.** Une question de quiz qui a les mêmes jeux de valeurs qu'un exercice ou qu'une carte mesure la mémoire, pas la méthode. Chaque banque a ses propres nombres, et des résultats différents.

### Ce que le contrôle refuse souvent

- `:::exemple` a toujours un `ref`. `lire=` ne va que sur une `:::carte`, et vise un bloc de la leçon qui a un `id`.
- Une `fraction` n'accepte que des nombres fixes, jamais un jeu de valeurs.
- La réponse d'un `:::point` de probabilité, et ses pièges, s'écrivent avec un point : `0.25`.
- `h_crans` va en croissant. Une droite avec `niveau` demande `sans=formule,racines`.
- Une référence a toujours ses `auteurs`.
- Un écart toléré (`t=`) s'écrit sur la réponse, jamais sur un piège.
- Deux pièges ne donnent jamais le même nombre, dans aucun jeu de valeurs, et aucun ne vaut la bonne réponse divisée par 100.
- Un piège de code doit échouer à un test, et un test doit le séparer des autres pièges. Fuis les égalités : le navigateur et l'ordinateur ne les départagent pas toujours pareil.
- Dans un programme dessiné, lis `plt.gca()` avant `plt.show()`, et donne au moins 4 points au test visible.

Français simple, tutoiement, aucun compliment, aucun émoji. Aucune information personnelle, aucun chemin de ton ordinateur, aucun nom d'outil d'écriture dans les fichiers.

## 6. Contrôler, puis envoyer

1. Recalcule chaque nombre avec un petit script : énoncés, solutions, pièges, chaque jeu de valeurs.
2. `python3 -m academy.tools.controle_chapitre <MODULE>/<Cn>` : corrige jusqu'à lire « prêt à être relu ». Corrige le fond, pas seulement le compte : un exemple vide ajouté pour passer sera refusé à la relecture.
3. `python3 -m academy lint` : 0 erreur, et aucun nouvel avertissement sur ton chapitre.
4. `python3 -m pytest -q tests/academy/test_content_lint.py tests/academy/test_mathobjects.py tests/academy/test_value_sets.py` : tout passe.
5. Relis le chapitre dans l'ordre, comme un débutant, et réponds toi-même à chaque question.
6. Un commit par chapitre, message en français. Envoie sur la branche de travail nommée dans `AGENTS.md`, jamais sur `main`. Si ton outil impose sa propre branche : `PASSATION.md`, partie 6.
7. Termine par un compte rendu de dix lignes : ce que tu n'as pas pu vérifier, et les passages dont tu doutes.

## 7. Un chapitre de programmation

L'étudiant n'a jamais programmé, et il écrit sur un téléphone. Il apprend en lançant un programme, en lisant ce qui sort, puis en corrigeant. Le format est dans `V2.md`, §4.1.

**Le modèle est `INFO-101/C1`**, « Ton premier programme » : joue-le dans l'app avant de lire ses fichiers. Il n'a été joué que dans un navigateur d'ordinateur réglé comme un téléphone ; l'essai sur deux vrais téléphones reste à faire (`V2.md`, §5.2). NumPy et pandas sont dans l'app depuis le 29 décembre 2026 (modèle : `INFO-104/C1`) : un tableau, une colonne ou une table rendus par une fonction se comparent à une liste ou à un dictionnaire écrits dans `attendu`. Les résultats de ces programmes sont enregistrés par `python3 -m academy.tools.export_web --out DOSSIER --enregistrer` dans `academy/tools/programmes_enregistres.json`, car la machine qui construit le site n'a ni l'un ni l'autre : relance cette commande après chaque programme changé. Un tirage au hasard ne sert de résultat attendu nulle part. Les graphiques ne sont pas dans l'app.

### Ce que fait le modèle, à reprendre

- **Il écrit tout de suite.** La carte 1 est une décision, la carte 2 fait deviner ce que deux lignes affichent, la carte 3 lui fait taper son premier calcul. Aucune histoire de l'informatique, aucune installation. L'ordinateur, le terminal et les fichiers arrivent en section 5, quand il sait déjà programmer.
- **Un seul programme grandit.** Chaque section ajoute une chose au même programme utile : afficher un total, donner des noms aux nombres, mettre le résultat dans une phrase, réparer, placer ce qui reste. Une carte le réunit à la fin et le laisse **mettre ses propres nombres** (plus bas).
- **La mission est tranchée par son programme.** Il choisit au jugé entre deux offres, puis écrit les deux lignes qui répondent.
- **Une carte sur trois à peu près est un programme à écrire.** Entre deux, une prédiction, un ordre ou un choix : il réfléchit sans taper, et ces questions reviennent en révision.
- **L'erreur est un sujet du cours**, avec sa section : ce qui s'affiche avant l'arrêt, la ligne à lire, une seule correction à la fois, puis le programme qui tourne et qui se trompe.
- **La leçon à lire (`lecon.md`) sert à revoir**, jamais à découvrir : tout ce qu'elle dit a d'abord été essayé dans une carte.
- **Les exercices et le quiz parlent comme les cartes.** Le même mot partout : « message d'erreur », pas « traceback » ; « programme », pas « script » ; « ligne », pas « instruction ». Un exercice qui demande un ordinateur ou le dépôt du cours n'a pas sa place au milieu des autres : fais-en un programme de l'app, ou une carte `travail`.

### L'échelle d'une notion

Monte ces marches dans l'ordre, avec des nombres différents à chacune. Une notion simple peut en sauter ; aucune ne commence par la dernière.

| Marche | Ce qu'il fait | Type |
|---|---|---|
| 1. Prédire | il dit ce que le programme affiche, avant de le lancer | `texte`, `forme = 'sortie'` |
| 2. Remettre en ordre | il range 4 à 6 lignes | `ordre`, `forme = 'code'` |
| 3. Compléter | il remplace un `___` | `code` |
| 4. Corriger | il répare un programme qui tourne et donne un mauvais résultat | `code` |
| 5. Écrire | il écrit de 1 à 5 lignes | `code` |

- **Deux questions au moins par notion ne sont pas `code`** (marches 1 et 2, ou un choix) : seules celles-là reviennent en révision. Le quiz a 2 programmes à écrire au plus, et doit rester complet sans eux.
- **Peu à taper.** 1 à 5 lignes à écrire. Tout ce qui n'apprend rien (données, affichage) est déjà dans `depart`.
- **30 caractères par ligne au plus**, dans `depart`, `corrige` et `affiche` : au-delà, la ligne se coupe sur un petit téléphone et il ne sait plus où elle finit. Choisis des noms de 3 à 6 lettres, en français (`loyer`, `repas`, `frais`), et une sortie courte (`Reste : 320 €`). Un calcul long se coupe en deux avec un nom de plus : `frais = loyer + repas + bus`, puis `reste = revenu - frais`.
- **Un test déjoue le recopiage** : un `avec`, ou un deuxième appel dont le résultat est différent. Tant qu'aucun nombre n'a de nom, `avec` est impossible : interdis le résultat lui-même, `interdit = [{ mot = '630', message = '…' }]`.
- **Deux programmes faux au moins** par question `code` : ceux qu'un débutant écrit vraiment, et qui tournent. Lance-les, et regarde ce qu'ils donnent avant d'écrire leur `retour`.
- **`message` et `retour` sont des questions** sur ce que contient une variable à un moment précis (« Après le deuxième tour, que contient `somme` ? »), jamais la ligne à écrire.
- **Le `retour` parle de ce qu'il a sous les yeux.** L'app écrit déjà « Ligne 2 de l'affichage : `27`, pas `180` ». N'écris pas une deuxième fois que c'est faux : pose la question qui fait voir pourquoi (« 27 € pour un an, à 15 € par mois : est-ce possible ? »).
- **Une erreur de Python n'est pas une faute** : elle ne compte pas comme un essai. Lire son message fait partie du cours ; prévois une carte pour cela.
- **Ce qui change par rapport à la partie 4** : un programme à écrire dans les cartes tient lieu de carte `manipuler`, et « un nombre à trouver », dans le quiz, comprend une sortie à prédire et des lignes à ranger.
- Après le contrôle, relis ce qu'il écrit : la valeur obtenue, et la ligne `acceptees` à coller quand d'autres ordres sont justes.

### Le laisser mettre ses nombres

À la fin d'un chapitre, il doit pouvoir changer les données sans être compté faux. Chaque test donne alors **toutes** les données dans `avec`, une par ligne, et contrôle un calcul, jamais ce qui s'affiche. Extrait de `INFO-101.C1.K30` :

```toml
enonce = '''Écris les quatre calculs : `frais` et `reste` pour un mois, …'''

[[question.test]]
appel = 'par_an'
avec = '''revenu = 1000
loyer = 400
repas = 200
autres = 100'''
attendu = '3600'
message = '''Combien de dépenses retires-tu chaque mois ? Et combien de mois y a-t-il dans `par_an` ?'''
```

Vérifie-le : change tous les nombres de `corrige` et lance, il doit rester juste. Une fois la carte réussie, « Copier » lui donne son programme, et « Reprendre mon programme » le retrouve quand il rouvre la carte.

### NumPy, pandas et SQL

- **NumPy et pandas** tournent dans l'app et arrivent au premier programme qui les demande. Le site, lui, se compile sans eux : leurs résultats sont lus dans `academy/tools/programmes_enregistres.json`. Après tout changement, sur une machine qui les a : `python3 -m academy.tools.export_web --out DOSSIER --enregistrer`, puis la même commande avec `QA_SANS_NUMPY=oui` et sans `--enregistrer` pour vérifier.
- **SQL** : `from base import lire`, puis `lire(q)` lance une requête sur la petite base inventée du cours (`titres`, `ordres`), affiche le résultat et le rend en liste. `lire(q, base=2)` : d'autres données, pour les tests cachés. `from base import ouvrir` donne une connexion `sqlite3` à une copie neuve de la même base (`ouvrir(2)` pour l'autre). `sqlite3` lui-même est permis, en mémoire.
- **Terminal et Git** : `from terminal import taper`, puis `taper("""…""", monde)` tape des lignes dans un petit Linux d'exercice, affiche ce qu'il répond et rend le même texte. Rien ne sort de la mémoire : ni fichier réel, ni réseau. Mondes 1 et 2 : des fichiers texte ; 3 et 4 : un projet Git ; 5 et 6 : des branches et un dépôt partagé ; 7 à 10 : un projet avec linter, essais et `controle.sh` (tout passe, essai manqué, linter, les deux). Chaque programme a un terminal neuf ; `taper` sans monde continue dans le même. Pour un test caché, fais du monde un paramètre : `def f(monde=3): return taper("""…""", monde)`. Un numéro de commit dépend du message : ne le mets pas dans une réponse attendue si l'élève choisit ses mots. Dans `lecon.md`, écris ces programmes dans un bloc ```python simple, pas `:::python`. Une commande ajoutée à `academy/lab/terminal.py` se compare au vrai Linux dans `tests/academy/test_terminal.py`.
- **Une sortie à taper n'a qu'une colonne** : la barre `|` est pénible sur un téléphone.

### Du code dans un texte

- **Un bloc sombre est un programme, un bloc clair est ce qui s'affiche.** Entoure un programme de `` ```python `` (30 caractères par ligne ici aussi, le contrôle ne le vérifie pas) et une sortie, une commande ou un message d'erreur de `` ```text ``. Un message de Python va à la ligne tout seul ; raccourcis quand même son chemin (`C:\quant\budget.py`).
- **Les nombres d'un programme et ceux du texte ne s'écrivent pas pareil** : `1.05` et `1000` dans le code, 5 % et 1 000 € dans la phrase. Dis-le la première fois que cela arrive (carte `K23` du modèle, pour la virgule).
- **Dans une phrase, l'espace de « 1 000 € » est insécable** (U+00A0), sinon la ligne peut se couper au milieu du nombre. L'app colle déjà le signe € au nombre qui le précède, pas les milliers. Jamais d'espace insécable dans un programme, un `attendu` ou un `affiche`.
- Un `<<a>>` dans un texte va entre dollars ou entre accents graves.
- Un mot de Python se présente la première fois avec son sens français : « `print` veut dire "affiche" ».

### Le jouer en entier

Un chapitre de programmation ne se relit pas, il se joue. Depuis `app/`, une fois l'app construite (`npm run content && npm run build`), puis `npm run content` seul après chaque retouche :

```text
node e2e/chapitre.mjs INFO-101/C1                          toutes les bonnes réponses
node e2e/chapitre.mjs INFO-101/C1 --fautes --device petit  chaque programme faux, puis le bon
node e2e/chapitre.mjs INFO-101/C1 --section S3             une section
node e2e/chapitre.mjs INFO-101/C1 --banques                les exercices, puis un quiz
```

Il range une capture par moment dans `app/test-results/chapitre` et estime la durée. **Regarde les captures une par une.** Ce sont elles qui ont montré, pour le modèle : une ligne de programme coupée avant son « € », « 1 600 € » coupé en deux, un programme clair à côté d'un programme sombre. Aucun contrôle ne voit ces défauts.

La durée affichée suppose zéro erreur ; un débutant met une fois et demie à deux fois ce temps. `duree_min` compte ce temps-là, sans le travail sur ordinateur.

### Un modèle de questions : garder un total dans une boucle

Marche 1.

```toml
[[question]]
id = 'INFO-101.C4.K01'
type = 'texte'
forme = 'sortie'
niveau = 1
competences = ['INFO-101:iteration_intro']
enonce = '''Que va afficher ce programme ? Écris une ligne par affichage.'''
affiche = '''
somme = 0
for d in [5, 2]:
    somme = somme + d
    print(somme)
'''
acceptees = ['''5
7''']
solution = '''Premier tour : 0 + 5. Deuxième tour : 5 + 2. Le `print` est dans la boucle : il affiche à chaque tour.'''

[[question.piege]]
reponse = '7'
erreur = 'logique:print_lu_apres_la_boucle'
retour = '''Combien de fois Python lit-il la ligne `print(somme)` ?'''

[[question.piege]]
reponse = '''5
2'''
erreur = 'notion:remplace_au_lieu_d_ajouter'
retour = '''Au deuxième tour, que contient déjà `somme` avant l'addition ?'''
```

Marche 2.

```toml
[[question]]
id = 'INFO-101.C4.K02'
type = 'ordre'
forme = 'code'
niveau = 1
competences = ['INFO-101:iteration_intro']
enonce = '''Remets le programme en ordre : il affiche une seule fois le total de 4, 9 et 1.'''
elements = [
  'somme = 0',
  'for d in [4, 9, 1]:',
  '    somme = somme + d',
  'print(somme)',
]
solution = '''Le total part de 0, chaque tour ajoute une dépense, et l'affichage vient après le dernier tour.'''

[[question.piege]]
reponse = '4 avant 2'
erreur = 'logique:affiche_avant_de_calculer'
retour = '''Que contient `somme` au moment où ton `print` est lu ?'''
```

Marche 4. Le programme de départ tourne, et il est faux.

```toml
[[question]]
id = 'INFO-101.C4.K03'
type = 'code'
niveau = 2
competences = ['INFO-101:iteration_intro']
enonce = '''Ce programme devrait afficher le total des trois dépenses. Lance-le, puis corrige-le.'''
depart = '''
depenses = [20, 15, 8]
for d in depenses:
    somme = 0
    somme = somme + d
print(somme)
'''
corrige = '''
depenses = [20, 15, 8]
somme = 0
for d in depenses:
    somme = somme + d
print(somme)
'''
solution = '''`somme = 0` était relu à chaque tour et effaçait ce qui était déjà compté. Sa place est avant la boucle.'''

[[question.test]]
sortie = true
attendu = '43'
message = '''Au début du deuxième tour, que contient `somme` ?'''

[[question.test]]
appel = 'somme'
avec = 'depenses = [1, 2]'
attendu = '3'
cache = true
message = '''Avec `depenses = [1, 2]`, que garde `somme` à la fin ?'''

[[question.piege]]
erreur = 'logique:remise_a_zero_dans_la_boucle'
retour = '''Combien de fois Python lit-il la ligne `somme = 0` ?'''
programme = '''
depenses = [20, 15, 8]
for d in depenses:
    somme = 0
    somme = somme + d
print(somme)
'''

[[question.piege]]
erreur = 'notion:total_parti_de_un'
retour = '''Avant la première dépense, combien as-tu déjà compté ?'''
programme = '''
depenses = [20, 15, 8]
somme = 1
for d in depenses:
    somme = somme + d
print(somme)
'''
```

Marche 5.

```toml
[[question]]
id = 'INFO-101.C4.K04'
type = 'code'
niveau = 3
competences = ['INFO-101:iteration_intro']
enonce = '''Écris `grosses(depenses)` : elle rend le nombre de dépenses de plus de 100 €.'''
depart = '''
def grosses(depenses):
    n = 0
    # à toi
    return n

print(grosses([120, 45, 230]))
'''
corrige = '''
def grosses(depenses):
    n = 0
    for d in depenses:
        if d > 100:
            n = n + 1
    return n

print(grosses([120, 45, 230]))
'''
indices = ['''Quel nombre dois-tu garder d'un tour à l'autre ?''']
solution = '''`n` compte les dépenses qui passent le test ; une dépense de 100 € tout rond n'est pas « plus de 100 € ».'''

[[question.test]]
appel = 'grosses([120, 45, 230])'
attendu = '2'
message = '''Après la dépense de 45, combien en as-tu compté ?'''

[[question.test]]
appel = 'grosses([100, 101, 99])'
attendu = '1'
cache = true
message = '''Une dépense de 100 € tout rond est-elle « de plus de 100 € » ?'''

[[question.piege]]
erreur = 'logique:borne_comprise'
retour = '''Que vaut `100 >= 100` ? Et l'énoncé, que dit-il de 100 € ?'''
programme = '''
def grosses(depenses):
    n = 0
    for d in depenses:
        if d >= 100:
            n = n + 1
    return n
'''

[[question.piege]]
erreur = 'notion:somme_au_lieu_de_compter'
retour = '''Ton résultat est-il un nombre de dépenses, ou un nombre d'euros ?'''
programme = '''
def grosses(depenses):
    n = 0
    for d in depenses:
        if d > 100:
            n = n + d
    return n
'''
```
