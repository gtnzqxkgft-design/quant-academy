## Dix pour cent de baisse {#S1}

:::presentation
Un fonds peut perdre beaucoup plus que ses actifs, en pourcentage. Le levier explique cette différence. Il peut venir d'un emprunt, d'une vente à découvert ou d'un produit dérivé.
:::

:::objectifs
- Calculer expositions brute et nette, dérivés compris.
- Chiffrer l'effet du levier sur le rendement et le risque.
- Trouver la baisse qui déclenche un appel de marge.
- Prévoir comment le levier change après un choc.
:::

## Ce qui est vraiment en jeu {#S2}

:::definition id=def-expo titre="Expositions"
Pour des achats $A$, des ventes à découvert $V$ et des fonds propres $E$ :

- exposition brute : $(A + V) \div E$ ;
- exposition nette : $(A - V) \div E$.

Un contrat à terme compte pour son montant total. Une option compte pour le nombre d'actions, fois le delta, fois le cours.
:::

La réglementation européenne des fonds alternatifs demande deux calculs du levier : une méthode brute, et une méthode dite de l'engagement, qui tient compte des couvertures.

:::point id=P1 type=nombre reponse="260" unite=%
Fonds propres : 50 M€. Achats : 80 M€. Ventes à découvert : 50 M€. Exposition brute, en % ?
:::

## Gagner plus, perdre plus {#S3}

:::propriete id=prop-levier titre="Rendement avec levier"
Levier $L$, rendement de l'actif $r$, coût de l'emprunt $c$ :

$$R = L \, r - (L - 1) \, c$$

La volatilité est multipliée par $L$. Une baisse des actifs de $1/L$ efface les fonds propres.
:::

:::demonstration de=prop-levier
Pour $E$ de fonds propres, le fonds détient $L E$ d'actifs et doit $(L - 1) E$. L'actif rapporte $L E r$, la dette coûte $(L - 1) E c$. On divise par $E$. Comme $c$ est connu d'avance, seul $L r$ est aléatoire : l'écart-type est multiplié par $L$.
:::

:::point id=P2 type=nombre reponse="11" unite=%
Levier de 4. L'actif rapporte 5 %, l'emprunt coûte 3 %. Rendement du fonds, en % ?
:::

## Quand le prêteur appelle {#S4}

:::propriete id=prop-marge titre="Seuil de l'appel de marge"
Dette $D$, part minimale du fonds $m$ (en proportion des actifs). L'appel tombe quand les actifs valent :

$$A^* = \frac{D}{1 - m}$$
:::

:::demonstration de=prop-marge
La part du fonds vaut $(A - D) \div A$. On cherche quand elle est égale à $m$ : $A - D = m A$, donc $A (1 - m) = D$.
:::

:::attention
Les règles exactes dépendent du prêteur et du contrat. En période de crise, il peut relever ses exigences : le seuil se rapproche au pire moment.
:::

:::point id=P3 type=nombre reponse="80"
Dette de 60 M€. Le fonds doit garder au moins 25 % des actifs. Valeur des actifs au moment de l'appel, en M€ ?
:::

## Un levier qui bouge tout seul {#S5}

:::propriete id=prop-derive titre="Levier après un choc"
Les actifs varient de $x$ (négatif pour une baisse). Le levier passe de $L$ à :

$$L' = \frac{L (1 + x)}{1 + L x}$$

Pour revenir à $L$, il faut vendre $-L (L - 1) \, x \, E$ d'actifs, où $E$ désigne les fonds propres d'avant le choc.
:::

:::demonstration de=prop-derive
Les actifs passent de $L E$ à $L E (1 + x)$. La dette ne bouge pas, donc les fonds propres passent de $E$ à $E + L E x = E (1 + L x)$. Le rapport donne $L'$. Pour retrouver $L$, il faut des actifs égaux à $L E (1 + L x)$. La différence vaut $L E (1 + x) - L E (1 + L x) = L E x (1 - L)$.
:::

:::point id=P4 type=nombre reponse="8,5"
Fonds propres : 50. Actifs : 200. Les actifs perdent 15 %. Nouveau levier ?
:::

## Comme un quant {#S6}

Combien vendre pour garder son levier, après une baisse de 5 % ?

```python
def vendre(l, x):
    a = l * 100 * (1 - x)
    e = 100 - l * 100 * x
    return round(a - l * e, 1)

for l in [1, 2, 4, 8, 12]:
    print(l, vendre(l, 0.05))
```

Sans levier, rien. Avec un levier de 12, plus de six fois les fonds propres de départ.

:::exemple titre="Le même choc, deux fonds"
Deux fonds de 100 M€ subissent une baisse de 6 % de leurs actifs. Le premier a un levier de 2, le second un levier de 10. Que reste-t-il ?

--- solution ---

Le premier perd 12 M€ : il lui reste 88 M€, et son levier passe à $188 \div 88 \approx 2{,}1$.

Le second perd 60 M€ : il lui reste 40 M€, et son levier passe à $940 \div 40 = 23{,}5$. Une nouvelle baisse d'un peu plus de 4 % suffirait à tout effacer.
:::

## Récapitulatif {#S7}

:::resume
- Brute : achats + ventes. Nette : achats − ventes.
- Dérivés : compter le montant derrière, pas le dépôt.
- Rendement : $L r - (L - 1) c$. Volatilité : × $L$.
- Appel de marge quand les actifs valent $D \div (1 - m)$.
- Une perte fait monter le levier : garder le même oblige à vendre.
:::

:::references
- [bkm-investments] couvre : achat sur marge et vente à découvert ; en anglais.
- [cfa-programme] couvre : levier et expositions d'un fonds ; en anglais.
- [ue-231-2013] couvre : les deux méthodes de calcul du levier d'un fonds alternatif ; texte officiel, non ouvert.
- [python-tutoriel-fr] couvre : les boucles et les fonctions des programmes.
:::
