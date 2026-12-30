## Cent trente pour cent {#S1}

:::presentation
Ce mail est-il indésirable ? Ce client remboursera-t-il ? On ne prédit plus un nombre, mais la chance d'une étiquette. La régression logistique est le premier modèle à essayer, et la brique de base des réseaux de neurones.
:::

:::objectifs
- Passer d'un score à une chance, et d'une chance à une cote.
- Mesurer une surprise, et entraîner le modèle avec elle.
- Trouver et lire une frontière de décision.
- Choisir un seuil, vérifier les chances, expliquer un résultat.
:::

## Du score à la chance {#S2}

:::definition id=def-sigmoide titre="Régression logistique"
On calcule un score $z = w \cdot x + b$, puis la chance d'avoir l'étiquette 1 :
$$p = \sigma(z) = \frac{1}{1 + e^{-z}}$$
La fonction $\sigma$ s'appelle la **sigmoïde**.
:::

:::propriete id=prop-cote titre="Le score est le logarithme de la cote"
$$\ln \frac{p}{1 - p} = z$$
Augmenter une mesure d'une unité multiplie donc la cote par $e^{w}$, où $w$ est son poids.
:::

:::demonstration de=prop-cote
De $p = 1/(1 + e^{-z})$, on tire $1 - p = e^{-z}/(1 + e^{-z})$. Le quotient vaut $p/(1-p) = 1/e^{-z} = e^{z}$. On prend le logarithme. Si une mesure augmente de 1, le score augmente de $w$, et la cote $e^{z}$ est multipliée par $e^{w}$.
:::

:::point id=P1 type=nombre reponse="3"
Le score vaut $0{,}2 x - 1$. Combien vaut-il pour $x = 20$ ?
:::

## La surprise {#S3}

:::definition id=def-logloss titre="Perte logarithmique"
Pour une réponse $y$ égale à 0 ou 1, et une chance annoncée $p$ :
$$L = -y \ln(p) - (1 - y) \ln(1 - p)$$
Un seul des deux termes compte : celui de ce qui est arrivé. On l'appelle aussi **entropie croisée**.
:::

:::propriete id=prop-gradient titre="Une pente toute simple"
Pour un poids $w$ et sa mesure $x$ : la dérivée de $L$ par rapport à $w$ vaut $(p - y) x$.
:::

:::demonstration de=prop-gradient
La sigmoïde a pour dérivée $\sigma'(z) = p(1 - p)$. Si $y = 1$, la dérivée de $-\ln(p)$ par rapport à $z$ vaut $-p(1-p)/p = p - 1$. Si $y = 0$, celle de $-\ln(1 - p)$ vaut $p(1-p)/(1-p) = p$. Dans les deux cas, c'est $p - y$. Comme $z$ contient $w x$, on multiplie par $x$.
:::

:::attention
Pas de formule exacte ici : le système à résoudre n'est plus linéaire. Mais la perte reste une cuvette, donc la descente trouve le fond.
:::

:::point id=P2 type=nombre reponse="4"
Chance annoncée 0,4. Réponse vraie 0. x vaut 10. Quelle est la pente ?
:::

## La frontière {#S4}

:::definition id=def-frontiere titre="Frontière de décision"
C'est l'ensemble des points où l'on hésite : $w \cdot x + b = 0$, donc $p = 1/2$. Avec deux mesures, c'est une droite. Avec trois, un plan. Le vecteur $w$ lui est perpendiculaire et pointe vers le côté « oui ».
:::

:::attention
Un poids se lit avec l'unité de sa mesure. Pour comparer deux poids, mets d'abord les colonnes à la même échelle.
:::

:::point id=P3 type=nombre reponse="40"
Le score vaut $0{,}5 x - 20$. Pour quel $x$ hésite-t-on exactement ?
:::

## S'en servir {#S5}

:::methode titre="Une classification, du début à la fin"
1. Compte les étiquettes : l'une d'elles est-elle rare ?
2. Mets les colonnes à l'échelle, entraîne le modèle.
3. Vérifie les chances : sur les clients notés 30 %, 30 % doivent rembourser.
4. Choisis le seuil avec le prix de chaque erreur.
5. Explique : ce que chaque mesure ajoute au score.
:::

:::python
```python
import numpy as np

rng = np.random.default_rng(2)
n = 400
revenu = rng.normal(0, 1, n)
retards = rng.normal(0, 1, n)
vrai_score = 1.5 * revenu - 2 * retards + 0.5
y = (rng.random(n) < 1 / (1 + np.exp(-vrai_score))).astype(int)

X = np.column_stack([np.ones(n), revenu, retards])
w = np.zeros(3)
for tour in range(301):
    p = 1 / (1 + np.exp(-X @ w))
    if tour % 100 == 0:
        perte = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
        print(tour, 'perte', round(perte, 3), 'justes', round(np.mean((p > 0.5) == y), 3))
    w = w - 0.5 * X.T @ (p - y) / n

print('poids :', np.round(w, 2))
for bas in (0.0, 0.2, 0.4, 0.6, 0.8):
    groupe = (p >= bas) & (p < bas + 0.2)
    print(f'annoncé {p[groupe].mean():.2f}  observé {y[groupe].mean():.2f}')
```
:::

Les poids retrouvés ressemblent à ceux qui ont fabriqué les données : 0,5, 1,5 et −2. Les deux dernières colonnes disent si les chances annoncées sont honnêtes.

:::point id=P4 type=nombre reponse="30"
Un modèle bien réglé donne 15 % de risque de défaut à 200 clients. Combien feront défaut, environ ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez une régression logistique »"
Score, chance, surprise, seuil.

--- solution ---

« Elle calcule un score, somme de mesures pondérées, puis l'écrase entre 0 et 1 pour en faire une chance. On l'entraîne en réduisant la surprise, par descente de gradient. La frontière est une droite, ou un plan. Je l'aime comme premier modèle : elle est rapide, ses chances se vérifient en comptant, et je peux montrer à un client ce que chaque ligne de son dossier ajoute ou enlève. »
:::

## Récapitulatif {#S7}

:::resume
- Score, puis sigmoïde : une chance.
- La surprise punit l'assurance mal placée.
- Pente : erreur fois x, comme pour la droite.
- La frontière est droite. Le seuil, c'est toi qui le choisis.
- Vérifie les chances en comptant.
:::

:::references
- [mit-6-036] couvre : classification linéaire, régression logistique. En anglais.
- [stanford-cs229] couvre : régression logistique, softmax. En anglais.
:::
