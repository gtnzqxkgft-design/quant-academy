## La plus calme, toute seule ? {#S1}

:::presentation
Troisième projet : un programme qui répartit ton argent entre plusieurs actions pour secouer le moins possible. Tu lui ajoutes des garde-fous, puis tu le confrontes à une année qu'il n'a jamais vue.
:::

:::objectifs
- Mesurer la volatilité d'un portefeuille avec ses covariances.
- Calculer les poids de variance minimale.
- Ajouter un plafond et comprendre ce qu'il coûte.
- Juger le résultat sur une période neuve, face à des poids égaux.
:::

:::attention
Orvane, Lumo et tous les nombres de ce chapitre sont inventés. Rien ici n'est un conseil d'achat.
:::

## Le risque de l'ensemble {#S2}

:::definition id=def-variance titre="Variance d'un portefeuille"
$\sigma_p^2 = w^{T} \Sigma \, w = \sum_i \sum_j w_i w_j \, \sigma_{ij}$, où $\Sigma$ est la matrice des covariances et $w$ le vecteur des poids.
:::

:::point id=P1 type=nombre reponse="10" unite=%
Deux actions sans lien, de variances 100 et 300 (en % au carré), moitié-moitié. Volatilité, en % ?
:::

## Le fond de la cuvette {#S3}

:::propriete id=prop-calme titre="Portefeuille de variance minimale"
Parmi les poids de somme 1, la variance est minimale pour $w = \dfrac{\Sigma^{-1} \mathbf{1}}{\mathbf{1}^{T} \Sigma^{-1} \mathbf{1}}$, si $\Sigma$ est inversible.
:::

:::demonstration de=prop-calme
On minimise $w^{T} \Sigma \, w$ sous la contrainte $\mathbf{1}^{T} w = 1$. Le multiplicateur de Lagrange donne $2 \Sigma \, w = \lambda \mathbf{1}$, donc $w = \dfrac{\lambda}{2} \Sigma^{-1} \mathbf{1}$. La contrainte fixe $\lambda$. Comme $\Sigma$ est définie positive, ce point est bien un minimum.
:::

:::point id=P2 type=nombre reponse="80" unite=%
Deux actions sans lien. Variance de A : 5. Variance de B : 20. Part de A la plus calme, en % ?
:::

## Un plafond pour chacun {#S4}

:::definition id=def-calme titre="Les règles du portefeuille"
- Le total des poids fait 100 %.
- Aucun poids ne dépasse le plafond.
- Aucun poids négatif, si la vente à découvert est interdite.
:::

:::point id=P3 type=nombre reponse="35" unite=%
Poids : 60 %, 20 %, 20 %. Plafond : 30 %. Le surplus se partage à égalité entre les deux autres. Leur part, en %, avant un second contrôle ?
:::

Ici, les deux autres dépassent à leur tour. Avec trois titres, un plafond de 30 % est impossible à tenir : $3 \times 30 = 90$. Vérifie-le avant de lancer la boucle.

## L'année neuve {#S5}

Le programme assemblé : cinq actions fabriquées, une année pour apprendre, une année pour juger.

:::python
```python
import numpy as np

g = np.random.default_rng(4)
m = g.normal(0, 0.008, 500)
v = [0.006, 0.009, 0.012, 0.016, 0.02]
b = [0.6, 0.8, 1, 1.2, 1.5]
r = np.array([b[i] * m
              + g.normal(0, v[i], 500)
              for i in range(5)]).T

def an(x):
    return round(100 * x.std() * 252**0.5, 1)

c = np.cov(r[:250].T)
w = np.linalg.solve(c, np.ones(5))
w = w / w.sum()
print('poids', w.round(2))
print('promis ', an(r[:250] @ w), '%')
print('obtenu ', an(r[250:] @ w), '%')
print('égaux  ', an(r[250:].mean(axis=1)), '%')
```
:::

Remplace les deux `250` de l'apprentissage par `10` : la promesse devient très belle, et la réalité beaucoup moins.

:::point id=P4 type=nombre reponse="50" unite=%
Promesse : 8 % de volatilité. Année neuve : 12 %. Dépassement, en % de la promesse ?
:::

## Comme un quant {#S6}

:::exemple titre="« Votre portefeuille a-t-il battu les poids égaux ? »"
Une question d'entretien.

--- solution ---

En volatilité, oui : quatre années neuves sur cinq, d'environ deux points. En rendement, je ne peux rien affirmer, l'écart est plus petit que le hasard. J'ai plafonné chaque titre à 20 %, parce que sans plafond un seul prenait la moitié. Et les échanges coûtent 0,2 % par an, que j'ai retirés.
:::

## Récapitulatif {#S7}

:::resume
- Poids au carré, covariances comptées deux fois.
- Le plus calme : l'inverse de la matrice, ramené à 100 %.
- Un plafond contre les erreurs d'estimation.
- Juger sur une année neuve, face à des poids égaux.
:::

:::references
- [mit-18-s096] couvre : théorie du portefeuille ; en anglais.
- [numpy-debutants] couvre : produits de matrices et résolution ; en anglais.
:::
