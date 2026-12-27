## Puissances de dix et notation scientifique {#S1}

:::presentation
Le rayon de la Terre mesure environ $6\,378$ km ; une année-lumière, environ $9\,461$ milliards de kilomètres. Entre les deux, il y a neuf zéros de plus, et l'œil ne compte pas bien les zéros. La notation scientifique, vue en MATH-101, range chaque nombre en deux morceaux : un nombre entre $1$ et $10$ qui porte la précision, une puissance de dix qui porte la taille. Ce chapitre l'applique aux distances de l'espace : tu y calculeras des produits et des quotients de très grands nombres sans calculatrice, tu donneras un ordre de grandeur en justifiant le choix de la puissance de dix, et tu arrondiras un résultat avec un nombre de chiffres significatifs qui dit honnêtement ce que l'on sait.
:::

:::objectifs
- Écrire un nombre en notation scientifique et lire l'exposant comme une mesure de taille.
- Multiplier et diviser des nombres écrits en notation scientifique, puis renormaliser le résultat.
- Donner l'ordre de grandeur d'un nombre et justifier la règle du seuil $\sqrt{10}$.
- Compter les chiffres significatifs d'une valeur et arrondir un produit ou un quotient en conséquence.
:::

Les longueurs et les durées de l'espace citées dans ce chapitre sont des valeurs exactes par définition, ou des valeurs de référence publiées par l'Union astronomique internationale (UAI) et par la NASA ; les exemples inventés sont signalés comme fictifs.

:::definition id=def-notation-scientifique titre="Notation scientifique (rappel de MATH-101)"
La notation scientifique d'un réel $x > 0$ est son écriture
$$x = a \times 10^n, \quad \text{avec } 1 \leq a < 10 \text{ et } n \text{ entier relatif}.$$
Le nombre $a$ s'appelle la mantisse et $n$ l'exposant. Cette écriture existe et elle est unique. Pour un réel négatif, on écrit $x = -a \times 10^n$ avec le même $a$ et le même $n$ que pour $-x$.
:::

Pour un nombre plus grand que $1$, l'exposant $n$ vaut le nombre de chiffres de la partie entière, moins un : $149\,597\,870\,700$ a $12$ chiffres, donc $n = 11$. Pour un nombre entre $0$ et $1$, l'exposant est négatif : son opposé, $-n$, compte de combien de rangs il faut décaler la virgule vers la droite pour placer le premier chiffre non nul avant elle.

:::exemple titre="Trois longueurs de l'espace"
Écris en notation scientifique : l'unité astronomique, $1$ ua $= 149\,597\,870\,700$ m exactement ; le rayon équatorial nominal de la Terre, $6\,378\,100$ m ; le demi-grand axe de l'orbite de la Lune, $384\,400$ km, en mètres.

--- solution ---

Unité astronomique : on place la virgule après le premier chiffre, $a = 1{,}495\,978\,707$, et on l'a décalée de $11$ rangs. Donc $1$ ua $= 1{,}495\,978\,707 \times 10^{11}$ m.

Rayon de la Terre : $6\,378\,100 = 6{,}3781 \times 10^{6}$ m. Les deux zéros de la fin disparaissent de la mantisse : ils ne servaient qu'à placer la virgule.

Lune : $384\,400$ km $= 384\,400 \times 10^{3}$ m $= 3{,}844 \times 10^{5} \times 10^{3}$ m $= 3{,}844 \times 10^{8}$ m.

Contrôle : les trois mantisses sont comprises entre $1$ et $10$.
:::

:::attention
$45 \times 10^{6}$ n'est pas en notation scientifique : la mantisse dépasse $10$. On écrit $45 = 4{,}5 \times 10^{1}$, donc $45 \times 10^{6} = 4{,}5 \times 10^{7}$. De même, $0{,}8 \times 10^{-3} = 8 \times 10^{-4}$. Quand la mantisse grandit, l'exposant diminue, et inversement : le produit ne change pas.
:::

:::point id=P1 type=nombre reponse="11"
On écrit $384\,400\,000\,000$ en notation scientifique $a \times 10^n$. Que vaut $n$ ?
:::

## Calculer en notation scientifique {#S2}

