## Le taux caché dans un prix {#S1}

:::presentation
Chez l'assureur Brumevent, une journée commence. Demain, la banque centrale parle, et les taux peuvent monter. Deux lignes de $10$ millions d'euros sont à l'écran, et une seule peut être vendue avant ce soir. Laquelle ? Pour répondre, il faut savoir lire le taux caché dans un prix, puis mesurer ce qu'une hausse de ce taux enlève à chaque titre. Le plus long n'est pas forcément le plus fragile.
:::

:::objectifs
- Trouver un rendement actuariel par encadrement, à la main puis avec un court programme.
- Expliquer pourquoi le prix baisse quand le taux monte, et pourquoi la courbe se creuse.
- Chiffrer la perte d'un titre pour une hausse de taux, par recalcul.
- Calculer une duration, l'employer pour estimer une perte, et dire quand elle ne suffit plus.
:::

Brumevent et tous les titres de ce chapitre sont fictifs. Chaque obligation verse un coupon par an et rend $100$ à l'échéance ; tous les prix sont donnés pour $100$ de nominal, juste après un coupon. On suppose que l'émetteur paie toujours, et on ignore les impôts et les frais. Un seul taux exigé sert pour toutes les dates ; plus tard, il y en aura un par échéance.

Rappel : une obligation vaut une rente de coupons, plus un remboursement, ramenés à aujourd'hui. Avec $C$ le coupon, $T$ le nombre d'années et $r$ le taux exigé, $P = C \times A_T + \frac{100}{(1+r)^T}$, où $A_T = \frac{1 - (1+r)^{-T}}{r}$ est la valeur d'un euro par an pendant $T$ ans.

:::definition id=def-rendement titre="Rendement actuariel"
Le **rendement actuariel** $y$ (en anglais *yield to maturity*) est le taux unique qui, appliqué à tous les paiements promis, redonne le prix d'aujourd'hui :
$$P = C \times A_T + \frac{100}{(1+y)^T}$$
où $A_T$ est calculé au taux $y$. Il compte les coupons **et** l'écart entre le prix payé et le remboursement.
:::

:::exemple titre="Un seul paiement"
Un zéro-coupon à quatre ans cote $87$. Quel est son rendement actuariel ?

--- solution ---

1. $87 = \frac{100}{(1+y)^4}$, donc $(1+y)^4 = \frac{100}{87} = 1{,}1494$.
2. $1 + y = 1{,}1494^{1/4} = 1{,}0354$ : le rendement est de $3{,}54$ % par an.
:::

:::propriete id=prop-prime titre="Situer un rendement sans calcul"
- Prix égal à $100$ : le rendement est le taux nominal.
- Prix au-dessus de $100$ : l'écart est perdu au remboursement, le rendement est en dessous du taux nominal.
- Prix en dessous de $100$ : l'écart est gagné, le rendement est au-dessus.
:::

:::demonstration de=prop-prime
Au taux exigé égal au taux nominal, le titre vaut exactement $100$ : c'est le pair, vu avec le prix d'une obligation. Or le prix baisse quand le taux monte (démontré plus bas). Un prix supérieur à $100$ vient donc d'un taux plus petit que le taux nominal, et un prix inférieur à $100$ d'un taux plus grand.
:::

:::attention
Un rendement actuariel n'est pas une promesse. On touche ce taux si l'on garde le titre jusqu'au bout, si tout est payé et si chaque coupon est replacé au même taux. Celui qui revend avant la fin dépend du prix de ce jour-là.
:::

:::point id=P1 type=nombre reponse="4.04" tolerance="0.01" unite="%"
Exemple fictif. Il reste un an à une obligation : elle versera un dernier coupon de $3$, avec les $100$ du remboursement. Elle cote $99$. Quel est son rendement actuariel, en %, au centième ?
:::

## Le cerner de moitié en moitié {#S2}

Dès qu'il y a plusieurs paiements, aucune formule simple n'isole $y$. On essaie donc des taux, avec méthode.

:::definition id=def-dichotomie titre="Dichotomie"
Chercher un nombre par **dichotomie**, c'est l'enfermer entre deux bords, essayer le milieu, garder la moitié où il se trouve, et recommencer.
:::

