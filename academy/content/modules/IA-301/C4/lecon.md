## Deux archers {#S1}

:::presentation
Un modèle trop simple rate toujours de la même façon. Un modèle trop libre change d'avis à chaque nouvel exemple. Entre les deux, il y a un réglage à trouver, et un frein pour y arriver.
:::

:::objectifs
- Découper une erreur en biais, variance et bruit.
- Freiner les poids avec ridge, et choisir les colonnes avec lasso.
- Lire des courbes pour savoir quoi changer.
- Choisir la force du frein sans toucher au test.
:::

## Biais et variance {#S2}

:::definition id=def-biais titre="Biais, variance, bruit"
On imagine que l'on entraîne le modèle un grand nombre de fois, sur d'autres exemples tirés de la même façon. Pour un cas fixé, le **biais** est l'écart entre sa réponse moyenne et la vraie moyenne. La **variance** mesure l'éparpillement de ses réponses. Le **bruit** est ce que nos colonnes n'expliquent pas.
:::

:::propriete id=prop-decoupe titre="Le découpage de l'erreur"
Si $y = f(x) + \varepsilon$, avec un bruit de moyenne nulle et de variance $\sigma^2$, l'erreur quadratique attendue d'un modèle $\hat{f}$ vaut
$$E[(y - \hat{f}(x))^2] = (E[\hat{f}(x)] - f(x))^2 + V(\hat{f}(x)) + \sigma^2$$
:::

:::demonstration de=prop-decoupe
On note $m = E[\hat{f}(x)]$. On écrit $y - \hat{f} = \varepsilon + (f - m) + (m - \hat{f})$, puis on développe le carré. Le bruit est indépendant de $\hat{f}$ et de moyenne nulle : ses produits avec les autres termes ont une espérance nulle. De même, $E[m - \hat{f}] = 0$ et $f - m$ est constant : ce produit disparaît aussi. Il reste les trois carrés : $\sigma^2$, le biais au carré et la variance.
:::

:::point id=P1 type=nombre reponse="15"
Biais 3, variance 4, bruit 2. Quelle est l'erreur attendue ?
:::

## Freiner les poids {#S3}

:::propriete id=prop-ridge titre="Ridge a une formule exacte"
On minimise $\lVert X w - y \rVert^2 + k \lVert w \rVert^2$, avec $k > 0$. La solution est unique :
$$w = (X^T X + k I)^{-1} X^T y$$
:::

:::demonstration de=prop-ridge
Le gradient vaut $2 X^T (X w - y) + 2 k w$. Il s'annule quand $(X^T X + k I) w = X^T y$. Pour tout $w$ non nul, $w^T (X^T X + k I) w = \lVert X w \rVert^2 + k \lVert w \rVert^2$ est strictement positif : la matrice est donc inversible, même si des colonnes se répètent.
:::

:::attention
Mets les colonnes à l'échelle avant de freiner. Ne freine pas la constante.
:::

:::point id=P2 type=nombre reponse="23"
L'erreur vaut 5, le frein 2, le poids 3. Quelle est la perte ridge totale ?
:::

## Choisir les colonnes {#S4}

:::definition id=def-lasso titre="Lasso"
On remplace la somme des carrés des poids par la somme de leurs **valeurs absolues**. Il n'y a plus de formule exacte en général, mais certains poids deviennent exactement nuls : le modèle choisit ses colonnes.
:::

:::exemple titre="Pourquoi zéro, exactement"
On minimise $\frac{1}{2}(w - 5)^2 + k |w|$ pour un seul poids.

--- solution ---

Pour $w > 0$, la pente vaut $w - 5 + k$ : elle s'annule en $w = 5 - k$, ce qui n'est possible que si $k < 5$. Si $k \geq 5$, la perte augmente dès que l'on s'éloigne de zéro, d'un côté comme de l'autre. Le minimum est donc exactement en $w = 0$.
:::

:::point id=P3 type=nombre reponse="3"
Un poids vaut 5 sans frein. Lasso lui enlève 2, vers zéro. Que reste-t-il ?
:::

## Lire les courbes {#S5}

:::methode titre="Soigner un modèle"
1. Compare l'erreur d'apprentissage avec le plancher : est-elle haute ? Donne plus de souplesse.
2. Compare les deux erreurs : y a-t-il un grand écart ? Freine, ou ajoute des exemples.
3. Essaie des freins de dix en dix, puis affine.
4. Choisis sur la validation. À égalité, prends le plus freiné.
5. Quand le nombre d'exemples change, recommence.
:::

:::python
```python
import numpy as np

rng = np.random.default_rng(1)

def exemples(n):
    x = rng.uniform(-1, 1, n)
    y = np.sin(3 * x) + rng.normal(0, 0.3, n)
    return np.column_stack([x ** d for d in range(1, 11)]), y

X, y = exemples(20)
Xv, yv = exemples(500)
moyenne, largeur, base = X.mean(axis=0), X.std(axis=0), y.mean()
Z, Zv = (X - moyenne) / largeur, (Xv - moyenne) / largeur

print('  frein  appris  validation  plus grand poids')
for k in (1e-6, 0.001, 0.1, 1, 10, 1000):
    w = np.linalg.solve(Z.T @ Z + k * np.eye(10), Z.T @ (y - base))
    a = np.mean((Z @ w + base - y) ** 2)
    v = np.mean((Zv @ w + base - yv) ** 2)
    print(f'{k:7g}  {a:6.3f}  {v:10.3f}  {abs(w).max():10.2f}')
```
:::

Lis les colonnes de haut en bas. L'erreur apprise monte toujours. La validation descend, puis remonte. Et regarde le plus grand poids fondre.

:::point id=P4 type=nombre reponse="12"
Erreur d'apprentissage 6, erreur de validation 18. Quel est l'écart ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment évitez-vous le surapprentissage ? »"
D'abord mesurer, ensuite freiner.

--- solution ---

« Je regarde deux erreurs : sur les exemples appris, et sur d'autres. Si l'écart est grand, je freine. Ridge rapetisse tous les poids, lasso en met certains à zéro. J'essaie des freins de dix en dix et je garde celui qui donne la plus petite erreur de validation. J'ai aussi deux autres leviers : plus d'exemples, ou un entraînement plus court. Le test, lui, ne sert qu'à la fin. »
:::

## Récapitulatif {#S7}

:::resume
- Biais : toujours du même côté. Variance : jamais pareil.
- Le bruit reste.
- Ridge rapetisse, lasso met à zéro.
- Colonnes à l'échelle avant de freiner.
- Le frein se choisit sur la validation.
:::

:::references
- [mit-6-036] couvre : régularisation, surapprentissage. En anglais.
- [stanford-cs229] couvre : biais et variance, choix d'un modèle. En anglais.
:::
