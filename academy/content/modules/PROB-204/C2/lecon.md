## Deux stagiaires, deux pentes {#S1}

:::presentation
Une enseigne essaie des ateliers de jardinage gratuits dans cinq magasins. La droite monte, le directeur crie victoire. Mais cinq autres magasins auraient donné une autre droite, et peut-être une droite qui descend. Ce chapitre mesure ce tremblement. Tu sauras calculer l'erreur type d'une pente, en tirer un intervalle honnête, dire ce qu'une p-valeur mesure et ce qu'elle ne mesure pas, et refuser un résultat « significatif » qui fait perdre de l'argent.
:::

:::objectifs
- Distinguer la vraie pente, fixe et inconnue, de l'estimation, qui change à chaque tirage.
- Calculer l'erreur type d'une pente, et la réduire avec trois leviers.
- Construire un intervalle de confiance à $95$ %, avec le bon multiplicateur quand les points sont peu nombreux.
- Dire ce que mesure une p-valeur, sans la prendre pour la probabilité qu'il n'y ait pas d'effet.
- Séparer trois questions : est-ce sûr, est-ce grand, est-ce utile ?
:::

Les jardineries, actions commerciales et sites de ce chapitre sont des exemples fictifs. Les nombres sur SPY, un fonds qui suit le S&P 500, viennent de ses cours de 2025.

Le fil du chapitre est un dossier qu'on ouvre trois fois. Une enseigne de $1\,200$ jardineries essaie des ateliers gratuits. Nora, stagiaire, relève cinq magasins tirés au hasard. Un tirage au sort leur a donné des budgets de $1$, $2$, $3$, $4$ et $5$ k€. Leur marge en plus par rapport à la semaine d'avant, sans compter le coût des ateliers, vaut $2$, $4$, $5$, $4$ et $5$ k€. La droite des moindres carrés est $\hat y = 2{,}2 + 0{,}6x$.

Karim, second stagiaire, fait le même travail avec cinq autres magasins : $4$, $3$, $5$, $2$ et $4$ k€. Sa droite est $\hat y = 3{,}9 - 0{,}1x$. Aucun des deux ne s'est trompé.

:::definition id=def-estimation titre="Vraie pente et estimation"
Dans le modèle $y = \beta_0 + \beta_1 x + \varepsilon$, la **vraie pente** $\beta_1$ est celle de toute la population. Elle est fixe et inconnue.

L'**estimation** $\hat\beta_1$ est la pente calculée sur un échantillon. Elle change d'un échantillon à l'autre.

L'**erreur** $\varepsilon$ est l'écart entre une observation et la vraie droite : on ne la voit jamais. Le **résidu** $e$ est l'écart entre cette observation et la droite calculée : on le voit toujours.
:::

:::attention
Deux estimations ne forment pas des bornes. Rien n'oblige la vraie pente, ni celle d'un troisième stagiaire, à tomber entre $-0{,}1$ et $0{,}6$.
:::

## Mesurer le tremblement {#S2}

On n'a qu'un échantillon, et l'on veut savoir de combien la pente aurait pu bouger. Trois choses la calment : plus d'observations, moins de bruit autour de la droite, des $x$ plus écartés. Pose une règle sur deux doigts presque collés, elle bascule au moindre geste ; écarte les doigts, elle tient.

:::definition id=def-erreur-type titre="Erreur type d'une pente"
L'**erreur type** (en anglais *standard error*, notée $\mathrm{ES}$) estime l'écart-type de $\hat\beta_1$ d'un échantillon à l'autre :
$$\mathrm{ES} = \dfrac{s}{\sqrt{S_{xx}}} \quad \text{avec} \quad s = \sqrt{\dfrac{\mathrm{SCR}}{n-2}}.$$
$\mathrm{SCR}$ est la somme des carrés des résidus, $s$ l'écart-type des résidus et $S_{xx} = \sum_i (x_i - \bar x)^2$ l'étalement des $x$. On divise par $n - 2$ parce que deux nombres, la pente et l'ordonnée à l'origine, ont déjà été choisis sur les données.
:::

La formule suppose des observations tirées au hasard dans une même population, et des erreurs de moyenne nulle, de même dispersion, sans lien entre elles ni avec $x$.

