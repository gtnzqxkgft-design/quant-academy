## La question à l'envers {#S1}

:::presentation
Tu sais calculer ce que devient un capital après $n$ années. Mais la vraie question est souvent l'inverse : combien de temps faut-il ? L'inconnue est alors en exposant, et aucune des quatre opérations ne la fait descendre. C'est le travail du logarithme. Tu vas t'en servir pour dater un doublement, lire un graphique de long terme, comparer deux nombres impossibles à écrire, et mesurer un gain comme le font les quants : avec des rendements qui s'additionnent exactement, même quand les cours montent et descendent.
:::

:::objectifs
- Comprendre $\ln(x)$ comme un exposant, et passer de $e^x$ à $\ln$ dans les deux sens.
- Transformer un produit en somme, et savoir d'où viennent ces règles.
- Résoudre $a^x = b$, calculer un temps de doublement, l'estimer de tête.
- Calculer un rendement logarithmique, l'additionner, puis revenir au rendement simple.
- Lire une échelle logarithmique sans confondre un écart et un rapport.
:::

Le taux du Livret A vient des pouvoirs publics, la période de l'iode $131$ de l'agence française du médicament, les cours de bourse des données du site. Les placements, fonds, prêts, services et modèles sont des exemples fictifs.

:::finance faits="livret_a_taux_aout_2026_pct,livret_a_doublement_ans"
Le Livret A rapporte $1{,}7$ % par an depuis le 1er août 2026. Si ce taux ne changeait jamais, une somme laissée dessus aurait doublé au bout de $41{,}1$ ans. Deux réserves : ce taux est fixé par l'État et changera, et les prix montent aussi pendant ce temps. Doubler ses euros n'est pas doubler ce qu'ils achètent. Pour trouver $41{,}1$, il a fallu résoudre $1{,}017^n = 2$ : c'est l'objet de ce chapitre.
:::

:::definition id=def-ln titre="Logarithme népérien"
Pour tout nombre $x$ strictement positif, le **logarithme népérien** de $x$, noté $\ln(x)$, est l'exposant qu'il faut donner à $e$ pour obtenir $x$. Autrement dit, $y = \ln(x)$ veut dire exactement $e^y = x$. Le logarithme d'un nombre négatif ou nul n'existe pas, car $e^y$ est toujours positif.
:::

:::propriete id=prop-reciproque titre="Faire et défaire"
1. $\ln(e^y) = y$ pour tout nombre $y$, et $e^{\ln(x)} = x$ pour tout $x > 0$ : $\ln$ est la **fonction réciproque** de l'exponentielle.
2. $\ln(1) = 0$ et $\ln(e) = 1$.
3. $\ln(x) < 0$ si $0 < x < 1$, et $\ln(x) > 0$ si $x > 1$. La fonction $\ln$ est croissante.
:::

:::demonstration de=prop-reciproque
**Idée.** Tout se lit dans la définition : un logarithme est un exposant.

1. L'exposant de $e$ qui donne $e^y$ est $y$. Et $\ln(x)$ est l'exposant qui donne $x$ : en le plaçant sur $e$, on obtient $x$.
2. $e^0 = 1$ et $e^1 = e$.
3. L'exponentielle est croissante et vaut $1$ en $0$. Pour obtenir un nombre plus petit que $1$, il faut donc un exposant négatif ; pour un nombre plus grand, un exposant positif. De même, pour obtenir un nombre plus grand, il faut un exposant plus grand.
:::

Échanger l'entrée et la sortie, c'est échanger les deux coordonnées : la courbe de $\ln$ est le reflet de celle de $e^x$ dans la droite $y = x$.

:::exemple titre="Quatre valeurs exactes"
Calcule sans calculatrice $\ln(1)$, $\ln(e^4)$, $e^{\ln(7)}$ et $e^{-\ln(2)}$.

--- solution ---

1. $\ln(1) = 0$, car $e^0 = 1$.
2. $\ln(e^4) = 4$ et $e^{\ln(7)} = 7$ : chaque fonction défait l'autre.
3. $e^{-\ln(2)} = \dfrac{1}{e^{\ln(2)}} = \dfrac{1}{2}$.
:::

