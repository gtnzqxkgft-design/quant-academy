# (actions, obligations, cible, bande, transfert attendu en EUR), valeurs calculées à la main
# Aucune de ces valeurs ne reprend les nombres du problème INFO-101.X.P3 (variante b), dont ce lab
# est une partie : ni ses totaux (100000 et 90000 avec une cible de 0.6), ni ses transferts.
DANS_LA_BANDE = [
    (49600.0, 30400.0, 0.6, 0.05, 0.0),     # total 80000, part 0.62, entre 0.55 et 0.65
    (44400.0, 35600.0, 0.6, 0.05, 0.0),     # total 80000, part 0.555
    (75000.0, 25000.0, 0.5, 0.25, 0.0),     # cas limite : part exactement 0.75 = 0.5 + 0.25
    (25000.0, 75000.0, 0.5, 0.25, 0.0),     # cas limite : part exactement 0.25 = 0.5 - 0.25
]
HORS_BANDE = [
    (64000.0, 16000.0, 0.6, 0.05, -16000.0),  # total 80000, part 0.8, cible 48000 : vendre 16000 d'actions
    (24000.0, 56000.0, 0.6, 0.05, 24000.0),   # total 80000, part 0.3, cible 48000 : acheter 24000 d'actions
    (40000.0, 10000.0, 0.5, 0.1, -15000.0),   # total 50000, cible 25000
    (9000.0, 1000.0, 0.7, 0.1, -2000.0),      # part 0.9, cible 7000
]


def _fonction(m):
    f = getattr(m, "transfert", None)
    assert callable(f), "La fonction transfert n'existe pas : définis-la avec def, sans changer son nom ni l'ordre de ses paramètres."
    return f


def _verifier(m, cas, conseil):
    f = _fonction(m)
    for actions, obligations, cible, bande, attendu in cas:
        obtenu = f(actions, obligations, cible, bande)
        description = f"transfert({actions}, {obligations}, {cible}, {bande})"
        assert obtenu is not None, f"{description} renvoie None : la fonction doit renvoyer le montant avec return, pas l'afficher."
        assert isinstance(obtenu, (int, float)) and not isinstance(obtenu, bool), f"{description} doit renvoyer un nombre."
        assert abs(obtenu - attendu) < 0.005, f"{description} renvoie {obtenu} au lieu de {attendu}. {conseil}"


def test_fichier_de_depart(m, sortie):
    assert isinstance(m.montant, (int, float)) and not isinstance(m.montant, bool), "montant doit recevoir la valeur renvoyée par transfert, un nombre."
    assert abs(m.montant - (-14800.0)) < 0.005, f"Avec les valeurs du fichier de départ, montant vaut {m.montant} : la ligne montant appelle-t-elle ta fonction, et ta fonction suit-elle la règle de rééquilibrage et le sens du transfert ?"
    assert "Transfert vers les actions : -14800.00 EUR" in sortie, "Le script doit afficher la ligne « Transfert vers les actions : ... EUR » du fichier de départ, sans la modifier."


def test_dans_la_bande(m):
    _verifier(m, DANS_LA_BANDE, "Quand la part des actions est entre cible - bande et cible + bande, bornes comprises, on ne transfère rien.")


def test_hors_bande(m):
    _verifier(m, HORS_BANDE, "Relis la règle de rééquilibrage : après le transfert, que doit valoir la part des actions, et la valeur totale du portefeuille change-t-elle ?")


def test_arrondi_au_centime(m):
    f = _fonction(m)
    obtenu = f(12345.67, 30000.0, 0.6, 0.05)   # total 42345.67, cible 25407.402
    assert obtenu is not None, "transfert(12345.67, 30000.0, 0.6, 0.05) renvoie None : la fonction doit renvoyer le montant avec return, pas l'afficher."
    assert isinstance(obtenu, (int, float)) and not isinstance(obtenu, bool), "transfert(12345.67, 30000.0, 0.6, 0.05) doit renvoyer un nombre."
    assert abs(obtenu - 13061.73) < 1e-9, f"transfert(12345.67, 30000.0, 0.6, 0.05) doit valoir 13061.73 : le montant est arrondi au centime avec round(..., 2) ; ta fonction renvoie {obtenu}."
