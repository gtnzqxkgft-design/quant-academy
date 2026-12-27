import csv

fichier_spy = "donnees/spy_2025.csv"


def lire_cours(chemin):
    valeurs = []
    with open(chemin, encoding="utf-8", newline="") as fichier:
        lecteur = csv.reader(fichier)
        next(lecteur)
        for ligne in lecteur:
            valeurs.append(float(ligne[1]))
    return valeurs


cours = lire_cours(fichier_spy)
nb_cours = len(cours)

variation = cours[-1] / cours[0] - 1
print(f"Nombre de cours : {nb_cours}")
print(f"Premier cours : {cours[0]:.2f}")
print(f"Dernier cours : {cours[-1]:.2f}")
print(f"Variation sur la période : {variation * 100:.2f} %")
