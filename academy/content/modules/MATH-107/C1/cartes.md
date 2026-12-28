## Viser la Lune {#S1}

:::mission ref=K01 kp=MATH-107.C1:arc retour=S6 titre="Un degré de trop"
Salle de visée. Quelqu'un a cogné le socle du laser. « Ce n'est qu'**un degré**, laisse comme ça. » Rate-t-on la cible de peu ? Donne ta meilleure estimation, même sans méthode sûre : la question reviendra à la fin.
:::

:::predire ref=K02 kp=MATH-107.C1:radian figure=deux-roues titre="Vissés ensemble"
Le disque et la roue sont vissés ensemble : quand l'un tourne, l'autre tourne du même angle. Suis leurs deux bords du doigt, du départ à l'arrivée, puis réponds.
--- apres ---
Le quotient arc ÷ rayon est le même pour les deux. Il ignore la taille de la roue : il ne parle que de l'**angle**. Alors autant mesurer les angles avec lui.
:::

:::carte ref=K03 kp=MATH-107.C1:radian lire=def-radian figure=un-radian titre="Compter un angle en rayons"
Pour mesurer un angle, compte combien de **rayons** tiennent le long de son arc : angle = arc ÷ rayon. L'unité s'appelle le **radian**, noté rad. Quand l'arc est exactement aussi long que le rayon, l'angle vaut $1$ radian.
:::

:::piege ref=K04 kp=MATH-107.C1:radian confiance=oui titre="La ficelle"
--- apres ---
Garde ce repère : $1$ rad $\approx 57{,}3$°. Six rayons ne font donc pas tout à fait le tour : il en manque un petit morceau, et c'est pour cela que $2\pi$ vaut $6{,}28$ et non $6$.
:::

:::exemple ref=K05 kp=MATH-107.C1:radian pourquoi_apres=1 titre="Du degré au radian"
Une caméra doit pivoter de $60$°. Son moteur ne comprend que les radians. Quel nombre lui envoyer ?
--- etape but="Partir du demi-tour" ---
$180$° et $\pi$ rad sont deux noms du même demi-tour.
--- etape but="Prendre la bonne part" ---
$60$° est le tiers de $180$°. On prend donc le tiers de $\pi$.
--- etape but="Écrire sans arrondir" ---
$\dfrac{60}{180} \times \pi = \dfrac{\pi}{3}$ rad.
--- etape but="Contrôler" ---
$\dfrac{\pi}{3} \approx 1{,}05$ : un peu plus d'un radian. Et $60$° dépasse bien, de peu, la mesure d'un radian.
:::

:::estompe ref=K06 kp=MATH-107.C1:radian montrer=0 titre="À trous : la caméra revient"
Même chemin, puis le chemin inverse. Tout part du demi-tour.
--- etape but="Quelle part du demi-tour ?" ---
$\dfrac{135}{180} = \dfrac{3}{4}$, en divisant en haut et en bas par $45$.
--- etape but="Passer en radians" ---
Trois quarts de $\pi$ : $\dfrac{3\pi}{4}$.
--- etape but="Revenir en degrés" ---
$\pi$ rad, c'est $180$° : $\dfrac{2 \times 180}{9} = 40$, donc $40$°.
:::

:::carte ref=K07 kp=MATH-107.C1:radian titre="À toi : cinq angles en désordre"
Deux unités mélangées, aucune calculatrice. Un grand nombre n'est pas toujours un grand angle.
:::

:::carte ref=K08 kp=MATH-107.C1:arc lire=prop-arc titre="De l'angle à la distance"
Un angle, c'est arc ÷ rayon. Lu à l'envers : **arc = rayon × angle**, soit $s = r\theta$. Un rayon, un angle, et tu connais le chemin parcouru, sans dessiner le moindre cercle.
--- apres ---
La formule sort de la définition du radian : elle n'accepte que des radians. Avec des degrés, le résultat est $57$ fois trop grand. Sur un bras de robot, cela saute aux yeux. À la distance de la Lune, beaucoup moins.
:::

