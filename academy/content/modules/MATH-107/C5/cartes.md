## L'ordre « quart de tour » {#S1}

:::mission ref=K01 kp=MATH-107.C5:quart-de-tour retour=S6 figure=carte-ile titre="La potence a disparu"
Tu débarques avec la carte. Le chêne est là, le pin aussi. La potence, elle, a pourri depuis un siècle : le trésor semble perdu. Donne ta meilleure idée, même sans méthode sûre. La question reviendra à la fin.
:::

:::predire ref=K02 kp=MATH-107.C5:quart-de-tour titre="Demi-tour en deux fois"
Un robot sur des rails, et un seul genre d'ordre. Essaie chaque proposition avant de choisir.
--- apres ---
Sur la droite, c'est impossible : un carré n'est jamais négatif. Beaucoup ont donc écrit « pas de solution ». Mais qui a dit que le robot devait rester sur ses rails ?
:::

:::manipuler modele=vecteurs ax=3 ay=1 bx=1 bx_min=-4 bx_max=4 bx_pas=1 by=1 by_min=-4 by_max=4 by_pas=1 x_min=-4 x_max=4 y_min=-4 y_max=4 nom_a=avant nom_b=après ref=K03 kp=MATH-107.C5:quart-de-tour titre="Quitter la droite"
Le robot a maintenant tout le plan. La flèche « avant » est fixée. Règle la flèche « après » : même longueur (la « norme » du tableau), et un angle bien droit, **vers la gauche**. (La flèche noire est leur somme : laisse-la de côté.)
--- apres ---
$(3 ; 1)$ devient $(-1 ; 3)$. Tu connais ce geste : $(x ; y)$ va en $(-y ; x)$. Refais-le une fois : tu arrives en $(-3 ; -1)$, le demi-tour. Le voilà, l'ordre qui, donné deux fois, vaut « par $-1$ ».
:::

:::carte ref=K04 kp=MATH-107.C5:quart-de-tour lire=def-i titre="Cet ordre s'appelle i"
Donnons-lui un nom d'une lettre : $i$. On écrit $3 + i$ pour « trois pas devant, un pas à gauche », et l'on dit que donner l'ordre $i$, c'est **multiplier par $i$**.
--- apres ---
Donc $i \times i = -1$. Personne ne l'a décrété : deux quarts de tour font un demi-tour. Le nombre qui manquait n'était pas sur la droite, il était à côté.
:::

:::carte ref=K05 kp=MATH-107.C5:calcul lire=def-complexe figure=adresse titre="Une adresse à deux chiffres"
$z = a + bi$ s'appelle un **nombre complexe**. $a$ est sa **partie réelle** : les pas devant. $b$ est sa **partie imaginaire** : les pas à gauche, un nombre réel ordinaire, signe compris. Pour enchaîner deux déplacements, on ajoute devant avec devant, côté avec côté.
:::

:::pont ref=K06 kp=MATH-107.C5:quart-de-tour domaine=info titre="Le programme du robot"
Un robot d'entrepôt retient deux nombres complexes : sa **position** et sa **direction**. Avancer : position + pas × direction. Tourner à gauche : direction × $i$. Exécute son programme.
--- apres ---
Pas de sinus, pas d'arrondi, seulement des entiers : au bout d'un million de virages, la position est encore exacte. Pour un robot qui tourne à angle droit, une multiplication suffit.
:::

:::predire ref=K07 kp=MATH-107.C5:quart-de-tour titre="Le bug"
Ne calcule pas deux mille virages. Compte plutôt jusqu'à revoir la même direction.
--- apres ---
$i$, $-1$, $-i$, $1$, et l'on recommence. Un nombre dont les puissances tournent en rond : voilà pourquoi il sera chez lui partout où quelque chose se répète.
:::

:::recap kp=MATH-107.C5:quart-de-tour refs=P1,K06 titre="Sans regarder"
Deux questions, sans remonter. Ensuite : un seul nombre va tourner **et** agrandir un dessin entier.
:::

## Multiplier, c'est tourner et agrandir {#S2}