Un usage moderne : pour entraîner un modèle de langage, on regarde la probabilité $p$ qu'il avait donnée au mot qui est réellement venu, et on le pénalise de $-\ln(p)$. Un modèle sûr et juste, avec $p = 1$, ne paie rien. Avec $p = 0{,}25$, il paie environ $1{,}39$ ; avec $p = 0{,}001$, environ $6{,}9$. Se tromper avec assurance coûte très cher.

:::point id=P1 type=expression reponse="e^(-1)"
On sait que $\ln(x) = -1$. Donne la valeur exacte de $x$.
:::

## Les produits deviennent des sommes {#S2}

On retient $\ln(2) \approx 0{,}69$ et $\ln(3) \approx 1{,}10$. Alors $6 = 2 \times 3 \approx e^{0{,}69} \times e^{1{,}10} = e^{1{,}79}$, donc $\ln(6) \approx 1{,}79$ : on a additionné. Le logarithme a été inventé pour cela, remplacer des multiplications longues par des additions courtes.

:::propriete id=prop-produit titre="Produit, quotient, puissance"
Pour tous nombres $a$ et $b$ strictement positifs, et pour tout nombre $n$ :
$$\ln(ab) = \ln(a) + \ln(b)$$
$$\ln\left(\dfrac{a}{b}\right) = \ln(a) - \ln(b)$$
$$\ln(a^n) = n\ln(a)$$
En particulier, $\ln\left(\dfrac{1}{b}\right) = -\ln(b)$ et $\ln(\sqrt{a}) = \dfrac{1}{2}\ln(a)$.
:::

:::demonstration de=prop-produit
**Idée.** Remplacer chaque nombre par une puissance de $e$, puis lire l'exposant.

1. On pose $x = \ln(a)$ et $y = \ln(b)$. Par définition, $a = e^x$ et $b = e^y$.
2. $ab = e^x \times e^y = e^{x+y}$ : l'exposant de $e$ qui donne $ab$ est $x + y$, donc $\ln(ab) = \ln(a) + \ln(b)$.
3. $\dfrac{a}{b} = \dfrac{e^x}{e^y} = e^{x-y}$, donc $\ln\left(\dfrac{a}{b}\right) = \ln(a) - \ln(b)$.
4. $a^n = (e^x)^n = e^{nx}$, donc $\ln(a^n) = n\ln(a)$. Avec $n = \dfrac{1}{2}$, on obtient la racine carrée.
:::

:::attention
$\ln(a + b)$ n'est pas $\ln(a) + \ln(b)$ : avec $a = b = 1$, on aurait $\ln(2) = 0$. Et $\dfrac{\ln(8)}{\ln(2)} = 3$, alors que $\ln(8) - \ln(2) = \ln(4)$ : diviser deux logarithmes n'est pas les soustraire.
:::

:::exemple titre="Ouvrir, puis refermer"
Pour $x > 0$, développe $\ln(3x^2)$. Puis écris $3\ln(2) + \ln(5) - \ln(4)$ comme un seul logarithme.

--- solution ---

1. Le carré ne porte que sur $x$ : $\ln(3x^2) = \ln(3) + \ln(x^2) = \ln(3) + 2\ln(x)$.
2. Le facteur rentre et devient un exposant : $3\ln(2) = \ln(2^3) = \ln(8)$.
3. $\ln(8) + \ln(5) - \ln(4) = \ln\left(\dfrac{8 \times 5}{4}\right) = \ln(10)$.
:::

:::definition id=def-log titre="Logarithme décimal"
Pour $x > 0$, le **logarithme décimal** $\log(x)$ est l'exposant de $10$ qui donne $x$ : $\log(1\,000) = 3$ et $\log(0{,}01) = -2$. Il est proportionnel au logarithme népérien : $\log(x) = \dfrac{\ln(x)}{\ln(10)}$, avec $\ln(10) \approx 2{,}3$.
:::

