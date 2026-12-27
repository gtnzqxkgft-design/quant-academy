import re


def _valeur(m, nom):
    assert hasattr(m, nom), f"La variable {nom} n'existe pas à la fin du script."
    return getattr(m, nom)


def _attendus(m):
    prix = float(_valeur(m, "prix_texte").replace(",", "."))
    quantite = int(_valeur(m, "quantite_texte"))
    seuil = int(_valeur(m, "seuil_texte"))
    return prix, quantite, seuil


def _code_sans_commentaires(source):
    return "\n".join(ligne.split("#")[0] for ligne in source.splitlines())


def test_conversions(m):
    prix, quantite, seuil = _attendus(m)
    assert type(_valeur(m, "prix")) is float, "prix doit être un float : quelle fonction convertit une chaîne en nombre décimal ?"
    assert abs(m.prix - prix) < 1e-9, "prix n'a pas la valeur écrite dans prix_texte."
    assert type(_valeur(m, "quantite")) is int, "quantite doit être un int."
    assert m.quantite == quantite, "quantite n'a pas la valeur écrite dans quantite_texte."
    assert type(_valeur(m, "seuil")) is int, "seuil doit être un int."
    assert m.seuil == seuil, "seuil n'a pas la valeur écrite dans seuil_texte."


def test_valeur_et_seuil(m):
    prix, quantite, seuil = _attendus(m)
    valeur = _valeur(m, "valeur")
    assert isinstance(valeur, float), "valeur doit être un float, obtenu à partir du prix et de la quantité convertis."
    assert abs(valeur - prix * quantite) < 1e-9, "valeur doit être le prix multiplié par la quantité."
    depasse = _valeur(m, "depasse_seuil")
    assert type(depasse) is bool, "depasse_seuil doit être un booléen (True ou False)."
    assert depasse == (prix * quantite > seuil), "depasse_seuil ne correspond pas à la comparaison entre la valeur et le seuil."


def test_ligne_affichee(m, sortie):
    prix, quantite, seuil = _attendus(m)
    attendu = f"{_valeur(m, 'ticker')} : {quantite} x {prix:.2f} EUR = {prix * quantite:.2f} EUR"
    ligne = _valeur(m, "ligne")
    assert ligne == attendu, f"ligne vaut {repr(ligne)} : vérifie l'ordre des éléments, les espaces et les deux décimales du prix et de la valeur."
    lignes = [x.strip() for x in sortie.splitlines()]
    assert attendu in lignes, "Le script doit afficher ligne avec print()."
    assert f"Au-dessus du seuil : {prix * quantite > seuil}" in lignes, "La deuxième ligne affichée doit donner depasse_seuil."


def test_rien_recopie(source):
    code = _code_sans_commentaires(source)
    assert "118.4" not in code and "2960" not in code, "Un nombre est recopié à la main : obtiens-le par conversion et par calcul."
    assert not re.search(r"depasse_seuil\s*=\s*(True|False)\b", code), "depasse_seuil doit être le résultat d'une comparaison, pas une valeur écrite à la main."
    assert not re.search(r"quantite\s*=\s*25\b", code) and not re.search(r"seuil\s*=\s*2500\b", code), "Convertis les chaînes au lieu de recopier les nombres."
    lignes_ligne = [x for x in code.splitlines() if re.match(r"\s*ligne\s*=", x)]
    assert any(re.search(r"\bf[\"']", x) for x in lignes_ligne), "Construis ligne avec une f-string."
