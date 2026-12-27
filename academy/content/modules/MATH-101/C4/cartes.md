## Équations et transformations équivalentes {#S1}

:::mission ref=K01 kp=MATH-101.C4:mise-en-equation retour=S5 titre="Le point mort d'un lanceur de petits satellites"
Avant de commencer, une estimation si tu ne sais pas encore poser le calcul. Indique aussi ta confiance. On ne corrige pas tout de suite : tu retrouveras cette question à la fin du chapitre, avec une méthode pour la résoudre en trois lignes.
--- apres ---
Avec $q$ satellites : $60\,000\,q = 1\,800\,000 + 45\,000\,q$, donc $15\,000\,q = 1\,800\,000$ et $q = 120$. Chaque satellite rapporte $15\,000$ € de plus que ce qu'il coûte : il faut encaisser cette marge $120$ fois pour couvrir les coûts fixes.
:::

:::predire ref=K02/1 kp=MATH-101.C4:solution-equivalence confiance=oui titre="Le nombre caché"
Une devinette pour commencer. Prédis le nombre, de tête.
--- apres ---
$3x + 8 = 29$. Tu as défait les opérations dans l'ordre inverse : retirer $8$ donne $3x = 21$, diviser par $3$ donne $x = 7$. Résoudre une équation, c'est exactement cela, avec des règles qui justifient chaque geste.
:::

:::carte kp=MATH-101.C4:solution-equivalence lire=def-equation ref=K03 titre="Remplacer, puis comparer"
Une équation est une égalité entre deux membres qui dépendent de $x$. Un nombre est solution si, une fois mis à la place de $x$, il rend les deux membres égaux. Pour $3x - 5 = x + 1$ et $x = 3$ : $4$ à gauche, $4$ à droite, donc $3$ est solution. Résoudre, c'est trouver toutes les solutions.
:::

:::classer ref=K04 kp=MATH-101.C4:solution-equivalence titre="Solution ou pas ?"
Calcule chaque membre séparément, puis compare.
:::

:::carte kp=MATH-101.C4:solution-equivalence ref=K05 titre="Écrire l'ensemble des solutions"
On réunit les solutions dans l'ensemble $S$, entre accolades, dans l'ordre croissant : $S = \{-5 ; 2\}$. Aucune solution : $S = \varnothing$, que tu tapes `vide`. Tous les réels : $S = \mathbb{R}$, que tu tapes `R`. Un décimal seul se tape avec un point, `{1.5}` ; une fraction avec une barre, `{2/3}`.
:::

:::carte kp=MATH-101.C4:solution-equivalence lire=prop-transformations ref=K06 titre="Deux gestes qui ne changent rien"
Deux équations sont équivalentes si elles ont les mêmes solutions. Deux gestes le garantissent : ajouter ou retirer une même quantité aux deux membres ; multiplier ou diviser les deux membres par un même réel non nul. Chaque geste se défait par un geste du même type : il ne perd ni ne crée de solution.
:::

:::piege ref=K07 kp=MATH-101.C4:solution-equivalence confiance=oui titre="Multiplier par zéro"
--- apres ---
Même danger, plus discret, quand on divise par une expression qui contient $x$ : elle peut valoir $0$, et l'on perd des solutions sans le voir. La section « Équations produit » y revient.
:::

:::python kp=MATH-101.C4:solution-equivalence
```python
for x in range(-3, 6):
    gauche = x**2 + 6
    droite = 5 * x
    if gauche == droite:
        print(x, "convient")
```
```sortie
2 convient
3 convient
```
--- apres ---
Le programme fait ce que tu fais à la main : il remplace $x$ par chaque entier de $-3$ à $5$, calcule les deux membres et compare. Il trouve deux solutions, mais il ne prouve pas qu'il n'y en a pas d'autres, entre ces entiers ou hors de cette plage : seule une résolution le prouve.
:::

:::carte ref=P1 kp=MATH-101.C4:solution-equivalence titre="Point de contrôle"
Remplace $x$ par $2$ : l'équation devient une égalité entre nombres, où seul $c$ est inconnu.
:::

