## Cinq minutes avant le départ {#S1}

:::presentation
Quand le temps manque, une règle simple donne un plan correct tout de suite. Ce chapitre en programme deux, une pour les tournées et une pour les camions, les améliore par de petits échanges, puis mesure ce qu'elles valent avec une borne. Les distances et les colis sont des exemples fictifs ; le régime de Stigler est un vrai cas.
:::

:::objectifs
- Suivre et programmer la règle du plus proche voisin.
- Raccourcir une tournée par un échange.
- Charger des camions, et compter le minimum possible.
- Mesurer l'écart d'une règle, et décider si elle suffit.
:::

## Une règle simple {#S2}

:::definition id=def-heuristique titre="Heuristique"
Une **heuristique** est une règle qui donne vite un plan possible, sans garantir qu'il est le meilleur. Elle est **gloutonne** quand elle fait à chaque étape le choix qui paraît le meilleur, sans revenir en arrière.
:::

:::methode titre="Le plus proche voisin"
1. Pars du dépôt.
2. Va à l'arrêt le plus proche pas encore visité.
3. Recommence jusqu'au dernier arrêt.
4. Rentre au dépôt.
:::

Notre tournée a cinq arrêts. Distances, en kilomètres :

| | A | B | C | D | E |
|---|---|---|---|---|---|
| Dépôt | 3 | 5 | 12 | 7 | 6 |
| A | | 2 | 9 | 4 | 5 |
| B | | | 7 | 6 | 7 |
| C | | | | 5 | 6 |
| D | | | | | 1 |

:::exemple titre="La règle au travail"
Suivre la règle depuis le dépôt.

--- solution ---

A (3), puis B (2), puis D (6), puis E (1), puis C (6), puis le retour (12). Total : 30 km. La meilleure tournée est dépôt, A, B, C, D, E, dépôt : $3 + 2 + 7 + 5 + 1 + 6 = 24$ km. Elle accepte un trajet de 7 km là où la règle en prend un de 6.
:::

:::python
```python
def voisin(d):
    t, reste = [0], set(range(1, len(d)))
    while reste:
        j = min(reste, key=lambda k: d[t[-1]][k])
        t.append(j)
        reste.remove(j)
    return t + [0]

def longueur(t, d):
    return sum(d[a][b] for a, b in zip(t, t[1:]))

d = [[0, 3, 5, 12, 7, 6], [3, 0, 2, 9, 4, 5], [5, 2, 0, 7, 6, 7],
     [12, 9, 7, 0, 5, 6], [7, 4, 6, 5, 0, 1], [6, 5, 7, 6, 1, 0]]
t = voisin(d)
print(t, longueur(t, d))
```
```sortie
[0, 1, 2, 4, 5, 3, 0] 30
```
:::

:::point id=P1 type=nombre reponse="24" unite="km"
Trois arrêts. Du dépôt : A 3 km, B 5 km, C 12 km. De A : B 2 km, C 9 km. De B : C 7 km. On suit la règle du plus proche, puis on rentre. Quelle est la longueur de la tournée ?
:::

## Améliorer par échanges {#S3}

:::definition id=def-echange titre="Échange 2-opt"
Un échange **2-opt** retourne un morceau de la tournée. Deux trajets disparaissent, deux autres apparaissent. Si le morceau va de $b$ à $u$, avec $a$ juste avant et $v$ juste après, le gain est $d(a, b) + d(u, v) - d(a, u) - d(b, v)$.
:::

:::exemple titre="De 30 à 24 km"
Améliorer la tournée dépôt, A, B, D, E, C, dépôt.

--- solution ---

**Premier échange.** On retourne D, E, C. On perd B–D (6) et C–dépôt (12). On gagne B–C (7) et D–dépôt (7). La tournée passe à 26 km.

**Second échange.** On retourne E, D. On perd C–E (6) et D–dépôt (7). On gagne C–D (5) et E–dépôt (6). La tournée passe à 24 km.

En essayant les 120 ordres, on vérifie que 24 est le minimum.
:::

:::propriete id=prop-local titre="Optimum local"
Quand aucun échange n'améliore plus, la tournée est un **optimum local** : la meilleure de son voisinage. Il peut en exister une meilleure, plus loin.
:::

Pour en sortir, on repart de plusieurs tournées différentes, ou l'on accepte parfois un échange qui allonge, de moins en moins souvent. Cette seconde méthode s'appelle le **recuit simulé**.

