## Une flèche, deux nombres {#S1}

:::presentation
Un voilier en panne envoie un message : « Je suis à 5 km du phare. » La vedette de sauvetage attend au pied du phare, moteur en marche. Vers où partir ? Sur une route, un signe suffisait : devant ou derrière. En mer, dans le ciel ou dans l'espace, il faut dire dans quelle direction. Les deux premiers chapitres répondaient à « où ? » et à « quand ? » ; celui-ci répond à « dans quelle direction ? », avec un nouvel objet, le vecteur : une flèche que l'on décrit avec deux nombres. Tu apprendras à calculer la longueur d'une flèche, à mettre des flèches bout à bout, puis à composer des vitesses : un bateau et son courant, un avion et son vent, une fusée et la Terre qui tourne. À la fin, tu sauras en combien de temps un bateau traverse une rivière qui l'emporte, et où il accoste. Aucun angle à calculer : le carré, la racine et les signes suffisent.
:::

:::objectifs
- Décrire un déplacement par ses deux composantes, avec leur signe, à partir du point de départ et du point d'arrivée.
- Calculer la norme d'un vecteur avec le théorème de Pythagore, et savoir pourquoi ce théorème est vrai.
- Additionner deux vecteurs composante par composante, multiplier un vecteur par un nombre, trouver son opposé.
- Composer deux vitesses : celle d'un bateau et celle du courant, celle d'un avion et celle du vent.
- Traiter chaque direction séparément pour trouver une durée de traversée, une dérive, un cap à corriger.
:::

Quelques valeurs réelles viennent de sources publiées : l'Agence spatiale européenne pour la vitesse de la Station spatiale et pour l'élan donné par la Terre à Kourou ; CNN pour un vol New York-Londres de février 2020 ; l'atmosphère type pour la vitesse du son. Toutes les autres situations sont des exemples fictifs.

Sur un axe, une position était un nombre avec un signe. Dans le plan, il en faut deux.

:::definition id=def-repere-plan titre="Repère du plan et coordonnées"
Un **repère du plan** est fait d'une origine et de deux axes perpendiculaires, gradués avec la même unité. Dans ce chapitre, l'axe $x$ est orienté vers la droite, ou vers l'est sur une carte ; l'axe $y$ est orienté vers le haut, ou vers le nord. Chaque point est repéré par ses deux **coordonnées**, écrites dans cet ordre : $(x \, ; y)$.
:::

:::definition id=def-vecteur titre="Vecteur"
Un **vecteur** est une flèche, caractérisée par trois choses : sa **direction** (la droite qui la porte), son **sens** (le côté vers lequel elle pointe) et sa **longueur**. On le note avec une petite flèche : $\vec{d}$. L'endroit où on le dessine ne compte pas : deux flèches de même direction, de même sens et de même longueur sont le **même** vecteur.
:::

Un déplacement est un vecteur : la flèche va du point de départ au point d'arrivée. Reste à la décrire avec des nombres.

:::definition id=def-composantes titre="Composantes d'un vecteur déplacement"
Un mobile va du point de coordonnées $(x_1 \, ; y_1)$ au point de coordonnées $(x_2 \, ; y_2)$. Les **composantes** de son vecteur déplacement $\vec{d}$ sont les variations de chaque coordonnée, **arrivée moins départ** :
$$\vec{d} \, (x_2 - x_1 \, ; y_2 - y_1).$$
La première composante dit de combien on avance vers la droite (ou vers la gauche, si elle est négative) ; la seconde, de combien on monte (ou descend, si elle est négative).
:::

Chaque composante est donc le déplacement $\Delta x$ du premier chapitre, calculé une fois par axe. Le vecteur $\vec{d} \, (5 \, ; 2)$ avance de $5$ vers la droite et monte de $2$ ; le vecteur $(-2 \, ; 5)$ recule de $2$ vers la gauche et monte de $5$.

:::exemple titre="Du phare au voilier"
Sur une carte marine quadrillée en kilomètres, le phare est au point $(7 \, ; 2)$. Le voilier en panne donne enfin sa position : $(3 \, ; 5)$. Quel vecteur déplacement la vedette doit-elle suivre depuis le phare ?

