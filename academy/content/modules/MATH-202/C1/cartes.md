## Deux entrées, un nombre {#S1}

:::mission ref=K01 kp=MATH-202.C1:lire-pente retour=S5 figure=deux-traces titre="Deux tracés pour une cabane"
Une randonneuse est blessée dans une cabane, sur la crête. Le véhicule à chenilles part de la route. La cheffe d'équipe a deux tracés sur sa carte, et une minute pour choisir.
--- apres ---
La carte est plate, et pourtant tu y lis une montée. Les lignes les plus serrées disent où le véhicule peinera : inutile de regarder la moyenne.
:::

:::predire ref=K02 kp=MATH-202.C1:deux-entrees titre="Combien de temps à pied ?"
L'équipe à pied compte autrement : la distance coûte du temps, la montée aussi. Parie d'abord, calcule ensuite.
--- apres ---
La durée dépend de **deux** nombres. Regarder un seul des deux trompe. C'est tout le sujet du chapitre.
:::

:::carte ref=K03/1 kp=MATH-202.C1:deux-entrees lire=def-fonction titre="Le mot : fonction de deux variables"
Une **fonction de deux variables** prend un couple $(x \,; y)$ et rend **un seul** nombre, $f(x \,; y)$. L'ordre du couple compte. Beaucoup de livres écrivent $f(x, y)$, avec une virgule.
:::

:::manipuler modele=fonction famille=trinome a=-1 b=2 b_min=0 b_max=8 b_pas=1 c=5 x_min=0 x_max=8 y_min=-6 y_max=22 sans=racines,delta masquer=sommet ref=K04 kp=MATH-202.C1:deux-entrees titre="Bloquer une entrée"
$f(x \,; y) = -x^2 + xy + 5$. Le curseur $b$ est la valeur **bloquée** de $y$. Il reste une courbe en $x$, comme tu en connais : une **coupe**.
--- apres ---
Bloquer une entrée ramène à une fonction d'une seule variable. Tu sais déjà l'étudier. Cette astuce servira partout.
:::

:::predire ref=K05 kp=MATH-202.C1:domaine titre="Une valeur permise ?"
Sous une racine carrée, pas de nombre négatif. Mais ici, deux lettres se partagent la place.
--- apres ---
On ne peut plus juger $x$ tout seul. Ce qui est permis, ce sont des **couples**, donc des points de la feuille.
:::

:::carte ref=K06/1 kp=MATH-202.C1:domaine lire=def-domaine titre="Le mot : domaine"
Le **domaine** de $f$ est l'ensemble des points $(x \,; y)$ où la formule se calcule. Avec une seule variable, c'était un morceau de droite. Avec deux, c'est une **surface** de la feuille.
:::

:::classer ref=K07 kp=MATH-202.C1:domaine titre="Dedans, au bord, dehors"
Trois points à placer. Un seul calcul suffit pour chacun.
:::

:::piege ref=K08 kp=MATH-202.C1:domaine confiance=oui titre="Diviser par zéro"
Cette fois, plus de racine. Une division.
--- apres ---
Ce qui est interdit n'est presque jamais un point tout seul. C'est souvent une ligne entière.
:::

:::carte ref=K30 kp=MATH-202.C1:deux-entrees titre="Et avec trois entrées, ou cinq ?"
La valeur d'un panier de cinq titres dépend de cinq prix. Plus de dessin possible. Mais l'astuce tient : on bloque toutes les entrées sauf une, et on retrouve une coupe.
:::

:::recap refs=P1,K03/2 titre="Sans regarder"
:::

## Le relief à plat {#S2}

:::predire ref=K09 kp=MATH-202.C1:ligne-de-niveau titre="Trois marches de cinq heures"
On retourne la question : non plus « combien de temps ? », mais « quelles marches durent autant ? ».
--- apres ---
Beaucoup de couples donnent la même durée. Place ces trois points sur une feuille : ils sont alignés.
:::

:::manipuler modele=fonction famille=affine m=-75 p=600 p_min=600 p_max=2400 p_pas=150 x=8 x_min=0 x_max=20 y_min=0 y_max=2400 sans=racines,formule nom_x="distance, km" nom_y="montée, m" ref=K10 kp=MATH-202.C1:ligne-de-niveau titre="La droite des marches égales"
Chaque droite regroupe **toutes** les marches de même durée. Le réglage $p$ vaut $300$ fois cette durée, en heures.
--- apres ---
Glisser le long de la droite échange de la distance contre de la montée, sans changer la durée.
:::

:::carte ref=K11/1 kp=MATH-202.C1:ligne-de-niveau lire=def-ligne figure=relief-et-carte titre="Le mot : ligne de niveau"
La **ligne de niveau** $k$ rassemble tous les points où $f(x \,; y) = k$. Elle se dessine sur la carte, à plat. Avec plusieurs niveaux, on voit le **relief** sans le construire.
:::

