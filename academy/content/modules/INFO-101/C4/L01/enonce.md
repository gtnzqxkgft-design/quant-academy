Le fichier de départ contient la liste `prix` : cinq cours de clôture hebdomadaires d'une action, en EUR (exemple fictif). Tu vas écrire trois fonctions courtes, puis les utiliser pour afficher les rendements de chaque semaine.

1. `rendement_simple(p0, p1)` **renvoie** (avec `return`) le rendement simple entre le prix `p0` et le prix `p1`, en nombre décimal : $\dfrac{p_1}{p_0} - 1$, où $p_0$ est le prix au début de la période et $p_1$ le prix à la fin. Par exemple, `rendement_simple(100.0, 105.0)` vaut environ `0.05`.
2. `rendements(liste_prix)` **renvoie** la liste des rendements entre deux prix consécutifs de `liste_prix`, dans l'ordre. Elle utilise une boucle `for` et appelle `rendement_simple`. Une liste de $n$ prix donne $n - 1$ rendements. Elle ne modifie pas `liste_prix`.
3. `nb_hausses(liste_rendements)` **renvoie** le nombre de rendements **strictement positifs** de la liste (un rendement nul n'est pas une hausse).

Ensuite, à la fin du fichier :

- range dans la variable `rdts` la liste des rendements de `prix` (cette ligne est déjà écrite) ;
- affiche une ligne par rendement, numérotée à partir de 1, au format `Semaine 1 : 3.00 %` (le rendement en pourcentage, deux décimales, une espace, puis `%`) ;
- affiche enfin la ligne `Semaines en hausse : 3 sur 4`, où les deux nombres sont calculés par ton programme avec `nb_hausses` et `len`.

Contraintes : ne modifie pas la liste `prix` ; aucun résultat ne doit être écrit à la main dans le code ; les tests appellent aussi tes fonctions sur d'autres listes que `prix`.

Méthode conseillée : écris une fonction, exécute le fichier, vérifie à la main un ou deux résultats avec un tableau de trace, puis passe à la suivante. Si un test dit qu'une fonction renvoie `None`, ou si l'exécution s'arrête sur un message qui cite `NoneType`, une de tes fonctions n'a renvoyé aucune valeur : relis la différence entre afficher et renvoyer (section *Les fonctions : nommer un calcul pour le réutiliser* du chapitre C4).

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C4.L01`, puis `python -m academy lab check INFO-101.C4.L01`.
