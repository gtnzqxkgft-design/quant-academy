## Ils se sont fait signe {#S1}

:::presentation
Construire des tournées, c'est décider quels clients partagent un camion, et dans quel ordre. Ce chapitre présente la méthode des économies, publiée par Clarke et Wright en 1964 : on calcule ce que fait gagner chaque paire de clients, on trie, et on raccorde. Les données sont fictives. Le chapitre suivant améliore le plan obtenu.
:::

:::objectifs
- Calculer l'économie faite en réunissant deux clients.
- Construire des tournées en suivant la liste des gains.
- Respecter la charge du camion, et la durée de la journée.
- Comparer deux plans sur leur coût total.
:::

## Ce que gagnent deux voisins {#S2}

:::definition id=def-gain titre="Économie de deux clients"
Deux clients sont à $a$ et $b$ kilomètres du dépôt, et à $c$ kilomètres l'un de l'autre. Les servir dans la même tournée, au lieu de faire deux allers-retours, économise $a + b - c$ kilomètres. Ce nombre est leur **économie**.
:::

:::propriete id=prop-gain titre="Jamais de perte"
Si $c$ est le plus court chemin entre les deux clients, et que l'aller et le retour ont la même longueur, leur économie n'est jamais négative.
:::

:::demonstration de=prop-gain
Pour aller du premier client au second, on peut toujours repasser par le dépôt : ce chemin mesure $a + b$. Le plus court chemin $c$ n'est donc pas plus long : $c \leq a + b$. On en tire $a + b - c \geq 0$. Elle est nulle quand le dépôt est sur le chemin.
:::

:::exemple titre="Deux boutiques, ou deux fermes ?"
Deux boutiques sont à 3 km du dépôt, et à 1 km l'une de l'autre. Deux fermes sont à 50 km du dépôt, et à 15 km l'une de l'autre. Quelle paire réunir d'abord ?

--- solution ---

Boutiques : $3 + 3 - 1 = 5$ km. Fermes : $50 + 50 - 15 = 85$ km. On commence par les fermes, même si elles sont plus éloignées l'une de l'autre.
:::

:::attention
Dans une ville à sens uniques, l'aller et le retour n'ont pas la même longueur. Calcule alors une économie par sens.
:::

:::point id=P1 type=nombre unite="km" reponse="50"
Deux clients sont à 30 km et 40 km du dépôt. Ils sont à 20 km l'un de l'autre. Combien de kilomètres gagne-t-on en les servant dans la même tournée ?
:::

## Du plus gros gain au plus petit {#S3}

:::definition id=def-clarke titre="Méthode des économies"
La **méthode des économies** part du plan le plus long : un aller-retour par client. Elle calcule l'économie de chaque paire, trie ces économies de la plus grande à la plus petite, puis raccorde les paires dans cet ordre, chaque fois que c'est permis.
:::

:::methode titre="Quand un raccord est permis"
1. Les deux clients sont dans deux tournées différentes.
2. Chacun est au bout de sa tournée, à côté du dépôt.
3. La tournée obtenue respecte la charge du camion, et la durée de la journée.
4. Sinon, on saute la paire, et l'on passe à la suivante.
:::

:::exemple titre="Ada, Ben et Coline"
Distances au dépôt : Ada 8, Ben 10, Coline 8. Ada – Ben : 2. Ben – Coline : 8. Ada – Coline : 10. Un seul camion suffit. Quelle tournée obtient-on ?

--- solution ---

- Économies : Ada – Ben 16, Ben – Coline 10, Ada – Coline 6.
- Départ : $2 \times 26 = 52$ km.
- On raccorde Ada – Ben, puis Ben – Coline : $52 - 16 - 10 = 26$ km.
- Ada – Coline est sautée : les deux sont déjà dans la même tournée.

Le camion fait dépôt, Ada, Ben, Coline, dépôt.
:::

:::attention
La méthode ne revient jamais sur un raccord. Un gros gain pris trop tôt peut en bloquer plusieurs autres. Elle donne souvent un bon plan, sans garantir le meilleur, et l'on sait construire des cas où elle se trompe lourdement.
:::

:::point id=P2 type=nombre unite="km" reponse="100"
Les allers-retours séparés font 160 km. La méthode accepte deux raccords, qui économisent 35 km et 25 km. Combien de kilomètres restent ?
:::

## Un camion a une fin {#S4}

:::definition id=def-capacite titre="Capacité"
La **capacité** d'un camion est ce qui le remplit en premier : le poids, le volume, le nombre de places au sol, ou le temps. Pour des livraisons à domicile, c'est souvent la durée de la journée.
:::

