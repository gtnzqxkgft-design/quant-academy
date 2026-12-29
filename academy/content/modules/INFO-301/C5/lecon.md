## Vendredi, 19 h {#S1}

:::presentation
Tu sais écrire des essais, lire un linter et relire un changement. Reste à le faire à chaque fois, sans y penser. Un script, un crochet et une machine s'en chargent. C'est ainsi que des équipes de cent personnes changent le même programme chaque jour sans le casser.
:::

:::objectifs
- Écrire un script qui lance le linter et les essais.
- Lire un code de sortie, et arrêter un script au premier échec.
- Lancer ce script avant chaque commit.
- Expliquer ce que protège l'intégration continue, et ce qu'elle ne protège pas.
:::

Les projets 7 à 10 du petit terminal contiennent `prix.py`, ses essais `essais.py`, un petit linter `regles.py` et un script `controle.sh`. Dans le 7, tout passe. Dans le 8, un essai échoue. Dans le 9, le linter se plaint. Dans le 10, les deux.

## Une commande pour tout {#S2}

:::definition id=def-controle titre="Script de contrôle"
Un fichier du projet qui lance tous les contrôles, l'un après l'autre : la forme, les types, les essais. On le lance avec `sh controle.sh`. Les contrôles rapides passent en premier.
:::

```python
from terminal import taper
taper("""
cat controle.sh
sh controle.sh
""", 7)
```

:::point id=P1 type=nombre reponse="3"
À la main, un contrôle prend 3 minutes, et tu le fais 4 fois par jour. Écrire le script prend 36 minutes. Au bout de combien de jours as-tu regagné ce temps ?
:::

## Vert ou rouge {#S3}

:::definition id=def-sortie titre="Code de sortie"
Chaque commande rend un nombre : 0 si elle a réussi, un autre nombre sinon. `$?` contient le code de la commande précédente. `&&` lance la suite en cas de réussite, `||` en cas d'échec.
:::

:::propriete id=prop-dernier titre="Le code d'un script"
Le code d'un script est celui de sa dernière commande. Avec `set -e` en première ligne, le script s'arrête à la première commande qui échoue, et rend le code de celle-ci.
:::

:::demonstration de=prop-dernier
Sans `set -e`, le terminal passe à la ligne suivante même après un échec. Si le linter rend 1 et que les essais rendent 0, le dernier code est 0 : le script semble réussi. Avec `set -e`, la ligne des essais n'est jamais lue, et le code reste 1.
:::

:::attention
Dans un tuyau `a | b`, seul le code de `b` compte. Écris `set -o pipefail` au début du script si tu en utilises.
:::

:::point id=P2 type=nombre reponse="2"
Un script commence par `set -e` et enchaîne 6 contrôles. Le quatrième échoue. Combien de contrôles ne sont pas lancés ?
:::

## Avant chaque commit {#S4}

:::definition id=def-crochet titre="Crochet"
Un crochet est un script que Git lance à un moment précis. `.git/hooks/pre-commit` se lance avant chaque commit. S'il échoue, le commit est refusé. Le fichier doit être exécutable : `chmod +x`.
:::

`git commit --no-verify` saute le crochet. Et le dossier `.git` ne se partage pas : chaque personne installe le sien.

:::point id=P3 type=nombre reponse="6"
Tu tentes 8 commits. Le crochet en refuse 3. Tu en forces 1 avec `--no-verify`, et tu abandonnes les autres. Combien de nouveaux commits dans l'historique ?
:::

## La machine qui vérifie toujours {#S5}

:::definition id=def-continu titre="Intégration continue"
À chaque envoi, un service démarre une machine neuve, y copie le projet, lance le contrôle et affiche le résultat à côté du commit. Sur GitHub, un fichier rangé dans `.github/workflows` décrit ce travail.
:::

| Ligne du fichier | Ce qu'elle dit |
| --- | --- |
| `on: [push]` | à chaque envoi |
| `runs-on: ubuntu-latest` | sur une machine Linux neuve |
| `uses: actions/checkout@v6` | copie d'abord le projet |
| `run: sh controle.sh` | puis lance notre script |

Le bouton « fusionner » peut rester fermé tant que le contrôle est rouge.

:::point id=P4 type=nombre reponse="8"
Un essai capricieux échoue pour rien une fois sur 5. Le contrôle est lancé 40 fois dans le mois. Combien de fausses alertes, en moyenne ?
:::

## Comme en entretien {#S6}

:::exemple titre="Un nouveau projet, le premier jour"
« Vous reprenez un projet sans aucun contrôle. Que mettez-vous en place, et dans quel ordre ? »

--- solution ---

D'abord un essai, sur le calcul le plus important : un seul, qui passe. Ensuite un script qui le lance, avec `set -e`. Puis l'intégration continue, qui lance ce script à chaque envoi : le filet existe dès le premier jour. Enfin, on ajoute le linter, les types et d'autres essais, un par un, en gardant toujours le vert.
:::

:::methode titre="Quand le contrôle devient rouge"
1. Lis la **première** erreur, pas la dernière.
2. Lance le même script chez toi.
3. S'il est vert chez toi, compare : un fichier oublié, une version différente, l'heure ?
4. Répare, ou annule le commit avec `git revert`.
5. Si l'erreur n'avait pas d'essai, ajoute-le.
:::

**Ton tour.** Dans le programme de la section 2, remplace 7 par 10. Que vois-tu ? Que ne vois-tu pas ?

## Récapitulatif {#S7}

:::resume
- Un script de contrôle, suivi par Git, le plus rapide d'abord.
- Code 0 : réussi. `set -e` en première ligne.
- Le crochet prévient vite, mais il se saute.
- L'intégration continue vérifie chaque envoi, sur une machine neuve.
- Le vert ne vaut que ce que valent les essais.
:::

:::references
- [bash-manuel] couvre : codes de sortie, `set -e` et tuyaux ; gratuit, en anglais.
- [github-actions-debut] couvre : premier contrôle automatique sur GitHub ; gratuit, en anglais.
:::
