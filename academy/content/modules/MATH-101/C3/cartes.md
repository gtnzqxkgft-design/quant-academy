## Expressions littérales {#S1}

:::mission ref=K01 kp=MATH-101.C3:identites retour=S6 figure=anneau titre="L'aire d'un anneau, de tête"
Avant de commencer, un calcul de tête si tu peux, sinon une estimation. Indique aussi ta confiance. On ne corrige pas tout de suite : tu retrouveras cette question à la fin du chapitre, avec l'outil qui la rend facile.
--- apres ---
$R^2 - r^2 = (R - r)(R + r) = 10 \times 200 = 2\,000$. L'anneau mesure donc $2\,000\pi$ millions de km², environ $6\,283$ millions de km². Son aire est le produit de $\pi$, de son épaisseur et de la somme des rayons : c'est une factorisation.
:::

:::predire ref=K02/1 kp=MATH-101.C3:valeur-reduire confiance=oui titre="Moins x au carré"
Une lettre peut valoir n'importe quel nombre, même négatif. Avant toute règle, fais ta prédiction.
--- apres ---
$-x^2 = -(-3)^2 = -9$. La puissance passe avant le signe moins placé devant : on élève $-3$ au carré, ce qui donne $9$, puis on prend l'opposé. Pour élever $-x$ tout entier au carré, on écrit $(-x)^2$.
:::

:::carte kp=MATH-101.C3:valeur-reduire lire=def-expression ref=K03 titre="Remplacer, entre parenthèses"
Une expression littérale combine des nombres et des lettres, comme $A = 2x^2 - 3x + 1$. Pour calculer sa valeur, remplace chaque $x$ par le nombre, placé entre parenthèses, puis respecte les priorités. Pour $x = -2$ : $2 \times (-2)^2 - 3 \times (-2) + 1 = 8 + 6 + 1 = 15$.
:::

:::piege ref=K04 kp=MATH-101.C3:valeur-reduire confiance=oui titre="Un carré après un signe moins"
--- apres ---
Deux signes moins, deux rôles. Celui de la soustraction reste devant ; celui de $-3$ disparaît dans le carré, car $(-3) \times (-3) = 9$. Les parenthèses autour de $-3$ évitent de les confondre.
:::

:::carte ref=P1 kp=MATH-101.C3:valeur-reduire titre="Point de contrôle"
Même geste, sans aide : remplace $x$ par $(-2)$, entre parenthèses, et calcule le carré en premier.
:::

:::python kp=MATH-101.C3:valeur-reduire
```python
x = -3
print(-x ** 2)
print((-x) ** 2)
print(2 * x ** 2 - 3 * x + 1)
```
```sortie
-9
9
28
```
--- apres ---
Python suit les mêmes priorités : `-x ** 2` vaut `-9`, car la puissance passe avant le signe moins. La variable `x` contient $-3$ tout entier : `x ** 2` vaut $9$, comme $(-3)^2$.
:::

:::carte kp=MATH-101.C3:somme-produit lire=def-somme-produit ref=K05 titre="La dernière opération décide"
Pour lire une expression, cherche la dernière opération à effectuer. Une addition ou une soustraction : c'est une somme, faite de termes. Une multiplication : c'est un produit, fait de facteurs. $(x + 1)(x - 4) + 3$ est une somme : on multiplie d'abord, on ajoute $3$ en dernier.
:::

:::classer ref=K06 kp=MATH-101.C3:somme-produit titre="Quatre expressions à trier"
Imagine le calcul avec une valeur de $x$ : quelle opération fais-tu en dernier ?
:::

:::carte kp=MATH-101.C3:factoriser lire=def-regles-calcul ref=K07 titre="Les règles de départ"
Commutativité, associativité, distributivité $a(b + c) = ab + ac$, éléments neutres, opposé : ces règles de départ sont admises, et toutes les autres s'en déduisent, règle des signes comprise. Lue de droite à gauche, la distributivité accélère le calcul : $7 \times 98 + 7 \times 2 = 7 \times 100$.
:::

