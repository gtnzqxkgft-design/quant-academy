## Tourner deux fois {#S1}

:::mission ref=K01 kp=MATH-107.C4:resultante retour=S4 figure=deux-courants titre="Faut-il jeter ce disjoncteur ?"
Banc d'essai d'un atelier. Deux appareils sont branchés, et le disjoncteur n'a pas coupé. « $3 + 4 = 7$. Il devait couper à $6$. Il est mort, **jette-le**. » Donne ta meilleure estimation. La question reviendra quand tu auras de quoi trancher.
:::

:::predire ref=K02 kp=MATH-107.C4:addition titre="Deux élans de suite"
Un angle, puis un autre à la suite : que devient le cosinus ? Pas de formule. Imagine le point sur le cercle, à $45$°, puis à $75$°, et élimine.
--- apres ---
Ni la somme, ni le produit, ni la moyenne : le cosinus ne se laisse pas faire. Il existe pourtant une règle exacte, et tu vas la construire en déplaçant deux flèches.
:::

:::manipuler modele=combinaison ux=0.8 uy=0.6 vx=-0.6 vy=0.8 wx=0 wy=1 a=1 a_min=-1 a_max=1 a_pas=0.2 b=0 b_min=-1 b_max=1 b_pas=0.2 nom_a=x nom_b=y ref=K03 kp=MATH-107.C4:addition titre="Des axes penchés"
$u$ et $v$ ont pour longueur $1$ et sont à angle droit : deux axes, simplement **penchés**. Règle $x$ et $y$ pour atteindre la cible, tout en haut.
--- apres ---
Tu as suivi une recette : $x$ pas le long de $u$, $y$ pas le long de $v$. Garde cette idée. On peut pencher les axes **sans toucher à la recette** : la même liste de pas mène alors au même endroit du dessin, penché lui aussi.
:::

:::estompe ref=K04 kp=MATH-107.C4:addition montrer=0 figure=tourner titre="On tourne tout, d'un bloc"
Rien à réciter : tu fabriques la formule. Avant, une recette mène au point d'angle $b$ : des pas à droite, puis des pas en haut. Ensuite, on tourne **tout** le dessin de l'angle $a$. Aucune longueur n'a changé.
--- etape but="Où va « en haut » ?" ---
« En haut » reste à un quart de tour, vers la gauche, de « à droite ». Si « à droite » arrive en $(c ; s)$, « en haut » arrive en $(-s ; c)$.
--- etape but="La position horizontale" ---
$p$ pas de longueur horizontale $c$, puis $q$ pas de longueur horizontale $-s$ : $cp - sq$.
--- etape but="La hauteur" ---
$p$ pas qui montent de $s$, puis $q$ pas qui montent de $c$ : $sp + cq$.
:::

:::carte ref=K05 kp=MATH-107.C4:addition lire=prop-addition titre="Deux formules, tous les angles"
Ce point, on l'atteint aussi en tournant de $a + b$. Donc, pour **tous** les angles $a$ et $b$ :
$$\cos(a + b) = \cos a\cos b - \sin a\sin b$$
$$\sin(a + b) = \sin a\cos b + \cos a\sin b$$
Ton dessin ne supposait rien sur leur taille, ni sur leur signe. Alors profites-en.
--- apres ---
Une formule trouvée, une autre offerte : remplacer $b$ par $-b$ suffit. Tu te serviras de celle-ci pour le disjoncteur.
:::

:::exemple ref=K06 kp=MATH-107.C4:addition pourquoi_apres=1 titre="Le rotor, au millième"
Tout à l'heure, tu as éliminé trois réponses fausses. Voici la valeur exacte de $\cos 75^\circ$.
--- etape but="Découper l'angle" ---
$75 = 45 + 30$. En radians : $\dfrac{5\pi}{12} = \dfrac{\pi}{4} + \dfrac{\pi}{6}$.
--- etape but="Écrire la formule" ---
$\cos\dfrac{\pi}{4}\cos\dfrac{\pi}{6} - \sin\dfrac{\pi}{4}\sin\dfrac{\pi}{6}$
--- etape but="Remplacer" ---
$\dfrac{\sqrt 2}{2} \times \dfrac{\sqrt 3}{2} - \dfrac{\sqrt 2}{2} \times \dfrac{1}{2} = \dfrac{\sqrt 6 - \sqrt 2}{4}$
--- etape but="Contrôler" ---
$\dfrac{2{,}449 - 1{,}414}{4} \approx 0{,}259$. Petit et positif : le point est presque en haut, encore un peu à droite.
:::

