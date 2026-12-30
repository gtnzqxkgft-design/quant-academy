## Donnée pour une chose {#S1}

:::presentation
Les gens confient leurs données pour une raison. Tout le droit des données part de là : un but, le strict nécessaire, une durée, des réponses. Et quand le risque est grand, une analyse avant de commencer.
:::

:::objectifs
- Écrire un but qui permet de dire non.
- Garder moins de données, moins longtemps.
- Répondre à une personne dans les temps.
- Savoir quand une analyse d'impact est demandée.
:::

## Un but, écrit avant {#S2}

:::definition id=def-finalite titre="La finalité"
C'est le but précis pour lequel une donnée est prise. Il est écrit avant, dit à la personne, et ne change pas sans elle. S'en servir pour autre chose est un nouveau but, à étudier.
:::

:::point id=P1 type=nombre reponse="2"
Pour livrer un colis, un formulaire demande le nom, l'adresse, la date de naissance et le métier. Combien de ces données servent au but ?
:::

## Moins, et moins longtemps {#S3}

:::methode titre="Réduire"
1. Pour chaque colonne : change-t-elle la réponse ?
2. Un âge plutôt qu'une date de naissance, une région plutôt qu'une adresse.
3. Une durée pour chaque type de donnée.
4. Un programme qui efface, toutes les nuits.
:::

:::point id=P2 type=nombre reponse="1500" unite="cases"
Une table de 500 lignes et 10 colonnes. On ne garde que 3 colonnes. Combien de cases reste-t-il ?
:::

## Ce que la personne peut demander {#S4}

:::definition id=def-droits titre="Les droits"
**Accès** : voir ce que l'on sait d'elle. **Rectification** : corriger. **Effacement** : supprimer, dans certains cas. **Opposition** : refuser un usage. Pour une décision lourde prise par une machine seule, elle peut demander qu'une personne regarde.
:::

:::attention
On répond au plus vite, et en un mois au plus. Pour une demande complexe, deux mois de plus, à condition de prévenir la personne pendant le premier.
:::

:::point id=P3 type=nombre reponse="3" unite="mois"
Une demande est complexe, et tu as prévenu la personne à temps. Combien de mois as-tu au total ?
:::

## L'analyse d'impact {#S5}

:::definition id=def-aipd titre="Analyse d'impact"
Avant de lancer, on décrit le projet, on vérifie que chaque donnée est nécessaire, on liste ce qui peut nuire aux personnes, et l'on choisit des protections. La CNIL donne neuf critères : à partir de deux, l'analyse est présumée obligatoire. Elle l'est aussi pour les systèmes à haut risque.
:::

:::python
```python
utiles = {'note', 'date', 'thème'}
fichier = ['nom', 'note', 'ville', 'date', 'thème', 'âge']
gardees = [c for c in fichier if c in utiles]
print('gardées :', gardees)
print('retirées :', len(fichier) - len(gardees), 'sur', len(fichier))

dossiers = [(1, 2019), (2, 2023), (3, 2024), (4, 2026)]
print('à effacer :', [n for n, an in dossiers if 2026 - an > 2])

projets = {
    'moteur de révision': {'innovant'},
    'tri de candidats': {'notation', 'exclusion', 'innovant'},
    'ventes de pain': set(),
}
for nom, criteres in projets.items():
    if len(criteres) >= 2:
        avis = 'analyse'
    else:
        avis = 'une page de risques' if criteres else 'rien de plus'
    print(f'{nom} : {len(criteres)} critère(s) -> {avis}')

risques = {'fuite de notes': (3, 2), 'conseil faux': (2, 3), 'nom visible': (4, 1)}
for nom, (gravite, chances) in sorted(risques.items(), key=lambda x: (-x[1][0] * x[1][1], -x[1][0])):
    print(gravite * chances, nom)
```
:::

:::point id=P4 type=nombre reponse="2"
Trois projets remplissent 3 critères, 1 critère et 2 critères. Combien demandent une analyse d'impact ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Parlez-moi des données de votre projet. »"
Le but, le tri, la durée, la preuve.

--- solution ---

« Mon but tient en une phrase : proposer à l'élève l'exercice qui l'aide aujourd'hui. J'ai donc gardé les réponses et les dates, et retiré le nom, l'école et l'âge. Le texte des questions s'efface au bout d'un mois, chaque nuit, par un programme. Un élève peut demander ses données : une commande les rassemble. J'ai compté un seul critère de risque, mais j'ai écrit une page. Si une école l'utilisait pour noter, je ferais une vraie analyse, avec un juriste. »
:::

## Récapitulatif {#S7}

:::resume
- Un but précis, écrit avant.
- Une donnée qui ne change pas la réponse sort.
- Une durée, et un programme qui efface.
- Un mois pour répondre à une personne.
- Deux critères : une analyse, avant de lancer.
:::

:::references
- [cnil-donnees-personnelles] couvre : ce qu'est une donnée personnelle ; page lue en extrait.
- [cnil-droits-delai] couvre : réponse en un mois, deux de plus pour une demande complexe ; page lue en extrait.
- [cnil-aipd] couvre : neuf critères, analyse présumée obligatoire à partir de deux ; page lue en extrait.
- [cnil-aipd-ia] couvre : analyse présumée nécessaire pour les systèmes à haut risque ; page lue en extrait.
:::
