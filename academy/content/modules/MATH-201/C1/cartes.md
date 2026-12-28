## Des comptes qui tombent à zéro {#S1}

:::mission ref=K01 kp=MATH-201.C1:dimension retour=S6 figure=quatre-amis titre="Six liaisons, et tout le monde veut dormir"
Retour de voyage, minuit. Ana, Bilal, Chloé et Driss ont des dettes dans tous les sens. Leur application exige une **liaison** entre deux amis avant tout virement : un quart d'heure chacune. Ana veut ouvrir les six, « pour être tranquille ». Combien en faut-il vraiment ?
--- apres ---
On parlait de liaisons ; la réponse est venue des règlements. Trois comptes se choisissent, le quatrième suit. Ce nombre se trouve **avant** d'ouvrir quoi que ce soit, et aucune astuce ne le fera baisser.
:::

:::predire ref=K02 kp=MATH-201.C1:sous-espace titre="La ligne effacée"
La photo du tableau des comptes est floue : la ligne de Driss a bavé. Ana soupire : « Il faut tout recompter. » Vraiment ?
--- apres ---
Ce que l'un paie, un autre le reçoit : le total tombe à zéro. Une liste de quatre nombres de total nul, dans l'ordre Ana, Bilal, Chloé, Driss, s'appelle ici un **règlement**. Positif : à recevoir. Négatif : à payer.
:::

:::predire ref=K03 kp=MATH-201.C1:sous-espace titre="Deux voyages, une seule soirée"
Mauvaise surprise : le voyage d'avant n'est pas réglé non plus. Chloé propose d'additionner les deux listes, ami par ami, et de ne payer qu'une fois. Est-ce encore un règlement ?
--- apres ---
Additionne deux règlements, double-en un, inverse tous ses signes : tu obtiens encore un règlement. On n'en sort pas. Cela mérite un nom. Mais d'abord, voici un ensemble qui fuit.
:::

:::manipuler modele=fonction famille=affine m=2 p=3 p_min=-3 p_max=3 p_pas=1 x=0 x_min=-1 x_max=4 x_pas=1 sans=racines trace=complet ref=K04 kp=MATH-201.C1:sous-espace titre="Cette droite perd ses points"
Lis la hauteur de la droite en $x = 1$ et triple les deux coordonnées de ce point. Puis va lire la hauteur de la droite à la nouvelle abscisse. Pour la seconde question, déplace la droite.
--- apres ---
Une droite qui ne passe pas par $0$ perd les multiples de ses points, et leurs sommes aussi. Une droite qui passe par $0$ les garde tous.
:::

:::carte ref=K05 kp=MATH-201.C1:sous-espace lire=def-sous-espace figure=plan-decale titre="Le mot : sous-espace vectoriel"
$\mathbb{R}^n$ réunit les listes de $n$ nombres. Une partie $F$ de $\mathbb{R}^n$ est un **sous-espace vectoriel** si le vecteur nul $0$ y est, et si les sommes $u + v$ et les multiples $\lambda u$ de ses vecteurs y restent. Le cours de vecteurs mettait une flèche ; les livres de licence n'en mettent plus.
:::

:::classer ref=K06 kp=MATH-201.C1:sous-espace titre="Où est la fuite ?"
Cinq ensembles. Pour chacun, fais trois essais **dans cet ordre** : le vecteur nul, une somme, un multiple. Lequel échoue en premier ?
:::

:::piege ref=K07 kp=MATH-201.C1:sous-espace confiance=oui titre="Bilal déteste les centimes"
--- apres ---
« Multiple » veut dire multiple par **n'importe quel** nombre : $2$ et $-1$, mais aussi $\dfrac{1}{2}$ et $\sqrt{2}$. Mille essais réussis ne prouvent rien ; un seul essai raté suffit à conclure.
:::

:::pont ref=K08 kp=MATH-201.C1:sous-espace domaine=finance titre="Vendre l'un pour acheter l'autre"
Un gérant ne repart jamais de rien : il passe d'un portefeuille à un autre. Ses ordres forment une liste, eux aussi. Regarde leur total.
--- apres ---
Les achats sont payés par les ventes : total nul, comme nos règlements. L'écart entre deux portefeuilles vit dans ce sous-espace. Les portefeuilles, non : le vecteur nul n'a pas un total de $100$.
:::

:::recap refs=P1,K02/2 titre="Dedans, ou dehors ?"
:::

## Fabriquer ou vérifier {#S2}

