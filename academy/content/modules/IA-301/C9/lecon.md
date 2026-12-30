## Trois cents pièces {#S1}

:::presentation
Ici, personne ne donne la réponse. Tu vas regrouper ce qui se ressemble avec les k-moyennes, et résumer cent colonnes en quelques-unes avec l'ACP. Puis apprendre à ne pas croire tout ce que ces outils racontent.
:::

:::objectifs
- Programmer les k-moyennes.
- Choisir un nombre de groupes, et le défendre.
- Réduire le nombre de colonnes par une ACP.
- Interpréter des groupes et des composantes, sans en inventer.
:::

## Faire des groupes {#S2}

:::definition id=def-kmoyennes titre="k-moyennes"
On place $k$ centres. On répète deux gestes : chaque point rejoint le centre le plus proche, puis chaque centre va à la moyenne de son groupe. On s'arrête quand plus rien ne change.
:::

:::propriete id=prop-moyenne titre="La moyenne est le meilleur centre"
Pour des points $x_1, \dots, x_n$, la somme $\sum_i \lVert x_i - c \rVert^2$ est minimale quand $c$ est leur moyenne $\bar{x}$.
:::

:::demonstration de=prop-moyenne
On écrit $x_i - c = (x_i - \bar{x}) + (\bar{x} - c)$ et on développe. La somme des $x_i - \bar{x}$ est nulle : le terme croisé disparaît. Il reste $\sum_i \lVert x_i - \bar{x} \rVert^2 + n \lVert \bar{x} - c \rVert^2$. Le second morceau est nul seulement si $c = \bar{x}$.
:::

:::propriete id=prop-arret titre="L'algorithme s'arrête toujours"
À chaque geste, l'inertie baisse ou reste égale. Comme il existe un nombre fini de façons de ranger les points, l'algorithme finit par s'arrêter.
:::

:::demonstration de=prop-arret
Ranger un point chez un centre plus proche fait baisser sa distance. Déplacer un centre à la moyenne fait baisser le total du groupe, d'après la propriété précédente. L'inertie ne remonte donc jamais. Si elle ne baisse plus, le rangement ne change plus, à condition de garder le même centre en cas d'égalité.
:::

:::attention
Il s'arrête, mais pas toujours au meilleur endroit. On relance avec d'autres départs, et on garde la plus petite inertie.
:::

:::point id=P1 type=nombre reponse="6"
Un groupe contient les points 3, 4 et 11. Où est son centre ?
:::

## Combien de groupes ? {#S3}

:::definition id=def-inertie titre="Inertie"
C'est la somme des carrés des distances entre chaque point et le centre de son groupe. Elle baisse quand on ajoute des groupes, et devient nulle avec un groupe par point.
:::

:::methode titre="Choisir k"
1. Mets les colonnes à l'échelle.
2. Pour chaque k de 1 à 10, relance vingt fois et garde la plus petite inertie.
3. Trace la courbe, cherche le coude.
4. Vérifie sur une autre moitié du fichier que les groupes reviennent.
5. Essaie de nommer chaque groupe.
:::

:::python
```python
import numpy as np

rng = np.random.default_rng(4)
vrais = np.array([[0, 0], [4, 1], [1, 5]])
X = np.vstack([c + rng.normal(0, 0.8, (60, 2)) for c in vrais])

def kmoyennes(X, k):
    C = X[rng.choice(len(X), k, replace=False)]
    while True:
        d = ((X[:, None] - C) ** 2).sum(axis=2)
        g = d.argmin(axis=1)
        N = np.array([X[g == j].mean(axis=0) if np.any(g == j) else C[j] for j in range(k)])
        if np.allclose(N, C):
            return d.min(axis=1).sum(), C
        C = N

for k in range(1, 7):
    essais = [kmoyennes(X, k)[0] for r in range(20)]
    print(f'k = {k}   meilleure inertie {min(essais):6.0f}   pire essai {max(essais):6.0f}')

C = min((kmoyennes(X, 3) for r in range(20)), key=lambda e: e[0])[1]
print('centres trouvés :', sorted((round(float(a), 1), round(float(b), 1)) for a, b in C))
```
:::

