## Une distance et un angle {#S1}

:::mission ref=K01 kp=MATH-107.C6:rotation retour=S7 figure=photo titre="La photo penchée"
Atelier d'image. Une photo de drone est penchée : trente degrés à rattraper, et le cadre ne grandira pas. Le repère sera-t-il coupé ? Estime à l'œil, ou tente un calcul. La question reviendra à la fin.
:::

:::predire ref=K02 kp=MATH-107.C6:trigonometrique titre="Ce que dit un radar"
Un radar ne connaît que deux choses : à quelle distance, et dans quelle direction. La carte, elle, veut des kilomètres vers l'est et vers le nord. Fais la traduction.
--- apres ---
Un même point, deux adresses. L'une compte des pas. L'autre dit où regarder et jusqu'où aller. Pour ajouter, la première est commode. Pour multiplier, tu vas voir que la seconde fait presque tout.
:::

:::carte ref=K03 kp=MATH-107.C6:trigonometrique lire=def-trigo figure=deux-adresses titre="Le même nombre, écrit autrement"
Va sur le cercle, dans la direction $\theta$, puis agrandis $r$ fois :
$$z = r(\cos\theta + i\sin\theta).$$
C'est la **forme trigonométrique** de $z$. $r$ est son module, une distance. $\theta$ est son argument, une direction.
:::

:::exemple ref=K04 kp=MATH-107.C6:trigonometrique pourquoi_apres=2 titre="Trouver l'angle sans calculatrice"
Dans quelle direction regarde $1 + i\sqrt 3$ ? L'idée : sortir la distance d'un côté, garder la direction de l'autre.
--- etape but="Mesurer la distance" ---
$\sqrt{1^2 + (\sqrt 3)^2} = \sqrt 4 = 2$.
--- etape but="La mettre en facteur" ---
$1 + i\sqrt 3 = 2\left(\dfrac{1}{2} + \dfrac{\sqrt 3}{2}i\right)$.
--- etape but="Reconnaître un point du cercle" ---
Cosinus $\dfrac{1}{2}$, sinus $\dfrac{\sqrt 3}{2}$ : c'est $\dfrac{\pi}{3}$.
--- etape but="Écrire, puis contrôler" ---
$2\left(\cos\dfrac{\pi}{3} + i\sin\dfrac{\pi}{3}\right)$. À $60$°, on est plus haut que loin. Et $\sqrt 3$ dépasse bien $1$.
:::

:::estompe ref=K05 kp=MATH-107.C6:trigonometrique montrer=0 titre="À trous : un point à gauche"
Même chemin. Avant de commencer, fais un croquis : dans quel coin du plan est ce point ?
--- etape but="La distance" ---
$\sqrt{48 + 16} = \sqrt{64} = 8$.
--- etape but="Ce qui reste dans la parenthèse" ---
$-\dfrac{\sqrt 3}{2} + \dfrac{1}{2}i$.
--- etape but="La direction" ---
En haut à gauche, sinus $\dfrac{1}{2}$ : $\pi - \dfrac{\pi}{6} = \dfrac{5\pi}{6}$.
:::

:::piege ref=K06 kp=MATH-107.C6:trigonometrique confiance=oui titre="Un signe moins de trop"
--- apres ---
Une distance négative n'existe pas. Le signe moins n'est pas perdu pour autant : il est devenu un **demi-tour**. Garde cette idée, elle va resservir.
:::

:::pont ref=K07 kp=MATH-107.C6:trigonometrique domaine=info figure=quatre-lettres titre="Un message dans les angles"
Pour envoyer des données, une antenne peut changer la **direction** d'un nombre. Quatre directions, quatre symboles. Le trajet affaiblit et brouille tout. Lis quand même le message.
--- apres ---
Le quatrième nombre est presque quatre fois plus faible que le premier, et il se lit aussi bien : seule la direction compte. Mais si le trajet faisait aussi **tourner** les nombres ? Tu répareras cela dans la prochaine section.
:::

:::recap kp=MATH-107.C6:trigonometrique refs=P1,K02 titre="Sans regarder"
Deux questions, sans remonter. Ensuite : multiplier deux nombres complexes sans rien développer.
:::

## Multiplier, c'est ajouter des angles {#S2}