:::pont ref=K09 kp=MATH-107.C1:arc domaine=physique titre="Un quart d'heure d'orbite"
Un satellite sur l'orbite de la Station spatiale internationale, à $6\,800$ km du **centre** de la Terre. Cette fois, tu connais la distance, et c'est l'angle que tu cherches.
--- apres ---
Presque un sixième de tour en un quart d'heure : le tour complet prend environ $93$ minutes, et le satellite fait le tour du monde une quinzaine de fois par jour. L'antenne qui le suit n'a pas une seconde à perdre.
:::

:::recap kp=MATH-107.C1:radian refs=P1,P2 titre="Sans regarder"
Deux questions, sans remonter dans la leçon. Ensuite, une autre énigme : tu as tourné, mais **où** es-tu arrivé ?
:::

## Un point sur un cercle {#S2}

:::predire ref=K10 kp=MATH-107.C1:coordonnees titre="La nacelle"
Une grande roue, vue de face. On compte toutes les distances en rayons : la roue a donc un rayon de $1$. Fais un croquis, puis choisis.
--- apres ---
Aucun triangle rectangle n'a un angle de $120$° : « adjacent sur hypoténuse » ne peut rien dire ici. Pourtant la nacelle est bien quelque part, et deux nombres suffisent à dire où.
:::

:::carte ref=K11 kp=MATH-107.C1:coordonnees lire=def-cercle figure=cercle titre="Le cosinus est une adresse"
Le **cercle trigonométrique** a pour centre $(0 ; 0)$ et pour rayon $1$. Pars de $(1 ; 0)$, tourne de $\theta$ vers la gauche. Tu arrives en $M(\theta) = (\cos\theta ; \sin\theta)$ : le cosinus d'abord, à l'horizontale, puis le sinus, à la verticale. Cela vaut pour **tout** angle.
--- apres ---
Pour un angle aigu, ce sont les nombres du collège, dans un triangle d'hypoténuse $1$. Si tu as déjà vu le cosinus comme l'ombre d'une flèche, c'est encore le même. Un angle négatif tourne vers la droite.
:::

:::manipuler modele=vecteurs ax=1 ax_min=-1 ax_max=1 ax_pas=0.2 ay=0 ay_min=-1 ay_max=1 ay_pas=0.2 x_min=-1.5 x_max=1.5 y_min=-1.5 y_max=1.5 nom_a=M ref=K12 kp=MATH-107.C1:coordonnees titre="Une coordonnée choisie, l'autre suit"
Amène la première coordonnée sur $-0{,}6$. Puis lève la flèche jusqu'à ce que sa longueur (la « norme » du tableau) soit exactement $1$ : elle touche le cercle.
--- apres ---
Une coordonnée fixée, et l'autre n'a presque plus le choix. Derrière, il y a un triangle rectangle et une égalité que tu connais depuis longtemps.
:::

:::carte ref=K13 kp=MATH-107.C1:coordonnees lire=prop-pythagore titre="Pythagore, sur le cercle"
Du centre à $M$, puis de $M$ à l'axe : un triangle rectangle d'hypoténuse $1$. Donc, pour tout $\theta$ :
$$\cos^2\theta + \sin^2\theta = 1.$$
$\cos^2\theta$ se lit « cosinus thêta, au carré » : c'est $(\cos\theta)^2$. Connaître le cosinus donne donc le sinus. Enfin, presque.
:::

:::estompe ref=K14 kp=MATH-107.C1:coordonnees montrer=0 titre="À trous : un point en bas"
Trois gestes : l'égalité donne le carré, le dessin donne le signe, la racine finit le travail.
--- etape but="Le carré du sinus" ---
$1 - \left(\dfrac{9}{41}\right)^2 = \dfrac{1\,681 - 81}{1\,681} = \dfrac{1\,600}{1\,681}$.
--- etape but="Le signe" ---
Moitié basse : la seconde coordonnée est négative.
--- etape but="Le sinus" ---
$\sqrt{\dfrac{1\,600}{1\,681}} = \dfrac{40}{41}$, avec le signe moins : $-\dfrac{40}{41}$.
:::

:::classer ref=K15 kp=MATH-107.C1:coordonnees titre="Quatre tirs à l'aveugle"
Des angles en radians, sans aucun $\pi$ pour t'aider. Un quart de tour vaut environ $1{,}57$, un demi-tour $3{,}14$. Où le point s'arrête-t-il ?
:::

