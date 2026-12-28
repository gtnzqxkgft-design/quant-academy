## Zéro ou un {#S1}

:::presentation
Une directrice baisse le prix du mardi dans seize bowlings sur quarante. Les parties montent. Faut-il étendre ? La réponse tient dans un tableau de quatre nombres, à condition de le lire de plusieurs façons. Ce chapitre t'apprend à mettre un « oui ou non » dans une régression, à en retirer ce qui serait arrivé de toute façon, et à parler en pour cent sans te tromper.
:::

:::objectifs
- Lire le coefficient d'une variable qui vaut $0$ ou $1$, et dire à quel groupe il compare.
- Retrouver l'effet propre d'une mesure dans une régression à quatre coefficients.
- Passer d'un coefficient en logarithme à une variation exacte en pour cent.
- Calculer une élasticité, et en déduire ce que devient une recette.
- Reconnaître, d'après la place du logarithme, ce que dit un coefficient.
:::

Les bowlings, prix et parties de ce chapitre sont fictifs. Sauf mention contraire, on compte les parties d'un mardi, en moyenne par salle.

:::definition id=def-indicatrice titre="Variable indicatrice"
Une **indicatrice** (*dummy*) est une variable qui vaut $1$ si une condition est vraie, $0$ sinon. Dans
$$\hat y = \hat\beta_0 + \hat\beta_1 D,$$
$\hat\beta_0$ est la moyenne de $y$ dans le groupe $D = 0$, et $\hat\beta_1$ est la moyenne du groupe $D = 1$ **moins** celle du groupe $D = 0$.
:::

Sept salles. Pas rénovées : $200$, $210$, $230$, $240$ parties. Rénovées : $260$, $280$, $300$. Les moyennes sont $220$ et $280$, donc $\hat y = 220 + 60D$.

:::propriete id=prop-deux-moyennes titre="La droite passe par les deux moyennes"
Si chaque groupe a au moins une observation, la droite des moindres carrés de $y$ sur une indicatrice $D$ passe par la moyenne de $y$ en $D = 0$ et par la moyenne de $y$ en $D = 1$.
:::

:::demonstration de=prop-deux-moyennes
**Idée.** La somme des carrés se coupe en deux paquets que l'on règle séparément.

1. Dans le groupe $D = 0$, toutes les prévisions valent $\hat\beta_0$ ; dans l'autre, $\hat\beta_0 + \hat\beta_1$.
2. Pour un paquet de nombres, la hauteur qui rend la somme des carrés des écarts la plus petite est leur moyenne.
3. $\hat\beta_0$ peut prendre n'importe quelle valeur, puis $\hat\beta_1$ amène la seconde hauteur où l'on veut : les deux réglages ne se gênent pas.
4. Donc $\hat\beta_0 = \bar y_0$ et $\hat\beta_0 + \hat\beta_1 = \bar y_1$, d'où $\hat\beta_1 = \bar y_1 - \bar y_0$.
:::

La moyenne d'une indicatrice est une **proportion** : si $D$ vaut $1$ pour $30$ observations sur $100$, sa moyenne est $0{,}3$.

:::point id=P1 type=nombre reponse="228" unite="parties"
Parties d'un mardi (modèle fictif) : $\hat y = 186 + 42D$, avec $D = 1$ pour une salle climatisée. Combien de parties le modèle prévoit-il dans une salle climatisée ?
:::

:::definition id=def-reference titre="Groupe de référence"
Pour $k$ groupes, avec une constante, on utilise $k - 1$ indicatrices. Le groupe qui n'en a pas est la **référence** : sa moyenne est la constante. Chaque coefficient est l'écart entre la moyenne d'un groupe et celle de la référence.
:::

Avec trois sortes de salles, standard ($220$), rénovées ($280$) et neuves ($315$) : $\hat y = 220 + 60R + 95N$. Une salle neuve dépasse une salle rénovée de $95 - 60 = 35$ parties. Avec « neuf » en référence : $\hat y = 315 - 95S - 35R$. Les coefficients changent, les prévisions non.

