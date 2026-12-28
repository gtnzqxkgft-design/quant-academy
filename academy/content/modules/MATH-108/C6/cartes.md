## Le vote qui tourne en rond {#S1}

:::mission ref=K01 kp=MATH-108.C6:proprietes retour=S6 figure=bulletins titre="Le pouvoir de choisir l'ordre"
Ce soir, tu présides une fondation. Trois finalistes : un aqueduc (A), un bateau-hôpital (B), une centrale solaire (C). Voici les trois bulletins. Tu veux que **C** gagne, et tu n'as qu'un pouvoir : choisir le premier duel.
--- apres ---
A bat B, B bat C, et C bat A. Personne n'a changé d'avis : ton ordre du jour a décidé à leur place. Condorcet décrivait déjà ce cercle au XVIIIe siècle. Il manque à « battre » une propriété. Tu vas trouver laquelle.
:::

:::predire ref=K02 kp=MATH-108.C6:proprietes titre="Trois dossiers, combien de piles ?"
Avant la soirée, l'analyste devait trier les dossiers par piles de projets « proches ». Sa règle tient en une ligne. Applique-la.
--- apres ---
« Proche de » passe de $5$ à $6$, puis de $6$ à $7$, mais pas de $5$ à $7$. Comme au vote : deux liens qui se suivent, et le raccourci manque.
:::

:::carte ref=K03 kp=MATH-108.C6:proprietes lire=def-proprietes figure=fleches titre="Les mots : trois contrôles"
Dessine une flèche de $x$ vers $y$ quand $x$ est **en relation** avec $y$, noté $x \, \mathcal{R} \, y$. **Réflexive** : chaque élément a sa boucle. **Symétrique** : chaque flèche a son retour. **Transitive** : deux flèches qui se suivent ont toujours leur raccourci.
:::

:::exemple ref=K04 kp=MATH-108.C6:proprietes pourquoi_apres=1 titre="Une règle passée au contrôle"
Sur $\mathbb{Z}$, on note $x \, \mathcal{R} \, y$ quand $xy > 0$. On passe les trois contrôles, toujours dans le même ordre.
--- etape but="La boucle" ---
Il faut $x \, \mathcal{R} \, x$ pour **tout** entier $x$, c'est-à-dire $x^2 > 0$. Cherche un intrus.
--- etape but="Le retour" ---
$xy = yx$ : si $xy > 0$, alors $yx > 0$. Symétrique.
--- etape but="Le raccourci" ---
Si $xy > 0$ et $yz > 0$, le produit $xy^2z$ est strictement positif. Or $y^2 > 0$, donc $xz > 0$. Transitive.
--- etape but="Le verdict" ---
$0$ n'est même pas en relation avec lui-même : la relation n'est pas réflexive. Sur les entiers non nuls, elle passerait les trois.
:::

:::classer ref=K05 kp=MATH-108.C6:proprietes titre="Laquelle manque ?"
Quatre règles entendues ce soir autour de la table. Pour chacune, cherche une boucle absente, puis un aller sans retour, puis un raccourci manquant.
:::

:::pont ref=K06 kp=MATH-108.C6:proprietes domaine=physique titre="La balance qui ne sent rien"
Même une machine peut tourner en rond. Celle-ci est honnête, mais un peu sourde : sous un gramme d'écart, elle ne bouge pas.
--- apres ---
De voisin en voisin, « égal » conduit du plus léger au plus lourd sans une seule alerte. C'est pourquoi un atelier contrôle chaque pièce contre un **même** modèle, jamais contre la pièce d'avant.
:::

## Des tiroirs sans hésiter {#S2}

:::predire ref=K08 kp=MATH-108.C6:equivalence-classes titre="Les dossiers scellés"
Personne n'a le droit d'ouvrir les dossiers. Une machine les compare deux par deux, et elle est lente. Demande-lui le moins possible.
--- apres ---
Un seul occupant parle pour **tout** son tiroir. C'est la transitivité qui travaille : du même pays que lui, donc du même pays que tous les autres.
:::

:::carte ref=K09 kp=MATH-108.C6:equivalence-classes lire=def-equivalence titre="Le mot : relation d'équivalence"
Réflexive, symétrique **et** transitive : c'est une relation d'**équivalence**, notée $x \sim y$. Le tiroir de $x$ s'appelle sa **classe** : $\mathrm{cl}(x)$, l'ensemble de tous les $y$ tels que $y \sim x$. Ouvre celui-ci.
:::