--- solution ---

Première composante, arrivée moins départ : $3 - 7 = -4$. Seconde composante : $5 - 2 = 3$. Le déplacement est $\vec{d} \, (-4 \, ; 3)$ : $4$ km vers l'ouest et $3$ km vers le nord.

Contrôle : en partant de $(7 \, ; 2)$, reculer de $4$ mène à $x = 3$ et monter de $3$ mène à $y = 5$. C'est bien la position du voilier.
:::

:::exemple titre="Un rover sur la Lune"
Sur la carte d'une base lunaire, quadrillée en kilomètres, un rover va du point $(-2 \, ; 6)$ au point $(5 \, ; 1)$. Quelles sont les composantes de son déplacement ?

--- solution ---

$x$ : $5 - (-2) = 5 + 2 = 7$. $y$ : $1 - 6 = -5$. Le déplacement est $(7 \, ; -5)$ : $7$ km vers la droite, $5$ km vers le bas.
:::

:::attention
Deux erreurs fréquentes. La première : calculer départ moins arrivée ; on obtient la flèche qui revient, de sens opposé. La seconde : échanger les deux composantes ; $(-4 \, ; 3)$ et $(3 \, ; -4)$ sont deux flèches différentes. Écris toujours la composante le long de $x$ en premier.
:::

:::point id=P1 type=nombre reponse="-4" unite="m"
Exemple fictif. Dans une pièce quadrillée en mètres, un robot aspirateur est au point $(2 \, ; -1)$. Il effectue le déplacement $(-6 \, ; 4)$. Quelle est la première coordonnée de son point d'arrivée, avec son signe, en mètres ?
:::

## La longueur de la flèche {#S2}

La vedette connaît ses composantes : $4$ km vers l'ouest, $3$ km vers le nord. Mais elle ne suivra pas les lignes de la carte : elle ira droit au but. Quelle distance va-t-elle parcourir ? Une flèche, sa composante horizontale et sa composante verticale forment un **triangle rectangle** : un triangle qui a un angle droit. Son plus grand côté, en face de l'angle droit, s'appelle l'**hypoténuse**. Ici, l'hypoténuse est la flèche elle-même.

:::propriete id=prop-pythagore titre="Théorème de Pythagore"
Dans un triangle rectangle dont les côtés de l'angle droit mesurent $a$ et $b$, l'hypoténuse $c$ vérifie
$$c^{2} = a^{2} + b^{2}.$$
:::

:::demonstration de=prop-pythagore
**Idée.** Découper un grand carré de deux façons et comparer les aires.

1. Dessine un carré de côté $a + b$. Son aire vaut $(a + b)^{2}$, soit $a^{2} + 2ab + b^{2}$ avec l'identité remarquable du module d'algèbre.
2. Place dans ses quatre coins quatre copies du triangle rectangle, de sorte que chaque côté du grand carré soit fait d'une longueur $a$ puis d'une longueur $b$. L'aire d'un triangle vaut $\dfrac{ab}{2}$ ; celle des quatre réunis vaut $4 \times \dfrac{ab}{2} = 2ab$.
3. Au milieu, il reste une figure à quatre côtés, tous égaux à $c$. Ses angles sont droits : en chaque point où deux triangles se touchent, les deux angles aigus du triangle font ensemble un angle droit, et il reste donc un angle droit pour la figure du milieu. C'est un carré de côté $c$, d'aire $c^{2}$.
4. Ce qui reste, c'est le grand carré moins les quatre triangles : $c^{2} = a^{2} + 2ab + b^{2} - 2ab = a^{2} + b^{2}$.
:::

:::definition id=def-norme titre="Norme d'un vecteur"
La **norme** d'un vecteur $\vec{v}$, notée $\lVert \vec{v} \rVert$, est la longueur de la flèche. C'est un nombre positif ou nul, avec une unité : des mètres pour un déplacement, des mètres par seconde pour une vitesse.
:::

