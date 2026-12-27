**Combien d'actions acheter ?** Tu disposes d'un budget pour acheter des actions d'une société (exemple fictif). Chaque ordre coûte des frais fixes, payés une fois. Pour éviter les approximations des `float`, tous les montants du fichier de départ sont exprimés en **centimes**, avec des `int` :

- `budget_centimes` : ton budget (500000 centimes, soit 5 000,00 EUR) ;
- `prix_centimes` : le prix d'une action (11840 centimes, soit 118,40 EUR) ;
- `frais_centimes` : les frais fixes de l'ordre (199 centimes, soit 1,99 EUR).

On n'achète que des actions entières. Complète les lignes marquées `...` pour obtenir :

- `disponible` : ce qui reste du budget une fois les frais payés, en centimes (`int`) ;
- `nb_actions` : le plus grand nombre d'actions que l'on peut payer avec `disponible` (`int`) ;
- `reste_centimes` : l'argent qui reste après l'achat, en centimes (`int`) ;
- `reste_euros` : le même reste, converti en euros (un `float`) ;
- `verifie` : un `bool` qui vaut `True` si le coût des actions, plus les frais, plus le reste, redonne exactement le budget ; obtiens-le avec une comparaison `==` entre deux `int` ;
- `message` : la chaîne `N actions achetées, reste R EUR`, où `N` est `nb_actions` et `R` le reste en euros avec exactement deux décimales.

Le script affiche ensuite `message` et `verifie`.

Tant qu'une ligne contient encore `...`, la variable qu'elle définit vaut `...`, une valeur que Python affiche sous le nom `Ellipsis` : c'est pourquoi le fichier de départ affiche `Ellipsis`. De même, un message d'erreur qui cite `ellipsis` signale une variable dont la ligne marquée `...` n'est pas encore complétée.

Contraintes :

- calcule `nb_actions` avec la division entière `//` ; aucun `float` ne doit apparaître avant le calcul de `reste_euros` ;
- ne recopie aucun résultat à la main et ne modifie pas les trois premières affectations : le script doit rester juste pour n'importe quel budget, prix ou frais ;
- avant d'exécuter, estime à la main le nombre d'actions : environ 5 000 divisé par 118, puis compare.

Question de réflexion (non testée) : pourquoi la comparaison `==` est-elle sûre ici, alors que la leçon déconseille `==` entre deux `float` ?

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C2.L03`, puis `python -m academy lab check INFO-101.C2.L03`.
