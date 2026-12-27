PRIX_DEPART = [50.0, 51.5, 49.44, 50.43, 52.45]


def _fonction(m, nom):
    f = getattr(m, nom, None)
    assert callable(f), f"La fonction {nom} n'existe pas : définis-la avec def, sans changer son nom."
    return f


def _code_sans_commentaires(source):
    return "\n".join(ligne.split("#")[0] for ligne in source.splitlines())


def _proches(liste_a, liste_b):
    return len(liste_a) == len(liste_b) and all(abs(a - b) < 1e-12 for a, b in zip(liste_a, liste_b))


def test_rendement_simple(m):
    rendement_simple = _fonction(m, "rendement_simple")
    r = rendement_simple(100.0, 105.0)
    assert r is not None, "rendement_simple renvoie None : elle doit renvoyer le résultat avec return, pas l'afficher."
    assert isinstance(r, float), "rendement_simple doit renvoyer un nombre décimal (float)."
    assert abs(r - 0.05) < 1e-12, "rendement_simple(100.0, 105.0) doit valoir 0.05 : le rendement compare le prix final au prix initial."
    assert abs(rendement_simple(80.0, 60.0) + 0.25) < 1e-12, "rendement_simple(80.0, 60.0) doit valoir -0.25 : par quel prix divise-t-on ?"


def test_rendements_sur_d_autres_listes(m):
    rendements = _fonction(m, "rendements")
    essai = [10.0, 12.0, 9.0]
    resultat = rendements(essai)
    assert resultat is not None, "rendements renvoie None : elle doit renvoyer la liste avec return, après la boucle."
    assert isinstance(resultat, list), "rendements doit renvoyer une liste."
    assert essai == [10.0, 12.0, 9.0], "rendements ne doit pas modifier la liste qu'elle reçoit."
    assert len(resultat) == 2, f"Pour 3 prix, rendements doit renvoyer 2 rendements ; elle en renvoie {len(resultat)}. Vérifie les bornes de range."
    assert _proches(resultat, [0.2, -0.25]), "Pour [10.0, 12.0, 9.0], les rendements attendus sont 0.2 puis -0.25 : chaque prix est comparé au prix précédent."
    assert _proches(rendements([100.0, 110.0]), [0.1]), "Pour deux prix, rendements doit renvoyer une liste d'un seul rendement."


def test_nb_hausses(m):
    nb_hausses = _fonction(m, "nb_hausses")
    n = nb_hausses([0.01, -0.02, 0.0, 0.03])
    assert n is not None, "nb_hausses renvoie None : elle doit renvoyer le compteur avec return, après la boucle."
    assert n == 2, f"nb_hausses([0.01, -0.02, 0.0, 0.03]) doit valoir 2 (un rendement nul n'est pas une hausse) ; obtenu : {n}."
    assert nb_hausses([-0.01, -0.02]) == 0, "Une liste sans rendement positif doit donner 0."
    assert nb_hausses([]) == 0, "Une liste vide doit donner 0 : crée le compteur avant la boucle."


def test_liste_prix_et_rdts(m):
    assert getattr(m, "prix", None) == PRIX_DEPART, "La liste prix a été modifiée : garde les cinq cours du fichier de départ."
    rdts = getattr(m, "rdts", None)
    attendus = [PRIX_DEPART[i] / PRIX_DEPART[i - 1] - 1 for i in range(1, len(PRIX_DEPART))]
    assert isinstance(rdts, list) and _proches(rdts, attendus), "rdts doit contenir les quatre rendements hebdomadaires de prix."


def test_affichage(sortie):
    attendus = [PRIX_DEPART[i] / PRIX_DEPART[i - 1] - 1 for i in range(1, len(PRIX_DEPART))]
    voulues = [f"Semaine {i + 1} : {r * 100:.2f} %" for i, r in enumerate(attendus)]
    hausses = sum(1 for r in attendus if r > 0)
    voulues.append(f"Semaines en hausse : {hausses} sur {len(attendus)}")
    lignes = [ligne.rstrip() for ligne in sortie.strip().splitlines()]
    assert len(lignes) == len(voulues), f"Le script doit afficher {len(voulues)} lignes ; il en affiche {len(lignes)}."
    for numero, (obtenue, voulue) in enumerate(zip(lignes, voulues), start=1):
        assert obtenue == voulue, f"Ligne {numero} de la sortie : attendu « {voulue} », obtenu « {obtenue} »."


def test_boucles_et_appels(source):
    code = _code_sans_commentaires(source)
    assert code.count("for ") >= 2, "Utilise une boucle for dans rendements et une autre pour parcourir les rendements."
    assert code.count("rendement_simple(") >= 2, "rendements doit appeler la fonction rendement_simple au lieu de recopier la formule."
    for valeur in ("3.00", "-4.00", "4.01", "0.03", "0.04"):
        assert valeur not in code, "Un résultat est écrit à la main dans le code : calcule-le à partir de la liste prix."
