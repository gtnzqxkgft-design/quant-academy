# Écrire un chapitre : la consigne complète

Pour toute personne ou tout programme qui écrit un chapitre dans une copie du dépôt, avant relecture. Un chapitre à la fois, un commit par chapitre.

## 1. À qui on parle

Une personne qui a le niveau du lycée en maths et qui veut arriver au niveau d'un master en finance. **On n'apprend pas ici en lisant** : on essaie, on se trompe, puis on recommence. Beaucoup de débutants trouvent la comptabilité aride : chaque notion arrive donc par une décision à prendre (prêter, acheter, embaucher, refuser), jamais par une définition.

## 2. À lire avant d'écrire

1. La fiche du module, `academy/content/modules/<MODULE>/module.toml`, commentaires compris : objectifs, notions, démonstrations, précautions.
2. `docs/quant_academy/V2.md`, parties 3 et 5, puis `docs/quant_academy/AUTHORING.md`, parties 0 et 5 à 8.
3. Deux modèles en entier : `FIN-103/C4` et `FIN-104/C3` pour la finance ; `MATH-103/C2` et `MATH-105/C4` pour les maths.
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

Français simple, tutoiement, aucun compliment, aucun émoji. Aucune information personnelle, aucun chemin de ton ordinateur, aucun nom d'outil d'écriture dans les fichiers.

## 6. Contrôler, puis envoyer

1. Recalcule chaque nombre avec un petit script : énoncés, solutions, pièges, chaque jeu de valeurs.
2. `python3 -m academy.tools.controle_chapitre <MODULE>/<Cn>` : corrige jusqu'à lire « prêt à être relu ». Corrige le fond, pas seulement le compte : un exemple vide ajouté pour passer sera refusé à la relecture.
3. `python3 -m academy lint` : 0 erreur, et aucun nouvel avertissement sur ton chapitre.
4. `python3 -m pytest -q tests/academy/test_content_lint.py tests/academy/test_mathobjects.py tests/academy/test_value_sets.py` : tout passe.
5. Relis le chapitre dans l'ordre, comme un débutant, et réponds toi-même à chaque question.
6. Un commit par chapitre, message en français. Envoie sur ta propre branche, jamais sur `main`.
7. Termine par un compte rendu de dix lignes : ce que tu n'as pas pu vérifier, et les passages dont tu doutes.