:::estompe ref=K07 kp=MATH-107.C4:addition montrer=0 titre="À trous : un cran plus loin"
Le rotor dépasse maintenant le quart de tour, et on veut sa **hauteur**. Même chemin : découper, écrire, remplacer.
--- etape but="Découper l'angle" ---
$\dfrac{7\pi}{12} = \dfrac{3\pi}{12} + \dfrac{4\pi}{12} = \dfrac{\pi}{4} + \dfrac{\pi}{3}$.
--- etape but="Appliquer la formule du sinus" ---
$\dfrac{\sqrt 2}{2} \times \dfrac{1}{2} + \dfrac{\sqrt 2}{2} \times \dfrac{\sqrt 3}{2} = \dfrac{\sqrt 2 + \sqrt 6}{4}$, soit environ $0{,}97$.
:::

:::pont ref=K08/1 kp=MATH-107.C4:addition domaine=info figure=bras titre="Où est la pince ?"
Un bras à une articulation, tu sais faire : un cosinus, un sinus. Ajoute un **coude**, et les angles se suivent. Le programme du robot ne connaît que ce que disent ses capteurs.
--- apres ---
Un robot recalcule cela à chaque instant, pour chaque articulation : des rotations mises bout à bout. Un personnage de jeu vidéo aussi, de l'épaule jusqu'au bout des doigts.
:::

:::piege ref=K09 kp=MATH-107.C4:addition confiance=oui titre="Un seul essai"
--- apres ---
Un essai n'est utile que si les deux réponses possibles y donnent des résultats **différents**. Un chercheur choisit ses expériences comme cela. Retiens au passage : le moins est dans le cosinus, qui recule quand l'angle grandit.
:::

:::recap kp=MATH-107.C4:addition refs=P1,K08/2 titre="Sans regarder"
Deux questions, sans remonter. Ensuite, tu choisis $b = a$, et tu découvres pourquoi le nombre écrit sur une prise n'est pas la tension la plus haute.
:::

## Le double {#S2}

:::predire ref=K10/1 kp=MATH-107.C4:duplication titre="Le projecteur se relève"
Doubler l'angle double-t-il le cosinus ? Tu as déjà tout ce qu'il faut : $2a$, c'est $a + a$.
--- apres ---
L'angle a doublé, et le point est passé tout près du haut. Une seule formule, et la voilà qui en donne une nouvelle dès qu'on y met deux fois le même angle.
:::

:::estompe ref=K11 kp=MATH-107.C4:duplication montrer=0 titre="Trois écritures pour une valeur"
Remplace $b$ par $a$ dans tes deux formules, puis chasse le sinus grâce à $c^2 + s^2 = 1$.
--- etape but="La formule de la somme, avec b = a" ---
$\cos 2a = c \times c - s \times s = c^2 - s^2$.
--- etape but="Ne garder que le cosinus" ---
$c^2 - (1 - c^2) = 2c^2 - 1$. La parenthèse change le signe du second $c^2$.
--- etape but="Le sinus du double" ---
$\sin 2a = sc + cs = 2sc$.
:::

:::carte ref=K12/1 kp=MATH-107.C4:duplication lire=prop-duplication titre="Choisir la bonne écriture"
Trois façons d'écrire le même nombre :
$$\cos 2a = \cos^2 a - \sin^2 a$$
$$\cos 2a = 2\cos^2 a - 1$$
$$\cos 2a = 1 - 2\sin^2 a$$
Et pour le sinus : $\sin 2a = 2\sin a\cos a$. Le bon choix dépend de ce que tu connais. Un seul des deux nombres suffit.
:::