:::predire ref=K08 kp=MATH-107.C6:produit titre="Étirer et tourner"
Ne cherche ni $a$ ni $b$ : travaille sur la flèche. Un des deux facteurs l'étire, l'autre la tourne.
--- apres ---
La distance a été multipliée, la direction a augmenté. Pour $i$, tu le savais. Et si l'on multiplie par un nombre quelconque ?
:::

:::manipuler modele=matrice a=1 a_min=-2 a_max=2 a_pas=1 b=0 b_min=-2 b_max=2 b_pas=1 c=0 c_min=-2 c_max=2 c_pas=1 d=1 d_min=-2 d_max=2 d_pas=1 sans=aire ref=K09 kp=MATH-107.C6:produit titre="Toute la grille d'un coup"
On multiplie **tous** les points par un même nombre. $e_1$ montre où va $1$, $e_2$ où va $i$. Amène $e_1$ en $1 + i$. Puis règle $e_2$ pour que la grille ait seulement tourné et grandi, sans se tordre.
--- apres ---
La grille a tourné de $45$° et grandi $\sqrt 2$ fois : exactement l'argument et le module de $1 + i$. Un nombre complexe n'est pas seulement une position. C'est une **action** : tourner et agrandir.
:::

:::estompe ref=K10 kp=MATH-107.C6:produit montrer=0 titre="D'où vient la règle"
Deux points du cercle, deux angles. Développe une fois, et regarde bien les deux lignes obtenues : tu les as déjà rencontrées.
--- etape but="La partie réelle" ---
$cp - sq$, car $i^2 = -1$.
--- etape but="La partie imaginaire" ---
$cq + sp$.
--- etape but="Reconnaître" ---
Ce sont les formules d'addition : $\cos(a + b)$ et $\sin(a + b)$.
:::

:::carte ref=K11 kp=MATH-107.C6:produit lire=prop-produit titre="La règle du produit"
Pour **multiplier** : multiplie les modules, **ajoute** les arguments. Pour **diviser** : divise les modules, soustrais les arguments. Aucun développement, aucun $i^2$.
--- apres ---
Pour une **somme**, rien de tel : on ajoute les parties réelles entre elles, et les parties imaginaires entre elles. Chaque écriture a son métier.
:::

:::piege ref=K12 kp=MATH-107.C6:produit confiance=oui titre="Trop tourné ?"
--- apres ---
Après avoir ajouté, compare à $\pi$. Au-delà, retire un **tour entier**, $2\pi$. La direction reste la même, seul son nom change.
:::

:::carte ref=K13 kp=MATH-107.C6:produit titre="À toi : le trajet a tordu le message"
Le trajet fait tout tourner, d'un angle inconnu. Le récepteur a une ruse : on lui envoie d'abord un nombre qu'il connaît déjà.
--- apres ---
Ce nombre convenu d'avance s'appelle un **symbole pilote**. Ton téléphone en reçoit sans arrêt, car le trajet change dès que tu bouges.
:::

:::recap kp=MATH-107.C6:produit refs=P2,K06 titre="Sans regarder"
Deux questions, sans remonter. Ensuite, une ressemblance qui va raccourcir toutes tes écritures.
:::

## Une écriture qui fait le travail {#S3}

:::predire ref=K14 kp=MATH-107.C6:exponentielle titre="Un air de déjà-vu"
Une somme à l'intérieur, un produit à l'extérieur. Parmi tes fonctions, une seule se comporte ainsi. Teste-les sur des petits nombres.
--- apres ---
Mêmes règles, donc même écriture. Au lieu d'apprendre un nouveau calcul, on va réutiliser celui des exposants, que tu connais déjà.
:::

:::carte ref=K15 kp=MATH-107.C6:exponentielle lire=def-expo titre="Un point du cercle en trois signes"
On note $e^{i\theta} = \cos\theta + i\sin\theta$ : le point du cercle d'angle $\theta$. Alors $z = re^{i\theta}$, sa **forme exponentielle**. Ici, c'est une **notation**. On la choisit parce qu'elle suit la règle des exposants : $e^{ia} \times e^{ib} = e^{i(a + b)}$.
--- apres ---
On écrit souvent $e^{i\pi} + 1 = 0$ : cinq nombres célèbres en une ligne. Pour toi, c'est un demi-tour. Le lien profond avec la fonction exponentielle se démontre plus tard, avec des sommes infinies.
:::