:::carte kp=MATH-101.C3:valeur-reduire lire=def-reduire ref=K08 titre="Termes semblables"
Deux termes sont semblables quand ils ont les mêmes lettres avec les mêmes exposants : $5x^2$ et $-2x^2$, oui ; $5x^2$ et $5x$, non. Réduire, c'est regrouper les termes semblables grâce à la distributivité : $5x^2 - 2x^2 = (5 - 2)x^2 = 3x^2$.
:::

:::piege ref=K09 kp=MATH-101.C3:valeur-reduire confiance=oui titre="Plus ou fois ?"
--- apres ---
$3x \times 2x = 6x^2$, mais $3x + 2x = 5x$. Dans un produit, on multiplie les coefficients et on compte les facteurs $x$. Et $2x + 3$ ne se réduit pas : pour $x = 0$, il vaut $3$, alors que $5x$ vaut $0$.
:::

:::exemple kp=MATH-101.C3:valeur-reduire ref=K10 pourquoi_apres=2 titre="Réduire, puis calculer, résolu"
Réduis $B = 4x^2 - 3x + 7 - x^2 + 5x - 9$, puis calcule $B$ pour $x = -3$.
--- etape but="Regrouper les carrés" ---
$4x^2 - x^2 = (4 - 1)x^2 = 3x^2$.
--- etape but="Regrouper les termes en x" ---
$-3x + 5x = (-3 + 5)x = 2x$.
--- etape but="Regrouper les nombres seuls" ---
$7 - 9 = -2$. Donc $B = 3x^2 + 2x - 2$.
--- etape but="Calculer la valeur" ---
Pour $x = -3$ : $3 \times 9 - 6 - 2 = 19$. L'expression de départ donne aussi $19$ : réduire ne change pas la valeur.
:::

:::estompe ref=K11/1 kp=MATH-101.C3:valeur-reduire montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode, pour $x = -2$. Les carrés sont regroupés ; termine.
--- etape but="Regrouper les carrés" ---
$5x^2 - 2x^2 = (5 - 2)x^2 = 3x^2$.
--- etape but="Regrouper le reste" ---
$-4x + 7x = 3x$ et $6 - 8 = -2$. Donc $E = 3x^2 + 3x - 2$.
--- etape but="Calculer la valeur" ---
Pour $x = -2$ : $3 \times 4 + 3 \times (-2) - 2 = 12 - 6 - 2 = 4$.
:::

:::carte ref=K12 kp=MATH-101.C3:valeur-reduire titre="À toi, sans aide"
Sans aide : regroupe les carrés, les termes en $x$, les nombres seuls ; puis remplace $x$, entre parenthèses.
:::

:::carte ref=P2 kp=MATH-101.C3:valeur-reduire titre="Point de contrôle"
Réduis sur ton brouillon, puis lis le coefficient de $x$, avec son signe.
:::

:::memo ref=K13 kp=MATH-101.C3:somme-produit titre="À retenir : somme ou produit"
:::

:::recap refs=K03,K08,K12 titre="Sans regarder"
:::

## Développer : la distributivité {#S2}

:::predire ref=K14/1 kp=MATH-101.C3:developper confiance=oui titre="Un signe moins devant une parenthèse"
Un calcul sans lettre, pour voir ce que fait un signe moins devant une parenthèse. Prédis le résultat.
--- apres ---
Une image : tu as $20$ €, tu fais un achat de $8$ €, puis le vendeur t'en rembourse $3$. Il te reste $20 - 8 + 3 = 15$ €. Écrire $20 - 8 - 3 = 9$, ce serait payer le remboursement.
:::

