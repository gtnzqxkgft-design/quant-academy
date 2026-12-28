## Des comptes qui tombent à zéro {#S1}

:::presentation
Quatre amis rentrent de voyage avec des dettes dans tous les sens. Combien de choses sont vraiment libres dans leurs comptes ? Cette question toute bête est celle de tout le chapitre, et des premières pages d'un livre d'algèbre : sous-espace, famille libre, base, dimension. Ici, le geste vient d'abord, le mot ensuite.
:::

:::objectifs
- Reconnaître un sous-espace avec trois essais, et montrer qu'un ensemble n'en est pas un.
- Passer d'une règle à des vecteurs qui fabriquent tout, et faire le retour.
- Dire si une famille est libre, sans la tester deux par deux.
- Extraire une base, et lire des coordonnées dedans.
- Compter une dimension avant de calculer.
:::

Les comptes d'Ana, Bilal, Chloé et Driss tiennent dans une liste de quatre nombres : positif, à recevoir ; négatif, à payer. Ce que l'un paie, un autre le reçoit : le total est nul. Appelons cette liste un **règlement**.

On note $\mathbb{R}^n$ l'ensemble des listes de $n$ nombres. Une liste s'appelle un **vecteur**. Le cours de vecteurs mettait une flèche ; les livres de licence n'en mettent plus.

:::definition id=def-sous-espace titre="Sous-espace vectoriel"
Une partie $F$ de $\mathbb{R}^n$ est un **sous-espace vectoriel** si :

- le vecteur nul $0$ est dans $F$ ;
- pour tous $u$ et $v$ de $F$, la somme $u + v$ est dans $F$ ;
- pour tout $u$ de $F$ et tout nombre $\lambda$, le multiple $\lambda u$ est dans $F$.
:::

Les règlements forment un sous-espace de $\mathbb{R}^4$ : les totaux nuls s'ajoutent et se multiplient, et restent nuls.

:::exemple titre="Trois essais, dans cet ordre"
Lesquels sont des sous-espaces de $\mathbb{R}^2$ : la droite $y = 2x + 3$ ; les couples de nombres positifs ou nuls ; les deux axes réunis ?

--- solution ---

1. $y = 2x + 3$ : le vecteur nul n'y est pas, car $0 \neq 3$. Non.
2. Nombres positifs ou nuls : $(1 \,; 1)$ y est, pas $-1 \times (1 \,; 1)$. Non.
3. Deux axes réunis : $(1 \,; 0) + (0 \,; 1) = (1 \,; 1)$ en sort. Non.
:::

:::attention
« Multiple » veut dire multiple par **n'importe quel** nombre : $-1$ et $\dfrac{1}{2}$ comptent autant que $2$. Mille essais réussis ne prouvent rien ; un seul raté suffit à conclure.
:::

:::point id=P1 type=nombre reponse="8"
Un ensemble a pour règle $x + 2y - z = 4$. Les vecteurs $u = (1 \,; 2 \,; 1)$ et $v = (4 \,; 1 \,; 2)$ y sont. Combien vaut $x + 2y - z$ pour $u + v$ ?
:::

## Fabriquer ou vérifier {#S2}

Un sous-espace se décrit de deux façons. Par une **règle**, qui vérifie : $x - 2y + z = 0$. Par des **fabricants**, qui produisent : tous les mélanges de $(2 \,; 1 \,; 0)$ et de $(-1 \,; 0 \,; 1)$.

:::definition id=def-vect titre="Espace engendré"
$\mathrm{Vect}(u, v)$, « l'espace **engendré** par $u$ et $v$ », est l'ensemble de tous les mélanges $au + bv$, où $a$ et $b$ sont des nombres quelconques. Même notation avec un seul vecteur, ou avec plus de deux.
:::

:::propriete id=prop-vect titre="Un espace engendré est un sous-espace"
Quels que soient $u$ et $v$, $\mathrm{Vect}(u, v)$ est un sous-espace vectoriel.
:::

:::demonstration de=prop-vect
**Idée.** On refait les trois essais avec des lettres.

