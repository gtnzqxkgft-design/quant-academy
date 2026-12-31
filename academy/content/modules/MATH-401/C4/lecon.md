## Une colline dans le vent {#S1}

:::presentation
Peut-on échanger une limite et une intégrale ? Pas toujours : de l'aire peut s'échapper. Ce chapitre montre comment elle s'échappe, puis donne trois théorèmes qui l'en empêchent. Il finit par deux usages : un pari équitable qui ruine tout le monde, et la dérivation sous l'intégrale.
:::

:::objectifs
- Construire une suite pour laquelle l'échange est faux.
- Appliquer la convergence monotone et le lemme de Fatou.
- Vérifier l'hypothèse de domination et appliquer la convergence dominée.
- Dériver sous le signe intégral.
:::

## La masse qui disparaît {#S2}

:::exemple titre="La bosse"
$f_n$ vaut $n$ sur $\left]0 ; \frac{1}{n}\right[$ et 0 ailleurs. Comparer la limite des intégrales et l'intégrale de la limite.

--- solution ---

L'intégrale de $f_n$ vaut $n \times \frac{1}{n} = 1$. Pour $x > 0$ fixé, $f_n(x) = 0$ dès que $n \ge \frac{1}{x}$ : la limite est nulle partout, et son intégrale vaut 0. On a 1 d'un côté, 0 de l'autre.
:::

:::propriete id=prop-fatou titre="Lemme de Fatou"
Si les $f_n$ sont mesurables, positives, et tendent vers $f$ en chaque point, alors l'intégrale de $f$ est **au plus** la limite des intégrales, quand cette limite existe.
:::

:::attention
De l'aire peut se perdre de trois façons : en se concentrant ($n$ sur une largeur $\frac{1}{n}$), en glissant vers l'infini (1 sur $[n ; n+1]$), en s'étalant ($\frac{1}{n}$ sur une largeur $n$). Dans le dernier cas, la convergence est même uniforme.
:::

:::point id=P1 type=nombre reponse="6"
$f_n$ vaut $3n$ sur un intervalle de longueur $\frac{2}{n}$, et 0 ailleurs. Vers quoi tendent les intégrales ?
:::

## Monter sans redescendre {#S3}

:::propriete id=prop-monotone titre="Convergence monotone"
Si les $f_n$ sont mesurables, positives, et si $f_1 \le f_2 \le f_3 \le \dots$, alors l'intégrale de la limite est la **limite des intégrales**, finie ou infinie.
:::

:::demonstration de=prop-monotone
Notons $f$ la limite et $L$ la limite des intégrales. Comme $f_n \le f$, on a $L$ au plus égal à l'intégrale de $f$. Pour l'autre sens, soit $s$ une fonction étagée, positive, placée sous $f$, et $c$ un nombre strictement entre 0 et 1. Soit $E_n$ l'ensemble où $f_n \ge c\,s$. Ces ensembles grandissent et finissent par tout recouvrir. L'intégrale de $f_n$ est au moins $c$ fois l'intégrale de $s$ sur $E_n$. Quand $n$ grandit, la mesure de $E_n$, sur chaque marche de $s$, tend vers celle de la marche entière. Donc $L$ est au moins $c$ fois l'intégrale de $s$. On fait tendre $c$ vers 1, puis on prend le plafond sur tous les $s$.
:::

:::propriete id=prop-series titre="Intégrer terme à terme"
Une somme infinie de fonctions **positives** s'intègre terme à terme, sans autre condition.
:::

:::demonstration de=prop-series
Les sommes partielles sont positives, et montent à chaque terme ajouté. On applique la convergence monotone.
:::

:::point id=P2 type=nombre reponse="8"
Des fonctions positives ont pour intégrales 4, 2, 1, et ainsi de suite, chacune valant la moitié de la précédente. Quelle est l'intégrale de leur somme infinie ?
:::

## Un plafond qui ne bouge pas {#S4}

:::propriete id=prop-dominee titre="Convergence dominée"
Si les $f_n$ tendent vers $f$ presque partout, et s'il existe $g$ d'intégrale finie, **indépendante de $n$**, telle que $|f_n| \le g$ pour tout $n$, alors $f$ est intégrable et l'intégrale de $f$ est la limite des intégrales.
:::

:::demonstration de=prop-dominee
Les fonctions $2g - |f_n - f|$ sont positives, car $|f_n - f| \le 2g$. Elles tendent vers $2g$. Par le lemme de Fatou, l'intégrale de $2g$ est au plus la limite des intégrales de $2g - |f_n - f|$, c'est-à-dire l'intégrale de $2g$ moins la plus grande valeur dont s'approchent les intégrales de $|f_n - f|$. L'intégrale de $2g$ est finie : on la retire des deux côtés. Les intégrales de $|f_n - f|$ tendent donc vers 0, et l'écart entre les intégrales de $f_n$ et de $f$ est encore plus petit.
:::

:::exemple titre="Avant 1, après 1"
Vers quoi tend l'intégrale de $\frac{3}{1 + x^n}$ sur $[0 ; 2]$ ?

--- solution ---

Pour $x < 1$, la fonction tend vers 3. Pour $x > 1$, elle tend vers 0. Le point 1 a une mesure nulle. Le couvercle est la constante 3, d'intégrale 6. La limite vaut $3 \times 1 + 0 \times 1 = 3$.
:::

:::attention
Écrire « $|f_n| \le n$, et $n$ est une constante » est une erreur. Le couvercle doit convenir à tous les $n$ à la fois. Pour la bosse, le plus petit couvercle possible ressemble à $\frac{1}{x}$, et son intégrale est infinie.
:::

:::point id=P3 type=nombre reponse="3"
Vers quoi tend l'intégrale de $\frac{3}{1 + x^n}$ sur $[0 ; 2]$, quand $n$ grandit ?
:::

## L'échange au travail {#S5}

:::exemple titre="Doubler ou tout perdre"
On part avec 1. À chaque partie, la fortune double avec une probabilité de $\frac{1}{2}$, ou tombe à 0. Comparer la limite des espérances et l'espérance de la limite.

--- solution ---

Après $n$ parties, la fortune vaut $2^n$ avec une probabilité de $\frac{1}{2^n}$, et 0 sinon. Son espérance vaut 1. Presque sûrement, on finit par perdre : la fortune limite est nulle, d'espérance 0. Aucune variable d'espérance finie ne domine la suite.
:::

:::propriete id=prop-derivation titre="Dériver sous l'intégrale"
Soit $F(t)$ l'intégrale en $x$ de $f(x, t)$. Si $f$ est intégrable en $x$, dérivable en $t$, et si la dérivée par rapport à $t$ est dominée, pour tous les $t$ d'un intervalle, par une fonction $g(x)$ d'intégrale finie, alors $F'(t)$ est l'intégrale de la dérivée de $f$ par rapport à $t$.
:::

:::demonstration de=prop-derivation
Le taux d'accroissement de $F$ entre $t$ et $t + h$ est l'intégrale du taux d'accroissement de $f$. Par le théorème des accroissements finis, ce dernier est égal à une dérivée de $f$ en un point entre $t$ et $t + h$ : il est donc dominé par $g$. Quand $h$ tend vers 0, la convergence dominée permet d'échanger.
:::

:::python
```python
def rang(eps):
    n = 0
    while 1 / (n + 1) >= eps:
        n += 1
    return n

for eps in (0.3, 0.011, 0.0011):
    print(eps, rang(eps))
```
```sortie
0.3 3
0.011 90
0.0011 909
```
:::

:::point id=P4 type=nombre reponse="1"
On part avec 1, et l'on joue à doubler ou tout perdre, une chance sur deux chaque fois. Quelle est l'espérance de la fortune après 10 parties ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Calculez l'intégrale de ln x entre 0 et 1, sans primitive »"
On te demande de ne pas intégrer par parties.

--- solution ---

« J'ajoute un paramètre. L'intégrale de $x^t$ entre 0 et 1 vaut $\frac{1}{t + 1}$. La dérivée de $x^t$ par rapport à $t$ est $x^t \ln x$. Pour $t$ proche de 0, disons $t \ge -\frac{1}{2}$, elle est dominée par $\frac{|\ln x|}{\sqrt x}$, d'intégrale finie. Je dérive des deux côtés : l'intégrale de $x^t \ln x$ vaut $-\frac{1}{(t + 1)^2}$. En $t = 0$, je trouve $-1$. »
:::

## Récapitulatif {#S7}

:::resume
- Limite et intégrale ne s'échangent pas toujours : la bosse.
- Fatou : positif, on ne peut que perdre.
- Monotone : positif et croissant, on échange.
- Dominée : un couvercle fixe d'intégrale finie.
- Dériver sous l'intégrale : dominer la dérivée.
:::

:::references
- [mit-18-125] couvre : convergence monotone, Fatou, convergence dominée, séances 4 et 5.
- [conrad-derivation-integrale] couvre : dériver sous l'intégrale.
:::
