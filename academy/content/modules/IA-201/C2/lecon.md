## Huit sur dix {#S1}

:::presentation
Une réponse agréable à lire est souvent inutilisable par un programme. Tu vas demander un format précis, le lire sans planter, contrôler chaque champ, et décider quoi faire des réponses refusées. C'est la première pièce de ton moteur : transformer un cours en fiche.
:::

:::objectifs
- Demander un JSON, avec les champs et leur type.
- Le lire, même entouré de texte, même coupé.
- Contrôler chaque champ : présent, bon type, valeur possible.
- Borner les essais et confier le reste à une personne.
:::

## Demander un format {#S2}

:::definition id=def-json titre="JSON"
Le JSON est un format de texte fait pour les programmes : des champs, avec un nom entre guillemets doubles et une valeur (texte, nombre, vrai ou faux, vide, liste, ou autre objet).
:::

:::definition id=def-schema titre="Schéma"
Un schéma décrit la réponse attendue : les champs, le type de chacun, ceux qui peuvent être vides, et les valeurs permises.
:::

Beaucoup de services proposent un mode où la réponse suit un schéma que tu fournis. Utilise-le quand il existe. Il s'occupe de la forme ; il ne sait pas si les valeurs sont vraies.

:::point id=P1 type=nombre reponse="3" unite="champs"
Combien de champs contient `{"titre": "Les taux", "pages": 12, "relu": true}` ?
:::

## Lire sans planter {#S3}

:::methode titre="Lire une réponse"
1. Regarde d'abord la raison d'arrêt : une réponse coupée n'est pas un JSON complet.
2. Garde ce qui va de la première accolade à la dernière.
3. Lis avec `json.loads`, en attrapant l'erreur.
4. En cas d'échec, garde le texte reçu : il servira à comprendre.
:::

:::point id=P2 type=nombre reponse="7"
Que vaut `json.loads('[4, 7, 9]')[1]` ?
:::

## Contrôler chaque champ {#S4}

:::propriete id=prop-niveaux titre="Lisible, possible, vrai"
Une fiche peut être lisible sans être possible, et possible sans être vraie. Un contrôle automatique garantit les deux premiers niveaux, pas le troisième.
:::

:::demonstration de=prop-niveaux
`{"pages": -4}` se lit, mais aucun livre n'a −4 pages : lisible, pas possible. `{"pages": 210}` pour un livre de 310 pages respecte toutes les règles : possible, pas vrai. Le contrôle ne reçoit que la fiche. Il ne peut donc pas distinguer cette fiche d'une fiche juste sans regarder le livre.
:::

Voici un contrôle complet, sur quatre réponses inventées :

:::python
```python
import json

def controle(texte):
    try:
        d = json.loads(texte)
    except ValueError:
        return 'illisible'
    if type(d.get('titre')) != str or d['titre'] == '':
        return 'titre refusé'
    if type(d.get('pages')) != int or d['pages'] <= 0:
        return 'pages refusé'
    return 'accepté'

reponses = [
    '{"titre": "Les taux", "pages": 12}',
    '{"titre": "Les taux", "pages": "douze"}',
    '{"titre": "", "pages": 12}',
    'Voici le titre : Les taux',
]
for r in reponses:
    print(controle(r), '|', r)
```
:::

Chaque refus porte sa raison. C'est elle que tu renverras au modèle, et que tu compteras à la fin de la journée.

:::point id=P3 type=nombre reponse="43" unite="fiches"
Sur 50 fiches, 4 ont un champ absent et 3 autres ont un mauvais type. Combien de fiches acceptes-tu ?
:::

## Réessayer, puis refuser {#S5}

:::methode titre="Un document, une issue"
1. Fixe un nombre d'essais, deux ou trois.
2. À chaque refus, ajoute la raison exacte à la demande suivante.
3. Après le dernier essai, mets le document de côté pour une personne.
4. Compte les refus par raison, et corrige la plus fréquente.
:::

:::point id=P4 type=nombre reponse="10" unite="documents"
Un essai échoue une fois sur 10, sans lien avec le suivant. Sur 1 000 documents, combien échouent deux fois de suite, en moyenne ?
:::

Ce calcul suppose des échecs sans lien. En pratique, un document mal scanné échoue à chaque fois : compte tes vrais échecs avant de promettre un chiffre.

## Comme en entretien {#S6}

:::exemple titre="« Transformez dix mille factures en tableau »"
On te demande ta méthode, pas du code.

--- solution ---

« Je commence par vingt factures lues à la main : elles serviront de référence. Je définis six champs utiles, avec leur type, et j'autorise le vide. Le modèle répond en JSON, mon programme lit et contrôle : le total doit être égal à la somme des lignes. Deux essais au plus, puis une personne reprend. J'annonce trois chiffres : la part acceptée, le taux d'erreur mesuré sur un échantillon, et le temps humain restant. »
:::

:::attention
Un document reçu de l'extérieur peut contenir des phrases écrites pour tromper le modèle. Le contrôle des champs limite les dégâts, il ne les supprime pas : ne laisse jamais une réponse déclencher seule un paiement ou un envoi.
:::

## Récapitulatif {#S7}

:::resume
- Demande les champs, leur type et les valeurs permises.
- Autorise le vide, sinon le modèle invente.
- Lis avec un filet, contrôle le type puis la valeur.
- Valide ne veut pas dire vrai : compare un échantillon.
- Deux ou trois essais, puis une personne.
:::

:::references
- [python-tutoriel-fr] couvre : lire et écrire du JSON, attraper une erreur ; page vue en extrait.
- [doc-mistral-format] couvre : réponse en JSON et réponse qui suit un schéma ; en anglais, page vue en extrait.
:::
