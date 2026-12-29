## Remonter le temps {#S1}

:::presentation
Beaucoup de contrats n'ont pas de formule : le put américain en est l'exemple le plus connu. On découpe alors le temps et le cours en une grille, et l'équation de Black-Scholes devient une suite de petites moyennes. Reste à choisir la bonne finesse : trop de hâte, et tout explose.
:::

:::objectifs
- Poser une grille en cours et en temps, avec ses bords.
- Calculer une case par le schéma explicite.
- Respecter la condition de stabilité.
- Mesurer l'erreur par rapport à la formule exacte.
:::

## La grille {#S2}

:::definition id=def-grille titre="Grille de calcul"
Les cours sont $S_i = i\,\Delta S$, pour $i$ de 0 à $M$. Le temps recule par pas de $h$ depuis l'échéance. $V_i$ est la valeur de l'option au cours $S_i$. On connaît la colonne de l'échéance et les deux bords.
:::

:::point id=P1 type=nombre reponse="101"
Cours de 0 à 250 €, par pas de 2,50 €. Combien de points, bords compris ?
:::

## Un pas en arrière {#S3}

:::propriete id=prop-schema titre="Schéma explicite"
Un pas plus tôt, la case $i$ vaut $a_i V_{i-1} + b_i V_i + c_i V_{i+1}$, avec

$$a_i = \frac{h}{2}\left(\sigma^2 i^2 - r i\right) \qquad b_i = 1 - h\left(\sigma^2 i^2 + r\right) \qquad c_i = \frac{h}{2}\left(\sigma^2 i^2 + r i\right)$$
:::

:::demonstration de=prop-schema
On remplace dans l'équation $V_{SS}$ par $\frac{V_{i+1} - 2V_i + V_{i-1}}{\Delta S^2}$, $V_S$ par $\frac{V_{i+1} - V_{i-1}}{2\,\Delta S}$, et $V_t$ par la différence entre deux dates, divisée par $h$. Comme $S_i = i\,\Delta S$, les $\Delta S$ se simplifient : $\sigma^2 S_i^2 \div \Delta S^2 = \sigma^2 i^2$. On isole la valeur la plus ancienne et on regroupe.
:::

À taux nul, chaque voisin pèse $\frac{h}{2}\sigma^2 i^2$, et le milieu le reste.

:::point id=P2 type=nombre reponse="4,6" unite=€
Cases du pas d'après : 1, 4 et 9 €. Poids : 0,3, 0,4 et 0,3. Valeur de la case, en € ?
:::

## Quand tout explose {#S4}

:::propriete id=prop-stab titre="Condition de stabilité"
Si $h \leq \frac{1}{\sigma^2 M^2 + r}$ et si $\sigma^2 \geq r$, tous les poids sont positifs et le schéma est stable. Quand $r$ est petit, on retient $h \leq \frac{1}{\sigma^2 M^2}$.
:::

:::demonstration de=prop-stab
La condition sur $h$ rend $b_i$ positif, même pour la plus grande case. Celle sur $\sigma^2$ rend $a_i$ positif dès $i = 1$. La somme des trois poids vaut $1 - rh$, donc au plus 1. Une case est alors, au plus, une moyenne de ses trois voisines : la plus grande erreur d'une colonne ne peut pas grandir.
:::

Si $\sigma^2 < r$, quelques poids $a_i$ sont négatifs près de zéro. En pratique, l'effet reste très petit, car l'option y est presque une droite.

:::point id=P3 type=nombre reponse="0,04"
$\sigma = 0{,}25$ et $M = 20$. Plus grand pas de temps permis, $\frac{1}{\sigma^2 M^2}$, en années ?
:::

## L'erreur {#S5}

:::propriete id=prop-erreur titre="Ordre de la méthode"
L'erreur est de l'ordre de $h$ en temps et de $\Delta S^2$ en cours.
:::

Comme $h$ suit le carré de la maille, l'erreur totale suit $\Delta S^2$. Mailles deux fois plus fines : quatre fois moins d'erreur, huit fois plus de calculs.

:::methode titre="Un put américain"
1. Calculer la case comme d'habitude : c'est la valeur si l'on attend.
2. La comparer à $K - S_i$, ce que rapporte l'exercice.
3. Garder le plus grand des deux.
:::

:::point id=P4 type=nombre reponse="0,03" unite=€
Erreur de 0,48 €. Mailles quatre fois plus fines, pas de temps ajusté. Nouvelle erreur, en € ?
:::

## Comme un quant {#S6}

Un call sur trois grilles stables, puis sur une grille instable, et enfin un put américain :

```python
import numpy as np
K, r, v, T, H = 100, 0.05, 0.2, 1, 200
def grille(M, n, put=False):
    h, i = T / n, np.arange(1, M)
    s = np.linspace(0, H, M + 1)
    q, e = v * v * i * i, -1 if put else 1
    a = h / 2 * (q - r * i)
    b = 1 - h * (q + r)
    c = h / 2 * (q + r * i)
    fin = np.maximum(e * (s - K), 0)
    V = fin.copy()
    for j in range(1, n + 1):
        V[1:-1] = (a * V[:-2] + b * V[1:-1]
                   + c * V[2:])
        if put:
            V = np.maximum(V, fin)
        else:
            V[-1] = H - K * np.exp(-r * j * h)
    return V
for M, n in ((20, 20), (40, 80), (80, 320)):
    x = grille(M, n)[M // 2]
    print(M, 'mailles,', n, 'pas :',
          round(x, 3),
          ', erreur', round(x - 10.451, 3))
print('80 mailles, 100 pas, plus grande',
      'valeur : %.0e' % grille(80, 100).max())
print('put américain :',
      round(grille(80, 320, True)[40], 2),
      ', européen : 5.57')
```

La formule exacte donne 10,451 € pour le call. L'erreur est divisée par quatre environ à chaque fois. Avec trop peu de pas, les valeurs deviennent absurdes. Le put américain vaut plus que l'européen : le droit d'exercer plus tôt a un prix.

:::exemple titre="« Grille, arbre ou simulation ? »"
On te décrit un contrat et l'on te demande quelle méthode tu choisirais.

--- solution ---

Une ou deux actions, exercice à tout moment : la grille, qui recule dans le temps et connaît donc la valeur d'attendre. Paiement qui dépend du chemin, ou nombreuses actions : la simulation. L'arbre rend le même service que la grille explicite, avec moins de réglages. Dans tous les cas, je commence par un call, dont je connais le prix exact.
:::

## Récapitulatif {#S7}

:::resume
- On part de l'échéance et l'on recule.
- Une case = moyenne pondérée de trois cases.
- Stable si $h \leq \frac{1}{\sigma^2 M^2}$, environ.
- Maille divisée par 2 : erreur par 4, calculs par 8.
- Put américain : attendre ou exercer, case par case.
:::

:::references
- [hull-options] couvre : les différences finies ; ouvrage non ouvert.
- [mit-18-s096] couvre : l'équation de Black-Scholes ; en anglais, cours avancé.
- [mit-18-330] couvre : les méthodes numériques ; en anglais.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::
