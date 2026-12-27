def test_trois_lignes(sortie):
    lignes = [ligne.rstrip() for ligne in sortie.strip().splitlines()]
    assert len(lignes) == 3, f"Le script doit afficher exactement trois lignes ; il en affiche {len(lignes)}."


def test_premiere_ligne(sortie):
    lignes = [ligne.rstrip() for ligne in sortie.strip().splitlines()]
    attendu = "Quant Academy : premier script"
    assert len(lignes) >= 1 and lignes[0] == attendu, f"La première ligne affichée doit être exactement : {attendu}"


def test_ligne_portefeuille(m, sortie, source):
    lignes = [ligne.rstrip() for ligne in sortie.strip().splitlines()]
    attendu = f"Portefeuille fictif : {m.nombre_actions} actions à {m.prix} EUR"
    assert len(lignes) >= 2 and lignes[1] == attendu, f"La deuxième ligne affichée doit être exactement : {attendu}"
    assert "10 actions" not in source and "à 25 EUR" not in source, "La deuxième ligne doit utiliser nombre_actions et prix dans une f-string, sans recopier leurs valeurs."


def test_valeur_calculee(m, sortie, source):
    lignes = [ligne.rstrip() for ligne in sortie.strip().splitlines()]
    attendu = f"Valeur : {m.nombre_actions * m.prix} EUR"
    assert len(lignes) >= 3 and lignes[2] == attendu, f"La troisième ligne affichée doit être exactement : {attendu}"
    assert "250" not in source, "La valeur doit être calculée par le script à partir de nombre_actions et de prix, pas recopiée."


def test_donnees_inchangees(m):
    assert m.nombre_actions == 10 and m.prix == 25, "Les valeurs de départ de nombre_actions et de prix ont été modifiées : garde 10 et 25."