:::methode titre="Trouver un rendement, à la main"
1. Trouver deux taux dont les prix encadrent celui du marché.
2. Calculer le prix au milieu.
3. Prix calculé trop haut : le taux essayé est trop bas, garder la moitié du haut. Prix trop bas : garder la moitié du bas.
4. Recommencer jusqu'à un intervalle assez étroit.
:::

:::exemple titre="Le titre des trains"
Exemple fictif : coupon de $2$ %, cinq ans, cote $94{,}10$. On part de $2$ et $6$ %.

--- solution ---

1. À $4$ %, $91{,}10$ : trop bas, on garde de $2$ à $4$ %.
2. À $3$ %, $95{,}42$ : trop haut, on garde de $3$ à $4$ %.
3. À $3{,}5$ %, $93{,}23$ : trop bas, on garde de $3$ à $3{,}5$ %.
4. À $3{,}25$ %, $94{,}32$ : trop haut, on garde de $3{,}25$ à $3{,}5$ %.
5. Après neuf essais, il reste de $3{,}297$ à $3{,}305$ % : le rendement est de $3{,}30$ %.
:::

Chaque essai divise la largeur par deux. Pour passer de $4$ points à un centième de point, il faut la diviser par $400$ : $2^8 = 256$ ne suffit pas, $2^9 = 512$ suffit.

:::python
```python
# p(r) : prix pour 100 au taux r (en %)
def p(r):
    q = 1 / (1 + r / 100)
    s = q + q**2 + q**3
    s = s + q**4 + q**5
    return 2 * s + 100 * q**5

cote = 94.10
bas, haut = 2.0, 6.0
for tour in range(9):
    m = (bas + haut) / 2
    # prix trop haut : taux trop bas
    if p(m) > cote:
        bas = m
    else:
        haut = m
print(round(bas, 3), round(haut, 3))
```

```sortie
3.297 3.305
```
:::

:::point id=P2 type=nombre reponse="2.5" unite="%"
Exemple fictif. Une obligation cote $101{,}20$. On cherche son rendement entre $1$ et $3$ %. Au milieu, à $2$ %, elle vaudrait $102{,}35$. Quel taux essaies-tu ensuite, en % ?
:::

## Pourquoi la courbe descend, et se creuse {#S3}

:::propriete id=prop-relation titre="Le prix baisse quand le taux monte"
Le prix d'une obligation à coupon fixe est une fonction strictement décroissante du taux exigé. En conséquence, un prix ne correspond qu'à un seul rendement actuariel.
:::

:::demonstration de=prop-relation
Notons $F_t$ le paiement promis dans $t$ années. C'est un nombre positif, fixé par le contrat.

1. Si $r$ monte, $1 + r$ monte, donc $(1+r)^t$ aussi, pour chaque $t \geq 1$.
2. Le terme $\frac{F_t}{(1+r)^t}$ divise un même nombre positif par plus grand : il baisse.
3. Le prix est la somme de ces termes. Tous baissent : le prix baisse.
4. Deux taux différents donnent donc deux prix différents : un prix ne peut pas venir de deux rendements.
:::

:::definition id=def-courbure titre="La courbure"
La courbe du prix selon le taux est raide du côté des taux bas et s'aplatit du côté des taux hauts. Cette forme creusée s'appelle la **courbure**. Pour un même écart de taux, la baisse rapporte donc plus que la hausse ne coûte.
:::

:::exemple titre="Deux points, dans un sens puis dans l'autre"
Exemple fictif : trente ans, coupon de $4$ %, au pair à $4$ %.

--- solution ---

1. À $2$ %, le titre vaut $144{,}79$ : un gain de $44{,}79$.
2. À $6$ %, il vaut $72{,}47$ : une perte de $27{,}53$.
3. L'écart entre les deux est de $17{,}26$. Sur un titre à deux ans, il ne serait que de $0{,}22$.
:::

La courbure joue pour celui qui détient le titre. Elle n'est pas gratuite pour autant : les acheteurs la connaissent, et la paient déjà en partie dans le prix. Un prochain module sur les taux lui donnera une mesure.

:::point id=P3 type=nombre reponse="2.76" tolerance="0.01"
Exemple fictif. Une obligation à vingt ans, coupon de $3$ %, vaut $100$. À $2$ %, elle vaudrait $116{,}35$ ; à $4$ %, $86{,}41$. De combien le gain d'un point de baisse dépasse-t-il la perte d'un point de hausse ?
:::

