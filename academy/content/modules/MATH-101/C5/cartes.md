## Ordre sur les réels et intervalles {#S1}

:::mission ref=K01 kp=MATH-101.C5:traduire retour=S5 titre="Le chargement maximal d'un cargo spatial"
Avant de commencer, une estimation, même si tu ne sais pas encore poser le calcul. Indique aussi ta confiance. On ne corrige pas tout de suite : tu retrouveras cette question à la fin du chapitre, avec une méthode en trois lignes.
--- apres ---
Avec $n$ conteneurs : $640 + 55n \leq 1\,500$, donc $55n \leq 860$ et $n \leq 15{,}6$ environ. Un nombre de conteneurs est entier : au plus $15$. Arrondir à $16$ ferait dépasser la limite, avec $1\,520$ kg.
:::

:::predire ref=K02/1 kp=MATH-101.C5:ordre confiance=oui titre="Le plus petit des négatifs"
Prédis de tête : lequel de ces nombres est le plus petit ?
--- apres ---
Perdre $12$ € est pire que perdre $3$ € : $-12 < -3$, alors que $12 > 3$. Prendre l'opposé de deux nombres renverse leur ordre. Cette idée revient dans la section suivante, avec les inégalités.
:::

:::carte kp=MATH-101.C5:ordre lire=def-ordre ref=K03 titre="Comparer, c'est regarder une différence"
$a < b$ signifie que la différence $b - a$ est strictement positive ; $a \leq b$, qu'elle est positive. Comparer deux réels, c'est donc étudier le signe de leur différence. Par exemple, $\dfrac{2}{3} - \dfrac{5}{8} = \dfrac{16 - 15}{24} = \dfrac{1}{24} > 0$, donc $\dfrac{5}{8} < \dfrac{2}{3}$.
:::

:::piege ref=K04 kp=MATH-101.C5:ordre confiance=oui titre="Zéro est-il positif ?"
--- apres ---
En français, « positif » veut dire $\geq 0$ et « négatif » veut dire $\leq 0$ : $0$ est les deux. Pour exclure $0$, on dit « strictement positif », $x > 0$, ou « strictement négatif », $x < 0$. Ce chapitre suit cette convention à la lettre.
:::

:::carte kp=MATH-101.C5:ordre lire=def-intervalles figure=crochets ref=K05 titre="Les crochets d'un intervalle"
Une inégalité comme $x \geq 2$ a une infinité de solutions : on les décrit par un intervalle. Un crochet tourné vers l'intérieur inclut sa borne, pour une inégalité large ; tourné vers l'extérieur, il l'exclut, pour une inégalité stricte. Sur la figure, $-1 < x \leq 4$ s'écrit $\left]-1 ; 4\right]$.
:::

:::carte kp=MATH-101.C5:ordre ref=K06 titre="Taper un intervalle"
Dans l'application, tape les crochets du clavier et un point-virgule entre les bornes : `]-1 ; 4]`. L'infini s'écrit `inf`, toujours avec un crochet ouvert : `[2 ; +inf[`. Un décimal se tape `1.5` ou `1,5`, une fraction avec une barre, `7/3`. `R` désigne tous les réels et `vide` l'ensemble vide.
:::

:::carte ref=P1 kp=MATH-101.C5:ordre titre="Point de contrôle"
Une inégalité stricte à gauche, une large à droite : un crochet de chaque sorte.
:::

:::piege ref=K07 kp=MATH-101.C5:ordre confiance=oui titre="Un intervalle ou deux nombres ?"
--- apres ---
Ici, les deux crochets sont ouverts : l'intervalle exclut $3$ et $6$, justement les deux seuls nombres de $\{3 ; 6\}$. Les deux ensembles se ressemblent à l'écrit, mais n'ont aucun nombre en commun.
:::

:::carte kp=MATH-101.C5:intersection-reunion lire=def-intersection-reunion ref=K08 titre="« Et », « ou »"
L'intersection $I \cap J$, « $I$ inter $J$ », contient les réels qui sont à la fois dans $I$ et dans $J$. La réunion $I \cup J$, « $I$ union $J$ », contient ceux qui sont dans l'un au moins des deux. Des conditions reliées par « et » donnent une intersection ; par « ou », une réunion.
:::

