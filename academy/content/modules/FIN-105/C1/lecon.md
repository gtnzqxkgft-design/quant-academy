## Une somme, deux dates {#S1}

:::presentation
On te doit trois millions ce soir. On te propose six millions, étalés sur vingt-cinq ans, à partir de dans dix ans. Le double, vraiment ? Une somme d'argent n'a de sens qu'avec sa date. Ce chapitre t'apprend à la faire voyager dans le temps, puis à donner un prix à toute une file de paiements : un salaire, un loyer, un prêt, une retraite. C'est l'outil de base de la finance.
:::

:::objectifs
- Ramener une somme future à aujourd'hui, et comparer des offres payées à des dates différentes.
- Calculer la valeur d'une file de versements égaux, croissants ou sans fin.
- Dire à quelle date la formule donne sa valeur, même si les versements commencent tard ou tout de suite.
- Passer d'un taux annuel à un taux mensuel, et retrouver un taux ou une durée cachés dans une offre.
:::

Dans tout le chapitre, les impôts et les frais sont ignorés. « $5$ % par an » veut dire que $100$ € deviennent $105$ € au bout d'un an. Les versements tombent en fin de période.

:::definition id=def-voyage titre="Capitaliser, actualiser"
Au taux $r$ par an (en décimal), une somme $V_0$ devient $V_n = V_0 \times (1 + r)^n$ après $n$ années : c'est **capitaliser**. Dans l'autre sens, $V_0 = \dfrac{V_n}{(1 + r)^n}$ : c'est **actualiser**. $V_0$ est la **valeur actuelle**, $V_n$ la **valeur future**.
:::

Reculer d'un an n'est pas retirer $5$ %. Si une prime de $1\,000$ € tombe dans un an, $950$ € ce soir ne suffisent pas : placés à $5$ %, ils donnent $997{,}50$ €. La bonne somme est $\dfrac{1\,000}{1{,}05} = 952{,}38$ €.

:::definition id=def-meme-date titre="Une seule date pour comparer"
On n'additionne et on ne compare que des sommes ramenées à la **même date**. Le choix de cette date ne change pas le classement : passer d'une date à l'autre multiplie toutes les valeurs par le même nombre. Le choix du **taux**, lui, peut le changer.
:::

:::exemple titre="Trois offres pour une prime"
Exemple fictif, à $5$ % par an. A : $40\,000$ € maintenant. B : $44\,000$ € dans deux ans. C : $20\,000$ € maintenant et $23\,000$ € dans trois ans. Laquelle vaut le plus ?

--- solution ---

1. B, vue d'aujourd'hui : $\dfrac{44\,000}{1{,}05^2} = 39\,909$ €.
2. C, vue d'aujourd'hui : $20\,000 + \dfrac{23\,000}{1{,}05^3} = 39\,868$ €.
3. A vaut $40\,000$ € : elle gagne, de peu. À $2$ %, B vaudrait $42\,291$ € et C $41\,673$ € : l'ordre se retourne.
:::

:::finance faits="livret_a_taux_aout_2026_pct"
Le taux du Livret A est de $1{,}7$ % par an depuis le 1er août 2026. S'il ne bougeait plus, il faudrait y placer $\dfrac{5\,000}{1{,}017^4} = 4\,674$ € pour avoir $5\,000$ € dans quatre ans. C'est un calcul sous hypothèse : ce taux est révisé régulièrement.
:::

:::point id=P1 type=nombre reponse="13770" unite="€" tolerance="1"
Exemple fictif. Un tournoi te doit $6\,000$ € dans un an et $9\,000$ € dans trois ans. L'argent rapporte $4$ % par an. Combien vaut cette promesse aujourd'hui, en € ? Arrondis à l'euro.
:::

## Une file de paiements {#S2}

:::propriete id=prop-somme titre="La somme géométrique"
Pour $q \neq 1$ : $1 + q + q^2 + \dots + q^{n-1} = \dfrac{1 - q^n}{1 - q}$. Il y a $n$ termes.
:::

:::demonstration de=prop-somme
**Idée.** Décaler la somme d'un cran, puis soustraire.

1. On appelle $S$ la somme. Alors $q \times S = q + q^2 + \dots + q^n$.
2. On soustrait : presque tout s'efface, $S - qS = 1 - q^n$.
3. Donc $(1 - q) \times S = 1 - q^n$. Comme $q \neq 1$, on peut diviser par $1 - q$.
:::