:::exemple ref=K10 kp=MATH-108.C6:equivalence-classes pourquoi_apres=2 titre="Trois contrôles, trois lignes"
À prouver : sur $\mathbb{Z}$, « $x - y$ est un multiple de $3$ » est une relation d'équivalence.
--- etape but="Réflexive" ---
Soit $x$ un entier. $x - x = 0 = 3 \times 0$. Donc $x \sim x$.
--- etape but="Symétrique" ---
Si $x \sim y$, il existe un entier $k$ tel que $x - y = 3k$. Alors $y - x = 3 \times (-k)$, donc $y \sim x$.
--- etape but="Transitive" ---
Si $x - y = 3k$ et $y - z = 3m$, on **additionne** : $y$ disparaît, et $x - z = 3(k + m)$. Or $k + m$ est un entier, donc $x \sim z$.
:::

:::piege ref=K11 kp=MATH-108.C6:equivalence-classes confiance=oui titre="Cinq étiquettes sur un meuble"
Chacun a collé une étiquette sur le tiroir de son choix. Il y a cinq étiquettes. Et combien de tiroirs ?
--- apres ---
Un tiroir n'a pas de nom officiel : n'importe quel occupant le désigne. $\mathrm{cl}(x) = \mathrm{cl}(y)$ exactement quand $x \sim y$.
:::

:::predire ref=K12 kp=MATH-108.C6:partition confiance=oui titre="Un dossier dans deux tiroirs"
L'analyste jure avoir vu le même dossier dans le tiroir de $x$ **et** dans celui de $y$. Il n'existe pourtant qu'en un exemplaire.
--- apres ---
Deux tiroirs qui se touchent n'en font qu'un. Avec « proche de », cela ratait : $6$ était dans le paquet de $5$ et dans celui de $7$. Reste à le **prouver**.
:::

:::carte ref=K13 kp=MATH-108.C6:partition titre="La copie en désordre"
À prouver : deux classes qui ont un élément commun sont égales. Un rappel suffit : deux ensembles sont égaux quand chacun est inclus dans l'autre. Les lignes sont là, le vent les a mélangées.
:::

:::carte ref=K14 kp=MATH-108.C6:partition lire=def-partition figure=paquets titre="Le mot : partition"
Des parties qui **couvrent** tout, **sans se recouvrir**, et dont **aucune n'est vide** : c'est une **partition**. Les classes d'une équivalence en font toujours une. Chaque $x$ est rangé, au moins dans $\mathrm{cl}(x)$, et deux classes différentes ne se touchent pas.
:::

:::travail duree=12 titre="Combien de sortes d'entiers ?"
Sur papier. À prouver : sur $\mathbb{Z}$, « $x - y$ est pair » est une relation d'équivalence, et elle a **exactement deux** classes. Dis lesquelles. Cette copie va dans ton carnet de preuves.
--- grille ---
- Chaque lettre est présentée (« Soit… », « il existe… ») avant de servir.
- Les trois contrôles sont écrits, chacun avec son calcul.
- La transitivité utilise deux entiers qui portent des noms différents.
- Une ligne prouve que les deux classes sont différentes.
- Une ligne prouve qu'il n'y en a pas une troisième.
- La dernière ligne redit l'énoncé.
--- apres ---
Garde ta feuille sous les yeux : la carte suivante te laisse la comparer.
:::

:::estompe ref=K15 kp=MATH-108.C6:partition montrer=2 titre="Une copie possible"
Compare avec ta feuille. Une autre copie peut être juste. Ici, il manque la fin.
--- etape but="Les trois contrôles" ---
$x - x = 2 \times 0$. Si $x - y = 2k$, alors $y - x = 2 \times (-k)$. Si de plus $y - z = 2m$, alors $x - z = 2(k + m)$.
--- etape but="Deux classes différentes" ---
$0 - 1 = -1$ est impair : $\mathrm{cl}(0)$ et $\mathrm{cl}(1)$ sont deux classes différentes.
--- etape but="Aucune autre" ---
Soit $n$ un entier. S'il est pair, $n - 0$ est pair, donc $n \in \mathrm{cl}(0)$. S'il est impair, $n - 1$ est pair, donc $n \in \mathrm{cl}(1)$. Les deux classes sont les pairs et les impairs.
:::

