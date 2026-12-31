## Quatre solutions au lieu de deux {#S1}

:::mission ref=K01 kp=MATH-208.C5:anneau retour=S2 titre="Une équation trop généreuse"
Une horloge à huit heures, une équation que tu résous depuis des années. Essaie les nombres un par un, elle n'en a que huit.
--- apres ---
**Une règle apprise à l'école avait une condition cachée.** « Un produit nul a un facteur nul » n'est vrai que dans certains mondes. Quand elle tombe, les équations ont trop de solutions, et l'on ne peut plus simplifier.
:::

:::predire ref=K02 kp=MATH-208.C5:division titre="Cent lignes, ou une seule"
Il a taillé son crayon, tourné sa feuille en largeur, et demandé une deuxième feuille.
--- apres ---
**Les polynômes se divisent avec un reste, comme les nombres.** Et quand on divise par $X - a$, le reste est simplement la valeur en $a$. Beaucoup de choses vont en sortir.
:::

## Deux lois à la fois {#S2}

:::estompe ref=K03 kp=MATH-208.C5:anneau montrer=0 titre="Trois fois quelque chose"
**L'idée** : compte de trois en trois sur le cadran, et note où tu passes.
--- etape but="Un produit" ---
Vingt-quatre heures, sur un cadran de douze.
--- etape but="Les complices" ---
Ils ne sont pas nuls, et pourtant, avec 3, ils disparaissent.
--- etape but="Diviser par 3 ?" ---
Regarde ta liste de passages. Le 1 y est-il ?
:::

:::piege ref=K04 kp=MATH-208.C5:anneau confiance=oui titre="Simplifier par 3"
Il a barré les deux 3 d'un seul trait, sans lever les yeux.
--- apres ---
**Simplifier demande un inverse.** De $3x = 3y$, on ne tire que $3(x - y) = 0$. Sur 12 heures, cela laisse $x - y$ égal à 0, 4 ou 8.
:::

:::exemple ref=K05/3 kp=MATH-208.C5:anneau pourquoi_apres=1 titre="L'inverse de 4, sur 11 heures"
Un quart, sur une horloge qui n'a que des nombres entiers.
--- etape but="Chercher un tour et un" ---
Les multiples de 4 : 4, 8, 12. Or $12 = 11 + 1$.
--- etape but="Conclure" ---
$4 \times 3 = 1$ : l'inverse de 4 est 3. Diviser par 4, ici, c'est multiplier par 3. Pour de grands nombres, l'algorithme d'Euclide trouve la réponse sans chercher.
:::

:::carte ref=K06 kp=MATH-208.C5:anneau lire=def-anneau titre="Ce qui n'est pas promis"
On signe un contrat. En bas, en tout petit, il manque une ligne.
:::

:::predire ref=K07 kp=MATH-208.C5:anneau titre="Une horloge où l'on divise"
Trois cadrans dans une vitrine. Un seul accepte toutes les divisions.
--- apres ---
**Une horloge est un corps quand son nombre d'heures est premier.** Sinon, $n = ab$, et $a$ et $b$ deviennent des diviseurs de zéro. Ils ne peuvent plus avoir d'inverse.
:::

:::carte ref=K08 kp=MATH-208.C5:anneau lire=def-corps titre="Pourquoi zéro ?"
Deux nombres dans une boîte. Leur produit est nul, et l'un des deux a une clé.
:::

:::recap refs=P1,K05/1 kp=MATH-208.C5:anneau titre="Des produits et des inverses"
:::

## Diviser un polynôme {#S3}

:::carte ref=K09 kp=MATH-208.C5:division lire=prop-division titre="Un reste assez petit"
On enlève, on enlève encore. À quel moment doit-on s'arrêter ?
:::

:::estompe ref=K10 kp=MATH-208.C5:division montrer=0 titre="Poser la division"
**L'idée** : à chaque étape, fais disparaître le terme de plus haut degré.
--- etape but="Le premier morceau" ---
Par quoi multiplier $X$ pour obtenir $X^3$ ?
--- etape but="Le deuxième" ---
Retranche, et regarde ce qui est devenu le nouveau premier terme.
--- etape but="Ce qui reste" ---
Deux façons de le trouver. Fais les deux.
:::

