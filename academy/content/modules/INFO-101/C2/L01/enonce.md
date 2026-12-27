**Rendement d'une position.** Tu as acheté `nb_actions` actions d'une société au prix unitaire `prix_achat`, puis tu les as revendues au prix unitaire `prix_vente` (exemple fictif, prix en euros, frais ignorés). Le fichier de départ définit ces trois variables. Complète les quatre lignes marquées `...` pour obtenir :

- `plus_value` : le gain total en euros sur toute la position, un nombre décimal (`float`) ;
- `rendement` : le rendement simple de la position, en nombre décimal (`0.05` pour 5 %) ; le rendement simple est l'écart entre le prix de vente et le prix d'achat, divisé par le prix d'achat ;
- `message` : la chaîne `Rendement : X.XX %`, où `X.XX` est le rendement exprimé en pourcentage avec exactement deux décimales (une espace avant le signe `%`) ;
- `message_gain` : la chaîne `Plus-value : Y.YY EUR`, où `Y.YY` est la plus-value avec exactement deux décimales.

Le script affiche ensuite `message`, puis `message_gain`, avec `print`.

Tant qu'une ligne contient encore `...`, la variable qu'elle définit vaut `...`, une valeur que Python affiche sous le nom `Ellipsis` : c'est pourquoi le fichier de départ affiche `Ellipsis`. De même, un message d'erreur qui cite `ellipsis` signale une variable dont la ligne marquée `...` n'est pas encore complétée.

Contraintes :

- construis les deux messages avec des f-strings ;
- calcule tout à partir des trois variables du début : si tu changes `prix_vente`, tous les résultats doivent changer ; n'écris jamais un résultat à la main ;
- ne modifie pas les trois premières affectations.

Avant de lancer les tests, prévois à la main la valeur de `rendement`, puis compare avec ce qu'affiche ton script.

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C2.L01`, puis `python -m academy lab check INFO-101.C2.L01`.