:::exemple kp=MATH-101.C5:intersection-reunion ref=K09 pourquoi_apres=2 figure=inter-union titre="Inter et union, résolu"
Soit $I = \left[-2 ; 5\right[$ et $J = \left]1 ; 8\right]$. Détermine $I \cap J$ et $I \cup J$.
--- etape but="Placer sur la droite" ---
$I$ va de $-2$, inclus, à $5$, exclu ; $J$ va de $1$, exclu, à $8$, inclus. Sur la figure, ils se chevauchent entre $1$ et $5$.
--- etape but="Intersection" ---
On garde la plus grande borne de gauche, $1$, et la plus petite de droite, $5$, chacune avec son crochet : $I \cap J = \left]1 ; 5\right[$.
--- etape but="Réunion" ---
Pas de trou entre les deux : de la plus petite borne de gauche à la plus grande de droite, $I \cup J = \left[-2 ; 8\right]$. Dans l'application, une réunion de deux morceaux séparés se tape avec `U`.
:::

:::estompe ref=K10/1 kp=MATH-101.C5:intersection-reunion montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode avec $I = \left]-4 ; 3\right]$ et $J = \left[0 ; 6\right[$. Les bornes sont placées ; termine.
--- etape but="Placer les bornes" ---
$-4 < 0 < 3 < 6$ : $I$ et $J$ se chevauchent entre $0$ et $3$.
--- etape but="Intersection" ---
$\left[0 ; 3\right]$ : $0$ et $3$ sont dans $I$ et dans $J$.
--- etape but="Réunion" ---
$\left]-4 ; 6\right[$ : $-4$ et $6$ sont exclus.
:::

:::carte ref=K11 kp=MATH-101.C5:intersection-reunion titre="À toi, sans aide"
Sans aide : place les quatre bornes, puis demande-toi, pour chacune, si elle est dans $I$, dans $J$, ou dans les deux.
:::

:::carte ref=K56 kp=MATH-101.C5:intersection-reunion titre="Une seule borne en commun"
Cette fois, les deux intervalles se rejoignent en un point. Qu'ont-ils en commun ?
:::

:::classer ref=K12 kp=MATH-101.C5:intersection-reunion titre="Dedans ou dehors ?"
Un ensemble peut avoir un trou. Pour chaque nombre, regarde les crochets aux bornes.
:::

:::pont ref=K14 kp=MATH-101.C5:intersection-reunion domaine=physique titre="L'altitude de la station spatiale"
Les traces d'atmosphère qui subsistent en orbite basse freinent la Station spatiale internationale : elle perd peu à peu de l'altitude, et des moteurs la remontent de temps en temps. Son altitude reste donc dans une plage. Ajoute une condition, et l'ensemble des altitudes possibles devient une intersection.
--- apres ---
$\left]400 ; 460\right]$. Croiser plusieurs contraintes, c'est intersecter des intervalles. Le module « Gravitation, orbites et fusées avec les maths du lycée » calculera la vitesse d'un satellite sur une telle orbite basse.
:::

:::memo ref=K13 kp=MATH-101.C5:ordre titre="À retenir : les crochets"
:::

:::recap refs=K05,K06,P2 titre="Sans regarder"
:::

## Règles de calcul sur les inégalités {#S2}

:::predire ref=K15 kp=MATH-101.C5:regles confiance=oui titre="Multiplier par un nombre négatif"
Prédis le symbole avant de calculer en détail.
--- apres ---
$-6 > -15$ : $-15$ est plus à gauche. Multiplier par un nombre négatif retourne la droite graduée autour de $0$ : la gauche et la droite s'échangent, et le sens de l'inégalité avec elles.
:::

:::carte kp=MATH-101.C5:regles lire=prop-addition ref=K16 titre="Ajouter ne renverse jamais"
Pour tous réels $a$, $b$ et $c$ : $a \leq b$ équivaut à $a + c \leq b + c$. La différence des deux membres ne change pas : $(b + c) - (a + c) = b - a$. C'est vrai même si $c$ est négatif : de $x + 9 > 4$, on tire $x > -5$.
:::