:::piege ref=K11 kp=MATH-208.C5:division confiance=oui titre="Divisible par $X + 3$"
Il a déjà placé le point 3 sur son dessin, au stylo.
--- apres ---
**$P$ est divisible par $X - a$ exactement quand $P(a) = 0$.** Écris $X + 3 = X - (-3)$, et le signe ne te surprendra plus.
:::

:::exemple ref=K12/3 kp=MATH-208.C5:division pourquoi_apres=1 titre="Le reste sans la division"
$X^3 + 3X + 5$, divisé par $X - 4$. On laisse la potence dans le tiroir.
--- etape but="Remplacer" ---
$4^3 + 3 \times 4 + 5 = 64 + 12 + 5 = 81$.
--- etape but="Pourquoi ?" ---
$P = (X - 4)Q + R$, et $R$ est une constante. En 4, la parenthèse s'annule, et il ne reste que $R$.
:::

:::carte ref=K13 kp=MATH-208.C5:division titre="Chacun aide le suivant"
Une file de coefficients. Chacun reçoit quelque chose de celui qui vient de passer.
:::

:::predire ref=K14 kp=MATH-208.C5:division titre="Combien de racines ?"
Un polynôme de degré trois passe la porte. On lui demande combien ils sont.
--- apres ---
**Pas plus de racines que le degré, dans un corps.** Sur l'horloge à 8 heures, ce n'est pas un corps, et $X^2 - 1$ en avait quatre. Voilà la condition qui manquait au cahier.
:::

:::recap refs=P2,K12/1 kp=MATH-208.C5:division titre="Le reste est une valeur"
:::

## Ce qui absorbe tout {#S4}

:::predire ref=K15 kp=MATH-208.C5:ideal titre="Deux sortes de pièces"
Le vendeur a les mêmes pièces que toi. Il rend la monnaie sans discuter.
--- apres ---
**Deux générateurs en cachaient un seul.** Tous les montants possibles sont les multiples d'un même nombre, le plus grand diviseur commun. Un tel ensemble s'appelle un idéal.
:::

:::classer ref=K16 kp=MATH-208.C5:ideal titre="Idéal, ou pas ?"
Pour chaque ensemble, fais deux essais : une somme, puis un produit par un étranger.
:::

:::exemple ref=K17/3 kp=MATH-208.C5:ideal pourquoi_apres=1 titre="45 et 75"
Deux nombres, et tout ce que l'on peut fabriquer en les ajoutant et en les retranchant.
--- etape but="Descendre" ---
$75 - 45 = 30$, puis $45 - 30 = 15$, puis $30 - 15 - 15 = 0$.
--- etape but="S'arrêter" ---
15 est atteint, et rien de plus petit ne l'est, puisque 45 et 75 sont des multiples de 15. C'est l'algorithme d'Euclide. Il marche aussi pour deux polynômes, ligne pour ligne.
:::

:::manipuler ref=K18 kp=MATH-208.C5:ideal modele=fonction famille=affine m=1 p=4 x=1 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=15 niveau=11 nom_x="degré de l'autre" nom_y="degré du produit" sans=formule masquer=antecedent titre="La taille d'un polynôme"
Pousse le degré de l'autre facteur. Le produit grandit au même rythme, avec quatre d'avance.
:::

:::carte ref=K19 kp=MATH-208.C5:ideal lire=prop-principal titre="La preuve en morceaux"
Le plus petit de la famille prend la parole. Tous les autres sont ses multiples, et il va le prouver.
:::

:::piege ref=K20 kp=MATH-208.C5:ideal confiance=oui titre="Une famille fermée"
Il a vérifié la somme. Il a vérifié le produit. Il range ses affaires.
--- apres ---
**Un idéal résiste aux étrangers.** C'est la condition qu'il faut pour multiplier des classes sans que le résultat dépende du choix. Un sous-anneau ne suffit pas.
:::

