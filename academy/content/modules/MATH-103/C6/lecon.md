## Au sommet, la pente est nulle {#S1}

:::presentation
Au chapitre précédent, on a admis qu'une dérivée positive fait monter une fonction. Ce chapitre le démontre. Trois théorèmes s'enchaînent, chacun tiré du précédent : au sommet, la pente est nulle ; partir et revenir à la même hauteur oblige à un demi-tour ; une pente moyenne est toujours atteinte. Avec eux, tu sauras borner un écart, prouver qu'une équation a exactement une solution, et l'approcher en trois ou quatre calculs. Et tu sauras répondre au conducteur pris entre deux radars.
:::

:::objectifs
- Démontrer que la dérivée est nulle en un sommet intérieur.
- Utiliser le théorème de Rolle et celui des accroissements finis, en vérifiant leurs conditions.
- Borner un écart à partir d'une borne sur la dérivée.
- Démontrer qu'une fonction est croissante ou constante, et compter les solutions d'une équation.
- Approcher une solution par la méthode de Newton, et savoir quand elle échoue.
:::

:::propriete id=prop-sommet titre="Pente nulle en un sommet"
Soit $f$ dérivable sur un intervalle. Si $f$ atteint un maximum ou un minimum local en un point $a$ **intérieur** à l'intervalle, alors $f'(a) = 0$.
:::

:::demonstration de=prop-sommet
**Idée.** Regarder le taux d'accroissement depuis la gauche, puis depuis la droite. On traite le maximum.

1. Pour $h$ petit, $f(a+h) - f(a) \leq 0$.
2. Si $h > 0$, le taux est $\leq 0$ : sa limite, $f'(a)$, est $\leq 0$.
3. Si $h < 0$, le taux est $\geq 0$ : sa limite, encore $f'(a)$, est $\geq 0$.
4. Donc $f'(a) = 0$.
:::

:::attention
La réciproque est fausse : $x^3$ a une pente nulle en $0$, sans sommet ni creux. Et au bord d'un intervalle, la pente peut ne pas être nulle : $5x$ sur $[0 \, ; 1]$ a son plus haut point en $1$, avec une pente de $5$.
:::

:::propriete id=prop-rolle titre="Théorème de Rolle"
Soit $f$ continue sur $[a \, ; b]$ et dérivable strictement entre $a$ et $b$, avec $f(a) = f(b)$. Alors il existe au moins un $c$, strictement entre $a$ et $b$, tel que $f'(c) = 0$.
:::