:::pont ref=K17 kp=MATH-101.C5:regles domaine=physique titre="Le zéro absolu"
Le kelvin est l'unité de température du Système international. Son zéro, le zéro absolu, est la température la plus basse possible : l'agitation des particules y est minimale.
--- apres ---
$\theta \geq -273{,}15$ : rien n'est plus froid que $-273{,}15$ degrés Celsius. Une contrainte physique s'écrit souvent ainsi : une inégalité, puis l'intervalle des valeurs permises.
:::

:::carte kp=MATH-101.C5:regles lire=prop-multiplication ref=K18 titre="Multiplier : le signe décide"
Multiplier les deux membres par un nombre strictement positif conserve le sens. Par un nombre strictement négatif, il le renverse : si $a \leq b$ et $c < 0$, alors $ac \geq bc$. Diviser par $c$, c'est multiplier par $\dfrac{1}{c}$, du même signe que $c$ : même règle.
:::

:::exemple kp=MATH-101.C5:regles ref=K19 pourquoi_apres=1 titre="Pourquoi le sens se renverse, résolu"
On démontre : si $a \leq b$ et $c < 0$, alors $ac \geq bc$.
--- etape but="Écrire la différence" ---
Par distributivité, $bc - ac = c\,(b - a)$.
--- etape but="Signe de chaque facteur" ---
$b - a \geq 0$, car $a \leq b$ ; et $c < 0$. Un nombre positif fois un nombre strictement négatif donne un nombre négatif : $c\,(b - a) \leq 0$.
--- etape but="Conclure" ---
$bc - ac \leq 0$, donc $bc \leq ac$, c'est-à-dire $ac \geq bc$.
:::

:::carte kp=MATH-101.C5:regles lire=prop-somme ref=K21 titre="Additionner deux inégalités"
Si $a \leq b$ et $c \leq d$, alors $a + c \leq b + d$ : la différence $(b + d) - (a + c)$ est la somme de $b - a$ et de $d - c$, deux nombres positifs. En finance, on additionne ainsi les pertes maximales de plusieurs positions.
:::

:::piege ref=K20 kp=MATH-101.C5:regles confiance=oui titre="Soustraire deux encadrements"
--- apres ---
Contrôle avec les cas extrêmes : la plus petite différence prend le plus petit $a$ et le plus grand $b$, $1 - 3 = -2$ ; la plus grande, le plus grand $a$ et le plus petit $b$, $4 - 1 = 3$.
:::

:::carte kp=MATH-101.C5:encadrer ref=K22 titre="Encadrer une expression"
Pour encadrer une expression quand on connaît un encadrement de $x$, refais ses opérations sur les trois membres, dans l'ordre des priorités : d'abord la multiplication par le coefficient de $x$, en renversant les deux sens s'il est négatif, puis l'addition de la constante. Contrôle avec les valeurs extrêmes de $x$.
:::

:::exemple kp=MATH-101.C5:encadrer ref=K23 pourquoi_apres=1 titre="Un coefficient négatif, résolu"
On sait que $-2 < x \leq 1$. Encadre $5 - 3x$.
--- etape but="Multiplier par -3" ---
$-3$ est strictement négatif : les deux inégalités changent de sens, $6 > -3x \geq -3$.
--- etape but="Remettre dans l'ordre croissant" ---
$-3 \leq -3x < 6$. L'inégalité stricte reste attachée à la borne $6$, qui vient de $-2$.
--- etape but="Ajouter 5" ---
$2 \leq 5 - 3x < 11$. Contrôle : $x = 1$ donne $2$, atteint ; quand $x$ s'approche de $-2$, $5 - 3x$ s'approche de $11$ sans l'atteindre. Les valeurs forment $\left[2 ; 11\right[$.
:::

