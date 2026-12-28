## Où poser le doigt ? {#S1}

:::presentation
Un fonds veut acheter 40 millions d'obligations. Si les taux montent d'un demi-point, combien perd-il ? Avec une règle en bois et des piles de pièces, tu vas trouver un nombre d'années. Il se changera en pour cent, puis en euros, et tu verras où il cesse d'être fiable.
:::

:::objectifs
- Calculer la duration de Macaulay, et l'expliquer comme un point d'équilibre.
- En déduire la duration modifiée, puis une variation de prix.
- Exprimer un risque de taux en euros par point de base, le DV01, et additionner plusieurs lignes.
- Mesurer la convexité, et corriger l'estimation à l'ordre 2.
- Dire quand la pente suffit, quand il faut la courbure, et quand il faut recalculer le prix.
:::

Dans tout le chapitre, les coupons tombent en fin d'année, le prix est un prix pied à une date de coupon, et un seul taux, le rendement actuariel $y$, sert à actualiser tous les paiements. Les impôts et les frais sont ignorés. Tous les titres et tous les fonds sont fictifs. $F_t$ désigne le paiement de l'année $t$.

:::definition id=def-macaulay titre="La duration de Macaulay"
Le prix est la somme des valeurs d'aujourd'hui : $P = \sum_t \dfrac{F_t}{(1+y)^t}$. La duration de Macaulay est la moyenne des dates, chaque date étant pesée par sa part du prix :

$$D_{Mac} = \frac{1}{P}\sum_t t \times \frac{F_t}{(1+y)^t}.$$

Elle se mesure en **années**. Si l'on pose sur une règle, à chaque date, une pile qui pèse la valeur d'aujourd'hui du paiement, c'est le point où la règle tient en équilibre.
:::

:::exemple titre="Trois piles"
Exemple fictif. Une obligation à $3$ ans, coupon $8$ %, vaut $100$ € au taux de $8$ %. Quelle est sa duration de Macaulay ?

--- solution ---

1. Piles : $8/1{,}08 = 7{,}41$ € ; $8/1{,}08^2 = 6{,}86$ € ; $108/1{,}08^3 = 85{,}73$ €.
2. Chaque pile fois sa date : $7{,}41 + 2 \times 6{,}86 + 3 \times 85{,}73 = 278{,}32$.
3. Divisé par le prix : $278{,}32/100 \approx 2{,}78$ ans.
:::

Deux repères. Sans coupon, il n'y a qu'une pile : la duration de Macaulay est l'échéance. Avec des coupons, elle est plus courte. Et une rente sans fin, qui ne rembourse jamais, a pourtant une duration **finie** : au taux de $5$ %, $21$ ans. Les paiements très lointains ne pèsent presque rien.

:::point id=P1 type=nombre reponse="6" unite="ans"
Exemple fictif. Un titre vaut $200$ € : $50$ € viennent d'un paiement qui tombe dans $3$ ans, $150$ € d'un paiement qui tombe dans $7$ ans (valeurs d'aujourd'hui). Quelle est sa duration de Macaulay, en années ?
:::

## La même réponse, par la dérivée {#S2}

:::definition id=def-modifiee titre="La duration modifiée, ou sensibilité"
C'est la pente du prix, rapportée au prix, et comptée positive :