:::attention
Une seule colonne codée $0$, $1$, $2$ impose deux marches égales. Et $k$ indicatrices **avec** la constante rendent le calcul impossible à trancher : leur somme vaut $1$ partout, donc on peut retirer $100$ à la constante et ajouter $100$ à chaque coefficient sans changer une prévision. C'est le **piège des indicatrices** (*dummy variable trap*).
:::

## Quatre moyennes, un effet {#S2}

Un mardi, $16$ salles passent la partie de $8$ € à $7$ €. Les $24$ autres ne changent rien.

| Parties | Avant | Après |
|---|---|---|
| Passées à $7$ € | $400$ | $520$ |
| Restées à $8$ € | $380$ | $456$ |

$520 - 400 = 120$ mélange l'effet du tarif et la hausse que tout le réseau a connue. $520 - 456 = 64$ mélange l'effet du tarif et l'avance que ces salles avaient déjà.

:::definition id=def-double-difference titre="Double différence"
L'**effet propre** estimé par double différence (*difference in differences*) est la variation du groupe concerné moins celle du groupe témoin. Avec $T = 1$ pour le groupe concerné et $A = 1$ après la mesure, c'est le coefficient $\hat\beta_3$ de
$$\hat y = \hat\beta_0 + \hat\beta_1 T + \hat\beta_2 A + \hat\beta_3\, T{\times}A.$$
:::

:::exemple titre="Le tableau en quatre coefficients"
Écrire le tableau du réseau sous la forme ci-dessus.

--- solution ---
1. $T = 0$, $A = 0$ : $\hat\beta_0 = 380$.
2. $T = 1$, $A = 0$ : $\hat\beta_0 + \hat\beta_1 = 400$, donc $\hat\beta_1 = 20$, l'avance de départ.
3. $T = 0$, $A = 1$ : $\hat\beta_0 + \hat\beta_2 = 456$, donc $\hat\beta_2 = 76$, la hausse générale.
4. $T = 1$, $A = 1$ : $380 + 20 + 76 + \hat\beta_3 = 520$, donc $\hat\beta_3 = 44$, l'effet propre.
5. Contrôle : $(520 - 400) - (456 - 380) = 120 - 76 = 44$.
:::

:::attention
**Ce nombre repose sur une hypothèse.** Sans la mesure, les deux groupes auraient suivi le même chemin. On ne peut pas la prouver ; on peut regarder si les deux groupes évoluaient de la même façon les années d'avant. Si les salles concernées ont été choisies **parce qu'elles** sortaient d'un très mauvais mois, elles allaient probablement remonter seules : l'effet est alors surestimé.
:::

Pourquoi passer par une régression, si deux soustractions suffisent ? Parce qu'elle accepte d'autres variables, et qu'elle donne une erreur type. Mais deux relevés d'une même salle se ressemblent, et la formule usuelle suppose des observations sans lien : son erreur type est alors à prendre avec prudence.

Au tableur, `MOYENNE.SI.ENS` donne chacune des quatre moyennes et `DROITEREG` les coefficients (`AVERAGEIFS` et `LINEST` en anglais).

:::point id=P2 type=nombre reponse="23" unite="clients"
Clients par jour (exemple fictif). Boutiques ouvertes le dimanche : $210$ avant, $265$ après. Autres boutiques : $230$ avant, $262$ après. Quel est l'effet propre par double différence ?
:::

## Des logarithmes pour parler en pour cent {#S3}

Les témoins ont gagné $76$ parties, mais aussi $20$ % : $456 = 380 \times 1{,}2$. Si l'on suppose la même hausse **en pour cent**, les salles à $7$ € auraient vendu $400 \times 1{,}2 = 480$ parties sans le tarif, et non $476$. Une régression additionne ; pour qu'elle traite des multiplications, on explique $\ln y$.