:::recap refs=P1,K07,P2 titre="Trois questions avant la pause"
:::

## Même étiquette, même tiroir {#S3}

:::manipuler modele=fonction famille=trinome a=1 b=-6 c=0 x=-1 x_min=-1 x_max=7 x_pas=1 niveau=-5 masquer=antecedent sans=racines,delta,sommet ref=K16 kp=MATH-108.C6:meme-image titre="Qui partage le tiroir de 5 ?"
L'analyste a une machine : elle remplace $x$ par $x^2 - 6x$, et range ensemble les nombres qui donnent le même résultat. Pour $5$, elle écrit $-5$. Avance $x$ et trouve son voisin.
--- apres ---
Dire « même résultat » range toujours sans hésiter. Les trois contrôles passent d'office, parce que l'égalité les passe déjà.
:::

:::carte ref=K17 kp=MATH-108.C6:meme-image lire=prop-meme-image titre="Une application fabrique des tiroirs"
Prends n'importe quelle application $f$ et note $x \sim y$ quand $f(x) = f(y)$. C'est **toujours** une équivalence. Le tiroir de $x$ réunit tous les antécédents de $f(x)$ : $\mathrm{cl}(x) = f^{-1}(\{f(x)\})$. À toi d'en ouvrir un, étiqueté par une somme de chiffres.
:::

:::estompe ref=K18 kp=MATH-108.C6:meme-image montrer=1 titre="Ouvrir un tiroir par le calcul"
La machine peut rater un voisin entre deux crans. Le calcul, non. Avec $x^2 - 6x = y^2 - 6y$ :
--- etape but="Tout du même côté, puis factoriser" ---
$x^2 - y^2 - 6(x - y) = 0$, c'est-à-dire $(x - y)(x + y - 6) = 0$.
--- etape but="Lire les deux cas" ---
Le premier facteur est nul : $y = x$. Le second est nul : $y = 6 - x$. Il n'y a pas d'autre cas.
--- etape but="Appliquer" ---
$y = 10$, ou $y = 6 - 10 = -4$. Contrôle : $100 - 60 = 40$ et $16 + 24 = 40$.
:::

:::piege ref=K19 kp=MATH-108.C6:meme-image confiance=oui titre="Le nombre qui habite seul"
« Donc tous les tiroirs contiennent deux nombres », conclut l'analyste. Presque.
--- apres ---
Quand $y = 6 - x$ retombe sur $x$, les deux voisins n'en font qu'un. Les classes d'une même relation n'ont pas toutes la même taille.
:::

:::python kp=MATH-108.C6:meme-image titre="Un meuble en cinq lignes"
```python
# un tiroir par résultat, vide au début
tiroirs = {}
# x = 0, 1, 2, 3, 4, 5, 6
for x in range(7):
    etiquette = x * x - 6 * x
    # on ouvre ce tiroir s'il n'existe pas, puis on y range x
    tiroirs.setdefault(etiquette, []).append(x)
# le contenu de chaque tiroir, dans l'ordre où ils ont été ouverts
print(list(tiroirs.values()))
```
```sortie
[[0, 6], [1, 5], [2, 4], [3]]
```
--- apres ---
« Regrouper par » dans une base de données, un tableau croisé dans un tableur : c'est ce geste. Il ne marche que parce que « même étiquette » est une équivalence.
:::

:::pont ref=K20 kp=MATH-108.C6:meme-image domaine=maths titre="Un meuble que tu ouvres depuis l'école"
On compare des couples d'entiers avec une règle bizarre : multiplier en croix. Range ces six couples, tu vas les reconnaître.
--- apres ---
Une fraction n'est pas un couple, c'est tout un **tiroir** de couples. Écrire $\dfrac{1}{2} = \dfrac{3}{6}$, c'est dire « même tiroir ». La fraction irréductible est l'occupant qu'on envoie parler pour les autres.
:::

