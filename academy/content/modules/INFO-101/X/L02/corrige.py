# Examen INFO-101, lab INFO-101.X.L02 : corrigé (exemple fictif).
actions = 51800.0       # valeur de la poche actions, en EUR
obligations = 22200.0   # valeur de la poche obligations, en EUR
cible = 0.5             # part cible des actions (fraction)
bande = 0.1             # bande de tolérance autour de la cible (fraction)


def transfert(actions, obligations, cible, bande):
    total = actions + obligations
    part = actions / total
    if cible - bande <= part <= cible + bande:
        return 0.0
    return round(cible * total - actions, 2)


montant = transfert(actions, obligations, cible, bande)

print(f"Part des actions : {actions / (actions + obligations) * 100:.1f} %")
print(f"Transfert vers les actions : {montant:.2f} EUR")
