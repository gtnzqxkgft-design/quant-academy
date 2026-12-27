## Une flèche, deux nombres {#S1}

:::mission ref=K01 kp=PHYS-102.C3:directions-separees retour=S5 titre="Traverser une rivière de 200 m"
Un bateau vise la rive d'en face et le courant l'emporte. La traversée est-elle plus longue, plus courte, ou inchangée ? Choisis une réponse et indique ta confiance : à la fin du chapitre, tu sauras calculer sa durée et l'endroit où il accoste.
--- apres ---
$\dfrac{200}{4} = 50$ s, avec ou sans courant : seule la vitesse en travers fait traverser. Pendant ces $50$ s, le courant emporte le bateau de $3 \times 50 = 150$ m : il accoste $150$ m plus bas. Contrôle : par rapport à la rive, il avance à $5$ m/s et parcourt $\sqrt{200^{2} + 150^{2}} = 250$ m, et $\dfrac{250}{5} = 50$ s.
:::

:::predire ref=K02 kp=PHYS-102.C3:composantes confiance=oui titre="« Je suis à 5 km du phare »"
Le premier chapitre répondait à « où ? », le deuxième à « quand ? ». Un voilier en panne vient de donner sa distance au phare. La vedette de sauvetage démarre : que lui manque-t-il ?
--- apres ---
Une distance ne suffit pas : il faut savoir dans quelle direction partir, et de quel côté. Une flèche qui va du phare au voilier donne tout à la fois.
:::

:::carte kp=PHYS-102.C3:composantes lire=def-vecteur ref=K45 titre="Une flèche, trois informations"
Un vecteur est une flèche. Il dit trois choses : sa direction (la droite qui la porte), son sens (le côté où elle pointe) et sa longueur. On le note $\vec{d}$. L'endroit où tu dessines la flèche ne compte pas : même direction, même sens, même longueur, c'est le même vecteur.
:::

:::carte kp=PHYS-102.C3:composantes lire=def-composantes figure=composantes titre="Deux nombres pour une flèche"
Un vecteur déplacement va du départ à l'arrivée. Ses composantes sont les variations de chaque coordonnée, arrivée moins départ : $\vec{d} \, {(x_2 - x_1 \, ; y_2 - y_1)}$. La première compte vers la droite, ou vers l'est ; la seconde vers le haut, ou vers le nord. Une composante négative va dans l'autre sens.
:::

:::exemple kp=PHYS-102.C3:composantes ref=K03 pourquoi_apres=1 titre="Du phare au voilier, résolu"
Exemple fictif. Sur une carte en kilomètres, le phare est au point $(7 \, ; 2)$. Le voilier envoie enfin sa position : $(3 \, ; 5)$. Quel déplacement la vedette doit-elle suivre depuis le phare ?
--- etape but="Première composante" ---
Arrivée moins départ : $3 - 7 = -4$.
--- etape but="Seconde composante" ---
$5 - 2 = 3$.
--- etape but="Écrire le vecteur et contrôler" ---
$\vec{d} \, (-4 \, ; 3)$. En partant du phare : $7 - 4 = 3$ et $2 + 3 = 5$, la position du voilier.
:::

:::piege ref=K04 kp=PHYS-102.C3:composantes confiance=oui titre="Dans quel ordre soustraire ?"
--- apres ---
Arrivée moins départ, $x$ puis $y$ : $6 - 1 = 5$ et $2 - 8 = -6$. Le contrôle prend cinq secondes : ajoute le déplacement au point de départ, tu dois tomber sur le point d'arrivée.
:::

:::estompe ref=K05 kp=PHYS-102.C3:composantes montrer=1 parties=b titre="Un rover sur la Lune, avec de l'aide"
Même méthode sur la carte d'une base lunaire. La première composante est calculée ; trouve l'autre.
--- etape but="Première composante" ---
$5 - (-2) = 5 + 2 = 7$ : soustraire un nombre négatif, c'est ajouter.
--- etape but="Seconde composante" ---
$1 - 6 = -5$ : le rover va vers le bas de la carte.
:::

:::carte ref=K06 kp=PHYS-102.C3:composantes titre="À toi, sans aide : un écho radar"
Arrivée moins départ, une composante à la fois, signes compris.
:::