## Combien perd-on demain ? {#S4}

:::definition id=def-point-de-base titre="Point de base"
Un **point de base** (en anglais *basis point*) vaut $0{,}01$ point de pourcentage, soit $0{,}0001$ en décimal. Un point contient cent points de base.
:::

:::methode titre="Recalculer"
1. Garder l'échéancier : le contrat ne change pas.
2. Recalculer le prix au nouveau taux.
3. Diviser par le prix **de départ**, puis retirer $1$.
:::

:::exemple titre="Un point de plus, cinq échéances"
Exemple fictif : coupon de $4$ %, au pair. Le taux exigé passe de $4$ à $5$ %.

--- solution ---

| Échéance | Variation du prix |
|---|---|
| $2$ ans | $-1{,}86$ % |
| $5$ ans | $-4{,}33$ % |
| $10$ ans | $-7{,}72$ % |
| $20$ ans | $-12{,}46$ % |
| $30$ ans | $-15{,}37$ % |

Un point de taux ne coûte pas un pour cent. Et trente ans ne coûtent pas trois fois dix ans.
:::

L'échéance ne dit pas tout. À dix ans, pour la même hausse, un zéro-coupon perd $9{,}13$ %, un coupon de $2$ % perd $8{,}29$ %, un coupon de $8$ % perd $7{,}01$ %. Celui qui reçoit tôt son argent perd moins.

:::point id=P4 type=nombre reponse="3.97" tolerance="0.01" unite="%"
Exemple fictif. Une obligation à trois ans, coupon de $5$ %, vaut $100$. Le taux exigé passe à $6{,}5$ %. À ce taux, $A_3 = 2{,}6485$ et un euro dans trois ans vaut $0{,}82785$. De combien de % baisse-t-elle, au centième ?
:::

## La date moyenne de ton argent {#S5}

:::definition id=def-duration titre="Duration de Macaulay"
La **duration** $D$ est la date moyenne des paiements, chaque date étant pesée par la valeur actuelle de ce qu'elle apporte :
$$D = \frac{1 \times V_1 + 2 \times V_2 + \dots + T \times V_T}{V_1 + V_2 + \dots + V_T}$$
où $V_t = \frac{F_t}{(1+r)^t}$ est la valeur aujourd'hui du paiement de l'année $t$. Le dénominateur est le prix. La duration se compte en années.
:::

C'est le calcul d'un point d'équilibre : des poids posés sur une règle graduée en années. Un zéro-coupon n'a qu'un poids : sa duration est son échéance. Dès qu'il y a un coupon, elle est plus courte. Un gros coupon la raccourcit, un taux exigé plus élevé aussi.

:::exemple titre="Trois ans, coupon de six"
Exemple fictif, au taux exigé de $4$ %.

--- solution ---

1. Valeurs actuelles : $5{,}77$ ; $5{,}55$ ; $94{,}23$. Prix : $105{,}55$.
2. Dates pesées : $5{,}77 + 2 \times 5{,}55 + 3 \times 94{,}23 = 299{,}56$.
3. $D = \frac{299{,}56}{105{,}55} = 2{,}84$ ans.
:::

:::propriete id=prop-approx titre="De la duration à la perte"
Pour un petit choc $\Delta r$, écrit en décimal, qui touche toutes les dates de la même façon :
$$\frac{\Delta P}{P} \approx -D \times \frac{\Delta r}{1+r}$$
À la hausse comme à la baisse du taux, le vrai prix est au-dessus de cette estimation.
:::

:::demonstration de=prop-approx
**Idée.** Compter combien de fois chaque paiement encaisse la hausse.

1. Quand $r$ devient $r + \Delta r$, le nombre $1 + r$ est multiplié par $1 + \varepsilon$, avec $\varepsilon = \frac{\Delta r}{1+r}$.
2. La valeur $V_t$ est donc multipliée par $u^t$, avec $u = \frac{1}{1+\varepsilon}$. Pour $\varepsilon$ petit, $u^t \approx 1 - t\varepsilon$ : le paiement perd la fraction $t\varepsilon$.
3. La perte totale est $\varepsilon \times (1 \times V_1 + 2 \times V_2 + \dots + T \times V_T)$, soit $\varepsilon \times D \times P$. On divise par $P$ : c'est la formule.
4. Pour le signe de l'erreur : $u^t - 1 = (u - 1)(1 + u + \dots + u^{t-1})$, et ce produit vaut au moins $t(u-1)$, que $u$ soit plus grand ou plus petit que $1$. Or $u - 1 = \frac{-\varepsilon}{1+\varepsilon}$ vaut au moins $-\varepsilon$. Donc $u^t \geq 1 - t\varepsilon$ : chaque terme, et leur somme, est au-dessus de l'estimation.
:::