La notation scientifique sert surtout à calculer : pour multiplier deux nombres, on multiplie les mantisses entre elles et les puissances de dix entre elles.

:::propriete id=prop-produit-scientifique titre="Produit et quotient en notation scientifique"
Soit $x = a \times 10^m$ et $y = b \times 10^n$, avec $1 \leq a < 10$, $1 \leq b < 10$, $m$ et $n$ entiers. Alors
$$x y = (a b) \times 10^{m + n} \quad \text{et} \quad \dfrac{x}{y} = \dfrac{a}{b} \times 10^{m - n}.$$
De plus, $1 \leq a b < 100$ et $0{,}1 < \dfrac{a}{b} < 10$. Il suffit donc de décaler la virgule d'au plus un rang pour retrouver une notation scientifique : si $a b \geq 10$, on écrit $a b = \dfrac{a b}{10} \times 10^{1}$ ; si $\dfrac{a}{b} < 1$, on écrit $\dfrac{a}{b} = \left(10 \times \dfrac{a}{b}\right) \times 10^{-1}$.
:::

:::demonstration de=prop-produit-scientifique
**Idée.** On regroupe les facteurs, puis on encadre la nouvelle mantisse.

1. La multiplication est commutative et associative : $x y = a \times 10^m \times b \times 10^n = (a b) \times (10^m \times 10^n)$.
2. Par la règle des exposants de MATH-101, $10^m \times 10^n = 10^{m + n}$. D'où la formule du produit. Pour le quotient, $\dfrac{a \times 10^m}{b \times 10^n} = \dfrac{a}{b} \times \dfrac{10^m}{10^n} = \dfrac{a}{b} \times 10^{m - n}$.
3. Encadrement du produit : de $1 \leq a < 10$ et $1 \leq b < 10$, tous positifs, on tire $1 \times 1 \leq a b < 10 \times 10$, soit $1 \leq a b < 100$.
4. Encadrement du quotient : $\dfrac{a}{b}$ est le plus grand quand $a$ est grand et $b$ petit, donc $\dfrac{a}{b} < \dfrac{10}{1} = 10$ ; il est le plus petit quand $a$ est petit et $b$ grand, donc $\dfrac{a}{b} > \dfrac{1}{10} = 0{,}1$.
5. Si $10 \leq a b < 100$, alors $1 \leq \dfrac{a b}{10} < 10$ : un seul décalage suffit. Si $0{,}1 < \dfrac{a}{b} < 1$, alors $1 < 10 \times \dfrac{a}{b} < 10$ : un seul décalage suffit aussi.
:::

:::methode titre="Calculer un produit ou un quotient de grands nombres"
1. Écris chaque nombre en notation scientifique.
2. Multiplie, ou divise, les mantisses ; additionne, ou soustrais, les exposants.
3. Si la mantisse obtenue n'est pas entre $1$ et $10$, décale la virgule d'un rang et corrige l'exposant de $1$.
4. Contrôle l'ordre de grandeur : le résultat a-t-il une taille plausible ?
:::

:::exemple titre="L'année-lumière"
L'année-lumière est la distance parcourue par la lumière dans le vide en une année julienne de $365{,}25$ jours, soit $31\,557\,600$ s. La vitesse de la lumière vaut exactement $c = 299\,792\,458$ m/s. Calcule l'année-lumière en notation scientifique, avec quatre chiffres pour la mantisse.

--- solution ---

On écrit $c = 2{,}997\,924\,58 \times 10^{8}$ m/s et $t = 3{,}155\,76 \times 10^{7}$ s.

Mantisses : $2{,}997\,924\,58 \times 3{,}155\,76 \approx 9{,}4607$. Exposants : $8 + 7 = 15$.

Donc $1$ al $= c \times t \approx 9{,}461 \times 10^{15}$ m, près de $10^{16}$ m. La valeur exacte, calculée avec Python, est $9\,460\,730\,472\,580\,800$ m : les deux valeurs de départ sont exactes, donc le produit l'est aussi.
:::

:::exemple titre="Huit minutes de lumière"
Combien de temps la lumière met-elle pour parcourir une unité astronomique, $1{,}495\,978\,707 \times 10^{11}$ m ?

