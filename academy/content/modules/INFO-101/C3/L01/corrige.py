# Lab INFO-101.C3.L01 : corrigé (exemple fictif).
# Erreurs corrigées : deux-points manquant après le if ; = au lieu de == ;
# bloc du else non indenté ; ordre des conditions (la plus exigeante d'abord).

prix_veille = 52.40
prix_jour = 50.95
seuil = 0.02

rendement = prix_jour / prix_veille - 1

if rendement > seuil:
    categorie = "forte hausse"
elif rendement > 0:
    categorie = "hausse"
elif rendement == 0:
    categorie = "stable"
elif rendement >= -seuil:
    categorie = "baisse"
else:
    categorie = "forte baisse"

alerte = rendement > seuil or rendement < -seuil

print(f"Rendement : {rendement * 100:.2f} % ({categorie})")
if alerte:
    print("Alerte : séance extrême")
