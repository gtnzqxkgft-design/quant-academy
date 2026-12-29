## Le budget de la nuit {#S1}

:::presentation
Un assureur ne connaît ni le nombre d'accidents de la nuit prochaine, ni leur prix. Il lui faut pourtant un budget et une marge. Ce chapitre apprend à calculer une moyenne quand on sait quelque chose, à recoller ces moyennes, à mesurer ce qu'une information vaut, et à séparer deux hasards mêlés.
:::

:::objectifs
- Calculer une espérance conditionnelle, avec un tableau ou une densité.
- Retrouver une moyenne en la découpant par situations, ou par le premier pas.
- Dire quelle prévision rend le carré de l'erreur le plus petit, et pourquoi.
- Séparer la variance en une part expliquée et une part qui reste.
- Calculer la moyenne et la variance d'une somme dont le nombre de termes est au hasard.
:::

L'exemple qui sert partout est fictif : un kiosque à glaces.

| Météo | Fréquence | Ventes moyennes | Écart-type |
|---|---|---|---|
| Froid | $50$ % | $40$ | $10$ |
| Doux | $30$ % | $100$ | $20$ |
| Chaud | $20$ % | $200$ | $40$ |

Sans la météo, on prévoit $90$, la moyenne de l'année. Avec la météo, on prévoit $40$, $100$ ou $200$.

## Une moyenne par situation {#S2}

:::definition id=def-esperance-conditionnelle titre="Espérance conditionnelle"
L'espérance de $X$ sachant $Y = y$ est la moyenne calculée avec la loi conditionnelle :
$$E(X \mid Y = y) = \sum_x x\,P(X = x \mid Y = y) \quad \text{ou} \quad \int_{-\infty}^{+\infty} x\,f_{X \mid Y}(x \mid y)\,\mathrm{d}x.$$
C'est un nombre, noté $g(y)$. La **variable aléatoire** $g(Y)$ se note $E(X \mid Y)$.
:::

:::propriete id=prop-connu titre="Ce qu'on sait sort"
Pour toute fonction $h$ : $E(h(Y)\,X \mid Y) = h(Y)\,E(X \mid Y)$. Et si $X$ et $Y$ sont indépendantes, $E(X \mid Y) = E(X)$.
:::

:::exemple titre="Une coupe plate"
Un point tombe au hasard dans le triangle $0 < x < y < 1$. Calculer $E(X \mid Y)$.

--- solution ---

1. Sachant $Y = y$, $X$ est uniforme sur $[0 \,; y]$.
2. Sa moyenne est le milieu : $E(X \mid Y = y) = \frac{y}{2}$.
3. Donc $E(X \mid Y) = \frac{Y}{2}$, une variable aléatoire.
:::

:::exemple titre="Une coupe en pente"
Densité $x + y$ sur le carré de côté $1$. Calculer $E(X \mid Y = 1)$.

--- solution ---

1. La coupe est $x + 1$, d'aire $\frac32$.
2. $\int_0^1 x(x + 1)\,\mathrm{d}x = \frac56$.
3. $\frac{5/6}{3/2} = \frac59$.
:::

:::point id=P1 type=nombre reponse="4"
On lance un dé. Sachant que le résultat est pair, quelle est sa moyenne ?
:::

## La moyenne des moyennes {#S3}

:::propriete id=prop-esperance-totale titre="Espérance totale"
$$E(X) = E\big(E(X \mid Y)\big)$$
Avec des situations : $E(X) = \sum_y P(Y = y)\,E(X \mid Y = y)$.
:::

:::demonstration de=prop-esperance-totale
Dans le cas discret, on remplace chaque moyenne conditionnelle par sa définition :
$$\sum_y P(Y = y) \sum_x x\,\frac{P(X = x \text{ et } Y = y)}{P(Y = y)} = \sum_x x \sum_y P(X = x \text{ et } Y = y) = \sum_x x\,P(X = x).$$
Avec des densités, le calcul est le même, avec des intégrales.
:::

:::exemple titre="Le bâton cassé deux fois"
On casse un bâton de $1$ m au hasard, on garde la gauche ($Y$), on recommence ($X$). Calculer $E(X)$.

--- solution ---

1. $E(X \mid Y) = \frac{Y}{2}$.
2. $E(X) = \frac{E(Y)}{2} = \frac{1}{4}$ de mètre.
:::

