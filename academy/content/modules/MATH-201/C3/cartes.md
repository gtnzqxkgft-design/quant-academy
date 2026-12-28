## Deux flèches suffisent {#S1}

:::mission ref=K01 kp=MATH-201.C3:changement retour=S7 figure=logo-avant titre="Le F de travers"
Un client veut son F étiré trois fois, **de travers** : suivant la flèche $(1\,; 2)$. Suivant l'autre flèche, $(-2\,; 1)$, rien ne doit bouger. Avant d'imprimer, la graphiste veut savoir une seule chose : où atterrit le coin marqué d'un point ?
--- apres ---
Dans le bon repère, étirer de travers revient à multiplier un seul nombre. Et ce $3$ est aussi celui de la facture : trois fois plus d'encre.
:::

:::predire ref=K02/1 kp=MATH-201.C3:lineaire titre="Le réglage perdu"
Le logiciel a planté en plein travail. Dans le journal, il reste deux points, avant et après. Le client rappelle dans cinq minutes, et il demande des nouvelles d'un troisième.
--- apres ---
Deux points ont suffi, parce que ce réglage respecte les mélanges. Cette qualité porte un nom.
:::

:::carte ref=K03/1 kp=MATH-201.C3:lineaire lire=def-lineaire titre="Le mot : application linéaire"
Une fonction $f$ est **linéaire** si elle respecte les mélanges : $f(u + v) = f(u) + f(v)$ et $f(\lambda u) = \lambda f(u)$, pour tous $u$, $v$ et tout nombre $\lambda$. « Application » veut dire fonction. Le cours de vecteurs mettait une flèche ; les livres de licence n'en mettent plus.
:::

:::classer ref=K04 kp=MATH-201.C3:lineaire titre="Le contrôle à l'entrée"
Tous les réglages ne respectent pas les mélanges. Deux tests rapides en arrêtent beaucoup : l'origine d'abord, le double ensuite. À toi de tenir la porte.
--- apres ---
Le mot trompe. La « régression linéaire » de la finance cherche une droite comme $y = 2x + 3$ : en $0$, elle vaut $3$. Au sens d'ici, elle n'est pas linéaire. On la dit **affine**.
:::

:::piege ref=K05 kp=MATH-201.C3:lineaire confiance=oui titre="La feuille pliée"
Le stagiaire plie le dessin le long de l'axe vertical : tout ce qui était à gauche passe à droite, $(x\,; y) \mapsto (\lvert x \rvert\,; y)$. L'origine ne bouge pas. Le double arrive au double. Il signe : « linéaire ».
--- apres ---
Ses deux tests étaient justes, il en manquait un. Pour **prouver** que $f$ est linéaire, on calcule avec des lettres. Pour prouver le contraire, un seul exemple suffit.
:::

:::estompe ref=K06 kp=MATH-201.C3:lineaire montrer=0 titre="La page du livre"
« Soit $(e_1, \dots, e_n)$ une base de $E$. Une application linéaire de $E$ dans $F$ est entièrement déterminée par les images $f(e_1), \dots, f(e_n)$. » $E$ est l'espace de départ, $F$ celui d'arrivée. Traduis, puis lis la preuve : deux lignes.
--- etape but="Écrire le point dans la base" ---
Une base engendre : $x = au + bv$. Elle est libre : $a$ et $b$ sont les seuls possibles.
--- etape but="Appliquer f" ---
$f$ respecte les mélanges : $f(x) = af(u) + bf(v)$. À droite, tout est connu, donc $f(x)$ l'est aussi.
:::

## La matrice se lit en colonnes {#S2}

:::predire ref=K07 kp=MATH-201.C3:matrice-base figure=cube titre="Un cube sur une feuille"
Nouveau client : une boîte de thé. Pour la dessiner sur une feuille plate, la graphiste décale chaque point selon sa profondeur $z$ : par unité, un demi-carreau à droite et un demi-carreau en haut.
--- apres ---
Trois nombres entrent, deux sortent. La règle respecte les mélanges : trois flèches bien choisies suffisent donc à la connaître tout entière.
:::