:::carte kp=MATH-101.C3:developper lire=prop-signes ref=K15 titre="La règle des signes"
$(-a) \times b = -(ab)$ et $(-a) \times (-b) = ab$. Ce n'est pas une convention : cela se démontre à partir des règles de départ. Conséquence : un signe moins devant une parenthèse change le signe de tous ses termes, $a - (b - c) = a - b + c$.
:::

:::exemple kp=MATH-101.C3:developper ref=K16 pourquoi_apres=2 titre="Pourquoi moins par moins donne plus"
On montre que $(-1) \times a = -a$, puis on en déduit la règle.
--- etape but="Ce qu'il faut montrer" ---
L'opposé de $a$ est l'unique nombre qui, ajouté à $a$, donne $0$. Il suffit donc de vérifier que $a + (-1) \times a = 0$.
--- etape but="Mettre a en facteur" ---
$a + (-1) \times a = 1 \times a + (-1) \times a = \big(1 + (-1)\big) \times a$.
--- etape but="Conclure" ---
$\big(1 + (-1)\big) \times a = 0 \times a = 0$, car $0 \times a = 0$ se démontre aussi par distributivité. Donc $(-1) \times a = -a$. Avec $a = -1$ : $(-1) \times (-1) = 1$, d'où $(-a)(-b) = ab$.
:::

:::piege ref=K17 kp=MATH-101.C3:developper confiance=oui titre="Le moins porte sur tout"
--- apres ---
Contrôle avec $x = 1$ : $7 - (3 - 2) = 6$, et $-3 + 9 = 6$. L'erreur classique, ne changer que le premier signe, donnerait $-3x + 5$, soit $2$ : la valeur la démasque.
:::

:::carte kp=MATH-101.C3:developper lire=prop-double-distributivite ref=K18 titre="Chaque terme par chaque terme"
Pour développer $(a + b)(c + d)$, chaque terme du premier facteur multiplie chaque terme du second : $2 \times 2 = 4$ produits. $(a + b)(c + d) = ac + ad + bc + bd$. Avec des signes moins, chaque terme garde son signe.
:::

:::pont ref=K19 kp=MATH-101.C3:developper domaine=info titre="Trois multiplications au lieu de quatre"
Pour multiplier deux très grands nombres, un ordinateur les coupe en morceaux, et chaque multiplication de morceaux coûte cher. La double distributivité donne $(a + b)(c + d) - ac - bd = ad + bc$. Vérifie-le sur des nombres.
--- apres ---
Tu obtiens $ad + bc$ sans avoir calculé $ad$ ni $bc$ : avec $ac$, $bd$ et $(a + b)(c + d)$, trois multiplications suffisent au lieu de quatre. C'est l'astuce de Karatsuba ; Python l'utilise pour multiplier les très grands entiers.
:::

:::exemple kp=MATH-101.C3:developper ref=K20 pourquoi_apres=2 titre="Développer une différence de produits, résolu"
Développe et réduis $C = (2x - 3)(x + 4) - (x - 5)(3x + 1)$.
--- etape but="Le premier produit" ---
$2x^2 + 8x - 3x - 12 = 2x^2 + 5x - 12$.
--- etape but="Le second produit" ---
$3x^2 + x - 15x - 5 = 3x^2 - 14x - 5$, gardé entre parenthèses.
--- etape but="Changer tous les signes" ---
$C = 2x^2 + 5x - 12 - 3x^2 + 14x + 5$.
--- etape but="Réduire et contrôler" ---
$C = -x^2 + 19x - 7$. Avec $x = 1$ : $(-1) \times 5 - (-4) \times 4 = 11$, et $-1 + 19 - 7 = 11$.
:::

:::estompe ref=K21/1 kp=MATH-101.C3:developper montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode sur $A = (3x + 2)(x - 3) - (x + 3)(x - 5)$. Le premier produit est développé ; termine.
--- etape but="Le premier produit" ---
$3x^2 - 9x + 2x - 6 = 3x^2 - 7x - 6$.
--- etape but="Le second produit" ---
$x^2 - 5x + 3x - 15 = x^2 - 2x - 15$.
--- etape but="Changer tous les signes, réduire" ---
$A = 3x^2 - 7x - 6 - x^2 + 2x + 15 = 2x^2 - 5x + 9$.
:::