:::predire ref=K08 kp=MATH-107.C5:calcul titre="Un ordre en deux morceaux"
« Par $2$ » allonge. « Par $i$ » tourne. Et « par $2 + i$ » ? Deux fois la flèche, plus une fois la flèche tournée. Rien d'autre.
--- apres ---
Un seul nombre, $2 + i$, a fait tourner la flèche et l'a allongée. Avec un autre nombre, un autre angle et une autre taille. Peux-tu retrouver le nombre en voyant seulement le résultat ?
:::

:::manipuler modele=combinaison ux=3 uy=1 vx=-1 vy=3 wx=7 wy=-1 a=0 a_min=-3 a_max=3 a_pas=1 b=0 b_min=-3 b_max=3 b_pas=1 ref=K09 kp=MATH-107.C5:calcul titre="Quel nombre fait ce voyage ?"
$u$ est la flèche $3 + i$. $v$ est la même, tournée d'un quart de tour. Règle $a$ et $b$ pour tomber sur la cible $7 - i$ : le nombre cherché est $a + bi$.
--- apres ---
Tu viens de trouver combien vaut $\dfrac{7 - i}{3 + i}$. C'est une division, faite à la main, avant même d'avoir une règle pour diviser.
:::

:::carte ref=K10 kp=MATH-107.C5:calcul lire=def-produit figure=grille-tournee titre="La règle, sans surprise"
Sur le dessin, tout a été multiplié par $2 + i$. Pour le calcul, distribue comme avec des lettres : quatre produits. Puis remplace $i^2$ par $-1$, et regroupe. Il n'y a pas d'autre règle.
:::

:::exemple ref=K11 kp=MATH-107.C5:calcul pourquoi_apres=2 titre="Un produit avec un signe moins"
On calcule $(4 - i)(2 + 3i)$. Le danger est dans le dernier produit.
--- etape but="Distribuer, sans rien simplifier" ---
$8 + 12i - 2i - 3i^2$. Quatre produits, quatre termes.
--- etape but="Remplacer i²" ---
$-3i^2 = 3$.
--- etape but="Regrouper" ---
Les réels : $8 + 3 = 11$. Les termes en $i$ : $12i - 2i = 10i$. Résultat : $11 + 10i$.
--- etape but="Contrôler" ---
Par la flèche : quatre fois $2 + 3i$, moins une fois la même tournée, $-3 + 2i$. On trouve $8 + 12i + 3 - 2i = 11 + 10i$. Deux chemins, un seul résultat.
:::

:::estompe ref=K12 kp=MATH-107.C5:calcul montrer=0 titre="À trous : un morceau de la carte"
Revoilà l'île. Pour l'instant, la potence est connue. Trois gestes : aller, tourner, marcher.
--- etape but="Le trajet" ---
Arrivée moins départ : $0 - (10 + 20i) = -10 - 20i$.
--- etape but="Le virage à droite" ---
Il défait un virage à gauche : c'est l'ordre $-i$.
--- etape but="Le piquet" ---
$-i \times (-10 - 20i) = 10i + 20i^2 = -20 + 10i$, à partir du chêne, en $0$.
:::

:::piege ref=K13 kp=MATH-107.C5:calcul confiance=oui titre="Le carré trop vite fait"
--- apres ---
Un carré peut maintenant être négatif, ou même ne plus être réel du tout. La règle « un carré est positif » parlait des nombres de la droite, et d'eux seuls.
:::

:::python kp=MATH-107.C5:quart-de-tour titre="Le robot en Python, où i s'écrit 1j"
```python
lieu = 0
cap = 1
for pas in [3, 2, 4]:
    lieu = lieu + pas * cap
    cap = cap * 1j
print(int(lieu.real))
print(int(lieu.imag))
```
```sortie
-1
2
```
--- apres ---
`real` et `imag` sont les deux parties. Pourquoi $j$ ? En électricité, la lettre $i$ est déjà prise par le courant. Change la liste des pas et relance : tu as un simulateur de robot.
:::

:::recap kp=MATH-107.C5:calcul refs=P2,K06 titre="Sans regarder"
Deux questions, sans remonter. Ensuite : tu sais envoyer un ordre. Saurais-tu l'annuler ?
:::

## Diviser, c'est défaire {#S3}