:::carte ref=K08 kp=MATH-201.C3:matrice-base lire=def-matrice-application titre="Le mot : matrice de f"
La **matrice** de $f$ a pour colonnes les images des vecteurs de base, rangées dans l'ordre. Avec $n$ nombres au départ et $m$ à l'arrivée, elle a $m$ lignes et $n$ colonnes. Alors $f(x) = Ax$. Écris celle de la boîte de thé, puis cherche ce qu'elle cache.
--- apres ---
Cette direction est celle du regard : tout ce qui s'y aligne se superpose. Tu reconnais un **noyau**. Le théorème du rang compte bien : $3 = 2 + 1$.
:::

:::exemple ref=K09 kp=MATH-201.C3:matrice-base pourquoi_apres=2 titre="Reconstruire le tableau perdu"
Retour au journal : $(2\,; 1)$ arrive en $(5\,; 0)$, et $(1\,; 1)$ en $(2\,; 1)$. Quelle est la matrice du réglage ?
--- etape but="Fabriquer la première flèche de base" ---
$(1\,; 0) = (2\,; 1) - (1\,; 1)$, donc $f(1\,; 0) = (5\,; 0) - (2\,; 1) = (3\,; -1)$.
--- etape but="Fabriquer la seconde" ---
$(0\,; 1) = (1\,; 1) - (1\,; 0)$, donc $f(0\,; 1) = (2\,; 1) - (3\,; -1) = (-1\,; 2)$.
--- etape but="Ranger, puis contrôler" ---
$A = \begin{pmatrix} 3 & -1 \\ -1 & 2 \end{pmatrix}$. Contrôle : $A\begin{pmatrix} 2 \\ 1 \end{pmatrix} = \begin{pmatrix} 5 \\ 0 \end{pmatrix}$. Le journal est d'accord.
:::

:::carte ref=K10/1 kp=MATH-201.C3:matrice-base titre="À toi, sans aide : un autre journal"
Un autre réglage, deux autres points. Fabrique d'abord les deux flèches de base, le reste suit. Et contrôle avec le journal avant de valider : dix secondes.
:::

:::pont ref=K11 kp=MATH-201.C3:matrice-base domaine=info titre="Dix retouches, une seule matrice"
Un écran ne retouche pas une photo dix fois de suite. Il multiplie d'abord les matrices des retouches, puis applique le résultat une seule fois à chaque point. Encore faut-il les multiplier dans le bon ordre.
--- apres ---
La première retouche s'écrit le plus à droite, contre le point. Dix retouches deviennent quatre nombres, valables pour des millions de points.
:::

:::recap refs=P1,K02/2 titre="Sans regarder"
:::

## Traduire d'un repère à l'autre {#S3}

:::manipuler modele=combinaison ux=1 uy=2 vx=-2 vy=1 wx=0 wy=5 a=0 a_min=-1 a_max=4 a_pas=1 b=0 b_min=-2 b_max=3 b_pas=1 maillage=oui ref=K12 kp=MATH-201.C3:passage titre="La machine aux rails penchés"
L'imprimeur a une vieille découpeuse. Sa tête n'avance que le long de deux rails penchés. Il a tapé les coordonnées de la feuille, et la lame est partie dans le mur. Règle les deux rails pour atteindre la cible.
--- apres ---
Le point n'a pas bougé. Il a seulement **deux adresses** : $(0\,; 5)$ pour la feuille, $(2\,; 1)$ pour la machine.
:::

:::carte ref=K13/1 kp=MATH-201.C3:passage lire=def-passage titre="Le mot : matrice de passage"
Range les rails en colonnes : $P = \begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}$ est la **matrice de passage**. Si $x'$ est l'adresse pour la machine, $Px'$ mélange les rails et donne l'adresse $x$ sur la feuille :
$$x = Px'.$$
$P$ traduit du nouveau vers l'ancien.
:::

