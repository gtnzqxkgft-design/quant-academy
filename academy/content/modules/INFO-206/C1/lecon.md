## Le dossier de quelqu'un d'autre {#S1}

:::presentation
Tu sais lire un fichier, le nettoyer, le ranger dans une base et calculer un risque. Ce module réunit tout dans un seul projet, que l'on montre à un recruteur. On commence par l'ossature : où ranger chaque fichier, qui a besoin de qui, comment tout lancer d'une commande, et où écrire les réglages. Les exemples sont inventés.
:::

:::objectifs
- Séparer les données reçues, le code, les tests et les sorties.
- Dessiner les étapes d'un projet, et dire ce qu'un changement oblige à refaire.
- Écrire un point d'entrée unique, que l'on peut relancer sans crainte.
- Sortir les réglages du code, et les garder avec chaque résultat.
:::

## Séparer ce qui se garde {#S2}

:::definition id=def-dossiers titre="Quatre dossiers"
**`brut`** : ce que l'on a reçu, jamais modifié. **`code`** : ce que l'on écrit. **`tests`** : ce qui vérifie le code. **`sorties`** : ce que le programme fabrique, et que l'on peut effacer.
:::

Un projet se présente ainsi :

```text
mon-projet/
  README.md        but, installation, commande
  reglages.json    durées, seuils, marchés
  lancer.py        la seule commande
  brut/            prix.csv
  code/            lecture.py  calculs.py  rapport.py
  tests/           test_calculs.py
  sorties/         vide au départ
```

:::point id=P1 type=nombre reponse="97.5"
Un dossier compte 320 fichiers, dont 8 données reçues que personne ne peut refaire. Quelle part des fichiers peut-on effacer et refaire, en % ?
:::

## Qui a besoin de qui {#S3}

Voici l'ossature d'un projet, sans ses calculs. Chaque étape dit de quoi elle a besoin. Le programme en déduit l'ordre, puis ce qu'il faut refaire après un changement.

:::python
```python
besoins = {
    'rapport': ['risque', 'correlations'],
    'risque': ['rendements'],
    'correlations': ['rendements'],
    'rendements': ['base'],
    'base': ['nettoyer'],
    'nettoyer': ['lire'],
    'lire': [],
}
duree = {'lire': 40, 'nettoyer': 12, 'base': 8, 'rendements': 3,
         'risque': 2, 'correlations': 30, 'rapport': 5}

def ordre(besoins):
    faites = []
    while len(faites) < len(besoins):
        pretes = [e for e in besoins if e not in faites
                  and all(b in faites for b in besoins[e])]
        if not pretes:
            raise ValueError('un cercle : rien ne peut commencer')
        faites.append(sorted(pretes)[0])
    return faites

def a_refaire(change, besoins):
    touchees = {change}
    for e in ordre(besoins):
        if any(b in touchees for b in besoins[e]):
            touchees.add(e)
    return [e for e in ordre(besoins) if e in touchees]

print('ordre :', ' > '.join(ordre(besoins)))
total = sum(duree.values())
print('tout  :', total, 's')
print()
for change in ('lire', 'risque', 'rapport'):
    e = a_refaire(change, besoins)
    print(f'{change:8s} {sum(duree[x] for x in e):3d} s  {", ".join(e)}')

besoins['lire'] = ['rapport']
try:
    ordre(besoins)
except ValueError as erreur:
    print('\nlire a besoin du rapport :', erreur)
```
:::

Changer la lecture oblige à tout refaire : 100 secondes. Changer le calcul du risque n'en demande que 7, car les corrélations, les plus lentes après la lecture, n'en dépendent pas.

La dernière ligne vaut un essai. On ajoute un seul besoin absurde, et plus aucune étape ne peut commencer. Le programme le dit, au lieu de tourner sans fin.

:::point id=P2 type=nombre reponse="15"
Un projet a 6 modules, et chacun est lié à tous les autres. Combien de liens cela fait-il ?
:::

## Une seule commande {#S4}

:::definition id=def-entree titre="Le point d'entrée"
C'est le seul fichier que l'on lance. Il enchaîne les étapes dans l'ordre, s'arrête à la première qui échoue, et dit laquelle.
:::

:::attention
Une étape doit pouvoir être relancée sans rien doubler. Range les lignes par clé, ou vide la table avant de la remplir.
:::

:::point id=P3 type=nombre reponse="15"
Quatre étapes durent 40, 25, 10 et 5 secondes. Tu modifies la troisième. Combien de secondes suffisent pour tout remettre à jour ?
:::

## Les réglages hors du code {#S5}

:::methode titre="Trois questions pour chaque valeur"
1. **Change-t-elle d'un essai à l'autre ?** Elle va dans les réglages.
2. **Est-ce un secret ?** Elle reste hors du projet.
3. **Sinon**, elle reste dans le code, écrite une fois, avec un nom.
:::

:::point id=P4 type=nombre reponse="24"
Tu veux essayer 4 durées, 3 seuils et 2 marchés. Combien d'essais différents cela fait-il ?
:::

## Comme un quant {#S6}

:::exemple titre="« Montrez-moi votre projet »"
Le recruteur a cinq minutes, et ton dépôt ouvert devant lui. Que lui montres-tu, et dans quel ordre ?

--- solution ---

« D'abord le README : une phrase sur le but, une commande, une image du résultat.

Ensuite le dossier. Les données reçues sont en lecture seule. Le code a trois modules : la lecture, les calculs et le rapport. Les calculs ne lisent aucun fichier, donc je les teste avec quelques nombres.

Puis je lance la commande devant vous. Elle prend une minute et demie, et vous verriez à l'écran l'étape qui échoue, s'il y en avait une.

Enfin, les réglages : je passe la durée de 20 à 60 jours, je relance, et le rapport garde les deux versions, avec leurs réglages. »
:::

## Récapitulatif {#S7}

:::resume
- Reçu, écrit, fabriqué : trois places.
- Les données reçues ne changent jamais.
- Les calculs ne lisent aucun fichier.
- Une commande, qui s'arrête au premier échec.
- La relancer ne double rien.
- Les réglages voyagent avec le résultat.
:::

:::references
- [python-tutoriel-fr] couvre : les modules et les imports.
- [mit-6-100l] couvre : le découpage d'un programme en morceaux. En anglais.
:::