L'inertie s'effondre jusqu'à trois, puis descend à peine. Et les trois centres trouvés sont tout près des vrais : (0 ; 0), (1 ; 5) et (4 ; 1).

:::point id=P2 type=nombre reponse="21"
Trois points sont à 1, 2 et 4 de leur centre. Quelle est l'inertie ?
:::

## Résumer les colonnes {#S4}

:::definition id=def-acp titre="Analyse en composantes principales"
On centre les colonnes. La **première composante** est la direction où les points sont le plus étalés. La suivante est la plus étalée parmi les directions perpendiculaires à la première, et ainsi de suite. Chaque composante est un mélange des colonnes d'origine.
:::

:::propriete id=prop-acp titre="Ce sont des vecteurs propres"
Soit $S$ la matrice de covariance. La variance dans la direction $u$, avec $\lVert u \rVert = 1$, vaut $u^T S u$. Elle est maximale pour le vecteur propre de $S$ associé à la plus grande valeur propre, et elle vaut alors cette valeur propre.
:::

:::demonstration de=prop-acp
$S$ est symétrique : elle possède une base de vecteurs propres perpendiculaires $e_1, \dots, e_p$, de valeurs propres $l_1 \geq \dots \geq l_p$. On écrit $u = \sum_j a_j e_j$, avec $\sum_j a_j^2 = 1$. Alors $u^T S u = \sum_j l_j a_j^2$ : c'est une moyenne pondérée des $l_j$. Elle ne dépasse pas $l_1$, et l'atteint pour $u = e_1$.
:::

:::attention
L'ACP ne connaît pas la réponse. La direction la plus étalée n'est pas toujours la plus utile pour prédire.
:::

:::point id=P3 type=nombre reponse="75" unite="%"
Les variances des composantes sont 9, 2 et 1. Quelle part garde la première ?
:::

## Interpréter {#S5}

:::exemple titre="Lire une composante"
Notes d'élèves. Première composante : maths 0,6, physique 0,6, chimie 0,5, sport 0,1.

--- solution ---

Les trois matières scientifiques ont des poids forts et de même signe. Le sport compte à peine. Cette composante est haute quand un élève est bon dans les trois : on peut l'appeler « niveau en sciences ». Le nom est une interprétation. Il faut le vérifier avec quelques élèves que l'on connaît.
:::

:::attention
Les k-moyennes rendent toujours k groupes, même sur du hasard. Un groupe mérite un nom s'il revient sur d'autres données, et s'il sert à décider.
:::

:::point id=P4 type=nombre reponse="20" unite="%"
Les variances des composantes sont 5, 3 et 2. Tu en gardes deux. Quelle part perds-tu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Segmentez nos clients »"
La question avant l'algorithme.

--- solution ---

« Je demanderais d'abord ce que vous ferez de ces segments : une offre différente, un service différent ? Cela décide des colonnes à utiliser. Ensuite, je les mets à l'échelle, je lance des k-moyennes pour plusieurs k, et je regarde le coude. Je vérifie que les groupes reviennent sur une autre moitié des clients. Puis je les présente à ceux qui connaissent les clients : s'ils ne les reconnaissent pas, je recommence. »
:::

## Récapitulatif {#S7}

:::resume
- Ranger, déplacer, recommencer.
- Plusieurs départs, la plus petite inertie.
- Chercher le coude, puis un nom.
- L'ACP garde les directions les plus étalées.
- Elle ne connaît pas la réponse.
- Un groupe se vérifie sur d'autres données.
:::

:::references
- [stanford-cs229] couvre : k-moyennes, analyse en composantes principales. En anglais.
- [mit-6-036] couvre : regroupement. En anglais.
:::