:::demonstration de=prop-rolle
**Idée.** Chercher un point plus haut ou plus bas que les bouts. (On admet qu'une fonction continue sur un intervalle fermé $[a \, ; b]$ y atteint un maximum et un minimum.)

1. Si $f$ prend une valeur plus grande que $f(a)$, son maximum est atteint à l'intérieur : la pente y est nulle.
2. Si elle prend une valeur plus petite, c'est son minimum qui est atteint à l'intérieur : même conclusion.
3. Sinon, $f$ est constante, et sa pente est nulle partout.
:::

:::exemple titre="Trouver le point de Rolle"
Soit $f(x) = x(x-9)^2$ sur $[0 \, ; 9]$. Trouve un point intérieur où sa pente est nulle.

--- solution ---

1. $f$ est un polynôme, donc continue et dérivable. $f(0) = f(9) = 0$ : le théorème s'applique.
2. $f'(x) = (x-9)^2 + 2x(x-9) = (x-9)(3x-9)$.
3. Elle s'annule en $9$, qui est un bout, et en $3$, qui convient.
:::

$\lvert x \rvert$ sur $[-1 \, ; 1]$ a la même valeur aux deux bouts, et jamais une pente nulle. Elle n'est pas dérivable en $0$ : le théorème ne s'applique pas.

:::point id=P1 type=nombre reponse="6"
La fonction $f(x) = x^3 + bx^2$ a un sommet en $x = -4$. Combien vaut $b$ ?
:::

## Une moyenne est atteinte {#S2}

:::propriete id=prop-accroissements titre="Théorème des accroissements finis"
Soit $f$ continue sur $[a \, ; b]$ et dérivable strictement entre $a$ et $b$. Alors il existe au moins un $c$, strictement entre $a$ et $b$, tel que $f'(c) = \dfrac{f(b) - f(a)}{b - a}$.
:::

:::demonstration de=prop-accroissements
**Idée.** Retirer la corde pour ramener les deux bouts à la même hauteur.

1. Soit $m = \dfrac{f(b) - f(a)}{b - a}$ la pente de la corde. On pose $g(x) = f(x) - mx$.
2. $g(b) - g(a) = f(b) - f(a) - m(b - a) = 0$ : les deux bouts sont à la même hauteur.
3. $g$ est continue sur $[a \, ; b]$ et dérivable à l'intérieur : Rolle donne $c$ avec $g'(c) = 0$.
4. $g'(c) = f'(c) - m$, donc $f'(c) = m$.
:::

Un contrôle de vitesse moyenne note l'heure de passage en deux points. Pour $10$ km parcourus en $4$ minutes $30$, la vitesse moyenne est $\dfrac{10}{270} \times 3\,600 \approx 133{,}3$ km/h. La position est une fonction dérivable du temps : à un instant au moins, la vitesse était exactement de $133{,}3$ km/h. Le principe est réel, les nombres sont inventés.

:::exemple titre="Trouver le point, quand on peut"
Soit $f(x) = x^3$ sur $[0 \, ; 3]$. Où la tangente est-elle parallèle à la corde ?

--- solution ---

1. La corde a pour pente $\dfrac{27 - 0}{3} = 9$.
2. $3c^2 = 9$ donne $c = \sqrt{3} \approx 1{,}73$.
3. Ce n'est pas le milieu, $1{,}5$. Le théorème garantissait l'existence du point, pas sa place.
:::

:::attention
Il peut y avoir plusieurs points $c$. Le théorème en garantit un, sans dire lequel.
:::

:::point id=P2 type=nombre reponse="1"
Soit $f(x) = x^3$. En quelle abscisse, **strictement** entre $-1$ et $2$, la tangente est-elle parallèle à la corde qui joint les points d'abscisses $-1$ et $2$ ?
:::

## Borner, puis démontrer {#S3}

:::propriete id=prop-borne titre="Inégalité des accroissements finis"
Si $\lvert f'(x) \rvert \leq M$ pour tout $x$ entre $a$ et $b$, alors $\lvert f(b) - f(a) \rvert \leq M \times \lvert b - a \rvert$.
:::

:::demonstration de=prop-borne
**Idée.** Le théorème précédent, avec des valeurs absolues.

1. $f(b) - f(a) = f'(c)(b - a)$ pour un certain $c$ entre $a$ et $b$.
2. $\lvert f(b) - f(a) \rvert = \lvert f'(c) \rvert \times \lvert b - a \rvert \leq M \times \lvert b - a \rvert$.
:::

Entre $100$ et $102$, la dérivée de $\sqrt{x}$ ne dépasse pas $\dfrac{1}{20}$. Donc $\sqrt{102} - 10 \leq \dfrac{2}{20} = 0{,}1$. La vraie valeur est $0{,}0995$.

:::finance sans_donnees="exemple fictif : au plus 7 € de perte par point, taux de 3 à 5 %"
Entre $3$ % et $5$ % de taux, une obligation ne perd jamais plus de $7$ € par point. Si le taux passe de $3$ % à $5$ %, la perte est d'au plus $7 \times 2 = 14$ €. Une estimation peut se tromper dans les deux sens ; une borne, non.
:::

:::propriete id=prop-monotone titre="Signe de la dérivée et variations"
Soit $f$ dérivable sur un **intervalle**. Si $f' \geq 0$, $f$ est croissante. Si $f' > 0$, elle est strictement croissante. Si $f' \leq 0$, elle est décroissante.
:::

:::demonstration de=prop-monotone
**Idée.** Prendre deux points quelconques et appliquer le théorème entre eux.

1. Soient $x < y$ dans l'intervalle. Il existe $c$ entre les deux avec $f(y) - f(x) = f'(c)(y - x)$.
2. $y - x > 0$, donc $f(y) - f(x)$ a le signe de $f'(c)$.
3. Si $f' \geq 0$ partout, $f(y) \geq f(x)$. Si $f' > 0$ partout, $f(y) > f(x)$. L'autre cas est symétrique.
:::

:::propriete id=prop-constante titre="Dérivée nulle"
Si $f' = 0$ sur un intervalle, $f$ y est constante. Si $f' = g'$ sur un intervalle, $f - g$ y est constante.
:::

:::demonstration de=prop-constante
**Idée.** Le même calcul, avec $f'(c) = 0$.

1. $f(y) - f(x) = 0 \times (y - x) = 0$ pour tous $x$ et $y$ de l'intervalle.
2. Pour la seconde phrase, on applique la première à $f - g$.
:::

« Un intervalle » est essentiel. Une fonction définie partout sauf en $0$ peut valoir $4$ à droite et $-7$ à gauche : sa dérivée est nulle partout, et elle n'est pas constante.

:::methode titre="Prouver qu'il y a exactement une solution"
1. **Au moins une** : la fonction est continue, et passe au-dessous puis au-dessus de la valeur cherchée.
2. **Au plus une** : sa dérivée est strictement positive (ou strictement négative) sur l'intervalle.
3. Conclus : exactement une.
:::

:::exemple titre="Exactement une solution"
Montre que $x^3 + 2x = 7$ a exactement une solution.

--- solution ---

1. $f(x) = x^3 + 2x$ est continue, $f(1) = 3$ et $f(2) = 12$ : au moins une solution, entre $1$ et $2$.
2. $f'(x) = 3x^2 + 2 > 0$ : $f$ est strictement croissante, donc au plus une.
3. Exactement une.
:::

:::point id=P3 type=nombre reponse="1"
Combien de solutions l'équation $x^3 - 27x = 60$ a-t-elle ?
:::

## La tangente qui cherche {#S4}

:::definition id=def-newton titre="Méthode de Newton"
Pour approcher une solution de $f(x) = 0$, on part d'un nombre $x_0$ et on répète $x_{n+1} = x_n - \dfrac{f(x_n)}{f'(x_n)}$. Chaque terme est le point où la tangente précédente coupe l'axe horizontal.
:::