--- solution ---

La durée est la distance divisée par la vitesse : $t = \dfrac{1{,}495\,978\,707 \times 10^{11}}{2{,}997\,924\,58 \times 10^{8}}$.

Mantisses : $\dfrac{1{,}495\,978\,707}{2{,}997\,924\,58} \approx 0{,}499\,00$. Exposants : $11 - 8 = 3$. On obtient $0{,}499\,00 \times 10^{3}$, qu'on renormalise : $t \approx 4{,}990 \times 10^{2}$ s, soit $499{,}0$ s.

En minutes : $\dfrac{499{,}0}{60} \approx 8{,}32$ min, environ $8$ min $19$ s. La lumière qui quitte le Soleil met un peu plus de huit minutes à parcourir une unité astronomique.
:::

:::attention
Une puissance de dix se multiplie en additionnant les exposants, jamais en les multipliant : $10^{8} \times 10^{7} = 10^{15}$, pas $10^{56}$. Et après un produit ou un quotient, vérifie la mantisse : $(4 \times 10^{5}) \times (3 \times 10^{7}) = 12 \times 10^{12}$, qui s'écrit $1{,}2 \times 10^{13}$.
:::

Python écrit la notation scientifique avec la lettre `e` : `3e8` désigne $3 \times 10^{8}$. Le format `.3e` affiche un nombre avec trois chiffres après la virgule de la mantisse.

:::python
```python
c = 299_792_458                # m/s, valeur exacte
annee = 365.25 * 86_400        # s, année julienne
al = c * annee                 # année-lumière, en m
print(al)
print(f"{al:.3e}")
ua = 149_597_870_700           # m, valeur exacte
print(round(al / ua))          # nombre d'unités astronomiques dans une année-lumière
```
```sortie
9460730472580800.0
9.461e+15
63241
```
:::

:::point id=P2 type=nombre reponse="13"
On calcule $(4 \times 10^{5}) \times (3 \times 10^{7})$ et on écrit le résultat en notation scientifique $a \times 10^n$. Que vaut $n$ ?
:::

## Ordre de grandeur {#S3}

Pour comparer des tailles très différentes, on oublie souvent la mantisse et on ne garde qu'une puissance de dix : l'ordre de grandeur. Il faut alors choisir entre $10^n$ et $10^{n + 1}$. Sur une échelle logarithmique, où les graduations $10^{6}$, $10^{7}$, $10^{8}$… sont régulièrement espacées, chaque puissance de dix occupe la même longueur ; la distance qui compte entre deux nombres est leur rapport, pas leur différence.

:::definition id=def-ordre-grandeur titre="Ordre de grandeur"
Soit $x = a \times 10^n$ en notation scientifique. L'ordre de grandeur de $x$ est la puissance de dix la plus proche de $x$ en rapport :
$$\text{ordre de grandeur de } x = \begin{cases} 10^{n} & \text{si } a < \sqrt{10}, \\ 10^{n + 1} & \text{si } a \geq \sqrt{10}, \end{cases} \qquad \sqrt{10} \approx 3{,}16.$$
:::

:::propriete id=prop-seuil-racine titre="Le seuil est la racine de dix"
Soit $x = a \times 10^n$ avec $1 \leq a < 10$. Le rapport entre $x$ et $10^n$ est plus petit que le rapport entre $10^{n + 1}$ et $x$ si et seulement si $a < \sqrt{10}$.
:::

:::demonstration de=prop-seuil-racine
**Idée.** On compare les deux rapports, chacun pris de façon à être supérieur ou égal à $1$.

1. $x$ est entre $10^n$ et $10^{n + 1}$. Le rapport de $x$ à la puissance du dessous vaut $\dfrac{x}{10^n} = a$. Le rapport de la puissance du dessus à $x$ vaut $\dfrac{10^{n + 1}}{x} = \dfrac{10}{a}$.
2. $10^n$ est la plus proche en rapport quand $a < \dfrac{10}{a}$.
3. Comme $a > 0$, on peut multiplier les deux membres par $a$ sans changer le sens de l'inégalité : $a < \dfrac{10}{a}$ équivaut à $a^2 < 10$.
4. Comme $a > 0$ et que la fonction racine carrée est croissante, $a^2 < 10$ équivaut à $a < \sqrt{10}$.
:::