:::propriete id=prop-norme titre="Norme et composantes"
La norme du vecteur $\vec{v} \, (x \, ; y)$ est
$$\lVert \vec{v} \rVert = \sqrt{x^{2} + y^{2}}.$$
:::

:::demonstration de=prop-norme
**Idée.** Appliquer le théorème de Pythagore au triangle formé par la flèche et ses composantes.

1. Les côtés de l'angle droit mesurent $\lvert x \rvert$ et $\lvert y \rvert$, et la flèche est l'hypoténuse : $\lVert \vec{v} \rVert^{2} = \lvert x \rvert^{2} + \lvert y \rvert^{2} = x^{2} + y^{2}$, car un nombre et son opposé ont le même carré.
2. Une longueur est positive : on garde la racine carrée positive, $\sqrt{x^{2} + y^{2}}$.
3. Si l'une des composantes est nulle, il n'y a plus de triangle, mais la formule reste juste : $\sqrt{x^{2} + 0} = \lvert x \rvert$, la longueur d'une flèche horizontale.
:::

Pour la vedette : $\sqrt{(-4)^{2} + 3^{2}} = \sqrt{16 + 9} = \sqrt{25} = 5$ km. C'est exactement ce que disait le message du voilier.

:::exemple titre="Un parapente vu d'en haut"
Vu d'en haut, un parapente s'est déplacé de $\vec{d} \, (-12 \, ; 9)$, en kilomètres. Quelle distance le sépare de son point de départ, à vol d'oiseau ?

--- solution ---

On élève chaque composante au carré, signe compris : $(-12)^{2} = 144$ et $9^{2} = 81$. On additionne : $144 + 81 = 225$. On prend la racine : $\sqrt{225} = 15$ km.

Contrôle : $15$ est plus grand que chacune des deux composantes sans leur signe, $12$ et $9$, et plus petit que leur somme, $21$. C'est toujours le cas quand aucune composante n'est nulle.
:::

:::exemple titre="Deux mots voisins pour un modèle de langue"
Exemple fictif, à deux composantes. Un modèle de langue range chaque mot dans un vecteur : « chat » au point $(0{,}4 \, ; 1{,}7)$, « chien » au point $(0{,}9 \, ; 0{,}5)$, « fusée » au point $(-2{,}6 \, ; -1{,}9)$. Quelle distance sépare « chat » de « chien » ? Et « chat » de « fusée » ?

--- solution ---

De « chat » à « chien » : $(0{,}9 - 0{,}4 \, ; 0{,}5 - 1{,}7) = (0{,}5 \, ; -1{,}2)$, de norme $\sqrt{0{,}25 + 1{,}44} = \sqrt{1{,}69} = 1{,}3$.

De « chat » à « fusée » : $(-3 \, ; -3{,}6)$, de norme $\sqrt{9 + 12{,}96} \approx 4{,}7$.

Les mots de sens proche ont des vecteurs proches : c'est l'une des idées de base des modèles de langue. En vrai, chaque vecteur a des centaines ou des milliers de composantes, et l'on additionne autant de carrés sous la racine.
:::

:::attention
La racine d'une somme n'est pas la somme des racines : $\sqrt{6^{2} + 8^{2}} = \sqrt{100} = 10$, et non $6 + 8 = 14$. Le carré de $14$ vaut $196$ : il contient en plus $2 \times 6 \times 8 = 96$, l'aire des quatre triangles de la démonstration. Et une norme n'est jamais négative, même si les deux composantes le sont.
:::

:::python
```python
def norme(x, y):
    return (x ** 2 + y ** 2) ** 0.5

print(norme(-16, 12))
print(norme(3, 3))
```
```sortie
20.0
4.242640687119285
```
:::

Élever à la puissance `0.5`, c'est prendre la racine carrée. Dans la fonction, `x` contient déjà le nombre $-16$ avec son signe : `x ** 2` vaut bien $256$. Python affiche `20.0` et non `20`, car une puissance d'exposant `0.5` donne un nombre à virgule. La seconde norme, $\sqrt{18}$, ne tombe pas juste : c'est le cas le plus courant.

