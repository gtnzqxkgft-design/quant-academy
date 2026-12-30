## Cinq cent quatre-vingt-huit absentes {#S1}

:::presentation
L'ossature du projet est prête. Il faut maintenant y faire passer des données, sans en perdre, sans en doubler, et sans avoir à croire sur parole le résultat. Ce chapitre construit le chemin complet, du fichier reçu au calcul, puis l'essaie comme le ferait un inconnu. Les données sont inventées.
:::

:::objectifs
- Compter les lignes gardées et les lignes rejetées, avec une raison pour chacune.
- Placer un contrôle entre deux étapes, et choisir entre arrêter et signaler.
- Ranger dans une base que l'on peut remplir deux fois sans rien doubler.
- Obtenir le même résultat sur une machine où rien n'est installé.
:::

## Aucune ligne ne disparaît {#S2}

:::definition id=def-bilan titre="Le bilan"
C'est l'égalité que le programme vérifie après chaque nettoyage : lignes reçues = lignes gardées + lignes rejetées, avec une raison par rejet.
:::

:::point id=P1 type=nombre reponse="4925"
Tu reçois 5 000 lignes. Tu retires 40 doublons, 25 lignes sans prix et 10 dates impossibles. Combien doit-il en rester ?
:::

## Contrôler entre les étapes {#S3}

:::definition id=def-controle titre="Un contrôle"
C'est une question posée aux données entre deux étapes, avec une réponse attendue écrite à l'avance. Il arrête si le résultat serait faux, et signale s'il serait seulement surprenant.
:::

:::point id=P2 type=nombre reponse="90"
Le programme s'arrête au-delà de 2 % de lignes rejetées. Le fichier en compte 4 500. Combien de rejets accepte-t-il au plus ?
:::

## Ranger sans doubler {#S4}

Voici le chemin complet, en petit : un fichier reçu, deux titres, et cinq lignes à problème. On le parcourt deux fois.

:::python
```python
import csv
import io
import math
import sqlite3
import statistics

recu = '''jour,titre,prix
1,ALFA,50.0
1,BETA,20.0
2,ALFA,50.6
2,BETA,
2,ALFA,50.6
3,ALFA,0.501
3,BETA,20.5
4,ALFA,51.1
4,BETA,20.3
x,BETA,20.4
5,ALFA,50.8
5,BETA,-20.9
'''

def nettoyer(texte):
    bonnes, rejets, vus, dernier = [], {}, set(), {}
    recues = 0
    for r in csv.DictReader(io.StringIO(texte)):
        recues += 1
        raison = None
        try:
            jour, prix = int(r['jour']), float(r['prix'])
        except ValueError:
            raison = 'illisible'
        else:
            avant = dernier.get(r['titre'], prix)
            if (jour, r['titre']) in vus:
                raison = 'doublon'
            elif prix <= 0:
                raison = 'prix négatif ou nul'
            elif abs(prix / avant - 1) > 0.5:
                raison = 'saut de plus de 50 %'
        if raison:
            rejets[raison] = rejets.get(raison, 0) + 1
            continue
        vus.add((jour, r['titre']))
        dernier[r['titre']] = prix
        bonnes.append((jour, r['titre'], prix))
    assert recues == len(bonnes) + sum(rejets.values())
    return recues, bonnes, rejets

base = sqlite3.connect(':memory:')
base.execute('CREATE TABLE prix (jour INTEGER, titre TEXT, prix REAL, '
             'PRIMARY KEY (jour, titre))')

for passage in (1, 2):
    recues, bonnes, rejets = nettoyer(recu)
    with base:                                  # tout, ou rien
        base.executemany('INSERT OR REPLACE INTO prix VALUES (?, ?, ?)', bonnes)
    n = base.execute('SELECT COUNT(*) FROM prix').fetchone()[0]
    print(f'passage {passage} : {recues} reçues, {len(bonnes)} gardées, {n} en base')
for raison, k in sorted(rejets.items()):
    print(f'  {k} {raison}')

print()
for titre in ('ALFA', 'BETA'):
    p = [x for x, in base.execute(
        'SELECT prix FROM prix WHERE titre = ? ORDER BY jour', (titre,))]
    r = [math.log(b / a) for a, b in zip(p, p[1:])]
    print(f'{titre} : {len(p)} prix, écart type {100 * statistics.stdev(r):.2f} %')
```
:::

Regarde les deux premières lignes : le second passage ne change rien, 7 lignes avant et 7 lignes après. Et le compte tombe juste : 7 gardées et 5 rejetées font bien les 12 reçues.

Sans le contrôle du saut, le prix de 0,501 serait entré dans la base. Le programme aurait vu une chute de 99 %, puis une hausse de 10 000 %, et l'écart type d'ALFA n'aurait plus rien voulu dire.

:::attention
Un trou dans les prix change le sens d'un rendement : entre le jour 2 et le jour 4, c'est un rendement de deux jours. Un vrai projet le note, et ne le mélange pas aux autres.
:::

:::point id=P3 type=nombre reponse="3000"
Une base a une clé faite du titre et du jour. Tu ranges 12 titres sur 250 jours, puis tu relances tout. Combien de lignes contient-elle ?
:::

## Le même résultat ailleurs {#S5}

:::methode titre="L'essai de la machine neuve"
1. **Écris les outils et leurs versions** dans un fichier, `requirements.txt`.
2. **Fixe la graine**, la date de fin et l'ordre des fichiers.
3. **Clone le projet dans un dossier vide**, et installe seulement ce que dit le fichier.
4. **Lance la commande**, et compare les sorties avec les tiennes.
:::

Un environnement virtuel évite de mélanger les outils de deux projets. Dans un terminal :

```text
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python lancer.py
```

:::point id=P4 type=nombre reponse="64"
Un projet utilise 3 outils, et chacun existe en 4 versions. Sans rien fixer, combien de mélanges différents peut-on installer ?
:::

## Comme un quant {#S6}

:::exemple titre="« Le fournisseur a changé son format »"
Ce matin, la colonne des prix utilise une virgule au lieu d'un point. Que fait ton programme, et que fais-tu ?

--- solution ---

« Mon programme rejette toutes les lignes, avec la même raison : illisible. Il dépasse le seuil de 2 %, donc il s'arrête avant de toucher à la base. Le rapport d'hier reste en place, avec sa date.

Je lis le journal : une seule raison, 100 % des lignes. C'est un changement de format, pas un mauvais jour.

J'ajoute un test avec trois lignes au nouveau format, je le regarde échouer, puis je corrige la lecture. Je relance tout. La base se remplit sans rien doubler, et je préviens l'équipe que le format a changé. »
:::

## Récapitulatif {#S7}

:::resume
- Reçues = gardées + rejetées.
- Une raison par rejet, un seuil écrit à froid.
- Le contrôle passe avant la base.
- Une clé : relancer ne double rien.
- Tout ou rien.
- Versions, graine, ordre, date : fixés.
- La preuve : un dossier vide.
:::

:::references
- [python-sqlite3-fr] couvre : les requêtes avec des points d'interrogation et les transactions.
- [python-tutoriel-fr] couvre : les environnements virtuels et l'installation des paquets.
:::
