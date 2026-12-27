# Examen INFO-101, lab INFO-101.X.L02 : rééquilibrage d'un portefeuille (exemple fictif).
# Complète le corps de la fonction (ligne "...") et remplace la valeur provisoire 0.0 de la ligne montant.
actions = 51800.0       # valeur de la poche actions, en EUR
obligations = 22200.0   # valeur de la poche obligations, en EUR
cible = 0.5             # part cible des actions (fraction)
bande = 0.1             # bande de tolérance autour de la cible (fraction)


def transfert(actions, obligations, cible, bande):
    ...


montant = 0.0   # valeur provisoire : remplace 0.0 par un appel de ta fonction

print(f"Part des actions : {actions / (actions + obligations) * 100:.1f} %")
print(f"Transfert vers les actions : {montant:.2f} EUR")