Le seuil $\sqrt{10}$ est le milieu de l'intervalle de $10^n$ à $10^{n + 1}$ sur l'échelle logarithmique : $10^{n + 1/2} = \sqrt{10} \times 10^n$. On rencontre aussi une autre règle, qui compare la mantisse à $5$, le milieu ordinaire de l'intervalle de $1$ à $10$. Les deux règles ne diffèrent que pour $3{,}16 \leq a < 5$. Exemple : la distance moyenne Terre-Lune, $3{,}844 \times 10^{8}$ m, a pour ordre de grandeur $10^{9}$ m avec la règle de $\sqrt{10}$, et $10^{8}$ m avec la règle de $5$. Dans ce cours, on suit la règle de $\sqrt{10}$, justifiée par la propriété.

:::exemple titre="Le Soleil, Jupiter et la Terre"
Les rayons nominaux de l'UAI sont : Soleil $6{,}957 \times 10^{8}$ m, Jupiter $7{,}1492 \times 10^{7}$ m à l'équateur, Terre $6{,}3781 \times 10^{6}$ m à l'équateur. Donne l'ordre de grandeur de chaque rayon, puis le rapport du rayon du Soleil à celui de la Terre.

--- solution ---

Les trois mantisses, $6{,}957$, $7{,}1492$ et $6{,}3781$, dépassent $\sqrt{10} \approx 3{,}16$. Les ordres de grandeur sont donc $10^{9}$ m pour le Soleil, $10^{8}$ m pour Jupiter et $10^{7}$ m pour la Terre.

Rapport : $\dfrac{6{,}957 \times 10^{8}}{6{,}3781 \times 10^{6}} = \dfrac{6{,}957}{6{,}3781} \times 10^{2} \approx 1{,}091 \times 10^{2} \approx 109$. Le rayon du Soleil vaut environ $109$ rayons terrestres. Les ordres de grandeur donnaient déjà $\dfrac{10^{9}}{10^{7}} = 10^{2}$ : un rapport d'ordres de grandeur est un premier contrôle rapide.
:::

:::attention
L'ordre de grandeur ne se lit pas sur l'exposant seul. $7{,}1492 \times 10^{7}$ m a pour ordre de grandeur $10^{8}$ m, pas $10^{7}$ m : la mantisse $7{,}1492$ est plus proche de $10$ que de $1$ en rapport. Regarde toujours la mantisse avant de conclure.
:::

:::finance faits="spy_2025_moyenne_pct,spy_2025_nb_rendements"
En finance aussi, les ordres de grandeur évitent des erreurs de lecture. Sur les 250 rendements journaliers du fonds indiciel SPY en 2025, la moyenne vaut 0,0727 %, soit $0{,}000\,727 = 7{,}27 \times 10^{-4}$ en nombre décimal. Son ordre de grandeur est $10^{-3}$, car $7{,}27 > \sqrt{10}$. En points de base, l'unité des petits écarts de taux qui vaut $10^{-4}$, cette moyenne vaut $7{,}27$ points de base. Confondre $0{,}0727$ et $0{,}0727\,\%$ revient à se tromper d'un facteur $10^{2}$. Ces chiffres décrivent l'année 2025 ; ils ne disent rien des rendements futurs.
:::

:::point id=P3 type=nombre reponse="8"
L'ordre de grandeur de $7{,}1492 \times 10^{7}$ m s'écrit $10^{k}$ m. Que vaut $k$ ?
:::

## Chiffres significatifs {#S4}

Écrire $6{,}957 \times 10^{8}$ m plutôt que $7 \times 10^{8}$ m, c'est dire qu'on connaît la valeur à quatre chiffres près. Le nombre de chiffres écrits est une information.

:::definition id=def-chiffres-significatifs titre="Chiffres significatifs"
Les chiffres significatifs d'une valeur sont tous ses chiffres, en partant du premier chiffre non nul à gauche. Les zéros placés avant le premier chiffre non nul ne comptent pas ; les zéros placés après lui comptent. En notation scientifique, ce sont les chiffres de la mantisse.

