# Examen INFO-101, lab INFO-101.X.L01 : corrigé (exemple fictif).
quantite = 80         # nombre d'actions détenues
prix = 40.0           # prix actuel d'une action, en EUR
emprunt = 2500.0      # dette envers le courtier, en EUR
marge_min = 0.3       # fonds propres minimaux, en fraction de la valeur de la position


def depot_exige(quantite, prix, emprunt, marge_min):
    valeur = quantite * prix
    fonds_propres = valeur - emprunt
    minimum = marge_min * valeur
    if fonds_propres >= minimum:
        return 0.0
    return round(minimum - fonds_propres, 2)


depot = depot_exige(quantite, prix, emprunt, marge_min)

print(f"Fonds propres : {quantite * prix - emprunt:.2f} EUR")
print(f"Dépôt exigé : {depot:.2f} EUR")