:::piege ref=K16 kp=MATH-107.C6:exponentielle confiance=oui titre="Un nombre énorme ?"
--- apres ---
L'exponentielle réelle grandit. Celle-ci **tourne**. Avec un $i$ dans l'exposant, $\theta$ n'est plus une taille : c'est un angle, en radians.
:::

:::python kp=MATH-107.C6:exponentielle titre="Un demi-tour, vu par Python"
```python
import cmath
import math
z = cmath.exp(1j * math.pi)
print(z == -1)
print(round(abs(z + 1), 10))
```
```sortie
False
0.0
```
--- apres ---
Python connaît $\pi$ avec seize chiffres, pas plus : il tombe à $10^{-16}$ de $-1$. Entre nombres à virgule, on ne demande pas « égal ? ». On mesure l'**écart**.
:::

:::piege ref=K17 kp=MATH-107.C6:exponentielle confiance=oui titre="Une somme, cette fois"
--- apres ---
Deux flèches en miroir : les hauteurs s'annulent, le reste s'ajoute. En général, $e^{i\theta} + e^{-i\theta} = 2\cos\theta$. Lue à l'envers, cette ligne remplace un cosinus par deux exponentielles, bien plus faciles à multiplier.
:::

:::recap kp=MATH-107.C6:exponentielle refs=P3,K12 titre="Sans regarder"
Deux questions, sans remonter. Ensuite, retour à l'atelier : il y a une photo à redresser.
:::

## Tourner autour d'un point {#S4}

:::predire ref=K18 kp=MATH-107.C6:rotation titre="Un tiers de quart de tour"
$30$°, c'est trois fois moins que $90$°. Pour vérifier une proposition, demande-toi où elle envoie le point $1$.
--- apres ---
Pour tourner de $\theta$ sans agrandir, on multiplie par $e^{i\theta}$. Un seul nombre, calculé une fois. Ensuite, chaque point de l'image ne coûte plus que quelques multiplications.
:::

:::exemple ref=K19 kp=MATH-107.C6:rotation pourquoi_apres=2 titre="Faire tourner un point"
On tourne $4 + 2i$ de $60$° vers la gauche, autour de $0$. Où arrive-t-il ?
--- etape but="Choisir le nombre qui tourne" ---
$e^{i\pi/3} = \dfrac{1}{2} + \dfrac{\sqrt 3}{2}i$.
--- etape but="Multiplier" ---
$(4 + 2i)\left(\dfrac{1}{2} + \dfrac{\sqrt 3}{2}i\right) = 2 + 2\sqrt 3\,i + i - \sqrt 3$.
--- etape but="Regrouper" ---
$(2 - \sqrt 3) + (1 + 2\sqrt 3)i \approx 0{,}27 + 4{,}46i$.
--- etape but="Contrôler" ---
La distance n'a pas bougé : $0{,}27^2 + 4{,}46^2 \approx 20$, et $4^2 + 2^2 = 20$.
:::

:::estompe ref=K20 kp=MATH-107.C6:rotation montrer=0 titre="À trous : tourner sans sinus"
Certains nombres tournent sans agrandir, et s'écrivent pourtant sans aucune racine. Encore faut-il savoir de combien ils tournent.
--- etape but="Agrandit-il ?" ---
$\sqrt{0{,}64 + 0{,}36} = 1$ : non.
--- etape but="Le point d'arrivée" ---
$(5 + 5i)(0{,}8 + 0{,}6i) = 4 - 3 + (3 + 4)i = 1 + 7i$.
--- etape but="L'angle" ---
Cosinus $0{,}8$, en haut : environ $36{,}9$°.
:::

:::predire ref=K21 kp=MATH-107.C6:rotation figure=punaise titre="La punaise est ailleurs"
Cette fois, la photo ne tourne pas autour de $0$. Pose un doigt sur la punaise et compte les carreaux.
--- apres ---
Tu viens de faire trois gestes : partir de la punaise, tourner le chemin, repartir de la punaise. Écris-les avec des lettres, et tu tiens la formule générale.
:::

