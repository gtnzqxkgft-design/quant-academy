**Examen INFO-101, problème P3 : aller-retour avec frais de courtage (exemple fictif).** Un courtier imaginaire facture, pour chaque ordre (achat ou vente), des **frais** égaux à 0,2 % du montant de l'ordre, avec un **minimum de 2 EUR** par ordre. Le montant d'un ordre vaut `quantite * prix`.

Un **aller-retour** consiste à acheter `quantite` actions au prix `prix_achat`, puis à les revendre au prix `prix_vente`. Son **résultat net** vaut le gain brut `quantite * (prix_vente - prix_achat)`, moins les frais de l'achat, moins les frais de la vente.

Complète le fichier de départ :

1. Écris le corps de la fonction `frais(montant)`. Elle renvoie, avec `return`, les frais d'un ordre de montant `montant` en EUR : 0,2 % du montant, ou 2 EUR si ce pourcentage donne moins de 2 EUR. Arrondis le résultat au centime avec `round(..., 2)`.
2. Écris le corps de la fonction `resultat_net(quantite, prix_achat, prix_vente)`. Elle renvoie le résultat net de l'aller-retour, arrondi au centime. Elle **appelle** `frais` pour les deux ordres au lieu de recopier la règle.
3. Remplace les valeurs provisoires `0.0` des lignes `frais_achat = 0.0` et `net = 0.0` par des appels de tes fonctions avec les variables du début du fichier.

Le fichier de départ s'exécute tel quel et affiche 0.00 EUR sur ces deux lignes, les valeurs provisoires. Une fois le lab terminé, les deux `print` de la fin, que tu ne modifies pas, affichent, avec les valeurs du fichier de départ :

```text
Frais à l'achat : 3.60 EUR
Résultat net : 112.56 EUR
```

Si un message d'erreur cite `NoneType`, par exemple `TypeError: unsupported format string passed to NoneType.__format__` sur l'un des `print` de la fin, l'une de tes fonctions s'est terminée sans exécuter de `return`, et une fonction qui se termine ainsi renvoie `None`. Vérifie que chaque branche de tes fonctions se termine par un `return`.

Avant de lancer les tests, vérifie `frais` à la main sur un petit ordre (où le minimum s'applique) et sur un gros ordre. N'écris aucun résultat à la main : les tests appellent tes fonctions avec d'autres valeurs. Le lab ne compte pour l'examen que si la vérification réussit avant la fin de l'épreuve.

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.X.L03`, puis `python -m academy lab check INFO-101.X.L03`.