:::carte ref=K22 kp=MATH-101.C3:developper titre="À toi, sans aide"
Sans aide : développe chaque produit, garde le second entre parenthèses, change le signe de tous ses termes, puis réduis.
:::

:::carte ref=K23 kp=MATH-101.C3:developper titre="Contrôler avec une valeur"
Pour contrôler un développement, remplace la lettre par une valeur simple, $x = 1$ ou $x = 0$, dans l'expression de départ et dans le résultat. Deux valeurs différentes prouvent une erreur. Deux valeurs égales ne prouvent rien : c'est un filet de sécurité, pas une démonstration.
:::

:::carte ref=P3 kp=MATH-101.C3:developper titre="Point de contrôle"
Quatre produits, puis on réduit. Contrôle ton résultat avec $x = 1$ avant de valider.
:::

:::memo ref=K24 kp=MATH-101.C3:developper titre="À retenir : le moins devant une parenthèse"
:::

:::recap refs=K17,K18,K22 titre="Sans regarder"
:::

## Les identités remarquables {#S3}

:::predire ref=K25/1 kp=MATH-101.C3:identites confiance=oui titre="Le carré d'une somme"
Beaucoup pensent que $(a + b)^2 = a^2 + b^2$. Teste-le sur des nombres et prédis l'écart.
--- apres ---
L'écart $2ab$ ne disparaît que si $a = 0$ ou $b = 0$. Avec deux nombres non nuls, $(a + b)^2$ et $a^2 + b^2$ sont donc toujours différents. La carte suivante montre sur un dessin où se cache $2ab$.
:::

:::carte kp=MATH-101.C3:identites figure=carre-somme ref=K26 titre="Le carré découpé"
Un carré de côté $a + b$ se découpe en un carré d'aire $a^2$, un carré d'aire $b^2$ et deux rectangles d'aire $ab$. Son aire vaut donc $a^2 + 2ab + b^2$, et non $a^2 + b^2$ : il manque les deux rectangles.
:::

:::carte kp=MATH-101.C3:identites lire=prop-identites ref=K27 titre="Les trois identités"
Pour tous réels $a$ et $b$ : $(a + b)^2 = a^2 + 2ab + b^2$ ; $(a - b)^2 = a^2 - 2ab + b^2$ ; $(a + b)(a - b) = a^2 - b^2$. Le terme $2ab$ est le double produit. De gauche à droite, elles développent ; de droite à gauche, elles factorisent.
:::

:::exemple kp=MATH-101.C3:identites ref=K28 pourquoi_apres=1 titre="Pourquoi a² − b², démontré"
On démontre la troisième identité, puis on en tire les deux autres.
--- etape but="Double distributivité" ---
$(a + b)(a - b) = a \times a - a \times b + b \times a - b \times b = a^2 - ab + ba - b^2$.
--- etape but="Conclure" ---
$-ab + ba = 0$, il reste $(a + b)(a - b) = a^2 - b^2$.
--- etape but="Les deux autres" ---
$(a + b)^2 = a^2 + ab + ba + b^2 = a^2 + 2ab + b^2$. En remplaçant $b$ par $-b$ : $(a - b)^2 = a^2 - 2ab + b^2$, car $(-b)^2 = b^2$.
:::

:::piege ref=K29 kp=MATH-101.C3:identites confiance=oui titre="Le carré d'une différence"
--- apres ---
Contrôle avec $x = 1$ : $(1 - 6)^2 = 25$, et $1 - 12 + 36 = 25$. L'écriture $x^2 - 36$, sans le double produit, donnerait $-35$ : un carré ne peut pas être strictement négatif.
:::

