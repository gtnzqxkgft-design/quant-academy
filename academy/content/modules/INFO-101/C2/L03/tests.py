import re


def _valeur(m, nom):
    assert hasattr(m, nom), f"La variable {nom} n'existe pas à la fin du script."
    return getattr(m, nom)


def _attendus(m):
    budget = _valeur(m, "budget_centimes")
    prix = _valeur(m, "prix_centimes")
    frais = _valeur(m, "frais_centimes")
    disponible = budget - frais
    return disponible, disponible // prix, disponible % prix


def _code_sans_commentaires(source):
    return "\n".join(ligne.split("#")[0] for ligne in source.splitlines())


def test_achat_en_centimes(m):
    disponible, nb, reste = _attendus(m)
    assert type(_valeur(m, "disponible")) is int, "disponible doit être un int (des centimes)."
    assert m.disponible == disponible, "disponible doit être le budget diminué des frais."
    assert type(_valeur(m, "nb_actions")) is int, "nb_actions doit être un int : on n'achète que des actions entières."
    assert m.nb_actions == nb, "nb_actions doit être le plus grand nombre d'actions entières payables avec disponible."
    assert type(_valeur(m, "reste_centimes")) is int, "reste_centimes doit être un int."
    assert m.reste_centimes == reste, "reste_centimes ne correspond pas à l'argent restant après l'achat."
    assert 0 <= m.reste_centimes < m.prix_centimes, "Le reste doit être positif et inférieur au prix d'une action, sinon on pourrait en acheter une de plus."


def test_reste_en_euros(m):
    disponible, nb, reste = _attendus(m)
    reste_euros = _valeur(m, "reste_euros")
    assert isinstance(reste_euros, float), "reste_euros doit être un float."
    assert abs(reste_euros - reste / 100) < 1e-9, "reste_euros doit être le reste en centimes converti en euros."


def test_controle(m):
    verifie = _valeur(m, "verifie")
    assert type(verifie) is bool, "verifie doit être un booléen, résultat d'une comparaison."
    assert verifie is True, "Le contrôle échoue : le coût des actions, les frais et le reste ne redonnent pas le budget."


def test_message(m, sortie):
    disponible, nb, reste = _attendus(m)
    attendu = f"{nb} actions achetées, reste {reste / 100:.2f} EUR"
    message = _valeur(m, "message")
    assert message == attendu, f"message vaut {repr(message)} : il faut le nombre d'actions, « actions achetées, reste », le reste en euros avec deux décimales, puis EUR."
    lignes = [x.strip() for x in sortie.splitlines()]
    assert attendu in lignes, "Le script doit afficher message avec print()."


def test_methode(source):
    code = _code_sans_commentaires(source)
    assert "//" in code, "Calcule nb_actions avec la division entière."
    assert not re.search(r"(?<![\d.])(42|2521|25\.21)(?![\d.])", code), "Un résultat est recopié à la main : calcule-le."
    assert not re.search(r"verifie\s*=\s*(True|False)\b", code), "verifie doit être le résultat d'une comparaison, pas une valeur écrite à la main."
