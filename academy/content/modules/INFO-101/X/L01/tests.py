# (quantite, prix, emprunt, marge_min, dépôt attendu en EUR), valeurs calculées à la main
# Aucune de ces valeurs ne reprend les nombres du problème INFO-101.X.P3 (variante a), dont ce lab
# est une partie : ni les couples (valeur, emprunt), ni les dépôts, ni les prix seuils.
SANS_APPEL = [
    (100, 50.0, 2800.0, 0.25, 0.0),     # valeur 5000, fonds propres 2200, minimum 1250
    (60, 50.0, 2250.0, 0.25, 0.0),      # cas limite : valeur 3000, fonds propres 750, minimum exactement 750
    (40, 30.0, 600.0, 0.5, 0.0),        # cas limite : valeur 1200, fonds propres 600, minimum exactement 600
    (80, 25.0, 0.0, 0.3, 0.0),          # aucun emprunt
]
AVEC_APPEL = [
    (250, 16.0, 3450.0, 0.25, 450.0),   # valeur 4000, fonds propres 550, minimum 1000
    (70, 50.0, 2800.0, 0.25, 175.0),    # valeur 3500, fonds propres 700, minimum 875
    (40, 55.0, 1750.0, 0.3, 210.0),     # valeur 2200, fonds propres 450, minimum 660
    (80, 25.0, 2500.0, 0.25, 1000.0),   # valeur 2000, fonds propres négatifs : -500, minimum 500
]
# Dans chaque cas avec appel, le dépôt diffère des fonds propres et du minimum : renvoyer l'un des
# deux à la place du dépôt fait échouer le test.


def _fonction(m):
    f = getattr(m, "depot_exige", None)
    assert callable(f), "La fonction depot_exige n'existe pas : définis-la avec def, sans changer son nom ni l'ordre de ses paramètres."
    return f


def _verifier(m, cas, conseil):
    f = _fonction(m)
    for quantite, prix, emprunt, marge_min, attendu in cas:
        obtenu = f(quantite, prix, emprunt, marge_min)
        description = f"depot_exige({quantite}, {prix}, {emprunt}, {marge_min})"
        assert obtenu is not None, f"{description} renvoie None : la fonction doit renvoyer le dépôt avec return, pas l'afficher."
        assert isinstance(obtenu, (int, float)) and not isinstance(obtenu, bool), f"{description} doit renvoyer un nombre."
        assert abs(obtenu - attendu) < 0.005, f"{description} renvoie {obtenu} au lieu de {attendu}. {conseil}"


def test_fichier_de_depart(m, sortie):
    assert isinstance(m.depot, (int, float)) and not isinstance(m.depot, bool), "depot doit recevoir la valeur renvoyée par depot_exige, un nombre."
    assert abs(m.depot - 260.0) < 0.005, f"Avec les valeurs du fichier de départ, depot vaut {m.depot} : la ligne depot appelle-t-elle ta fonction, et ta fonction suit-elle la règle de l'appel de marge ?"
    assert "Dépôt exigé : 260.00 EUR" in sortie, "Le script doit afficher la ligne « Dépôt exigé : ... EUR » du fichier de départ, sans la modifier."


def test_sans_appel_de_marge(m):
    _verifier(m, SANS_APPEL, "Si les fonds propres atteignent au moins marge_min * valeur, y compris à égalité, il n'y a rien à déposer.")


def test_avec_appel_de_marge(m):
    _verifier(m, AVEC_APPEL, "Relis la règle de l'appel de marge : une fois le dépôt fait, combien doivent valoir les fonds propres ?")


def test_arrondi_au_centime(m):
    f = _fonction(m)
    obtenu = f(7, 41.27, 250.0, 0.25)   # valeur 288.89, fonds propres 38.89, minimum 72.2225
    assert obtenu is not None, "depot_exige(7, 41.27, 250.0, 0.25) renvoie None : la fonction doit renvoyer le dépôt avec return, pas l'afficher."
    assert isinstance(obtenu, (int, float)) and not isinstance(obtenu, bool), "depot_exige(7, 41.27, 250.0, 0.25) doit renvoyer un nombre."
    assert abs(obtenu - 33.33) < 1e-9, f"depot_exige(7, 41.27, 250.0, 0.25) doit valoir 33.33 : le dépôt est arrondi au centime avec round(..., 2) ; ta fonction renvoie {obtenu}."