Ainsi $0{,}002\,50$ a trois chiffres significatifs, $2$, $5$ et $0$ : il s'écrit $2{,}50 \times 10^{-3}$.
:::

:::methode titre="Arrondir un produit ou un quotient"
1. Compte les chiffres significatifs de chaque valeur mesurée ou arrondie.
2. Ne compte pas les nombres exacts : une valeur fixée par définition, comme $c = 299\,792\,458$ m/s, un facteur de conversion comme $86\,400$ s par jour, ou un nombre entier comme le $2$ d'un aller-retour.
3. Calcule sans arrondir en cours de route.
4. Arrondis le résultat final au plus petit nombre de chiffres significatifs trouvé à l'étape 1.
:::

:::exemple titre="Une distance mesurée par un aller-retour"
Exemple fictif. Un signal lumineux envoyé vers un réflecteur revient après $2{,}6$ s. On suppose qu'il voyage dans le vide. À quelle distance se trouve le réflecteur ? Donne le résultat avec le bon nombre de chiffres significatifs.

--- solution ---

L'aller-retour fait deux fois la distance : $d = \dfrac{c \times t}{2} = \dfrac{299\,792\,458 \times 2{,}6}{2} \approx 389\,730\,195$ m.

La durée mesurée, $2{,}6$ s, a deux chiffres significatifs ; $c$ et le $2$ de l'aller-retour sont exacts. Le résultat garde donc deux chiffres significatifs : $d \approx 3{,}9 \times 10^{8}$ m. Écrire $389\,730\,195$ m prétendrait connaître la distance au mètre près, alors que la durée n'est connue qu'au dixième de seconde.
:::

:::attention
Le nombre $384\,400$ ne dit pas combien de ses zéros sont significatifs. La notation scientifique lève l'ambiguïté : $3{,}844 \times 10^{5}$ km a quatre chiffres significatifs, $3{,}8440 \times 10^{5}$ km en a cinq. Et arrondir trop tôt fausse le résultat : garde toutes les décimales pendant le calcul, n'arrondis qu'à la fin.
:::

:::point id=P4 type=nombre reponse="3"
Combien de chiffres significatifs compte la valeur $0{,}0250$ ?
:::

## Ce qu'il faut retenir {#S5}

:::resume
- La notation scientifique $a \times 10^n$, avec $1 \leq a < 10$, sépare la précision, portée par la mantisse $a$, de la taille, portée par l'exposant $n$.
- Pour un produit, on multiplie les mantisses et on additionne les exposants ; pour un quotient, on divise les mantisses et on soustrait les exposants. On renormalise ensuite en décalant la virgule d'un rang au plus.
- L'ordre de grandeur de $a \times 10^n$ est $10^n$ si $a < \sqrt{10} \approx 3{,}16$, et $10^{n + 1}$ sinon : c'est la puissance de dix la plus proche en rapport.
- Les chiffres significatifs commencent au premier chiffre non nul. Un produit ou un quotient garde le plus petit nombre de chiffres significatifs des valeurs mesurées ; les valeurs exactes ne comptent pas.
- Repères : $1$ ua $\approx 1{,}496 \times 10^{11}$ m, $1$ al $\approx 9{,}461 \times 10^{15}$ m, et la lumière met environ $499$ s pour parcourir $1$ ua.
:::

:::references
- [uai-2012-b2] couvre : la définition de l'unité astronomique, $149\,597\,870\,700$ m exactement ; version française.
- [uai-mesurer-univers] couvre : l'année julienne de $365{,}25$ jours et la définition de l'année-lumière ; en anglais.
- [uai-2015-b3] couvre : les rayons nominaux du Soleil, de la Terre et de Jupiter utilisés comme exemples ; en anglais.
- [bipm-constantes-si] couvre : la valeur exacte de la vitesse de la lumière dans le vide ; en anglais.
- [nasa-fiche-lune] couvre : le demi-grand axe de l'orbite de la Lune ; en anglais.
- [mit-8-282j] couvre : un cours d'introduction à l'astronomie qui manie ces échelles et ces unités ; en anglais, à lire après ce chapitre.
:::