:::definition id=def-rente titre="Rente et facteur de rente"
Une **rente** est une file de versements réguliers. Le **facteur de rente** $A_n = \dfrac{1 - (1 + r)^{-n}}{r}$ est la valeur de $1$ € par période, pendant $n$ périodes, un cran avant le premier versement. Pour un versement $C$ : $V = C \times A_n$.
:::

L'exposant négatif n'a rien de nouveau : $(1 + r)^{-n}$ est une autre écriture de $\dfrac{1}{(1 + r)^n}$. Sur la calculatrice, la première va plus vite.

:::propriete id=prop-rente titre="La valeur d'une rente"
Avec $r > 0$ et le premier versement dans un an, $n$ versements annuels de $C$ € valent aujourd'hui $V = C \times \dfrac{1 - (1 + r)^{-n}}{r}$.
:::

:::demonstration de=prop-rente
**Idée.** Avancer toute la file d'un an : elle se superpose à elle-même, sauf aux deux bouts.

1. Payée un an plus tôt, la file vaut $(1 + r) \times V$.
2. Les deux files ont les mêmes versements, de l'année $1$ à l'année $n - 1$. On soustrait : il reste $C$, payé ce soir, moins le dernier versement, qui vaut $\dfrac{C}{(1 + r)^n}$ aujourd'hui.
3. Donc $r \times V = C - \dfrac{C}{(1 + r)^n}$. On divise par $r$.

C'est aussi une somme géométrique, de premier terme $\dfrac{C}{1 + r}$ et de raison $q = \dfrac{1}{1 + r}$.
:::

Si le taux est nul, la formule divise par zéro. La valeur, elle, est simple : $V = n \times C$, puisque attendre ne coûte rien.

:::exemple titre="Vingt ans de contrat"
Exemple fictif. Une marque verse $1\,000$ € par an pendant vingt ans, premier versement dans un an, à $4$ %. Que vaut le contrat aujourd'hui ?

--- solution ---

1. $A_{20} = \dfrac{1 - 1{,}04^{-20}}{0{,}04} = 13{,}5903$.
2. $1\,000 \times 13{,}5903 = 13\,590$ €, et non $20\,000$.
3. Sur dix ans : $8\,111$ €. Sur quarante : $19\,793$ €. Doubler la durée ne double pas la valeur.
:::

:::python
```python
valeur = 0
for annee in range(1, 21):                      # les années 1 à 20
    valeur = valeur + 1000 / 1.04 ** annee      # chaque versement recule de son attente
print(round(valeur, 2))
print(round(1000 * (1 - 1.04 ** -20) / 0.04, 2))   # la formule
```

```sortie
13590.33
13590.33
```
:::

:::definition id=def-avant titre="Où la formule pose la valeur"
$C \times A_n$ est la valeur **une période avant le premier versement**. Premier versement dans un an : la valeur est à aujourd'hui. Dans six ans : elle est à l'année $5$, et il reste cinq ans à reculer. Tout de suite : elle est un an dans le passé, et il faut avancer d'un an.
:::

:::exemple titre="Un contrat différé"
Exemple fictif. Six versements de $30\,000$ €, un par an, le premier dans cinq ans, à $4$ %. Que vaut le contrat aujourd'hui ?

--- solution ---

1. La formule : $30\,000 \times 5{,}2421 = 157\,264$ €.
2. Sa date : un an avant l'année $5$, donc l'année $4$.
3. Le voyage : $\dfrac{157\,264}{1{,}04^4} = 134\,430$ €.
:::

Pour connaître la valeur **à la fin** d'une épargne, on fait voyager la valeur d'aujourd'hui dans l'autre sens. Avec $6\,000$ € par an pendant dix ans à $4$ %, la file vaut $48\,665$ € aujourd'hui, donc $48\,665 \times 1{,}04^{10} = 72\,037$ € juste après le dernier versement.

:::attention
Deux années se perdent facilement : diviser par $(1 + r)^5$ parce que le premier versement est dans cinq ans, ou garder la formule telle quelle quand le premier versement est immédiat. Dessine la frise, elle tranche.
:::

:::point id=P2 type=nombre reponse="15952" unite="€" tolerance="8"
Exemple fictif. Un contrat versera $3\,000$ € par an pendant huit ans, le premier versement dans cinq ans. Le taux est de $5$ % par an. Combien vaut-il aujourd'hui, en € ? Arrondis à l'euro.
:::

## Sans fin, ou de plus en plus {#S3}