:::propriete id=prop-premier-succes titre="Attendre le premier succès"
Si chaque essai réussit avec la probabilité $p > 0$, indépendamment des autres, le nombre moyen d'essais jusqu'au premier succès est $\frac1p$.
:::

:::demonstration de=prop-premier-succes
On conditionne par le premier essai. Il coûte $1$ ; avec la probabilité $1 - p$, il échoue et tout recommence. Le nombre moyen $x$, qui est fini, vérifie donc $x = 1 + (1 - p)x$, d'où $px = 1$.
:::

:::methode titre="Conditionner par le premier pas"
1. Nommer une inconnue par situation : « il me reste $x$ en moyenne depuis ici ».
2. Écrire ce que coûte un pas, puis la moyenne des situations où il mène.
3. Résoudre le système.
:::

:::exemple titre="Un dé et une relance"
On gagne le numéro du dé, en euros ; on peut relancer une fois, et le second résultat compte. Quelle est la valeur du jeu ?

--- solution ---

1. Relancer rapporte $3{,}5$ en moyenne : on garde $4$, $5$, $6$.
2. Une fois sur deux on garde, avec une moyenne de $5$ ; sinon, on relance.
3. $\frac12 \times 5 + \frac12 \times 3{,}5 = 4{,}25$ €.
:::

:::point id=P2 type=nombre reponse="17"
Un appel est court dans $30$ % des cas, avec une durée moyenne de $10$ minutes, et long sinon, avec une moyenne de $20$ minutes. Combien de minutes dure un appel, en moyenne ?
:::

## La meilleure prévision {#S4}

:::propriete id=prop-meilleure titre="La moyenne minimise le carré de l'erreur"
Pour tout nombre $a$ : $E\big((X - a)^2\big) = V(X) + (E(X) - a)^2$. Le minimum est atteint pour $a = E(X)$. Parmi toutes les fonctions de $Y$, celle qui rend $E\big((X - g(Y))^2\big)$ le plus petit est $g(Y) = E(X \mid Y)$.
:::

:::demonstration de=prop-meilleure
On écrit $X - a = (X - m) + (m - a)$ avec $m = E(X)$. En développant, le double produit vaut $2(m - a)E(X - m) = 0$. Il reste $V(X) + (m - a)^2$. Pour une prévision qui dépend de $Y$, on refait ce calcul **sachant** $Y = y$ : le meilleur nombre est $E(X \mid Y = y)$, pour chaque $y$. L'espérance totale recolle les situations.
:::

:::exemple titre="Un délai à annoncer"
Un colis met $1$, $3$ ou $8$ jours, avec les probabilités $0{,}5$, $0{,}3$ et $0{,}2$. Quel délai annoncer si la pénalité est le carré de l'erreur ?

--- solution ---

1. $E(X) = 0{,}5 + 0{,}9 + 1{,}6 = 3$.
2. $E(X^2) = 0{,}5 + 2{,}7 + 12{,}8 = 16$, donc $V(X) = 7$.
3. La pénalité en annonçant $a$ est $7 + (3 - a)^2 = a^2 - 6a + 16$ : le minimum est $7$, en $a = 3$.
:::

:::attention
Si la pénalité est la distance $\lvert X - a \rvert$, la meilleure annonce est la **médiane**. La meilleure prévision dépend de la pénalité.
:::

:::point id=P3 type=nombre reponse="9"
$X$ a pour moyenne $12$ et pour variance $5$. On annonce $14$. Combien vaut, en moyenne, le carré de l'erreur ?
:::

## Deux sources de doute {#S5}

:::propriete id=prop-variance-totale titre="Variance totale"
$$V(X) = E\big(V(X \mid Y)\big) + V\big(E(X \mid Y)\big)$$
Le premier terme est ce qui reste, en moyenne, quand on connaît $Y$ ; le second est ce que $Y$ explique.
:::

:::demonstration de=prop-variance-totale
Sachant $Y$ : $E(X^2 \mid Y) = V(X \mid Y) + E(X \mid Y)^2$. On prend l'espérance des deux côtés : $E(X^2) = E(V(X \mid Y)) + E(E(X \mid Y)^2)$. On retire $E(X)^2$, qui est aussi le carré de la moyenne de $E(X \mid Y)$ : les deux derniers termes forment $V(E(X \mid Y))$.
:::

:::exemple titre="Le kiosque"
Quelle part de la variance des ventes la météo explique-t-elle ?

--- solution ---