:::piege ref=K14/1 kp=MATH-201.C3:passage confiance=oui titre="Le stagiaire a lu le livre"
Son livre dit : « $P$ est la matrice de passage **de l'ancienne base à la nouvelle**. » Il en déduit que $P$ traduit l'adresse de la feuille pour la machine. Il multiplie, il envoie, et la lame repart dans le mur.
--- apres ---
Le livre ne ment pas. « De l'ancienne à la nouvelle » décrit ce que $P$ **contient** : les nouveaux vecteurs. Mais $P$ **reçoit** les nouvelles coordonnées et rend les anciennes. Dans l'autre sens, il faut $P^{-1}$.
:::

:::exemple ref=K15 kp=MATH-201.C3:passage pourquoi_apres=2 titre="Une traduction, résolue"
Une autre découpeuse a ses rails suivant $(1\,; 1)$ et $(1\,; 3)$. Que lui envoyer pour atteindre le point $(4\,; 6)$ ?
--- etape but="Écrire P, les rails en colonnes" ---
$P = \begin{pmatrix} 1 & 1 \\ 1 & 3 \end{pmatrix}$, de déterminant $1 \times 3 - 1 \times 1 = 2$.
--- etape but="Inverser, car on part de la feuille" ---
$P^{-1} = \dfrac{1}{2}\begin{pmatrix} 3 & -1 \\ -1 & 1 \end{pmatrix}$.
--- etape but="Traduire, puis contrôler avec les rails" ---
$x' = P^{-1}\begin{pmatrix} 4 \\ 6 \end{pmatrix} = \begin{pmatrix} 3 \\ 1 \end{pmatrix}$. Contrôle : $3(1\,; 1) + (1\,; 3) = (4\,; 6)$.
:::

:::pont ref=K16/1 kp=MATH-201.C3:passage domaine=finance titre="Ensemble, ou l'un contre l'autre ?"
Un gérant a acheté un titre et vendu l'autre. Sur quoi parie-t-il vraiment : sur les deux ensemble, ou sur l'un contre l'autre ? Pour le voir, il change de base.
--- apres ---
Même position, autre lecture. $20$ suivent le mouvement commun des deux titres, $80$ parient sur leur écart. Ce second pari est quatre fois plus gros, et la première écriture le cachait.
:::

:::recap refs=K10/2,K13/2 titre="Sans regarder"
:::

## Le même geste, deux tableaux {#S4}

:::predire ref=K17 kp=MATH-201.C3:changement titre="Faire travailler la machine"
La vieille découpeuse sait étirer le long de ses rails, et nulle part ailleurs. La graphiste lui confie le F. Seul souci : l'une parle « feuille », l'autre parle « rails ».
--- apres ---
**Traduire, agir, retraduire.** Trois gestes pour un seul point, et un logo en compte des milliers. Il faudrait que tout tienne dans un seul tableau.
:::

:::manipuler modele=matrice a=1 a_min=0 a_max=2 a_pas=0.5 b=0 b_min=0 b_max=2 b_pas=0.5 c=0 c_min=0 c_max=2 c_pas=0.5 d=1 d_min=0 d_max=2 d_pas=0.5 vx=1 vy=-1 sans=aire ref=K18 kp=MATH-201.C3:changement titre="Quatre curseurs, un geste de travers"
Un étirement plus simple : **doubler** suivant $(1\,; 1)$, ne rien changer suivant $(1\,; -1)$. Règle la matrice : le coin $(1\,; 1)$ du carré arrive en $(2\,; 2)$, et la flèche $(1\,; -1)$ reste en place.
--- apres ---
Quatre curseurs, beaucoup d'essais. Pourtant, dans le repère des deux directions, ce tableau s'écrit sans réfléchir : $2$ et $1$ sur la diagonale, $0$ ailleurs. Il manque un pont entre les deux tableaux.
:::

:::carte ref=K19 kp=MATH-201.C3:changement lire=prop-changement figure=trajet titre="Le pont entre deux tableaux"
$A$ est la matrice du geste sur la feuille, $A'$ celle du **même** geste dans le nouveau repère :
$$A = P A' P^{-1}.$$
Lis de droite à gauche, comme le point les rencontre : $P^{-1}$ traduit, $A'$ agit, $P$ retraduit.
:::