La tangente en $x_n$ a pour équation $y = f(x_n) + f'(x_n)(x - x_n)$. Elle vaut $0$ quand $x - x_n = -\dfrac{f(x_n)}{f'(x_n)}$. Il faut une pente non nulle : une tangente horizontale ne coupe pas l'axe.

Pour $x^2 - 2$, la formule devient $\dfrac{1}{2}\left(x + \dfrac{2}{x}\right)$.

:::python
```python
x = 1
for i in range(4):
    x = (x + 2 / x) / 2
    print(x)
```
```sortie
1.5
1.4166666666666665
1.4142156862745097
1.4142135623746899
```
:::

$\sqrt{2} = 1{,}41421356237309\ldots$ : un chiffre juste, puis trois, puis six, puis douze. Près de la solution, le nombre de chiffres justes double à peu près à chaque tour. La dichotomie demande plus de trois coupes pour un seul chiffre.

:::attention
La méthode peut échouer. Pour $x^3 - 2x + 2$, en partant de $0$, elle donne $1$, puis $0$, puis $1$, sans fin. Pars assez près, et vérifie ta réponse dans l'équation.
:::

:::finance sans_donnees="exemple fictif : 6 € par an pendant trois ans, puis 100 €, prix de 98 €"
Un titre verse $6$ € par an pendant trois ans, puis $100$ €. Il se vend $98$ €. Quel est son taux ? À $5$ %, il vaudrait $102{,}72$ €, et baisserait de $2{,}77$ € par point. Il faut descendre de $4{,}72$ € : $\dfrac{4{,}72}{2{,}77} \approx 1{,}7$ point. Le premier tour donne $6{,}70$ %, le deuxième $6{,}76$ %, exact au centième.
:::

:::point id=P4 type=nombre reponse="4.5"
On cherche $\sqrt{20}$ avec la fonction $x^2 - 20$, en partant de $4$. Où arrive-t-on après un tour de la méthode de Newton ?
:::

## Comme un quant {#S5}

**Un moteur bridé.** Si $f(0) = 1$ et $f' \leq 2$, alors $f(5) \leq 11$, et la droite $1 + 2x$ l'atteint.

**Encadrer sans calculatrice.** Entre $1$ et $1{,}01$, la pente de $\ln$ est entre $\dfrac{1}{1{,}01}$ et $1$ : $\dfrac{1}{101} \leq \ln 1{,}01 \leq \dfrac{1}{100}$.

**Compter les zéros.** Si une dérivée s'annule exactement deux fois, la fonction s'annule au plus trois fois : quatre zéros en donneraient trois à la dérivée.

**Comparer deux fonctions.** $e^x - 1 - x$ a pour minimum $0$, atteint en $0$ : $e^x \geq 1 + x$ pour tout $x$.

**Un cas lent.** Pour $(x-1)^2$, un tour de Newton divise l'écart par $2$ seulement, car la pente s'annule à la solution. En partant de $2$, il faut $10$ tours pour être à moins d'un millième.

:::resume
- Sommet ou creux **intérieur**, fonction dérivable : la pente est nulle. La réciproque est fausse.
- Rolle : même hauteur aux deux bouts, donc une pente nulle entre les deux.
- Accroissements finis : la pente de la corde est atteinte par une tangente.
- $\lvert f' \rvert \leq M$ : l'écart est d'au plus $M$ fois la longueur.
- Sur un intervalle : $f' \geq 0$ donne croissante, $f' = 0$ donne constante.
- Exactement une solution : continuité pour « au moins », signe de la dérivée pour « au plus ».
- Newton : $x - \dfrac{f(x)}{f'(x)}$, puis recommencer. Rapide si l'on part près, et si la pente n'est pas nulle.
:::

:::references
- [exo7-analyse] couvre : extremums, théorème de Rolle, accroissements finis, méthode de Newton ; en français.
- [mit-18-01] couvre : théorème des accroissements finis, méthode de Newton, en vidéo ; en anglais.
- [securite-routiere-vitesse-moyenne] couvre : principe du contrôle de vitesse moyenne ; en français.
:::
