## Un nom parmi un million {#S1}

:::presentation
Ranger, puis chercher : ces deux gestes sont partout, d'un carnet d'adresses à un carnet d'ordres. Tu vas les programmer toi-même, une fois, pour comprendre pourquoi certaines méthodes tiennent un million de lignes et d'autres non.
:::

:::objectifs
- Écrire une recherche par moitiés correcte.
- Ranger une liste par insertion, et compter le travail.
- Fusionner deux listes rangées.
- Utiliser `sorted` avec une clé, et savoir quand trier.
:::

## Chercher par moitiés {#S2}

:::definition id=def-dicho titre="Recherche dichotomique"
Dans une liste **rangée**, on regarde la case du milieu. Si la valeur y est trop petite, on garde la partie droite ; trop grande, la partie gauche. Le milieu regardé est toujours exclu. Il faut environ $\log_2 n$ regards.
:::

:::python
```python
def cherche(x, v):
    g, d = 0, len(x) - 1
    while g <= d:
        m = (g + d) // 2
        if x[m] == v:
            return m
        if x[m] < v:
            g = m + 1
        else:
            d = m - 1
    return -1

print(cherche([2, 5, 8], 8))
```
:::

:::attention
Sur une liste en désordre, la recherche peut répondre « absent » à tort, sans aucun message.
:::

:::point id=P1 type=nombre reponse="10"
Une liste rangée de 1 023 valeurs. Combien de regards au plus ?
:::

## Le tri par insertion {#S3}

:::definition id=def-insertion titre="Tri par insertion"
On garde une partie rangée à gauche. La valeur suivante recule tant que son voisin est plus grand. Il y a un échange par paire mal rangée : aucun si la liste est déjà rangée, $n(n-1)/2$ si elle est à l'envers.
:::

:::point id=P2 type=nombre reponse="3"
La partie rangée est 2, 5, 7, 9. On insère 4. Combien d'échanges ?
:::

## Le tri fusion {#S4}

:::definition id=def-fusion titre="Tri fusion"
On coupe la liste en deux, on trie chaque moitié de la même façon, puis on **fusionne** : on compare les deux premières valeurs, et on prend la plus petite. Il y a $\log_2 n$ étages, et chaque étage relit les $n$ valeurs : $n \log_2 n$.
:::

:::point id=P3 type=nombre reponse="7"
On fusionne deux paquets rangés de 4 cartes. Combien de comparaisons au plus ?
:::

## Trier dans la vraie vie {#S5}

:::definition id=def-python titre="`sorted` et `sort`"
`sorted(x)` rend une nouvelle liste rangée. `x.sort()` range `x` elle-même et rend `None`. `key=` dit ce que l'on compare, `reverse=True` renverse l'ordre. Le tri de Python est **stable** : à égalité, l'ordre de départ est gardé.
:::

:::point id=P4 type=nombre reponse="16"
Une liste de 65 535 prix est déjà rangée. Combien de regards au plus pour y chercher un prix ?
:::

## Comme un quant {#S6}

:::exemple titre="Le dernier prix connu"
À 11 h 07, quel est le dernier prix connu, dans une liste de prix rangée par heure ?

--- solution ---

On compte, par moitiés, les heures inférieures ou égales à 11 h 07. S'il y en a $k$, le dernier prix connu est à la case $k - 1$. S'il n'y en a aucune, on répond qu'on ne sait pas encore.
:::

:::methode titre="Trier ou ne pas trier ?"
1. Une seule recherche : parcours la liste.
2. Beaucoup de recherches : trie une fois, puis cherche par moitiés.
3. « Est-il dedans ? » : un ensemble suffit.
4. Le plus grand : `max`, sans tri.
5. L'ordre de départ compte : `sorted`, jamais `sort`.
:::

**Ton tour.** Range un jeu de 16 cartes par insertion, puis par fusion. Compte tes gestes.

## Récapitulatif {#S7}

:::resume
- Liste rangée : chaque regard élimine la moitié.
- Insertion : rapide si presque rangée, $n^2$ sinon.
- Fusion : $n \log n$, avec une copie.
- `sorted` avec `key` : le tri de tous les jours.
- Un tri stable garde l'ordre des égaux.
:::

:::references
- [python-tutoriel-fr] couvre : les méthodes des listes et les expressions `lambda`.
- [mit-6-100l] couvre : la recherche et le tri ; en anglais.
:::