:::predire ref=K14 kp=MATH-107.C5:conjugue titre="Partager par 3 + i"
Un robot a reçu l'ordre « par $3 + i$ » et se retrouve en $10$. D'où venait-il ? Ne devine pas : teste chaque proposition en la multipliant par $3 + i$.
--- apres ---
$3 - i$ a fait disparaître tous les $i$. Même nombre, un seul signe changé : les deux termes croisés s'annulent. Voilà l'outil qui manquait pour diviser.
:::

:::carte ref=K15 kp=MATH-107.C5:conjugue lire=def-conjugue figure=miroir titre="Le reflet"
Le **conjugué** de $z = a + bi$ est $\overline z = a - bi$, lu « z barre » : son reflet dans l'axe horizontal. L'un tourne à gauche, l'autre à droite d'autant. Multiplie-les : que devient le virage ?
--- apres ---
$z\overline z = a^2 + b^2$ : toujours réel, et positif dès que $z$ n'est pas nul. Le carré de la longueur de la flèche vient d'entrer par la fenêtre. Il reviendra.
:::

:::exemple ref=K16 kp=MATH-107.C5:conjugue pourquoi_apres=2 titre="Rendre le bas réel"
On calcule $\dfrac{3 + i}{2 - i}$. Partager par un nombre réel, tu sais faire. Le but est donc de rendre le **bas** réel.
--- etape but="Choisir le bon reflet" ---
C'est le bas qui gêne : son conjugué est $2 + i$.
--- etape but="Multiplier en haut et en bas" ---
$\dfrac{(3 + i)(2 + i)}{(2 - i)(2 + i)}$.
--- etape but="Développer chaque étage" ---
Haut : $6 + 3i + 2i + i^2 = 5 + 5i$. Bas : $2^2 + 1^2 = 5$.
--- etape but="Partager, puis contrôler" ---
$\dfrac{5 + 5i}{5} = 1 + i$. Et $(1 + i)(2 - i) = 2 - i + 2i + 1 = 3 + i$ : c'est juste.
:::

:::estompe ref=K17 kp=MATH-107.C5:conjugue montrer=0 titre="À trous : une division"
Même chemin. À la fin, multiplie ta réponse par $2 + 3i$ : tu sauras seul si elle est juste.
--- etape but="Le reflet du bas" ---
$2 - 3i$.
--- etape but="Le bas devient réel" ---
$(2 + 3i)(2 - 3i) = 4 + 9 = 13$.
--- etape but="Le haut, puis le partage" ---
$(12 + 5i)(2 - 3i) = 39 - 26i$. Divisé par $13$ : $3 - 2i$.
:::

:::carte ref=K18 kp=MATH-107.C5:conjugue titre="À toi : cherche la ligne fausse"
Un camarade te tend son calcul : « J'ai vérifié, c'est bon. » Une seule ligne crée l'erreur, les suivantes en héritent.
--- apres ---
Une division se contrôle en une ligne : résultat × bas = haut. C'est le meilleur réflexe de tout le chapitre, et il ne demande de croire personne.
:::

:::recap kp=MATH-107.C5:conjugue refs=P3,K13 titre="Sans regarder"
Deux questions, sans remonter. La seconde vient de plus loin. Ensuite : à quelle distance es-tu, et dans quelle direction ?
:::

## Longueur et direction {#S4}

:::predire ref=K19 kp=MATH-107.C5:module titre="À vol d'oiseau"
Le robot est tombé en panne. Il faut aller le chercher, tout droit. Le calcul du camarade a mal tourné : trouve la distance quand même.
--- apres ---
On élève au carré des longueurs, $3$ et $4$. Le $i$ dit seulement « sur le côté » : il ne se mesure pas en mètres.
:::

:::carte ref=K20 kp=MATH-107.C5:module lire=def-module titre="Le plus proche de zéro"
La distance de $0$ à $z = a + bi$ s'appelle le **module** : $\lvert z \rvert = \sqrt{a^2 + b^2}$. Pour un nombre réel, c'est la valeur absolue que tu connais.
--- apres ---
On compare des modules, jamais les nombres complexes eux-mêmes. « $2i$ est plus grand que $1$ » ne veut rien dire : dans un plan, il n'y a pas de file d'attente.
:::

:::predire ref=K21 kp=MATH-107.C5:module titre="Cinq, dix, et… ?"
Deux longueurs au carré : $5$ et $10$. Quelle sera celle du produit ? Parie avant de calculer : quinze, cinquante, autre chose ?
--- apres ---
$5 \times 10 = 50$. Coïncidence ? Un exemple ne prouve rien. Avec des lettres, il faut deux développements, et une bonne surprise au milieu.
:::