:::memo ref=K08 kp=MATH-101.C4:solution-equivalence titre="À retenir : les deux règles"
:::

:::recap refs=K02,K03,K05 titre="Sans regarder"
:::

## Équations du premier degré {#S2}

:::predire ref=K09/1 kp=MATH-101.C4:premier-degre confiance=oui titre="Un signe moins devant une parenthèse"
Prédis la solution avant de calculer en détail. Attention au signe moins.
--- apres ---
$6x - (2x - 6) = 6x - 2x + 6 = 4x + 6$. L'équation devient $4x + 6 = 26$, donc $4x = 20$ et $x = 5$. Écrire $4x - 6$, c'est n'avoir changé que le premier signe : on trouverait $8$.
:::

:::carte kp=MATH-101.C4:premier-degre lire=def-premier-degre ref=K10 titre="La forme ax + b = 0"
Une équation est du premier degré si, après développement, réduction et regroupement à gauche, elle s'écrit $ax + b = 0$ avec $a \neq 0$. Cela ne se voit pas toujours au départ : dans $x(x + 1) = x^2 + 5$, les $x^2$ s'éliminent et il reste $x - 5 = 0$.
:::

:::carte kp=MATH-101.C4:premier-degre lire=prop-premier-degre ref=K11 titre="Une seule solution"
Si $a \neq 0$, l'équation $ax + b = 0$ a une solution et une seule, $x = -\dfrac{b}{a}$. Deux gestes suffisent : retirer $b$ aux deux membres, $ax = -b$, puis diviser par $a$, qui n'est pas nul. Chaque geste est une équivalence : le nombre trouvé convient, et aucun autre.
:::

:::pont ref=K12/1 kp=MATH-101.C4:premier-degre domaine=ia titre="La frontière d'un neurone"
En apprentissage automatique, le neurone le plus simple reçoit un nombre $x$, calcule $wx + b$ avec deux nombres $w$ et $b$ réglés pendant l'entraînement, puis répond « oui » si le résultat est positif, « non » sinon.
--- apres ---
$0{,}8x - 12 = 0$ donne $x = 15$ : en dessous, le neurone répond « non », au-dessus, « oui ». Trouver la frontière d'un neurone, c'est résoudre une équation du premier degré. Les réseaux de neurones assemblent des milliers de ces calculs.
:::

:::exemple kp=MATH-101.C4:premier-degre ref=K13 pourquoi_apres=1 titre="Des parenthèses, résolu"
Résous $3(2x - 5) - (x - 4) = 2x + 7$.
--- etape but="Développer à gauche" ---
$3(2x - 5) = 6x - 15$ et $-(x - 4) = -x + 4$. Le membre de gauche vaut $6x - 15 - x + 4 = 5x - 11$.
--- etape but="Regrouper" ---
$5x - 11 = 2x + 7$. On soustrait $2x$ et on ajoute $11$ aux deux membres : $3x = 18$.
--- etape but="Diviser" ---
On divise par $3$, qui n'est pas nul : $x = 6$.
--- etape but="Vérifier" ---
À gauche, $3 \times 7 - 2 = 19$ ; à droite, $12 + 7 = 19$. Donc $S = \{6\}$.
:::

:::estompe ref=K14/1 kp=MATH-101.C4:premier-degre montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode sur $2(3x - 4) - (x - 6) = x + 10$. Le membre de gauche est développé ; termine.
--- etape but="Développer à gauche" ---
$6x - 8 - x + 6 = 5x - 2$.
--- etape but="Regrouper" ---
$5x - 2 = x + 10$. On soustrait $x$ et on ajoute $2$ aux deux membres : $4x = 12$.
--- etape but="Diviser" ---
$x = 3$.
:::

:::carte ref=K15 kp=MATH-101.C4:premier-degre titre="À toi, sans aide"
Sans aide : développe, en changeant le signe des deux termes de la parenthèse précédée d'un moins, regroupe, puis divise.
:::

