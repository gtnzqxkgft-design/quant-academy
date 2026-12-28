## Quatre dessins {#S1}

:::presentation
Une actionnaire détient cent titres d'un fabricant d'éoliennes. Une mauvaise nouvelle peut tomber à tout moment. Avec un droit acheté quelques euros, son pire cas est connu d'avance. Pour comprendre ce droit, et celui qui le lui vend, tu vas tenir un carnet de dessins : une option est un trait plié, et les montages les plus savants sont des traits que l'on additionne.
:::

:::objectifs
- Dessiner et calculer le gain net des quatre positions : acheteur ou vendeur, call ou put.
- Séparer, dans le prix d'une option, ce qu'elle vaut déjà et ce que vaut l'attente.
- Choisir entre exercer une option et la revendre.
- Calculer le pire cas d'une action protégée par un put, et le plafond d'une action dont on a vendu la hausse.
- Reconnaître un montage à ses deux pentes, et en construire un.
:::

Dans ce chapitre, les prix des options sont donnés. Frais, impôts et dividendes sont ignorés. Une option porte sur **une** action ; dans la réalité, un contrat en couvre souvent cent, selon le contrat.

:::definition id=def-positions titre="Un droit, ou une promesse"
- **Call** : le droit d'**acheter** le sous-jacent au **prix d'exercice** $K$ (*strike*).
- **Put** : le droit de le **vendre** au prix $K$.

L'**acheteur** (position longue, *long*) paie la **prime** et choisit d'exercer ou non. Le **vendeur** (position courte, *short*) encaisse la prime et doit s'exécuter si l'acheteur exerce.

$S_T$ est le cours à l'échéance, $C$ le prix du call, $P$ celui du put. La **valeur à l'échéance** (*payoff*) est ce que vaut le droit ce jour-là : $\max(S_T - K ; 0)$ pour un call, $\max(K - S_T ; 0)$ pour un put. Le **gain net** tient compte de la prime.
:::

Acheteur : valeur à l'échéance moins prime. Vendeur : prime moins valeur à l'échéance. L'un gagne exactement ce que l'autre perd. On additionne ici la prime d'aujourd'hui et la valeur d'un mois plus tard sans les ajuster : c'est l'usage pour ces dessins, pas une vérité.

:::exemple titre="Le vendeur d'un put"
Exemple fictif. Un put de prix d'exercice $62$ € est vendu $2{,}20$ €. L'action finit à $55$ €. Que gagne ou perd le vendeur ?

--- solution ---

1. Le droit vaut $\max(62 - 55 ; 0) = 7$ €, dus par le vendeur.
2. Gain net : $2{,}20 - 7 = -4{,}80$ €. Au pire, l'action finit à $0$ € : $2{,}20 - 62 = -59{,}80$ €.
:::

| Position | Gagne si | Perte la plus grande |
|---|---|---|
| Call acheté | le cours monte assez | la prime |
| Put acheté | le cours baisse assez | la prime |
| Put vendu | le cours ne baisse pas trop | $K - P$ |
| Call vendu, sans l'action | le cours ne monte pas trop | sans plafond |

:::point id=P1 type=nombre reponse="-6.60" unite="€"
Exemple fictif. Un investisseur vend $2{,}40$ € un call de prix d'exercice $66$ €, sans détenir l'action. Elle finit à $75$ €. Quel est son gain net, en euros, avec son signe ?
:::

## Le prix de l'attente {#S2}

:::definition id=def-valeur-temps titre="Deux étages dans un prix"
- **Valeur intrinsèque** : ce que l'option rapporterait si l'échéance était maintenant. $\max(S_0 - K ; 0)$ pour un call, $\max(K - S_0 ; 0)$ pour un put, où $S_0$ est le cours d'aujourd'hui.
- **Valeur temps** : le prix de l'option moins sa valeur intrinsèque.

À l'échéance, la valeur temps est nulle.
:::

La valeur temps paie l'incertitude qui reste. Elle fond quand l'échéance approche, si rien d'autre ne change. Elle est presque toujours positive, mais pas dans tous les cas : le chapitre suivant montrera une exception.

:::exemple titre="Démonter deux prix"
Exemple fictif. L'action vaut $67$ €. Un call de prix d'exercice $63$ € cote $6{,}80$ €, un put de prix d'exercice $63$ € cote $2{,}65$ €.

--- solution ---

1. Call : $67 - 63 = 4$ € de valeur intrinsèque, $6{,}80 - 4 = 2{,}80$ € de valeur temps.
2. Put : $\max(63 - 67 ; 0) = 0$ €. Tout son prix, $2{,}65$ €, est de la valeur temps.
:::

:::definition id=def-exercice titre="Quand peut-on exercer ?"
- Option **européenne** : seulement à l'échéance.
- Option **américaine** : n'importe quel jour jusqu'à l'échéance.