:::estompe ref=K22 kp=MATH-107.C5:module montrer=1 titre="La preuve"
On veut comparer $\lvert zw \rvert^2$ et $\lvert z \rvert^2 \lvert w \rvert^2$. Le premier carré est développé. À toi la suite.
--- etape but="Développer la partie réelle au carré" ---
$(ac - bd)^2 = a^2c^2 - 2abcd + b^2d^2$.
--- etape but="Développer l'autre partie au carré" ---
$(ad + bc)^2 = a^2d^2 + 2abcd + b^2c^2$.
--- etape but="Ajouter, puis reconnaître" ---
$-2abcd$ et $+2abcd$ s'annulent. Il reste quatre termes : ce sont ceux de $(a^2 + b^2)(c^2 + d^2)$.
--- etape but="S'en servir" ---
$\lvert zw \rvert = \lvert z \rvert \times \lvert w \rvert$ : $3 \times 7 = 21$.
:::

:::piege ref=K23 kp=MATH-107.C5:module confiance=oui titre="Et la somme ?"
--- apres ---
Un produit de modules se calcule, une somme se **borne**. On ne connaît pas la longueur d'un trajet en deux morceaux sans connaître l'angle entre les deux.
:::

:::predire ref=K24 kp=MATH-107.C5:argument confiance=oui titre="Vers où tourner la caméra ?"
Fais un croquis, puis pointe le doigt dans la direction que donne la calculatrice. Est-ce là qu'est le point ?
--- apres ---
$-1 + i$ et $1 - i$ ont la même pente, $-1$. La pente décrit une droite, pas un sens : elle ne sait pas si tu regardes devant ou derrière.
:::

:::carte ref=K25 kp=MATH-107.C5:argument lire=def-argument figure=croquis titre="L'argument : de combien tourner"
L'**argument** de $z$ est l'angle dont il faut tourner depuis la direction de $1$ pour viser $z$. On le choisit dans $\left]-\pi ; \pi\right]$ : positif si $z$ est en haut, négatif s'il est en bas. Seul $0$ n'en a pas.
--- apres ---
Une longueur, un angle : deux nombres suffisent pour viser n'importe quel point. C'est ainsi qu'un radar le décrit : distance et direction.
:::

:::exemple ref=K26 kp=MATH-107.C5:argument pourquoi_apres=3 titre="Un point en bas à gauche"
On cherche l'argument $\theta$ de $z = -\sqrt 3 - i$. Le croquis passe **avant** la calculatrice.
--- etape but="Croquis" ---
Partie réelle négative, partie imaginaire négative : en bas à gauche. L'angle attendu est entre $-\pi$ et $-\dfrac{\pi}{2}$.
--- etape but="Module" ---
$\sqrt{3 + 1} = 2$.
--- etape but="Cosinus, puis signe" ---
$\cos\theta = \dfrac{-\sqrt 3}{2}$ : c'est $\dfrac{5\pi}{6}$ ou $-\dfrac{5\pi}{6}$. On garde $-\dfrac{5\pi}{6}$.
--- etape but="Contrôler" ---
$-\dfrac{5\pi}{6}$, c'est $-150$° : presque un demi-tour, par la droite. Le croquis dit la même chose.
:::

:::carte ref=K27 kp=MATH-107.C5:argument titre="À toi : distance et direction"
Un radar te donne un point par ses deux parties. Rends-le par sa distance et son angle. Croquis d'abord, toujours.
:::

:::pont ref=K28 kp=MATH-107.C5:module domaine=physique titre="La bobine compte à côté"
En courant alternatif, une bobine freine comme une résistance, mais avec un quart de tour de décalage : on la compte « sur le côté », avec $i$. Les électriciens écrivent $j$. Trouve le courant sans faire la division.
--- apres ---
Additionner les ohms comme des nombres ordinaires donnerait un courant faux. Le nombre complexe tient les deux effets dans une seule écriture, et le module donne la valeur que lit l'appareil de mesure.
:::

:::recap kp=MATH-107.C5:argument refs=P4,P5,K15 titre="Sans regarder"
Trois questions, sans remonter. Ensuite, une équation que tu as déjà déclarée « sans solution » va changer d'avis.
:::

