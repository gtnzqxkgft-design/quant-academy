## Le signe de la pente {#S1}

:::presentation
Tu sais calculer une dérivée. Ce chapitre s'en sert pour deux choses. La première : dire où une fonction monte, où elle descend, et trouver le meilleur réglage d'un problème, qu'il s'agisse d'un stock, d'une boîte ou d'une mise. La seconde : estimer de tête une valeur proche d'une valeur connue, et savoir de quel côté on se trompe. C'est ainsi qu'une salle de marché lit la sensibilité d'une obligation au taux.
:::

:::objectifs
- Dresser le tableau de variations d'une fonction à partir du signe de sa dérivée.
- Trouver un maximum ou un minimum, sans oublier les bouts de l'intervalle.
- Mettre un problème en fonction d'une seule variable, puis l'optimiser.
- Estimer une valeur par la tangente, et une variation de prix par la sensibilité.
- Dire si une estimation est trop haute ou trop basse.
:::

Tous les cas de ce chapitre sont des exemples fictifs aux valeurs plausibles.

:::propriete id=prop-variations titre="Signe de la dérivée et variations" admis="exo7-analyse"
Soit $f$ dérivable sur un intervalle. Si $f' \geq 0$ sur cet intervalle, $f$ est croissante. Si $f' \leq 0$, elle est décroissante. Si $f' = 0$, elle est constante.
:::

L'image est claire : une pente toujours positive fait toujours monter. Une image n'est pas une preuve : elle demande le théorème des accroissements finis. On admet donc le résultat pour l'instant.

:::exemple titre="Une étude complète"
Étudie $f(x) = x^3 - 6x^2 + 9x + 2$.

--- solution ---

1. $f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)$.
2. $f'$ est positive avant $1$, négative entre $1$ et $3$, positive après $3$.
3. $f$ monte jusqu'à $f(1) = 6$, descend jusqu'à $f(3) = 2$, puis remonte.
:::

:::attention
Le signe de $f'$ dit si la courbe monte. Il ne dit pas si elle est haute : une fonction peut monter tout en restant négative.
:::

:::point id=P1 type=ensemble reponse="[-3 ; 3]"
Sur quel intervalle la fonction $x^3 - 27x$ est-elle décroissante ? Donne le plus grand, bornes comprises.
:::

## Sommets et creux {#S2}

:::definition id=def-extremum titre="Maximum et minimum"
$f$ a un **maximum local** en $a$ si $f(a)$ est la plus grande valeur parmi les points proches de $a$. Le **maximum sur un intervalle** est la plus grande valeur sur tout l'intervalle. Pour un minimum, on remplace « grande » par « petite ».
:::

:::propriete id=prop-extremum titre="Changement de signe"
Si $f'$ s'annule en $a$ en passant du positif au négatif, $f$ a un maximum local en $a$. Du négatif au positif, c'est un minimum local. Sans changement de signe, ni l'un ni l'autre.
:::

:::demonstration de=prop-extremum
**Idée.** Lire les variations de part et d'autre de $a$.

1. Avant $a$, $f' \geq 0$ : $f$ monte, donc $f(x) \leq f(a)$ pour $x$ un peu avant $a$.
2. Après $a$, $f' \leq 0$ : $f$ descend, donc $f(x) \leq f(a)$ pour $x$ un peu après $a$.
3. $f(a)$ est donc la plus grande valeur des environs. L'autre cas se traite de la même façon. Si le signe est le même des deux côtés, sans autre annulation, $f$ continue dans le même sens.
:::

$x^3$ a pour dérivée $3x^2$, nulle en $0$, mais positive de part et d'autre : la courbe s'aplatit, puis continue de monter.

:::methode titre="Maximum sur un intervalle fermé"
1. Cherche les points de l'intervalle où $f'$ s'annule.
2. Calcule $f$ en chacun de ces points, et aux **deux bouts**.
3. La plus grande de ces valeurs est le maximum, la plus petite est le minimum.
:::

:::exemple titre="Un maximum au bout"
Cherche le maximum de $f(x) = x^3 - 6x^2 + 9x + 2$ sur $[0 \, ; 5]$.

--- solution ---

1. $f'$ s'annule en $1$ et en $3$.
2. $f(0) = 2$, $f(1) = 6$, $f(3) = 2$, $f(5) = 22$.
3. Le maximum est $22$, atteint au bout droit. Le sommet en $1$ n'est qu'un maximum local.
:::

:::point id=P2 type=nombre reponse="49"
Quel est le maximum de $f(x) = x^3 - 6x^2$ sur $[-1 \, ; 7]$ ?
:::

