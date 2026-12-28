## Une date, un prix {#S1}

:::presentation
Une banque propose aujourd'hui le taux d'un prêt qui ne commencera que dans deux ans. Trop cher ? La réponse est déjà écrite dans des prix d'obligations, mais mélangée. On va la démonter en trois étages : lire un prix par date, retirer les coupons un à un, puis isoler une seule année. À la fin, une preuve en trois lignes explique pourquoi une banque ne peut pas afficher n'importe quoi.
:::

:::objectifs
- Traduire un prix en taux zéro-coupon, une date à la fois.
- Extraire ces taux de prix d'obligations à coupons, par la méthode du bootstrap.
- Calculer le taux forward d'une période future, et prouver sa formule par un arbitrage.
- Lire une courbe croissante, plate, inversée ou en bosse, sans y voir une prévision certaine.
:::

Dans tout le chapitre, les taux sont annuels et composés, les versements tombent en fin d'année, et l'on ignore impôts et frais. Sociétés, banques, prix et taux sont des exemples fictifs.

:::definition id=def-facteur titre="Zéro-coupon et facteur d'actualisation"
Un **zéro-coupon** est un titre qui ne fait qu'un seul versement, à l'échéance.

Le **facteur d'actualisation** $d_t$ est le prix, aujourd'hui, de $1$ € livré dans $t$ ans :
$$d_t = \frac{\text{prix du zéro-coupon}}{\text{somme promise}}$$
:::

Avec un facteur par date, on évalue n'importe quelle suite de paiements certains : chaque somme est multipliée par le prix de sa date, puis on additionne.

:::definition id=def-taux-zero titre="Taux zéro-coupon"
Le **taux zéro-coupon** $r_t$ est le taux annuel composé que rapporte un zéro-coupon d'échéance $t$ :
$$d_t = \frac{1}{(1+r_t)^t}$$
Dans l'autre sens :
$$r_t = \left(\frac{1}{d_t}\right)^{1/t} - 1$$
:::

:::exemple titre="Lire un prix comme un taux"
Exemple fictif. $1$ € livré dans trois ans coûte $0{,}9151$ €. Quel est $r_3$ ?

--- solution ---

1. Un euro placé devient $1/0{,}9151 \approx 1{,}0928$ €.
2. Racine cubique : $1{,}0928^{1/3} \approx 1{,}0300$, donc $r_3 \approx 3{,}00$ %.
:::

:::attention
Le prix d'une date ne dit rien du prix d'une autre. Déduire $d_2$ de $d_1$, c'est supposer que la deuxième année rapporte autant que la première.
:::

:::point id=P1 type=nombre reponse="883.85" unite="€" tolerance="0.05"
Exemple fictif. Un titre promet $1\,000$ € dans cinq ans, et rien avant. Le taux zéro-coupon à cinq ans est de $2{,}5$ %. Combien coûte ce titre aujourd'hui, en € ? Arrondis au centième.
:::

## Démonter une obligation {#S2}

:::definition id=def-courbe titre="Courbe des taux et rendement actuariel"
La **courbe des taux zéro-coupon** associe à chaque date $t$ son taux $r_t$. Prix d'une obligation à $n$ ans, coupon $c$ en % :
$$P = \frac{c}{1+r_1} + \frac{c}{(1+r_2)^2} + \dots + \frac{100+c}{(1+r_n)^n}$$

Le **rendement actuariel** $y$ (*yield to maturity*) est le taux **unique** qui redonne ce prix. C'est un mélange des $r_t$.
:::

Deux obligations du même État, de même échéance, peuvent donc avoir des prix justes et des rendements différents. Si la courbe monte, le plus gros coupon a le rendement le plus bas : il rend plus d'argent aux dates mal payées. Si elle descend, c'est l'inverse. Si elle est plate, le coupon ne change rien.

:::definition id=def-bootstrap titre="Le bootstrap"
Le **bootstrap** extrait les facteurs un par un, de l'échéance la plus courte à la plus longue. Pour une obligation à $n$ ans, coupon $c$, prix $P$ :
$$d_n = \frac{P - c\,(d_1 + \dots + d_{n-1})}{100 + c}$$

1. **Retirer** du prix les coupons déjà évaluables.
2. **Diviser** le reste par le dernier versement.
3. **Prendre la racine** pour obtenir $r_n$.
:::

:::exemple titre="Trois prix, une courbe"
Exemple fictif. Zéro-coupon à un an : $97{,}47$ €. Obligation à deux ans, coupon $4$ % : $101{,}55$ €. Obligation à trois ans, coupon $6$ % : $106{,}54$ €.

--- solution ---

