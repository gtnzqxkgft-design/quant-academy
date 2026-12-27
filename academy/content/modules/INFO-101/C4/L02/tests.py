import csv
import os
import tempfile

FICHIER_SPY = os.path.join("donnees", "spy_2025.csv")


def _code_sans_commentaires(source):
    return "\n".join(ligne.split("#")[0] for ligne in source.splitlines())


def _cours_du_fichier(chemin):
    with open(chemin, encoding="utf-8", newline="") as fichier:
        lignes = list(csv.reader(fichier))
    return [float(ligne[1]) for ligne in lignes[1:]]


def test_lire_cours_sur_un_autre_fichier(m):
    lire_cours = getattr(m, "lire_cours", None)
    assert callable(lire_cours), "La fonction lire_cours n'existe pas : définis-la avec def, sans changer son nom."
    with tempfile.TemporaryDirectory() as dossier:
        chemin = os.path.join(dossier, "essai.csv")
        with open(chemin, "w", encoding="utf-8", newline="") as fichier:
            fichier.write("date,prix\n2025-03-03,101.5\n2025-03-04,99.8\n2025-03-05,102.25\n")
        resultat = lire_cours(chemin)
    assert resultat is not None, "lire_cours renvoie None : elle doit renvoyer la liste avec return."
    assert isinstance(resultat, list), "lire_cours doit renvoyer une liste."
    assert len(resultat) == 3, f"Sur un fichier d'un en-tête et de 3 lignes de données, lire_cours doit renvoyer 3 nombres ; elle en renvoie {len(resultat)}. L'en-tête est-il sauté ?"
    assert all(isinstance(x, float) for x in resultat), "Chaque élément renvoyé par lire_cours doit être converti en float."
    assert resultat == [101.5, 99.8, 102.25], "lire_cours doit renvoyer les valeurs de la deuxième colonne, dans l'ordre du fichier, quel que soit le nom de la colonne."


def test_cours_de_spy(m):
    attendus = _cours_du_fichier(FICHIER_SPY)
    cours = getattr(m, "cours", None)
    assert isinstance(cours, list), "La variable cours doit contenir la liste renvoyée par lire_cours pour le fichier de SPY."
    assert len(cours) == len(attendus), f"cours contient {len(cours)} éléments alors que le fichier a {len(attendus)} lignes de données."
    assert cours == attendus, "cours doit contenir tous les cours du fichier, convertis en float, dans l'ordre du fichier."
    assert getattr(m, "nb_cours", None) == len(attendus), "nb_cours doit valoir le nombre de cours lus, calculé à partir de la liste cours."


def test_affichage(sortie):
    attendus = _cours_du_fichier(FICHIER_SPY)
    variation = attendus[-1] / attendus[0] - 1
    voulues = [
        f"Nombre de cours : {len(attendus)}",
        f"Premier cours : {attendus[0]:.2f}",
        f"Dernier cours : {attendus[-1]:.2f}",
        f"Variation sur la période : {variation * 100:.2f} %",
    ]
    lignes = [ligne.rstrip() for ligne in sortie.strip().splitlines()]
    assert len(lignes) == len(voulues), f"Le script doit afficher {len(voulues)} lignes ; il en affiche {len(lignes)}."
    for numero, (obtenue, voulue) in enumerate(zip(lignes, voulues), start=1):
        assert obtenue == voulue, f"Ligne {numero} de la sortie : attendu « {voulue} », obtenu « {obtenue} »."


def test_module_csv_et_encodage(source):
    code = _code_sans_commentaires(source)
    assert "import csv" in code, "Utilise le module csv de la bibliothèque standard."
    assert "csv.reader" in code, "Lis les lignes du fichier avec le lecteur du module csv."
    assert "utf-8" in code.lower(), "Ouvre le fichier en précisant son encodage UTF-8."
    assert "with " in code, "Ouvre le fichier dans un bloc with, pour qu'il soit fermé automatiquement."
    assert "pandas" not in code, "Ce lab se fait avec le module csv, sans pandas."


def test_pas_de_valeur_recopiee(source):
    code = _code_sans_commentaires(source)
    for valeur in ("577.7", "680.06", "251", "17.72"):
        assert valeur not in code, "Un résultat est écrit à la main dans le code : calcule-le à partir de la liste cours."
