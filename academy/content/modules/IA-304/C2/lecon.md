## Douze rapports, une question {#S1}

:::presentation
Un analyste pose des questions précises à des documents presque identiques. Un assistant utile choisit le bon rapport, réunit les pages nécessaires, calcule à part, et sait dire que la réponse n'est pas là.
:::

:::objectifs
- Filtrer par société, année et type de document.
- Découper une question en nombres à trouver.
- Reconnaître une question sans réponse.
- Compter les réponses fausses à part des refus.
:::

## Le bon document d'abord {#S2}

:::definition id=def-etiquette titre="Les étiquettes d'un passage"
Chaque passage garde sa **société**, son **année**, son **type** et sa **page**. On filtre d'abord avec les étiquettes, puis on cherche par le sens et par les mots.
:::

:::point id=P1 type=nombre reponse="1"
Tu as les rapports annuels de 3 sociétés sur 4 années. On demande les ventes d'une société, une année donnée. Combien de rapports de cette année-là faut-il garder ?
:::

## Réunir plusieurs passages {#S3}

:::methode titre="Une question à plusieurs nombres"
1. Écris la liste des nombres nécessaires.
2. Cherche chacun dans son rapport, avec sa page.
3. Contrôle les unités et les années.
4. Calcule en Python.
5. Écris une phrase courte, avec toutes les pages.
:::

:::point id=P2 type=nombre reponse="5" unite="%"
Les ventes passent de 600 à 630 M€. De combien de % augmentent-elles ?
:::

:::python
```python
passages = [
    {'societe': 'Orvel', 'annee': 2024, 'page': 40, 'nom': 'ventes', 'valeur': 280},
    {'societe': 'Orvel', 'annee': 2025, 'page': 41, 'nom': 'ventes', 'valeur': 300},
    {'societe': 'Orvel', 'annee': 2025, 'page': 61, 'nom': 'dettes', 'valeur': 90},
    {'societe': 'Tamis', 'annee': 2025, 'page': 38, 'nom': 'ventes', 'valeur': 100},
    {'societe': 'Tamis', 'annee': 2025, 'page': 48, 'nom': 'dettes', 'valeur': 80},
]


def trouver(societe, annee, nom):
    for p in passages:
        if (p['societe'], p['annee'], p['nom']) == (societe, annee, nom):
            return p
    return None


def ratio(societe, annee):
    d, v = trouver(societe, annee, 'dettes'), trouver(societe, annee, 'ventes')
    if d is None or v is None:
        return f'{societe} {annee} : le rapport ne le dit pas'
    part = round(100 * d['valeur'] / v['valeur'])
    return f"{societe} {annee} : {part} % [p. {d['page']} et p. {v['page']}]"


print(ratio('Orvel', 2025))
print(ratio('Tamis', 2025))
print(ratio('Orvel', 2024))
print(ratio('Orvel', 2028))
```
:::

Le programme répond deux fois, et refuse deux fois. Pour 2024, la dette manque ; 2028 n'existe pas encore.

## La réponse n'y est pas {#S4}

:::definition id=def-refus titre="Un refus utile"
Il dit trois choses : je ne trouve pas, voici où j'ai cherché, voici le passage le plus proche. Il ne comble jamais le vide avec une estimation.
:::

:::point id=P3 type=nombre reponse="3"
Trois questions sur un rapport de 2026 : 1. les ventes de 2025 ; 2. les dettes de 2025 ; 3. le bénéfice de 2028. Laquelle ne peut pas avoir de réponse certaine ?
:::

## Faux, ou refus ? {#S5}

:::attention
Un seul taux cache deux erreurs très différentes. Compte à part les réponses **justes**, les **refus** et les réponses **fausses**. Donne un prix à chacun, puis compare les systèmes en euros.
:::

:::point id=P4 type=nombre reponse="10" unite="%"
Un assistant reçoit 80 questions. Il en refuse 20 et donne 6 réponses fausses. Parmi les réponses qu'il donne, quelle part est fausse ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre assistant répond-il bien ? »"
Trois nombres, une cause, une réparation.

--- solution ---

« Sur cent questions d'analystes, soixante-dix réponses justes, vingt-cinq refus, cinq fausses. Vingt questions étaient sans réponse dans les rapports, exprès. Au début, il y avait quinze réponses fausses : onze venaient du rapport d'une autre société. J'ai ajouté un filtre sur la société et l'année. Une réponse fausse nous coûte dix fois un refus : je préfère qu'il dise non. »
:::

## Récapitulatif {#S7}

:::resume
- Société, année, type : on filtre avant de chercher.
- Une question se découpe en nombres à trouver.
- Une page citée doit prouver la phrase.
- Refuser, c'est dire où l'on a cherché.
- Justes, refus, fausses : trois nombres, trois prix.
:::

:::references
- [financebench-2023] couvre : en 2023, un modèle relié à une recherche se trompait ou refusait sur 81 % de 150 questions financières ; article lu en extrait. En anglais.
- [stanford-ir-livre] couvre : recherche par mots et par ressemblance. En anglais.
:::