:::piege ref=K13/1 kp=MATH-107.C4:duplication confiance=oui titre="Du double à l'angle"
--- apres ---
En doublant l'angle, on perd une information : $a$ et $a + \pi$ ont le même double, à un tour près. En revenant en arrière, il reste donc deux candidats. Seul un dessin, ou l'énoncé, peut trancher.
:::

:::predire ref=K14 kp=MATH-107.C4:duplication figure=carre titre="La moyenne d'une vague au carré"
Le courant d'une prise change de sens sans arrêt : sa moyenne est nulle. Le radiateur chauffe pourtant. Regarde la courbe du **carré**, sans calculer.
--- apres ---
Un carré n'a pas de signe : dans un sens ou dans l'autre, le courant chauffe. Les creux et les bosses ont exactement la même forme, et cette symétrie cache une formule.
:::

:::carte ref=K15/1 kp=MATH-107.C4:duplication lire=prop-carre titre="Le nombre écrit sur la prise"
$\cos 2x = 2\cos^2 x - 1$ donne $\cos^2 x = \dfrac{1 + \cos 2x}{2}$ : une vague autour de $\dfrac{1}{2}$. Un courant chauffe donc autant qu'un courant **constant** égal à crête ÷ $\sqrt 2$. C'est sa **valeur efficace** (*root mean square* : racine de la moyenne des carrés), le nombre écrit sur une prise.
--- apres ---
Un isolant, lui, doit tenir à la crête : environ $41$ % de plus que le nombre écrit. Qui l'oublie choisit un composant trop faible.
:::

:::pont ref=K16/1 kp=MATH-107.C4:duplication domaine=finance titre="La boutique et ses saisons"
Tu connais peut-être l'**écart-type**. Pour une vague, plus besoin d'additionner douze carrés : c'est une vieille connaissance sous un autre nom.
--- apres ---
Un écart-type mesure l'**ampleur**, pas l'incertitude. Ces ventes sont entièrement prévisibles, et leur écart-type n'est pas nul. Avant de parler de risque, on retire donc la saison : ce qui reste peut surprendre.
:::

:::recap kp=MATH-107.C4:duplication refs=P2,K10/2 titre="Sans regarder"
Deux questions, sans remonter. Jusqu'ici, on te donnait l'angle. Ensuite, c'est l'inverse : on te donne le courant, et tu cherches **quand**.
:::

## Retrouver l'instant {#S3}

:::predire ref=K17/1 kp=MATH-107.C4:equation-cos titre="Le jumeau"
Deux points du cercle peuvent partager le même cosinus. Le premier t'est donné. Trouve l'autre avec un croquis.
--- apres ---
Une calculatrice ne donne qu'un seul angle : le premier. Le jumeau, c'est à toi d'aller le chercher. L'oublier est la faute la plus fréquente de ce chapitre.
:::

:::manipuler modele=secante f="10*cos(pi*t/6)" lettre=t a=2 h=1 h_min=1 h_max=22 h_pas=1 x_min=0 x_max=24 sans=derivee unite_x=ms nom_x=temps unite_y=A nom_y=courant ref=K18 kp=MATH-107.C4:intervalle titre="Encore cinq ampères"
Le premier point, $a$, reste à $2$ ms. Le second, $a + h$, vient $h$ millisecondes plus tard. Ne regarde que ces deux points : fais grandir $h$ et note chaque instant où ils sont **à la même hauteur**.
--- apres ---
Deux familles : le courant qui monte à $5$ A, et celui qui y descend. Chacune revient à chaque période. Un technicien qui oublie une famille rate un passage sur deux.
:::