:::piege ref=K30 kp=MATH-101.C3:identites confiance=oui titre="Le carré porte sur le coefficient"
--- apres ---
$(4x - 3)(4x + 3) = (4x)^2 - 3^2 = 16x^2 - 9$. Le carré porte sur $4x$ tout entier : $(4x)^2 = 16x^2$, et non $4x^2$.
:::

:::python kp=MATH-101.C3:identites
```python
from fractions import Fraction

u = Fraction(1, 2)
v = Fraction(-2, 3)
cas = [(3, 5), (-7, 4), (u, v)]
for a, b in cas:
    g = (a + b)**2
    d = a**2 + 2*a*b + b**2
    print(g, d, a**2 + b**2)
```
```sortie
64 64 34
9 9 65
1/36 1/36 25/36
```
--- apres ---
Les colonnes `g` et `d`, les deux membres de l'identité, coïncident à chaque ligne, fractions et négatifs compris. La troisième, $a^2 + b^2$, diffère dès la première ligne : un seul contre-exemple suffit à prouver qu'une égalité est fausse. Des valeurs qui coïncident, elles, ne démontrent pas l'identité : il faut la démonstration.
:::

:::exemple kp=MATH-101.C3:calcul-mental ref=K31 pourquoi_apres=1 titre="Calculer de tête, résolu"
Calcule $99^2$, puis $52 \times 48$, sans calculatrice.
--- etape but="Choisir l'écriture" ---
$99 = 100 - 1$, donc $99^2 = (100 - 1)^2$.
--- etape but="Développer" ---
$100^2 - 2 \times 100 \times 1 + 1^2 = 10\,000 - 200 + 1 = 9\,801$.
--- etape but="Un produit" ---
$52 \times 48 = (50 + 2)(50 - 2) = 50^2 - 2^2 = 2\,500 - 4 = 2\,496$.
:::

:::estompe ref=K32/1 kp=MATH-101.C3:calcul-mental montrer=1 titre="À toi, avec de l'aide"
Même méthode pour $98^2$. L'écriture est choisie ; termine.
--- etape but="Choisir l'écriture" ---
$98 = 100 - 2$, donc $98^2 = (100 - 2)^2$, avec $a = 100$ et $b = 2$.
--- etape but="Le double produit" ---
$2ab = 2 \times 100 \times 2 = 400$.
--- etape but="Conclure" ---
$98^2 = 10\,000 - 400 + 4 = 9\,604$.
:::

:::carte ref=K33 kp=MATH-101.C3:calcul-mental titre="À toi, sans aide"
Sans aide : écris les deux nombres comme une somme et une différence autour d'un nombre rond.
:::

:::carte ref=P4 kp=MATH-101.C3:identites titre="Point de contrôle"
Repère $a$ et $b$ : ici, $a = 2x$ tout entier.
:::

:::carte ref=P5 kp=MATH-101.C3:calcul-mental titre="Point de contrôle"
Autour de quel nombre rond $101$ et $99$ sont-ils placés ?
:::

:::pont ref=K34/1 kp=MATH-101.C3:identites domaine=ia titre="L'erreur quadratique"
En apprentissage automatique, on mesure souvent l'écart entre une prédiction $p$ et la vraie valeur $y$ par son carré, $(p - y)^2$ : l'erreur quadratique. Un modèle s'entraîne en rendant ces erreurs les plus petites possible.
--- apres ---
Une erreur trois fois plus grande pèse neuf fois plus ; dix fois plus grande, cent fois plus. L'erreur quadratique punit donc surtout les grosses erreurs : le modèle corrige celles-là en premier.
:::

:::memo ref=K35 kp=MATH-101.C3:identites titre="À retenir : le carré d'une différence"
:::

:::recap refs=K27,K29,K33 titre="Sans regarder"
:::

## Factoriser {#S4}