:::pont ref=K07 kp=PHYS-102.C3:composantes domaine=info titre="Chercher un astéroïde dans des pixels"
D'une photo à l'autre, les étoiles restent en place ; un point qui se déplace peut être un astéroïde. Mais dans une image numérique, un des deux axes pointe dans un sens inhabituel.
--- apres ---
Le vecteur est $(-22 \, ; 15)$ : $22$ pixels vers la gauche, $15$ pixels vers le bas, car $y$ augmente vers le bas. Avant de lire un signe, regarde toujours dans quel sens l'axe est orienté.
:::

:::memo ref=K08 kp=PHYS-102.C3:composantes titre="À retenir : l'endroit ne compte pas"
:::

:::recap refs=K06,P1 titre="Sans regarder"
:::

## La longueur de la flèche {#S2}

:::predire ref=K09 kp=PHYS-102.C3:norme confiance=oui titre="Couper à travers champ"
La vedette n'ira pas vers l'ouest puis vers le nord : elle ira droit au but. Quelle distance gagne-t-on en coupant ? Prédis d'abord sur un champ, sans calcul.
--- apres ---
$100$ m, soit $40$ m de moins qu'en suivant les bords. D'où vient ce $100$ ? D'un carré que l'on découpe : tu vas le trouver toi-même.
:::

:::carte kp=PHYS-102.C3:norme figure=preuve-pythagore titre="Un carré, quatre triangles"
Un triangle rectangle a un angle droit. Ses deux petits côtés mesurent $a$ et $b$ ; le plus grand, $c$, en face de l'angle droit, s'appelle l'hypoténuse. Dessine un carré de côté $a + b$ et place une copie du triangle dans chaque coin : au milieu, il reste un carré de côté $c$.
:::

:::estompe ref=K10 kp=PHYS-102.C3:norme montrer=1 parties=b,c titre="Trouve la formule, avec de l'aide"
L'aire du grand carré est la somme des aires de ses morceaux. La sienne est écrite ; trouve les deux autres.
--- etape but="Le grand carré" ---
Son côté mesure $a + b$ : son aire est $(a + b)^{2}$. Tu la développeras à la dernière étape.
--- etape but="Les quatre triangles" ---
Un triangle : $\dfrac{ab}{2}$. Les quatre : $4 \times \dfrac{ab}{2} = 2ab$.
--- etape but="Le carré du milieu" ---
Avec l'identité remarquable du module d'algèbre, $(a + b)^{2} - 2ab = a^{2} + 2ab + b^{2} - 2ab = a^{2} + b^{2}$. Ce carré a pour côté $c$ : son aire vaut aussi $c^{2}$.
:::

:::carte ref=K11 kp=PHYS-102.C3:norme lire=prop-pythagore titre="Le théorème de Pythagore"
Tu viens de le démontrer : dans un triangle rectangle, $c^{2} = a^{2} + b^{2}$, où $c$ est l'hypoténuse. Avant de l'écrire, repère toujours le côté en face de l'angle droit : c'est le plus long.
:::

:::carte kp=PHYS-102.C3:norme lire=prop-norme titre="La norme d'un vecteur"
Une flèche et ses deux composantes forment un triangle rectangle, dont la flèche est l'hypoténuse. Sa longueur, appelée norme, vaut donc $\lVert \vec{v} \rVert = \sqrt{x^{2} + y^{2}}$. Une norme n'est jamais négative, et elle a une unité : des mètres pour un déplacement, des m/s pour une vitesse.
:::

:::manipuler modele=vecteurs ref=K12 kp=PHYS-102.C3:norme titre="Une flèche de longueur 5" ax=4 ay=0 ay_min=0 ay_max=6 ay_pas=0.5 x_min=-1 x_max=7 y_min=-1 y_max=7
La première composante est bloquée à $4$. Fais monter la seconde jusqu'à ce que la norme affiche exactement $5$.
--- apres ---
$4^{2} + 3^{2} = 16 + 9 = 25$, et $\sqrt{25} = 5$. Le calcul évite de tâtonner : $y^{2} = 5^{2} - 4^{2} = 9$. Connaître la norme et une composante donne la taille de l'autre.
:::

:::exemple kp=PHYS-102.C3:norme ref=K13 pourquoi_apres=3 titre="Un parapente vu d'en haut, résolu"
Exemple fictif. Vu d'en haut, un parapente s'est déplacé de $(-12 \, ; 9)$, en kilomètres. À quelle distance est-il de son départ, à vol d'oiseau ?
--- etape but="Élever au carré, signe compris" ---
$(-12)^{2} = 144$ et $9^{2} = 81$.
--- etape but="Additionner" ---
$144 + 81 = 225$.
--- etape but="Prendre la racine" ---
$\sqrt{225} = 15$ km.
--- etape but="Contrôler" ---
$15$ est plus grand que $12$ et plus petit que $12 + 9 = 21$ : c'est plausible.
:::