:::carte ref=K19 kp=MATH-107.C4:equation-cos lire=prop-cos figure=verticale titre="Une droite verticale"
Avoir pour cosinus un nombre $k$, c'est être sur cette droite. La touche $\operatorname{arccos}$ (souvent « cos⁻¹ ») rend l'angle du haut, entre $0$ et $\pi$ : appelons-le $\alpha$. Sur $[0 ; 2\pi[$, les solutions de $\cos x = k$ sont $\alpha$ et $2\pi - \alpha$. Regarde bien où passe la droite.
:::

:::estompe ref=K20 kp=MATH-107.C4:equation-cos montrer=0 titre="À trous : du côté gauche"
Un cosinus négatif : la droite passe à gauche du centre. Commence par un croquis, et laisse la calculatrice de côté.
--- etape but="Le point du haut" ---
$\dfrac{\pi}{3}$ a pour cosinus $\dfrac{1}{2}$. Son reflet à gauche est $\pi - \dfrac{\pi}{3} = \dfrac{2\pi}{3}$.
--- etape but="Le point du bas" ---
$2\pi - \dfrac{2\pi}{3} = \dfrac{4\pi}{3}$. Les deux solutions sont $\dfrac{2\pi}{3}$ et $\dfrac{4\pi}{3}$.
:::

:::carte ref=K21/1 kp=MATH-107.C4:equation-cos titre="À toi : un nombre quelconque"
Aucun angle connu, cette fois. Règle la calculatrice en **radians** et contrôle-la d'abord : $\cos\pi$ doit afficher $-1$.
:::

:::predire ref=K22/1 kp=MATH-107.C4:equation-sin titre="Même hauteur"
Autre question, autre jumeau. Ne recopie pas la règle du cosinus : refais le croquis.
--- apres ---
Le cosinus regarde de côté, le sinus regarde la hauteur. Deux regards, deux symétries : un reflet haut-bas pour l'un, gauche-droite pour l'autre.
:::

:::carte ref=K23 kp=MATH-107.C4:equation-sin lire=prop-sin figure=horizontale titre="Une droite horizontale"
Même idée pour $\sin x = k$. La touche $\operatorname{arcsin}$ rend un angle $\alpha$ entre $-\dfrac{\pi}{2}$ et $\dfrac{\pi}{2}$. L'autre point, à la même hauteur, est en $\pi - \alpha$. Si un angle sort de l'intervalle demandé, ajoute un tour : le point ne bouge pas.
:::

:::piege ref=K24 kp=MATH-107.C4:equation-sin confiance=oui titre="Des solutions ont disparu"
--- apres ---
Une division ne prévient pas : elle efface. Le bon réflexe est de tout passer du même côté, puis de **factoriser** : $\sin x\,(2\cos x - 1) = 0$. Un produit nul garde toutes ses solutions.
:::

:::predire ref=K25/1 kp=MATH-107.C4:intervalle titre="Plus vite, plus souvent"
Multiplier $x$ à l'intérieur du cosinus, c'est accélérer la rotation. Compte d'abord les tours.
--- apres ---
Un angle qui va plus vite repasse plus souvent. Avant de chercher les solutions, demande toujours quel trajet fait l'angle **qui est dans le cosinus**.
:::

:::exemple ref=K26 kp=MATH-107.C4:intervalle pourquoi_apres=3 titre="L'intervalle voyage aussi"
Un courant vaut $6\cos\left(\dfrac{\pi t}{12} - \dfrac{\pi}{4}\right)$ ampères, $t$ en millisecondes. Quand vaut-il $3$ A, entre $0$ et $24$ ms ?
--- etape but="Donner un nom à l'angle" ---
$X = \dfrac{\pi t}{12} - \dfrac{\pi}{4}$. L'équation devient $\cos X = \dfrac{1}{2}$.
--- etape but="Suivre X du départ à l'arrivée" ---
À $t = 0$, $X = -\dfrac{\pi}{4}$. À $t = 24$, $X = 2\pi - \dfrac{\pi}{4} = \dfrac{7\pi}{4}$.
--- etape but="Lister les angles de ce trajet" ---
$X = \dfrac{\pi}{3}$ et $X = \dfrac{5\pi}{3}$.
--- etape but="Revenir au temps" ---
$\dfrac{\pi t}{12} = X + \dfrac{\pi}{4}$, donc $t = \dfrac{12}{\pi}X + 3$ : $t = 4 + 3 = 7$ et $t = 20 + 3 = 23$ ms.
--- etape but="Contrôler" ---
À $t = 7$ : $\dfrac{7\pi}{12} - \dfrac{3\pi}{12} = \dfrac{\pi}{3}$, et $6 \times \dfrac{1}{2} = 3$ A.
:::

:::estompe ref=K27 kp=MATH-107.C4:intervalle montrer=0 titre="À trous : parti en avance"
Même méthode, avec un courant déjà en route à $t = 0$, et une valeur négative.
--- etape but="Suivre X jusqu'à l'arrivée" ---
$\dfrac{12\pi}{6} + \dfrac{\pi}{3} = \dfrac{7\pi}{3}$ : $X$ fait un tour entier, de $\dfrac{\pi}{3}$ à $\dfrac{7\pi}{3}$.
--- etape but="Lister, puis revenir au temps" ---
$\cos X = -\dfrac{1}{2}$ pour $X = \dfrac{2\pi}{3}$ et $X = \dfrac{4\pi}{3}$. On retire $\dfrac{\pi}{3}$, on multiplie par $\dfrac{6}{\pi}$ : $t = 2$ et $t = 6$ ms.
:::

:::piege ref=K28 kp=MATH-107.C4:intervalle confiance=oui titre="Le voyant du tableau"
--- apres ---
« La moitié de la hauteur » n'est pas « la moitié du temps ». Une oscillation file au milieu et s'attarde aux extrémités. Un seuil se lit donc **sur le cercle**, jamais à l'œil sur la courbe.
:::

:::recap kp=MATH-107.C4:equation-sin refs=P3,K22/2,K12/2 titre="Sans regarder"
Trois questions, dont une ancienne. Tu sais additionner des angles et retrouver des instants. Le disjoncteur attend toujours sur l'établi : on y retourne.
:::

## Deux courants en un {#S4}

:::predire ref=K29 kp=MATH-107.C4:resultante titre="Trois instants"
Un quart de période de retard transforme un cosinus en sinus. Le total du banc d'essai s'écrit donc avec un seul angle $x$. Regarde ce qu'il vaut à trois moments bien choisis.
--- apres ---
À mi-chemin, le total est plus haut qu'à chacune des deux crêtes. Est-ce le maximum ? Tester un à un tous les instants serait sans fin. Il vaut mieux réunir les deux vagues.
:::

:::estompe ref=K30 kp=MATH-107.C4:resultante montrer=0 titre="À trous : une seule vague"
Entraîne-toi sur une autre somme. L'idée tient en un mot : **reconnaître** la formule de $\cos(a - b)$, à l'envers.
--- etape but="La distance" ---
$R = \sqrt{1 + 3} = 2$.
--- etape but="L'angle" ---
On divise par $2$ : $\left(\dfrac{1}{2} ; \dfrac{\sqrt 3}{2}\right)$. Ce point est sur le cercle, à l'angle $\varphi = \dfrac{\pi}{3}$.
--- etape but="Reconnaître la formule" ---
$2\left(\cos\varphi\cos x + \sin\varphi\sin x\right) = 2\cos(x - \varphi)$ : une vague de crête $2$, en retard de $\dfrac{\pi}{3}$.
:::

:::carte ref=K31/1 kp=MATH-107.C4:resultante lire=prop-resultante figure=point-ab titre="Deux nombres, un point"
$A$ et $B$ sont deux nombres quelconques. Place le point $(A ; B)$ : $R$ est sa distance à l'origine, $\varphi$ son angle. Alors, pour tout $x$ :
$$A\cos x + B\sin x = R\cos(x - \varphi)$$
avec $R = \sqrt{A^2 + B^2}$. Une seule oscillation, de crête $R$. Le signe moins dit : **en retard** de $\varphi$.
--- apres ---
Pythagore, dans une histoire d'électricité. Et une bonne nouvelle : l'angle $\varphi$ ne sert qu'à dire **quand** arrive la crête. Pour savoir si elle est trop haute, $R$ suffit.
:::

:::manipuler modele=vecteurs ax=3 ay=0 bx=0 by=5 bx_min=-5 bx_max=5 bx_pas=1 by_min=-5 by_max=5 by_pas=1 x_min=-3 x_max=9 y_min=-6 y_max=6 nom_a="1er" nom_b="2e" ref=K32 kp=MATH-107.C4:resultante titre="Et si l'on choisit le retard ?"
Une flèche par courant : sa longueur est la crête, sa direction est le retard. La crête du total est la longueur de la somme (la « norme » du tableau). Garde la seconde flèche à une longueur de $5$ et fais-la tourner.
--- apres ---
Avec des cases entières, $(3 ; 4)$ et $(-4 ; 3)$ ont aussi pour longueur $5$. Les crêtes ne s'ajoutent que si les flèches pointent dans la **même direction**. Tout le reste fait moins.
:::

:::python kp=MATH-107.C4:resultante titre="Le retard change tout"
```python
import math
# crêtes : 6 A et 8 A
# d : retard du second (degrés)
for d in [0, 90, 180]:
    r = math.radians(d)
    haut = 0
    for k in range(3600):
        x = math.radians(k/10)
        y = 6*math.cos(x)
        y += 8*math.cos(x - r)
        haut = max(haut, y)
    print(d, round(haut, 2))
```
```sortie
0 14.0
90 10.0
180 2.0
```
--- apres ---
À gauche, le retard ; à droite, la crête du total. De $14$ A à $2$ A, sans toucher aux appareils : seul le retard a changé. Avec $60$ dans la liste, le programme afficherait `12.17`. Il n'a pas besoin de formule : il essaie $3\,600$ instants et garde le plus haut.
:::

:::piege ref=K33 kp=MATH-107.C4:resultante confiance=oui titre="Deux appareils, deux rythmes"
--- apres ---
La formule a deux conditions : **même rythme**, et **un quart de période** d'écart. Quand les rythmes diffèrent, les flèches ne tournent pas ensemble. Elles finissent par s'aligner, et les crêtes s'ajoutent. Lis les conditions avant la formule.
:::

:::pont ref=K34/1 kp=MATH-107.C4:resultante domaine=finance titre="Glaces et manteaux"
Deux saisons décalées dans la même entreprise. La moyenne, elle, s'additionne sans histoire. Et l'ampleur des saisons ?
--- apres ---
Vendre deux produits qui n'ont pas la même saison calme le total. En finance, c'est le même calcul : quand deux placements bougent sans lien entre eux, leurs écarts-types se combinent aussi par Pythagore. On appelle cela la diversification.
:::

:::recap kp=MATH-107.C4:resultante refs=P4,K25/2,K16/2 titre="Sans regarder"
Trois questions, dont deux anciennes. Puis le disjoncteur revient. Cette fois, tu as de quoi répondre à ton collègue.
:::

## Comme un quant {#S5}

:::pont ref=K35/1 kp=MATH-107.C4:equation-sin domaine=physique titre="Tendu ou lobé"
Un entretien commence souvent par une question qui a l'air sans rapport. Celle-ci parle de ballon. Cherche l'équation cachée dessous.
--- apres ---
La plus grande portée est à $45$°, là où les deux angles se rejoignent : $\sin 90^\circ = 1$, la hauteur maximale sur le cercle.
:::

:::carte ref=K36 kp=MATH-107.C4:addition titre="Trois courants, un seul fil de retour"
Beaucoup d'usines reçoivent trois courants décalés, au lieu d'un seul. Un ingénieur voulait savoir quelle épaisseur donner au fil de retour, celui qui ramène la somme.
:::

:::carte ref=K37/1 kp=MATH-107.C4:addition titre="La note qui respire"
Quand un musicien accorde son instrument, il écoute un battement : le son enfle, s'éteint, enfle encore. Écris $440 = 442 - 2$ et $444 = 442 + 2$, et regarde ce que deviennent les deux formules.
:::

:::carte ref=K38/1 kp=MATH-107.C4:resultante titre="Deux solutions, pas une de plus"
On ne te demande pas les solutions, seulement leur nombre. Un bon calcul évite tous les autres.
:::

:::carte ref=K39 kp=MATH-107.C4:duplication titre="Trois cosinus, zéro calculatrice"
Aucun de ces trois cosinus n'a de valeur simple. Leur produit, si. Un grand classique : il ne se calcule pas, il **s'effondre**.
:::