La démonstration tient en une ligne : si $x = 10^y$, alors $\ln(x) = y\ln(10)$. Attention au vocabulaire : en Python et dans les textes de finance, `log` désigne souvent le logarithme népérien. L'informatique utilise aussi l'exposant de $2$ : pour retrouver un nombre parmi un million en posant des questions à réponse oui ou non, $20$ questions suffisent, car $2^{20} > 10^6$.

:::python
```python
import math
produit = 1
somme = 0
for k in range(200):
    produit = produit * 0.01
    somme = somme + math.log(0.01)
print(produit)
print(round(somme))
```
```sortie
0.0
-921
```
:::

Le produit de $200$ probabilités égales à $0{,}01$ est trop petit pour l'ordinateur, qui affiche zéro. La somme des logarithmes, elle, tient sans peine. C'est ainsi que la plupart des programmes de statistique comparent deux modèles.

:::point id=P2 type=nombre reponse="3.3"
On donne $\ln(a) = 1{,}2$ et $\ln(b) = 0{,}6$. Que vaut $\ln\left(\dfrac{a^3}{\sqrt{b}}\right)$ ?
:::

## Combien de temps ? {#S3}

À $5$ % par an, une somme passe au-dessus de son double la quinzième année : $1{,}05^{14} \approx 1{,}98$ et $1{,}05^{15} \approx 2{,}08$. On peut chercher à tâtons, mais le logarithme donne la réponse d'un coup, parce qu'il fait descendre l'exposant.

:::propriete id=prop-equation titre="Équation a puissance x égale b"
Pour $a > 0$, $a \neq 1$ et $b > 0$, l'équation $a^x = b$ a une seule solution : $x = \dfrac{\ln(b)}{\ln(a)}$.
:::

:::demonstration de=prop-equation
**Idée.** Prendre le logarithme des deux membres pour faire descendre l'inconnue.

1. Deux nombres positifs sont égaux exactement quand leurs logarithmes le sont : $a^x = b$ équivaut à $\ln(a^x) = \ln(b)$.
2. $\ln(a^x) = x\ln(a)$, donc $x\ln(a) = \ln(b)$.
3. Comme $a \neq 1$, $\ln(a) \neq 0$ : on divise, et $x = \dfrac{\ln(b)}{\ln(a)}$.
:::

:::exemple titre="De 2 000 à 3 000 €"
Un placement fictif rapporte $4$ % par an. En combien de temps $2\,000$ € deviennent-ils $3\,000$ € ?

--- solution ---

1. On isole la puissance : $2\,000 \times 1{,}04^x = 3\,000$, donc $1{,}04^x = 1{,}5$.
2. On prend le logarithme : $x\ln(1{,}04) = \ln(1{,}5)$.
3. $x = \dfrac{\ln(1{,}5)}{\ln(1{,}04)} \approx 10{,}3$ ans. Si les intérêts tombent une fois par an, le but est atteint au bout de $11$ ans.
:::

:::exemple titre="Quand un fonds aura-t-il perdu la moitié ?"
Un fonds fictif perd $8$ % par an. Quand vaudra-t-il la moitié de son prix d'aujourd'hui ?

--- solution ---

1. On cherche $x$ tel que $0{,}92^x = 0{,}5$.
2. $x = \dfrac{\ln(0{,}5)}{\ln(0{,}92)} \approx 8{,}3$ ans. Les deux logarithmes sont négatifs, leur quotient est positif.
3. En années entières : $0{,}92^8 \approx 0{,}513$ et $0{,}92^9 \approx 0{,}472$, donc la neuvième année.
:::

:::attention
On prend le logarithme du coefficient, jamais celui du taux : pour $6$ %, c'est $\ln(1{,}06)$ et non $\ln(0{,}06)$. Et on isole la puissance avant de prendre le logarithme.
:::

:::propriete id=prop-doublement titre="Temps de doublement"
Une quantité qui augmente au taux $r$ par période double en $n = \dfrac{\ln(2)}{\ln(1 + r)}$ périodes, quelle que soit la quantité de départ. Une quantité qui baisse au taux $r$ est divisée par deux en $\dfrac{\ln(0{,}5)}{\ln(1 - r)}$ périodes.
:::