Ces mots ne disent rien du pays de cotation. Une option cotée, européenne ou américaine, peut aussi se revendre avant l'échéance.
:::

Exercer rapporte la valeur intrinsèque. Revendre rapporte le prix entier. Tant que la valeur temps est positive, revendre donne donc davantage. Exercer tôt peut se défendre dans quelques cas, par exemple avant un dividende : ils sont étudiés dans un prochain module.

:::point id=P2 type=nombre reponse="1.10" unite="€"
Exemple fictif. L'action vaut $58$ €. Un put de prix d'exercice $63$ €, à trois semaines de l'échéance, cote $6{,}10$ €. Quelle est sa valeur temps, en euros ?
:::

## Assurer ce qu'on détient {#S3}

:::propriete id=prop-put-protection titre="Le put de protection"
On détient une action payée $S_0$ et on achète un put de prix d'exercice $K$ au prix $P$ : c'est un **put de protection** (*protective put*). À l'échéance, le gain net est
$$\max(S_T ; K) - (S_0 + P).$$
:::

:::demonstration de=prop-put-protection
On a dépensé $S_0 + P$. Regardons ce que l'on possède à l'échéance.

- Si $S_T < K$ : l'action vaut $S_T$ et le put $K - S_T$. Leur somme est $K$.
- Si $S_T \geq K$ : l'action vaut $S_T$ et le put $0$. Leur somme est $S_T$.

Dans les deux cas, on possède le plus grand des deux nombres $S_T$ et $K$. On retire la dépense.
:::

La perte est donc au plus de $S_0 + P - K$, et le seuil est $S_0 + P$. Si le cours ne bouge pas, on perd la prime : une protection se paie, comme une assurance.

:::exemple titre="Un plancher pour une action"
Exemple fictif. Une action payée $65$ €, un put de prix d'exercice $60$ € à $2{,}25$ €. Quel est le pire cas ? Et le gain si l'action finit à $72$ € ?

--- solution ---

1. Dépense : $65 + 2{,}25 = 67{,}25$ €. Au pire, on revend à $60$ € : $60 - 67{,}25 = -7{,}25$ €.
2. À $72$ € : $72 - 67{,}25 = 4{,}75$ €, contre $7$ € sans le put.
:::

:::finance faits="sp500_baisse_2007_2009_pct"
Entre le $9$ octobre $2007$ et le $9$ mars $2009$, l'indice américain S&P 500 a perdu $56{,}78$ %, dividendes ignorés. Sur une base de $100$ €, il ne restait que $43{,}22$ €. Un put de prix d'exercice $90$ €, supposé payé $4$ € et arrivant à échéance le dernier jour, aurait ramené la perte à $100 + 4 - 90 = 14$ €. L'option est inventée. Et ce calcul est fait après coup : ceux qui achetaient des puts les années calmes payaient, eux, pour rien.
:::

:::point id=P3 type=nombre reponse="69.30" unite="€"
Exemple fictif. Tu détiens une action payée $67$ € et tu achètes un put de prix d'exercice $61$ € à $2{,}30$ €. À partir de quel cours final ne perds-tu plus d'argent, en euros ?
:::

## Vendre sa hausse {#S4}

:::propriete id=prop-call-couvert titre="Le call couvert"
On détient une action payée $S_0$ et on vend un call de prix d'exercice $K$ au prix $C$ : c'est un **call couvert** (*covered call*). À l'échéance, le gain net est
$$\min(S_T ; K) - (S_0 - C).$$
:::

:::demonstration de=prop-call-couvert
On a dépensé $S_0 - C$, puisque la prime est encaissée.

- Si $S_T \leq K$ : le call n'est pas exercé. On possède l'action, qui vaut $S_T$.
- Si $S_T > K$ : le call est exercé. On livre l'action et on reçoit $K$.

Dans les deux cas, on finit avec le plus petit des deux nombres $S_T$ et $K$. On retire la dépense.
:::

Le gain est plafonné à $K - S_0 + C$. Le seuil descend à $S_0 - C$. Le montage fait mieux que l'action seule tant que $S_T < K + C$, et moins bien au-delà.

:::attention
« Couvert » veut dire : je possède l'action que j'ai promis de livrer. Ce n'est pas une protection contre la baisse. Si l'action s'effondre, on perd presque autant que sans rien vendre : la prime n'est qu'un petit coussin.
:::

:::exemple titre="Un plafond, un coussin"
Exemple fictif. Une action payée $61$ €, un call de prix d'exercice $67$ € vendu $1{,}70$ €. Que gagne-t-on à $64$ €, à $75$ € et à $50$ € ?

--- solution ---

1. Dépense : $61 - 1{,}70 = 59{,}30$ €. À $64$ € : $64 - 59{,}30 = 4{,}70$ €.
2. À $75$ €, on livre à $67$ € : $67 - 59{,}30 = 7{,}70$ €, le maximum.
3. À $50$ € : $50 - 59{,}30 = -9{,}30$ €, contre $-11$ € sans le call.
:::