:::piege ref=K16 kp=MATH-101.C4:premier-degre confiance=oui titre="Diviser par un nombre négatif"
--- apres ---
Quand le coefficient de $x$ est négatif, on divise par ce coefficient, signe compris. Ajouter le nombre, ou diviser en oubliant le signe, donne un résultat faux. Une vérification dans l'équation de départ attrape l'erreur à coup sûr.
:::

:::carte ref=P2 kp=MATH-101.C4:premier-degre titre="Point de contrôle"
Développe à gauche, regroupe les $x$ d'un côté : le coefficient ne tombe pas juste, la solution est une fraction.
:::

:::carte kp=MATH-101.C4:fractions ref=K17 titre="Chasser les dénominateurs"
Avec des fractions, multiplie les deux membres par un multiple commun des dénominateurs, non nul. Chaque terme de chaque membre est multiplié, celui de droite aussi. Pour $\dfrac{x}{4} - \dfrac{x}{6} = 1$, on multiplie par $12$ : $3x - 2x = 12$, donc $x = 12$.
:::

:::exemple kp=MATH-101.C4:fractions ref=K18 pourquoi_apres=1 titre="Deux fractions, résolu"
Résous $\dfrac{x + 2}{4} - \dfrac{x - 1}{6} = 1$.
--- etape but="Multiplier par 12" ---
$12$ est le plus petit multiple commun de $4$ et $6$ : $3(x + 2) - 2(x - 1) = 12$.
--- etape but="Développer" ---
Le signe moins porte sur tout le numérateur : $3x + 6 - 2x + 2 = 12$, soit $x + 8 = 12$.
--- etape but="Conclure et vérifier" ---
$x = 4$. Vérification : $\dfrac{6}{4} - \dfrac{3}{6} = 1{,}5 - 0{,}5 = 1$.
:::

:::estompe ref=K19/1 kp=MATH-101.C4:fractions montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode sur $\dfrac{x + 1}{3} - \dfrac{x - 2}{4} = 1$. La multiplication est faite ; termine.
--- etape but="Multiplier par 12" ---
$4(x + 1) - 3(x - 2) = 12$.
--- etape but="Développer" ---
$4x + 4 - 3x + 6 = 12$, soit $x + 10 = 12$.
--- etape but="Conclure" ---
$x = 2$.
:::

:::carte ref=K20 kp=MATH-101.C4:fractions titre="À toi, sans aide"
Sans aide : multiplie les trois termes par le même nombre, développe avec soin, puis isole $x$.
:::

:::python kp=MATH-101.C4:fractions
```python
from fractions import Fraction

def resoudre(a, b):
    return Fraction(-b, a)

x = resoudre(6, -4)
print(x, 6 * x - 4)
print(resoudre(3, 1))
print(-1 / 3)
```
```sortie
2/3 0
-1/3
-0.3333333333333333
```
--- apres ---
`resoudre(a, b)` applique la formule $x = -\dfrac{b}{a}$ avec des fractions exactes : remplacer $x$ par $\dfrac{2}{3}$ dans $6x - 4$ donne exactement $0$. La division ordinaire `-1 / 3`, elle, s'arrête après seize chiffres : c'est une valeur arrondie.
:::

:::carte kp=MATH-101.C4:cas-particuliers ref=K21 titre="Quand les x disparaissent"
Parfois, les termes en $x$ s'éliminent. Il reste une égalité entre nombres. Fausse, comme $6 = 1$ : aucun réel ne convient, $S = \varnothing$. Vraie, comme $6 = 6$ : tous les réels conviennent, $S = \mathbb{R}$. Ainsi $2(x + 3) = 2x + 1$ donne $6 = 1$, et n'a aucune solution.
:::

:::classer ref=K22 kp=MATH-101.C4:cas-particuliers titre="Une, aucune ou toutes ?"
Regroupe les termes en $x$ de tête, puis regarde ce qui reste.
:::

:::carte ref=P3 kp=MATH-101.C4:cas-particuliers titre="Point de contrôle"
Développe, puis regroupe : que reste-t-il des termes en $x$ ?
:::

