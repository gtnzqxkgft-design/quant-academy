## Deux personnes, un programme {#S1}

:::presentation
Un projet sérieux se fait à plusieurs, et plusieurs idées avancent en même temps. Les branches séparent les idées, la fusion les réunit, et un dépôt partagé fait circuler le tout. Ce chapitre montre aussi quoi faire quand deux changements se contredisent.
:::

:::objectifs
- Créer une branche, changer de branche, la supprimer.
- Fusionner, et prévoir si Git aura une question.
- Régler un conflit, ou l'abandonner.
- Recevoir et envoyer des commits sans effacer ceux des autres.
:::

Les projets 5 et 6 du petit terminal ont quatre branches : `main`, `taux`, `minimum` et `essais`. Une collègue fictive, Nina, a déjà envoyé un commit que tu n'as pas encore reçu.

## Une branche par idée {#S2}

:::definition id=def-branche titre="Branche"
Une branche est un nom posé sur un commit. Le nom avance à chaque nouveau commit. `main` est la branche principale.

- `git branch` liste les branches.
- `git switch -c idee` crée `idee` et passe dessus.
- `git switch main` revient sur `main`.
- `git branch -d idee` supprime une branche fusionnée.
:::

Changer de branche change les fichiers du dossier. Enregistre ton travail avant.

:::point id=P1 type=nombre reponse="8"
Une branche part de `main`, qui contient 6 commits. Tu y fais 2 commits, et `main` en reçoit 3 de son côté. Combien de commits montre `git log` sur ta branche ?
:::

## Fusionner {#S3}

:::definition id=def-fusion titre="Fusion"
`git merge idee` fait entrer `idee` dans la branche où tu es.

- Si cette branche n'a pas bougé depuis la séparation, son nom avance : c'est une **avance rapide**.
- Sinon, Git crée un **commit de fusion**, qui a deux parents.
:::

```python
from terminal import taper
taper("""
git merge minimum
cat frais.py
git log --oneline
""", 5)
```

:::point id=P2 type=nombre reponse="11"
Deux branches ont 5 commits en commun. Depuis, `main` en a reçu 2 et `idee` 3. Combien de commits contient `main` après `git merge idee` ?
:::

## Quand Git te pose une question {#S4}

:::definition id=def-conflit titre="Conflit"
Les deux côtés ont changé les mêmes lignes. Git s'arrête et écrit les deux versions dans le fichier, entre trois lignes de marque : `<<<<<<< HEAD`, `=======` et `>>>>>>> taux`. En haut, ta branche. En bas, celle que tu fusionnes.
:::

:::propriete id=met-conflit titre="Régler un conflit"
1. `git status` : quels fichiers sont en conflit ?
2. Dans chaque fichier, garde les bonnes lignes et enlève les trois marques.
3. Relis, lance les essais.
4. `git add f` : ce fichier est réglé.
5. `git commit` : la fusion est enregistrée.
:::

`git merge --abort` revient à la situation d'avant.

:::attention
`git add` accepte un fichier qui contient encore des marques. Personne ne te préviendra.
:::

:::point id=P3 type=nombre reponse="6"
Un fichier contient 2 blocs de conflit. Combien de lignes de marque faut-il enlever ?
:::

## Partager {#S5}

:::definition id=def-distant titre="Dépôt partagé"
`origin` est le nom habituel du dépôt partagé.

- `git clone adresse` : première copie du projet, avec tout l'historique.
- `git fetch` : recevoir, sans fusionner.
- `git pull` : recevoir et fusionner.
- `git push` : envoyer ses commits.
:::

Une **demande de fusion** (*pull request*) propose une branche à l'équipe. Une personne relit, les contrôles passent, puis la branche entre dans `main`.

:::point id=P4 type=nombre reponse="4"
Tu as 3 commits que le dépôt partagé n'a pas. Il en a 2 que tu n'as pas. `git pull` crée un commit de fusion. Combien de commits enverra `git push` ?
:::

## Comme en entretien {#S6}

:::exemple titre="Une fusion propre, un programme cassé"
Une branche renomme `frais` en `commission`. Une autre ajoute un fichier qui appelle `frais`. La fusion se fait sans conflit. Que se passe-t-il ensuite, et comment s'en protéger ?

--- solution ---

Les deux branches ont changé des lignes différentes : Git ne voit rien. Au premier lancer, le nouveau fichier appelle une fonction qui n'existe plus. La protection : des essais lancés après chaque fusion, si possible par une machine, avant que `main` change. C'est le sujet du chapitre 5.
:::

:::methode titre="Une journée à plusieurs"
1. `git switch main`, `git pull`.
2. `git switch -c` et un nom qui dit l'idée.
3. De petits commits.
4. `git push -u origin` et le nom de la branche, puis une demande de fusion.
5. Après la fusion, on supprime la branche.
:::

**Ton tour.** Dans le programme de la section 3, fusionne aussi `taux`, puis lis le fichier avec `cat`.

## Récapitulatif {#S7}

:::resume
- Une branche : un nom, une idée, une vie courte.
- On fusionne depuis la branche qui reçoit.
- Conflit : choisir, enlever les marques, `git add`, `git commit`.
- `git pull` avant `git push`, jamais `--force` sur une branche partagée.
- Après une fusion, les essais.
:::

:::references
- [git-pro-fr] couvre : branches, fusions, conflits et dépôts distants ; gratuit, en français.
:::