:::estompe ref=K24/1 kp=MATH-101.C5:encadrer montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode : on sait que $-2 \leq x < 3$, et l'on encadre $2 - 3x$. La multiplication est faite ; termine.
--- etape but="Multiplier par -3" ---
Les deux sens se renversent : $6 \geq -3x > -9$, soit $-9 < -3x \leq 6$.
--- etape but="Ajouter 2" ---
$-7 < 2 - 3x \leq 8$, donc $\left]-7 ; 8\right]$.
--- etape but="La plus grande valeur" ---
$8$, atteinte pour $x = -2$ : plus $x$ est petit, plus $2 - 3x$ est grand.
:::

:::carte ref=K25 kp=MATH-101.C5:encadrer titre="À toi, sans aide"
Sans aide : multiplie par le coefficient en renversant les sens, remets dans l'ordre croissant, puis ajoute la constante. Chaque symbole garde sa borne.
:::

:::carte ref=K57 kp=MATH-101.C5:encadrer titre="Le froid en montagne"
Même méthode, dans une situation concrète. Plus on monte, plus il fait froid : qu'est-ce que cela change à l'ordre des bornes ?
:::

:::pont ref=K26 kp=MATH-101.C5:encadrer domaine=finance titre="Le pire et le meilleur jour de 2025"
SPY est un fonds indiciel coté qui réplique le S&P 500. En 2025, les $250$ rendements journaliers du fonds (et non de l'indice), arrondis au centième de point de pourcentage, sont tous compris entre $-5{,}85\,\%$, le 4 avril, et $10{,}50\,\%$, le 9 avril.
--- apres ---
Cet encadrement décrit le passé, rien de plus. Les deux extrêmes de 2025 sont survenus à cinq jours d'écart : les fortes variations arrivent souvent groupées. Une séance future peut sortir de l'intervalle.
:::

:::memo ref=K27 kp=MATH-101.C5:regles titre="À retenir : le sens"
:::

:::recap refs=K18,K22,P3 titre="Sans regarder"
:::

## Inéquations du premier degré {#S3}

:::predire ref=K28/1 kp=MATH-101.C5:premier-degre confiance=oui titre="Combien d'entiers ?"
Prédis de tête, sans écrire.
--- apres ---
$2x - 3 > 9$ donne $2x > 12$, puis $x > 6$ : seuls $7$, $8$ et $9$ conviennent. Parmi les réels, il y en a une infinité, comme $6{,}5$ : on les décrit par l'intervalle $\left]6 ; +\infty\right[$.
:::

:::carte kp=MATH-101.C5:premier-degre lire=def-inequation ref=K29 titre="Solution d'une inéquation"
Une inéquation compare deux expressions de $x$ avec $<$, $\leq$, $>$ ou $\geq$. Un réel est solution si l'inégalité obtenue en le mettant à la place de $x$ est vraie. Pour $4x - 3 \geq x + 5$ et $x = 3$ : $9 \geq 8$, vrai. Résoudre, c'est trouver l'ensemble $S$ de toutes les solutions.
:::

:::carte kp=MATH-101.C5:premier-degre lire=def-premier-degre ref=K30 titre="Les gestes de la section précédente"
On résout une inéquation du premier degré comme une équation, avec les règles de la section précédente. Ajouter ou retirer une même quantité : le sens ne change pas. Multiplier ou diviser par un nombre strictement positif : non plus. Par un nombre strictement négatif : le sens se renverse.
:::

:::carte kp=MATH-101.C5:premier-degre lire=prop-signe-affine ref=K31 titre="Le signe de ax + b"
Pour $a \neq 0$, $ax + b$ s'annule en $x_0 = -\dfrac{b}{a}$. Il a le signe de $a$ à droite de $x_0$, et le signe contraire à gauche. Ainsi $-2x + 6$ s'annule en $3$ : il est strictement négatif pour $x > 3$, strictement positif pour $x < 3$.
:::

:::exemple kp=MATH-101.C5:premier-degre ref=K32 pourquoi_apres=2 titre="Des parenthèses, résolu"
Résous $2(3 - x) + 1 < 4x - 5$.
--- etape but="Développer" ---
$2(3 - x) + 1 = 6 - 2x + 1 = 7 - 2x$. L'inéquation devient $7 - 2x < 4x - 5$.
--- etape but="Regrouper du bon côté" ---
On ajoute $2x$ et $5$ aux deux membres, pour garder un coefficient de $x$ positif : $12 < 6x$.
--- etape but="Diviser" ---
On divise par $6$, strictement positif, sans changer le sens : $2 < x$, soit $x > 2$.
--- etape but="Écrire S et contrôler" ---
$S = \left]2 ; +\infty\right[$. Pour $x = 2$, les deux membres valent $3$ : l'inégalité est stricte, donc $2$ est exclu.
:::

:::estompe ref=K33/1 kp=MATH-101.C5:premier-degre montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode sur $2(x + 3) - 1 \geq 5x - 4$. Le membre de gauche est développé ; termine.
--- etape but="Développer à gauche" ---
$2x + 6 - 1 = 2x + 5$ : l'inéquation devient $2x + 5 \geq 5x - 4$.
--- etape but="Regrouper à droite" ---
On retire $2x$ et on ajoute $4$ aux deux membres : $9 \geq 3x$.
--- etape but="Diviser et conclure" ---
On divise par $3$, strictement positif : $3 \geq x$. Donc $S = \left]-\infty ; 3\right]$.
:::