1. $0 = 0u + 0v$ : le vecteur nul est un mélange.
2. $(au + bv) + (cu + dv) = (a + c)u + (b + d)v$ : une somme de mélanges est un mélange.
3. $\lambda(au + bv) = (\lambda a)u + (\lambda b)v$ : un multiple aussi.
:::

:::exemple titre="De la règle aux fabricants, puis retour"
a) Décrire par des fabricants le plan $x - 2y + z = 0$. b) Trouver la règle de $\mathrm{Vect}((1 \,; 1 \,; 0), (0 \,; 1 \,; 1))$.

--- solution ---

1. a) On choisit $y$ et $z$ ; $x = 2y - z$ suit. Donc $(x \,; y \,; z) = y(2 \,; 1 \,; 0) + z(-1 \,; 0 \,; 1)$.
2. b) Un mélange vaut $(a \,; a + b \,; b)$ : on lit $a = x$ et $b = z$.
3. La case du milieu donne $y = x + z$, donc $x - y + z = 0$.
4. Réciproquement, si $y = x + z$, alors $(x \,; y \,; z) = x(1 \,; 1 \,; 0) + z(0 \,; 1 \,; 1)$ : la règle n'accepte rien d'autre.
:::

:::attention
Un même plan a une infinité de couples de fabricants. Ton livre peut donner $(1 \,; 1 \,; 1)$ et $(3 \,; 1 \,; -1)$ pour $x - 2y + z = 0$ : c'est juste aussi.
:::

On calcule de la même façon avec d'autres objets : les trinômes $ax^2 + bx + c$ s'ajoutent et se multiplient comme les listes $(a \,; b \,; c)$. Un ensemble où ces calculs suivent les mêmes règles que sur les listes s'appelle un **espace vectoriel**. Les trinômes qui s'annulent en $1$ y forment un sous-espace, de règle $a + b + c = 0$.

:::point id=P2 type=nombre reponse="2"
$(3 \,; 4 \,; z)$ est dans $\mathrm{Vect}((1 \,; 0 \,; 2), (0 \,; 1 \,; -1))$. Combien vaut $z$ ?
:::

## La liaison de trop {#S3}

Une **liaison** $AB$ est la liste « Ana donne $1$ € à Bilal » : $(-1 \,; 1 \,; 0 \,; 0)$. Avec $AB$, $BC$ et $AC$, un euro peut faire le tour : $AB + BC - AC = 0$.

:::definition id=def-libre titre="Famille libre, famille liée"
Une famille $(u_1, \dots, u_p)$ est **liée** s'il existe des nombres $a_1, \dots, a_p$, **pas tous nuls**, tels que $a_1 u_1 + \dots + a_p u_p = 0$. Elle est **libre** si la seule façon d'obtenir $0$ est de prendre tous les coefficients nuls. On dit aussi « linéairement indépendants ».
:::

Dire qu'une famille est liée, c'est dire qu'un de ses vecteurs est un mélange des autres : on le retire sans rien perdre.

:::methode titre="Tester une famille"
1. Regarder : un vecteur nul, un doublon, une famille plus nombreuse que les cases ? Elle est liée. Chaque vecteur est-il seul sur une case ? Elle est libre.
2. Sinon, ranger les vecteurs en colonnes et échelonner.
3. Un pivot dans chaque colonne : libre. Une colonne sans pivot : elle est un mélange des précédentes.
:::

:::exemple titre="Quatre nombres à la fois"
$u = (1 \,; 2 \,; 1 \,; 0)$, $v = (1 \,; 3 \,; 0 \,; 1)$ et $w = (1 \,; 1 \,; 2 \,; -1)$ : libre ou liée ?

--- solution ---

1. On échelonne $\begin{pmatrix} 1 & 1 & 1 \\ 2 & 3 & 1 \\ 1 & 0 & 2 \\ 0 & 1 & -1 \end{pmatrix}$ : il reste les lignes $(1 \,; 1 \,; 1)$ et $(0 \,; 1 \,; -1)$, puis des zéros.
2. Deux pivots pour trois colonnes : liée.
3. La troisième colonne se lit avec les deux autres : $b = -1$, $a + b = 1$, donc $a = 2$ et $w = 2u - v$.
:::