:::estompe ref=K20 kp=MATH-201.C3:changement montrer=1 titre="Le tableau du F, sans tâtonner"
Les rails donnent $P = \begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}$, et l'étirement s'y écrit $A' = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix}$. Fabrique $A = PA'P^{-1}$ en deux produits.
--- etape but="Préparer la traduction" ---
$\det P = 1 + 4 = 5$, donc $P^{-1} = \dfrac{1}{5}\begin{pmatrix} 1 & 2 \\ -2 & 1 \end{pmatrix}$.
--- etape but="Agir" ---
$PA' = \begin{pmatrix} 3 & -2 \\ 6 & 1 \end{pmatrix}$ : la première colonne de $P$ est triplée, l'autre est intacte.
--- etape but="Retraduire" ---
$A = \dfrac{1}{5}\begin{pmatrix} 7 & 4 \\ 4 & 13 \end{pmatrix}$. Contrôle : $A$ envoie $(1\,; 2)$ sur $\dfrac{1}{5}(15\,; 30) = (3\,; 6)$. Triplé.
:::

:::piege ref=K21/1 kp=MATH-201.C3:changement confiance=oui titre="Le même pont, dans l'autre sens"
Cette fois, la graphiste connaît $A$, sur la feuille, et cherche $A'$, pour la machine. « Même formule, dit le stagiaire : un $P$ de chaque côté. » Oui, mais lequel à gauche ?
--- apres ---
$A' = P^{-1}AP$. Un contrôle sans calcul : le point arrive par la droite, en langue « machine ». Le premier tableau qu'il rencontre doit la comprendre, et c'est $P$.
:::

:::carte ref=K22 kp=MATH-201.C3:changement titre="La preuve des livres, en quatre lignes"
« Soit $P$ la matrice de passage de $\mathcal{B}$ à $\mathcal{B}'$. Alors $A' = P^{-1}AP$. » La preuve n'a aucune astuce : on écrit le geste sur la feuille, on traduit le départ **et** l'arrivée, on isole. Remets-la debout.
:::

:::carte ref=K23/1 kp=MATH-201.C3:changement titre="À toi, sans aide : deux directions quelconques"
Rien n'oblige les deux directions à être perpendiculaires. La méthode s'en moque. Avant de valider, fais passer une des deux directions dans ta matrice : est-elle multipliée par le bon nombre ?
:::

:::travail duree=30 titre="Une lettre de travers, sur papier"
Dessine une lettre de quatre à six coins sur du papier quadrillé. Choisis une direction et un facteur. Trouve la matrice de l'étirement, puis place les nouveaux coins.
--- grille ---
- Les deux directions sont écrites en colonnes dans une matrice $P$.
- Un coin est calculé deux fois : avec la matrice, et avec ses nouvelles coordonnées. Les deux résultats sont égaux.
- La lettre transformée est dessinée sur le même quadrillage que l'originale.
- La matrice du retour en arrière est écrite, et testée sur un coin.
--- apres ---
Garde le dessin. Compte plus tard les carreaux couverts avant et après : la section suivante te dira quel rapport tu dois trouver.
:::

## L'encre se multiplie {#S5}

:::manipuler modele=matrice a=1 b=0 b_min=0 b_max=1 b_pas=0.25 c=0 d=1 d_min=0.5 d_max=2 d_pas=0.5 masquer=aire ref=K24 kp=MATH-201.C3:det-regles titre="La facture contestée"
« Une lettre penchée a des traits plus longs, dit l'imprimeur. Donc plus d'encre. » La graphiste refuse de payer. Penche le carré avec $b$, change sa hauteur avec $d$ : qui a raison ?
--- apres ---
Pencher garde la base et la hauteur : pas une goutte de plus. Seule la hauteur se paie. La graphiste a raison.
:::

:::carte ref=K25/1 kp=MATH-201.C3:det-regles lire=prop-regles titre="Trois gestes sur les lignes"
Le déterminant compte l'encre, avec un signe.
**Échanger** deux lignes change son signe. **Multiplier** une ligne par $k$ le multiplie par $k$. **Ajouter** à une ligne un multiple d'une autre ne le change pas : c'est pencher.
Tu l'as vu sur une aire ; en taille $3$ et plus, on l'admet.
:::

