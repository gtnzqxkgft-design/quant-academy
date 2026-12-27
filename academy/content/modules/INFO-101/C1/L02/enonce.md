Le script de départ suit une ligne de portefeuille (exemple fictif) : 40 actions achetées 25 EUR, qui valent aujourd'hui 30 EUR. Il contient **trois erreurs**. Ton travail : le faire fonctionner en lisant les messages de Python, sans réécrire le script.

Quand il est corrigé, le script affiche exactement ces quatre lignes, dans cet ordre :

```text
Suivi d'une ligne de portefeuille (exemple fictif)
Valeur d'achat : 1000 EUR
Valeur actuelle : 1200 EUR
Plus-value : 200 EUR
```

Méthode imposée :

1. Exécute le fichier sans le modifier : `python travail/INFO-101.C1.L02.py`.
2. Lis la dernière ligne du message (type et explication), puis la ligne indiquée.
3. Corrige **une seule** erreur, enregistre, relance, et recommence à l'étape 2 jusqu'à obtenir les quatre lignes.
4. Note pour toi, à chaque lancement, le type d'erreur et le numéro de ligne affichés : c'est ce que les exercices et l'examen te demanderont de prévoir sans ordinateur.

Contraintes : ne modifie ni les nombres, ni les textes entre guillemets, ni les noms `nombre_actions`, `prix_achat`, `prix_actuel`, `valeur_achat` et `valeur_actuelle` ; les valeurs affichées doivent rester calculées par le script.

Commandes, à taper depuis le dossier racine du dépôt : `python -m academy lab start INFO-101.C1.L02`, puis `python -m academy lab check INFO-101.C1.L02`.