:::predire ref=K09 kp=MATH-201.C1:vect titre="Le secret de Chloé"
L'application charge. Chloé invente un jeu : donne-lui les deux derniers nombres d'une liste régulière, elle trouve le premier en une seconde. Comment fait-elle ?
--- apres ---
$x = 2y - z$ : voilà le secret. Tu choisis $y$ et $z$, le premier nombre suit. Toute liste régulière est donc $y(2 ; 1 ; 0) + z(-1 ; 0 ; 1)$. Deux **fabricants** suffisent pour une infinité de listes.
:::

:::carte ref=K10 kp=MATH-201.C1:vect lire=def-vect titre="Le mot : espace engendré"
$\mathrm{Vect}(u, v)$, lu « l'espace engendré par $u$ et $v$ », réunit **tous** les mélanges $au + bv$. Les listes de Chloé, c'est $\mathrm{Vect}((2 ; 1 ; 0), (-1 ; 0 ; 1))$. Est-ce un sous-espace à chaque fois ? Refais les trois essais, avec des lettres : ce sera prouvé une fois pour toutes.
:::

:::exemple ref=K11 kp=MATH-201.C1:vect pourquoi_apres=4 titre="Deux boutons, une machine"
Une machine n'a que deux boutons : $u = (1 ; 1 ; 0)$ et $v = (0 ; 1 ; 1)$. Elle fabrique $\mathrm{Vect}(u, v)$. On veut une règle qui reconnaisse ses produits sans ouvrir le capot.
--- etape but="Fabriquer un produit quelconque" ---
$au + bv = (a ; a + b ; b)$.
--- etape but="Lire les boutons sur le produit" ---
Si la machine a sorti $(x ; y ; z)$, alors $a = x$ et $b = z$.
--- etape but="Traduire la case qui reste" ---
$y = a + b = x + z$. La règle est $x - y + z = 0$.
--- etape but="Faire le chemin inverse" ---
Si $y = x + z$, alors $(x ; y ; z) = xu + zv$ : la liste sort de la machine.
:::

:::estompe ref=K12 kp=MATH-201.C1:vect montrer=1 parties=b,c titre="Un autre capot, un autre contrôleur"
Les deux boutons sont maintenant $(1 ; 0 ; 2)$ et $(0 ; 1 ; 3)$. À toi d'écrire la règle.
--- etape but="Fabriquer un produit quelconque" ---
$a(1 ; 0 ; 2) + b(0 ; 1 ; 3) = (a ; b ; 2a + 3b)$.
--- etape but="Lire les boutons, traduire la case qui reste" ---
$a = x$ et $b = y$. Il reste $z = 2x + 3y$.
--- etape but="Faire le chemin inverse" ---
Si $z = 2x + 3y$, alors $(x ; y ; z) = x(1 ; 0 ; 2) + y(0 ; 1 ; 3)$.
:::

:::piege ref=K13 kp=MATH-201.C1:vect confiance=oui titre="Le corrigé ne dit pas comme toi"
Tu fais un exercice de ton livre, tu tournes la page : rien à voir avec ta réponse. Avant de tout barrer, calcule.
--- apres ---
Un même plan a une infinité de couples de fabricants. Pour te corriger, vérifie que tes vecteurs suivent la règle, puis qu'il y en a assez. Assez, c'est combien ? Nous y venons.
:::

:::pont ref=K14 kp=MATH-201.C1:vect domaine=maths titre="Des trinômes traités comme des listes"
$ax^2 + bx + c$ s'additionne et se multiplie comme la liste $(a ; b ; c)$. Un ensemble où l'on calcule avec les mêmes règles que sur les listes s'appelle un **espace vectoriel**. Cherche un sous-espace là-dedans : les trinômes qui valent $0$ en $x = 1$.
--- apres ---
Une règle, $a + b + c = 0$ : deux nombres au choix, le troisième suit. Les fabricants sont $x^2 - 1$ et $x - 1$. Ni flèche ni dessin, et pourtant la même méthode.
:::

:::recap refs=P2,K02/3 titre="Deux gestes à ne pas perdre"
:::

## La liaison de trop {#S3}

:::predire ref=K15 kp=MATH-201.C1:libre titre="Trois liaisons, et Driss attend"
Ana a ouvert $AB$, $BC$ et $AC$. Quarante-cinq minutes de perdues. Driss lève la main : « Et moi ? » $AB$ se note comme une liste : « Ana donne $1$ € à Bilal », soit $(-1 ; 1 ; 0 ; 0)$.
--- apres ---
$AB + BC - AC = 0$ : un euro fait le tour et rentre à la maison. Dans une **boucle**, une liaison est de trop, sans que ce soit la faute d'aucune en particulier. Et Driss attend toujours.
:::