:::pont ref=K16 kp=MATH-107.C1:coordonnees domaine=info titre="La main du robot"
Sur un cercle de rayon $r$, tout est agrandi $r$ fois : le point est en $(r\cos\theta ; r\sin\theta)$. Voilà comment un programme sait où se trouve la main d'un robot sans la regarder.
--- apres ---
Un cran du capteur, presque deux millimètres au bout du bras. Pour poser un composant plus finement, il faut un capteur plus précis, ou un bras plus court : $s = r\theta$ ne laisse pas d'autre choix.
:::

:::recap kp=MATH-107.C1:coordonnees refs=P3,K11 titre="Sans regarder"
Deux questions, sans remonter. Ensuite, tu fabriques trois angles avec des ciseaux, et la calculatrice reste dans le sac.
:::

## Les angles que l'on connaît par cœur {#S3}

:::predire ref=K17 kp=MATH-107.C1:valeurs titre="L'échelle des pompiers"
Aucune formule. Imagine seulement l'échelle qui se relève, de couchée à debout, et suis la hauteur de son bout.
--- apres ---
L'angle double, la hauteur non. Combien fait-elle, alors, exactement ? Trois angles se calculent à la main, sans calculatrice. Tu vas les fabriquer.
:::

:::estompe ref=K18 kp=MATH-107.C1:valeurs montrer=0 figure=deux-triangles titre="Deux coups de ciseaux"
Rien à réciter. Coupe un carré par sa diagonale, puis un triangle aux trois côtés égaux par le milieu. Pythagore donne les longueurs marquées « ? ».
--- etape but="Le demi-carré" ---
$x^2 + x^2 = 1$, donc $x^2 = \dfrac{1}{2}$ et $x = \dfrac{1}{\sqrt 2} = \dfrac{\sqrt 2}{2}$.
--- etape but="Le petit côté du demi-triangle" ---
On a coupé par le milieu un côté de longueur $1$ : il reste $\dfrac{1}{2}$.
--- etape but="Sa hauteur" ---
$1 - \left(\dfrac{1}{2}\right)^2 = \dfrac{3}{4}$, donc la hauteur vaut $\dfrac{\sqrt 3}{2}$.
:::

:::carte ref=K19 kp=MATH-107.C1:valeurs lire=prop-valeurs titre="Racine de un, de deux, de trois"
Les sinus de $\dfrac{\pi}{6}$, $\dfrac{\pi}{4}$ et $\dfrac{\pi}{3}$ sont $\dfrac{\sqrt 1}{2}$, $\dfrac{\sqrt 2}{2}$ et $\dfrac{\sqrt 3}{2}$. Les cosinus sont la même liste, lue à l'envers. Un trou de mémoire ? Redessine les deux triangles.
--- apres ---
À $60$°, l'échelle de $10$ m monte donc à $10 \times \dfrac{\sqrt 3}{2} \approx 8{,}66$ m : environ $1{,}73$ fois la hauteur atteinte à $30$°, pas le double.
:::

:::carte ref=K20 kp=MATH-107.C1:valeurs titre="À toi : le cerf-volant"
Le fil bien tendu est le rayon d'un grand cercle, et toi tu es au centre. Avant de calculer : laquelle des deux coordonnées est une hauteur ?
:::

:::python kp=MATH-107.C1:valeurs titre="Trois fois le sinus d'un angle droit ?"
```python
import math
a = math.sin(90)
b = math.sin(math.pi / 2)
c = math.sin(math.radians(90))
print(round(b, 3))
print(round(c, 3))
print(a == c)
```
```sortie
1.0
1.0
False
```
--- apres ---
Python compte en radians. Pour lui, $90$ veut dire $90$ radians : quatorze tours, et encore presque un tiers. Il répond donc `0.894`, sans aucun message d'erreur : c'est ce qui rend cette faute dangereuse. `math.radians` convertit les degrés.
:::

:::recap kp=MATH-107.C1:valeurs refs=P4,K13 titre="Sans regarder"
Deux questions, sans remonter. La seconde vient de plus loin. Ensuite, une touche de ta console tombe en panne.
:::

## Tourner sans recalculer {#S4}

:::predire ref=K21 kp=MATH-107.C1:symetries titre="La touche cassée"
Ta console de visée a un défaut : la touche « sin » refuse tout angle au-delà de $90$°. Dessine le point, puis cherche-lui un voisin à la même hauteur.
--- apres ---
Un miroir vaut un calcul. Et il y a plusieurs miroirs : un seul point calculé en donne quatre autres.
:::