1. $d_1 = 0{,}9747$, donc $r_1 \approx 2{,}60$ %.
2. $d_2 = \dfrac{101{,}55 - 4 \times 0{,}9747}{104} \approx 0{,}9389$, donc $r_2 \approx 3{,}20$ %.
3. $d_3 = \dfrac{106{,}54 - 6 \times (0{,}9747 + 0{,}9389)}{106} \approx 0{,}8968$, donc $r_3 \approx 3{,}70$ %.
:::

:::attention
Deux oublis fréquents. Le dernier versement contient le nominal **et** un coupon : on divise par $100 + c$. Un coupon retiré l'est à sa valeur d'aujourd'hui, $c \times d_t$, pas à $c$.
:::

Le même calcul tient en une petite boucle. Ce programme est facultatif : rien, dans la suite, ne le demande.

:::python
```python
# Trois prix et trois coupons, de l'échéance la plus courte à la plus longue
prix = [98.04, 102.91, 105.75]
coupons = [0, 4, 5]
facteurs = []
for p, c in zip(prix, coupons):
    reste = p - c * sum(facteurs)
    d = reste / (100 + c)
    facteurs.append(d)
    t = len(facteurs)
    print(t, round(100 * (d ** (-1 / t) - 1), 1))
```

```sortie
1 2.0
2 2.5
3 3.0
```
:::

:::point id=P2 type=nombre reponse="0.9263" tolerance="0.0002"
Exemple fictif. $100$ € livrés dans un an coûtent $96{,}15$ €. Une obligation à deux ans, coupon $6$ %, coûte $103{,}96$ € pour $100$ € de nominal. Que vaut $d_2$ ? Donne quatre décimales.
:::

## Le dernier tronçon {#S3}

:::definition id=def-forward titre="Taux forward"
Le **taux forward** $f_{1,2}$, ou taux à terme, est le taux fixé aujourd'hui pour un prêt qui court de la fin de l'année 1 à la fin de l'année 2. De même $f_{2,3}$ pour la troisième année :
$$1+f_{1,2} = \frac{(1+r_2)^2}{1+r_1} = \frac{d_1}{d_2}$$
$$1+f_{2,3} = \frac{(1+r_3)^3}{(1+r_2)^2} = \frac{d_2}{d_3}$$
:::

De tête, quand les taux sont petits : $f_{1,2} \approx 2r_2 - r_1$ et $f_{2,3} \approx 3r_3 - 2r_2$. Un taux zéro-coupon est à peu près la moyenne des tronçons depuis le départ. Quand la courbe monte, chaque nouveau tronçon dépasse donc la moyenne.

:::exemple titre="La troisième année seule"
Exemple fictif. $r_2 = 3{,}20$ % et $r_3 = 3{,}70$ %. Que vaut $f_{2,3}$ ?

--- solution ---

1. $\dfrac{1{,}037^3}{1{,}032^2} \approx \dfrac{1{,}1152}{1{,}0650} \approx 1{,}0471$, donc $4{,}71$ %.
2. Contrôle de tête : $3 \times 3{,}7 - 2 \times 3{,}2 = 4{,}7$.
:::

Si la période future dure deux ans, le quotient couvre deux années : il faut encore une racine carrée. Pour un prêt de la fin de l'année 1 à la fin de l'année 3, le taux annuel vaut $\left(\dfrac{(1+r_3)^3}{1+r_1}\right)^{1/2} - 1$.

:::point id=P3 type=nombre reponse="3.4" unite="%" tolerance="0.02"
Exemple fictif. $r_1 = 2{,}80$ % et $r_2 = 3{,}10$ %. Que vaut le taux forward $f_{1,2}$, en % ? Arrondis au centième.
:::

## La banque distraite {#S4}

:::definition id=def-arbitrage titre="Arbitrage"
Un **arbitrage** est un gain certain, sans mise de départ et sans risque. On emprunte sur le chemin le moins cher, et l'on place sur le chemin qui rapporte le plus, jusqu'à la même date.
:::

:::propriete id=prop-forward titre="Le seul taux sans arbitrage"
Si l'on peut emprunter et placer aux mêmes taux, sans frais ni défaut, alors
$$(1+r_2)^2 = (1+r_1)(1+f_{1,2}).$$
:::

:::demonstration de=prop-forward
**Idée.** Deux chemins mènent à la même date. Si l'un rapporte plus, on y place l'argent emprunté sur l'autre.

1. Si $(1+r_1)(1+f_{1,2}) > (1+r_2)^2$, on emprunte $1$ € sur deux ans et on le place en deux étapes. Il reste une somme positive, connue aujourd'hui.
2. Si $(1+r_1)(1+f_{1,2}) < (1+r_2)^2$, on emprunte en deux étapes et on place sur deux ans. Il reste encore une somme positive.
3. Un tel gain attire tout le monde et fait bouger les prix. S'il n'en existe plus, les deux membres sont égaux.
:::

:::exemple titre="Dix millions sans mise"
Exemple fictif. Un an : $2$ %. Deux ans : $2{,}5$ % par an. Une banque affiche $3{,}5$ % pour la deuxième année. Que rapporte l'arbitrage sur $10$ M€ ?