:::piege ref=K14 kp=PHYS-102.C3:norme confiance=oui titre="Avec une composante négative"
--- apres ---
$\sqrt{15^{2} + (-8)^{2}} = \sqrt{225 + 64} = \sqrt{289} = 17$. La racine d'une somme n'est pas la somme des racines : $15 + 8 = 23$ serait la longueur du détour.
:::

:::estompe ref=K15 kp=PHYS-102.C3:norme montrer=1 parties=b,c titre="Jusqu'au cratère, avec de l'aide"
Deux points sur une carte, une seule distance : d'abord les composantes, ensuite la norme. Termine.
--- etape but="Première composante" ---
$5 - (-3) = 8$ km.
--- etape but="Seconde composante" ---
$-8 - 7 = -15$ km.
--- etape but="Norme" ---
$\sqrt{8^{2} + (-15)^{2}} = \sqrt{64 + 225} = \sqrt{289} = 17$ km.
:::

:::carte ref=K16 kp=PHYS-102.C3:norme titre="À toi, sans aide : une tête d'impression"
La plupart des racines ne tombent pas juste. Une calculatrice est permise.
:::

:::python kp=PHYS-102.C3:norme titre="Une fonction qui mesure les flèches"
```python
def norme(x, y):
    return (x ** 2 + y ** 2) ** 0.5

print(norme(-20, 21))
```
```sortie
29.0
```
--- apres ---
$400 + 441 = 841$, et $\sqrt{841} = 29$. Élever à la puissance `0.5`, c'est prendre la racine carrée ; Python écrit alors un nombre à virgule, `29.0`. Le signe de $-20$ disparaît dans `x ** 2`, car `x` contient le nombre avec son signe.
:::

:::pont ref=K17 kp=PHYS-102.C3:norme domaine=ia titre="La distance entre deux mots"
Un modèle de langue range chaque mot dans un vecteur, et les mots de sens proche finissent côte à côte. Pour mesurer cette proximité, il suffit de la flèche qui va d'un mot à l'autre.
--- apres ---
De « chat » à « chien », la flèche est $(0{,}5 \, ; -1{,}2)$, de norme $\sqrt{0{,}25 + 1{,}44} = 1{,}3$. Avec « fusée » au point $(-2{,}6 \, ; -1{,}9)$, la distance à « chat » serait d'environ $4{,}7$. En vrai, chaque mot a des centaines ou des milliers de composantes ; la formule reste la même.
:::

:::memo ref=K18 kp=PHYS-102.C3:norme titre="À retenir : encadrer une norme"
:::

:::recap refs=K16,P2 titre="Sans regarder"
:::

## Mettre des flèches bout à bout {#S3}

:::manipuler modele=vecteurs ref=K19 kp=PHYS-102.C3:somme titre="3 et 4 font-ils toujours 7 ?" ax=3 ay=0 bx=0 by=4 bx_min=-4 bx_max=4 bx_pas=1 by_min=-4 by_max=4 by_pas=1 x_min=-5 x_max=8 y_min=-5 y_max=5
Garde pour $\vec{b}$ une longueur de $4$ : place-le vers la droite, vers le haut, puis vers la gauche. À chaque fois, lis la norme de la somme.
--- apres ---
Même sens : $3 + 4 = 7$. À angle droit : $5$. Sens opposés : $4 - 3 = 1$. Les autres directions donnent toutes les valeurs entre les deux. Les longueurs ne suffisent pas : pour additionner, il faut les composantes.
:::

:::carte kp=PHYS-102.C3:somme lire=prop-somme figure=somme titre="Bout à bout"
Pour additionner deux vecteurs, place le départ du second au bout du premier. La somme va du tout premier départ à la dernière arrivée. Par le calcul, les composantes s'additionnent une par une : $(4 \, ; 1) + (-1 \, ; 3) = (3 \, ; 4)$. Pour deux déplacements qui s'enchaînent, c'est le déplacement total.
:::