:::demonstration de=prop-doublement
**Idée.** L'inconnue est coincée en exposant : le logarithme la fait descendre.

1. On cherche $n$ tel que $u_0(1 + r)^n = 2u_0$. On divise par $u_0$ : $(1 + r)^n = 2$. La quantité de départ a disparu.
2. On prend le logarithme : $n\ln(1 + r) = \ln(2)$, donc $n = \dfrac{\ln(2)}{\ln(1 + r)}$.
3. Pour une baisse, on remplace $1 + r$ par $1 - r$ et $2$ par $0{,}5$.
:::

:::propriete id=prop-72 titre="Règle de 72"
Pour un taux de $t$ % par période, avec $t$ entre $3$ et $12$ environ, le temps de doublement est proche de $\dfrac{72}{t}$.
:::

:::demonstration de=prop-72
**Idée.** Remplacer $\ln(1 + r)$ par une valeur simple, puis corriger.

1. Pour un petit taux, $\ln(1 + r) \approx r$. Donc $n \approx \dfrac{0{,}693}{r} = \dfrac{69{,}3}{t}$.
2. $\ln(1 + r)$ est en fait un peu plus petit que $r$ : le vrai temps est un peu plus long. À $8$ %, il vaut $9{,}01$ ans, alors que $\dfrac{69{,}3}{8} \approx 8{,}7$.
3. $72$ corrige cet écart autour de $8$ %, et il se divise par $2$, $3$, $4$, $6$, $8$, $9$ et $12$. Ce n'est pas une égalité : c'est une estimation bien choisie.
:::

:::exemple titre="L'iode 131 à l'hôpital"
L'iode $131$, utilisé pour soigner la thyroïde, perd la moitié de sa quantité tous les $8{,}02$ jours. Quand n'en reste-t-il que $1$ % ?

--- solution ---

1. Le nombre $n$ de moitiés vérifie $0{,}5^n = 0{,}01$, donc $n = \dfrac{\ln(0{,}01)}{\ln(0{,}5)} \approx 6{,}64$.
2. Chaque moitié dure $8{,}02$ jours : $6{,}64 \times 8{,}02 \approx 53$ jours.
:::

:::point id=P3 type=nombre reponse="15.9" unite="ans" tolerance="0.05"
Un placement fictif rapporte $3$ % par an. En combien d'années $5\,000$ € deviennent-ils $8\,000$ € ? Arrondis au dixième.
:::

## Le rendement logarithmique {#S4}

Une action perd $50$ % : il lui faut $+100$ % pour revenir au départ. En pour cent, la baisse et la remontée ne se ressemblent pas. En logarithme, elles sont opposées : $\ln(0{,}5) = -\ln(2)$. Voilà pourquoi les quants changent d'unité.

:::definition id=def-rendement-log titre="Rendement logarithmique"
Un cours passe de $P_0$ à $P_1$, tous deux positifs. Son **rendement simple** est $R = \dfrac{P_1}{P_0} - 1$. Son **rendement logarithmique** est $\ln\left(\dfrac{P_1}{P_0}\right) = \ln(1 + R)$. On l'écrit souvent en %. Dans l'autre sens, $R = e^{\ell} - 1$, où $\ell$ est le rendement logarithmique.
:::

:::propriete id=prop-additif titre="Les rendements logarithmiques s'additionnent"
Sur plusieurs périodes de suite, le rendement logarithmique total est exactement la somme des rendements logarithmiques de chaque période.
:::

:::demonstration de=prop-additif
**Idée.** Les coefficients se multiplient, et le logarithme transforme un produit en somme.

1. De $P_0$ à $P_n$, le coefficient total est le produit $\dfrac{P_1}{P_0} \times \dfrac{P_2}{P_1} \times \dots \times \dfrac{P_n}{P_{n-1}} = \dfrac{P_n}{P_0}$ : les cours intermédiaires se simplifient.
2. On prend le logarithme : $\ln\left(\dfrac{P_1}{P_0}\right) + \dots + \ln\left(\dfrac{P_n}{P_{n-1}}\right) = \ln\left(\dfrac{P_n}{P_0}\right)$.
:::

