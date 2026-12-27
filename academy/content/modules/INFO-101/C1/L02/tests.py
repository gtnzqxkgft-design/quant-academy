def test_donnees_inchangees(m):
    assert m.nombre_actions == 40, "Le nombre d'actions a été modifié : garde 40."
    assert m.prix_achat == 25 and m.prix_actuel == 30, "Les prix ont été modifiés : garde 25 pour l'achat et 30 pour le prix actuel."


def test_valeurs_calculees(m):
    assert m.valeur_achat == m.nombre_actions * m.prix_achat, "valeur_achat doit être le nombre d'actions multiplié par le prix d'achat."
    assert m.valeur_actuelle == m.nombre_actions * m.prix_actuel, "valeur_actuelle doit être le nombre d'actions multiplié par le prix actuel."


def test_sortie_complete(sortie):
    attendu = [
        "Suivi d'une ligne de portefeuille (exemple fictif)",
        "Valeur d'achat : 1000 EUR",
        "Valeur actuelle : 1200 EUR",
        "Plus-value : 200 EUR",
    ]
    lignes = [ligne.rstrip() for ligne in sortie.strip().splitlines()]
    assert len(lignes) == 4, f"Le script doit afficher exactement quatre lignes ; il en affiche {len(lignes)}."
    for numero, (obtenue, voulue) in enumerate(zip(lignes, attendu), start=1):
        assert obtenue == voulue, f"Ligne {numero} de la sortie : attendu « {voulue} », obtenu « {obtenue} »."


def test_valeurs_non_recopiees(source):
    assert "1000" not in source and "1200" not in source and ": 200" not in source, "Les valeurs affichées doivent être calculées par le script, pas recopiées dans les textes."