:::propriete id=prop-variance titre="D'où vient la formule (facultatif)"
Si les erreurs sont indépendantes et de même variance $\sigma^2$, et si les $x_i$ sont fixés, alors
$$V(\hat\beta_1) = \dfrac{\sigma^2}{S_{xx}}.$$
:::

:::demonstration de=prop-variance
**Idée.** La pente est une somme des $y_i$, chacun multiplié par un nombre qui ne dépend que des $x$.

1. Comme $\sum_i (x_i - \bar x) = 0$, on a $S_{xy} = \sum_i (x_i - \bar x)\,y_i$. Donc $\hat\beta_1 = \sum_i w_i\,y_i$ avec $w_i = \dfrac{x_i - \bar x}{S_{xx}}$.
2. Les $x_i$ sont fixés : chaque $y_i$ a pour variance celle de son erreur, $\sigma^2$.
3. Les erreurs sont indépendantes, donc les variances s'additionnent, et $V(aX) = a^2 V(X)$ : $V(\hat\beta_1) = \sigma^2 \sum_i w_i^2$.
4. Or $\sum_i w_i^2 = \dfrac{\sum_i (x_i - \bar x)^2}{S_{xx}^2} = \dfrac{S_{xx}}{S_{xx}^2} = \dfrac{1}{S_{xx}}$.
5. On ne connaît pas $\sigma$ : on le remplace par $s$, et l'on prend la racine.
:::

:::exemple titre="L'erreur type de Nora"
Résidus : $-0{,}8$ ; $0{,}6$ ; $1$ ; $-0{,}6$ ; $-0{,}2$ k€. Budgets : $1$ à $5$ k€.

--- solution ---

1. $\mathrm{SCR} = 0{,}64 + 0{,}36 + 1 + 0{,}36 + 0{,}04 = 2{,}4$.
2. $s = \sqrt{\dfrac{2{,}4}{3}} \approx 0{,}894$ k€.
3. $S_{xx} = 4 + 1 + 0 + 1 + 4 = 10$.
4. $\mathrm{ES} = \dfrac{0{,}894}{\sqrt{10}} \approx 0{,}283$, dans la même unité que la pente : k€ de marge par k€ d'ateliers.
:::

:::exemple titre="Six mesures, deux plans"
On étudie un ressort avec six masses. Plan A : $1, 2, 3, 3, 4, 5$ centaines de grammes. Plan B : $1, 1, 1, 5, 5, 5$. Le bruit est le même. Lequel donne la pente la plus sûre ?

--- solution ---

1. Les deux plans ont pour moyenne $3$. $S_{xx}$ vaut $10$ pour A et $24$ pour B.
2. L'erreur type du plan B est plus petite, d'un facteur $\sqrt{2{,}4} \approx 1{,}55$, sans une mesure de plus.
3. Le prix à payer : avec deux masses seulement, on ne verrait pas une courbe.
:::

:::attention
Ne prends pas $s$ pour l'erreur type. $s$ décrit la dispersion des magasins autour de la droite : en visiter davantage ne les rend pas plus semblables. L'erreur type décrit ce qu'on ignore de la pente : quatre fois plus de magasins, avec des budgets répartis de la même façon, la divisent par $2$ environ.
:::

:::point id=P1 type=nombre reponse="0.25"
Une régression sur $14$ observations donne une somme des carrés des résidus de $48$, et $S_{xx} = 64$. Quelle est l'erreur type de la pente ? Donne la valeur exacte.
:::

## Cinq points ne sont pas cinq cents {#S3}

Pour un grand échantillon, on écrit « estimation plus ou moins deux erreurs types ». Nora obtiendrait de $0{,}03$ à $1{,}17$ : zéro serait exclu. Mais son erreur type vient de cinq points ; elle est elle-même très incertaine, et parfois beaucoup trop petite. Avec cinq points et des erreurs en cloche, cette règle n'attrape la vraie pente que $86$ fois sur $100$.

:::propriete id=prop-intervalle titre="Intervalle de confiance à 95 % (admis)"
Pour des erreurs en cloche, l'intervalle
$$\left[\hat\beta_1 - m \times \mathrm{ES} \; ; \; \hat\beta_1 + m \times \mathrm{ES}\right]$$
contient la vraie pente $95$ fois sur $100$, quand on répète toute l'expérience. Le multiplicateur $m$ dépend de $n - 2$ :

