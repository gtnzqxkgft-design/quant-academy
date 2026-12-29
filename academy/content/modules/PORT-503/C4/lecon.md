## D'où vient l'avance ? {#S1}

:::presentation
Un fonds bat son indice. A-t-il choisi les bons secteurs, ou les bons titres ? L'attribution de Brinson répond avec des additions et des multiplications. C'est un tableau que l'on voit dans presque tous les rapports de gestion.
:::

:::objectifs
- Calculer l'effet d'allocation, secteur par secteur.
- Calculer l'effet de sélection et l'interaction.
- Vérifier que leur somme donne l'avance du fonds.
- Savoir ce qui change sur plusieurs périodes.
:::

## Choisir les secteurs {#S2}

:::definition id=def-allocation titre="Effet d'allocation"
Pour chaque secteur $i$ : poids $w_i$ dans le fonds, $W_i$ dans l'indice, rendement $B_i$ du secteur, rendement $B$ de l'indice entier.

$$A_i = (w_i - W_i)(B_i - B)$$

Positif si l'on charge un secteur qui bat l'ensemble, ou si l'on allège un secteur qui fait moins bien.
:::

:::point id=P1 type=nombre reponse="0,5"
Poids du secteur : 30 % dans le fonds, 20 % dans l'indice. Secteur : 14 %. Indice entier : 9 %. Effet d'allocation, en points ?
:::

## Choisir les titres {#S3}

:::definition id=def-selection titre="Effet de sélection"
Avec $R_i$ le rendement des titres choisis par le gérant dans le secteur $i$ :

$$S_i = W_i (R_i - B_i)$$
:::

:::point id=P2 type=nombre reponse="1"
Poids du secteur dans l'indice : 25 %. Titres du gérant : 12 %. Secteur : 8 %. Effet de sélection, en points ?
:::

## Le compte est bon {#S4}

:::definition id=def-interaction titre="Interaction"
$$I_i = (w_i - W_i)(R_i - B_i)$$

Certaines sociétés la réunissent avec la sélection : $S_i + I_i = w_i (R_i - B_i)$.
:::

:::propriete id=prop-somme titre="La somme des effets"
Sur une période, la somme des trois effets, sur tous les secteurs, est exactement l'avance $R - B$ du fonds.
:::

:::demonstration de=prop-somme
Pour un secteur, $S_i + I_i = w_i R_i - w_i B_i$, et $A_i = w_i B_i - W_i B_i - (w_i - W_i) B$. En additionnant, $w_i B_i$ disparaît : il reste $w_i R_i - W_i B_i - (w_i - W_i) B$. On somme sur les secteurs : $\sum w_i R_i = R$, $\sum W_i B_i = B$, et $\sum (w_i - W_i) = 1 - 1 = 0$. Il reste $R - B$.
:::

:::point id=P3 type=nombre reponse="-0,3"
Avance du fonds : 2 points. Allocation : 1,5. Sélection : 0,8. Interaction, en points ?
:::

## Plusieurs périodes {#S5}

:::definition id=def-geometrique titre="Avance géométrique"
$$g = \frac{1 + R}{1 + B} - 1$$

Elle s'enchaîne d'une période à l'autre en multipliant les $1 + g$, alors que les avances $R - B$ ne s'additionnent pas.
:::

:::attention
Sur plusieurs périodes, la somme des effets ne donne pas l'avance totale. Il existe plusieurs méthodes pour répartir l'écart, et aucune n'est la seule bonne. Un rapport sérieux dit laquelle il utilise.
:::

:::point id=P4 type=nombre reponse="20" unite=%
Fonds : 32 %. Indice : 10 %. Avance géométrique, en % ?
:::

## Comme en entretien {#S6}

Le tableau complet, en quelques lignes :

```python
noms = ['techno', 'énergie']
w = [0.6, 0.4]
W = [0.4, 0.6]
R = [18, 8]
B = [20, 5]
b = sum(x * y for x, y in zip(W, B))
t = 0
for i in range(2):
    a = (w[i] - W[i]) * (B[i] - b)
    s = W[i] * (R[i] - B[i])
    c = (w[i] - W[i]) * (R[i] - B[i])
    t += a + s + c
    print(noms[i], round(a, 1),
          round(s, 1), round(c, 1))
print('avance :', round(t, 1))
```

Allocation +3, sélection +1, interaction −1 : le fonds a 3 points d'avance.

:::exemple titre="Lire un tableau d'attribution"
Un rapport donne : allocation −0,5, sélection +2,4, interaction +0,3. Que dire du gérant en une phrase ?

--- solution ---

Il a 2,2 points d'avance, dus au choix des titres. Ses paris de secteurs lui ont coûté un demi-point. On pourrait lui demander de garder les poids de l'indice, et de se concentrer sur ses titres. Mais une seule période ne suffit pas pour en être sûr.
:::

## Récapitulatif {#S7}

:::resume
- Allocation : écart de poids × avance du secteur.
- Sélection : poids de l'indice × avance des titres.
- Interaction : les deux écarts, multipliés.
- La somme donne l'avance, sur une période.
- Plusieurs périodes : il faut une méthode de chaînage.
:::

:::references
- [bkm-investments] couvre : l'attribution de performance par secteur ; en anglais, ouvrage non ouvert.
- [cfa-programme] couvre : l'attribution de Brinson et ses variantes ; en anglais.
- [python-tutoriel-fr] couvre : les boucles des programmes.
:::
