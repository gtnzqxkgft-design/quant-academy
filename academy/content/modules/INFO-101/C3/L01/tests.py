import contextlib
import io
import re

# (prix_veille, prix_jour, seuil, catégorie demandée par l'énoncé)
CAS = [
    (52.40, 54.00, 0.02, "forte hausse"),
    (52.40, 52.90, 0.02, "hausse"),
    (52.40, 52.40, 0.02, "stable"),
    (52.40, 51.80, 0.02, "baisse"),
    (52.40, 50.95, 0.02, "forte baisse"),
    (52.40, 53.10, 0.01, "forte hausse"),
    (52.40, 51.95, 0.01, "baisse"),
    (52.40, 51.50, 0.01, "forte baisse"),
]

ALERTE = "Alerte : séance extrême"


def _executer(source, prix_veille, prix_jour, seuil):
    lignes = source.splitlines()
    for nom, valeur in (("prix_veille", prix_veille), ("prix_jour", prix_jour), ("seuil", seuil)):
        motif = re.compile(rf"^{nom}\s*=(?!=)")
        positions = [i for i, ligne in enumerate(lignes) if motif.match(ligne)]
        assert positions, f"La ligne qui définit {nom} a disparu : garde les trois affectations du début, sans les décaler."
        lignes[positions[0]] = f"{nom} = {valeur!r}"
    espace = {"__name__": "__main__"}
    tampon = io.StringIO()
    try:
        with contextlib.redirect_stdout(tampon):
            exec(compile("\n".join(lignes), "lab", "exec"), espace)
    except Exception as exc:
        raise AssertionError(
            f"Avec prix_veille = {prix_veille}, prix_jour = {prix_jour} et seuil = {seuil}, "
            f"le script s'arrête sur {type(exc).__name__} : {exc}"
        ) from None
    return espace, tampon.getvalue()


def _description(prix_veille, prix_jour, seuil):
    r = prix_jour / prix_veille - 1
    return f"prix_veille = {prix_veille}, prix_jour = {prix_jour}, seuil = {seuil} (rendement {r * 100:+.2f} %)"


def test_le_script_s_execute(m, sortie):
    assert hasattr(m, "categorie"), "La variable categorie n'existe pas à la fin du script : le script s'exécute-t-il jusqu'au bout ?"
    assert hasattr(m, "alerte"), "La variable alerte n'existe pas à la fin du script."
    attendu = f"Rendement : {(m.prix_jour / m.prix_veille - 1) * 100:.2f} % ({m.categorie})"
    lignes = [ligne.rstrip() for ligne in sortie.splitlines()]
    assert attendu in lignes, "La première ligne affichée doit donner le rendement et la catégorie, comme dans le fichier de départ."


def test_valeurs_du_fichier(m):
    for nom, valeur in (("prix_veille", 52.40), ("prix_jour", 50.95), ("seuil", 0.02)):
        assert getattr(m, nom, None) == valeur, f"{nom} a été modifié : remets la valeur du fichier de départ ({valeur})."
    assert m.categorie == "forte baisse", f"Avec les valeurs du fichier, categorie vaut {m.categorie!r} : relis la règle de l'énoncé pour un rendement de -2,77 %."


def test_chaque_categorie(source):
    for prix_veille, prix_jour, seuil, voulue in CAS:
        if seuil != 0.02:
            continue
        espace, _ = _executer(source, prix_veille, prix_jour, seuil)
        obtenue = espace.get("categorie")
        assert obtenue == voulue, (
            f"Avec {_description(prix_veille, prix_jour, seuil)}, categorie vaut {obtenue!r} "
            f"au lieu de {voulue!r}. Quelle condition est testée en premier, et laisse-t-elle une chance aux suivantes ?"
        )


def test_seuil_variable(source):
    for prix_veille, prix_jour, seuil, voulue in CAS:
        if seuil == 0.02:
            continue
        espace, _ = _executer(source, prix_veille, prix_jour, seuil)
        obtenue = espace.get("categorie")
        assert obtenue == voulue, (
            f"Avec {_description(prix_veille, prix_jour, seuil)}, categorie vaut {obtenue!r} "
            f"au lieu de {voulue!r}. Les tests changent aussi seuil : tes conditions utilisent-elles la variable seuil ?"
        )


def test_alerte(source):
    for prix_veille, prix_jour, seuil, _ in CAS:
        espace, sortie = _executer(source, prix_veille, prix_jour, seuil)
        r = prix_jour / prix_veille - 1
        voulue = r > seuil or r < -seuil
        alerte = espace.get("alerte")
        assert type(alerte) is bool, "alerte doit être un booléen, résultat d'une condition."
        assert alerte == voulue, f"Avec {_description(prix_veille, prix_jour, seuil)}, alerte vaut {alerte} : compare le rendement au seuil, des deux côtés."
        affichee = ALERTE in [ligne.rstrip() for ligne in sortie.splitlines()]
        assert affichee == voulue, f"Avec {_description(prix_veille, prix_jour, seuil)}, la ligne d'alerte doit être affichée si et seulement si alerte vaut True."