:::predire ref=K36 kp=MATH-101.C3:factoriser confiance=oui titre="À quoi sert un produit ?"
Factoriser, c'est transformer une somme en produit : le geste inverse de développer. Avant d'apprendre comment, prédis à quoi cela sert.
--- apres ---
Les deux formes sont pourtant égales : pour $x = 2$, $x^2 + 5x - 14 = 4 + 10 - 14 = 0$ aussi. Mais seule la forme factorisée montre d'avance pour quels $x$ cela arrive.
:::

:::carte kp=MATH-101.C3:factoriser lire=def-factoriser ref=K37 titre="Le facteur commun"
Premier outil : $ka + kb = k(a + b)$, où $k$ est un nombre, une lettre ou une parenthèse entière. Dans $6x^2 - 15x$, chaque terme contient $3x$ : $6x^2 - 15x = 3x(2x - 5)$. Contrôle : en redéveloppant, on retrouve l'expression de départ.
:::

:::exemple kp=MATH-101.C3:factoriser ref=K38 pourquoi_apres=2 titre="Une parenthèse en facteur, résolu"
Factorise $G = (x + 1)(2x - 3) - (x + 1)(x + 4)$.
--- etape but="Repérer le facteur commun" ---
$(x + 1)$ apparaît dans les deux termes.
--- etape but="Le mettre en facteur" ---
$G = (x + 1)\big[(2x - 3) - (x + 4)\big]$.
--- etape but="Réduire le crochet" ---
$2x - 3 - x - 4 = x - 7$, donc $G = (x + 1)(x - 7)$.
--- etape but="Contrôler" ---
Avec $x = 0$ : $1 \times (-3) - 1 \times 4 = -7$, et $(0 + 1)(0 - 7) = -7$.
:::

:::estompe ref=K39/1 kp=MATH-101.C3:factoriser montrer=1 titre="À toi, avec de l'aide"
Même méthode sur $E = (2x + 1)(3x + 5) - (2x + 1)(x + 2)$. Le facteur commun est repéré ; termine.
--- etape but="Repérer le facteur commun" ---
$(2x + 1)$ apparaît dans les deux termes : $E = (2x + 1)\big[(3x + 5) - (x + 2)\big]$.
--- etape but="Réduire le crochet" ---
$3x + 5 - x - 2 = 2x + 3$.
--- etape but="Conclure" ---
$E = (2x + 1)(2x + 3)$.
:::

:::carte ref=K40 kp=MATH-101.C3:factoriser titre="À toi, sans aide"
Sans aide : mets la parenthèse commune en facteur, garde l'autre entre parenthèses dans le crochet, puis réduis.
:::

:::carte kp=MATH-101.C3:factoriser-identites ref=K41 titre="Deux carrés et un signe moins"
Deuxième outil : les identités lues de droite à gauche. Deux carrés séparés par un signe moins : $a^2 - b^2 = (a - b)(a + b)$. Ainsi $x^2 - 9 = x^2 - 3^2 = (x - 3)(x + 3)$.
:::

:::exemple kp=MATH-101.C3:factoriser-identites ref=K42 pourquoi_apres=1 titre="Reconnaître un carré, résolu"
Factorise $H = 9x^2 - 12x + 4$.
--- etape but="Repérer les carrés" ---
$9x^2 = (3x)^2$ et $4 = 2^2$.
--- etape but="Vérifier le terme du milieu" ---
$2 \times 3x \times 2 = 12x$, et le terme du milieu est $-12x$ : c'est bien $a^2 - 2ab + b^2$.
--- etape but="Conclure" ---
$H = (3x - 2)^2$.
:::

:::piege ref=K43 kp=MATH-101.C3:factoriser-identites confiance=oui titre="Une parenthèse au carré"
--- apres ---
$(2x + 3)^2 - (x - 1)^2 = \big[(2x + 3) - (x - 1)\big]\big[(2x + 3) + (x - 1)\big] = (x + 4)(3x + 2)$. Dans le premier crochet, on soustrait tout le nombre $x - 1$ : $-1$ devient $+1$.
:::