:::estompe ref=K12 kp=MATH-202.C1:ligne-de-niveau montrer=0 titre="Peuvent-elles se croiser ?"
**L'idée** : suppose qu'elles se croisent, et demande l'altitude du point de croisement.
--- etape but="Lire la première ligne" ---
$P$ est sur la ligne $1\,300$ : $f(P) = 1\,300$.
--- etape but="Lire la seconde" ---
$P$ est aussi sur la ligne $1\,320$ : $f(P) = 1\,320$.
--- etape but="Conclure" ---
Une fonction ne donne pas deux nombres pour une entrée. Ce point n'existe pas.
:::

:::piege ref=K13 kp=MATH-202.C1:ligne-de-niveau confiance=oui titre="Où est la hauteur ?"
Le pilote montre un point du doigt et annonce une altitude.
--- apres ---
$x$ et $y$ disent **où** on est. L'altitude, c'est la valeur de $f$. Elle est écrite sur la ligne, pas sur les axes.
:::

:::python kp=MATH-202.C1:ligne-de-niveau titre="Une carte faite de nombres"
```python
for y in [2, 1, 0]:
    print([x*x + y*y for x in range(4)])
```
```sortie
[4, 5, 8, 13]
[1, 2, 5, 10]
[0, 1, 4, 9]
```
--- apres ---
Avant de lire la sortie, cherche où seront les $5$. Relie-les : $(1 \,; 2)$ et $(2 \,; 1)$ sont sur un même cercle, la ligne de niveau $5$.
:::

:::pont ref=K14 kp=MATH-202.C1:ligne-de-niveau domaine=finance titre="Même prix, contrats différents"
Exemple fictif. Un prix dépend de deux entrées : la durée et le taux. Une ligne de niveau regroupe les contrats qui valent autant.
--- apres ---
Les lignes de niveau sont $rT = $ constante. Deux contrats différents, un même prix : en voyant le prix seul, on ne sait pas lequel on a.
:::

:::recap refs=P2,K06/2 titre="Sans regarder"
:::

## Lire la pente sans calcul {#S3}

:::predire ref=K15 kp=MATH-202.C1:lire-pente figure=relief-et-carte titre="Où est-ce le plus raide ?"
La même colline, vue de côté puis à plat. Une ligne tous les $100$ m.
--- apres ---
**Plus les lignes sont serrées, plus c'est raide.** Tu peux maintenant lire une pente sans le moindre calcul.
:::

:::carte ref=K16/1 kp=MATH-202.C1:lire-pente lire=def-pente titre="La pente, en pour cent"
La pente moyenne entre deux lignes est la hauteur gagnée, divisée par la distance **mesurée sur la carte**. $15$ % veut dire : $15$ m de plus tous les $100$ m avancés.
:::

:::exemple ref=K17 kp=MATH-202.C1:lire-pente pourquoi_apres=2 titre="Le tracé A, au pire endroit"
Distances entre deux lignes : $150$, $140$, $60$, $60$, $60$, $140$, $110$, $80$ m.
--- etape but="La moyenne rassure" ---
$160$ m de montée sur $800$ m : $20$ %.
--- etape but="Chercher le plus serré" ---
Le tronçon le plus court fait $60$ m.
--- etape but="Calculer là" ---
$\frac{20}{60} \approx 33{,}3$ %. Le véhicule s'arrête.
:::

:::estompe ref=K18 kp=MATH-202.C1:lire-pente montrer=1 parties=b,c titre="À toi : le tracé B"
$160$ m de montée sur $930$ m. Distances entre deux lignes : $130$, $120$, $100$, $110$, $120$, $120$, $120$, $110$ m.
--- etape but="La moyenne" ---
$\frac{160}{930} \approx 17{,}2$ %.
--- etape but="Le tronçon le plus serré" ---
$20$ m en $100$ m : $20$ %.
--- etape but="Décider" ---
$20$ % est sous la limite de $30$ % : le véhicule passe.
:::

:::piege ref=K19 kp=MATH-202.C1:lire-pente confiance=oui titre="La plus haute, la plus raide ?"
Deux cartes, même échelle, même écart d'altitude entre les lignes.
--- apres ---
Haut et raide sont deux choses différentes. L'altitude se lit **sur** une ligne, la pente **entre** deux lignes.
:::

:::predire ref=K20 kp=MATH-202.C1:lire-pente titre="Marcher de côté"
Au même endroit, on peut partir dans plusieurs directions.
--- apres ---
Longer une ligne de niveau, c'est rester à plat, même au milieu d'une paroi. La pente dépend donc de la **direction**. Le prochain chapitre part de là.
:::

:::pont ref=K21 kp=MATH-202.C1:lire-pente domaine=physique titre="La carte du temps"
Sur les cartes météo, les lignes ne portent pas des altitudes, mais des pressions. La lecture est la même.
--- apres ---
Lignes serrées : la pression change vite sur une courte distance, et le vent y est en général plus fort.
:::

:::recap refs=P3,K11/2 titre="Sans regarder"
:::

## Sommets, creux, cols, et une déchirure {#S4}

:::predire ref=K22 kp=MATH-202.C1:points-remarquables titre="Une boucle, sans nombre"
On te tend une carte. L'encre des altitudes a coulé.
--- apres ---
Le dessin seul ne suffit pas. Lis **deux** nombres : montent-ils ou descendent-ils vers le centre ?
:::