:::pont ref=K21 kp=MATH-108.C6:meme-image domaine=finance titre="La même somme, à trois dates"
Un donateur hésite : tout verser ce soir, ou attendre. Comparer des sommes à des dates différentes, c'est comparer des couples (montant, date). Il faut une étiquette.
--- apres ---
L'étiquette, c'est ce que chaque promesse vaut **aujourd'hui** : sa valeur actuelle. Un financier ne compare jamais deux montants à deux dates, il compare deux tiroirs.
:::

:::recap refs=P3,K11/2,K17/2 titre="Trois tiroirs à rouvrir"
:::

## Le meilleur, s'il existe {#S4}

:::predire ref=K22 kp=MATH-108.C6:ordre figure=nuage titre="Cinq dossiers pour un seul chèque"
Les piles sont faites. Reste à choisir. Avant tout débat, on peut écarter certains projets sans fâcher personne : un autre fait au moins aussi bien, pour un prix au plus égal.
--- apres ---
Il en reste trois, et le débat commence. Du 1 au 2, puis au 4, chaque famille de plus se paie. Aucun calcul ne dira lequel est « le meilleur ».
:::

:::carte ref=K23 kp=MATH-108.C6:ordre lire=def-ordre titre="Le mot : relation d'ordre"
Un **ordre** est réflexif, transitif et **antisymétrique** : si $x \, \mathcal{R} \, y$ et $y \, \mathcal{R} \, x$, alors $x = y$. Pas d'ex æquo entre deux éléments différents. Il est **total** si deux éléments se comparent toujours, **partiel** sinon.
:::

:::estompe ref=K24 kp=MATH-108.C6:ordre montrer=2 titre="Dominer, est-ce un ordre ?"
$X$ **domine** $Y$ quand il coûte au plus autant **et** aide au moins autant de familles. On passe les contrôles, avec les cinq projets de ce soir.
--- etape but="La boucle" ---
Un projet coûte au plus autant que lui-même et aide au moins autant de familles que lui-même. Réflexive.
--- etape but="Le raccourci" ---
Si $X$ domine $Y$ et $Y$ domine $Z$, les coûts montent de $X$ à $Z$ et les familles baissent. Donc $X$ domine $Z$. Transitive.
--- etape but="Pas d'ex æquo" ---
Se dominer l'un l'autre, c'est avoir le même coût et aider autant de familles. Les cinq projets de ce soir ont des données toutes différentes : c'est donc un ordre. Avec deux projets jumeaux, ce n'en serait plus un.
:::

:::classer ref=K25 kp=MATH-108.C6:ordre titre="Total, partiel, ou pas un ordre"
Deux questions suffisent. Deux éléments différents peuvent-ils être ex æquo ? Deux éléments peuvent-ils refuser de se comparer ?
:::

:::piege ref=K26 kp=MATH-108.C6:ordre confiance=oui titre="Deux mots qui ont l'air contraires"
« Pas symétrique, donc antisymétrique. » La phrase sonne bien. Quatre relations sur $\{1 ; 2 ; 3\}$ pour la juger.
--- apres ---
La relation 1 est les deux à la fois, la 4 n'est ni l'une ni l'autre. Symétrique : tout aller **a** son retour. Antisymétrique : entre deux éléments différents, **aucun** aller n'a de retour.
:::

:::pont ref=K27 kp=MATH-108.C6:ordre domaine=finance titre="Moins de risque, plus de gain"
La fondation place sa réserve. Personne ne veut d'un fonds qui promet moins en risquant plus. Fais le premier tri, comme pour les projets.
--- apres ---
Les fonds qui restent forment ce que les financiers appellent la **frontière efficiente**. Choisir **sur** cette frontière dépend du risque qu'on accepte : l'ordre partiel s'arrête là, le client commence.
:::

:::recap refs=P4,K23/2,K28 titre="Avant de signer le chèque"
:::

## Le plus grand qui n'existe pas {#S5}

:::predire ref=K29 kp=MATH-108.C6:plus-grand titre="Le plus gros don permis"
Un seul critère, le montant, et un ordre total : cette fois, il y aura bien un premier, non ? Le règlement dit « strictement moins de $3$ millions ». La trésorière attend un nombre.
--- apres ---
Quel que soit le nombre proposé, quelqu'un peut répondre un peu plus. Deux façons de ne pas avoir de premier : des éléments incomparables, ou une liste qui ne finit pas.
:::

