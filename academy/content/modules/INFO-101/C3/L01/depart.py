# Lab INFO-101.C3.L01 : ce script contient quatre erreurs (exemple fictif).
# Trois empêchent son exécution ; la quatrième ne produit aucun message.
# Exécute-le, lis le message, corrige UNE erreur, enregistre, relance.
# Ne modifie ni les noms de variables ni les textes entre guillemets.

prix_veille = 52.40
prix_jour = 50.95
seuil = 0.02

rendement = prix_jour / prix_veille - 1

if rendement > 0
    categorie = "hausse"
elif rendement > seuil:
    categorie = "forte hausse"
elif rendement = 0:
    categorie = "stable"
elif rendement >= -seuil:
    categorie = "baisse"
else:
categorie = "forte baisse"

alerte = rendement > seuil or rendement < -seuil

print(f"Rendement : {rendement * 100:.2f} % ({categorie})")
if alerte:
    print("Alerte : séance extrême")