:::point id=P2 type=nombre reponse="26" unite="m"
Exemple fictif. Un câble bien tendu relie le sommet d'un mât vertical de $24$ m à un point du sol horizontal situé à $10$ m du pied du mât. Quelle est la longueur du câble, en mètres ?
:::

## Mettre des flèches bout à bout {#S3}

Une flèche de longueur $3$, puis une flèche de longueur $4$ : à quelle distance du départ arrive-t-on ? La réponse n'est ni toujours $7$, ni toujours $5$. Tout dépend des directions.

:::definition id=def-somme titre="Somme de deux vecteurs"
Pour additionner $\vec{u}$ et $\vec{v}$, on place le départ de $\vec{v}$ au bout de $\vec{u}$. La **somme** $\vec{u} + \vec{v}$ est la flèche qui va du départ de $\vec{u}$ à l'arrivée de $\vec{v}$. Pour deux déplacements qui s'enchaînent, c'est le déplacement total.
:::

:::propriete id=prop-somme titre="Composantes d'une somme"
Si $\vec{u}$ a pour composantes $(x \, ; y)$ et $\vec{v}$ a pour composantes $(x' \, ; y')$, alors $\vec{u} + \vec{v}$ a pour composantes
$$(x + x' \, ; y + y').$$
:::

:::demonstration de=prop-somme
**Idée.** Suivre un point qui fait les deux déplacements l'un après l'autre.

1. Un point part de l'origine, de coordonnées $(0 \, ; 0)$. Après $\vec{u}$, il est en $(x \, ; y)$.
2. Le déplacement $\vec{v}$ ajoute $x'$ à la première coordonnée et $y'$ à la seconde : le point arrive en $(x + x' \, ; y + y')$.
3. Le déplacement total va de $(0 \, ; 0)$ à ce point. Ses composantes, arrivée moins départ, sont $(x + x' \, ; y + y')$.
:::

Ce sont les composantes qui s'additionnent, pas les normes. La ligne droite étant le plus court chemin, la norme de la somme ne dépasse jamais la somme des normes. Avec des normes $3$ et $4$, elle vaut $7$ si les deux flèches ont le même sens, $1$ si elles sont de sens opposés, $5$ si elles sont perpendiculaires, et toute valeur entre $1$ et $7$ pour les autres directions.

:::exemple titre="Deux étapes sur la glace"
Une expédition polaire marche d'abord selon $\vec{u} \, (6 \, ; -2)$, puis selon $\vec{v} \, (-14 \, ; 17)$, en kilomètres. À quelle distance de son départ finit-elle ?

--- solution ---

Déplacement total : $x$ : $6 + (-14) = -8$ ; $y$ : $-2 + 17 = 15$. La somme est $(-8 \, ; 15)$.

Distance au départ : $\sqrt{(-8)^{2} + 15^{2}} = \sqrt{64 + 225} = \sqrt{289} = 17$ km.

Elle a pourtant marché bien plus : la première étape mesure $\sqrt{40} \approx 6{,}3$ km et la seconde $\sqrt{485} \approx 22{,}0$ km, soit environ $28{,}3$ km. Additionner les normes donne la distance parcourue ; la norme de la somme donne la distance à vol d'oiseau. C'est la différence entre distance parcourue et déplacement, vue au premier chapitre.
:::

:::definition id=def-multiple titre="Multiplier un vecteur par un nombre"
Le produit du nombre $k$ par le vecteur $\vec{v} \, (x \, ; y)$ est le vecteur $k\vec{v}$ de composantes $(kx \, ; ky)$ : les **deux** composantes sont multipliées. Le vecteur $-\vec{v}$, de composantes $(-x \, ; -y)$, est l'**opposé** de $\vec{v}$ : même longueur, sens contraire.
:::

:::propriete id=prop-multiple titre="Norme d'un multiple"
La norme de $k\vec{v}$ vaut $\lvert k \rvert \times \lVert \vec{v} \rVert$. Si $k$ est positif, $k\vec{v}$ a le même sens que $\vec{v}$ ; si $k$ est négatif, le sens contraire.
:::

:::demonstration de=prop-multiple
**Idée.** Calculer la norme avec les composantes et mettre $k^{2}$ en facteur.