:::carte ref=P6 kp=MATH-101.C3:factoriser-identites titre="Point de contrôle"
Deux carrés et un signe moins : lesquels ?
:::

:::carte ref=P7 kp=MATH-101.C3:factoriser-identites titre="Point de contrôle"
Deux carrés, puis vérifie le terme du milieu.
:::

:::carte kp=MATH-101.C3:factoriser-identites lire=prop-somme-carres ref=K44 titre="Une somme de deux carrés"
$x^2 + 9$ ne se factorise pas en facteurs du premier degré. Raison : un produit $(ax + b)(a'x + b')$, avec $a \neq 0$, s'annule pour $x = -\dfrac{b}{a}$. Or $x^2 + 9 \geq 9$ ne s'annule jamais.
:::

:::pont ref=K45/1 kp=MATH-101.C3:factoriser-identites domaine=physique titre="L'énergie d'une sonde"
L'énergie cinétique d'un objet de masse $m$ et de vitesse $v$ vaut $\dfrac{1}{2}mv^2$. Quand sa vitesse passe de $v_1$ à $v_2$, elle augmente de $\dfrac{1}{2}m\left(v_2^2 - v_1^2\right) = \dfrac{1}{2}m(v_2 - v_1)(v_2 + v_1)$.
--- apres ---
$(11 - 9)(11 + 9) = 2 \times 20 = 40$. Pour un même gain de vitesse, l'énergie gagnée croît avec $v_1 + v_2$ : une même poussée rapporte plus d'énergie quand la sonde va déjà vite. C'est l'idée de l'effet Oberth, exploité en allumant les moteurs au plus près d'une planète.
:::

:::serie ref=K46 kp=MATH-101.C3:factoriser-identites titre="Quel outil ?"
Avant de factoriser, on regarde la forme : c'est elle qui désigne l'outil.
:::

:::memo ref=K47 kp=MATH-101.C3:factoriser titre="À retenir : contrôler"
:::

:::recap refs=K37,K40,K41 titre="Sans regarder"
:::

## Applications financières {#S5}

:::predire ref=K48/1 kp=MATH-101.C3:finance confiance=oui titre="Deux hausses de 10 %"
Exemple fictif. Un prix augmente deux fois de suite du même pourcentage. Prédis la hausse totale.
--- apres ---
$(1 + 0{,}1)^2 = 1 + 0{,}2 + 0{,}01 = 1{,}21$ : la hausse totale est de $21\,\%$. Le terme $0{,}01$, le carré du taux, vient de ce que la seconde hausse porte aussi sur la première.
:::

:::carte kp=MATH-101.C3:finance ref=K49 titre="Le produit croisé"
Deux variations $t_1$ puis $t_2$ multiplient une valeur par $(1 + t_1)(1 + t_2)$. La double distributivité donne la variation globale : $(1 + t_1)(1 + t_2) - 1 = t_1 + t_2 + t_1 t_2$. Le produit croisé $t_1 t_2$ explique pourquoi les taux ne s'additionnent pas.
:::

:::pont ref=K50 kp=MATH-101.C3:finance domaine=finance titre="Un cas réel : le S&P 500"
Le S&P 500 est un indice de prix qui suit 500 grandes entreprises cotées aux États-Unis. Les deux variations de la question sont mesurées d'une clôture à l'autre : du 31 décembre 2021 au 30 décembre 2022, puis jusqu'au 29 décembre 2023.
--- apres ---
La somme des taux, $4{,}79$ points, suggère un gain de presque $5\,\%$. Le produit croisé $t_1 t_2 \approx -4{,}71$ points l'efface presque entièrement : environ $+0{,}08\,\%$ sur les deux ans. Une baisse suivie d'une hausse donne toujours un produit croisé négatif. Ces chiffres décrivent le passé ; ils ne disent rien des variations futures.
:::

