# Lab INFO-101.C2.L02 : corrigé.
# Exemple fictif : une ligne de relevé de compte-titres, exportée en texte.
ticker = "XYZ"
prix_texte = "118,40"
quantite_texte = "25"
seuil_texte = "2500"

prix = float(prix_texte.replace(",", "."))
quantite = int(quantite_texte)
seuil = int(seuil_texte)
valeur = prix * quantite
depasse_seuil = valeur > seuil
ligne = f"{ticker} : {quantite} x {prix:.2f} EUR = {valeur:.2f} EUR"

print(ligne)
print(f"Au-dessus du seuil : {depasse_seuil}")
