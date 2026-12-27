# Valeurs attendues calculées à la main (exemple fictif : 0,2 % par ordre, minimum 2 EUR).
FRAIS = [
    (1800.0, 3.6),      # 0.002 * 1800 = 3.6
    (12345.0, 24.69),   # 0.002 * 12345 = 24.69
    (500.0, 2.0),       # 0.002 * 500 = 1.0, sous le minimum
    (999.0, 2.0),       # 0.002 * 999 = 1.998, sous le minimum
    (1000.0, 2.0),      # cas limite : 0.002 * 1000 = 2.0 exactement
]
# (quantite, prix_achat, prix_vente, résultat net attendu en EUR)
ALLERS_RETOURS = [
    (300, 25.5, 26.1, 149.04),   # brut 180, frais 15.30 + 15.66
    (40, 20.0, 21.0, 36.0),      # brut 40, minimum de 2 EUR sur chaque ordre
    (10, 50.0, 49.0, -14.0),     # perte brute 10, plus 2 + 2 de frais
]


def _fonction(m, nom):
    f = getattr(m, nom, None)
    assert callable(f), f"La fonction {nom} n'existe pas : définis-la avec def, sans changer son nom ni l'ordre de ses paramètres."
    return f


def test_fichier_de_depart(m, sortie):
    assert isinstance(m.frais_achat, (int, float)) and not isinstance(m.frais_achat, bool), "frais_achat doit recevoir la valeur renvoyée par frais, un nombre."
    assert isinstance(m.net, (int, float)) and not isinstance(m.net, bool), "net doit recevoir la valeur renvoyée par resultat_net, un nombre."
    assert abs(m.frais_achat - 3.6) < 0.005, f"Avec les valeurs du fichier de départ, frais_achat vaut {m.frais_achat} : la ligne frais_achat appelle-t-elle frais, et quel est le montant de l'ordre d'achat ?"
    assert abs(m.net - 112.56) < 0.005, f"Avec les valeurs du fichier de départ, net vaut {m.net} : la ligne net appelle-t-elle resultat_net, et as-tu retiré les frais des deux ordres ?"
    assert "Résultat net : 112.56 EUR" in sortie, "Le script doit afficher la ligne « Résultat net : ... EUR » du fichier de départ, sans la modifier."


def test_frais(m):
    f = _fonction(m, "frais")
    for montant, attendu in FRAIS:
        obtenu = f(montant)
        assert obtenu is not None, f"frais({montant}) renvoie None : la fonction doit renvoyer les frais avec return, pas les afficher."
        assert isinstance(obtenu, (int, float)) and not isinstance(obtenu, bool), f"frais({montant}) doit renvoyer un nombre."
        assert abs(obtenu - attendu) < 0.005, f"frais({montant}) renvoie {obtenu} au lieu de {attendu}. Les frais valent 0,2 % du montant, mais jamais moins de 2 EUR."


def test_frais_arrondis_au_centime(m):
    f = _fonction(m, "frais")
    obtenu = f(1234.56)   # 0.002 * 1234.56 = 2.46912
    assert obtenu is not None, "frais(1234.56) renvoie None : la fonction doit renvoyer les frais avec return, pas les afficher."
    assert isinstance(obtenu, (int, float)) and not isinstance(obtenu, bool), "frais(1234.56) doit renvoyer un nombre."
    assert abs(obtenu - 2.47) < 1e-9, f"frais(1234.56) doit valoir 2.47 : les frais sont arrondis au centime avec round(..., 2) ; ta fonction renvoie {obtenu}."


def test_resultat_net_appelle_frais(m):
    f = _fonction(m, "resultat_net")
    assert "frais" in f.__code__.co_names, "resultat_net doit appeler ta fonction frais pour chacun des deux ordres, au lieu de recopier la règle des frais."


def test_resultat_net(m):
    f = _fonction(m, "resultat_net")
    for quantite, achat, vente, attendu in ALLERS_RETOURS:
        obtenu = f(quantite, achat, vente)
        description = f"resultat_net({quantite}, {achat}, {vente})"
        assert obtenu is not None, f"{description} renvoie None : la fonction doit renvoyer le résultat avec return."
        assert isinstance(obtenu, (int, float)) and not isinstance(obtenu, bool), f"{description} doit renvoyer un nombre."
        assert abs(obtenu - attendu) < 0.005, f"{description} renvoie {obtenu} au lieu de {attendu}. Quels sont les montants des deux ordres, et quels frais s'appliquent à chacun ?"