:::carte ref=K16 kp=MATH-201.C1:libre lire=def-libre figure=boucle titre="Les mots : liée, libre"
Une famille est **liée** si un mélange donne $0$ avec des coefficients **pas tous nuls**. Elle est **libre** si le seul mélange nul est celui où tous les coefficients valent $0$. On dit aussi « linéairement indépendants ». Une boucle est une famille liée. À toi de l'écrire.
:::

:::estompe ref=K17 kp=MATH-201.C1:libre montrer=1 parties=b,c titre="Quatre nombres à la fois : le pivot compte"
$u = (1 ; 2 ; 1 ; 0)$, $v = (1 ; 3 ; 0 ; 1)$, $w = (1 ; 1 ; 2 ; -1)$. Aucun dessin possible, et rien ne saute aux yeux. Prends une feuille.
--- etape but="Ranger les vecteurs en colonnes" ---
$\begin{pmatrix} 1 & 1 & 1 \\ 2 & 3 & 1 \\ 1 & 0 & 2 \\ 0 & 1 & -1 \end{pmatrix}$
--- etape but="Échelonner" ---
$L_2 - 2L_1$ donne $(0 ; 1 ; -1)$ et $L_3 - L_1$ donne $(0 ; -1 ; 1)$. Avec $L_4$, ce sont trois fois la même ligne, au signe près : deux pivots pour trois colonnes. La famille est liée.
--- etape but="Lire la relation" ---
La colonne de $w$ est devenue $(1 ; -1 ; 0 ; 0)$. Il faut $a + b = 1$ et $b = -1$, donc $a = 2$ : $w = 2u - v$.
:::

:::piege ref=K18 kp=MATH-201.C1:libre confiance=oui titre="Comparées deux par deux"
--- apres ---
« Libre » se teste sur toute la famille **d'un seul coup**. Ici, trois quelconques des quatre liaisons sont libres, et pourtant les quatre ensemble ne le sont pas.
:::

:::classer ref=K19 kp=MATH-201.C1:libre titre="Cinq familles, dix secondes chacune"
Sans pivot, à l'œil : cherche un vecteur nul, un doublon, une famille trop nombreuse, ou des cases que chaque vecteur est seul à remplir.
:::

:::pont ref=K20 kp=MATH-201.C1:libre domaine=info titre="La colonne que l'on peut effacer"
Un fichier de ventes a quatre colonnes : France, Export, Total, et Écart, qui vaut France moins Export. Quelqu'un renverse son café sur les deux premières.
--- apres ---
Une colonne qui se déduit des autres n'apprend rien, mais elle permet un contrôle. Attention aux méthodes qui cherchent une explication dans un tableau : face à une famille liée, elles ne savent plus à quelle colonne donner le mérite.
:::

:::recap refs=P3,K39 titre="Retour aux machines"
:::

## Ni trop, ni trop peu {#S4}

:::manipuler modele=combinaison ux=-1 uy=1 vx=0 vy=-1 wx=-3 wy=1 a=0 a_min=-1 a_max=4 a_pas=1 b=0 b_min=-1 b_max=4 b_pas=1 nom_a=x nom_b=y ref=K21 kp=MATH-201.C1:base titre="Par où passe l'argent ?"
On ferme $AC$, on ouvre $CD$ : il reste une chaîne $AB$, $BC$, $CD$. Regarde seulement Ana, vers la droite, et Bilal, vers le haut, en dizaines d'euros. Règle $x$ fois $AB$ et $y$ fois $BC$ jusqu'à la cible.
--- apres ---
Ana envoie $30$ € à Bilal, qui en garde $10$ et fait suivre $20$. Tu n'as pas eu le choix des montants : une chaîne ne laisse qu'une seule façon de payer.
:::

:::carte ref=K22/1 kp=MATH-201.C1:base lire=def-base titre="Le mot : base"
Une **base** de $F$ est une famille **libre** qui **engendre** $F$ : rien de trop, rien qui manque. Chaque vecteur s'y écrit d'une seule façon ; ses coefficients, dans l'ordre, sont ses **coordonnées**. La chaîne $AB$, $BC$, $CD$ est une base des règlements. Finis de payer.
:::

:::predire ref=K23 kp=MATH-201.C1:base titre="Ana fait la banque"
Autre plan : tout passe par Ana. On ouvre $AB$, $AC$, $AD$, et rien d'autre. Mêmes dettes, mêmes amis. Quels montants, cette fois ?
--- apres ---
Un même règlement, une autre base, d'autres coordonnées. Un nombre négatif : l'argent va dans l'autre sens. Et comme Bilal, Chloé et Driss ont chacun **leur** liaison, n'importe quel règlement se lit ainsi, sans calcul.
:::