1. $\lVert k\vec{v} \rVert = \sqrt{(kx)^{2} + (ky)^{2}} = \sqrt{k^{2} \, (x^{2} + y^{2})}$.
2. La racine d'un produit de nombres positifs est le produit des racines : $\sqrt{k^{2}} \times \sqrt{x^{2} + y^{2}}$, et $\sqrt{k^{2}} = \lvert k \rvert$, car une racine carrée n'est jamais négative.
3. Le signe de $k$ garde ou inverse le signe des deux composantes à la fois : le sens est gardé ou inversé.
:::

La multiplication sert tout de suite. Un mobile dont la vitesse constante est le vecteur $\vec{v}$ se déplace, pendant une durée $t$, de $t\vec{v}$ : c'est la formule « vitesse fois durée », axe par axe. Et l'opposé sert à rentrer.

:::exemple titre="Rentrer au port"
Un voilier de course fait deux étapes, $(4 \, ; 7)$ puis $(-9 \, ; -3)$, en milles marins. Quel déplacement le ramène tout droit à son port de départ ?

--- solution ---

Déplacement total : $(4 - 9 \, ; 7 - 3) = (-5 \, ; 4)$. Pour revenir, il faut l'opposé : $(5 \, ; -4)$.

Contrôle : $(-5 \, ; 4) + (5 \, ; -4) = (0 \, ; 0)$. La somme des trois étapes est le **vecteur nul** : le bateau est revenu à son point de départ.
:::

:::finance sans_donnees="exemple fictif : deux placements indépendants de 100 €, pour montrer que les risques se combinent comme les côtés d'un triangle rectangle"
Exemple fictif. Tu places 100 € sur A et 100 € sur B. En un an, le gain de A s'écarte typiquement de 10 € de sa moyenne, celui de B de 7,50 €. Quel est l'écart typique du gain total ? Si les deux placements bougent toujours ensemble, les écarts s'ajoutent : 17,50 €. S'ils sont **indépendants**, c'est-à-dire si l'un ne dit rien de l'autre, ils se combinent comme les côtés d'un angle droit : $\sqrt{10^{2} + 7{,}5^{2}} = \sqrt{156{,}25} = 12{,}5$, soit 12,50 €. Une mauvaise année de A est parfois compensée par une bonne année de B : c'est l'idée de la diversification. Les financiers appellent ces écarts typiques des écarts types ; la raison de cette règle viendra avec les probabilités. Attention : des placements réels sont rarement tout à fait indépendants, surtout pendant une crise.
:::

:::attention
Multiplier un vecteur par $-2$ ne donne pas une norme négative : la flèche est deux fois plus longue et change de sens. Et ne multiplie jamais une seule composante : $(-6 \, ; 2)$ n'est pas le double de $(-3 \, ; 2)$, c'est une flèche d'une autre direction.
:::

:::point id=P3 type=nombre reponse="13" unite="m"
Exemple fictif. Près d'une station spatiale, un petit satellite de service se déplace de $(-7 \, ; 4)$, puis de $(2 \, ; -16)$, en mètres. À quelle distance de son point de départ se trouve-t-il, en mètres ?
:::

## Composer des vitesses {#S4}

Dans la nuit du 8 au 9 février 2020, un Boeing 747 de British Airways relie New York à Londres en 4 h 56 min. Il dépasse $1\,287$ km/h par rapport au sol, alors que dans l'air à $15$ °C le son parcourt environ $1\,225$ km/h. A-t-il franchi le mur du son ? Non, et la raison tient en une phrase : sa vitesse dépend du référentiel, comme au premier chapitre.

:::definition id=def-vecteur-vitesse titre="Vecteur vitesse"
Le **vecteur vitesse** $\vec{v} \, (v_x \, ; v_y)$ d'un mobile à vitesse constante est son déplacement divisé par la durée. Sa composante $v_x$ dit de combien de mètres il avance chaque seconde le long de l'axe $x$, avec un signe ; $v_y$ dit la même chose le long de l'axe $y$. Sa norme $\lVert \vec{v} \rVert$ est la valeur de la vitesse, celle du compteur.
:::

