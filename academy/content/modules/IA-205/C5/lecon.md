## Module introuvable {#S1}

:::presentation
Un programme dépend de tout ce qui l'entoure. Tu vas l'emballer dans un conteneur, sortir les réglages et les secrets du code, lancer des contrôles à chaque changement, puis publier petit, souvent, avec un retour en arrière déjà essayé.
:::

:::objectifs
- Choisir ce qui va dans la boîte, et ce qui reste dehors.
- Vérifier les réglages au démarrage.
- Construire une chaîne de contrôles.
- Publier, et savoir revenir en arrière.
:::

## La boîte qui marche partout {#S2}

:::definition id=def-conteneur titre="Conteneur"
Une boîte qui contient le programme, la version exacte de Python et des bibliothèques, et la commande à lancer. On la construit une fois, on la copie partout. Les clés, les données et le journal restent dehors.
:::

Voici la recette la plus courante, dans un fichier nommé `Dockerfile` :

```text
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "service.py"]
```

Le code est copié en dernier : tant que la liste ne change pas, les bibliothèques ne sont pas réinstallées.

:::point id=P1 type=nombre reponse="3"
Tu as : le code, Python, les bibliothèques et la clé secrète. Combien de ces éléments vont dans la boîte ?
:::

## Réglages et secrets {#S3}

:::attention
Une clé enregistrée dans Git y reste, même effacée. Le seul remède : la couper, puis en créer une autre.
:::

:::methode titre="Sortir du code ce qui change"
1. Donne à chaque réglage un nom et une valeur par défaut.
2. Range les clés dans un coffre à secrets.
3. Utilise des clés différentes pour les essais et pour le public.
4. Au démarrage, vérifie tout, et refuse de partir s'il manque quelque chose.
:::

:::point id=P2 type=nombre reponse="1"
Un service attend trois réglages : CLE, BUDGET et MODELE. Au démarrage, il trouve CLE et BUDGET. Combien en manque-t-il ?
:::

## Les contrôles avant la porte {#S4}

:::definition id=def-chaine titre="Chaîne de contrôles"
Une suite de vérifications lancées par une machine à chaque changement, du plus rapide au plus lent. Au premier échec, tout s'arrête et la version ne part pas.
:::

:::point id=P3 type=nombre reponse="2"
Une chaîne a quatre contrôles : format, essais, jeu de test, publication. Les essais échouent. Combien de contrôles ont tourné ?
:::

## Publier sans surprise {#S5}

La chaîne entière, en miniature :

:::python
```python
def pret(env):
    manque = sorted(k for k in ('BUDGET', 'CLE', 'MODELE') if not env.get(k))
    return not manque, 'réglages manquants : ' + ', '.join(manque) if manque else 'réglages complets'


def jeu(moteur, cas, minimum):
    bons = sum(moteur(q) == r for q, r in cas)
    part = 100 * bons // len(cas)
    return part >= minimum, f'{part} % de bonnes réponses, minimum {minimum} %'


def publier(nom, moteur, env, en_ligne):
    cas = [('2+2', '4'), ('3+3', '6'), ('5+1', '6'), ('9-4', '5'), ('7-7', '0')]
    for controle in (lambda: pret(env), lambda: jeu(moteur, cas, 80)):
        ok, texte = controle()
        print(' ', texte)
        if not ok:
            print('  ', nom, 'ne part pas. En ligne :', en_ligne[-1])
            return
    en_ligne.append(nom)
    print('  ', nom, 'est en ligne')


def bon(q):
    a, b = int(q[0]), int(q[2])
    return str(a + b if q[1] == '+' else a - b)


env, en_ligne = {'CLE': 'x', 'BUDGET': '20', 'MODELE': 'petit'}, ['v1']
for nom, moteur, e in (('v2', bon, env), ('v3', lambda q: str(int(q[0]) + int(q[2])), env), ('v4', bon, {'CLE': 'x'})):
    print(nom)
    publier(nom, moteur, e, en_ligne)
```
:::

La version 3 ne sait plus soustraire : elle est arrêtée à 60 %. La version 4 n'a même pas le droit d'essayer.

:::point id=P4 type=nombre reponse="78"
Une équipe publie une fois toutes les deux semaines, avec 3 changements à chaque fois. Combien de changements en 52 semaines ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment publiez-vous une nouvelle version ? »"
La boîte, les contrôles, la surveillance, le retour.

--- solution ---

« Chaque changement lance une chaîne : lecture du code, vingt essais avec un faux modèle, puis deux cents questions avec le vrai. Sous 90 %, rien ne part. La version est un conteneur numéroté, sans aucune clé dedans. Je publie le mardi matin, et je regarde les pannes pendant une demi-heure. Pour revenir en arrière, je remets la boîte d'avant : quatre minutes, essayées chaque mois. »
:::

## Récapitulatif {#S7}

:::resume
- Dans la boîte : code, Python, bibliothèques fixées.
- Dehors : réglages, clés, journal.
- Contrôles du plus rapide au plus lent, arrêt au premier échec.
- Publier petit et souvent, jamais un vendredi soir.
- Un retour en arrière déjà essayé.
:::

:::references
- [github-actions-debut] couvre : lancer des contrôles à chaque changement envoyé. En français.
:::