:::memo ref=K23 kp=MATH-101.C4:cas-particuliers titre="À retenir : une égalité sans x"
:::

:::recap refs=K11,K15,K20 titre="Sans regarder"
:::

## Équations produit {#S3}

:::predire ref=K24/1 kp=MATH-101.C4:produit-nul confiance=oui titre="Trois facteurs, un produit nul"
Au chapitre précédent, tu as vu qu'un produit est nul quand l'un de ses facteurs l'est. Prédis toutes les solutions, sans rien développer.
--- apres ---
Développer donnerait $x^3 - 3x^2 - 4x = 0$ : les trois solutions seraient les mêmes, mais plus rien ne se lirait de tête. Devant un produit nul, on garde la forme produit.
:::

:::carte kp=MATH-101.C4:produit-nul lire=prop-produit-nul ref=K25 titre="La règle du produit nul"
Pour tous réels $A$ et $B$ : $A \times B = 0$ si et seulement si $A = 0$ ou $B = 0$. Le « ou » est inclusif : les deux peuvent être nuls. La règle ne vaut que pour $0$ : un produit vaut $2$ d'une infinité de façons, mais il ne vaut $0$ que si l'un des facteurs est nul.
:::

:::exemple kp=MATH-101.C4:produit-nul ref=K26 pourquoi_apres=2 titre="Pourquoi la règle est vraie"
On montre les deux sens de l'équivalence.
--- etape but="Si un facteur est nul" ---
$0 \times B = (0 + 0) \times B = 0 \times B + 0 \times B$. On retire $0 \times B$ aux deux membres : $0 \times B = 0$. Un produit dont un facteur est nul est donc nul.
--- etape but="Si le produit est nul" ---
Supposons $A \times B = 0$ et $A \neq 0$. On multiplie par $\dfrac{1}{A}$ : $\dfrac{1}{A} \times A \times B = \dfrac{1}{A} \times 0$, soit $B = 0$.
--- etape but="Conclure" ---
Si $A \times B = 0$, ou bien $A = 0$, ou bien $A \neq 0$ et alors $B = 0$ : l'un au moins des facteurs est nul.
:::

:::exemple kp=MATH-101.C4:produit-nul ref=K27 pourquoi_apres=2 titre="Lire les solutions, résolu"
Résous $(2x + 5)(x - 3) = 0$.
--- etape but="Appliquer la règle" ---
$(2x + 5)(x - 3) = 0 \iff 2x + 5 = 0$ ou $x - 3 = 0$.
--- etape but="Premier facteur" ---
$2x + 5 = 0 \iff 2x = -5 \iff x = -\dfrac{5}{2}$.
--- etape but="Second facteur" ---
$x - 3 = 0 \iff x = 3$.
--- etape but="Écrire S" ---
Dans l'ordre croissant : $S = \left\{-\dfrac{5}{2} ; 3\right\}$.
:::

:::estompe ref=K28/1 kp=MATH-101.C4:produit-nul montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode sur $(3x + 1)(2x - 5) = 0$. Le premier facteur est traité ; termine.
--- etape but="Premier facteur" ---
$3x + 1 = 0 \iff x = -\dfrac{1}{3}$.
--- etape but="Second facteur" ---
$2x - 5 = 0 \iff x = \dfrac{5}{2}$.
--- etape but="Écrire S" ---
$S = \left\{-\dfrac{1}{3} ; \dfrac{5}{2}\right\}$.
:::

:::carte ref=K29 kp=MATH-101.C4:produit-nul titre="À toi, sans aide"
Sans aide : résous l'équation donnée par chaque facteur, puis range les deux solutions dans l'ordre croissant.
:::

:::carte ref=K55 kp=MATH-101.C4:produit-nul titre="À l'envers : une solution est connue"
Cette fois, tu connais une solution et tu cherches un nombre de l'équation. Quel facteur doit s'annuler ?
:::

