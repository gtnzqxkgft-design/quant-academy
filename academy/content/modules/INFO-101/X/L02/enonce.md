**Examen INFO-101, problème P3 : rééquilibrage d'un portefeuille (exemple fictif).** Un portefeuille contient des actions pour une valeur `actions` et des obligations pour une valeur `obligations`, en EUR. La **part des actions** vaut `actions / (actions + obligations)`, une fraction entre 0 et 1.

La règle de gestion fixe une part **cible** `cible` (par exemple `0.5` pour 50 %) et une **bande de tolérance** `bande` (par exemple `0.1`). Tant que la part des actions reste dans l'intervalle allant de `cible - bande` à `cible + bande`, bornes comprises, on ne fait rien. Sinon, on **rééquilibre** : on transfère de l'argent entre les deux poches pour que la part des actions revienne exactement à `cible`, sans changer la valeur totale du portefeuille.

Complète le fichier de départ :

1. Écris le corps de la fonction `transfert(actions, obligations, cible, bande)`. Elle renvoie, avec `return`, le montant à transférer **vers les actions**, en EUR, arrondi au centime avec `round(..., 2)` :
   - `0.0` si la part des actions est dans la bande (bornes comprises) ;
   - sinon, le montant qu'il faut transférer vers les actions pour appliquer la règle ci-dessus. C'est à toi de traduire cette règle en calcul. Ce montant est positif quand il faut acheter des actions (en vendant des obligations) et négatif quand il faut vendre des actions.
2. Remplace la valeur provisoire `0.0` de la ligne `montant = 0.0` par un appel de ta fonction avec les quatre variables du début du fichier.

On suppose toujours `actions + obligations > 0`. Le fichier de départ s'exécute tel quel et affiche un transfert de 0.00 EUR, la valeur provisoire. Une fois le lab terminé, les deux `print` de la fin, que tu ne modifies pas, affichent, avec les valeurs du fichier de départ :

```text
Part des actions : 70.0 %
Transfert vers les actions : -14800.00 EUR
```

Si l'exécution s'arrête au dernier `print` avec le message `TypeError: unsupported format string passed to NoneType.__format__`, c'est que `montant` vaut `None` : ta fonction s'est terminée sans exécuter de `return`, et une fonction qui se termine ainsi renvoie `None`. Vérifie que chaque branche de ta fonction se termine par un `return`.

Avant de lancer les tests, vérifie ta fonction à la main sur au moins trois cas : une part dans la bande, une part au-dessus, une part en dessous. N'écris aucun résultat à la main : les tests appellent ta fonction avec d'autres valeurs. Le lab ne compte pour l'examen que si la vérification réussit avant la fin de l'épreuve.

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.X.L02`, puis `python -m academy lab check INFO-101.X.L02`.