:::attention
Comparer les vecteurs deux par deux ne suffit pas. $AB$, $BC$, $CD$ et $AD$ : aucune n'est multiple d'une autre, trois quelconques sont libres, et pourtant $AB + BC + CD - AD = 0$.
:::

:::point id=P3 type=nombre reponse="4"
Pour quelle valeur de $k$ la famille $(1 \,; 1 \,; 0)$, $(0 \,; 1 \,; 1)$, $(1 \,; k \,; 3)$ est-elle liée ?
:::

## Ni trop, ni trop peu {#S4}

:::definition id=def-base titre="Base et coordonnées"
Une **base** de $F$ est une famille de vecteurs de $F$ qui est **libre** et qui **engendre** $F$. Tout vecteur de $F$ s'écrit alors d'une seule façon comme mélange des vecteurs de la base ; les coefficients, dans l'ordre, sont ses **coordonnées** dans cette base.
:::

« D'une seule façon » : deux écritures différentes du même vecteur donneraient, par différence, un mélange nul à coefficients pas tous nuls. Une famille libre n'en a pas.

:::exemple titre="Un règlement, deux adresses"
Régler $(-30 \,; 10 \,; -15 \,; 35)$ : a) avec la chaîne $AB$, $BC$, $CD$ ; b) avec Ana au centre, $AB$, $AC$, $AD$.

--- solution ---

1. a) Ana envoie $30$ à Bilal ; il garde $10$ et envoie $20$ à Chloé ; elle doit $15$, elle envoie donc $35$ à Driss. Coordonnées : $(30 \,; 20 \,; 35)$.
2. b) Chacun n'est relié qu'à Ana : $(10 \,; -15 \,; 35)$. Le nombre négatif : Chloé paie Ana.
3. Même vecteur, deux bases, deux listes de coordonnées.
:::

:::methode titre="Extraire une base"
On range les vecteurs en colonnes, on échelonne, et l'on garde les vecteurs **de départ** dont la colonne a un pivot. De $AB$, $BC$, $AC$, $CD$, on garde $AB$, $BC$ et $CD$.
:::

:::attention
On ne dit pas « une base » tout court, mais une base **de** quelque chose. $AB$, $BC$, $CD$ est une base des règlements, pas de $\mathbb{R}^4$ : aucun mélange ne donne $(1 \,; 0 \,; 0 \,; 0)$, de total $1$.
:::

:::point id=P4 type=vecteur reponse="(3 ; 2)"
Le plan $x - 2y + z = 0$ a pour base $(2 \,; 1 \,; 0)$, $(-1 \,; 0 \,; 1)$. Donne les coordonnées de $(4 \,; 3 \,; 2)$ dans cette base.
:::

## Le nombre qui ne dépend pas de toi {#S5}

:::propriete id=prop-trop titre="Trop de vecteurs, donc liés"
Si $p$ vecteurs engendrent $F$, alors $p + 1$ vecteurs de $F$ sont toujours liés.
:::

:::demonstration de=prop-trop
**Idée.** Chercher un mélange nul revient à résoudre un système qui a trop d'inconnues.

1. On écrit chacun des $p + 1$ vecteurs avec les $p$ fabricants.
2. On cherche $p + 1$ coefficients qui donnent $0$. Il suffit d'annuler le coefficient de chaque fabricant : $p$ équations.
3. Ce système a une solution connue : tous les coefficients nuls. Et il a au plus $p$ pivots pour $p + 1$ inconnues : une inconnue au moins est libre.
4. Il a donc une autre solution, à coefficients pas tous nuls : la famille est liée.
:::

:::propriete id=th-dimension titre="Toutes les bases ont le même nombre de vecteurs"
Si $F$ a une base de $p$ vecteurs et une autre de $q$ vecteurs, alors $p = q$.
:::

:::demonstration de=th-dimension
**Idée.** Chaque base engendre, donc limite l'autre.

1. La première base engendre $F$ : $p + 1$ vecteurs de $F$ sont liés.
2. La seconde est libre : elle a au plus $p$ vecteurs, donc $q \leq p$.
3. On échange les rôles : $p \leq q$. Donc $p = q$.
:::

