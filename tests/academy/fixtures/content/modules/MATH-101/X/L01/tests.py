def test_rendement(m):
    attendu = m.prix_vente / m.prix_achat - 1
    assert isinstance(m.rendement, float), "rendement doit être un nombre décimal (float)."
    assert abs(m.rendement - attendu) < 1e-12, "Un rendement simple compare la valeur finale à la valeur initiale."


def test_affichage(sortie):
    assert sortie.strip(), "Le script doit afficher le rendement avec print()."