| $n - 2$ | $m$ |
|---|---|
| $3$ | $3{,}18$ |
| $4$ | $2{,}78$ |
| $5$ | $2{,}57$ |
| $6$ | $2{,}45$ |
| $8$ | $2{,}31$ |
| $10$ | $2{,}23$ |
| $18$ | $2{,}10$ |
| $38$ | $2{,}02$ |
| $60$ et plus | $2$ |
:::

Un tableur le donne par `LOI.STUDENT.INVERSE.BILATERALE(0,05 ; n − 2)`.

:::exemple titre="L'intervalle de Nora, puis celui de Karim"
Nora : pente $0{,}6$, erreur type $0{,}283$. Karim : pente $-0{,}1$, erreur type $0{,}412$. Se contredisent-ils ?

--- solution ---

1. $n - 2 = 3$ : le multiplicateur est $3{,}18$.
2. Nora : $0{,}6 \pm 0{,}90$, de $-0{,}30$ à $1{,}50$.
3. Karim : $-0{,}1 \pm 1{,}31$, de $-1{,}41$ à $1{,}21$.
4. Toutes les valeurs de $-0{,}30$ à $1{,}21$ sont dans les deux intervalles. Aucune contradiction : cinq magasins laissent beaucoup de place.
:::

:::attention
« Il y a $95$ % de chances que la vraie pente soit entre $-0{,}30$ et $1{,}50$ » est un contresens. Une fois l'intervalle calculé, tout est fixé : il contient la vraie pente, ou non. C'est la **méthode** qui l'attrape $95$ fois sur $100$.
:::

Deuxième ouverture du dossier : quarante magasins. La pente vaut $0{,}549$, l'erreur type $0{,}142$, et l'intervalle va de $0{,}26$ à $0{,}84$. Zéro est enfin exclu.

La précision se paie au carré. Pour diviser l'erreur type par $k$, il faut environ $k^2$ fois plus d'observations, réparties de la même façon : deux fois plus précis, $160$ magasins ; trois fois, $360$.

:::finance faits="spy_2025_moyenne_pct,spy_2025_ecart_type_pct,spy_2025_nb_rendements,spy_var_2025_pct"
En 2025, les 250 séances de SPY ont eu un rendement moyen de 0,0727 % et un écart-type de 1,2275 %. L'erreur type d'une moyenne vaut l'écart-type divisé par la racine du nombre d'observations : ici, environ 0,078 %. En supposant les séances sans lien entre elles, l'intervalle à 95 % de la moyenne va de −0,08 à 0,23 % : zéro est dedans. Le fonds a pourtant gagné 17,72 % dans l'année, en dollars, dividendes compris. Une seule année ne suffit pas à montrer que la hausse moyenne d'une séance n'est pas nulle.
:::

:::point id=P2 type=nombre reponse="2.49" tolerance="0.006"
Six jardins publics donnent une pente de $1{,}1$, avec une erreur type de $0{,}5$. Quelle est la borne haute de l'intervalle à $95$ % ? Lis le multiplicateur dans le tableau de cette section.
:::

## Et si les ateliers ne faisaient rien ? {#S4}

La comptable objecte : ces marges, les magasins les auraient faites sans ateliers, et la pente vient du hasard du tirage des budgets. Prenons-la au mot. Si les ateliers ne changent rien, les marges $2$, $4$, $5$, $4$ et $5$ auraient pu tomber dans n'importe quel ordre face aux budgets.

:::exemple titre="Compter les trente pentes du hasard"
Combien d'ordres donnent une pente d'au moins $0{,}6$, dans un sens ou dans l'autre ?

--- solution ---

1. Cinq marges, dont deux fois $4$ et deux fois $5$ : $\dfrac{5!}{2! \times 2!} = 30$ listes, également probables.
2. Deux listes donnent au moins $0{,}6$ : $2, 4, 5, 4, 5$ (pente $0{,}6$) et $2, 4, 4, 5, 5$ (pente $0{,}7$).
3. Les mêmes à l'envers donnent $-0{,}6$ et $-0{,}7$.
4. $\dfrac{4}{30} \approx 13$ % : le hasard fait aussi bien une fois sur sept ou huit.
:::

