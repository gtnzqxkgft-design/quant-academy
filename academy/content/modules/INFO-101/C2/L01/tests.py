import re


def _valeur(m, nom):
    assert hasattr(m, nom), f"La variable {nom} n'existe pas à la fin du script."
    return getattr(m, nom)


def _donnees(m):
    return _valeur(m, "nb_actions"), _valeur(m, "prix_achat"), _valeur(m, "prix_vente")


def _code_sans_commentaires(source):
    return "\n".join(ligne.split("#")[0] for ligne in source.splitlines())


def test_plus_value(m):
    nb, achat, vente = _donnees(m)
    plus_value = _valeur(m, "plus_value")
    assert isinstance(plus_value, float), "plus_value doit être un nombre décimal (float), calculé à partir des prix et du nombre d'actions."
    attendu = (vente - achat) * nb
    assert abs(plus_value - attendu) < 1e-9, "plus_value doit valoir le gain par action multiplié par le nombre d'actions."


def test_rendement(m):
    nb, achat, vente = _donnees(m)
    rendement = _valeur(m, "rendement")
    assert isinstance(rendement, float), "rendement doit être un nombre décimal (float)."
    attendu = vente / achat - 1
    assert abs(rendement - attendu) < 1e-12, "Un rendement simple divise l'écart entre le prix final et le prix initial par le prix initial ; vérifie aussi les parenthèses."


def test_messages(m, sortie):
    nb, achat, vente = _donnees(m)
    attendu = f"Rendement : {(vente / achat - 1) * 100:.2f} %"
    attendu_gain = f"Plus-value : {(vente - achat) * nb:.2f} EUR"
    message = _valeur(m, "message")
    message_gain = _valeur(m, "message_gain")
    assert message == attendu, f"message vaut {repr(message)} : il faut « Rendement : », puis le rendement en pourcentage avec deux décimales, une espace et le signe %."
    assert message_gain == attendu_gain, f"message_gain vaut {repr(message_gain)} : il faut « Plus-value : », puis la plus-value avec deux décimales, une espace et EUR."
    lignes = [ligne.strip() for ligne in sortie.splitlines()]
    assert attendu in lignes and attendu_gain in lignes, "Le script doit afficher message puis message_gain avec print()."
    assert lignes.index(attendu) < lignes.index(attendu_gain), "Affiche message avant message_gain."


def test_calcul_et_f_strings(source):
    code = _code_sans_commentaires(source)
    for valeur in ("0.08", "8.00", "116.4"):
        assert valeur not in code, "Un résultat est écrit à la main dans le code : calcule-le à partir des variables."
    assert len(re.findall(r"\bf[\"']", code)) >= 2, "Construis les deux messages avec des f-strings."
