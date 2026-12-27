# Lab INFO-101.C3.L02 : corrigé (exemple fictif).
# Un ordre à cours limité sur une action imaginaire XYZ.
sens = "achat"          # "achat" ou "vente"
quantite = 30           # nombre de titres de l'ordre
prix_limite = 48.50     # en EUR : prix maximal à l'achat, prix minimal à la vente
prix_marche = 47.90     # en EUR : prix auquel l'ordre s'exécuterait maintenant
liquidites = 1500.00    # en EUR, disponibles sur le compte
titres_detenus = 0      # titres XYZ déjà détenus

cout = quantite * prix_marche

if quantite <= 0 or (sens != "achat" and sens != "vente"):
    decision = "ordre invalide"
elif sens == "achat":
    if prix_marche > prix_limite:
        decision = "non exécuté : prix au-dessus de la limite"
    elif cout > liquidites:
        decision = "non exécuté : liquidités insuffisantes"
    else:
        decision = "exécuté"
else:
    if prix_marche < prix_limite:
        decision = "non exécuté : prix en dessous de la limite"
    elif quantite > titres_detenus:
        decision = "non exécuté : titres insuffisants"
    else:
        decision = "exécuté"

if decision == "exécuté":
    montant = cout
else:
    montant = 0.0

print(f"Décision : {decision}")
print(f"Montant : {montant:.2f} EUR")