:::carte ref=K22 kp=MATH-107.C6:rotation lire=prop-rotation titre="Ramener, tourner, revenir"
Autour du centre $c$, d'un angle $\theta$ :
$$z' = c + e^{i\theta}(z - c).$$
On retire le centre, on tourne, on remet le centre. Contrôle éclair : si $z = c$, la formule rend $c$. Le centre ne bouge pas.
:::

:::pont ref=K23 kp=MATH-107.C6:exponentielle domaine=physique titre="Deux sons, une seule crête"
Un cosinus est la partie réelle d'une flèche qui tourne. Deux sons de même note tournent à la même vitesse : l'angle entre leurs flèches reste fixe. Il suffit donc d'ajouter deux flèches immobiles.
--- apres ---
Un problème d'ondes est devenu une addition. Un casque antibruit repose sur la même idée : il ajoute une seconde flèche, opposée à celle du bruit.
:::

:::recap kp=MATH-107.C6:rotation refs=P4,K11 titre="Sans regarder"
Deux questions, sans remonter. Ensuite, une multiplication, puis la même, puis encore la même. Vingt fois.
:::

## Recommencer n fois {#S5}

:::predire ref=K24 kp=MATH-107.C6:puissances titre="Vingt multiplications, de tête"
Développer remplirait une page. Suis plutôt la flèche : à chaque pas, elle tourne du même angle et s'allonge du même facteur.
--- apres ---
Une puissance vingt, et le résultat est un entier, trouvé en deux lignes : une pour la distance, une pour l'angle.
:::

:::carte ref=K25 kp=MATH-107.C6:puissances lire=prop-puissances titre="La règle des puissances"
$$\left(re^{i\theta}\right)^n = r^n e^{in\theta}.$$
Le module est **élevé à la puissance** $n$. L'angle est **multiplié** par $n$. Deux opérations différentes, faites côte à côte : ne les échange pas.
:::

:::estompe ref=K26 kp=MATH-107.C6:puissances montrer=0 titre="À trous : une puissance sept"
Trois temps : passer à la distance et à l'angle, appliquer la règle, revenir. Au milieu, il y aura des tours de trop.
--- etape but="Module et argument" ---
$\sqrt 2$ et $\dfrac{3\pi}{4}$.
--- etape but="La puissance" ---
$(\sqrt 2)^7 = 8\sqrt 2$ et $\dfrac{21\pi}{4} - 6\pi = -\dfrac{3\pi}{4}$.
--- etape but="Le retour" ---
$8\sqrt 2\left(-\dfrac{\sqrt 2}{2} - \dfrac{\sqrt 2}{2}i\right) = -8 - 8i$.
:::

:::manipuler modele=fonction famille=exponentielle u0=1 taux=-0.1 x=0 x_min=0 x_max=30 x_pas=1 niveau=0.1 lettre=n nom_x=allers-retours nom_y=module masquer=antecedent ref=K27 kp=MATH-107.C6:puissances titre="L'écho qui s'éteint"
Un son rebondit entre deux murs. À chaque aller-retour, il perd $10$ % de sa force, et sa flèche tourne de $30$°. La figure ne montre que le module. Avance pas à pas et guette le passage sous $0{,}1$.
--- apres ---
Dans le plan, le point dessine une spirale qui rentre vers $0$. Le module dit **combien de temps** le son dure, l'argument dit **à quel rythme** il oscille. Deux questions séparées, un seul nombre.
:::

:::classer ref=K28 kp=MATH-107.C6:puissances figure=trois-destins titre="Rentrer, tourner ou s'enfuir"
Trois destins, et un seul nombre décide. Attention : l'œil se trompe facilement.
--- apres ---
Un robot qui tremble, un micro qui siffle, un modèle qui explose : avant tout le reste, on calcule ce module. Au-dessus de $1$, il faut changer les réglages.
:::

:::recap kp=MATH-107.C6:puissances refs=P5,K22 titre="Sans regarder"
Deux questions, sans remonter. La seconde vient de plus loin. Ensuite, la question à l'envers : quel geste, répété, ramène au départ ?
:::

## Revenir au départ {#S6}