:::classer ref=K22 kp=MATH-107.C1:symetries figure=jumeaux titre="Cinq points pour le prix d'un"
Le point plein est $M(\theta)$. Chaque point vide s'en déduit par un seul geste. Pose un doigt sur $M(\theta)$ et fais le trajet.
:::

:::carte ref=K23 kp=MATH-107.C1:symetries lire=prop-symetries titre="Les signes suivent le geste"
Pars de $M(\theta) = (x ; y)$. L'angle $-\theta$ donne $(x ; -y)$. L'angle $\pi - \theta$ donne $(-x ; y)$. L'angle $\pi + \theta$ donne $(-x ; -y)$. N'apprends pas cette liste : refais le geste au doigt, les signes viennent avec.
:::

:::estompe ref=K24 kp=MATH-107.C1:symetries montrer=0 titre="À trous : cinq quarts de π"
Un angle inconnu, c'est souvent un angle connu qui a bougé. Trouve lequel, puis quel geste, puis les signes.
--- etape but="Faire apparaître un angle connu" ---
$\dfrac{5\pi}{4} - \pi = \dfrac{\pi}{4}$.
--- etape but="Nommer le geste" ---
Ajouter $\pi$, c'est faire un demi-tour.
--- etape but="Lire la hauteur" ---
Le demi-tour change les deux signes : $\sin\dfrac{5\pi}{4} = -\sin\dfrac{\pi}{4} = -\dfrac{\sqrt 2}{2}$.
:::

:::predire ref=K25 kp=MATH-107.C1:symetries titre="La caméra tourne d'un quart"
Dessine la direction de départ. Puis fais tourner ta feuille d'un quart de tour **vers la gauche**, et relis les coordonnées.
--- apres ---
Un quart de tour vers la gauche envoie $(x ; y)$ sur $(-y ; x)$. Donc $\cos\left(\theta + \dfrac{\pi}{2}\right) = -\sin\theta$ et $\sin\left(\theta + \dfrac{\pi}{2}\right) = \cos\theta$. Retiens ce geste : dans ce module, il finira par devenir un nombre.
:::

:::piege ref=K26 kp=MATH-107.C1:symetries confiance=oui titre="L'intrus"
--- apres ---
Un demi-tour n'est jamais gratuit : il retourne les deux coordonnées. Un tour entier, lui, ne change rien : $M(\theta + 2\pi) = M(\theta)$. Le prochain chapitre partira de là.
:::

:::recap kp=MATH-107.C1:symetries refs=P5,K08 titre="Sans regarder"
Deux questions, sans remonter. La seconde vient du début du chapitre. Ensuite, un panneau de route que l'on lit souvent mal.
:::

## Une pente, un tout petit angle {#S5}

:::predire ref=K27 kp=MATH-107.C1:petits-angles confiance=oui titre="Descente à 8 %"
Tu as vu ce panneau cent fois. Combien de degrés, à ton avis ? Dessine la route à l'échelle : dix carreaux de long, un peu moins d'un carreau de haut.
--- apres ---
En radians, cet angle vaut environ $0{,}08$ : presque la pente elle-même, $\dfrac{8}{100}$. Ce n'est pas un hasard, et cela va t'épargner beaucoup de calculs.
:::

:::carte ref=K28 kp=MATH-107.C1:petits-angles lire=def-tangente titre="La tangente est une pente"
La droite qui part du centre et passe par $M(\theta)$ monte de $\sin\theta$ quand elle avance de $\cos\theta$. Sa pente s'appelle la **tangente** de $\theta$ :
$$\tan\theta = \dfrac{\sin\theta}{\cos\theta}.$$
Un panneau « $8$ % » annonce une tangente de $0{,}08$.
:::

:::piege ref=K29 kp=MATH-107.C1:petits-angles confiance=oui titre="Et tout droit vers le haut ?"
--- apres ---
$\cos\dfrac{\pi}{2} = 0$, et on ne divise pas par $0$. Une droite verticale n'a pas de pente. Une tangente énorme n'est pas une panne : elle dit que tu vises presque à la verticale.
:::

