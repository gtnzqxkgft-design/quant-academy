## 55 % de chances {#S1}

:::presentation
Un marché monte ou baisse, un client rembourse ou non : souvent, la réponse est un oui ou un non. Tu connais déjà la régression logistique. Ici, tu t'en sers pour décider avec de l'argent : lire une cote, fixer un seuil, juger un modèle qui cherche un événement rare, et vérifier que ses chances disent vrai. Les chiffres sont inventés.
:::

:::objectifs
- Passer d'une chance à une cote, et lire un poids.
- Calculer un seuil à partir du gain et de la perte.
- Juger un modèle qui cherche un événement rare.
- Vérifier et corriger les chances annoncées, puis choisir une mise.
:::

## De la cote à la chance {#S2}

:::definition id=def-cote titre="Cote et score"
Si un événement a une chance $p$, sa cote vaut $\frac{p}{1 - p}$, et son score $z = \ln \frac{p}{1 - p}$. Dans l'autre sens, $p = \frac{1}{1 + e^{-z}}$.
:::

:::propriete id=prop-cote titre="Lire un poids"
Dans une régression logistique $z = b + w x$, une unité de plus sur $x$ multiplie la cote par $e^{w}$, quel que soit le point de départ.
:::

:::demonstration de=prop-cote
La cote vaut $e^{z} = e^{b + w x}$. En $x + 1$, elle vaut $e^{b + w x + w} = e^{b + w x} \times e^{w}$. Le rapport des deux ne dépend ni de $x$, ni de $b$.
:::

:::point id=P1 type=nombre reponse="3"
Un événement a 75 % de chances d'arriver. Combien vaut sa cote ?
:::

## Décider avec de l'argent {#S3}

:::propriete id=prop-seuil titre="Le seuil d'équilibre"
Un pari rapporte $g$ s'il réussit et coûte $l$ sinon. Il gagne de l'argent en moyenne dès que la chance de réussite dépasse $\frac{l}{g + l}$.
:::

:::demonstration de=prop-seuil
Le gain moyen vaut $p g - (1 - p) l = p (g + l) - l$. Il est positif exactement quand $p > \frac{l}{g + l}$.
:::

:::point id=P2 type=nombre reponse="0.4"
Un pari gagne 3 % s'il réussit et perd 2 % sinon. À partir de quelle chance de réussite rapporte-t-il de l'argent en moyenne ?
:::

## Chercher un événement rare {#S4}

:::definition id=def-aire titre="L'aire sous la courbe ROC"
Pour chaque seuil, on place un point : la part de fausses alertes parmi les jours calmes, et la part des chutes annoncées. L'aire sous la courbe obtenue est la chance qu'une chute, prise au hasard, ait un score plus haut qu'un jour calme, pris au hasard.
:::

Fabriquons des jours où une forte chute arrive environ 6 fois sur 100. Réduire ses positions coûte 1, et évite une perte de 10 si la chute arrive.

:::python
```python
import numpy as np

g = np.random.default_rng(5)

def jours(n):
    x = np.column_stack([np.ones(n), g.normal(size=(n, 2))])
    p = 1 / (1 + np.exp(-(x @ [-3.2, 0.9, 0.5])))
    return x, (g.random(n) < p).astype(int)

xa, ya = jours(5000)
xn, yn = jours(20000)

w = np.zeros(3)                                    # régression logistique
for _ in range(25):
    p = 1 / (1 + np.exp(-(xa @ w)))
    h = xa.T @ (xa * (p * (1 - p))[:, None])
    w = w - np.linalg.solve(h, xa.T @ (p - ya))
p = 1 / (1 + np.exp(-(xn @ w)))
print('poids :', w.round(2), ' chutes :', yn.sum(), 'sur', len(yn))

rangs = np.empty(len(p))
rangs[np.argsort(p)] = np.arange(1, len(p) + 1)
n1, n0 = yn.sum(), (1 - yn).sum()
print('aire :', round((rangs[yn == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0), 3))

print('seuil  alertes  justes  chutes vues    gain')
for s in (0.5, 0.2, 0.1, 0.05, 0.0):
    a = p >= s
    vraies = (a & (yn == 1)).sum()
    print(f'{s:5.2f} {a.sum():8d} {vraies / max(a.sum(), 1):7.0%} '
          f'{vraies / n1:12.0%} {10 * vraies - a.sum():7d}')

print('annoncé   arrivé')
bords = np.quantile(p, [0, 0.5, 0.8, 0.95, 1])
for bas, haut in zip(bords, bords[1:]):
    m = (p >= bas) & (p <= haut)
    print(f'{p[m].mean():7.1%} {yn[m].mean():8.1%}')
```
:::

