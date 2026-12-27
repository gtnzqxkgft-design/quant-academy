# Lab INFO-101.C3.L02 : remplace les deux lignes provisoires marquées "à remplacer" (exemple fictif).
# Un ordre à cours limité sur une action imaginaire XYZ.
sens = "achat"          # "achat" ou "vente"
quantite = 30           # nombre de titres de l'ordre
prix_limite = 48.50     # en EUR : prix maximal à l'achat, prix minimal à la vente
prix_marche = 47.90     # en EUR : prix auquel l'ordre s'exécuterait maintenant
liquidites = 1500.00    # en EUR, disponibles sur le compte
titres_detenus = 0      # titres XYZ déjà détenus

decision = "à compléter"   # ligne provisoire, à remplacer
montant = 0.0              # ligne provisoire, à remplacer

print(f"Décision : {decision}")
print(f"Montant : {montant:.2f} EUR")
