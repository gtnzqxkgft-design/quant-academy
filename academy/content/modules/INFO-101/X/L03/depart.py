# Examen INFO-101, lab INFO-101.X.L03 : aller-retour avec frais de courtage (exemple fictif).
# Complète le corps des deux fonctions (lignes "...") et remplace les valeurs provisoires 0.0
# des lignes frais_achat et net.
quantite = 150        # nombre d'actions achetées puis revendues
prix_achat = 12.0     # prix d'achat d'une action, en EUR
prix_vente = 12.8     # prix de vente d'une action, en EUR


def frais(montant):
    ...


def resultat_net(quantite, prix_achat, prix_vente):
    ...


frais_achat = 0.0   # valeur provisoire : remplace 0.0 par un appel de frais
net = 0.0           # valeur provisoire : remplace 0.0 par un appel de resultat_net

print(f"Frais à l'achat : {frais_achat:.2f} EUR")
print(f"Résultat net : {net:.2f} EUR")