Un avion vole dans un air qui bouge lui-même par rapport au sol. Comment combiner les deux mouvements ?

:::propriete id=prop-composition titre="Composition des vitesses"
La vitesse d'un bateau par rapport à la rive est la somme de sa vitesse par rapport à l'eau et de la vitesse de l'eau par rapport à la rive :
$$\vec{v}_{\text{bateau/rive}} = \vec{v}_{\text{bateau/eau}} + \vec{v}_{\text{eau/rive}}.$$
La même règle vaut pour un avion, l'air et le sol, ou pour tout objet porté par un milieu en mouvement.
:::

:::demonstration de=prop-composition
**Idée.** Les déplacements s'enchaînent, donc leurs vecteurs s'additionnent ; on divise ensuite par la durée.

1. Pendant une durée $t$, marque sur l'eau le point que le bateau quitte. Par rapport à ce point, le bateau se déplace de $t \, \vec{v}_{\text{bateau/eau}}$.
2. Pendant la même durée, ce point, emporté par le courant, s'est déplacé de $t \, \vec{v}_{\text{eau/rive}}$ par rapport à la rive.
3. Bout à bout, le déplacement du bateau par rapport à la rive est la somme des deux. On divise par $t$ : les vitesses s'additionnent comme les déplacements.
:::

Lis les indices comme une chaîne : bateau par rapport à l'eau, eau par rapport à la rive ; l'eau, au milieu, disparaît. C'est la même lecture que les facteurs de conversion du module sur les ordres de grandeur. Cette règle suppose des vitesses très petites devant celle de la lumière : près de celle-ci, il faut la relativité.

:::exemple titre="Un dirigeable dans le vent"
Un dirigeable avance vers l'est à $20$ m/s par rapport à l'air. Le vent, c'est-à-dire la vitesse de l'air par rapport au sol, est $(-5 \, ; 8)$ m/s. Quelle est la valeur de la vitesse du dirigeable par rapport au sol ?

--- solution ---

Par rapport à l'air : $(20 \, ; 0)$. Vent : $(-5 \, ; 8)$. Par rapport au sol : $(20 - 5 \, ; 0 + 8) = (15 \, ; 8)$ m/s.

Valeur de la vitesse : $\sqrt{15^{2} + 8^{2}} = \sqrt{225 + 64} = \sqrt{289} = 17$ m/s. Le vent, qui souffle en partie vers l'ouest, freine le dirigeable et le pousse vers le nord.
:::

:::exemple titre="Le Boeing et le courant-jet"
Le Boeing 747 de février 2020 dépasse $1\,287$ km/h par rapport au sol, porté par un courant-jet d'environ $320$ km/h qui souffle dans le même sens que lui. Quelle est sa vitesse par rapport à l'air ? Et s'il devait faire le trajet inverse, face au même vent ?

--- solution ---

Les deux vitesses ont la même direction et le même sens : une seule composante suffit. $v_{\text{avion/air}} + 320 = 1\,287$, donc $v_{\text{avion/air}} = 967$ km/h, environ $970$ km/h. Le mur du son se franchit par rapport à l'air : l'avion est resté en dessous. C'est un ordre de grandeur, car la vitesse maximale de l'avion et celle du vent n'ont pas forcément été atteintes au même moment.

En sens inverse, le vent compte en négatif : $970 - 320 = 650$ km/h par rapport au sol. Voilà pourquoi un vol vers l'ouest dure plus longtemps.
:::

:::exemple titre="Pourquoi tirer une fusée vers l'est ?"
À Kourou, près de l'équateur, la rotation de la Terre emporte le pas de tir vers l'est à environ $460$ m/s. Pour tourner autour de la Terre, il faut environ $7\,700$ m/s par rapport au centre de la Terre, la vitesse de la Station spatiale. Combien la fusée doit-elle fournir elle-même si elle part vers l'est ? Vers l'ouest ?

--- solution ---