Une rente sans fin vaut $V = \dfrac{C}{r}$, premier versement dans un an : ce capital produit $C$ € d'intérêts chaque année sans diminuer. Un loyer de $50$ k€ par an, à $5$ %, vaut donc $1\,000$ k€ s'il ne s'arrête jamais. Sur $n$ années, il en manque $1\,000 \times 1{,}05^{-n}$ : après $62$ ans, moins de $5$ %.

:::propriete id=prop-croissante titre="La rente croissante"
Premier versement $C$ dans un an, puis une hausse $g$ par an, $n$ versements en tout. Si $r \neq g$ : $V = C \times \dfrac{1 - \left(\frac{1 + g}{1 + r}\right)^n}{r - g}$. Si $r = g$ : $V = \dfrac{n \times C}{1 + r}$.
:::

:::demonstration de=prop-croissante
**Idée.** Vus d'aujourd'hui, les versements forment une suite géométrique.

1. Le premier vaut $\dfrac{C}{1 + r}$. Chaque année ajoute une hausse et une attente : on multiplie par $q = \dfrac{1 + g}{1 + r}$.
2. Si $q \neq 1$ : $V = \dfrac{C}{1 + r} \times \dfrac{1 - q^n}{1 - q}$.
3. Or $(1 + r)(1 - q) = (1 + r) - (1 + g) = r - g$. D'où la formule.
4. Si $r = g$, alors $q = 1$ : les $n$ versements valent tous $\dfrac{C}{1 + r}$.
:::

:::exemple titre="Un salaire qui grimpe"
Exemple fictif. $120$ k€ dans un an, puis $3$ % de plus chaque année, cinq salaires, à $5$ %. Que valent-ils aujourd'hui ?

--- solution ---

1. $V = 120 \times \dfrac{1 - \left(\frac{1{,}03}{1{,}05}\right)^5}{0{,}05 - 0{,}03} = 550{,}1$ k€.
2. Sans hausse : $120 \times A_5 = 519{,}5$ k€. L'augmentation ajoute donc environ $31$ k€.
3. Additionnés sans leur date, les salaires feraient $637{,}1$ k€ : trop.
:::

Sur une durée finie, la hausse peut dépasser le taux : la formule reste juste, avec un haut et un bas négatifs tous les deux. Une rente croissante **sans fin** demande plus de prudence ; elle attend le chapitre sur les actions.

:::point id=P3 type=nombre reponse="212.9" unite="k€" tolerance="0.2"
Exemple fictif. Un contrat paie $40$ k€ dans un an, puis $2$ % de plus chaque année, six versements en tout. Le taux est de $5$ % par an. Combien vaut-il aujourd'hui, en k€ ? Arrondis au dixième.
:::

## Quel taux, combien de temps ? {#S4}

:::definition id=def-taux-equivalent titre="Taux équivalent"
Deux taux de périodes différentes sont **équivalents** s'ils donnent le même résultat sur un an. Pour un mois : $(1 + r_m)^{12} = 1 + r$, donc $r_m = (1 + r)^{1/12} - 1$. À $6$ % par an, cela fait $0{,}487$ % par mois, et non $0{,}5$.
:::

La formule de la rente demande un taux de la **même période** que les versements. Pour $500$ € par mois pendant $36$ mois à $6$ % par an, on prend le taux du mois : $16\,474$ €. Avec $6$ % par mois, on trouverait $7\,310$ €, ce qui n'a pas de sens.

:::attention
Certains contrats annoncent un taux annuel qu'ils divisent simplement par douze. Il faut alors suivre le contrat : son taux réel sur un an est un peu plus élevé que celui affiché. À $6$ % divisés par douze, on paie $6{,}17$ % par an.
:::

:::propriete id=prop-duree titre="Retrouver le taux ou la durée"
Si $V_n = V_0 \times (1 + r)^n$, avec des sommes et un taux positifs : le taux est $r = \left(\dfrac{V_n}{V_0}\right)^{1/n} - 1$, et la durée est $n = \dfrac{\ln(V_n / V_0)}{\ln(1 + r)}$.
:::

:::demonstration de=prop-duree
**Idée.** Isoler la puissance, puis la défaire.

1. On divise par $V_0$ : $(1 + r)^n = \dfrac{V_n}{V_0}$.
2. Pour trouver $r$, on élève à la puissance $\dfrac{1}{n}$, puis on retire $1$.
3. Pour trouver $n$, on prend le logarithme : $n \times \ln(1 + r) = \ln\left(\dfrac{V_n}{V_0}\right)$, et on divise par $\ln(1 + r)$, qui n'est pas nul.
:::

:::exemple titre="Combien de retraits ?"
Exemple fictif. $500\,000$ € sont placés à $4$ %. On retire $30\,000$ € à la fin de chaque année. Combien de retraits complets ? Et avec $20\,000$ € ?