:::carte ref=K34 kp=MATH-101.C5:premier-degre titre="À toi, sans aide"
Sans aide : développe en changeant les signes dans la parenthèse précédée d'un moins, regroupe les $x$ du côté où leur coefficient est positif, divise, puis écris l'intervalle.
:::

:::piege ref=K35 kp=MATH-101.C5:premier-degre confiance=oui titre="Quand les x disparaissent"
--- apres ---
Il reste $6 \geq 5$, vrai quel que soit $x$ : $S = \mathbb{R}$, tapé `R`. Si l'inégalité restante était fausse, comme $6 < 5$, aucun réel ne conviendrait : $S = \varnothing$, tapé `vide`.
:::

:::carte ref=P4 kp=MATH-101.C5:premier-degre titre="Point de contrôle"
Regroupe les $x$ à droite : leur coefficient restera positif.
:::

:::exemple kp=MATH-101.C5:double-produit ref=K37 pourquoi_apres=1 titre="Une inéquation double, résolu"
Une inéquation double réunit deux inégalités vraies en même temps. Quand $x$ n'est qu'au milieu, on applique chaque geste aux trois membres. Résous $-4 \leq 2 - 3x < 8$.
--- etape but="Retirer 2" ---
On retire $2$ aux trois membres : $-6 \leq -3x < 6$.
--- etape but="Diviser par -3" ---
Les deux inégalités changent de sens, et chacune garde sa borne : $2 \geq x > -2$.
--- etape but="Ordre croissant et S" ---
$-2 < x \leq 2$, donc $S = \left]-2 ; 2\right]$. Contrôle : $x = 2$ donne $-4$, et $-4 \leq -4$ est vrai ; $x = -2$ donne $8$, et $8 < 8$ est faux.
:::

:::estompe ref=K38/1 kp=MATH-101.C5:double-produit montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode sur $-6 < 4 - 2x \leq 10$. Le premier geste est fait ; termine.
--- etape but="Retirer 4" ---
$-10 < -2x \leq 6$.
--- etape but="Diviser par -2" ---
Les deux sens changent : $5 > x \geq -3$, soit $-3 \leq x < 5$.
--- etape but="Écrire S" ---
$S = \left[-3 ; 5\right[$.
:::

:::carte ref=K39 kp=MATH-101.C5:double-produit titre="À toi, sans aide"
Sans aide : retire la constante aux trois membres, divise en renversant les deux sens, puis remets dans l'ordre croissant.
:::

:::carte ref=K58 kp=MATH-101.C5:double-produit titre="Des solutions que l'on compte"
Résous d'abord dans les réels, puis ne garde que les entiers. Les crochets décident des deux cas limites.
:::

:::carte kp=MATH-101.C5:double-produit ref=K40 titre="« Et », « ou » entre deux inéquations"
Deux inéquations reliées par « et » : on résout chacune, puis on prend l'intersection des deux ensembles. Reliées par « ou » : leur réunion. Ainsi, « $x - 1 > 2$ et $3x \leq 15$ » donne $\left]3 ; +\infty\right[ \cap \left]-\infty ; 5\right]$, c'est-à-dire $\left]3 ; 5\right]$.
:::