:::classer ref=K24 kp=MATH-202.C1:points-remarquables figure=boucles-et-col titre="Trois points sur la carte"
A, B et C. Regarde les nombres quand tu t'en approches, puis quand tu t'en éloignes.
:::

:::carte ref=K23/1 kp=MATH-202.C1:points-remarquables lire=def-remarquables titre="Les mots : sommet, creux, col"
Un **sommet** est plus haut que tout ce qui l'entoure. Un **creux** est plus bas. À un **col**, on monte dans certaines directions et on descend dans d'autres. Quand $x$ et $y$ ne se mélangent pas, traite-les un par un.
:::

:::piege ref=K25 kp=MATH-202.C1:points-remarquables confiance=oui titre="Plat sur les deux axes"
Le pilote a vérifié deux directions. Il est sûr de lui.
--- apres ---
Les deux axes ne disent pas tout. Entre eux, il y a toutes les autres directions. C'est **l'erreur** à surveiller dans ce module.
:::

:::predire ref=K26 kp=MATH-202.C1:continuite titre="Un trou dans la carte"
Il manque une valeur en $(0 \,; 0)$. On voudrait la deviner grâce aux points voisins.
--- apres ---
Avec une variable, on arrive par la gauche ou par la droite. Avec deux, il y a une infinité de chemins. Essaie la diagonale.
:::

:::carte ref=K27/1 kp=MATH-202.C1:continuite lire=def-limite titre="Le mot : limite, à deux variables"
$f$ a pour **limite** $\ell$ en $A$ si $f(x \,; y)$ s'approche de $\ell$ dès que $(x \,; y)$ s'approche de $A$, **quel que soit le chemin**. Si $\ell = f(A)$, $f$ est **continue** en $A$. Pour la tester, choisis un chemin et remplace.
:::

:::estompe ref=K28 kp=MATH-202.C1:continuite montrer=0 titre="Prouver qu'il n'y a pas de limite"
**L'idée** : deux chemins, deux valeurs. Une limite n'y survit pas.
--- etape but="Un premier chemin" ---
Sur $y = x$ : $\frac{x^2}{2x^2} = \frac12$.
--- etape but="Un second" ---
Sur l'axe des $x$ : $0$.
--- etape but="Conclure" ---
$\frac12$ et $0$, aussi près qu'on veut de $(0 \,; 0)$ : pas de limite.
:::

:::piege ref=K29 kp=MATH-202.C1:continuite confiance=oui titre="Quatre chemins d'accord"
Deux chemins en désaccord prouvent tout. Et quatre chemins d'accord ?
--- apres ---
Pour prouver qu'une limite existe, il faut une majoration qui marche partout à la fois. Tu en feras une dans les exercices.
:::

:::pont ref=K31 kp=MATH-202.C1:deux-entrees domaine=pro titre="Où placer le poste de secours ?"
Exemple fictif. On trace des lignes d'égale durée autour de chaque site possible.
--- apres ---
Une ligne « $20$ minutes » montre d'un coup qui est couvert et qui ne l'est pas. Une moyenne le cache.
:::

:::travail duree=30 titre="Lire une vraie carte"
Trouve une carte avec des lignes de niveau, en papier ou en ligne. Choisis un sentier d'environ un kilomètre. Cherche l'écart d'altitude entre deux lignes, puis l'endroit le plus raide du sentier.
--- grille ---
- L'écart d'altitude entre deux lignes est écrit.
- Le tronçon le plus serré est repéré.
- Sa pente est calculée en %, avec la distance prise sur la carte.
- Un sommet, un creux ou un col est nommé, avec les nombres qui le prouvent.
--- apres ---
Compare la pente au pire endroit avec la pente moyenne. L'écart surprend souvent.
:::

:::recap refs=P4,K16/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K32 kp=MATH-202.C1:points-remarquables titre="À toi : le minimum sans dériver"
**Par où attaquer** : un carré n'est jamais négatif. Écris $f$ comme une somme de carrés et d'un nombre.
:::

:::carte ref=K33 kp=MATH-202.C1:ligne-de-niveau titre="À toi : deux lignes qui se touchent"
**Par où attaquer** : combien avance-t-on, et combien monte-t-on, en passant de l'une à l'autre ?
:::

:::carte ref=K34 kp=MATH-202.C1:domaine titre="À toi : une zone à mesurer"
**Par où attaquer** : dessine un quart, puis utilise la symétrie.
:::

:::carte ref=K35 kp=MATH-202.C1:ligne-de-niveau titre="À toi : deux fois plus loin"
**Par où attaquer** : des distances égales, ce sont aussi des carrés égaux. Et les carrés n'ont pas de racines.
:::

:::carte ref=K36 kp=MATH-202.C1:continuite confiance=oui titre="À toi : toutes les droites d'accord"
**Par où attaquer** : une droite d'abord. Puis demande-toi quelle courbe rend le bas aussi petit que le haut.
:::