:::definition id=def-p-valeur titre="p-valeur"
La **p-valeur** est la probabilité, **si le vrai coefficient était nul et si les hypothèses du modèle tiennent**, d'obtenir une estimation au moins aussi éloignée de zéro.
:::

Le tableur la calcule à partir du rapport $t = \dfrac{\hat\beta_1}{\mathrm{ES}}$, qui dit à combien d'erreurs types de zéro on se trouve, avec `LOI.STUDENT.BILATERALE(ABS(t) ; n − 2)`. Pour Nora, $t \approx 2{,}12$ et la p-valeur vaut $0{,}124$. Ce n'est pas exactement $\dfrac{4}{30}$, car les deux calculs ne supposent pas la même chose, mais l'idée est la même.

:::definition id=def-significatif titre="Significatif au seuil de 5 %"
Un coefficient est dit **significatif** au seuil de $5$ % quand sa p-valeur est inférieure à $0{,}05$. Cela revient à dire que zéro est hors de l'intervalle de confiance à $95$ %. Ce n'est pas une taille.
:::

:::attention
Une p-valeur de $0{,}12$ ne dit pas « $12$ % de chances que les ateliers soient inutiles ». Le calcul **suppose** déjà qu'ils le sont. Et « non significatif » ne veut pas dire « sans effet » : cela veut dire que ces données ne permettent pas d'écarter zéro.
:::

Le programme suivant refait tout pour les deux stagiaires.

:::python
```python
def pente_et_es(x, y):
    n = len(x)
    mx = sum(x) / n
    my = sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx
    scr = sum((c - my - b * (a - mx)) ** 2 for a, c in zip(x, y))
    es = (scr / (n - 2) / sxx) ** 0.5
    return b, es

budgets = [1, 2, 3, 4, 5]
for nom, marges in [('Nora', [2, 4, 5, 4, 5]), ('Karim', [4, 3, 5, 2, 4])]:
    b, es = pente_et_es(budgets, marges)
    print(f'{nom} : pente {b:.2f}, erreur type {es:.3f}, t = {b / es:.2f}')
```

```sortie
Nora : pente 0.60, erreur type 0.283, t = 2.12
Karim : pente -0.10, erreur type 0.412, t = -0.24
```
:::

:::point id=P3 type=nombre reponse="1/3" forme=probabilite tolerance="0.005"
Trois magasins reçoivent au sort des budgets de $1$, $2$ et $3$ k€. Leurs marges en plus valent $1$, $4$ et $6$ k€, dans l'ordre des budgets. Si les budgets ne changent rien, quelle est la probabilité d'une pente au moins aussi éloignée de zéro ? Compte les ordres possibles.
:::

## Sûr n'est pas utile {#S5}

Troisième ouverture : trois cents magasins. La pente vaut $0{,}42$, l'erreur type $0{,}05$, l'intervalle va de $0{,}32$ à $0{,}52$. L'effet est sûr. Et pourtant, un euro d'ateliers rapporte au mieux $52$ centimes. Le seuil qui compte pour la décision n'est pas $0$, c'est $1$.

:::exemple titre="Cinq actions, deux seuils"
Marge gagnée par euro dépensé, intervalle à $95$ % : ateliers, de $0{,}32$ à $0{,}52$ ; livraison à vélo, de $-0{,}11$ à $3{,}91$ ; plan de jardin offert, de $1{,}3$ à $1{,}9$ ; musique d'ambiance, de $-0{,}2$ à $0{,}4$ ; carte de fidélité, de $0{,}8$ à $1{,}6$. Lesquelles sont rentables ?

--- solution ---

1. Tout l'intervalle au-dessus de $1$ : le plan de jardin est rentable.
2. Tout l'intervalle sous $1$ : les ateliers et la musique ne le sont pas. Les ateliers sont significatifs, la musique ne l'est pas ; la décision est la même.
3. $1$ dans l'intervalle : pour la livraison et la carte de fidélité, on ne sait pas. La carte est pourtant significative.
:::

:::exemple titre="La facture"
Le directeur veut des ateliers dans les $1\,200$ magasins, à $2$ k€ par magasin et par semaine. On suppose que chaque euro y aurait le même effet.