:::estompe ref=K24 kp=MATH-201.C1:base montrer=1 parties=b,c titre="Garder l'utile, de gauche à droite"
$AB$, $BC$, $AC$ et $CD$ sont ouvertes. On veut en extraire une base, en gardant les premières dès que c'est possible.
--- etape but="Ranger en colonnes" ---
$\begin{pmatrix} -1 & 0 & -1 & 0 \\ 1 & -1 & 0 & 0 \\ 0 & 1 & 1 & -1 \\ 0 & 0 & 0 & 1 \end{pmatrix}$
--- etape but="Échelonner" ---
$L_2 + L_1$, puis $L_3 + L_2$, puis $L_4 + L_3$. Il reste $(-1 ; 0 ; -1 ; 0)$, $(0 ; -1 ; -1 ; 0)$, $(0 ; 0 ; 0 ; -1)$ et une ligne nulle.
--- etape but="Garder les colonnes qui ont un pivot" ---
Une colonne sans pivot est un mélange des précédentes : ici, la troisième. On garde les vecteurs **de départ** $AB$, $BC$ et $CD$.
:::

:::piege ref=K25 kp=MATH-201.C1:base confiance=oui titre="Une base, mais de quoi ?"
--- apres ---
On ne dit jamais « une base » tout court : c'est une base **de** quelque chose. La même famille est une base des règlements et n'en est pas une de $\mathbb{R}^4$.
:::

:::carte ref=K26 kp=MATH-201.C1:base titre="La page du livre : « de manière unique »"
« Soit $(e_1, \dots, e_n)$ une base de $E$. Tout vecteur $x$ de $E$ s'écrit de manière unique $x = x_1 e_1 + \dots + x_n e_n$. » Tu as déjà vu cette phrase, à minuit, avec des virements. Que raconte-t-elle ?
--- apres ---
La raison tient en une ligne. Deux façons différentes de payer le même règlement donneraient, par différence, un mélange nul : une boucle. Une famille libre n'en a pas.
:::

:::recap refs=P4,K38 titre="Une adresse, et pas de boucle"
:::

## Le nombre qui ne dépend pas de toi {#S5}

:::predire ref=K27 kp=MATH-201.C1:dimension confiance=oui titre="Le pari de Driss"
En chaîne ou autour d'Ana : deux bases, trois liaisons à chaque fois. Driss parie une pizza : « En cherchant mieux, on trouvera une base de deux, ou de quatre. » Tu tiens le pari ?
--- apres ---
Chaque espace cacherait donc un nombre, le même pour tous ceux qui l'explorent. Ton cours de vecteurs l'avait seulement admis. La pizza est en jeu : prouvons-le.
:::

:::estompe ref=K28 kp=MATH-201.C1:dimension montrer=0 titre="Première moitié : jamais quatre"
$e$, $f$ et $g$ engendrent $F$. Driss choisit **quatre** vecteurs de $F$ et jure qu'ils sont libres. Cherche un mélange nul de ses quatre vecteurs, avec quatre coefficients inconnus.
--- etape but="Tout écrire avec les trois fabricants" ---
Chaque vecteur de Driss est un mélange de $e$, $f$, $g$. Son mélange aussi : une parenthèse devant $e$, une devant $f$, une devant $g$.
--- etape but="Annuler les trois parenthèses" ---
Trois équations, quatre inconnues, et une solution déjà connue : quatre zéros.
--- etape but="Compter" ---
Trois pivots au plus, donc au moins une inconnue libre : il existe **une autre** solution.
--- etape but="Conclure" ---
Un mélange nul à coefficients pas tous nuls : la famille est liée. De même, si $p$ vecteurs engendrent $F$, alors $p + 1$ vecteurs de $F$ sont liés.
:::

:::carte ref=K29 kp=MATH-201.C1:dimension lire=def-dimension titre="Le mot : dimension"
La **dimension** de $F$, notée $\mathrm{dim}\, F$, est le nombre de vecteurs d'une base de $F$. Peu importe laquelle : c'est justement ce qui reste à prouver. Remets la preuve debout, et la pizza est à toi.
--- apres ---
$\mathbb{R}^n$ est de dimension $n$ : les vecteurs avec un seul $1$ et des zéros en sont une base. Le vecteur nul tout seul est un espace de dimension $0$.
:::