:::point id=P2 type=nombre reponse="4" unite="km"
Un échange retire deux trajets de 6 et 12 km, et en ajoute deux de 7 km. Combien de kilomètres gagne-t-on ?
:::

## Remplir des camions {#S4}

:::methode titre="Du plus gros au plus petit"
1. Trie les colis, du plus gros au plus petit.
2. Mets chaque colis dans le premier camion où il tient.
3. S'il ne tient nulle part, ouvre un nouveau camion.
:::

:::propriete id=prop-camions titre="Le minimum de camions"
Il faut au moins le total des tonnes divisé par la capacité, arrondi **vers le haut**. On fait le même calcul avec le volume ou le nombre de palettes. La plus grande de ces bornes est la plus utile.
:::

:::exemple titre="Six colis"
Camions de 10 tonnes. Colis : 5, 4, 4, 3, 2 et 2 tonnes.

--- solution ---

La règle : 5 et 4, puis 4, 3 et 2, puis 2. Trois camions. La borne : $20 \div 10 = 2$. En cherchant, on trouve 5, 3 et 2, puis 4, 4 et 2 : deux camions suffisent. La règle se trompe ici d'un camion.
:::

:::attention
La borne peut être trop basse. Quatre colis de 7 tonnes, dans des camions de 10, font 28 tonnes : la borne dit 3. Il en faut pourtant 4, car deux colis de 7 tonnes n'entrent pas ensemble.
:::

:::point id=P3 type=nombre reponse="3" unite="camions"
47 palettes à livrer, 20 par camion. Combien de camions faut-il, au moins ?
:::

## Assez bon ? {#S5}

:::propriete id=prop-borne-tournee titre="Une borne pour une tournée"
Dans une tournée, chaque point est touché par deux trajets. La longueur est donc au moins la moitié de la somme, sur tous les points, de leurs deux plus courts trajets.
:::

:::demonstration de=prop-borne-tournee
Additionnons, pour chaque point, les longueurs des deux trajets qui le touchent dans la tournée. Chaque trajet relie deux points : il est compté deux fois. Cette somme vaut donc deux fois la longueur. Pour chaque point, ces deux trajets font au moins autant que les deux plus courts qui partent de lui. La somme est donc au moins celle des deux plus courts, et il reste à diviser par deux.
:::

:::exemple titre="Que vaut notre règle ?"
Les deux plus courts trajets de chaque point font 8, 5, 7, 11, 5 et 6 km.

--- solution ---

Total : 42. Borne : 21 km. La règle donne 30 km : elle est au plus à 30 % du meilleur. Après les échanges, 24 km : au plus 12,5 %. Pourtant, 24 est le minimum. L'écart qui reste vient de la borne.
:::

:::attention
Un écart à la borne n'est pas une perte. C'est le **plus** que l'on puisse perdre.
:::

Un vrai cas : dans les années 1940, l'économiste George Stigler a cherché par essais le régime le moins cher. Sa règle donnait 39,93 dollars par an. Le meilleur, calculé en 1947 par la méthode du simplexe, coûtait 39,69 dollars.

:::point id=P4 type=nombre reponse="20" unite="%"
Une règle donne une tournée de 30 km. La borne est de 24 km. Quel est l'écart, en % de la tournée ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Vos chauffeurs font mieux que le logiciel »"
On te dit : « Le logiciel est en place depuis un an. Les chauffeurs ne suivent plus ses tournées, et les clients sont contents. On le débranche ? »

--- solution ---

« Pas avant d'avoir comparé. Je prends vingt journées : la tournée du logiciel, celle du chauffeur, et une borne. Si le chauffeur fait mieux, il connaît des règles qui manquent au modèle : je les lui demande, et je les ajoute. S'il fait moins bien, je lui montre le trajet, et on en parle devant la carte. Le bon outil est souvent celui qui propose, et laisse la personne corriger. Dans les deux cas, on aura appris quelque chose que le logiciel seul ne disait pas. »
:::

## Récapitulatif {#S7}

:::resume
- Une heuristique va vite, sans garantie.
- Le plus proche voisin finit par de longs trajets.
- Un échange retourne un morceau.
- Optimum local : le meilleur du voisinage.
- Camions : du plus gros au plus petit.
- L'écart à la borne est le pire possible.
:::

:::references
- [mit-15-053] couvre : le problème du voyageur de commerce, séance 17.
- [mit-15-093j] couvre : les heuristiques, séance 15.
- [histoire-regime-cambridge] couvre : la règle de Stigler et le meilleur régime.
:::