--- solution ---

1. La cagnotte est le prix d'une rente : $30\,000 \times \dfrac{1 - 1{,}04^{-n}}{0{,}04} = 500\,000$, donc $1{,}04^{-n} = \dfrac{1}{3}$.
2. $n = \dfrac{\ln 3}{\ln 1{,}04} = 28{,}01$ : vingt-huit retraits.
3. Avec $20\,000$ €, on tombe sur $1{,}04^{-n} = 0$, qui n'a pas de solution. C'est normal : les intérêts de l'année, $20\,000$ €, paient le retrait. La cagnotte ne se vide jamais.
:::

:::point id=P4 type=nombre reponse="20" unite="retraits"
Exemple fictif. $90\,000$ € sont placés à $3$ % par an. On retire $6\,000$ € à la fin de chaque année. Combien de retraits **complets** peut-on faire ?
:::

## Comme en entretien {#S5}

Trois questions suffisent pour presque tous les problèmes : quelle date ? quel sens ? quel calcul ?

:::exemple titre="Trois millions ce soir, ou six millions plus tard ?"
Exemple fictif. Un club doit $3$ M€ à une joueuse, tout de suite. Il propose à la place $250$ k€ par an pendant $25$ ans, premier versement dans dix ans. Son argent rapporte $5$ % par an, à risque égal. Que lui dis-tu ?

--- solution ---

1. **Comment y penser.** La formule, sa date, le voyage. $250 \times 14{,}0939 = 3\,523{,}5$ k€, posés à l'année $9$.
2. Aujourd'hui : $\dfrac{3\,523{,}5}{1{,}05^9} = 2\,271$ k€, soit $2{,}27$ M€. L'offre atteint $3$ M€ quand le taux descend à environ $3{,}54$ %.
3. **À voix haute.** « L'offre vaut deux millions trois, pas six. Je garde les trois millions, sauf si mon argent rapporte moins de trois et demi pour cent. »
:::

:::exemple titre="À mi-chemin d'un prêt"
Exemple fictif. $200$ k€ empruntés sur vingt ans à $4$ %, remboursés par $14{,}716$ k€ à la fin de chaque année. Que doit-on encore après dix paiements ?

--- solution ---

1. **Comment y penser.** La dette est la valeur des paiements **restants** : $14{,}716 \times A_{10} = 119{,}4$ k€.
2. C'est $60$ % du prêt, et non la moitié : au début, une grosse part de chaque paiement couvre des intérêts.
3. **À voix haute.** « Je ne regarde pas ce qui a été payé, je valorise ce qui reste à payer. À mi-chemin, il reste soixante pour cent. »
:::

:::exemple titre="Trois fois sans frais, ou presque"
Exemple fictif. $10\,000$ € maintenant, ou trois paiements de $3\,500$ €, tout de suite, dans un mois et dans deux mois. Quel taux se cache dans la seconde offre ?

--- solution ---

1. **Comment y penser.** Au taux caché, les deux offres valent autant ce soir. Avec $q = \dfrac{1}{1 + r}$ : $1 + q + q^2 = \dfrac{10\,000}{3\,500}$.
2. La racine positive est $q = 0{,}9516$, donc $r = 5{,}09$ % **par mois**, soit $81$ % par an.
3. **À voix haute.** « Les cinq pour cent portent sur une somme que je rends presque aussitôt. Le vrai taux est de cinq pour cent par mois. »
:::

:::resume
- Avancer multiplie par $(1 + r)^n$, reculer divise par $(1 + r)^n$. Reculer n'est pas retirer un pourcentage.
- On ne compare et on n'additionne que des sommes à la même date.
- Rente : $V = C \times \dfrac{1 - (1 + r)^{-n}}{r}$, posée une période avant le premier versement.
- Sans fin : $\dfrac{C}{r}$. Croissante : on divise par $r - g$, et le haut contient $\dfrac{1 + g}{1 + r}$.
- Le taux et les versements ont la même période. Un taux annuel ne se divise pas par douze, sauf si le contrat le dit.
- Erreurs fréquentes : additionner des dates différentes, se tromper d'une année, diviser un taux par douze.
:::

:::references
- [openstax-finance] couvre : la valeur temps de l'argent, les rentes et les taux équivalents, en anglais.
- [mit-15-401] couvre : la valeur actuelle, les rentes et les rentes croissantes, en anglais.
- [bkm-investments] couvre : l'usage de la valeur actuelle pour les placements, en anglais.
:::
