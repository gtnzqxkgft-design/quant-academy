**Convertir les données d'un relevé.** Un courtier exporte ton relevé de compte-titres sous forme de texte, avec la virgule décimale française (exemple fictif, titre imaginaire `XYZ`). Le fichier de départ contient quatre chaînes de caractères : `ticker`, `prix_texte`, `quantite_texte` et `seuil_texte`. Complète les lignes marquées `...` pour obtenir :

- `prix` : le prix unitaire, en `float` (remplace d'abord la virgule par un point) ;
- `quantite` : le nombre d'actions, en `int` ;
- `seuil` : le seuil d'alerte en euros, en `int` ;
- `valeur` : la valeur de la position, prix multiplié par quantité (un `float`) ;
- `depasse_seuil` : un `bool` qui vaut `True` si `valeur` est strictement supérieure à `seuil`, et `False` sinon ; obtiens-le avec une comparaison ;
- `ligne` : la chaîne `XYZ : Q x P EUR = V EUR`, où `XYZ` vient de `ticker`, `Q` est la quantité, `P` le prix avec exactement deux décimales et `V` la valeur avec exactement deux décimales.

Le script affiche ensuite `ligne`, puis la phrase `Au-dessus du seuil : ` suivie de `depasse_seuil`.

Tant qu'une ligne contient encore `...`, la variable qu'elle définit vaut `...`, une valeur que Python affiche sous le nom `Ellipsis` : c'est pourquoi le fichier de départ affiche `Ellipsis`. De même, un message d'erreur qui cite `ellipsis` signale une variable dont la ligne marquée `...` n'est pas encore complétée.

Contraintes :

- utilise les fonctions de conversion du chapitre ; ne recopie aucun nombre à la main ;
- ne modifie pas les quatre premières affectations : si le courtier change un nombre dans le relevé, ton script doit rester juste ;
- construis `ligne` avec une f-string.

Essaie aussi, une fois, `float(prix_texte)` sans remplacer la virgule : lis le message d'erreur et repère la ligne qu'il indique. Puis corrige.

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C2.L02`, puis `python -m academy lab check INFO-101.C2.L02`.