:::carte kp=MATH-101.C4:se-ramener-produit ref=K30 titre="Se ramener à un produit nul"
Quand $x^2$ apparaît, on ne peut plus isoler $x$. Méthode : ramène tout dans un membre pour obtenir « expression $= 0$ », factorise (facteur commun, ou $a^2 - b^2 = (a - b)(a + b)$), puis applique la règle du produit nul à chaque facteur.
:::

:::piege ref=K31 kp=MATH-101.C4:se-ramener-produit confiance=oui titre="Diviser par x"
--- apres ---
Diviser par $x$ suppose $x \neq 0$, ce que l'on ne sait pas : c'est justement la solution perdue. Retirer le membre de droite aux deux membres, puis factoriser par $x$, garde toutes les solutions.
:::

:::piege ref=K32 kp=MATH-101.C4:se-ramener-produit confiance=oui titre="Un produit égal à un nombre"
--- apres ---
La règle du produit nul ne vaut que pour $0$. Ici, il faut d'abord tout ramener à gauche et développer : le nombre s'élimine, et il reste un produit nul, ici $x(x - 7) = 0$.
:::

:::carte ref=K56 kp=MATH-101.C4:se-ramener-produit titre="Le même danger, avec une parenthèse"
Une parenthèse apparaît dans les deux membres. Que se passe-t-il si elle vaut $0$ ?
:::

:::carte kp=MATH-101.C4:se-ramener-produit lire=prop-carre-expression ref=K33 titre="Un carré égal à un nombre positif"
Pour $k > 0$ : $A^2 = k$ équivaut à $A = \sqrt{k}$ ou $A = -\sqrt{k}$. On l'obtient en écrivant $A^2 - \left(\sqrt{k}\right)^2 = 0$, puis en factorisant. Pour $(x + 1)^2 = 9$ : $x + 1 = 3$ ou $x + 1 = -3$, donc $S = \{-4 ; 2\}$. Oublier le cas négatif fait perdre une solution.
:::

:::exemple kp=MATH-101.C4:se-ramener-produit ref=K34 pourquoi_apres=1 titre="Une différence de carrés, résolu"
Résous $(2x + 1)^2 - 49 = 0$.
--- etape but="Écrire 49 comme un carré" ---
$49 = 7^2$, donc l'équation s'écrit $(2x + 1)^2 - 7^2 = 0$.
--- etape but="Factoriser" ---
C'est $a^2 - b^2$ avec $a = 2x + 1$ et $b = 7$ : $(2x + 1 - 7)(2x + 1 + 7) = 0$, soit $(2x - 6)(2x + 8) = 0$.
--- etape but="Produit nul" ---
$2x - 6 = 0$ ou $2x + 8 = 0$, donc $x = 3$ ou $x = -4$, et $S = \{-4 ; 3\}$.
:::

:::estompe ref=K35/1 kp=MATH-101.C4:se-ramener-produit montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même idée sur $(3x + 2)^2 = 25$, en posant $A = 3x + 2$. Les deux cas sont écrits ; termine.
--- etape but="Les deux cas" ---
$A^2 = 25 \iff A = 5$ ou $A = -5$.
--- etape but="Premier cas" ---
$3x + 2 = 5 \iff x = 1$.
--- etape but="Second cas et S" ---
$3x + 2 = -5 \iff x = -\dfrac{7}{3}$. Donc $S = \left\{-\dfrac{7}{3} ; 1\right\}$.
:::

:::carte ref=K36 kp=MATH-101.C4:se-ramener-produit titre="À toi, sans aide"
Sans aide : écris les deux cas, $A = \sqrt{k}$ et $A = -\sqrt{k}$, puis résous chacun.
:::

:::pont ref=K37/1 kp=MATH-101.C4:se-ramener-produit domaine=physique titre="Quand la balle retombe"
Sans air, la hauteur d'un objet lancé vers le haut à la vitesse $v$ vaut $h = vt - \dfrac{g}{2}t^2$, où $g \approx 9{,}8$ m/s² est la pesanteur. Avec $g$ arrondi à $10$, le second terme devient $5t^2$.
--- apres ---
La balle est au plus haut à mi-parcours, au bout de $2$ s : $h = 20 \times 2 - 5 \times 2^2 = 20$ m. Elle met autant de temps à redescendre qu'à monter. Le module « Mouvement et vecteurs avec les maths du lycée » démontre cette formule de la hauteur.
:::