:::exemple kp=PHYS-102.C3:somme ref=K20 pourquoi_apres=3 titre="Deux étapes sur la glace, résolu"
Exemple fictif. Une expédition polaire marche selon $(6 \, ; -2)$, puis selon $(-14 \, ; 17)$, en kilomètres. À quelle distance de son départ finit-elle ?
--- etape but="Additionner les premières composantes" ---
$6 + (-14) = -8$.
--- etape but="Additionner les secondes composantes" ---
$-2 + 17 = 15$. Déplacement total : $(-8 \, ; 15)$.
--- etape but="Prendre la norme du total" ---
$\sqrt{(-8)^{2} + 15^{2}} = \sqrt{64 + 225} = 17$ km.
:::

:::piege ref=K21 kp=PHYS-102.C3:somme confiance=oui titre="Une promenade à angle droit"
--- apres ---
$(9 \, ; 0) + (0 \, ; 12) = (9 \, ; 12)$, de norme $\sqrt{81 + 144} = 15$ km. Les $21$ km sont la distance parcourue par le cheval ; les $15$ km, la distance à vol d'oiseau.
:::

:::estompe ref=K22 kp=PHYS-102.C3:somme montrer=1 parties=b,c titre="Une fourmi sur la nappe, avec de l'aide"
Deux déplacements bout à bout. La première composante du total est calculée ; termine.
--- etape but="Première composante du total" ---
$14 + 10 = 24$ cm.
--- etape but="Seconde composante du total" ---
$3 + (-10) = -7$ cm.
--- etape but="Distance au départ" ---
$\sqrt{24^{2} + (-7)^{2}} = \sqrt{576 + 49} = \sqrt{625} = 25$ cm.
:::

:::carte ref=K23 kp=PHYS-102.C3:somme titre="À toi, sans aide : le retour à la ruche"
Après deux vols en zigzag, une abeille rentre en ligne droite.
:::

:::carte kp=PHYS-102.C3:multiple lire=def-multiple titre="Allonger, retourner"
Multiplier un vecteur par un nombre $k$, c'est multiplier ses deux composantes par $k$. Avec $k = 2$, la flèche garde son sens et double de longueur. Avec $k = -2$, elle double aussi, mais elle se retourne. Le vecteur $-\vec{v}$ s'appelle l'opposé de $\vec{v}$ : même longueur, sens contraire.
:::

:::carte ref=K24 kp=PHYS-102.C3:multiple titre="Vitesse fois durée, en deux dimensions"
Une vitesse constante est un vecteur, elle aussi : ses composantes disent de combien on avance chaque seconde sur chaque axe.
:::

:::piege ref=K25 kp=PHYS-102.C3:multiple confiance=oui titre="Multiplier par un nombre négatif"
--- apres ---
Les composantes sont multipliées par $-3$, leurs carrés par $9$, et la racine par $3$ : la norme vaut $3 \times 5 = 15$. Le signe moins retourne la flèche ; il ne rend jamais une longueur négative.
:::

:::estompe ref=K26 kp=PHYS-102.C3:multiple montrer=1 parties=c,d titre="Rentrer au port, avec de l'aide"
Un voilier de course a fait deux étapes. Le total est calculé ; trouve le déplacement qui le ramène tout droit au port.
--- etape but="Déplacement total" ---
$(4 - 9 \, ; 7 - 3) = (-5 \, ; 4)$.
--- etape but="Revenir au départ" ---
Il faut l'opposé du total : $(5 \, ; -4)$. Contrôle : $(-5 \, ; 4) + (5 \, ; -4) = (0 \, ; 0)$.
:::

:::pont ref=K27 kp=PHYS-102.C3:norme domaine=finance titre="Deux risques, une hypoténuse"
Deux placements sont indépendants quand l'un ne dit rien de l'autre. Une mauvaise année du premier est alors parfois compensée par une bonne année du second : leurs écarts se combinent comme deux flèches à angle droit.
--- apres ---
$\sqrt{6^{2} + 8^{2}} = 10$ €, et non $14$ € : c'est l'idée de la diversification. S'ils bougeaient toujours ensemble, on aurait bien $14$ €. La raison viendra avec les probabilités. Des placements réels sont rarement tout à fait indépendants, surtout pendant une crise.
:::

:::memo ref=K28 kp=PHYS-102.C3:somme titre="À retenir : une somme nulle"
:::

:::recap refs=K23,P3 titre="Sans regarder"
:::

## Composer des vitesses {#S4}

:::predire ref=K29 kp=PHYS-102.C3:composition-vitesses confiance=oui titre="Plus vite que le son ?"
New York-Londres en 4 h 56 min : un avion de ligne ordinaire, une nuit de février 2020. Prédis, puis indique ta confiance.
--- apres ---
Le mur du son se franchit par rapport à l'air. Cette nuit-là, l'air lui-même filait vers l'Europe, poussé par le courant-jet. Il reste à savoir comment combiner les deux mouvements.
:::