:::definition id=def-dimension titre="Dimension"
La **dimension** de $F$, notée $\mathrm{dim}\, F$, est le nombre de vecteurs d'une base de $F$. $\mathbb{R}^n$ est de dimension $n$. L'espace réduit au vecteur nul est de dimension $0$.
:::

:::propriete id=prop-moitie titre="La moitié du travail"
Dans un espace de dimension $n$, $n$ vecteurs libres forment une base ; $n$ vecteurs qui engendrent l'espace aussi.
:::

:::demonstration de=prop-moitie
**Idée.** On ajoute un vecteur, ou l'on en retire un, et l'on dépasse la dimension.

1. Soit $n$ vecteurs libres et $x$ un vecteur de l'espace. Avec $x$, cela fait $n + 1$ vecteurs : ils sont liés.
2. Dans le mélange nul, le coefficient de $x$ n'est pas nul, sinon les $n$ vecteurs seraient liés. On divise : $x$ est un mélange des autres. Ils engendrent donc l'espace.
3. Soit $n$ vecteurs qui engendrent l'espace. S'ils étaient liés, on pourrait en retirer un, et $n - 1$ vecteurs l'engendreraient : une base de $n$ vecteurs serait liée. Impossible.
:::

Dans la pratique, on compte : **nombre de cases moins nombre de règles utiles**. Les règlements : $4 - 1 = 3$. Avec quatre amis, trois liaisons sans boucle suffisent, et deux ne suffisent jamais.

:::attention
Une règle qui se déduit des autres ne compte pas. $x + y + z + t = 0$ ; $x + y = 0$ ; $z + t = 0$ : la première est la somme des deux autres. Dimension $4 - 2 = 2$, pas $1$.
:::

:::point id=P5 type=nombre reponse="3"
Des listes de cinq nombres ont un total nul, et leurs deux premiers nombres sont égaux. Quelle est la dimension de cet espace ?
:::

## Comme un quant {#S6}

Le réflexe à montrer : compter les libertés **avant** de calculer.

:::exemple titre="Ne rien devoir au marché"
Cinq titres de bêtas $1{,}2$ ; $0{,}8$ ; $1$ ; $0{,}5$ ; $1{,}5$ (exemple fictif). On veut un total de positions nul et un bêta total nul. Combien de portefeuilles « de base » ?

--- solution ---

1. **Comment y penser.** Cinq nombres, deux règles. Se répètent-elles ? Non : les bêtas ne sont pas tous égaux.
2. Dimension $5 - 2 = 3$. Si tous les bêtas valaient $1$, la seconde règle répéterait la première : dimension $4$.
3. **À dire.** « Il reste trois paris indépendants, à condition que les deux contraintes en soient vraiment deux. »
:::

:::exemple titre="Réunir n'est pas additionner"
La réunion de deux sous-espaces $F$ et $G$ est-elle un sous-espace ?

--- solution ---

1. **Comment y penser.** Deux droites réunies fuyaient déjà. On cherche le vecteur qui s'échappe : $u + v$.
2. Si aucun ne contient l'autre, on prend $u$ dans $F$ seulement et $v$ dans $G$ seulement. Si $u + v$ était dans $F$, alors $v = (u + v) - u$ y serait : impossible. De même pour $G$.
3. **À dire.** « Seulement si l'un contient l'autre. »
:::

:::resume
- Sous-espace : le vecteur nul, les sommes, les multiples. Un seul essai raté suffit pour dire non.
- Règle vers fabricants : choisir les nombres libres. Fabricants vers règle : lire les coefficients dans les cases.
- Liée : un mélange nul à coefficients pas tous nuls. Le test se fait sur toute la famille d'un coup.
- Base : libre et génératrice. Changer de base change les coordonnées, pas le vecteur.
- Dimension : nombre de cases moins nombre de règles **utiles**. Toutes les bases ont ce nombre de vecteurs.
- En dimension $n$, $n$ vecteurs libres suffisent pour avoir une base.
:::

:::references
- [exo7-algebre] couvre : espaces vectoriels, sous-espaces, familles libres, bases et dimension ; en français, gratuit.
- [mit-18-06] couvre : les mêmes notions à partir des colonnes d'une matrice ; en anglais.
:::