:::memo ref=K38 kp=MATH-101.C4:se-ramener-produit titre="À retenir : jamais diviser par x"
:::

:::recap refs=P4,P5,K36 titre="Sans regarder"
:::

## Mettre un problème financier en équation {#S4}

:::predire ref=K39 kp=MATH-101.C4:mise-en-equation confiance=oui titre="Deux fois plus de coûts fixes"
Avant toute formule, fais confiance à ton intuition : prédis l'effet.
--- apres ---
Chaque unité vendue rapporte toujours la même marge. Pour couvrir deux fois plus de coûts fixes, il faut l'encaisser deux fois plus souvent : le seuil double. La formule de cette section le confirme.
:::

:::carte kp=MATH-101.C4:mise-en-equation ref=K40 titre="Traduire avant de résoudre"
Dans un problème réel, la difficulté est la traduction. Choisis l'inconnue et écris ce qu'elle représente, avec son unité. Exprime chaque grandeur avec elle, écris l'égalité imposée, résous. Enfin, vérifie que la solution a un sens (signe, entier, ordre de grandeur) et réponds par une phrase.
:::

:::carte kp=MATH-101.C4:mise-en-equation lire=def-seuil figure=point-mort ref=K41 titre="Le point mort"
Recettes : $p\,q$. Coûts totaux : $F + v\,q$, avec $F$ les coûts fixes et $v$ le coût de chaque unité. Le seuil de rentabilité, ou point mort, est la quantité pour laquelle recettes et coûts sont égaux. Sur la figure, exemple fictif, c'est le croisement des deux droites.
:::

:::exemple kp=MATH-101.C4:mise-en-equation ref=K42 pourquoi_apres=2 titre="Isoler q, résolu"
Résous $p\,q = F + v\,q$, d'inconnue $q$, quand $p > v$.
--- etape but="Regrouper les q" ---
On soustrait $v\,q$ aux deux membres : $p\,q - v\,q = F$.
--- etape but="Factoriser" ---
$(p - v)\,q = F$.
--- etape but="Diviser" ---
$q = \dfrac{F}{p - v}$. Le seuil est le nombre de fois qu'il faut encaisser la marge $p - v$ pour couvrir $F$.
:::

:::estompe ref=K43/1 kp=MATH-101.C4:mise-en-equation montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode pour un atelier fictif : objet vendu $80$ €, coût $56$ €, coûts fixes $9\,600$ € par mois. La marge est calculée ; termine.
--- etape but="La marge" ---
$80 - 56 = 24$ € par objet.
--- etape but="Le seuil" ---
$24\,q = 9\,600$, donc $q = 400$ objets.
--- etape but="Au-delà du seuil" ---
Pour $500$ objets : $24 \times 500 - 9\,600 = 2\,400$ €.
:::

:::carte ref=K44 kp=MATH-101.C4:mise-en-equation titre="À toi, sans aide"
Sans aide : écris l'égalité des recettes et des coûts, puis isole $q$.
:::

:::carte ref=K57 kp=MATH-101.C4:mise-en-equation titre="À l'envers : le prix à fixer"
Le seuil est imposé, c'est le prix que l'on cherche. Quelle marge chaque unité doit-elle rapporter ?
:::

:::piege ref=K45 kp=MATH-101.C4:mise-en-equation confiance=oui titre="Les frais, à l'aller et au retour"
--- apres ---
Deux ordres, deux fois les frais : une fois à l'achat, une fois à la vente. Le prix minimal fait que la vente, frais payés, rapporte exactement ce que l'achat a coûté, frais compris.
:::

:::carte kp=MATH-101.C4:mise-en-equation ref=K46 titre="Isoler une lettre dans une formule"
Les mêmes règles isolent une lettre dans une formule, à condition de ne diviser que par une quantité non nulle. Si une valeur $V_0 \neq 0$ devient $V_1$, le taux $t$ vérifie $V_1 = V_0(1 + t)$. On divise par $V_0$, puis on retire $1$ : $t = \dfrac{V_1}{V_0} - 1$.
:::