:::carte kp=PHYS-102.C3:composition-vitesses lire=prop-composition titre="Une chaîne de vitesses"
La vitesse d'un bateau par rapport à la rive est une somme de vecteurs : $\vec{v}_{\text{bateau/rive}} = \vec{v}_{\text{bateau/eau}} + \vec{v}_{\text{eau/rive}}$. Lis les indices comme une chaîne : l'eau, au milieu, disparaît. Un avion fait pareil avec l'air et le sol. Vérifie que toutes les vitesses ont la même unité.
:::

:::exemple kp=PHYS-102.C3:composition-vitesses ref=K30 pourquoi_apres=2 titre="Un dirigeable dans le vent, résolu"
Exemple fictif. Un dirigeable avance vers l'est à $20$ m/s par rapport à l'air. Le vent est $(-5 \, ; 8)$ m/s. À quelle vitesse avance-t-il par rapport au sol ?
--- etape but="Écrire les deux vitesses" ---
Dirigeable par rapport à l'air : $(20 \, ; 0)$. Air par rapport au sol, c'est le vent : $(-5 \, ; 8)$.
--- etape but="Additionner les composantes" ---
$(20 - 5 \, ; 0 + 8) = (15 \, ; 8)$ m/s.
--- etape but="Valeur de la vitesse" ---
C'est la norme : $\sqrt{15^{2} + 8^{2}} = \sqrt{289} = 17$ m/s.
:::

:::piege ref=K31 kp=PHYS-102.C3:composition-vitesses confiance=oui titre="Un vent de côté"
--- apres ---
$(0 \, ; 24) + (7 \, ; 0) = (7 \, ; 24)$, de norme $\sqrt{49 + 576} = 25$ m/s. Un vent de côté ajoute peu à la vitesse : $1$ m/s ici. Mais il fait dévier l'hélicoptère de $7$ m vers l'est chaque seconde.
:::

:::pont ref=K32 kp=PHYS-102.C3:composition-vitesses domaine=physique titre="Le Boeing et le courant-jet"
Retour au vol New York-Londres. Le vent et l'avion vont dans la même direction et dans le même sens : une seule composante suffit.
--- apres ---
Environ $970$ km/h, bien moins que le son : l'avion n'a pas franchi le mur. C'est un ordre de grandeur, car le vent et l'avion n'ont peut-être pas atteint leur maximum en même temps. Face au même vent, il ne ferait que $970 - 320 = 650$ km/h par rapport au sol.
:::

:::estompe ref=K33 kp=PHYS-102.C3:composition-vitesses montrer=1 parties=b,c titre="Un paramoteur, avec de l'aide"
La vitesse par rapport au sol est la somme de deux vecteurs. Une composante est faite ; termine.
--- etape but="Première composante" ---
$-12 + 4 = -8$ m/s.
--- etape but="Seconde composante" ---
$3 + 3 = 6$ m/s.
--- etape but="Valeur de la vitesse" ---
$\sqrt{(-8)^{2} + 6^{2}} = \sqrt{64 + 36} = 10$ m/s.
:::

:::carte ref=K34 kp=PHYS-102.C3:composition-vitesses titre="À toi, sans aide : mesurer le vent"
Cette fois, tu connais la somme et l'un des deux termes. Écris la chaîne, puis isole le vent.
:::

:::pont ref=K35 kp=PHYS-102.C3:composition-vitesses domaine=physique titre="Pourquoi tirer une fusée vers l'est ?"
Au premier chapitre, assis à l'équateur, tu filais vers l'est à environ $460$ m/s sans rien sentir. Une fusée sur son pas de tir aussi.
--- apres ---
Vers l'est : $7\,700 - 460 = 7\,240$ m/s à fournir. Vers l'ouest : $7\,700 + 460 = 8\,160$ m/s. L'écart est de $920$ m/s, deux fois l'élan de la Terre. C'est un ordre de grandeur : trajectoire dans le plan de l'équateur, sans pertes dues à l'air ni à la pesanteur.
:::

:::memo ref=K36 kp=PHYS-102.C3:composition-vitesses titre="À retenir : la chaîne"
:::

:::recap refs=K34,P4 titre="Sans regarder"
:::

## Chaque direction vit sa vie {#S5}