:::propriete id=prop-log-pourcent titre="Du coefficient au pour cent"
Dans $\ln y = a + \beta D$, les autres variables ne bougeant pas, passer de $D = 0$ à $D = 1$ multiplie $y$ par $e^{\beta}$. La variation relative de $y$ est donc exactement
$$e^{\beta} - 1,$$
et environ $\beta$ quand $\beta$ est proche de $0$.
:::

:::demonstration de=prop-log-pourcent
**Idée.** Ajouter à un logarithme, c'est multiplier le nombre.

1. Pour $D = 0$ : $\ln y_0 = a$. Pour $D = 1$ : $\ln y_1 = a + \beta$.
2. On soustrait : $\ln y_1 - \ln y_0 = \beta$, soit $\ln\dfrac{y_1}{y_0} = \beta$.
3. On prend l'exponentielle : $\dfrac{y_1}{y_0} = e^{\beta}$. La variation relative est $\dfrac{y_1 - y_0}{y_0} = e^{\beta} - 1$.
4. La tangente à la courbe de l'exponentielle en $0$ a pour équation $y = 1 + x$. Près de $0$, $e^{\beta}$ est donc proche de $1 + \beta$.
:::

:::exemple titre="La double différence en logarithmes"
Refaire le calcul du réseau en expliquant $\ln(\text{parties})$.

--- solution ---
1. Témoins : $\ln\dfrac{456}{380} = \ln 1{,}2 \approx 0{,}182$.
2. Salles à $7$ € : $\ln\dfrac{520}{400} = \ln 1{,}3 \approx 0{,}262$.
3. Double différence : $0{,}262 - 0{,}182 = 0{,}080$.
4. $e^{0{,}080} \approx 1{,}083$ : le tarif a multiplié les parties par $1{,}083$, soit $+8{,}3$ %.
5. Contrôle sans logarithme : $\dfrac{520}{480} \approx 1{,}083$.
:::

La lecture rapide « $0{,}08$, donc $8$ % » est ici presque juste. Elle se gâte vite : $\beta = 0{,}25$ donne $+28{,}4$ %, et $\beta = -0{,}50$ donne $-39{,}3$ %, pas $-50$ %.

:::attention
En moyenne de logarithmes, on ne compare plus tout à fait des moyennes de parties : $e^{\text{moyenne des } \ln y}$ est un peu plus petit que la moyenne des $y$ quand les salles diffèrent. L'exemple ci-dessus fait comme si les quatre nombres du tableau étaient quatre salles.
:::

:::finance faits="spy_2025_log_rendement_pct, spy_var_2025_pct"
Le fonds SPY suit l'indice américain S&P 500. En 2025, son rendement logarithmique, dividendes réinvestis et en dollars, a été de $16{,}31$ %. Son cours a donc été multiplié par $e^{0{,}1631} \approx 1{,}177$ : la variation simple est de $17{,}72$ %. Les rendements logarithmiques s'additionnent d'une période à l'autre ; les variations simples, elles, se multiplient.
:::

:::point id=P3 type=nombre reponse="0.3" tolerance="0.005"
Dans un modèle qui explique $\ln y$, quel coefficient d'indicatrice correspond à une hausse de $35$ % ? Arrondis au centième.
:::

## De combien les parties répondent au prix {#S4}

:::definition id=def-elasticite titre="Élasticité"
Dans le modèle $\ln y = a + \beta \ln x$, avec $x > 0$ et $y > 0$, $\beta$ est l'**élasticité** (*elasticity*) de $y$ par rapport à $x$. Quand $x$ augmente de $1$ %, $y$ change d'environ $\beta$ %. Une élasticité n'a pas d'unité.
:::