:::exemple titre="Quatre clients, un camion de 8 palettes"
Ada attend 4 palettes, Ben 3, Coline 5, Elsa 2. Les allers-retours séparés font 66 km. Économies : Ada – Ben 16, Ben – Coline 10, Ada – Elsa 6, Ben – Elsa 6, Ada – Coline 6, Coline – Elsa 0. Que donne la méthode ?

--- solution ---

Ada – Ben : 7 palettes, accepté. Ben – Coline : 12, refusé. Elsa avec Ada ou Ben : 9, refusé. Il reste $66 - 16 = 50$ km, et trois camions. Coline et Elsa tiennent ensemble, sans gain de kilomètres : les réunir libère quand même un camion.
:::

:::python
```python
D = {'A': 8, 'B': 10, 'C': 8, 'E': 7}
P = {'A': 4, 'B': 3, 'C': 5, 'E': 2}
L = {'AB': 2, 'BC': 8, 'AC': 10,
     'AE': 9, 'BE': 11, 'CE': 15}

def plan(q):
    t = {x: x for x in D}
    km = 2 * sum(D.values())
    g = [(D[p[0]] + D[p[1]] - c, p)
         for p, c in L.items()]
    for s, (i, j) in sorted(g)[::-1]:
        a, b = t[i], t[j]
        if a == b or s <= 0:
            continue
        if sum(P[x] for x in a + b) > q:
            continue
        if i not in (a[0], a[-1]):
            continue
        if j not in (b[0], b[-1]):
            continue
        a = a if a[-1] == i else a[::-1]
        b = b if b[0] == j else b[::-1]
        for x in a + b:
            t[x] = a + b
        km = km - s
    return km, sorted(set(t.values()))

for q in (8, 10, 14):
    print(q, plan(q))
```
```sortie
8 (50, ['AB', 'C', 'E'])
10 (44, ['ABE', 'C'])
14 (34, ['CBAE'])
```
:::

:::attention
Un camion plein n'est pas une bonne tournée. On peut remplir un camion avec des clients dispersés. Regarde les kilomètres par livraison, en plus du remplissage.
:::

:::point id=P3 type=nombre unite="%" reponse="75"
Un camion de 20 palettes sert trois clients, qui attendent 5, 6 et 4 palettes. À quel pourcentage est-il rempli ?
:::

## Comparer deux plans {#S5}

:::definition id=def-cout titre="Coût d'un plan de tournées"
Le **coût d'un plan** additionne une part par camion qui sort (véhicule, chauffeur, assurance) et une part par kilomètre (carburant, pneus, entretien). Réduire les kilomètres n'agit tout de suite que sur la seconde part. Retirer un camion agit sur la première.
:::

:::exemple titre="Trois camions, ou deux ?"
Une sortie coûte 200 €, un kilomètre 1,20 €. Plan A : 3 camions, 240 km. Plan B : 2 camions, 300 km. Lequel choisir, et jusqu'à quel prix du kilomètre ?

--- solution ---

A : $600 + 288 = 888$ €. B : $400 + 360 = 760$ €. On choisit B. Il fait 60 km de plus, et il économise 200 €. Il reste gagnant tant que le kilomètre coûte moins de $200 \div 60 \approx 3{,}33$ €.
:::

:::attention
Vérifie les distances avant de vérifier le calcul. À vol d'oiseau, une rivière ou une voie ferrée ne se voit pas.
:::

:::point id=P4 type=nombre unite="€" reponse="700"
Un plan demande 2 camions à 200 € la journée, et 300 km à 1 € le kilomètre. Combien coûte-t-il ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les huit boîtes de chocolats"
À Noël, mon père porte une boîte de chocolats à huit personnes du quartier. Il rentre à la maison entre chaque visite. Ma mère a calculé : 9 kilomètres à pied, au lieu de 3. Que lui dire ?

--- solution ---

Elle lui a dessiné une belle boucle, avec des flèches. Il l'a pliée en quatre, et il l'a mise dans sa poche. Puis il a recommencé à rentrer entre chaque maison. J'ai fini par le suivre. Il revenait raconter à ma mère : « Madame Aubert a un nouveau chat. » « Les jumeaux ont perdu la même dent. » Elle est en fauteuil depuis trois ans. La boucle était juste. Elle oubliait seulement le dépôt.
:::

## Récapitulatif {#S7}

:::resume
Réunir deux clients économise a + b − c kilomètres. Pars d'un aller-retour par client, trie les économies, et raccorde les bouts tant que le camion et la journée le permettent. Le plan est bon, sans garantie. Juge-le en euros : des camions et des kilomètres, comparés au plan d'avant.
:::

:::references
- [clarke-wright-1964] couvre : la méthode des économies.
- [larson-odoni-tournees] couvre : ses qualités, et les cas où elle se trompe.
- [mit-scm-catalogue] couvre : les cours du MIT sur les chaînes logistiques, dont le transport.
:::