## Quand Δ est négatif {#S5}

:::predire ref=K29 kp=MATH-107.C5:second-degre titre="« Pas de solution »"
Au lycée, l'exercice s'arrêtait là : $\Delta$ est négatif, on ferme le cahier. Rouvre-le.
--- apres ---
Rien n'a changé dans la formule. On a seulement trouvé un nombre dont le carré vaut $-36$. Et la seconde solution, avec $-6i$ ? C'est $2 - 3i$ : le reflet de la première.
:::

:::carte ref=K30 kp=MATH-107.C5:second-degre lire=prop-delta titre="Deux reflets"
Pour $ax^2 + bx + c = 0$ avec des coefficients **réels** et $\Delta < 0$, il y a deux solutions conjuguées :
$$\dfrac{-b + i\sqrt{-\Delta}}{2a} \quad\text{et}\quad \dfrac{-b - i\sqrt{-\Delta}}{2a}.$$
Ici $-\Delta$ est positif : sa racine existe, au sens habituel.
:::

:::piege ref=K31 kp=MATH-107.C5:second-degre titre="Le reflet qui trahit"
--- apres ---
Une règle vaut pour ses hypothèses. Ici, « coefficients réels » n'est pas une décoration : enlève-la, et la seconde solution n'est plus le reflet, mais l'opposé.
:::

:::pont ref=K32 kp=MATH-107.C5:second-degre domaine=finance titre="Toujours en retard d'un jour"
Un fonds suit son objectif en corrigeant sur des chiffres de la veille. Il corrige, puis corrige trop, puis dans l'autre sens. Calcule cinq jours, puis l'équation cachée dessous.
--- apres ---
$16$, $16$, $8$, $0$, $-4$, $-4$, $-2$, $0$, $1$ : l'écart oscille et s'éteint. Le module des solutions vaut environ $0{,}71$, moins que $1$ : voilà pour l'extinction. Pourquoi des solutions complexes font osciller, le chapitre suivant le montre.
:::

:::recap kp=MATH-107.C5:second-degre refs=P6,K27 titre="Sans regarder"
Deux questions, sans remonter. Ensuite : plus de recette. Quatre énigmes, et la potence qui revient.
:::

## Comme un quant {#S6}

:::carte ref=K33 kp=MATH-107.C5:quart-de-tour titre="À toi : la spirale"
Dans l'esprit d'un entretien : de tête, ou presque. Personne n'attend cent additions : on attend que tu voies ce qui revient. Fais les quatre premières avances, puis regarde.
:::

:::carte ref=K34 kp=MATH-107.C5:second-degre titre="À toi : le module, sans résoudre"
On te demande une seule chose sur les solutions. Calculer les solutions est donc peut-être du travail perdu.
--- apres ---
C'est ce contrôle qui dit d'un coup d'œil si une oscillation s'éteint : terme constant sous $1$, elle meurt ; au-dessus, elle explose. Pour le fonds en retard d'un jour, c'était $0{,}5$.
:::

:::estompe ref=K35 kp=MATH-107.C5:calcul montrer=0 figure=tresor titre="La potence, avec une lettre"
On ne sait pas où elle est ? On l'appelle $z$, et l'on obéit à la carte comme si de rien n'était.
--- etape but="Le piquet du chêne" ---
Trajet : $-z$. À droite : $-i \times (-z) = iz$.
--- etape but="Le piquet du pin" ---
Trajet : $d - z$. À gauche : $i(d - z)$. On part du pin : $d + i(d - z)$.
--- etape but="La somme" ---
$iz + d + id - iz = d + id$.
--- apres ---
$z$ a disparu du calcul, comme la potence de l'île. Ce qu'on ne connaît pas n'est pas toujours un obstacle : il faut l'écrire, et voir s'il reste.
:::

:::carte ref=K36 kp=MATH-107.C5:calcul titre="À toi : la mauvaise copie"
Une seule expression change dans le texte. Le miracle tient-il encore ? Décide avant de calculer, puis vérifie.
--- apres ---
Un résultat vaut avec ses conditions. Avant de te servir d'une formule qui « marche sans connaître $z$ », cherche ce qui la ferait tomber.
:::
