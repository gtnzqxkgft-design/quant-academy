## Ça marche chez moi {#S1}

:::presentation
Ton moteur vit dans un programme. Pour que d'autres s'en servent, il lui faut une adresse, un contrat, des limites et des essais. Tu vas écrire cette porte en Python, sans réseau : la logique est la même.
:::

:::objectifs
- Lire un code de réponse et savoir qui doit agir.
- Contrôler une demande avant d'appeler le modèle.
- Poser une clé, un débit et une taille.
- Essayer les réussites et les refus.
:::

## Une demande, une réponse {#S2}

:::definition id=def-service titre="Service web"
Un programme qui attend des demandes à une adresse, et renvoie à chacune un code et un contenu. Le code commence par 2 si tout va bien, par 4 si la demande est fautive, par 5 si le service est en panne.
:::

:::attention
Quatre codes à connaître : 400 demande mal formée, 401 inconnu, 429 trop de demandes, 503 indisponible pour l'instant.
:::

:::point id=P1 type=nombre reponse="2"
Un service a répondu : 200, 404, 500, 200, 503. Combien de ces réponses signalent une panne du service lui-même ?
:::

## Le contrat du service {#S3}

:::methode titre="Écrire un contrat"
1. Liste les champs, leur type, et ceux qui sont obligatoires.
2. Donne un exemple de demande et un exemple de réponse.
3. Liste les refus possibles, avec leur code.
4. Contrôle tout avant d'appeler le modèle.
5. Annonce chaque changement, et garde l'ancien un moment.
:::

:::point id=P2 type=nombre reponse="1"
Un contrat exige les champs « question » et « langue ». Une demande contient seulement « question ». Combien de champs manquent ?
:::

## Clé, débit, taille {#S4}

Trois verrous, dans cet ordre : qui es-tu, combien de fois, de quelle longueur ? Un plafond de dépense par jour ferme le tout.

:::attention
Une clé ne s'écrit jamais dans une page web ni dans une adresse. Une clé montrée est une clé à couper.
:::

:::point id=P3 type=nombre reponse="15"
La limite est de 60 demandes par minute. Un client en envoie 75 en une minute. Combien sont refusées ?
:::

## Essayer le service {#S5}

Voici la porte entière, avec un faux moteur. Les huit demandes couvrent chaque réponse possible.

:::python
```python
CLES = {'k1': []}
MAX, DEBIT = 40, 3


def moteur(question):
    if 'zut' in question:
        raise ValueError('mot inconnu')
    return 'Réponse à : ' + question


def service(d, heure):
    cle, q = d.get('cle'), d.get('question')
    if cle not in CLES:
        return 401, 'clé inconnue'
    if not isinstance(q, str) or not q:
        return 400, 'question absente'
    if len(q) > MAX:
        return 413, f'question trop longue : {MAX} caractères au plus'
    CLES[cle] = [h for h in CLES[cle] if heure - h < 60]
    if len(CLES[cle]) >= DEBIT:
        return 429, 'trop de demandes'
    CLES[cle].append(heure)
    try:
        return 200, moteur(q)
    except Exception:
        return 500, 'panne, réessaie plus tard'


essais = [({'question': 'Prix ?'}, 0), ({'cle': 'k1'}, 1), ({'cle': 'k1', 'question': 'a' * 50}, 2),
          ({'cle': 'k1', 'question': 'Prix ?'}, 3), ({'cle': 'k1', 'question': 'zut'}, 4),
          ({'cle': 'k1', 'question': 'Délai ?'}, 5), ({'cle': 'k1', 'question': 'Encore ?'}, 6),
          ({'cle': 'k1', 'question': 'Encore ?'}, 70)]
for d, heure in essais:
    print(heure, *service(d, heure))
```
:::

La dernière demande passe : à 70 secondes, les trois précédentes sont sorties de la fenêtre. Le code 413 veut dire « trop gros ».

:::point id=P4 type=nombre reponse="4"
Un service peut répondre : réussi, champ absent, mauvaise clé, trop de demandes. Combien d'essais au minimum pour voir chaque réponse une fois ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment avez-vous mis votre moteur en ligne ? »"
La porte, les verrous, les essais.

--- solution ---

« Il est derrière un service. Chaque demande a une clé, et je la contrôle avant d'appeler le modèle : 6 % sont refusées là, sans rien coûter. Chaque client a un débit, une taille maximale et un budget par jour. J'ai vingt essais automatiques, dont quinze refus, avec un faux modèle : ils durent deux secondes et ne coûtent rien. Si l'un échoue, la version ne part pas. »
:::

## Récapitulatif {#S7}

:::resume
- 2 réussi, 4 demande fautive, 5 service en panne.
- Contrôler avant le modèle.
- Clé, débit, taille, budget.
- Un refus dit quoi corriger, rien de plus.
- Essayer surtout les refus, avec un faux modèle.
:::

:::references
- [mdn-codes-http] couvre : sens des codes 200, 400, 401, 500 et 503 ; vu en extrait. En français.
- [mdn-http-429] couvre : code 429 et attente demandée au client ; vu en extrait. En français.
:::
