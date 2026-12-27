Ton premier lab sert à prendre en main le cycle complet : récupérer un fichier de départ, l'écrire, l'exécuter toi-même, puis le faire vérifier. Le code demandé est court ; ce qui compte, c'est de faire chaque étape dans ton terminal.

Le fichier de départ donne deux valeurs d'une ligne de portefeuille (exemple fictif) : `nombre_actions = 10` et `prix = 25`. Remplace les trois lignes `...` par trois instructions `print`, pour que le script affiche exactement ces trois lignes, dans cet ordre :

```text
Quant Academy : premier script
Portefeuille fictif : 10 actions à 25 EUR
Valeur : 250 EUR
```

Contraintes :

- la première ligne est un texte fixe, écrit entre guillemets ;
- la deuxième et la troisième ligne sont construites avec des f-strings (un `f` juste avant les guillemets, et des accolades autour de ce qui doit être calculé) à partir de `nombre_actions` et de `prix`, sans recopier leurs valeurs ;
- la valeur 250 est calculée par le script (nombre d'actions multiplié par le prix), pas écrite à la main ;
- ne modifie pas les deux lignes qui donnent les valeurs de départ.

Avant de faire vérifier ton fichier, exécute-le toi-même avec `python travail/INFO-101.C1.L01.py` et compare sa sortie, caractère par caractère, avec les trois lignes ci-dessus (espaces autour des deux-points compris).

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C1.L01`, puis `python -m academy lab check INFO-101.C1.L01`.
