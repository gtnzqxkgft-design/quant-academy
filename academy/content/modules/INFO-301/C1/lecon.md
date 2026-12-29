## Deux millions de lignes {#S1}

:::presentation
Un terminal est une fenêtre où l'on écrit des ordres. Les serveurs de calcul, les robots de marché et les outils de contrôle se pilotent ainsi. Ce chapitre donne une vingtaine de commandes, et surtout la façon de les enchaîner.
:::

:::objectifs
- Se déplacer dans les dossiers et lire un chemin.
- Copier, déplacer et supprimer sans accident.
- Enchaîner des commandes avec des tubes et des redirections.
- Lire et changer des permissions, lancer un script.
:::

Dans l'app, `taper` envoie des lignes à un petit terminal d'exercice. Ses fichiers sont inventés, et rien ne touche à ton appareil : tu peux tout casser. Au prochain lancer, tout est remis en place.

## Où suis-je ? {#S2}

:::definition id=def-chemin titre="Chemin"
La racine `/` contient tous les dossiers. Un chemin **absolu** part de la racine : `/home/toi/cours`. Un chemin **relatif** part du dossier où tu es : `cours`. Le signe `..` désigne le dossier au-dessus, `.` le dossier où tu es, `~` ta maison.
:::

| Commande | Effet |
| --- | --- |
| `pwd` | affiche où tu es |
| `ls` | montre le contenu du dossier |
| `cd cours` | entre dans `cours` |
| `cd ..` | remonte d'un dossier |

```python
from terminal import taper
taper("""
pwd
ls
cd cours
ls
""")
```

:::point id=P1 type=nombre reponse="2"
Tu es dans `/home/toi/projet/cours` et tu tapes `cd ../..`. Combien de noms de dossiers contient le chemin affiché par `pwd` ?
:::

## Ranger ses fichiers {#S3}

:::definition id=def-fichiers titre="Copier, déplacer, supprimer"
- `cp a b` copie, `cp -r` copie un dossier entier.
- `mv a b` déplace ou renomme.
- `mkdir d` crée un dossier, `mkdir -p a/b` crée tout le chemin.
- `rm a` supprime un fichier, `rm -r d` un dossier et tout son contenu.

L'étoile `*` remplace n'importe quelle suite de lettres : `*.csv` désigne tous les fichiers qui finissent par `.csv`.
:::

:::attention
`rm` ne demande rien et n'a pas de corbeille. Essaie d'abord le motif avec `ls`.
:::

:::point id=P2 type=nombre reponse="2"
Un dossier contient `a.csv`, `b.csv`, `csv.txt` et `notes.md`. Combien de fichiers désigne `*.csv` ?
:::

## Des commandes en chaîne {#S4}

:::definition id=def-tube titre="Tube et redirection"
`a | b` donne la sortie de `a` à la commande `b`. `a > f` écrit la sortie dans le fichier `f` et efface l'ancien contenu. `a >> f` ajoute à la fin. `2>` fait de même avec les messages d'erreur.
:::

| Commande | Effet |
| --- | --- |
| `cat f` | affiche le fichier |
| `head -n 5`, `tail -n 5` | les cinq premières, les cinq dernières lignes |
| `tail -n +2` | à partir de la deuxième ligne |
| `grep mot` | garde les lignes qui contiennent le mot (`-v` : les autres, `-c` : leur nombre) |
| `cut -d, -f1` | garde la première colonne |
| `sort` | trie (`-n` : des nombres, `-r` : à l'envers) |
| `uniq -c` | compte les lignes identiques qui se suivent |
| `wc -l` | compte les lignes |

Chaque commande finit par un code : 0 si elle a réussi, un autre nombre sinon. `a && b` lance `b` après une réussite, `a || b` après un échec.

:::point id=P3 type=nombre reponse="3"
Un journal a 8 lignes, dont 3 contiennent ERREUR. Qu'affiche `grep ERREUR journal.log | wc -l` ?
:::

## Qui a le droit ? {#S5}

:::definition id=def-droits titre="Permissions"
`ls -l` montre neuf lettres, par groupes de trois : le propriétaire, le groupe, les autres. `r` permet de lire, `w` d'écrire, `x` d'exécuter. En chiffres, `r` vaut 4, `w` vaut 2, `x` vaut 1, et l'on additionne : `chmod 640 f` donne `rw-` au propriétaire, `r--` au groupe et rien aux autres.
:::

Un **script** est un fichier de commandes. `sh s.sh` le lance. `./s.sh` aussi, s'il a le droit `x`. Dans le script, `$1` est le premier mot écrit après son nom.

:::point id=P4 type=nombre reponse="6"
Quel chiffre donne le droit de lire et celui d'écrire ?
:::

## Comme en entretien {#S6}

:::exemple titre="Les trois heures les plus chargées"
Un journal contient des lignes comme `09:12 ERREUR prix absent`. Quelles sont les trois heures qui ont le plus d'erreurs ?

--- solution ---

`grep ERREUR journal.log | cut -d: -f1 | sort | uniq -c | sort -rn | head -n 3`. On garde les erreurs, puis l'heure, écrite avant les deux points. On regroupe, on compte, on range du plus grand au plus petit, et on garde trois lignes.
:::

:::methode titre="Construire une longue commande"
1. Tape la première commande seule et regarde.
2. Ajoute un tube, une commande, et regarde encore.
3. Garde l'écriture dans un fichier pour la fin.
:::

**Ton tour.** Dans le programme de la section 2, affiche les prix d'Alba du plus grand au plus petit.

## Récapitulatif {#S7}

:::resume
- `/` : la racine ; `..` : au-dessus ; `~` : ta maison.
- `cp` garde l'original, `mv` non, `rm` détruit.
- `|` relie, `>` efface et écrit, `>>` ajoute.
- `sort` avant `uniq`.
- `r` 4, `w` 2, `x` 1.
:::

:::references
- [bash-manuel] couvre : tubes, redirections, codes de sortie et scripts ; en anglais.
:::