:::exemple ref=K26 kp=MATH-201.C3:det-regles pourquoi_apres=1 titre="Un déterminant par le pivot"
En taille $4$ ou $10$, développer devient très long. Le pivot, lui, tient la distance. Voici la méthode sur $\begin{vmatrix} 2 & 4 & 2 \\ 1 & 3 & 5 \\ 3 & 8 & 10 \end{vmatrix}$.
--- etape but="Sortir 2 de la première ligne" ---
$2 \times \begin{vmatrix} 1 & 2 & 1 \\ 1 & 3 & 5 \\ 3 & 8 & 10 \end{vmatrix}$
--- etape but="Annuler sous le premier pivot : gratuit" ---
$L_2 - L_1$ et $L_3 - 3L_1$ : $2 \times \begin{vmatrix} 1 & 2 & 1 \\ 0 & 1 & 4 \\ 0 & 2 & 7 \end{vmatrix}$
--- etape but="Finir l'escalier, puis multiplier la diagonale" ---
$L_3 - 2L_2$ donne $(0\,; 0\,; -1)$. En escalier, le déterminant est le **produit de la diagonale** : $2 \times 1 \times 1 \times (-1) = -2$.
:::

:::piege ref=K27/1 kp=MATH-201.C3:det-regles confiance=oui titre="Pour éviter les fractions"
Le stagiaire déteste les fractions. Au lieu de $L_3 - \dfrac{3}{4}L_1$, il écrit $4L_3 - 3L_1$ : les mêmes zéros, aucun quotient. Il est fier de lui. Son déterminant, un peu moins.
--- apres ---
Dans un **système**, multiplier une équation par $4$ ne change aucune solution. Dans un **déterminant**, cela multiplie le résultat par $4$. Même geste, pas la même facture.
:::

:::estompe ref=K28 kp=MATH-201.C3:det-regles montrer=1 titre="Quatre lignes, et un zéro mal placé"
$$\begin{vmatrix} 0 & 1 & 2 & 1 \\ 1 & 1 & 0 & 2 \\ 2 & 3 & 1 & 4 \\ 1 & 0 & 1 & 1 \end{vmatrix}$$
--- etape but="Trouver un pivot en haut" ---
On échange $L_1$ et $L_2$ : le déterminant change de signe. La première ligne est maintenant $(1\,; 1\,; 0\,; 2)$.
--- etape but="Annuler la première colonne" ---
$L_3 - 2L_1 = (0\,; 1\,; 1\,; 0)$ et $L_4 - L_1 = (0\,; -1\,; 1\,; -1)$.
--- etape but="Finir l'escalier" ---
Avec $(0\,; 1\,; 2\,; 1)$ : on obtient $(0\,; 0\,; -1\,; -1)$ et $(0\,; 0\,; 3\,; 0)$, puis $(0\,; 0\,; 0\,; -3)$.
--- etape but="Multiplier, sans oublier l'échange" ---
$1 \times 1 \times (-1) \times (-3) = 3$. L'échange du début change le signe : $-3$.
:::

:::pont ref=K29/1 kp=MATH-201.C3:det-regles domaine=physique titre="Un carré d'eau"
L'eau d'une rivière ne se comprime presque pas. Vu de dessus, et si la profondeur ne change pas, un petit carré d'eau peut pencher et s'étirer, mais il garde son aire. Quand le courant l'allonge, quelque chose doit céder.
--- apres ---
« Ce fluide ne se comprime pas » s'écrit ainsi chez les physiciens : partout, un déterminant égal à $1$. S'allonger dans un sens, c'est s'amincir dans l'autre.
:::

## Inversible ou écrasé {#S6}

:::predire ref=K30 kp=MATH-201.C3:det-decider titre="L'original est effacé"
La boîte de thé, en trois dimensions, a été déformée par un tableau de taille $3$. Puis quelqu'un a effacé l'original. Il reste la boîte déformée et la matrice. Peut-on revenir en arrière ?
--- apres ---
Un déterminant nul, un pivot qui manque, un noyau qui contient autre chose que $0$ : trois façons de raconter le même accident.
:::

