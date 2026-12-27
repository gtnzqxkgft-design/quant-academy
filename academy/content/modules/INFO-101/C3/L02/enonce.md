**Décider l'exécution d'un ordre à cours limité.** Un ordre à cours limité fixe un prix limite : à l'achat, c'est le prix **maximal** que tu acceptes de payer par titre ; à la vente, le prix **minimal** que tu acceptes de recevoir (chapitre FIN-101.C2). Le fichier de départ décrit un ordre sur une action imaginaire XYZ (exemple fictif) avec six variables : `sens` (`"achat"` ou `"vente"`), `quantite`, `prix_limite`, `prix_marche`, `liquidites` et `titres_detenus`.

Le fichier de départ s'exécute tel quel : ses deux lignes provisoires, marquées « à remplacer », donnent à `decision` et à `montant` des valeurs qui ne suivent aucune règle. Remplace-les par une instruction `if ... elif ... else` (avec des conditions imbriquées si tu le souhaites) qui donne une valeur à `decision` et à `montant` dans **chaque** cas. Le coût de l'ordre est `quantite * prix_marche`.

Règle, à appliquer dans cet ordre :

1. Si `quantite` n'est pas strictement positive, ou si `sens` ne vaut ni `"achat"` ni `"vente"`, alors `decision` vaut `"ordre invalide"`.
2. Pour un achat :
   - si `prix_marche` est strictement supérieur à `prix_limite`, `decision` vaut `"non exécuté : prix au-dessus de la limite"` ;
   - sinon, si le coût est strictement supérieur à `liquidites`, `decision` vaut `"non exécuté : liquidités insuffisantes"` ;
   - sinon, `decision` vaut `"exécuté"`.
3. Pour une vente :
   - si `prix_marche` est strictement inférieur à `prix_limite`, `decision` vaut `"non exécuté : prix en dessous de la limite"` ;
   - sinon, si `quantite` est strictement supérieure à `titres_detenus`, `decision` vaut `"non exécuté : titres insuffisants"` ;
   - sinon, `decision` vaut `"exécuté"`.
4. `montant` vaut le coût de l'ordre (un `float`) si l'ordre est exécuté, et `0.0` sinon.

Les deux dernières lignes du fichier, que tu ne modifies pas, affichent `decision` et `montant`. Avec les valeurs du fichier de départ, la sortie attendue est :

```text
Décision : exécuté
Montant : 1437.00 EUR
```

Avant de lancer les tests, prévois puis vérifie toi-même la décision pour au moins un ordre de chaque branche : modifie les valeurs du début, relance, compare, puis remets les valeurs de départ. Pense aux frontières : un prix égal à la limite, un coût égal aux liquidités.

Contraintes : garde les six affectations du début sur leurs lignes, sans les décaler, et ne modifie pas les deux `print` de la fin ; écris les textes de `decision` exactement comme ci-dessus (accents, espaces, deux-points) ; n'écris aucun résultat à la main, car les tests relancent ton script avec une quinzaine d'autres ordres.

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C3.L02`, puis `python -m academy lab check INFO-101.C3.L02`.