--- solution ---

1. Dépense : $2\,400$ k€ par semaine.
2. Avec une pente de $0{,}42$, l'enseigne perd $2\,400 \times 0{,}58 = 1\,392$ k€ par semaine.
3. Même avec $0{,}52$, la borne la plus favorable, elle perd $1\,152$ k€.
4. Réserve : on n'a mesuré que la marge de la semaine, pas les clients qui reviendront.
:::

:::attention
Une petite p-valeur ne prouve pas une cause. Ici, on peut parler d'un effet des ateliers parce que les budgets ont été **tirés au sort** : les magasins aux gros budgets ne sont ni meilleurs ni mieux placés, en moyenne. Si chaque gérant avait choisi son budget, la pente pourrait mesurer son talent.
:::

:::point id=P4 type=nombre reponse="6000" unite="€"
Un euro de prospectus rapporte entre $0{,}55$ et $0{,}85$ € de marge (intervalle à $95$ %). On prévoit d'en dépenser $40\,000$ €. Dans le cas le plus favorable de l'intervalle, combien perd-on ?
:::

## Comme en entretien {#S6}

Ces questions ont un point commun : la réponse rapide est fausse, et la bonne tient en deux phrases.

:::exemple titre="Combien de fausses victoires ?"
Sur $300$ actions testées, $20$ ont un effet réel. Le test repère un effet réel $60$ fois sur $100$ et sonne à tort $5$ fois sur $100$. Quelle part des résultats significatifs est fausse ?

--- solution ---

1. **Comment y penser.** Compte des actions. Vraies et repérées : $20 \times 0{,}6 = 12$.
2. Sans effet, mais significatives : $280 \times 0{,}05 = 14$.
3. $\dfrac{14}{26} \approx 54$ %.
4. **À dire.** « Les $5$ % portent sur les actions sans effet, pas sur les résultats significatifs. Quand les bonnes idées sont rares, une bonne partie des succès annoncés sont faux. »
:::

:::exemple titre="Le Nord et le Sud"
Nord : $0{,}30$, erreur type $0{,}10$. Sud : $0{,}20$, erreur type $0{,}12$. « L'effet existe au Nord, pas au Sud. » Es-tu d'accord ?

--- solution ---

1. **Comment y penser.** On étudie la différence, pas les deux verdicts. Elle vaut $0{,}10$.
2. Tirages indépendants : les variances s'additionnent. $\sqrt{0{,}10^2 + 0{,}12^2} \approx 0{,}156$.
3. $\dfrac{0{,}10}{0{,}156} \approx 0{,}64$ erreur type : rien ne distingue les deux régions.
4. **À dire.** « Il faut tester la différence. Ces données ne permettent pas de dire que les deux régions réagissent différemment. »
:::

:::resume
- La vraie pente $\beta_1$ est fixe et inconnue ; l'estimation $\hat\beta_1$ change à chaque tirage.
- $\mathrm{ES} = \dfrac{s}{\sqrt{S_{xx}}}$ : elle baisse avec plus d'observations, moins de bruit, des $x$ plus écartés. Diviser l'erreur type par $k$ demande environ $k^2$ fois plus d'observations.
- Intervalle à $95$ % : $\hat\beta_1 \pm m \times \mathrm{ES}$. Le multiplicateur $2$ vaut pour un grand échantillon ; pour cinq points, c'est $3{,}18$.
- $95$ % qualifie la méthode, pas l'intervalle que tu tiens.
- p-valeur : probabilité, si le vrai coefficient était nul et si les hypothèses du modèle tiennent, d'obtenir une estimation au moins aussi éloignée de zéro.
- « Significatif » n'est ni « grand », ni « utile », ni « causé par ». « Non significatif » n'est pas « sans effet ».
- Pour décider, compare l'intervalle entier au seuil qui compte : souvent ce que l'action coûte, pas zéro.
:::

:::references
- [openstax-business-statistics] couvre : l'intervalle de confiance, le test d'un coefficient et la régression simple ; en anglais.
- [mit-18-05] couvre : l'estimation, les intervalles de confiance et le sens d'une p-valeur, avec davantage de théorie ; en anglais.
:::