:::manipuler modele=fonction famille=affine m=0.5 p=1.5 x=0 x_min=0 x_max=2.9 x_pas=0.1 niveau=2.85 compare=affine compare_m=1 compare_p=0 trace=complet sans=racines nom_a="sa réponse" nom_b="ta proposition" masquer=antecedent ref=K30 kp=MATH-108.C6:plus-grand titre="Le jeu que tu ne peux pas gagner"
Tu proposes un nombre $x$ de $[0\,; 3[$. La trésorière répond par le milieu entre $x$ et $3$. Elle vient de répondre $2{,}85$ : qu'avais-tu proposé ?
--- apres ---
Sa droite reste au-dessus de la tienne : elle répond toujours plus grand, et toujours dans $[0\,; 3[$. À chaque coup, l'écart avec $3$ est coupé en deux. Il ne disparaît jamais.
:::

:::carte ref=K31 kp=MATH-108.C6:plus-grand lire=def-plus-grand titre="Les mots : majorant, plus grand élément"
$M$ est un **majorant** de $A$ si $x \leq M$ pour tout $x \in A$. S'il est en plus **dans** $A$, c'est le **plus grand élément** de $A$. Pour $[0\,; 3[$, les nombres $3$, $4$ et $100$ sont des majorants ; aucun n'est dedans.
:::

:::estompe ref=K32 kp=MATH-108.C6:plus-grand montrer=1 titre="Prouver qu'il n'y en a pas"
**L'idée** : supposer qu'il existe, et le dépasser sans sortir de l'ensemble.
--- etape but="Supposer le contraire" ---
Supposons que $[0\,; 3[$ ait un plus grand élément $M$. Comme $M$ est dedans, $0 \leq M < 3$.
--- etape but="Le dépasser" ---
Posons $m = \dfrac{M + 3}{2}$, le milieu de $M$ et de $3$. Alors $M < m < 3$.
--- etape but="Conclure" ---
$m$ est dans $[0\,; 3[$ et dépasse $M$ : contradiction. $[0\,; 3[$ n'a pas de plus grand élément.
:::

:::piege ref=K33 kp=MATH-108.C6:plus-grand confiance=oui titre="La banque n'est pas d'accord"
« Pas de plus gros don ? » Le banquier de la fondation sourit. Chez lui, un virement s'écrit en euros et en centimes.
--- apres ---
Une liste **finie** et non vide de nombres a toujours un plus grand élément. C'est parce qu'il reste toujours un réel entre $M$ et $3$ que le dernier disparaît. Avant de répondre, demande : dans quel ensemble ?
:::

:::recap refs=P5,K34,K19/2 titre="Dernier tour de table"
:::

## Comme un quant {#S6}

:::carte ref=K35 kp=MATH-108.C6:proprietes titre="La pompe à argent"
Un client dont les goûts tournent en rond, comme le vote de ce soir. Suis l'argent, échange après échange.
:::

:::carte ref=K36 kp=MATH-108.C6:equivalence-classes titre="Deux contrôles pour le prix de trois ?"
Un collègue veut supprimer le premier contrôle : « il découle des deux autres ». Sa preuve tient en quatre lignes, et elle a l'air propre.
:::

:::carte ref=K37 kp=MATH-108.C6:partition titre="Compter des relations sans les écrire"
Une relation d'équivalence est une façon de remplir des tiroirs. Laquelle des deux est la plus facile à compter ?
:::

:::carte ref=K38 kp=MATH-108.C6:ordre titre="Huit projets, un premier, un deuxième"
Question classique d'entretien. La première partie se compte en comptant les perdants. La seconde demande : qui a pu finir deuxième ?
--- apres ---
Tout repose sur la transitivité : on élimine un perdant sans le rejouer. Avec « battre à la majorité », un éliminé pourrait battre le vainqueur, et le tournoi ne prouverait rien.
:::

:::carte ref=K39 kp=MATH-108.C6:plus-grand titre="Le toit qu'on ne touche pas"
Écris les cinq premiers nombres de cet ensemble avant de répondre. Il monte, mais jusqu'où ?
--- apres ---
Un ensemble majoré a-t-il toujours un **plus petit** majorant ? Parmi les fractions, non : celles dont le carré est inférieur à $2$ n'en ont pas, car il faudrait $\sqrt{2}$. Parmi les réels, c'est la question qui ouvre un prochain module.
:::