:::pont ref=K41 kp=MATH-101.C5:double-produit domaine=info titre="Une condition en Python"
En Python, `if` exécute un bloc seulement si une condition est vraie. Comme en mathématiques, on peut enchaîner les comparaisons : `0 <= x < 10` est vraie exactement quand les deux inégalités le sont. Les mots `and` et `or` codent « et » et « ou ».
--- apres ---
$\left[-1 ; 2\right[$. Le module « Python 1 : environnement, variables, types et conditions » écrit ces tests avec `if`, `elif` et `else`, et les combine avec `and` et `or`.
:::

:::python kp=MATH-101.C5:double-produit
```python
for x in [-2, -1, 0, 1.5, 2]:
    y = 3 * x + 1
    print(x, -2 <= y < 7)
```
```sortie
-2 False
-1 True
0 True
1.5 True
2 False
```
--- apres ---
Le programme teste quelques valeurs : le crochet fermé en $-1$ et le crochet ouvert en $2$ se confirment. Il ne prouve rien pour les autres réels : seule la résolution le fait.
:::

:::carte kp=MATH-101.C5:double-produit ref=K42 titre="Le signe d'un produit"
Pour comparer un produit à $0$, étudie le signe de chaque facteur de part et d'autre de la valeur qui l'annule, puis applique la règle des signes. Pour $(x + 1)(x - 4)$ : entre $-1$ et $4$, les facteurs sont de signes contraires et le produit est négatif ; ailleurs, il est positif.
:::

:::memo ref=K36 kp=MATH-101.C5:premier-degre titre="À retenir : de quel côté est x ?"
:::

:::recap refs=K30,K34,P5 titre="Sans regarder"
:::

## Traduire une contrainte financière {#S4}

:::predire ref=K43/1 kp=MATH-101.C5:traduire confiance=oui titre="Le premier objet qui rapporte"
Prédis le nombre, puis indique ta confiance.
--- apres ---
Un seul objet fait la différence : le résultat vaut $0$ € pour $240$ objets et $25$ € pour $241$. C'est tout l'enjeu du symbole strict : $\geq 0$ autorise le point mort, $> 0$ l'exclut.
:::

:::classer ref=K44 kp=MATH-101.C5:traduire titre="Des mots aux symboles"
Pour chaque phrase, deux questions. La valeur limite convient-elle ? C'est elle qui décide entre large et strict. Puis : les autres valeurs permises sont-elles au-dessus ou en dessous ?
--- apres ---
D'autres mots, mêmes symboles : « au minimum », « pas moins de » donnent $\geq$ ; « au maximum », « au plus » donnent $\leq$ ; « plus de » donne $>$. « Entre … et … » donne une inéquation double : vérifie si les bornes sont incluses.
:::

:::piege ref=K45 kp=MATH-101.C5:traduire confiance=oui titre="Une perte d'au plus 8 %"
--- apres ---
« Au plus » porte sur la perte, mais l'inégalité porte sur la variation, qui est négative : elle devient $v \geq -0{,}08$. Un gain, ou une perte de $5\,\%$, respectent la limite ; une perte de $10\,\%$ non.
:::

:::exemple kp=MATH-101.C5:traduire ref=K46 pourquoi_apres=2 titre="Un ordre stop, résolu"
Exemple fictif. Tu achètes une action $90$ € et tu acceptes une perte d'au plus $7\,\%$. Un ordre stop vend automatiquement quand le cours descend jusqu'à un prix fixé à l'avance. Où le places-tu ?
--- etape but="Traduire" ---
Une variation d'au moins $-7\,\%$ : $\dfrac{p - 90}{90} \geq -0{,}07$.
--- etape but="Résoudre" ---
On multiplie par $90$ : $p - 90 \geq -6{,}3$, donc $p \geq 83{,}7$.
--- etape but="Répondre" ---
Les cours acceptables forment $\left[83{,}70 ; +\infty\right[$ : l'ordre stop se place à $83{,}70$ €. Raccourci : $90 \times 0{,}93 = 83{,}70$.
:::

:::estompe ref=K47/1 kp=MATH-101.C5:traduire montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode : action achetée $60$ €, perte d'au plus $5\,\%$. La perte maximale est calculée ; termine.
--- etape but="La perte maximale" ---
$60 \times 0{,}05 = 3$ €.
--- etape but="L'ordre stop" ---
$60 - 3 = 57$ €, ou directement $60 \times 0{,}95 = 57$ €.
--- etape but="Les cours acceptables" ---
$p \geq 57$ : $\left[57 ; +\infty\right[$.
:::

:::carte ref=K48 kp=MATH-101.C5:traduire titre="À toi, sans aide"
Sans aide, et dans l'autre sens : un gain d'au moins un certain pourcentage. Traduis par une inégalité sur la variation, puis multiplie par le prix d'achat.
:::

:::carte ref=P6 kp=MATH-101.C5:traduire titre="Point de contrôle"
Deux bornes, deux coefficients multiplicateurs : une baisse, puis une hausse.
:::

:::carte ref=K49 kp=MATH-101.C5:traduire titre="Un bénéfice, pas un point mort"
Pour une quantité minimale, écris le résultat en fonction de la quantité, traduis « bénéfice » par $> 0$, résous, puis prends le plus petit entier qui convient.
:::

:::carte ref=K59 kp=MATH-101.C5:traduire titre="À l'envers : les prix qui rapportent"
Le nombre d'abonnés est connu, c'est le prix que l'on cherche. Écris le résultat en fonction du prix.
:::

:::carte kp=MATH-101.C5:traduire ref=K50 titre="Comparer deux grilles de frais"
Exemple fictif. Un courtier facture une partie fixe plus un pourcentage du montant de l'ordre ; un autre, seulement un pourcentage. Pour savoir quand le premier est moins cher, on résout une inéquation du premier degré. Attention à l'écriture décimale : $0{,}1\,\%$ s'écrit $0{,}001$.
:::

:::pont ref=K51/1 kp=MATH-101.C5:traduire domaine=physique titre="Une cote et sa tolérance"
En fabrication mécanique, une longueur s'écrit souvent avec une tolérance : $50 \pm 0{,}2$ mm veut dire que la longueur réelle doit rester entre $49{,}8$ et $50{,}2$ mm. Une tolérance, c'est une inéquation double.
--- apres ---
$\left[119{,}5 ; 120{,}5\right]$. « D'au plus » inclut les bornes. Un plan technique fixe ainsi une plage pour chaque cote : une pièce hors de l'intervalle est refusée.
:::

:::pont ref=K52/1 kp=MATH-101.C5:traduire domaine=maths titre="Un intervalle autour d'une estimation"
En statistique, on résume souvent une estimation par une valeur centrale plus ou moins une marge. Le module « Statistiques » construira ces intervalles de confiance, par exemple pour le rendement moyen mensuel d'un indice.
--- apres ---
La marge vaut la moitié de la largeur : $\left[2{,}1 ; 3{,}5\right]$ s'écrit $2{,}8 \pm 0{,}7$. Un intervalle de confiance indique une plage de valeurs plausibles, jamais une certitude.
:::

:::memo ref=K53 kp=MATH-101.C5:traduire titre="À retenir : un bénéfice"
:::

:::recap refs=K48,P7,K50 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S5}

:::serie ref=K54 kp=MATH-101.C5:regles titre="Le chapitre en quatre gestes"
Le signe du coefficient, le mot « ou », le mot « au moins » : ce sont eux qui décident du résultat.
:::

:::recap refs=K25,K34,K39,K49 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs : encadrement, inéquation, inéquation double, bénéfice.
:::