:::predire ref=K37 kp=PHYS-102.C3:directions-separees confiance=oui titre="Deux planeurs, une vallée"
L'un va plus vite, l'autre a moins de chemin à faire. Prédis, puis indique ta confiance.
--- apres ---
Dans le vent, le planeur va plus vite par rapport au sol, mais il parcourt plus de chemin, exactement dans la même proportion. Le vent souffle le long de la vallée : il n'ajoute rien à l'avancée en travers.
:::

:::carte kp=PHYS-102.C3:directions-separees lire=prop-directions figure=riviere titre="Un axe en travers, un axe le long"
Un mobile part de l'origine à la vitesse constante $(v_x \, ; v_y)$. À l'instant $t$, on a $x = v_x \, t$ et $y = v_y \, t$ : chaque axe a sa formule, sans l'autre composante. L'axe en travers donne la durée de la traversée. L'axe le long du courant donne la dérive.
:::

:::exemple kp=PHYS-102.C3:directions-separees ref=K38 pourquoi_apres=2 titre="Le planeur dans le vent, résolu"
Exemple fictif. Une vallée mesure $3\,000$ m de large. Un planeur pointe droit en face à $30$ m/s par rapport à l'air ; le vent souffle le long de la vallée à $12$ m/s. Durée et dérive ?
--- etape but="Vitesse par rapport au sol" ---
Le long de la vallée : $12$ m/s. En travers : $30$ m/s.
--- etape but="Durée, avec l'axe en travers" ---
$\dfrac{3\,000}{30} = 100$ s.
--- etape but="Dérive, avec l'axe le long" ---
$12 \times 100 = 1\,200$ m.
:::

:::piege ref=K39 kp=PHYS-102.C3:directions-separees confiance=oui titre="Au-dessus d'un canyon"
--- apres ---
$\dfrac{600}{15} = 40$ s. La vitesse totale, $\sqrt{15^{2} + 8^{2}} = 17$ m/s, est bien celle du drone par rapport au sol, mais elle est de biais : elle sert à parcourir la diagonale, pas la largeur.
:::

:::estompe ref=K40 kp=PHYS-102.C3:directions-separees montrer=1 parties=b titre="Une loutre en mer, avec de l'aide"
La durée est calculée sur l'axe en travers. Termine avec l'autre axe.
--- etape but="Durée de la traversée" ---
$\dfrac{90}{1{,}5} = 60$ s.
--- etape but="Dérive" ---
$0{,}4 \times 60 = 24$ m.
:::

:::manipuler modele=vecteurs ref=K41 kp=PHYS-102.C3:directions-separees titre="Aller tout droit malgré le courant" ax=2 ay=0 bx=0 by=3 bx_min=-4 bx_max=4 bx_pas=1 x_min=-4 x_max=6 y_min=-3 y_max=5 unite_x="m/s" nom_a=courant nom_b=bateau
Le courant pousse vers la droite. Règle la composante horizontale du bateau pour que la somme pointe tout droit vers le haut.
--- apres ---
$-2 + 2 = 0$ : le bateau pointe un peu vers l'ouest, et il avance pourtant plein nord. Remarque sa propre norme : elle est passée de $3$ à $\sqrt{13} \approx 3{,}6$ m/s. Si son moteur ne peut pas en donner autant, il faut faire un choix.
:::

:::carte ref=K42 kp=PHYS-102.C3:directions-separees titre="À toi, sans aide : corriger le cap"
Le moteur fixe la norme de la vitesse par rapport à l'eau. Une composante sert à annuler le courant ; ce qui reste sert à avancer.
:::

:::python kp=PHYS-102.C3:directions-separees titre="Cinq secondes sur la rivière"
```python
x = 0
y = 0
for k in range(5):
    x = x + 3
    y = y + 4
print(x, y)
```
```sortie
15 20
```
--- apres ---
`range(5)` fait cinq tours, un par seconde. La ligne de `y` ne lit jamais `x` : enlever le courant changerait `x`, pas `y`. Cette boucle reviendra au dernier chapitre du module, pour simuler une chute.
:::

:::memo ref=K43 kp=PHYS-102.C3:directions-separees titre="À retenir : par quoi diviser ?"
:::

:::recap refs=K42,P5 titre="Sans regarder"
:::

:::classer ref=K44 kp=PHYS-102.C3:multiple titre="Quel outil ?"
Trois opérations du chapitre, trois besoins différents.
:::

:::recap refs=K06,K16,K23,K34 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs, une par grande idée : décrire une flèche, la mesurer, en additionner deux, composer des vitesses.
:::
