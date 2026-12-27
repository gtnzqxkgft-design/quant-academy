# Examen INFO-101, lab INFO-101.X.L03 : corrigé (exemple fictif).
quantite = 150        # nombre d'actions achetées puis revendues
prix_achat = 12.0     # prix d'achat d'une action, en EUR
prix_vente = 12.8     # prix de vente d'une action, en EUR


def frais(montant):
    proportionnels = 0.002 * montant
    if proportionnels < 2.0:
        return 2.0
    return round(proportionnels, 2)


def resultat_net(quantite, prix_achat, prix_vente):
    brut = quantite * (prix_vente - prix_achat)
    total_frais = frais(quantite * prix_achat) + frais(quantite * prix_vente)
    return round(brut - total_frais, 2)


frais_achat = frais(quantite * prix_achat)
net = resultat_net(quantite, prix_achat, prix_vente)

print(f"Frais à l'achat : {frais_achat:.2f} EUR")
print(f"Résultat net : {net:.2f} EUR")
