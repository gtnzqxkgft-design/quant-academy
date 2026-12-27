# Lab INFO-101.C2.L01 : corrigé.
# Exemple fictif : prix en euros, frais ignorés.
nb_actions = 30
prix_achat = 48.50
prix_vente = 52.38

plus_value = (prix_vente - prix_achat) * nb_actions
rendement = (prix_vente - prix_achat) / prix_achat
message = f"Rendement : {rendement * 100:.2f} %"
message_gain = f"Plus-value : {plus_value:.2f} EUR"

print(message)
print(message_gain)