:::exemple titre="Jusqu'où faire confiance à l'estimation ?"
Exemple fictif : trente ans, coupon de $4$ %, au pair, $D = 17{,}98$ ans.

--- solution ---

| Hausse du taux | Recalcul | Estimation |
|---|---|---|
| $0{,}1$ point | $-1{,}71$ % | $-1{,}73$ % |
| $1$ point | $-15{,}37$ % | $-17{,}29$ % |
| $3$ points | $-37{,}23$ % | $-51{,}88$ % |
| $6$ points | $-56{,}56$ % | $-103{,}75$ % |

La dernière estimation donne un prix négatif : elle n'a plus de sens. Petit choc, on estime ; grand choc, on recalcule.
:::

:::attention
Dans la formule, un point de hausse s'écrit $0{,}01$, et vingt points de base $0{,}002$. La division par $1 + r$ change peu le résultat quand les taux sont bas, mais elle compte dès que l'on veut deux chiffres justes.
:::

:::point id=P5 type=nombre reponse="7.9" unite="ans"
Exemple fictif. Un titre fait trois paiements, dans un an, quatre ans et dix ans. Ils valent aujourd'hui $10$, $20$ et $70$ €. Quelle est sa duration, en années ?
:::

:::point id=P6 type=nombre reponse="2.94" tolerance="0.01" unite="%"
Exemple fictif. Une ligne a une duration de $7{,}5$ ans, au taux exigé de $2$ %. Le taux monte de $40$ points de base. De combien de % baisse-t-elle, selon la formule, au centième ?
:::

## Comme en entretien {#S6}

On te donnera une échéance et un coupon, et l'on attendra que tu parles de dates. Annonce d'abord où est l'argent, ensuite la perte, enfin ce à quoi tu renonces.

:::exemple titre="La ligne à vendre ce soir"
Exemple fictif. Deux lignes de $10$ M€ au taux exigé de $3$ %. A : zéro-coupon à dix ans. B : coupon de $8$ %, douze ans. On craint un point de hausse.

--- solution ---

1. **Comment y penser.** La duration de A est de $10$ ans, celle de B de $8{,}9$ ans : ses gros coupons la rendent plus courte, malgré l'échéance.
2. Recalcul de A : $74{,}41$ puis $67{,}56$, soit $-9{,}21$ %, ou $921$ k€ de perte.
3. Recalcul de B : $149{,}77$ puis $137{,}54$, soit $-8{,}17$ %, ou $817$ k€.
4. **À voix haute.** « Je vends la A, qui finit pourtant plus tôt : tout son argent est à dix ans. Si les taux baissent, je renonce à un gain plus grand que sur la B. C'est un pari sur la hausse, pas une affaire gratuite. »
:::

:::resume
- Rendement actuariel : le taux unique qui redonne le prix. Il compte les coupons et l'écart avec le remboursement.
- On le trouve en coupant un intervalle en deux. Prix calculé trop haut : taux essayé trop bas.
- Le prix baisse quand le taux monte, sans exception, et la courbe se creuse : la baisse des taux rapporte plus que la hausse ne coûte.
- Un point de taux ne coûte pas un pour cent : on garde l'échéancier et on recalcule.
- Duration : la date moyenne de l'argent, pesée par les valeurs actuelles. Plus que l'échéance, c'est elle qui dit quel titre est fragile.
- $\frac{\Delta P}{P} \approx -D \times \frac{\Delta r}{1+r}$ pour un petit choc. Pour un grand, on recalcule.
:::

:::references
- [openstax-finance] couvre : le prix d'une obligation, son rendement et le risque de taux, en anglais.
- [mit-15-401] couvre : les obligations, le rendement actuariel et la duration, cours en anglais.
- [bkm-investments] couvre : le rendement actuariel, la relation entre prix et taux et la duration, en anglais.
:::