--- solution ---

1. Dette dans deux ans : $10 \times 1{,}025^2 = 10{,}50625$ M€.
2. Placements : $10 \times 1{,}02 \times 1{,}035 = 10{,}557$ M€.
3. Il reste $50\,750$ €.
:::

:::attention
Une banque affiche en réalité deux taux : elle prête plus cher qu'elle ne rémunère. Tant que le juste taux est **entre les deux**, il n'y a rien à prendre. Le calcul donne alors une zone, pas un point.
:::

## Ce que dessine la courbe {#S5}

:::definition id=def-prime titre="Prime de terme"
La **prime de terme** est ce que les prêteurs exigent, en plus du taux qu'ils attendent, pour s'engager d'avance.

**Taux forward $=$ taux attendu $+$ prime de terme.**

Elle se compte en **points de base** : $100$ points de base font $1$ point de pourcentage. Elle est souvent positive : à rendement égal, on préfère garder son argent disponible (**préférence pour la liquidité**). Elle peut être négative quand beaucoup de prêteurs cherchent les échéances longues.
:::

:::definition id=def-formes titre="Quatre formes de courbe"
| Forme | Exemple à 1, 2 et 3 ans | Tronçons, de tête |
|---|---|---|
| Croissante | $2{,}0$ ; $2{,}5$ ; $3{,}0$ | $2$ ; $3$ ; $4$ |
| Plate | $3{,}0$ ; $3{,}0$ ; $3{,}0$ | $3$ ; $3$ ; $3$ |
| Inversée | $4{,}0$ ; $3{,}0$ ; $2{,}5$ | $4$ ; $2$ ; $1{,}5$ |
| En bosse | $2{,}0$ ; $3{,}5$ ; $3{,}0$ | $2$ ; $5$ ; $2$ |
:::

Une courbe croissante peut venir d'une hausse attendue, d'une prime de terme, ou des deux. La courbe ne donne que la somme : séparer les deux parts demande une hypothèse de plus.

:::attention
Un taux forward n'est pas une prévision. C'est un taux que l'on peut **bloquer** aujourd'hui, et un seuil : placer un an puis recommencer finit devant le placement de deux ans seulement si le taux de l'an prochain dépasse le forward.
:::

:::point id=P4 type=nombre reponse="2.85" unite="%" tolerance="0.005"
Exemple fictif. Le taux forward de la deuxième année est de $3{,}30$ %. On estime la prime de terme à $45$ points de base. Quel taux à un an le marché attend-il pour l'an prochain, en % ?
:::

## Comme en entretien {#S6}

Quatre réflexes. Quel est le prix de chaque date ? Quelle année le taux annoncé couvre-t-il ? Peut-on emprunter d'un côté et placer de l'autre ? Le nombre est-il un prix d'aujourd'hui, ou une opinion sur demain ?

:::exemple titre="« Le juste taux du prêt de Valdorne ? »"
Exemple fictif. $12$ M€ de la fin de l'année 2 à la fin de l'année 3, avec $r_2 = 2{,}50$ % et $r_3 = 3{,}00$ %. La banque demande $4{,}30$ %.

--- solution ---

1. **Comment y penser.** Emprunter trois ans et placer deux ans revient à emprunter la troisième année. Son coût : $\dfrac{1{,}03^3}{1{,}025^2} - 1 \approx 4{,}01$ %.
2. **À voix haute.** « Les $3$ % sont une moyenne sur trois ans, pas le prix de la troisième année. Le juste taux est $4{,}01$ %. La marge de la banque est de $29$ points de base, et c'est elle que l'on négocie. »
:::

:::resume
- $d_t$ : prix aujourd'hui de $1$ € livré dans $t$ ans. $r_t = (1/d_t)^{1/t} - 1$.
- Rendement actuariel : un seul taux pour plusieurs dates. À échéance égale, il dépend du coupon.
- Bootstrap : retirer les coupons connus, diviser par le dernier versement, prendre la racine.
- $1+f_{1,2} = (1+r_2)^2/(1+r_1)$ et $1+f_{2,3} = (1+r_3)^3/(1+r_2)^2$. De tête : $2r_2 - r_1$ et $3r_3 - 2r_2$.
- Sans arbitrage, deux chemins vers la même date rapportent autant.
- Taux forward $=$ taux attendu $+$ prime de terme. On peut le bloquer ; il ne prédit pas.
:::

:::references
- [bkm-investments] couvre : la courbe des taux, les taux zéro-coupon et forward, les théories de la structure par terme, en anglais.
- [mit-15-401] couvre : le prix des obligations, les facteurs d'actualisation, les taux forward et l'arbitrage, en anglais.
- [cfa-programme] couvre : la place de la structure par terme dans un programme professionnel, vue d'ensemble.
:::
