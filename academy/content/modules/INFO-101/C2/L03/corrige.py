# Lab INFO-101.C2.L03 : corrigé.
# Exemple fictif : tous les montants sont en centimes (des int).
budget_centimes = 500000
prix_centimes = 11840
frais_centimes = 199

disponible = budget_centimes - frais_centimes
nb_actions = disponible // prix_centimes
reste_centimes = disponible % prix_centimes
reste_euros = reste_centimes / 100
verifie = nb_actions * prix_centimes + frais_centimes + reste_centimes == budget_centimes
message = f"{nb_actions} actions achetées, reste {reste_euros:.2f} EUR"

print(message)
print(f"Contrôle : {verifie}")
