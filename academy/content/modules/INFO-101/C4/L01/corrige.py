# Cours de clôture hebdomadaires d'une action, en EUR (exemple fictif).
prix = [50.0, 51.5, 49.44, 50.43, 52.45]


def rendement_simple(p0, p1):
    return p1 / p0 - 1


def rendements(liste_prix):
    resultats = []
    for i in range(1, len(liste_prix)):
        resultats.append(rendement_simple(liste_prix[i - 1], liste_prix[i]))
    return resultats


def nb_hausses(liste_rendements):
    compteur = 0
    for r in liste_rendements:
        if r > 0:
            compteur = compteur + 1
    return compteur


rdts = rendements(prix)

for i in range(len(rdts)):
    print(f"Semaine {i + 1} : {rdts[i] * 100:.2f} %")
print(f"Semaines en hausse : {nb_hausses(rdts)} sur {len(rdts)}")