L'axe est positif vers l'est. Vers l'est : $460 + v = 7\,700$, donc $v = 7\,240$ m/s. Vers l'ouest : $460 + v = -7\,700$, donc $v = -8\,160$ m/s, soit $8\,160$ m/s à fournir vers l'ouest. Écart : $920$ m/s, deux fois l'élan de la Terre. C'est un ordre de grandeur, pour une trajectoire dans le plan de l'équateur et sans les pertes dues à l'air et à la pesanteur.
:::

:::attention
Avant d'additionner, vérifie deux choses. Les deux vitesses sont dans la même unité : jamais des m/s avec des km/h. Et le milieu est le même : « par rapport à l'air » se combine avec « de l'air par rapport au sol ».
:::

:::point id=P4 type=nombre reponse="1" unite="m/s"
Exemple fictif. Une tortue marine nage à la vitesse $(0{,}3 \, ; 0{,}6)$ par rapport à l'eau, en m/s. Le courant est $(0{,}5 \, ; 0)$. Quelle est la valeur de sa vitesse par rapport au fond, en m/s ?
:::

## Chaque direction vit sa vie {#S5}

Deux planeurs identiques traversent une vallée de $3$ km de large, en pointant droit vers le versant d'en face. L'un vole par air calme, l'autre dans un vent qui souffle le long de la vallée. Lequel arrive le premier ?

:::propriete id=prop-directions titre="Les deux directions sont indépendantes"
Un mobile part de l'origine avec une vitesse constante $\vec{v} \, (v_x \, ; v_y)$. À l'instant $t$, il est au point de coordonnées
$$x = v_x \, t \qquad \text{et} \qquad y = v_y \, t.$$
La composante $v_x$ n'agit que sur $x$, la composante $v_y$ que sur $y$.
:::

:::demonstration de=prop-directions
**Idée.** Multiplier le vecteur vitesse par la durée.

1. Pendant la durée $t$, le déplacement est $t\vec{v}$, de composantes $(t \, v_x \, ; t \, v_y)$.
2. Le mobile part de $(0 \, ; 0)$ : après ce déplacement, ses coordonnées sont $(v_x \, t \, ; v_y \, t)$.
3. Changer $v_x$ ne change pas $y$, et changer $v_y$ ne change pas $x$. Sur chaque axe, on retrouve le mouvement uniforme du deuxième chapitre.
:::

Conséquence : les deux planeurs arrivent en même temps. Le vent souffle le long de la vallée ; il n'ajoute rien à la composante qui traverse.

:::methode titre="Traverser un milieu en mouvement"
1. Choisis un axe **en travers**, dans le sens de la traversée, et un axe **le long** du courant ou du vent.
2. Écris les composantes de la vitesse par rapport à la rive ou au sol.
3. Durée de la traversée : largeur divisée par la composante en travers, et par elle seule.
4. Dérive : composante le long, multipliée par cette durée.
:::

:::exemple titre="Le planeur dans le vent"
La vallée mesure $3\,000$ m de large. Le planeur pointe droit en face à $30$ m/s par rapport à l'air ; le vent souffle le long de la vallée à $12$ m/s. Combien de temps dure la traversée, et de combien le planeur est-il déporté ?

--- solution ---

Axe $x$ le long de la vallée, axe $y$ en travers. Par rapport au sol : $(12 \, ; 30)$ m/s.

Durée : $\dfrac{3\,000}{30} = 100$ s. Dérive : $12 \times 100 = 1\,200$ m.

Contrôle : la vitesse par rapport au sol vaut $\sqrt{12^{2} + 30^{2}} \approx 32{,}3$ m/s, et la distance parcourue $\sqrt{1\,200^{2} + 3\,000^{2}} \approx 3\,231$ m. Le quotient redonne $100$ s. Le planeur va plus vite, mais il fait plus de chemin : les deux effets se compensent.
:::

:::exemple titre="Avancer droit malgré le courant"
Un courant pousse vers l'est à $2{,}5$ m/s. Un bateau avance à $6{,}5$ m/s par rapport à l'eau et veut aller plein nord. Comment doit-il régler sa vitesse, et à quelle vitesse progresse-t-il ?

--- solution ---