:::manipuler modele=secante f="sin(x)" a=0 h=1 h_crans=0.05,0.1,0.2,0.3,0.5,1 x_min=0 x_max=2 sans=derivee ref=K30 kp=MATH-107.C1:petits-angles titre="Se passer du sinus"
La pente entre les deux points (« taux d'accroissement », sous la courbe) vaut $\dfrac{\sin h}{h}$. Tant qu'elle reste au-dessus de $0{,}99$, remplacer $\sin h$ par $h$ coûte moins de $1$ %. Rapproche les points.
--- apres ---
Une fraction de radian, et la touche « sin » devient presque inutile. Mais pourquoi l'arc et la hauteur se confondent-ils ? Une image le montre.
:::

:::carte ref=K31 kp=MATH-107.C1:petits-angles lire=prop-petits-angles figure=trois-surfaces titre="Un angle pris en tenaille"
Le petit triangle, la part de disque, le grand triangle : chacun contient le précédent. Leurs aires sont $\dfrac{\sin\theta}{2}$, $\dfrac{\theta}{2}$ et $\dfrac{\tan\theta}{2}$. Donc $\sin\theta < \theta < \tan\theta$. Quand l'angle est petit, les trois se confondent : $\sin\theta \approx \theta \approx \tan\theta$.
--- apres ---
Un degré fait $0{,}017$ rad : à $100$ m, l'écart est de $1{,}7$ m. Voilà une règle de tireur. Elle ne vaut qu'**en radians** : la part de disque est la fraction $\dfrac{\theta}{2\pi}$ du disque, dont l'aire est $\pi$, et cela suppose l'angle en radians.
:::

:::pont ref=K32 kp=MATH-107.C1:petits-angles domaine=finance titre="La même ruse sur un rendement"
En finance, on remplace souvent un rendement $x$ par $\ln(1 + x)$, son rendement logarithmique : celui-là s'additionne d'un jour à l'autre. Beaucoup confondent les deux. Ont-ils raison ? Mesure.
--- apres ---
$\ln(1 + x) \approx x$ et $\sin\theta \approx \theta$ sont la même idée : de tout près, une courbe se confond avec une droite. Un rendement d'une journée le permet. Celui d'une grande année, non.
:::

:::recap kp=MATH-107.C1:petits-angles refs=P6,K21 titre="Sans regarder"
Deux questions, sans remonter. Ensuite, la dernière salle : une corde, une pièce, un bâton, et la Lune qui attend toujours.
:::

## Comme un quant {#S6}

:::carte ref=K33 kp=MATH-107.C1:arc titre="À toi : une corde autour de la Terre"
Une énigme très connue, parce que l'intuition s'y trompe. Écris d'abord ta première impression. Ensuite seulement, calcule.
--- apres ---
Le rayon de la Terre a disparu du calcul. Quand un nombre énorme ne sert à rien, c'est souvent là que se cachait la question.
:::

:::carte ref=K34 kp=MATH-107.C1:petits-angles titre="À toi : cacher le Soleil avec une pièce"
Un calcul, jamais une expérience : on ne regarde pas le Soleil en face. Deux disques semblent de la même taille quand ils occupent le même angle.
:::

:::carte ref=K35 kp=MATH-107.C1:arc titre="À toi : mesurer la Terre avec un bâton"
Un poteau, une ombre, une distance de marche. L'idée a plus de deux mille ans : elle vient d'Ératosthène. Les nombres sont ici modernes et arrondis.
--- apres ---
Un petit angle mesuré, une distance connue, et un objet trop grand pour être mesuré livre sa taille. Plus loin dans ce module, tu mesureras ainsi la distance de la Lune.
:::

:::carte ref=K36 kp=MATH-107.C1:symetries titre="À toi : quatre sinus, aucune calculatrice"
Des radians, pas des degrés. Ne calcule rien : place les quatre points sur un cercle et compare des hauteurs.
:::

:::carte ref=K37 kp=MATH-107.C1:coordonnees confiance=oui titre="À toi : un produit sans l'angle"
Chercher $\theta$ est possible, mais long. Quelle égalité relie déjà ces deux nombres ?
--- apres ---
Une somme et une somme de carrés donnent le produit. Le même geste reviendra en probabilités, avec la variance d'une somme.
:::