:::exemple titre="100, 110, puis 99 €"
Un cours fictif vaut $100$ €, puis $110$ €, puis $99$ €. Compare les deux façons d'additionner.

--- solution ---

1. Rendements simples : $+10$ %, puis $-10$ %. Leur somme est nulle, alors que le cours a baissé.
2. Rendements logarithmiques : $9{,}53$ %, puis $-10{,}54$ %. Leur somme est $-1{,}01$ %, exactement $\ln\left(\dfrac{99}{100}\right)$.
:::

:::exemple titre="−50 %, puis +50 %"
Un fonds fictif perd $50$ % une année, puis gagne $50$ % la suivante. Où en est-il ?

--- solution ---

1. $\ln(0{,}5) + \ln(1{,}5) \approx -0{,}693 + 0{,}405 = -0{,}288$ : un rendement logarithmique de $-28{,}8$ %.
2. $e^{-0{,}288} - 1 \approx -0{,}25$ : il a perdu $25$ %. La moyenne des deux taux est nulle, mais il manque un quart de l'argent.
:::

:::finance faits="spy_2025_somme_rendements_pct,spy_2025_log_rendement_pct,spy_var_2025_pct"
Le fonds SPY suit les $500$ grandes entreprises américaines de l'indice S&P 500. En 2025, la somme de ses $250$ rendements simples quotidiens fait $18{,}17$ %. La somme de ses rendements logarithmiques fait $16{,}31$ %. Seule la seconde est exacte : $e^{0{,}1631} - 1$ redonne le rendement de l'année, $17{,}72$ %. Calculs sur les cours de clôture ajustés, en dollars, du 31 décembre 2024 au 31 décembre 2025.
:::

:::python
```python
import math
total = 0
for r in [0.1, -0.1]:
    total = total + math.log(1 + r)
print(round(100 * total, 1))
print(round(100 * (math.exp(total) - 1), 1))
```
```sortie
-1.0
-1.0
```
:::

`math.log` est $\ln$, et `math.exp` est l'exponentielle. Remplace la liste par $250$ séances : la boucle ne change pas. Ici, les deux rendements sont si petits qu'ils se confondent à une décimale.

:::propriete id=prop-petit-log titre="Petit rendement"
Pour $r$ proche de $0$, $\ln(1 + r) \approx r$. L'écart vaut environ $\dfrac{r^2}{2}$, et $\ln(1 + r)$ est toujours plus petit que $r$ quand $r \neq 0$.
:::

On admet cette propriété ; c'est $e^r \approx 1 + r$, lue à l'envers. Sur une séance ordinaire à $+0{,}2$ %, l'écart est invisible.

:::finance faits="sp500_hausse_2008_10_13_pct,sp500_log_2008_10_13_pct"
Le 13 octobre 2008, en pleine crise financière, l'indice S&P 500 gagne $11{,}58$ % en une séance. Son rendement logarithmique n'est que de $10{,}96$ %. L'écart, $0{,}62$ point, est du même ordre que $\dfrac{0{,}1158^2}{2} \approx 0{,}0067$. L'approximation convient pour un calcul de tête, pas pour un jour de crise.
:::

:::definition id=def-echelle-log titre="Échelle logarithmique"
Sur une **échelle logarithmique**, chaque nombre positif $x$ est placé à la hauteur $\log(x)$. Une même distance sur l'axe correspond donc à un même **rapport**, et non à un même écart : de $1$ à $10$, il y a la même distance que de $10$ à $100$.
:::

Imagine les nombres $1$, $10$, $100$ et $1\,000$ sur deux axes. Sur un axe ordinaire, les trois premiers sont écrasés tout en bas. Sur un axe logarithmique, ils sont régulièrement espacés : chaque graduation multiplie par $10$.