Pour ne pas dériver, sa composante ouest-est par rapport à la rive doit être nulle : il lui faut $-2{,}5$ m/s le long de l'axe ouest-est par rapport à l'eau. Il pointe donc un peu vers l'ouest.

Son moteur fixe la norme, $6{,}5$ m/s. Il reste pour avancer : $v_y = \sqrt{6{,}5^{2} - 2{,}5^{2}} = \sqrt{42{,}25 - 6{,}25} = \sqrt{36} = 6$ m/s. Corriger son cap a un prix : il progresse à $6$ m/s au lieu de $6{,}5$.
:::

En Python, chaque direction a sa propre ligne :

:::python
```python
x = 0
y = 0
for k in range(5):      # cinq secondes, une par une
    x = x + 3           # 3 m/s le long de la rive
    y = y + 4           # 4 m/s en travers
print(x, y)
```
```sortie
15 20
```
:::

La ligne qui met à jour `y` ne lit jamais `x` : enlever le courant changerait `x`, pas `y`. Le dernier chapitre du module reprendra cette boucle pour simuler une chute.

:::exemple titre="La traversée de la rivière"
Une rivière mesure $200$ m de large. Un bateau pointe droit vers la rive d'en face, à $4$ m/s par rapport à l'eau ; le courant l'emporte à $3$ m/s. Combien de temps dure la traversée, et où accoste-t-il ?

--- solution ---

Seule la composante en travers compte pour la durée : $\dfrac{200}{4} = 50$ s, avec ou sans courant. Pendant ce temps, le courant l'emporte de $3 \times 50 = 150$ m : il accoste $150$ m plus bas.

Contrôle : par rapport à la rive, il avance à $\sqrt{4^{2} + 3^{2}} = 5$ m/s et parcourt $\sqrt{200^{2} + 150^{2}} = 250$ m, et $\dfrac{250}{5} = 50$ s.
:::

:::attention
Ne divise pas la largeur par la vitesse totale : $\dfrac{200}{5} = 40$ s mélange une distance en travers et une vitesse de biais. Chaque distance se divise par la vitesse mesurée **dans la même direction**.
:::

:::point id=P5 type=nombre reponse="9" unite="m"
Exemple fictif. Une capsule est à $60$ m d'une station spatiale. Elle s'en approche à $0{,}2$ m/s et glisse en même temps de côté à $0{,}03$ m/s. De combien de mètres est-elle décalée sur le côté quand elle a parcouru les $60$ m ?
:::

:::resume
- Un vecteur est une flèche : direction, sens, longueur. Ses composantes sont les variations de chaque coordonnée, arrivée moins départ, chacune avec son signe.
- Norme : $\lVert \vec{v} \rVert = \sqrt{x^{2} + y^{2}}$, d'après le théorème de Pythagore. Une norme n'est jamais négative, et la racine d'une somme n'est pas la somme des racines.
- Somme : flèches bout à bout, composantes additionnées une par une. Les normes ne s'additionnent que si les flèches ont le même sens.
- Multiplier par $k$ : les deux composantes sont multipliées, la norme par $\lvert k \rvert$. L'opposé $-\vec{v}$ ramène au départ.
- Composition des vitesses : bateau par rapport à la rive = bateau par rapport à l'eau + eau par rapport à la rive.
- Chaque direction se calcule séparément : la durée d'une traversée ne dépend que de la composante en travers ; l'autre donne la dérive.
:::

:::references
- [mit-8-01sc] couvre : les vecteurs, les composantes et la composition des vitesses, dans les leçons de cinématique ; en anglais.
- [cnn-record-atlantique-2020] couvre : le vol New York-Londres de février 2020, sa durée, sa vitesse par rapport au sol et le courant-jet ; en anglais.
- [cambridge-atmosphere-type] couvre : la vitesse du son dans l'air à 15 °C, 340,3 m/s ; en anglais.
- [esa-port-spatial-kourou] couvre : l'élan donné par la rotation de la Terre à un lanceur tiré de Kourou ; en anglais.
- [esa-fiche-iss] couvre : la vitesse de la Station spatiale internationale, 7,6 à 7,7 km/s ; en anglais.
:::