## Choisir le meilleur réglage {#S3}

Un magasin vend $9\,000$ pièces par an. Chaque commande coûte $40$ €. Garder une pièce un an coûte $2$ €, et il y en a en moyenne $\dfrac{q}{2}$ en stock, si l'on commande par lots de $q$. Le coût annuel est $\dfrac{9\,000}{q} \times 40 + \dfrac{q}{2} \times 2 = \dfrac{360\,000}{q} + q$.

:::methode titre="Optimiser"
1. Choisis **une** variable, et dis entre quoi et quoi elle varie.
2. Écris ce que tu veux optimiser en fonction d'elle seule.
3. Dérive, et cherche où la dérivée s'annule.
4. Vérifie le changement de signe, et regarde les bouts du domaine.
5. Réponds à la question posée, avec l'unité.
:::

:::exemple titre="La taille de lot la moins chère"
Trouve le minimum de $C(q) = \dfrac{360\,000}{q} + q$, pour $q > 0$.

--- solution ---

1. $C'(q) = 1 - \dfrac{360\,000}{q^2}$, nulle quand $q^2 = 360\,000$, soit $q = 600$.
2. $C'$ est négative avant $600$, positive après : c'est un minimum.
3. $C(600) = 600 + 600 = 1\,200$ € par an. Au meilleur choix, les deux coûts sont égaux.
4. Si l'entrepôt ne contient que $400$ pièces, le meilleur choix permis est $400$ : le coût baisse jusqu'à $600$.
:::

:::finance sans_donnees="jeu fictif : 100 paris, 60 gagnés, 40 perdus, mise en part de la fortune"
Sur $100$ paris, on en gagne $60$ et on en perd $40$, à mise égale. En misant chaque fois une part $x$ de sa fortune, on la multiplie par $(1+x)^{60}(1-x)^{40}$. Le logarithme, $60\ln(1+x) + 40\ln(1-x)$, a pour dérivée $\dfrac{60}{1+x} - \dfrac{40}{1-x}$, nulle pour $x = 0{,}2$. On finit avec $7{,}5$ fois la somme de départ. En misant le double, $0{,}4$, on finit avec $0{,}78$ fois : l'avantage est perdu. Dans la vie, personne ne connaît d'avance son nombre de victoires.
:::

:::python
```python
import math

meilleur = -1000
for p in range(1, 100):
    g = 60 * math.log(1 + p / 100) + 40 * math.log(1 - p / 100)
    if g > meilleur:
        meilleur = g
        choix = p
print(choix, round(meilleur, 3))
```
```sortie
20 2.014
```
:::

Le programme essaie toutes les parts de $1$ % à $99$ % et retient la meilleure. $e^{2{,}014} \approx 7{,}5$ : c'est bien le même résultat.

:::point id=P3 type=nombre reponse="12"
Deux nombres positifs ont pour produit $36$. Quelle est la plus petite valeur possible de leur somme ?
:::

## Estimer sans tout recalculer {#S4}

:::propriete id=prop-approximation titre="Approximation affine"
Si $f$ est dérivable en $a$, alors pour $h$ proche de $0$ : $f(a+h) \approx f(a) + f'(a)h$. L'erreur, comparée à $h$, tend vers $0$.
:::

:::demonstration de=prop-approximation
**Idée.** C'est la définition du nombre dérivé, lue autrement.

1. L'erreur est $f(a+h) - f(a) - f'(a)h$.
2. Divisée par $h$, elle vaut $\dfrac{f(a+h) - f(a)}{h} - f'(a)$.
3. Le taux d'accroissement tend vers $f'(a)$ : la différence tend vers $0$.
:::

:::propriete id=prop-interets titre="Une puissance proche de 1"
Pour $r$ proche de $0$ : $(1+r)^n \approx 1 + nr$, pour tout exposant $n$, positif ou négatif.
:::

:::demonstration de=prop-interets
**Idée.** La tangente à $(1+x)^n$ en $0$.

1. $f(x) = (1+x)^n$ a pour dérivée $n(1+x)^{n-1}$.
2. $f(0) = 1$ et $f'(0) = n$.
3. En avançant de $r$ : $f(r) \approx 1 + nr$.
:::

:::exemple titre="Trois calculs de tête"
Estime $\sqrt{104}$, $1{,}03^4$ et $\dfrac{1}{0{,}98}$.

--- solution ---