:::propriete id=prop-elasticite titre="La règle exacte"
Dans $\ln y = a + \beta \ln x$, multiplier $x$ par $k > 0$ multiplie $y$ par $k^{\beta}$. Entre deux points du modèle, si $x_1 \neq x_2$,
$$\beta = \frac{\ln(y_2/y_1)}{\ln(x_2/x_1)}.$$
:::

:::demonstration de=prop-elasticite
**Idée.** Multiplier $x$ ajoute à $\ln x$.

1. $\ln(kx) = \ln k + \ln x$ : $\ln y$ augmente donc de $\beta \ln k$.
2. $y$ est multiplié par $e^{\beta \ln k} = k^{\beta}$.
3. Pour $k = 1{,}01$ : $1{,}01^{\beta} \approx 1 + 0{,}01\beta$, soit environ $\beta$ %. Avec $\beta = -0{,}6$, le calcul exact donne $-0{,}595$ %.
4. Avec $k = \dfrac{x_2}{x_1}$, on a $\ln\dfrac{y_2}{y_1} = \beta \ln\dfrac{x_2}{x_1}$, et l'on divise.
:::

Pour le tarif : $\beta = \dfrac{\ln(520/480)}{\ln(7/8)} \approx -0{,}6$. Diviser deux pour cent ordinaires donnerait $-0{,}67$ à l'aller et $-0{,}54$ au retour, parce que chacun se compte à partir d'un départ différent.

:::exemple titre="Dix pour cent plus cher"
Avec une élasticité de $-0{,}6$, que deviennent les parties et la recette quand le prix augmente de $10$ % ?

--- solution ---
1. Le prix est multiplié par $1{,}1$, les parties par $1{,}1^{-0{,}6} \approx 0{,}944$ : $-5{,}6$ %.
2. La recette est le produit des deux : $1{,}1 \times 1{,}1^{-0{,}6} = 1{,}1^{0{,}4} \approx 1{,}039$, soit $+3{,}9$ %.
3. En général, la recette est multipliée par $k^{1 + \beta}$. Elle ne change pas quand $\beta = -1$.
:::

Entre $-1$ et $0$, la demande est dite **inélastique** : une hausse de prix augmente la recette. En dessous de $-1$, elle est **élastique** : une hausse de prix la diminue. Ce calcul ne compte que la recette, pas les coûts.

:::attention
Une élasticité se mesure entre certains prix, chez certains clients. Entre $7$ et $8$ €, $-0{,}6$ peut convenir. À $80$ €, le même modèle promet encore $100$ parties : il invente.
:::

Voici la recette d'un mardi selon le prix, avec une élasticité constante de $-0{,}6$.

:::python
```python
e = -0.6
for prix in [6, 7, 8, 9, 10]:
    parties = 400 * (prix / 8) ** e
    print(prix, round(parties), round(prix * parties))
```
```sortie
6 475 2852
7 433 3034
8 400 3200
9 373 3354
10 350 3499
```
:::

:::point id=P4 type=nombre reponse="-4" unite="%"
L'élasticité du nombre de voyageurs d'un funiculaire par rapport au prix du billet est de $-0{,}8$ (exemple fictif). Le billet augmente de $5$ %. Par la lecture rapide, de combien de pour cent le nombre de voyageurs change-t-il ? Donne le signe.
:::

:::propriete id=quatre-formes titre="Quatre formes, une boussole"
Un même coefficient $b$, quatre lectures.

| Modèle | Quand $x$ gagne… | …$y$ |
|---|---|---|
| $y = a + b\,x$ | $1$ | gagne $b$ |
| $\ln y = a + b\,x$ | $1$ | est multiplié par $e^b$ |
| $y = a + b \ln x$ | $1$ % | gagne environ $0{,}01 \times b$ |
| $\ln y = a + b \ln x$ | $1$ % | change d'environ $b$ % |
:::

:::demonstration de=quatre-formes
**Idée.** Regarder ce que gagne le membre de droite, puis revenir à $y$.