:::pont ref=K47 kp=MATH-101.C4:mise-en-equation domaine=finance titre="Un cas réel : le CAC 40"
Le CAC 40 est un indice de prix qui suit quarante grandes sociétés cotées à Paris. Son taux de variation sur une année est la solution d'une équation du premier degré.
--- apres ---
Une hausse d'environ $10{,}42\,\%$ en 2025, mesurée d'une clôture de fin d'année à l'autre. Ce chiffre décrit le passé : il ne dit rien de l'évolution future de l'indice.
:::

:::exemple kp=MATH-101.C4:mise-en-equation ref=K48 pourquoi_apres=2 titre="Un taux sur deux ans, résolu"
Exemple fictif. $10\,000$ € deviennent $11\,025$ € en deux ans, au même taux $t$ chaque année.
--- etape but="Poser l'équation" ---
$10\,000(1 + t)^2 = 11\,025$, donc $(1 + t)^2 = 1{,}1025 = 1{,}05^2$.
--- etape but="Deux cas" ---
$1 + t = 1{,}05$ ou $1 + t = -1{,}05$, c'est-à-dire $t = 0{,}05$ ou $t = -2{,}05$.
--- etape but="Garder ce qui a un sens" ---
Avec $t = -2{,}05$, le coefficient $1 + t$ vaudrait $-1{,}05$ : le placement deviendrait négatif. On l'écarte : le taux annuel vaut $5\,\%$.
:::

:::estompe ref=K49/1 kp=MATH-101.C4:mise-en-equation montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode : $2\,500$ € deviennent $2\,704$ € en deux ans. La division est faite ; termine.
--- etape but="Diviser" ---
$(1 + t)^2 = \dfrac{2\,704}{2\,500} = 1{,}0816$.
--- etape but="Le coefficient positif" ---
$1{,}0816 = 1{,}04^2$, et $1 + t > 0$ : $1 + t = 1{,}04$.
--- etape but="Le taux" ---
$t = 0{,}04$, soit $4\,\%$ par an.
:::

:::carte ref=K50 kp=MATH-101.C4:mise-en-equation titre="À toi, sans aide"
Sans aide : divise, cherche le coefficient positif dont le carré convient, puis retire $1$.
:::

:::pont ref=K51 kp=MATH-101.C4:mise-en-equation domaine=physique titre="Celsius et Fahrenheit"
Aux États-Unis, la météo donne les températures en degrés Fahrenheit. Les deux échelles sont liées par une définition exacte : $0$ degré Celsius vaut $32$ degrés Fahrenheit, et $100$ degrés Celsius en valent $212$.
--- apres ---
À $-40$ degrés, les deux échelles affichent le même nombre. Une seule équation du premier degré suffit à le trouver.
:::

:::pont ref=K52/1 kp=MATH-101.C4:mise-en-equation domaine=physique titre="Deux mobiles qui se croisent"
Pour savoir quand deux mobiles se croisent, on écrit la position de chacun en fonction du temps, puis on cherche l'instant où elles sont égales.
--- apres ---
$18t = 3\,000 - 12t$ donne $30t = 3\,000$ et $t = 100$ s : les drones se rapprochent de $30$ m chaque seconde. Le module « Mouvement et vecteurs avec les maths du lycée » généralise ce raisonnement aux trajectoires dans le plan.
:::

:::memo ref=K53 kp=MATH-101.C4:mise-en-equation titre="À retenir : vérifier le sens"
:::

:::recap refs=P6,K45,K50 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S5}

:::serie ref=K54 kp=MATH-101.C4:se-ramener-produit titre="Quelle méthode ?"
Tout le chapitre en quatre équations : c'est leur forme qui désigne la méthode.
:::

:::recap refs=K15,K29,K36,K44 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs : premier degré, produit nul, carré, point mort.
:::
