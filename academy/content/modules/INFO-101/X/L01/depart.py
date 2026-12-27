# Examen INFO-101, lab INFO-101.X.L01 : appel de marge (exemple fictif).
# Complète le corps de la fonction (ligne "...") et remplace la valeur provisoire 0.0 de la ligne depot.
quantite = 80         # nombre d'actions détenues
prix = 40.0           # prix actuel d'une action, en EUR
emprunt = 2500.0      # dette envers le courtier, en EUR
marge_min = 0.3       # fonds propres minimaux, en fraction de la valeur de la position


def depot_exige(quantite, prix, emprunt, marge_min):
    ...


depot = 0.0   # valeur provisoire : remplace 0.0 par un appel de ta fonction

print(f"Fonds propres : {quantite * prix - emprunt:.2f} EUR")
print(f"Dépôt exigé : {depot:.2f} EUR")
