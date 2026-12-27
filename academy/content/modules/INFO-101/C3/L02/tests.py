import contextlib
import io
import re

NOMS = ("sens", "quantite", "prix_limite", "prix_marche", "liquidites", "titres_detenus")

# (sens, quantite, prix_limite, prix_marche, liquidites, titres_detenus, décision demandée par l'énoncé)
ACHATS = [
    ("achat", 30, 48.50, 47.90, 1500.00, 0, "exécuté"),
    ("achat", 30, 48.50, 49.10, 1500.00, 0, "non exécuté : prix au-dessus de la limite"),
    ("achat", 40, 48.50, 47.90, 1500.00, 0, "non exécuté : liquidités insuffisantes"),
    ("achat", 40, 48.50, 49.10, 1500.00, 0, "non exécuté : prix au-dessus de la limite"),
]
VENTES = [
    ("vente", 20, 48.50, 49.00, 0.00, 25, "exécuté"),
    ("vente", 20, 48.50, 48.00, 0.00, 25, "non exécuté : prix en dessous de la limite"),
    ("vente", 30, 48.50, 49.00, 0.00, 25, "non exécuté : titres insuffisants"),
    ("vente", 30, 48.50, 48.00, 0.00, 25, "non exécuté : prix en dessous de la limite"),
]
FRONTIERES = [
    ("achat", 30, 50.00, 50.00, 1500.00, 0, "exécuté"),
    ("vente", 25, 48.50, 48.50, 0.00, 25, "exécuté"),
]
INVALIDES = [
    ("vendre", 10, 48.50, 49.00, 1500.00, 25, "ordre invalide"),
    ("achat", 0, 48.50, 47.90, 1500.00, 0, "ordre invalide"),
    ("vente", -5, 48.50, 49.00, 0.00, 25, "ordre invalide"),
]


def _executer(source, cas):
    lignes = source.splitlines()
    for nom, valeur in zip(NOMS, cas):
        motif = re.compile(rf"^{nom}\s*=(?!=)")
        positions = [i for i, ligne in enumerate(lignes) if motif.match(ligne)]
        assert positions, f"La ligne qui définit {nom} a disparu : garde les six affectations du début, sans les décaler."
        lignes[positions[0]] = f"{nom} = {valeur!r}"
    espace = {"__name__": "__main__"}
    tampon = io.StringIO()
    try:
        with contextlib.redirect_stdout(tampon):
            exec(compile("\n".join(lignes), "lab", "exec"), espace)
    except Exception as exc:
        raise AssertionError(f"Pour l'ordre {_description(cas)}, le script s'arrête sur {type(exc).__name__} : {exc}") from None
    return espace, tampon.getvalue()


def _description(cas):
    sens, quantite, prix_limite, prix_marche, liquidites, titres = cas[:6]
    return (f"sens = {sens!r}, quantite = {quantite}, prix_limite = {prix_limite}, prix_marche = {prix_marche}, "
            f"liquidites = {liquidites}, titres_detenus = {titres}")


def _verifier(source, liste, conseil):
    for cas in liste:
        espace, sortie = _executer(source, cas)
        voulue = cas[6]
        decision = espace.get("decision")
        assert decision == voulue, f"Pour l'ordre {_description(cas)}, decision vaut {decision!r} au lieu de {voulue!r}. {conseil}"
        montant_voulu = cas[1] * cas[3] if voulue == "exécuté" else 0.0
        montant = espace.get("montant")
        assert type(montant) in (int, float), f"Pour l'ordre {_description(cas)}, montant doit être un nombre."
        assert abs(montant - montant_voulu) < 1e-9, f"Pour l'ordre {_description(cas)}, montant vaut {montant} : relis la règle sur le montant (ordre exécuté ou non)."
        lignes = [ligne.rstrip() for ligne in sortie.splitlines()]
        assert f"Décision : {voulue}" in lignes, "Le script doit afficher la décision sur la ligne « Décision : ... », comme dans le fichier de départ."
        assert f"Montant : {montant_voulu:.2f} EUR" in lignes, "Le script doit afficher le montant avec deux décimales sur la ligne « Montant : ... EUR »."


def test_fichier_de_depart(m, sortie):
    assert hasattr(m, "decision") and hasattr(m, "montant"), "Les variables decision et montant doivent exister à la fin du script."
    assert m.decision == "exécuté", f"Avec les valeurs du fichier de départ, decision vaut {m.decision!r} : l'ordre d'achat respecte-t-il la limite et les liquidités ?"
    assert abs(m.montant - 30 * 47.90) < 1e-9, "Avec les valeurs du fichier de départ, montant doit être le coût de l'ordre exécuté."
    assert "Décision : exécuté" in sortie, "Le script doit afficher la ligne « Décision : ... »."


def test_ordres_d_achat(source):
    _verifier(source, ACHATS, "À l'achat, vérifie d'abord le prix, puis les liquidités.")


def test_ordres_de_vente(source):
    _verifier(source, VENTES, "À la vente, vérifie d'abord le prix, puis les titres détenus.")


def test_frontieres(source):
    _verifier(source, FRONTIERES, "Un prix égal à la limite, ou un coût égal aux liquidités, permet-il l'exécution selon l'énoncé ?")


def test_ordres_invalides(source):
    _verifier(source, INVALIDES, "Un ordre est invalide si sa quantité n'est pas strictement positive ou si son sens n'est ni achat ni vente.")
