## La version d'hier {#S1}

:::presentation
Un projet change tous les jours, et une erreur peut passer inaperçue pendant des semaines. Git garde l'historique complet : qui a changé quoi, quand, et pourquoi. Toutes les équipes techniques s'en servent, dans un fonds comme dans une usine de fusées.
:::

:::objectifs
- Choisir ce que l'on enregistre, puis l'enregistrer.
- Lire l'historique et comparer deux versions.
- Revenir en arrière sans rien casser.
- Garder les secrets et les gros fichiers hors du dépôt.
:::

Dans l'app, `taper` ouvre un petit Git d'exercice, avec des projets inventés. Le nombre à la fin choisit le projet : `taper("git log --oneline", 3)`. Les messages sont un peu plus courts que les vrais.

## Préparer, puis enregistrer {#S2}

:::definition id=def-commit titre="Commit"
`git init` crée un **dépôt** : un dossier dont Git garde l'historique. `git add f` met la version actuelle du fichier `f` dans la **zone de préparation**. `git commit -m "message"` enregistre tout ce qui est préparé : c'est un **commit**, une photo du projet avec un message et un numéro.
:::

`git status` dit où en est chaque fichier. En version courte, `git status -s` :

| Signe | Sens |
| --- | --- |
| `??` | fichier que Git ne suit pas |
| ` M` | modifié, pas préparé |
| `M ` | modifié et préparé |
| `A ` | nouveau et préparé |

:::point id=P1 type=nombre reponse="2"
Tu modifies 5 fichiers. Tu fais `git add` sur 2 d'entre eux, puis `git commit`. Combien de fichiers changés contient ce commit ?
:::

Un bon commit porte **une seule idée**. Il se relit vite et s'annule sans dégât.

## Lire l'historique {#S3}

:::definition id=def-historique titre="Remonter dans l'historique"
`HEAD` désigne le dernier commit, `HEAD~1` celui d'avant, `HEAD~2` le précédent.

- `git log --oneline` : un commit par ligne, le plus récent en haut.
- `git diff HEAD~1 HEAD` : ce que le dernier commit a changé.
- `git show HEAD~2:prix.py` : le fichier tel qu'il était.
:::

```python
from terminal import taper
taper("""
git log --oneline
git diff HEAD~1 HEAD
""", 3)
```

Dans une comparaison, `-` marque une ligne enlevée et `+` une ligne ajoutée.

:::point id=P2 type=nombre reponse="7"
Un historique en ligne droite contient 9 commits, numérotés de 1 à 9. Quel est le numéro de `HEAD~2` ?
:::

## Revenir en arrière {#S4}

:::definition id=def-retour titre="Trois retours"
- `git restore f` remet le fichier `f` du dossier. Ce qui n'était pas enregistré est perdu.
- `git restore --staged f` retire `f` de la préparation, sans toucher au fichier.
- `git revert HEAD` ajoute un commit qui défait le dernier.
:::

:::attention
`git restore` ne demande rien. Regarde d'abord `git diff`.
:::

:::point id=P3 type=nombre reponse="11"
Un historique contient 10 commits. Tu annules le dernier avec `git revert HEAD`. Combien de commits contient-il ?
:::

## Ce qui n'entre pas dans Git {#S5}

:::definition id=def-gitignore titre="Fichiers ignorés"
Le fichier `.gitignore` contient un motif par ligne : `*.env`, `donnees/`. Git ne prend jamais ces fichiers avec `git add .`. Il ne retire pas ceux qui sont déjà dans l'historique.
:::

:::propriete id=prop-photo titre="Un commit garde tout"
Chaque commit enregistre une photo complète du projet. Supprimer un fichier dans un nouveau commit ne change pas les anciennes photos.
:::

:::demonstration de=prop-photo
Le commit $n$ contient la clé. Le commit $n+1$ est une autre photo, sans la clé. La photo $n$ n'a pas été modifiée. `HEAD~1` la désigne, et `git show HEAD~1:cles.env` affiche la clé.
:::

Une clé entrée dans un dépôt partagé doit donc être **annulée**, puis remplacée.

:::point id=P4 type=nombre reponse="3"
Un dossier neuf contient `a.py`, `b.py`, `cle.env` et un `.gitignore` avec la ligne `*.env`. Après `git init` et `git add .`, combien de fichiers sont préparés ?
:::

## Comme en entretien {#S6}

:::exemple titre="Trouver quand un calcul s'est cassé"
Un indicateur est faux aujourd'hui, et il était juste il y a 100 commits. Comment trouver le commit coupable ?

--- solution ---

On teste le commit du milieu. S'il est juste, l'erreur vient après ; sinon, elle vient avant ou de lui. On recommence sur la moitié suspecte. Sept essais suffisent, car $2^7 = 128$ dépasse 100. `git bisect` choisit les commits à notre place.
:::

:::methode titre="Avant chaque commit"
1. `git status` : quels fichiers ont changé ?
2. `git diff` : quelles lignes ? Aucune clé, aucun essai oublié ?
3. `git add`, fichier par fichier.
4. Un message qui dit ce que fait le commit, et pourquoi.
:::

**Ton tour.** Dans le programme de la section 3, remplace le nombre 3 par 4, et cherche quel commit a cassé le calcul du rendement.

## Récapitulatif {#S7}

:::resume
- `git add` prépare, `git commit` enregistre.
- `HEAD~1` : le commit d'avant.
- `git restore` remet un fichier, `git revert` défait un commit.
- `.gitignore` avant le premier `git add .`.
- Un secret enregistré est un secret à changer.
:::

:::references
- [git-pro-fr] couvre : dépôt, préparation, commit, historique et annulation ; gratuit, en français.
:::