:::exemple kp=MATH-101.C3:finance ref=K51 pourquoi_apres=1 titre="Une hausse puis une baisse de 20 %, résolu"
Exemple fictif. Un cours monte de $t$, puis baisse de $t$, avec $0 < t < 1$.
--- etape but="Le coefficient global" ---
$(1 + t)(1 - t) = 1 - t^2$, par la troisième identité.
--- etape but="Le signe" ---
$t^2 > 0$, donc $1 - t^2 < 1$ : le cours finit toujours plus bas. La variation vaut $-t^2$.
--- etape but="Avec 20 %" ---
$-0{,}2^2 = -0{,}04$, soit $-4\,\%$. Vérification : $1{,}2 \times 0{,}8 = 0{,}96$.
:::

:::estompe ref=K52/1 kp=MATH-101.C3:finance montrer=1 titre="À toi, avec de l'aide"
Même méthode avec $30\,\%$. Les coefficients sont écrits ; termine.
--- etape but="Les coefficients" ---
La hausse multiplie par $1{,}3$, la baisse par $0{,}7$.
--- etape but="Le coefficient global" ---
$(1 + 0{,}3)(1 - 0{,}3) = 1 - 0{,}09 = 0{,}91$.
--- etape but="La variation" ---
$0{,}91 - 1 = -0{,}09$, soit $-9\,\%$.
:::

:::carte ref=K53 kp=MATH-101.C3:finance titre="À toi, sans aide"
Sans aide, et dans l'autre ordre : la baisse d'abord, puis la hausse du même taux.
:::

:::carte kp=MATH-101.C3:finance ref=K54 titre="Les intérêts des intérêts"
Placé deux ans à intérêts composés, un capital $C$ devient $C(1 + t)^2 = C + 2Ct + Ct^2$. Le terme $2Ct$ : les intérêts simples, $Ct$ par an. Le terme $Ct^2$ : les intérêts que rapportent, la deuxième année, les intérêts de la première.
:::

:::carte ref=K59 kp=MATH-101.C3:finance titre="À l'envers : retrouver le taux"
Cette fois, tu connais les intérêts des intérêts et tu cherches le taux. Quel terme du développement connais-tu ?
:::

:::python kp=MATH-101.C3:finance
```python
for pct in [1, 5, 10, 20]:
    t = pct / 100
    d = (1 + t)**2 - (1 + 2*t)
    print(pct, round(d, 6))
```
```sortie
1 0.0001
5 0.0025
10 0.01
20 0.04
```
--- apres ---
L'écart entre $(1 + t)^2$ et $1 + 2t$ vaut toujours $t^2$ : négligeable à $1\,\%$, il atteint $4$ points à $20\,\%$. `round(d, 6)` efface les minuscules erreurs d'arrondi des nombres à virgule.
:::

:::carte kp=MATH-101.C3:finance ref=K55 titre="Factoriser un bénéfice"
Un bénéfice s'écrit souvent prix fois quantité, moins coûts variables, moins coûts fixes. Mettre la quantité $q$ en facteur fait apparaître la marge unitaire : ce que rapporte chaque unité vendue, une fois son propre coût payé.
:::

:::memo ref=K56 kp=MATH-101.C3:finance titre="À retenir : les intérêts des intérêts"
:::

:::memo ref=K57 kp=MATH-101.C3:finance titre="À retenir : hausse puis baisse"
:::

:::recap refs=K49,K53,P8 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S6}

:::serie ref=K58 kp=MATH-101.C3:calcul-mental titre="Quel outil ?"
Tout le chapitre en quatre calculs : le bon outil rend chacun facile.
:::

:::recap refs=K12,K22,K29,K43 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs : réduire, développer, une identité, factoriser.
:::