1. $\sqrt{104} \approx 10 + \dfrac{4}{20} = 10{,}2$ (valeur exacte : $10{,}198$).
2. $1{,}03^4 \approx 1 + 0{,}12 = 1{,}12$ (valeur exacte : $1{,}1255$).
3. $\dfrac{1}{0{,}98} = (1 - 0{,}02)^{-1} \approx 1 + 0{,}02 = 1{,}02$ (valeur exacte : $1{,}0204$).
:::

:::attention
Une tangente n'estime bien que **près du point**. Depuis $100$, elle donnerait $25$ pour $\sqrt{400}$, qui vaut $20$.
:::

:::definition id=def-sensibilite titre="Sensibilité au taux"
La **sensibilité** d'un titre de prix $P(y)$, où $y$ est le taux en décimal, est $-\dfrac{P'(y)}{P(y)}$. Elle donne à peu près la baisse du prix, en %, quand le taux monte d'un point.
:::

:::finance sans_donnees="exemple fictif : 100 € dans dix ans, sans coupon, taux de 4 %"
Un titre promet $100$ € dans dix ans, sans rien verser avant. Au taux de $4$ %, son prix est $\dfrac{100}{1{,}04^{10}} = 67{,}56$ €. Sa dérivée par rapport au taux est $-\dfrac{1\,000}{1{,}04^{11}} \approx -650$ € par unité de taux. Pour un point, $-650 \times 0{,}01 = -6{,}50$ € : on estime $61{,}06$ € au taux de $5$ %. Le prix exact est $61{,}39$ €. Sa sensibilité est $\dfrac{10}{1{,}04} \approx 9{,}6$. De façon générale, elle vaut $\dfrac{n}{1+y}$ pour un titre sans coupon à $n$ ans : plus l'échéance est lointaine, plus le prix bouge.
:::

:::definition id=def-convexe titre="Convexe, concave"
Une fonction dérivable est **convexe** si sa dérivée est croissante : sa courbe est alors au-dessus de ses tangentes. Elle est **concave** si sa dérivée est décroissante : sa courbe est au-dessous.
:::

$x^2$, $e^x$ et le prix d'un titre en fonction du taux sont convexes : la tangente donne une valeur trop basse. $\sqrt{x}$ et $\ln x$ sont concaves : elle donne une valeur trop haute. Une fonction convexe peut très bien descendre.

:::point id=P4 type=nombre reponse="2" unite="%"
Une obligation a une sensibilité de $8$. Le taux **baisse** de $0{,}25$ point. De combien de % son prix change-t-il, environ ?
:::

## Comme un quant {#S5}

**Partir du nombre connu.** $\sqrt{50} \approx 7 + \dfrac{1}{14} \approx 7{,}071$, un peu trop haut, car la racine est concave.

**Fabriquer une fonction pour comparer.** $e^{\pi} > \pi^{e}$ parce que $\dfrac{\ln x}{x}$ est maximale en $e$.

**Passer au logarithme.** Couper $100$ en $q$ parts égales et les multiplier donne $\left(\dfrac{100}{q}\right)^q$, maximal quand chaque part vaut $e$, donc pour $37$ parts.

**Gagner moins souvent, mais plus.** Quand un gain rapporte deux fois la mise et arrive $40$ fois sur $100$, on résout $\dfrac{80}{1+2x} = \dfrac{60}{1-x}$ : la meilleure part est $10$ %.

**Regarder la courbure.** Une position qui vaut $0{,}02(S-100)^2$ a une pente nulle en $S = 100$. Elle gagne pourtant $0{,}50$ € si $S$ bouge de $5$ €, dans un sens ou dans l'autre.

:::resume
- $f' \geq 0$ sur un intervalle : $f$ monte. $f' \leq 0$ : elle descend.
- Un sommet ou un creux demande un **changement de signe** de $f'$.
- Sur un intervalle fermé, compare les points où $f' = 0$ **et les deux bouts**.
- Optimiser : une variable, un domaine, une formule, une dérivée, une vérification, une réponse.
- $f(a+h) \approx f(a) + f'(a)h$, près de $a$ seulement ; $(1+r)^n \approx 1 + nr$.
- Sensibilité : la perte en % quand le taux monte d'un point. Un point vaut $0{,}01$.
- Convexe : au-dessus des tangentes. Concave : au-dessous.
:::

:::references
- [exo7-analyse] couvre : dérivée et variations, extremums, tangente, fonctions convexes ; en français.
- [mit-18-01] couvre : approximation linéaire, étude de courbes, problèmes d'optimisation, en vidéo ; en anglais.
- [openstax-finance] couvre : prix d'une obligation et sensibilité au taux ; en anglais.
:::