Sur un tel graphique, une croissance à taux constant devient une droite : $\log(u_0 q^n) = \log(u_0) + n\log(q)$. La pente donne le taux, la hauteur donne le point de départ. Deux droites parallèles ont donc le même taux, même si l'une part de $10$ € et l'autre de $100$ €. Et le milieu de $100$ et de $1\,000$ sur l'axe n'est pas $550$ : c'est $\sqrt{100 \times 1\,000} \approx 316$.

:::point id=P4 type=nombre reponse="9.5" unite="%" tolerance="0.05"
Une action fictive passe de $40$ € à $50$ €, puis à $44$ €. Quel est son rendement logarithmique total, en % ? Arrondis au dixième.
:::

:::point id=P5 type=nombre reponse="100"
Sur un axe à échelle logarithmique, la distance de $10$ à $20$ est de $3$ cm. À quel nombre arrive-t-on en montant de $3$ cm à partir de $50$ ?
:::

## Comme en entretien {#S5}

Les questions de cette section semblent demander une calculatrice. Aucune n'en a besoin : il suffit de passer au bon exposant. Trois nombres à garder en tête : $\ln(2) \approx 0{,}69$, $\ln(10) \approx 2{,}3$ et $2^{10} \approx 10^3$.

:::exemple titre="L'action qui fait du surplace"
Une action fictive alterne $+10$ % et $-10$ %. Au bout de combien de cycles de deux jours a-t-elle perdu la moitié de sa valeur ?

--- solution ---

1. **Comment y penser.** On regroupe les deux jours : $1{,}1 \times 0{,}9 = 0{,}99$. Un cycle fait perdre $1$ %.
2. On cherche $n$ tel que $0{,}99^n = 0{,}5$. Avec $\ln(0{,}99) \approx -0{,}01$, on trouve $n \approx \dfrac{0{,}69}{0{,}01} = 69$ cycles.
3. **Contrôle.** La valeur exacte est $68{,}97$. La moyenne des rendements est nulle, et pourtant l'action fond.
:::

:::exemple titre="Deux géants à comparer"
Lequel est le plus grand, $99^{100}$ ou $100^{99}$ ?

--- solution ---

1. **Comment y penser.** On ne calcule pas ces nombres, on regarde leur quotient.
2. $\dfrac{100^{99}}{99^{99}} = \left(1 + \dfrac{1}{99}\right)^{99} \approx e$. Donc $100^{99} \approx 2{,}7 \times 99^{99}$, alors que $99^{100} = 99 \times 99^{99}$.
3. $99^{100}$ est le plus grand, d'un facteur proche de $37$. **Autre chemin** : $100\ln(99) \approx 459{,}5$ dépasse $99\ln(100) \approx 455{,}9$.
:::

:::resume
- $y = \ln(x)$ veut dire $e^y = x$, pour $x > 0$. $\ln(1) = 0$ ; le logarithme d'un nombre plus petit que $1$ est négatif.
- $\ln(ab) = \ln(a) + \ln(b)$, $\ln\left(\dfrac{a}{b}\right) = \ln(a) - \ln(b)$, $\ln(a^n) = n\ln(a)$. Aucune règle pour $\ln(a + b)$.
- $a^x = b$ donne $x = \dfrac{\ln(b)}{\ln(a)}$, une fois la puissance isolée.
- Temps de doublement : $\dfrac{\ln(2)}{\ln(1 + r)}$, soit environ $\dfrac{72}{\text{taux en \%}}$.
- Rendement logarithmique : $\ln\left(\dfrac{P_1}{P_0}\right)$. Il s'additionne exactement ; $e^x - 1$ le ramène au rendement simple.
- Petit taux : $\ln(1 + r) \approx r$, un peu en dessous.
- Échelle logarithmique : même distance, même multiplication ; une droite est un taux constant.
:::

:::references
- [openstax-college-algebra] couvre : la fonction logarithme, ses propriétés, les équations exponentielles et l'échelle logarithmique ; en anglais.
- [openstax-finance] couvre : les intérêts composés et la recherche d'une durée ; en anglais.
- [info-gouv-livret-a-2026] couvre : le taux du Livret A depuis le 1er août 2026 ; en français.
- [ansm-iode-131] couvre : la période de l'iode 131 et son usage médical ; en français.
:::
