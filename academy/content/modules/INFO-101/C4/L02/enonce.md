Le fichier `donnees/spy_2025.csv` contient les cours de clôture ajustés de SPY, l'ETF qui réplique le S&P 500, du 2024-12-31 au 2025-12-31 (cours ajustés des dividendes, pas les cours cotés). Sa première ligne est l'en-tête `date,SPY` ; chaque ligne suivante donne une date et un cours. Tu vas lire ce fichier avec le module `csv` de la bibliothèque standard, sans pandas.

1. Écris la fonction `lire_cours(chemin)`. Elle ouvre le fichier CSV dont le chemin est `chemin`, avec `encoding="utf-8"` et `newline=""`, dans un bloc `with` ; elle saute la ligne d'en-tête ; elle **renvoie** la liste des valeurs de la **deuxième colonne** (indice 1), converties en `float`, dans l'ordre du fichier. Elle ne doit pas dépendre du nom de la colonne : les tests l'appellent aussi sur un autre fichier CSV, dont l'en-tête est `date,prix`.
2. Range dans `cours` la liste renvoyée par `lire_cours` pour le fichier `donnees/spy_2025.csv` (la ligne est déjà écrite), puis dans `nb_cours` le nombre de cours lus.
3. Affiche exactement ces quatre lignes, dans cet ordre, où chaque `...` est calculé par ton programme :

```text
Nombre de cours : ...
Premier cours : ...
Dernier cours : ...
Variation sur la période : ... %
```

Le premier et le dernier cours sont écrits avec deux décimales ; la variation est le rendement simple entre le premier et le dernier cours, en pourcentage, avec deux décimales.

Contrôle : le premier cours affiché doit être celui du 2024-12-31, 577,70 USD, et le dernier celui du 2025-12-31, 680,06 USD. Si tu obtiens autre chose, affiche `cours[0]`, `cours[1]` et `cours[2]`, et compare-les aux premières lignes du fichier ouvert dans ton éditeur.

Contraintes : aucun nombre de la sortie ne doit être écrit à la main dans le code ; le script ne demande rien au clavier ; il n'écrit rien dans le fichier de données.

Messages d'erreur fréquents : `ValueError: could not convert string to float` signale qu'une chaîne qui n'est pas un nombre a été convertie (relis le message : quelle chaîne est citée ?) ; `FileNotFoundError` signale un chemin faux (le script est exécuté depuis le dossier `travail/`, et le fichier est dans `travail/donnees/`) ; un `TypeError` qui cite `NoneType`, comme `object of type 'NoneType' has no len()`, signale que `lire_cours` n'a renvoyé aucune valeur (vérifie son `return`).

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C4.L02`, puis `python -m academy lab check INFO-101.C4.L02`.
