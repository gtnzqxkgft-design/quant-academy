**Réparer un script d'alerte de prix.** Le script de départ classe la séance d'une action imaginaire (exemple fictif) à partir de son prix de la veille et de son prix du jour, puis affiche une alerte si la variation est forte. Il contient **quatre erreurs** : trois empêchent son exécution et Python les signale une par une ; la quatrième ne produit aucun message.

Le rendement de la séance est `rendement = prix_jour / prix_veille - 1`, écrit en nombre décimal (`0.02` signifie 2 %). La règle de classement, avec `seuil = 0.02`, est la suivante :

| Catégorie | Condition sur le rendement |
|---|---|
| `forte hausse` | strictement supérieur à `seuil` |
| `hausse` | strictement positif, et inférieur ou égal à `seuil` |
| `stable` | exactement nul (prix identiques) |
| `baisse` | strictement négatif, et supérieur ou égal à `-seuil` |
| `forte baisse` | strictement inférieur à `-seuil` |

La variable `alerte` vaut `True` pour une forte hausse ou une forte baisse, et `False` sinon ; dans le premier cas seulement, le script affiche la ligne `Alerte : séance extrême`.

Méthode imposée :

1. Exécute le fichier sans le modifier : `python travail/INFO-101.C3.L01.py`.
2. Lis la dernière ligne du message (type et explication), puis le numéro de ligne indiqué. Attention : pour un bloc manquant, Python signale la ligne qui suit l'en-tête.
3. Corrige **une seule** erreur, enregistre, relance, et recommence à l'étape 2.
4. Quand le script s'exécute sans message, il n'est pas forcément juste. Remplace `prix_jour` par une valeur de chaque catégorie (par exemple 54.00, 52.90, 52.40, 51.80, 50.95), prévois la catégorie avec le tableau, relance et compare. Une catégorie ne s'affiche jamais : trouve pourquoi. Remets ensuite `prix_jour = 50.95`.

Contraintes : garde les trois affectations du début (`prix_veille`, `prix_jour`, `seuil`) sur leurs lignes, sans les décaler ; ne modifie ni les noms de variables ni les textes entre guillemets ; tes conditions doivent utiliser `seuil` et non le nombre 0.02, car les tests relancent ton script avec d'autres prix et un autre seuil.

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C3.L01`, puis `python -m academy lab check INFO-101.C3.L01`.