Le calcul donne un seuil de $1 / 10$, et le tableau le confirme : le gain est le plus haut à 0,10. À ce seuil, quatre alertes sur cinq sont fausses, et pourtant le modèle rapporte. À 0,50, il a souvent raison, mais il ne voit presque rien.

Les dernières lignes vérifient ses chances. Quand il annonce 5,5 %, cela arrive 5,5 % des fois. Dans le groupe le plus risqué, il annonce 25,6 %, et il arrive 28,4 % : l'ordre est bon, le réglage aussi.

:::point id=P3 type=nombre reponse="0.25"
Un modèle a donné 9 alertes justes, sur 10 chutes. Il a aussi donné 27 fausses alertes. Quand il sonne, quelle est la chance que ce soit vrai ?
:::

## Dire 60 % et avoir raison 60 fois {#S5}

:::definition id=def-calage titre="Un modèle bien réglé"
Parmi tous les jours où le modèle annonce une chance $p$, l'événement arrive une part $p$ des fois. On dit aussi qu'il est calibré.
:::

:::methode titre="Vérifier et corriger"
1. **Groupe** les jours par chance annoncée : autour de 50 %, de 60 %, de 70 %…
2. **Compte** dans chaque groupe la part des fois où l'événement est arrivé.
3. **Compare** avec l'erreur du hasard, $\sqrt{p(1 - p) / n}$.
4. **Corrige** sur une autre période que celle de l'apprentissage, sans changer l'ordre.
:::

:::point id=P4 type=nombre reponse="7"
Un modèle a annoncé 65 % de hausse pendant 200 jours. Il y a eu 116 hausses. De combien de points s'est-il trop avancé ?
:::

## Comme un quant {#S6}

:::exemple titre="« Un modèle pour couper le risque »"
« Votre modèle annonce les fortes chutes. Que faites-vous de lui ? » Que réponds-tu ?

--- solution ---

« Je commence par les coûts. Réduire mes positions coûte environ 1 en frais et en hausses manquées. Une chute coûte 10. Mon seuil est donc autour de 10 %, pas de 50 %.

Ensuite, je regarde les alertes : à ce seuil, combien sont justes ? Une sur cinq me suffit, puisque chacune évite dix fois ce qu'elle coûte.

Je vérifie que ses 10 % arrivent bien une fois sur dix, sur une période qu'il n'a pas vue. Sinon, je corrige ses annonces.

Enfin, je n'agis pas en tout ou rien. Je réduis d'autant plus que la chance annoncée est haute. Et je compare le tout à une règle simple : réduire quand le marché vient de beaucoup bouger. »
:::

## Récapitulatif {#S7}

:::resume
- Cote : chance pour, sur chance contre.
- Un poids de 0,7 double la cote.
- Seuil : perte sur gain plus perte.
- Rare : regarde la part d'alertes justes.
- L'aire juge l'ordre, pas les chances.
- Vérifie ce que valent ses « 90 % ».
- Mise la moitié de Kelly, ou moins.
:::

:::references
- [stanford-cs229] couvre : la régression logistique et sa perte. En anglais.
- [mit-18-05] couvre : la cote et la mise à jour d'une chance. En anglais.
:::