:::predire ref=K29 kp=MATH-107.C6:racines-unite titre="Trois gestes identiques"
Il y a plusieurs réponses. Cherche-les toutes avant de valider : le manège peut tourner beaucoup, ou très peu.
--- apres ---
Avec des nombres complexes, ces angles donnent les solutions de $z^3 = 1$. Sur la droite des réels, tu n'en voyais qu'une : $1$. Les autres étaient à côté.
:::

:::carte ref=K30 kp=MATH-107.C6:racines-unite lire=prop-racines figure=polygones titre="Un tour, coupé en parts égales"
Si $z^n = 1$, alors $z$ est à la distance $1$, et $n$ fois son angle fait un nombre entier de tours. Cela donne $n$ solutions : $e^{2ik\pi/n}$, avec $k = 0, 1, \dots, n - 1$. On les appelle les **racines de l'unité**.
:::

:::classer ref=K31 kp=MATH-107.C6:racines-unite titre="Combien de pas pour revenir ?"
Multiplier par l'un de ces nombres, c'est faire un pas sur le cercle. Compte les pas jusqu'au **premier** retour en $1$. Le voyage peut faire plusieurs tours.
--- apres ---
Un angle qui est une fraction de tour, et le point repasse aux mêmes endroits, dans le même ordre. C'est ce que l'on appelle un **cycle**, et sa longueur se lit dans l'angle.
:::

:::estompe ref=K32 kp=MATH-107.C6:racines-unite montrer=0 titre="Pourquoi la somme s'annule"
Avec six points, chaque flèche a son opposée : la somme est nulle. Avec cinq, plus d'opposées. Et pourtant. Une seule idée règle tous les cas : tourner le dessin d'un cran.
--- etape but="Le dernier point" ---
$q^n = e^{2i\pi} = 1$ : il prend la place du premier.
--- etape but="Le dessin n'a pas changé" ---
$qS$ contient les mêmes points que $S$ : $qS = S$.
--- etape but="Conclure" ---
$(q - 1)S = 0$ et $q \neq 1$, donc $S = 0$.
:::

:::pont ref=K33 kp=MATH-107.C6:racines-unite domaine=finance titre="Le rythme caché"
Des ventes, des paiements, des visites : y a-t-il un rythme dessous ? On enroule le calendrier autour d'un cercle, et l'on ajoute des flèches. Bon rythme, elles s'empilent. Mauvais rythme, elles s'annulent.
--- apres ---
Refais ce test pour toutes les périodes : c'est la **transformée de Fourier**, la machine à trouver des rythmes. Elle sert à compresser les sons, à lire des ondes, et à chercher des saisons dans des chiffres.
:::

:::recap kp=MATH-107.C6:racines-unite refs=P6,K25 titre="Sans regarder"
Deux questions, sans remonter. Ensuite, plus de recette annoncée : quatre énigmes, et la photo qui attend.
:::

## Comme un quant {#S7}

:::carte ref=K34 kp=MATH-107.C6:trigonometrique titre="À toi : combien de points sur le cercle ?"
Plus il y a de points, plus chaque envoi porte d'information. Mais plus les voisins se ressemblent. Jusqu'où oser ?
--- apres ---
Quand le réseau est mauvais, ton téléphone revient à peu de points, bien écartés. Quand il est bon, il en serre beaucoup plus.
:::

:::carte ref=K35 kp=MATH-107.C6:puissances titre="À toi : des vagues sans vent"
Aucun choc, aucune saison. Seulement une règle, qui regarde les deux derniers trimestres. Et pourtant, des vagues. De quelle longueur ?
--- apres ---
Un cycle n'a pas besoin d'une cause qui revient. Avant d'expliquer une vague par un événement, demande-toi si la règle du jeu ne la fabrique pas toute seule.
:::

:::carte ref=K36 kp=MATH-107.C6:rotation titre="À toi : deux punaises"
Un quart de tour dans un sens, un quart de tour dans l'autre. On pourrait croire que rien n'a bougé. Prends un papier et essaie.
:::

:::carte ref=K37 kp=MATH-107.C6:racines-unite confiance=oui titre="À toi : toutes les distances d'un coup"
On te demande une formule pour tous les $n$, et tu ne vois rien. C'est normal. Comment commence-t-on, dans ce cas ?
--- apres ---
Essayer petit, deviner, prouver : dans cet ordre. Sans la troisième étape, la deuxième n'est qu'un pari.
:::