$$D_{mod} = -\frac{P'(y)}{P(y)}.$$
:::

:::propriete id=prop-modifiee titre="De l'attente à la perte"
$$D_{mod} = \frac{D_{Mac}}{1+y}, \qquad \frac{\Delta P}{P} \approx -D_{mod}\,\Delta y.$$

$\Delta y$ s'écrit en décimal : un point vaut $0{,}01$, un point de base $0{,}0001$. L'approximation est bonne pour un petit mouvement.
:::

:::demonstration de=prop-modifiee
**Idée.** On dérive le prix pile par pile, et on reconnaît la moyenne des dates.

On écrit le prix avec des exposants négatifs : $P(y) = \sum_t F_t(1+y)^{-t}$. La dérivée de $(1+y)^{-t}$ est $-t(1+y)^{-t-1}$. Donc

$$P'(y) = \sum_t -t\,F_t(1+y)^{-t-1} = -\frac{1}{1+y}\sum_t t \times \frac{F_t}{(1+y)^t}.$$

La dernière somme vaut $P \times D_{Mac}$, par définition. En divisant par $-P$, on obtient $D_{mod} = D_{Mac}/(1+y)$.

Enfin, l'approximation affine donne $P(y + \Delta y) \approx P(y) + P'(y)\,\Delta y$. On retire $P(y)$ et on divise par $P(y)$ : c'est la seconde formule.
:::

:::exemple titre="Un point de hausse sur cinq ans"
Exemple fictif. Une obligation à $5$ ans, coupon $4$ %, vaut $100$ € au taux de $4$ %. Sa duration de Macaulay est $4{,}63$ ans. Que devient son prix si le taux passe à $5$ % ?

--- solution ---

1. $D_{mod} = 4{,}63/1{,}04 = 4{,}45$.
2. Estimation : $-4{,}45 \times 0{,}01 = -4{,}45$ %.
3. Recalcul : le prix devient $95{,}67$ €, soit $-4{,}33$ %. L'écart vient de la taille du pas ; il est l'objet de la quatrième section.
:::

:::attention
$0{,}5$ % s'écrit $0{,}005$ dans la formule, pas $0{,}5$. Contrôle de poche : à une duration modifiée de $7$, un point entier coûte environ $7$ %. Une perte plus grande que le titre est une faute de saisie.
:::

:::point id=P2 type=nombre reponse="-3" unite="%"
Exemple fictif. Une obligation a une duration de Macaulay de $10{,}40$ ans et un rendement actuariel de $4$ %. Les taux montent de $30$ points de base. Quelle variation de prix la duration annonce-t-elle, en %, avec son signe ?
:::

## Un point de base, en euros {#S3}

:::definition id=def-dv01 titre="Le DV01"
Le **DV01** (*dollar value of one basis point*, « valeur d'un point de base ») est la perte en euros d'une position quand le taux monte d'un point de base. On le donne positif :

$$\text{DV01} = D_{mod} \times \text{valeur} \times 0{,}0001.$$

Un million d'euros à une duration modifiée de $1$ a un DV01 de $100$ €.
:::

Pour un titre coté $100$, on peut le retrouver sans dériver. Si le taux du marché monte d'un centième de point, les titres neufs versent un centime de plus par an. Le tien doit donc baisser de la valeur, aujourd'hui, de ces centimes manquants. Sur dix ans et à $3$ %, elle est de $8{,}53$ centimes : la duration modifiée.

:::propriete id=prop-portefeuille titre="Additionner les lignes"
Si tous les taux bougent du même pas, les DV01 s'additionnent. La duration modifiée d'un portefeuille de valeurs $V_1, V_2, \dots$ est donc la moyenne des durations, pesée par les valeurs :

$$D = \frac{V_1 D_1 + V_2 D_2 + \dots}{V_1 + V_2 + \dots}.$$
:::

:::demonstration de=prop-portefeuille
**Idée.** Les pertes en euros s'additionnent ; on repasse ensuite en proportion.

Pour une même hausse $\Delta y$, la ligne $i$ perd environ $V_i D_i \Delta y$ euros. Le portefeuille perd la somme, $(V_1D_1 + V_2D_2 + \dots)\Delta y$. En divisant par sa valeur totale, on lit sa duration devant $\Delta y$.
:::

:::exemple titre="Deux tiroirs"
Exemple fictif. $30$ M€ de duration modifiée $4$, $10$ M€ de duration modifiée $9$. Quel est le risque de l'ensemble ?

--- solution ---

1. DV01 : $4 \times 30\,000\,000 \times 0{,}0001 = 12\,000$ € et $9 \times 10\,000\,000 \times 0{,}0001 = 9\,000$ €.
2. Total : $21\,000$ € par point de base.
3. Duration : $(30 \times 4 + 10 \times 9)/40 = 5{,}25$, et non $6{,}5$.
:::

:::attention
Si les taux courts baissent de $10$ points de base et que les longs montent de $20$, une seule duration ne suffit plus. Avec les deux tiroirs précédents : gain de $120\,000$ €, perte de $180\,000$ €, donc une perte de $60\,000$ €. Le mouvement « moyen » de $+5$ annonçait $105\,000$ €.
:::

:::finance sans_donnees="description générale d'une limite de risque ; aucun nombre réel"
Dans un fonds ou une banque, une limite de risque de taux s'écrit souvent en DV01, et pas en millions d'euros investis. Elle dit combien on accepte de perdre pour un petit mouvement, quelle que soit la durée des titres. Le nombre change chaque jour, même sans rien acheter : il dépend des prix et des taux.
:::

:::point id=P3 type=nombre reponse="12600" unite="€"
Exemple fictif. Une ligne vaut $18$ M€, sa duration modifiée est $7$. Quel est son DV01, en euros ?
:::

:::point id=P4 type=nombre reponse="5"
Exemple fictif. Un portefeuille contient $12$ M€ de duration modifiée $3$ et $8$ M€ de duration modifiée $8$. Quelle est sa duration modifiée ?
:::

## La courbe se penche {#S4}

:::definition id=def-convexite titre="La convexité"
$P''$ désigne la dérivée de la dérivée : elle dit à quelle vitesse la pente change. La convexité la rapporte au prix :

$$C = \frac{P''(y)}{P(y)} = \frac{1}{P}\sum_t \frac{t(t+1)F_t}{(1+y)^{t+2}}.$$

Pour une obligation classique, tous les termes sont positifs : $C > 0$.
:::

Quand le taux monte, les piles lointaines fondent plus que les proches. L'équilibre revient vers aujourd'hui, la duration baisse, et la pente s'adoucit. C'est cela, la courbure.

:::propriete id=prop-ordre2 titre="L'approximation à l'ordre 2"
$$\frac{\Delta P}{P} \approx -D_{mod}\,\Delta y + \frac{1}{2}\,C\,(\Delta y)^2.$$

L'erreur est au plus de l'ordre de $|\Delta y|^3$ : si la dérivée troisième de $P$ reste, en valeur absolue, sous un nombre $M$ entre $y$ et $y + \Delta y$, l'erreur sur le prix ne dépasse pas $M|\Delta y|^3$.
:::

:::demonstration de=prop-ordre2
**Idée.** On cherche la parabole qui colle le mieux à la courbe, puis on borne ce qui reste.

Posons $h = \Delta y$ et cherchons $Q(h) = a + bh + ch^2$ qui ait en $h = 0$ la même valeur, la même pente et la même courbure que le prix. $Q(0) = a$, $Q'(0) = b$, $Q''(0) = 2c$. Une seule parabole convient : $a = P(y)$, $b = P'(y)$, $c = \frac{1}{2}P''(y)$. En divisant par $P(y)$, on lit $-D_{mod}$ et $\frac{1}{2}C$.

Formule de $C$ : on dérive deux fois $F_t(1+y)^{-t}$. On obtient $t(t+1)F_t(1+y)^{-t-2}$, puis on somme et on divise par $P$.

Reste l'erreur $e(h) = P(y+h) - Q(h)$. Par construction, $e(0) = e'(0) = e''(0) = 0$, et $e''' = P'''$, puisqu'une parabole a une dérivée troisième nulle. L'inégalité des accroissements finis s'applique trois fois. Entre $0$ et $h$, $|e'''| \leq M$ donne $|e''| \leq M|h|$ ; puis $|e'| \leq M|h|^2$ ; puis $|e(h)| \leq M|h|^3$. Une formule plus fine, et valable à tout ordre, viendra dans la suite du cours de mathématiques.
:::

:::exemple titre="Deux points de hausse"
Exemple fictif. Une obligation à $10$ ans, coupon $3$ %, vaut $100$ € au taux de $3$ % : $D_{mod} = 8{,}53$ et $C = 87$. Les taux montent de $200$ points de base. Que vaut-elle ?

--- solution ---

1. Pente : $-8{,}53 \times 0{,}02 = -17{,}06$ %.
2. Courbure : $\frac{1}{2} \times 87 \times 0{,}02^2 = +1{,}74$ %.
3. Estimation : $-15{,}32$ %. Le recalcul complet donne $-15{,}44$ %.
:::

:::python
```python
def etude(c, n, y):
    piles = [(t, (c + 100 * (t == n)) / (1 + y)**t) for t in range(1, n + 1)]
    p = sum(v for t, v in piles)
    d = sum(t * v for t, v in piles) / p / (1 + y)
    k = sum(t * (t + 1) * v for t, v in piles) / p / (1 + y)**2
    return round(p, 2), round(d, 2), round(k, 1)

for y in [0.01, 0.03, 0.05]:
    print(y, etude(3, 10, y))
```

```sortie
0.01 (118.94, 8.82, 92.1)
0.03 (100.0, 8.53, 87.1)
0.05 (84.56, 8.25, 82.2)
```
:::

Plus le taux est haut, plus la duration du même titre est courte.

:::methode titre="Quel outil, pour quel mouvement ?"
1. Quelques points de base : la pente suffit.
2. Un point environ : ajoute la courbure.
3. Plusieurs points : recalcule le prix. L'ordre 2 n'est qu'une parabole : à $+300$ points de base, elle annonce $-21{,}67$ % pour le titre à dix ans, et le vrai prix perd $22{,}08$ %.
4. Des taux qui bougent différemment selon l'échéance : compte chaque tiroir à part.
:::

:::point id=P5 type=nombre reponse="70"
Exemple fictif. Une obligation vaut $100$ €. Pour une hausse d'un point, la droite de la duration annonce $93{,}00$ € et le vrai prix est de $93{,}35$ €. Si tout l'écart vient de la courbure, combien vaut la convexité ?
:::

:::point id=P6 type=nombre reponse="-10.2" unite="%"
Exemple fictif. Un titre a une duration modifiée de $11$ et une convexité de $160$. Les taux montent de $100$ points de base. Quelle variation de prix estimes-tu à l'ordre 2, en %, avec son signe ?
:::

## Comme en entretien {#S5}

Trois réflexes. Donner l'ordre de grandeur avant le détail : duration fois points. Dire le signe de la courbure à voix haute. Finir en euros, parce que c'est en euros qu'une limite est écrite.

:::exemple titre="« Une rente sans fin a-t-elle une duration infinie ? »"
Elle verse un coupon fixe chaque année et ne rembourse jamais. Réponds au tableau.

--- solution ---

1. **Comment y penser.** Son prix est $P = c/y$. Donc $P' = -c/y^2$, et $D_{mod} = -P'/P = 1/y$. Au taux de $5$ % : $20$.
2. **À voix haute.** « Non : sa duration modifiée est un sur le taux. À cinq pour cent, vingt, donc vingt et un ans de Macaulay. Les paiements lointains existent, mais ils ne pèsent presque rien. »
:::

:::resume
- $D_{Mac}$ : moyenne des dates, pesée par la valeur d'aujourd'hui de chaque paiement. En années.
- $D_{mod} = D_{Mac}/(1+y)$ : la perte en pour cent, à peu près, pour un point de hausse.
- DV01 $= D_{mod} \times$ valeur $\times\, 0{,}0001$ : la perte en euros pour un point de base. Les DV01 s'additionnent.
- La duration d'un portefeuille est une moyenne pesée par les valeurs, si tous les taux bougent d'un bloc.
- $\Delta P/P \approx -D_{mod}\Delta y + \frac{1}{2}C(\Delta y)^2$. Le second terme s'ajoute, que le taux monte ou descende.
- Quand les taux montent, la duration du même titre baisse. Quand ils baissent, elle monte.
- Limites : grands chocs, et taux qui ne bougent pas tous du même pas.
:::

:::references
- [bkm-investments] couvre : la duration, la duration modifiée et la convexité d'une obligation, en anglais.
- [hull-options] couvre : la duration et la convexité d'un portefeuille d'obligations, avec un taux composé en continu, en anglais.
- [mit-15-401] couvre : la valorisation des titres à revenu fixe et leur sensibilité au taux, en anglais.
:::