1. Dedans : $0{,}5 \times 100 + 0{,}3 \times 400 + 0{,}2 \times 1\,600 = 490$.
2. Entre : $0{,}5 \times 40^2 + 0{,}3 \times 100^2 + 0{,}2 \times 200^2 - 90^2 = 11\,800 - 8\,100 = 3\,700$.
3. Total : $4\,190$. Part expliquée : $\frac{3\,700}{4\,190} \approx 88$ %.
:::

:::propriete id=prop-somme-aleatoire titre="Somme d'un nombre aléatoire de termes"
Soit $S = C_1 + \dots + C_N$, où les $C_i$ sont indépendants, de même loi que $C$, et indépendants de $N$. Alors
$$E(S) = E(N)\,E(C), \qquad V(S) = E(N)\,V(C) + V(N)\,E(C)^2.$$
:::

:::demonstration de=prop-somme-aleatoire
Sachant $N = n$, $S$ est une somme de $n$ termes indépendants : $E(S \mid N) = N\,E(C)$ et $V(S \mid N) = N\,V(C)$. L'espérance totale donne $E(S)$. La variance totale donne $E(N\,V(C)) + V(N\,E(C))$, soit le résultat.
:::

:::exemple titre="Une nuit de trottinettes"
$E(N) = 4$, $V(N) = 4$, $E(C) = 500$ €, écart-type de $C$ : $300$ €.

--- solution ---

1. $E(S) = 2\,000$ €.
2. $V(S) = 4 \times 90\,000 + 4 \times 250\,000 = 1\,360\,000$.
3. Écart-type : environ $1\,166$ €. Si $N$ valait toujours $4$, ce serait $600$ €.
:::

:::point id=P4 type=nombre reponse="13"
Une fois sur deux, la moyenne de $X$ est $2$ ; sinon, $8$. Dans chaque situation, la variance est $4$. Quelle est la variance de $X$ ?
:::

:::point id=P5 type=nombre reponse="110"
$E(N) = 2$, $V(N) = 1$, $E(C) = 10$, $V(C) = 5$. Quelle est la variance de la somme de $N$ termes indépendants de même loi que $C$ ?
:::

## Comme un quant {#S6}

:::exemple titre="Pile pile, ou pile face ?"
Combien de lancers faut-il en moyenne pour voir pile puis pile ? Et pile puis face ?

--- solution ---

1. Pile pile : $x$ depuis le départ, $y$ après un pile. $x = 1 + \frac{y}{2} + \frac{x}{2}$ et $y = 1 + \frac{x}{2}$. On trouve $x = 6$.
2. Pile face : après un pile, un autre pile ne fait rien perdre. $y = 1 + \frac{y}{2}$ donc $y = 2$, puis $x = 2 + y = 4$.
3. Les deux suites sont aussi probables, mais un échec coûte plus cher dans la première.
:::

:::exemple titre="Un dé et deux relances"
Quelle est la valeur du jeu avec deux relances possibles ?

--- solution ---

1. Avec une relance, le jeu vaut $4{,}25$ : c'est le seuil. On garde $5$ et $6$.
2. $\frac13 \times 5{,}5 + \frac23 \times 4{,}25 = \frac{14}{3}$, environ $4{,}67$ €.
:::

:::point id=P6 type=nombre reponse="2.5"
Une pièce truquée tombe sur pile avec la probabilité $0{,}4$. Combien de lancers faut-il en moyenne pour obtenir pile ?
:::

## Récapitulatif {#S7}

:::resume
- $E(X \mid Y = y)$ est un nombre ; $E(X \mid Y)$ est une variable aléatoire.
- Espérance totale : la moyenne des moyennes, pesée, redonne la moyenne.
- Problème trop dur ? Fais comme si tu connaissais $Y$, ou le premier pas.
- Premier succès : $\frac1p$ essais en moyenne.
- $E(X \mid Y)$ est la meilleure prévision quand la pénalité est le carré de l'erreur.
- Variance totale : ce qui reste, plus ce que $Y$ explique.
- Somme de $N$ termes : $V(S) = E(N)V(C) + V(N)E(C)^2$.
:::

:::references
- [mit-6-041] couvre : l'espérance conditionnelle, l'espérance et la variance totales, les sommes d'un nombre aléatoire de termes ; en anglais.
- [bertsekas-tsitsiklis] couvre : les mêmes résultats, avec de nombreux exercices corrigés ; en anglais.
:::