:::point id=P4 type=nombre reponse="-9.50" unite="€"
Exemple fictif. Tu détiens une action payée $58$ € et tu vends un call de prix d'exercice $64$ € à $1{,}50$ €. L'action finit à $47$ €. Quel est ton gain net, en euros, avec son signe ?
:::

## Additionner des pentes {#S5}

:::definition id=def-pentes titre="La signature d'un montage"
La **signature** d'un montage est le couple (pente du gain net quand $S_T$ est sous tous les prix d'exercice ; pente quand $S_T$ est au-dessus de tous).

- Action : $(1\,; 1)$.
- Call acheté : $(0\,; 1)$. Call vendu : $(0\,; -1)$.
- Put acheté : $(-1\,; 0)$. Put vendu : $(1\,; 0)$.

La signature d'un montage est la somme des signatures de ses contrats, chacune multipliée par le nombre de contrats.
:::

Les primes n'y paraissent pas : elles montent ou descendent le dessin sans l'incliner. La signature ne dit pas tout, car deux montages peuvent différer au milieu. Mais elle dit l'essentiel : qui souffre si le cours s'effondre, et qui souffre s'il s'envole.

- Action et put acheté : $(1\,; 1) + (-1\,; 0) = (0\,; 1)$, la forme d'un call acheté.
- Action et call vendu : $(1\,; 1) + (0\,; -1) = (1\,; 0)$, la forme d'un put vendu.

C'est un constat sur les formes. Le chapitre suivant en tire une égalité entre les prix.

:::exemple titre="Deux calls, un couloir"
Exemple fictif. On achète un call $62$ à $4{,}10$ € et on vend un call $68$ à $1{,}80$ €, même échéance, sans l'action. Quelle est la forme, et quels sont le pire et le meilleur cas ?

--- solution ---

1. Signature : $(0\,; 1) + (0\,; -1) = (0\,; 0)$. Plat des deux côtés, montant au milieu.
2. Mise : $4{,}10 - 1{,}80 = 2{,}30$ €, perdue sous $62$ €.
3. Au-dessus de $68$ € : $6 - 2{,}30 = 3{,}70$ €.
:::

:::python
```python
def call(s, k):
    return max(s - k, 0)

def couloir(s):
    return call(s, 62) - call(s, 68) - 2.3

for s in [55, 65, 80]:
    print(s, round(couloir(s), 2))
```

```sortie
55 -2.3
65 0.7
80 3.7
```
:::

:::point id=P5 type=nombre reponse="2"
Un montage sur une même action, à une même échéance : $1$ action détenue, $4$ calls achetés, $1$ put vendu. De combien d'euros le gain net change-t-il pour un euro de hausse, quand le cours est sous tous les prix d'exercice ? Donne le signe s'il est négatif.
:::

## Comme en entretien {#S6}

Devant un montage inconnu, trois questions dans l'ordre : combien sort de la poche aujourd'hui ? Que valent les deux pentes extrêmes ? Où sont les coudes ? Avec cela, le dessin est fait.

:::exemple titre="« Je suis couvert, donc je dors tranquille »"
Exemple fictif. Un client détient une action payée $64$ €. Il a vendu un call de prix d'exercice $70$ € à $1{,}40$ €. Que lui répondre ?

--- solution ---

1. **Comment y penser.** La signature : $(1\,; 1) + (0\,; -1) = (1\,; 0)$. À gauche, il perd un euro par euro, comme avant. Il gagne au plus $70 - 64 + 1{,}40 = 7{,}40$ € et peut perdre jusqu'à $64 - 1{,}40 = 62{,}60$ €.
2. **À voix haute.** « Vous êtes couvert contre la hausse, pas contre la baisse. Vous avez vendu le haut du dessin et gardé tout le bas. Si c'est la chute qui vous inquiète, c'est un put qu'il faut regarder, et il se paie. »
:::

:::resume
- L'acheteur paie pour choisir et perd au plus sa prime. Le vendeur est payé pour obéir et peut perdre bien plus.
- Prix d'une option : valeur intrinsèque plus valeur temps. À l'échéance, il ne reste que la première.
- Exercer donne la valeur intrinsèque ; revendre donne le prix entier.
- Put de protection : $\max(S_T ; K) - (S_0 + P)$. Un plancher, payé d'une prime.
- Call couvert : $\min(S_T ; K) - (S_0 - C)$. Une prime, payée d'un plafond, sans vrai plancher.
- La signature, pente à gauche et pente à droite, s'additionne contrat par contrat.
:::

:::references
- [hull-options] couvre : les positions sur options, la valeur intrinsèque et la valeur temps, les stratégies simples, en anglais.
- [mit-15-401] couvre : les options et leurs profils de gain, en anglais.
- [cfa-programme] couvre : la place des options dans un programme professionnel, vue d'ensemble.
:::
