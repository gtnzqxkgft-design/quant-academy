**Examen INFO-101, problème P3 : appel de marge (exemple fictif).** Tu as acheté `quantite` actions d'une société imaginaire en empruntant une partie de la somme à ton courtier : ta dette envers lui vaut `emprunt`, en EUR. Au prix actuel `prix`, la position vaut `valeur = quantite * prix`, et tes **fonds propres**, la part de la position qui t'appartient vraiment, valent `valeur - emprunt`.

Le courtier exige que les fonds propres restent supérieurs ou égaux à `marge_min * valeur`, où `marge_min` est une fraction (par exemple `0.3` pour 30 %). Sinon, il lance un **appel de marge** : tu dois déposer la somme qui ramène les fonds propres exactement à `marge_min * valeur`.

Complète le fichier de départ :

1. Écris le corps de la fonction `depot_exige(quantite, prix, emprunt, marge_min)`. Elle renvoie, avec `return`, la somme à déposer en EUR, arrondie au centime avec `round(..., 2)` :
   - `0.0` si les fonds propres sont supérieurs ou égaux à `marge_min * valeur` (pas d'appel de marge) ;
   - sinon, la somme que la règle ci-dessus t'oblige à déposer. C'est à toi de traduire cette règle en calcul.
2. Remplace la valeur provisoire `0.0` de la ligne `depot = 0.0` par un appel de ta fonction avec les quatre variables du début du fichier.

Le fichier de départ s'exécute tel quel et affiche un dépôt de 0.00 EUR, la valeur provisoire. Une fois le lab terminé, les deux `print` de la fin, que tu ne modifies pas, affichent, avec les valeurs du fichier de départ :

```text
Fonds propres : 700.00 EUR
Dépôt exigé : 260.00 EUR
```

Si l'exécution s'arrête au dernier `print` avec le message `TypeError: unsupported format string passed to NoneType.__format__`, c'est que `depot` vaut `None` : ta fonction s'est terminée sans exécuter de `return`, et une fonction qui se termine ainsi renvoie `None`. Vérifie que chaque branche de ta fonction se termine par un `return`.

Avant de lancer les tests, vérifie ta fonction à la main sur au moins deux cas : un cas sans appel de marge et un cas avec appel. Pense aussi au cas limite où les fonds propres valent exactement `marge_min * valeur`. N'écris aucun résultat à la main : les tests appellent ta fonction avec d'autres valeurs. Le lab ne compte pour l'examen que si la vérification réussit avant la fin de l'épreuve.

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.X.L01`, puis `python -m academy lab check INFO-101.X.L01`.