:::carte ref=K31 kp=MATH-201.C3:det-decider lire=prop-equivalences titre="Un calcul, quatre réponses"
« Soit $A$ une matrice carrée de taille $n$. Sont équivalents : $A$ est inversible ; $\mathrm{Ker}\, A = \{0\}$ ; les colonnes de $A$ forment une base ; $\det A \neq 0$. » Un seul nombre répond donc à quatre questions. Remets la preuve dans l'ordre, du calcul à la conclusion.
:::

:::python kp=MATH-201.C3:det-decider titre="Nul, ou presque ?"
```python
# seconde ligne = 3 fois la première : à la main, 0
a, b = 0.7, 0.1
c, d = 2.1, 0.3
det = a * d - b * c
print(det == 0)
print(abs(det) < 1e-9)   # un milliardième
```
```sortie
False
True
```
--- apres ---
La machine arrondit $0{,}7$ et $0{,}1$ : il reste une poussière d'environ $0{,}00000000000000003$. Un programme ne demande donc jamais « est-ce exactement nul ? », mais « est-ce plus petit qu'un seuil ? », choisi selon la taille des données.
:::

:::estompe ref=K32 kp=MATH-201.C3:det-decider montrer=0 figure=logo-apres titre="La facture dépend-elle du repère ?"
L'imprimeur se méfie : « Dans le repère de votre machine, vous comptez peut-être moins d'encre. » $A$ et $A' = P^{-1}AP$ racontent le même geste avec des nombres différents. Et leurs déterminants ?
--- etape but="Le déterminant d'un produit" ---
$\det(P^{-1}AP) = \det P^{-1} \times \det A \times \det P$.
--- etape but="Ce sont des nombres : on les range" ---
$\det P^{-1} \times \det P = \det(P^{-1}P) = \det I = 1$.
--- etape but="Conclure" ---
Il reste $\det A' = \det A$. Le tableau change avec le repère, pas l'encre.
:::

:::recap refs=K14/2,K21/2,K25/2 titre="Sans regarder"
:::

## Comme un quant {#S7}

:::carte ref=K33 kp=MATH-201.C3:det-regles titre="Quarante pour cent de plus"
Question posée debout, sans calculatrice. La réponse qui vient toute seule est fausse deux fois.
--- apres ---
Une surface suit le **carré** de la taille, un volume son **cube**. C'est pourquoi un géant de cinéma, dix fois plus grand, serait mille fois plus lourd sur des os seulement cent fois plus gros.
:::

:::carte ref=K34/1 kp=MATH-201.C3:det-regles titre="Une inverse agrandie"
On ne te donne pas la matrice, et tu n'en as pas besoin. Deux règles à la suite, et un exposant à ne pas oublier.
:::

:::carte ref=K35 kp=MATH-201.C3:det-decider confiance=oui titre="Le réglage qui casse la base"
Tu peux développer, et te perdre. Tu peux aussi regarder ce que devient la somme des trois lignes.
--- apres ---
Ce tableau est celui de trois titres qui se ressemblent tous autant. Tu le recroiseras.
:::

:::carte ref=K36 kp=MATH-201.C3:det-decider titre="Un carré négatif ?"
Avec des nombres réels, $a^2 = -1$ n'a pas de solution. Avec des matrices, cela dépend de leur taille. Un seul outil tranche, sans écrire une seule matrice.
:::

:::carte ref=K37 kp=MATH-201.C3:matrice-base titre="Des trinômes en colonnes"
Un trinôme $c_0 + c_1x + c_2x^2$ est une liste de trois nombres. Décaler sa courbe d'un carreau est un geste linéaire : il a donc une matrice. Calcule l'image de $1$, de $x$, puis de $x^2$.
--- apres ---
Tu as inversé une matrice $3 \times 3$ sans pivot : tu as demandé ce que le geste **fait**, et comment le défaire. Une matrice n'est qu'une façon d'écrire un geste.
:::