:::recap refs=P3,K17/1 kp=MATH-208.C5:ideal titre="Un seul générateur"
:::

## Décider que $X^2 = -1$ {#S5}

:::predire ref=K21 kp=MATH-208.C5:quotient titre="Et si c'était zéro ?"
On prend une expression qui ne s'annule jamais. On la regarde bien en face, et on lui dit : tu es zéro.
--- apres ---
**Un quotient fabrique la solution qui manquait.** $X^2 + 1$ n'avait pas de racine réelle. Dans le nouveau monde, $X$ en est une. Cela marche avec n'importe quel polynôme sans racine.
:::

:::estompe ref=K22 kp=MATH-208.C5:quotient montrer=0 titre="Un produit, puis un oubli"
**L'idée** : développe comme au collège, sans penser à la suite.
--- etape but="Développer" ---
Quatre produits. L'un d'eux porte deux fois la lettre.
--- etape but="Oublier" ---
Remplace $X^2$, et range les nombres ensemble.
--- etape but="Le reste" ---
Deux produits ne portent la lettre qu'une fois.
:::

:::carte ref=K23 kp=MATH-208.C5:quotient lire=prop-irreductible titre="Quand peut-on diviser ?"
Tu connais déjà la réponse, pour les horloges. Change un mot.
:::

:::exemple ref=K24/3 kp=MATH-208.C5:quotient pourquoi_apres=1 titre="$(7 + 2X)(4 + 5X)$"
Deux nombres qui portent une lettre, et une règle de plus.
--- etape but="Développer" ---
$28 + 35X + 8X + 10X^2$.
--- etape but="Oublier" ---
$X^2 = -1$, donc $28 - 10 = 18$, et le produit vaut $18 + 43X$. Tu obtiens toujours un nombre, plus un nombre fois $X$ : le reste d'une division par un polynôme de degré 2 est de degré 1 au plus.
:::

:::piege ref=K25 kp=MATH-208.C5:quotient confiance=oui titre="Un petit signe de rien"
Il a changé un plus en moins. Il pense que personne ne le verra.
--- apres ---
**Oublier un produit rend ses facteurs coupables.** Si $D = AB$, alors $AB = 0$ dans le quotient, sans que $A$ ou $B$ soit nul. Pas de corps.
:::

:::carte ref=K26 kp=MATH-208.C5:quotient titre="Deux listes à multiplier"
La machine ne connaît pas $X$. Elle connaît deux cases, et la règle que tu vas lui donner.
:::

:::recap refs=P4,K24/1 kp=MATH-208.C5:quotient titre="Développer, puis oublier"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-208.C5:anneau titre="Un produit nul"
Le jury a posé la question d'un ton léger. C'est souvent mauvais signe.
--- apres ---
**Un contre-exemple vaut mieux qu'une théorie.** Donne-le, puis dis dans quel monde il est impossible, et pourquoi.
:::

:::carte ref=K28 kp=MATH-208.C5:division titre="« Combien de racines ? »"
La question est courte. Il lui manque quelque chose, et c'est à toi de le réclamer.
:::

:::piege ref=K29 kp=MATH-208.C5:ideal confiance=oui titre="« Un seul élément suffit »"
Tu viens de le démontrer. On te demande si c'est toujours vrai, et l'on sourit.
--- apres ---
**Une preuve ne vaut que là où ses outils existent.** Repère l'étape qui coûte cher. Ici, c'est la division avec reste. Sans elle, il faut parfois deux générateurs, ou beaucoup plus.
:::

:::carte ref=K30 kp=MATH-208.C5:quotient titre="Rien d'imaginaire"
Quelqu'un, il y a longtemps, a donné un drôle de nom à ces nombres. Tu peux faire mieux.
:::

:::recap refs=K24/2 kp=MATH-208.C5:quotient titre="Encore un produit"
:::