:::carte ref=K30 kp=MATH-201.C1:dimension titre="La page du livre : gratuit, à moitié prix"
« Soit $E$ un espace vectoriel de dimension $n$. Toute famille libre de $n$ vecteurs de $E$ est une base de $E$. » Traduis-la pour les quatre amis : elle va te faire gagner du temps.
--- apres ---
Si un vecteur échappait à la famille, on pourrait l'y ajouter en la gardant libre : $n + 1$ vecteurs libres, impossible. De même, $n$ vecteurs qui engendrent $E$ en forment une base. Une moitié du travail offre l'autre.
:::

:::piege ref=K31 kp=MATH-201.C1:dimension confiance=oui titre="Ana et Bilal d'un côté, Chloé et Driss de l'autre"
--- apres ---
Une règle ne compte que si elle **apprend quelque chose**. La dimension, c'est le nombre de cases moins le nombre de règles vraiment utiles. Ici, une base est $AB$, $CD$ : chacun paie son voisin.
:::

:::python kp=MATH-201.C1:dimension titre="Une machine qui compte les vecteurs utiles"
```python
import numpy as np

AB = [-1, 1, 0, 0]
BC = [0, -1, 1, 0]
AC = [-1, 0, 1, 0]
CD = [0, 0, -1, 1]

# combien de vecteurs utiles dans la famille ?
utiles = np.linalg.matrix_rank

print(utiles([AB, BC, AC]))
print(utiles([AB, BC, CD]))
print(utiles([AB, BC, AC, CD]))
```
```sortie
2
3
3
```
--- apres ---
La boucle à trois n'en vaut que deux. La chaîne en vaut trois, et une liaison de plus n'ajoute rien. `rank` se traduit par **rang** : c'est le mot du prochain chapitre.
:::

:::pont ref=K32/1 kp=MATH-201.C1:dimension domaine=physique figure=deux-bornes titre="Six fils, deux bornes"
Un circuit : six fils relient la borne $P$ à la borne $Q$. La loi des nœuds dit que le courant ne s'accumule pas : ce qui arrive à une borne en repart. Combien d'appareils de mesure faut-il vraiment acheter ?
--- apres ---
Dans un circuit d'un seul tenant, la loi s'écrit une fois par borne, et l'une des lignes est de trop : c'est la somme des autres, au signe près. L'ingénieur l'enlève **avant** de lancer son calcul.
:::

:::recap refs=K22/2,P5 titre="Un virement, une dimension"
:::

:::travail duree=30 titre="Ton livre, à la bonne page"
Ouvre un livre d'algèbre de première année, le tien ou le livre gratuit cité en bas de la version à lire, au chapitre des espaces vectoriels. Choisis trois exemples de sous-espaces. Pour chacun, écris : la règle, un vecteur dedans, un vecteur dehors, la dimension.
--- grille ---
- Le vecteur nul est testé dans les trois exemples.
- Chaque vecteur « dehors » est écrit en nombres, avec l'essai qui échoue.
- Chaque dimension est accompagnée d'une base écrite en entier.
- Un mot du livre que je ne comprends pas encore est noté.
--- apres ---
Un livre de maths se lit avec un crayon : on s'arrête à la première phrase que l'on peut tester sur un exemple.
:::

## Comme un quant {#S6}

:::carte ref=K33 kp=MATH-201.C1:dimension titre="À toi : dix amis, trop de liaisons"
Le groupe s'est agrandi, et quelqu'un a tout ouvert, « pour être tranquille ». Encore.
:::

:::carte ref=K34 kp=MATH-201.C1:dimension titre="À toi : ne rien devoir au marché"
Un gérant ne veut ni mettre d'argent, ni parier sur la direction du marché. Combien de liberté lui reste-t-il ?
:::

:::predire ref=K35 kp=MATH-201.C1:libre confiance=oui titre="À toi : des sommes, puis des différences"
Trois vecteurs libres, inconnus. On en fabrique trois autres de deux façons. Un seul signe change tout.
:::

:::carte ref=K36 kp=MATH-201.C1:dimension titre="À toi : deux grands dans un petit"
Dans l'espace, deux plans différents qui passent par $0$ se coupent selon une droite. Et avec un nombre de plus par liste ?
:::

:::carte ref=K37 kp=MATH-201.C1:sous-espace titre="À toi : réunir n'est pas additionner"
Deux droites réunies fuyaient déjà, tout à l'heure. Prouve que cela arrive presque chaque fois, avec un seul vecteur bien choisi : $u + v$.
--- apres ---
« Presque » : si $F$ est contenu dans $G$, la réunion est $G$, et tout va bien. C'est le seul cas.
:::