1. Quand $x$ gagne $1$, $bx$ gagne $b$. À gauche, c'est $y$, ou bien $\ln y$, qui gagne $b$.
2. Quand $x$ gagne $1$ %, $\ln x$ gagne $\ln 1{,}01 \approx 0{,}00995$, soit environ $0{,}01$ ; $b \ln x$ gagne donc environ $0{,}01 \times b$.
3. Si $\ln y$ gagne $0{,}01 \times b$, $y$ est multiplié par $e^{0{,}01 b} \approx 1 + 0{,}01b$ : il change d'environ $b$ %.
:::

Dans $y = 90 + 25 \ln x$, doubler $x$ ajoute $25 \times \ln 2 \approx 17{,}3$ à $y$, quel que soit le départ. Passer de $10$ à $20$ ajoute autant que passer de $200$ à $400$.

:::point id=P5 type=nombre reponse="0.18" tolerance="0.001" unite="point"
Note de confort d'un hôtel, sur $100$ (modèle fictif) : $\hat y = 30 + 18 \ln x$, où $x$ est la surface de la chambre en m². De combien de points la note augmente-t-elle, environ, quand la surface augmente de $1$ % ?
:::

## Comme en entretien {#S5}

On te donnera un coefficient et une phrase. Demande où est le logarithme, par rapport à qui l'on compare, et ce qui se serait passé sans la mesure.

:::exemple titre="Faut-il étendre le tarif ?"
Les parties passent de $400$ à $520$ dans les salles à $7$ €, de $380$ à $456$ ailleurs, où la partie reste à $8$ €. On suppose la même hausse en pour cent sans le tarif. Que conseiller, si l'on ne compte que le prix des parties ?

--- solution ---
1. Sans le tarif : $400 \times \dfrac{456}{380} = 480$ parties, soit $480 \times 8 = 3\,840$ €.
2. Avec le tarif : $520 \times 7 = 3\,640$ €. La recette baisse de $200$ € par mardi et par salle.
3. L'élasticité, $-0{,}6$, le disait déjà : au-dessus de $-1$, une baisse de prix fait baisser la recette.
4. Conseil : ne pas étendre pour la recette des parties. Reste à compter ce que $40$ joueurs de plus dépensent au bar, et à comparer les deux groupes avant le tarif.
:::

:::exemple titre="Quarante-quatre parties, ou huit pour cent ?"
La même mesure donne $44$ parties en nombre et $8{,}3$ % en logarithmes. Que dire d'une salle de $150$ parties ?

--- solution ---
1. En nombre : $44$ parties, soit $+29$ % dans cette petite salle.
2. En pour cent : $150 \times 0{,}083 \approx 12{,}5$ parties.
3. Les deux modèles décrivent aussi bien les quatre moyennes. Ils ne prolongent pas de la même façon.
4. On écrit donc l'hypothèse à côté du nombre, et l'on propose de la vérifier sur quelques petites salles.
:::

:::resume
- Indicatrice : le coefficient est la moyenne du groupe à $1$ moins celle du groupe à $0$.
- $k$ groupes, une constante, $k - 1$ indicatrices. Devant un coefficient : par rapport à qui ?
- Double différence : le coefficient du produit $T{\times}A$. Il suppose que les deux groupes auraient suivi le même chemin.
- En $\ln y$, un coefficient $\beta$ multiplie $y$ par $e^{\beta}$ : variation exacte $e^{\beta} - 1$.
- Élasticité : multiplier $x$ par $k$ multiplie $y$ par $k^{\beta}$. La recette suit $k^{1 + \beta}$.
- Logarithme à gauche, $y$ en pour cent. Logarithme à droite, $x$ en pour cent.
:::

:::references
- [mit-15-060] couvre : les variables indicatrices et la régression utilisée pour décider (en anglais).
- [openstax-business-statistics] couvre : les variables indicatrices, leur produit, les modèles en logarithmes et l'élasticité (en anglais).
:::
