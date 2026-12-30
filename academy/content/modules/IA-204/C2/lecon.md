## Deux outils sans étiquette {#S1}

:::presentation
Un agent vaut ce que valent ses outils. Tu vas apprendre à les nommer, à les décrire, à vérifier ce que le modèle leur demande, à écrire des erreurs qui l'aident à corriger, et à lui donner le moins de droits possible.
:::

:::objectifs
- Écrire le nom et la description d'un outil.
- Vérifier le type, les bornes et le sens d'un argument.
- Rendre une erreur que le modèle peut utiliser.
- Limiter les droits et la perte au pire.
:::

## Nommer et décrire {#S2}

:::methode titre="La fiche d'un outil"
1. Un nom : un verbe et un objet, comme `lister_factures_en_retard`.
2. Une phrase : ce que l'outil fait et ce qu'il rend.
3. Quand s'en servir, et quand ne pas s'en servir.
4. Chaque argument, avec son type, ses bornes et un exemple.
:::

:::attention
Les descriptions sont relues à chaque tour. Vingt outils décrits longuement coûtent plus cher que la question.
:::

:::point id=P1 type=nombre reponse="4800" unite="jetons"
Un agent a 12 outils, décrits en 80 jetons chacun. Combien de jetons de description sont lus en 5 tours ?
:::

## Vérifier les arguments {#S3}

:::definition id=def-verif titre="Vérification des arguments"
Avant d'agir, l'outil contrôle le type de chaque argument, ses bornes, puis son sens : ce client existe-t-il, cette date est-elle à venir ? Une demande refusée ne change rien.
:::

:::point id=P2 type=nombre reponse="88"
Sur 100 demandes, 7 ont un montant écrit en lettres et 5 un montant trop grand. Combien de demandes passent la vérification ?
:::

## Des erreurs qui aident {#S4}

Un outil, son gardien, et trois demandes du modèle.

:::python
```python
clients = {812: 'Durand', 940: 'Petit'}
PLAFOND = 200
fait = []


def rembourser(client, montant):
    if client not in clients:
        raise ValueError(f'client {client} inconnu, cherche-le par son nom')
    if type(montant) not in (int, float):
        raise ValueError('le montant doit être un nombre')
    if not 0 < montant <= PLAFOND:
        raise ValueError(f'montant {montant} hors limites, entre 0 et {PLAFOND}')
    fait.append((client, montant))
    return f'remboursement de {montant} € enregistré, numéro R-{len(fait)}'


def appelle(outil, arguments):
    try:
        return outil(**arguments)
    except (ValueError, TypeError) as e:
        return f'refusé : {e}'


print(appelle(rembourser, {'client': 81, 'montant': 30}))
print(appelle(rembourser, {'client': 812, 'montant': -50}))
print(appelle(rembourser, {'client': 812, 'montant': 30}))
print(len(fait), 'remboursement')
```
:::

Les deux premières demandes sont refusées, avec une phrase qui dit quoi corriger. La troisième passe, et sa réponse dit exactement ce qui a changé.

:::attention
Garde les détails techniques dans ton journal. Une adresse de serveur ou un mot de passe envoyé au modèle peut finir dans sa réponse.
:::

:::point id=P3 type=nombre reponse="98" unite="%"
Un outil réussit 90 % du temps au premier essai. Grâce à des erreurs claires, le modèle rattrape 80 % des échecs. Quelle est la réussite au final ?
:::

## Donner le moins possible {#S5}

:::definition id=def-droit titre="Droit minimal"
Un agent reçoit seulement les droits que sa tâche demande. On écrit la liste de ce qui est permis. Tout le reste est refusé par le programme, pas par la consigne.
:::

:::point id=P4 type=nombre reponse="2"
Un agent prépare des relances, qu'une personne envoie. Quatre outils existent : lire les factures, préparer un brouillon, envoyer, effacer. Combien lui en donnes-tu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment évitez-vous qu'un agent fasse n'importe quoi ? »"
Parle de ce qu'il ne peut pas faire.

--- solution ---

« Il a quatre outils, tous étroits. Trois ne font que lire. Le quatrième rembourse, mais jamais plus de trente euros, et dix fois par jour au plus : au pire, trois cents euros. Au-delà, une personne valide. Chaque outil vérifie ses arguments et répond par une phrase que le modèle peut corriger. Ces limites sont dans le code, pas dans la consigne. »
:::

## Récapitulatif {#S7}

:::resume
- Le modèle choisit d'après le nom et la description.
- Type, bornes, sens : vérifie avant d'agir.
- Une bonne erreur dit quoi faire ensuite.
- Liste de ce qui est permis, tenue par le code.
- Calcule la perte au pire avant de lancer.
:::

:::references
- [owasp-llm] couvre : droits trop larges donnés à un agent, vérification de ce que produit un modèle ; liste vue en extrait. En anglais.
:::
