## L'équation horaire {#S1}

:::mission ref=K01 kp=PHYS-102.C2:trouver-instant retour=S6 titre="Voyager 1, vers le deuxième jour-lumière"
Le chapitre précédent demandait : où ? Celui-ci ajoute : quand ? Choisis une année et indique ta confiance. On ne corrige pas maintenant : tu la retrouveras à la fin du chapitre.
--- apres ---
Il reste un jour-lumière à parcourir, pas deux : environ $48{,}3$ ans, donc vers 2075. La vitesse est supposée constante ; et comme la Terre tourne autour du Soleil, la date exacte peut bouger de quelques mois.
:::

:::predire ref=K02 kp=PHYS-102.C2:equation-horaire confiance=oui titre="La capsule déjà partie"
Exemple fictif. Une capsule cargo s'éloigne lentement d'une station.
--- apres ---
Le chemin parcouru n'est pas la position : la capsule ne part pas de zéro. Toute la section tient dans cette différence.
:::

:::carte kp=PHYS-102.C2:equation-horaire lire=def-mouvement-uniforme ref=K03 titre="Le mouvement uniforme"
Un mouvement est uniforme si la vitesse est constante, en valeur et en signe : le mobile se déplace d'autant pendant des durées égales. On note $x(t)$, « x de t », sa position à l'instant $t$, et $x_0$ sa position quand le chronomètre démarre.
:::

:::carte kp=PHYS-102.C2:equation-horaire lire=prop-equation-horaire ref=K04 titre="Une formule pour toutes les positions"
Position à l'instant $t$ : là où le mobile était, plus ce dont il s'est déplacé.

$$x(t) = x_0 + v t$$

C'est l'équation horaire du mouvement uniforme. Elle garde les signes de $x_0$ et de $v$.
:::

:::exemple kp=PHYS-102.C2:equation-horaire ref=K05 pourquoi_apres=2 titre="Un chariot qui recule, résolu"
Exemple fictif. Un chariot est à $12$ m à l'instant $0$ et se déplace à $-4$ m/s. Où est-il à $5$ s ?
--- etape but="Relever le départ et la vitesse" ---
$x_0 = 12$ m et $v = -4$ m/s.
--- etape but="Écrire l'équation horaire" ---
$x(t) = 12 - 4t$, en mètres et en secondes.
--- etape but="Remplacer t" ---
$x(5) = 12 - 4 \times 5 = 12 - 20 = -8$ m : il a dépassé l'origine.
:::

:::estompe ref=K06 kp=PHYS-102.C2:equation-horaire montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode pour un mobile qui avance. Le départ est relevé ; termine.
--- etape but="Relever le départ et la vitesse" ---
$x_0 = -6$ m, et $v$ est positive : il va vers la droite.
--- etape but="Écrire l'équation horaire" ---
$x(t) = -6 + 1{,}5t$.
--- etape but="Remplacer t" ---
$x(10) = -6 + 1{,}5 \times 10 = -6 + 15 = 9$ m.
:::

:::piege ref=K07 kp=PHYS-102.C2:equation-horaire confiance=oui titre="Dans quel ordre calculer ?"
--- apres ---
La multiplication passe avant la soustraction : on calcule d'abord le déplacement, puis on l'ajoute au départ, avec son signe. Ce déplacement tout seul n'est pas une position.
:::

:::carte ref=K08 kp=PHYS-102.C2:equation-horaire titre="Écris l'équation, sans aide"
Tape seulement l'expression, sans $x(t) =$ devant. Où est le départ ? Dans quel sens va le mobile ?
:::

:::carte ref=K09 kp=PHYS-102.C2:trouver-instant titre="À l'envers : quand ?"
Cette fois, la position est connue et l'instant est cherché. Remplace $x(t)$ par la position voulue : il reste une équation du premier degré d'inconnue $t$, comme dans le module d'algèbre.
:::

:::pont ref=K10 kp=PHYS-102.C2:trouver-instant domaine=physique titre="Les onze derniers mètres"
Le cargo européen ATV finissait au ralenti son voyage vers la Station spatiale, après un dernier arrêt tout près d'elle. Voici ses vraies valeurs, arrondies.
--- apres ---
Plus de deux minutes et demie pour onze mètres. Pendant ce temps, les deux engins filent à environ $7{,}7$ km/s autour de la Terre. Pour s'accoster, seule compte la vitesse de l'un par rapport à l'autre.
:::

:::piege ref=K11 kp=PHYS-102.C2:trouver-instant confiance=oui titre="Un instant négatif"
--- apres ---
Si le robot roulait déjà avant le déclenchement du chronomètre, il était à $8$ m quatre secondes plus tôt. Un instant négatif n'est pas une erreur de calcul, c'est une information.
:::

:::recap refs=P1,K09 titre="Sans regarder"
:::

## Le graphe raconte le mouvement {#S2}

:::predire ref=K12 kp=PHYS-102.C2:lire-graphe confiance=oui titre="Une courbe qui monte et qui descend"
Une application trace la position d'une cycliste, minute après minute. Que raconte ce dessin ?
--- apres ---
La hauteur du dessin est la position, pas l'altitude. Elle grandit : la cycliste s'éloigne. Elle revient à zéro : la cycliste rentre. La route peut être toute plate. Un graphe n'est pas un paysage.
:::

:::carte kp=PHYS-102.C2:lire-graphe lire=def-graphe figure=graphe-trajet ref=K13 titre="Le temps en bas, la position en haut"
À chaque instant correspond un point, noté $(t ; x)$ : l'instant d'abord, la position ensuite. Sur la figure, le point $(10 ; 3)$ dit : à $10$ min, la cycliste est à $3$ km de chez elle.
:::

:::exemple kp=PHYS-102.C2:lire-graphe figure=graphe-trajet ref=K14 pourquoi_apres=2 titre="La sortie d'une cycliste, résolue"
Exemple fictif. Son graphe relie $(0 ; 0)$, $(10 ; 3)$, $(20 ; 3)$ et $(35 ; 0)$, en minutes et en kilomètres.
--- etape but="Le graphe monte" ---
De $0$ à $10$ min, elle s'éloigne jusqu'à $3$ km.
--- etape but="Le graphe est plat" ---
De $10$ à $20$ min, la position ne change pas. On dit que le graphe forme un palier.
--- etape but="Le graphe descend" ---
De $20$ à $35$ min, elle revient chez elle. En tout : $3 + 3 = 6$ km parcourus, déplacement nul.
:::

:::estompe ref=K15 kp=PHYS-102.C2:lire-graphe montrer=1 parties=b,c titre="Le vol d'un drone, avec de l'aide"
Même lecture, sur un axe vertical. La montée est lue ; termine.
--- etape but="Le graphe monte" ---
De $0$ à $20$ s, il monte de $60$ m.
--- etape but="Le graphe est plat" ---
De $20$ à $50$ s, il reste à $60$ m : un arrêt de $50 - 20 = 30$ s.
--- etape but="Le graphe descend" ---
De $50$ à $80$ s, il redescend à $15$ m : $60 - 15 = 45$ m de plus. En tout, $60 + 45 = 105$ m parcourus.
:::

:::piege ref=K16 kp=PHYS-102.C2:lire-graphe confiance=oui titre="Le point le plus haut"
--- apres ---
La hauteur donne la position, jamais la vitesse. Au sommet, le mobile est à sa position la plus grande et va faire demi-tour. La vitesse se lit ailleurs : dans l'inclinaison, à la section suivante.
:::

:::python kp=PHYS-102.C2:equation-horaire titre="Prédis la dernière ligne"
```python
x0 = 10
v = -3
for t in range(0, 5):
    x = x0 + v * t
    print(t, x)
```
```sortie
0 10
1 7
2 4
3 1
4 -2
```
--- apres ---
`range(0, 5)` s'arrête à $4$ : la dernière position est $10 - 3 \times 4 = -2$. La position baisse de $3$ à chaque tour, toujours du même nombre. Sur un graphe, ces cinq points s'alignent.
:::

:::carte ref=K17 kp=PHYS-102.C2:lire-graphe titre="Raconte un trajet, sans aide"
Dessine à main levée si cela t'aide : quatre points, trois traits.
:::

:::recap refs=P2,K08 titre="Sans regarder"
:::

## La pente, c'est la vitesse {#S3}

:::predire ref=K18 kp=PHYS-102.C2:pente confiance=oui titre="Le plus haut est-il le plus rapide ?"
Deux robots roulent sur la même ligne, à vitesse constante. On compare leurs graphes.
--- apres ---
$B$ est plus haut parce qu'il est parti de plus loin, pas parce qu'il va plus vite. La vitesse n'est pas dans la hauteur de la droite, elle est dans son inclinaison.
:::

:::carte kp=PHYS-102.C2:pente lire=prop-pente figure=trois-pentes ref=K19 titre="La pente"
La pente d'une droite est ce dont elle monte, divisé par ce dont elle avance vers la droite : $\dfrac{x_2 - x_1}{t_2 - t_1}$. Pour un graphe de position, c'est la vitesse. Raide : rapide. Plate : arrêté. Qui descend : vitesse négative.
:::

:::manipuler modele=position ref=K20 kp=PHYS-102.C2:pente titre="Faire passer la droite par deux points" x0=0 x0_min=-2 x0_max=6 x0_pas=1 v=-0.5 v_min=-3 v_max=1 v_pas=0.5 t=6 t_max=8 x_min=-20 x_max=10 masquer=v
Règle le départ et la vitesse pour que la droite passe par $0$ m à $2$ s et par $-6$ m à $6$ s. La valeur de la vitesse reste cachée : calcule-la avec ces deux points.
--- apres ---
Le départ est à $3$ m : le réglage le donne sans calcul. Monter ou baisser le départ glisse la droite sans l'incliner ; changer la vitesse l'incline. Deux autres points de la même droite donneraient la même pente.
:::

:::exemple kp=PHYS-102.C2:pente ref=K21 pourquoi_apres=3 titre="Deux points suffisent, résolu"
Exemple fictif. Le graphe d'un sous-marin de recherche est une droite qui passe par $(5 ; 40)$ et $(25 ; -20)$, en secondes et en mètres.
--- etape but="Trouver la vitesse" ---
$v = \dfrac{-20 - 40}{25 - 5} = \dfrac{-60}{20} = -3$ m/s.
--- etape but="Trouver le départ avec un point" ---
$40 = x_0 - 3 \times 5$, donc $x_0 = 40 + 15 = 55$ m.
--- etape but="Écrire l'équation horaire" ---
$x(t) = 55 - 3t$.
:::

:::estompe ref=K22 kp=PHYS-102.C2:pente montrer=1 parties=b,c titre="À toi, avec de l'aide"
Même méthode avec deux autres relevés. Les différences sont calculées ; termine.
--- etape but="Calculer les deux différences" ---
Positions : $33 - 15 = 18$ m. Instants : $16 - 4 = 12$ s.
--- etape but="Diviser" ---
$v = \dfrac{18}{12} = 1{,}5$ m/s.
--- etape but="Trouver le départ" ---
$15 = x_0 + 1{,}5 \times 4$, donc $x_0 = 15 - 6 = 9$ m.
:::

:::piege ref=K23 kp=PHYS-102.C2:pente confiance=oui titre="Un seul point ne suffit pas"
--- apres ---
Diviser la position par l'instant, c'est supposer que le mobile est parti de l'origine. Il n'en est pas parti. Entre deux points, la position de départ s'élimine toute seule.
:::

:::classer ref=K24 kp=PHYS-102.C2:pente titre="Que fait chaque mobile ?"
Quatre équations horaires, en mètres et en secondes. Lis la pente dans la formule, sans dessiner.
:::

:::carte ref=K25 kp=PHYS-102.C2:pente titre="À toi, sans aide"
Les positions en haut, les instants en bas, dans le même ordre.
:::

:::pont ref=K26 kp=PHYS-102.C2:pente domaine=finance titre="La pente d'un indice"
Sur le graphe d'un indice de bourse, la pente entre deux dates se lit en points par an. Prends le S&P 500, qui suit 500 grandes entreprises américaines.
--- apres ---
Prolonger la droite donnerait $7\,847{,}50$ points fin 2026 : ce n'est pas une prévision. En 2022, l'indice avait perdu $926{,}68$ points. Rien ne l'oblige à garder son rythme ; une sonde sans moteur, loin de tout, garde le sien.
:::

:::pont ref=K27 kp=PHYS-102.C2:equation-horaire domaine=physique titre="La Lune s'éloigne"
Des tirs laser vers des miroirs posés par les missions Apollo permettent de suivre sa distance, année après année.
--- apres ---
Sur quelques dizaines d'années, le graphe est une droite. La prolonger sur des milliards d'années serait faux : le rythme a changé au cours du temps.
:::

:::memo ref=K28 kp=PHYS-102.C2:pente titre="À retenir : où lire la vitesse ?"
:::

:::recap refs=P3,K25 titre="Sans regarder"
:::

## Deux mobiles se rencontrent {#S4}

:::manipuler modele=position ref=K29 kp=PHYS-102.C2:rencontre titre="Même endroit, même instant" x0=0 v=3 x0b=40 vb=-2 t=0 t_min=0 t_max=12 t_pas=0.5 x_min=0 x_max=40 nom_a=chariot nom_b=robot
Fais avancer le temps jusqu'à ce que les deux mobiles soient au même endroit. Regarde aussi les deux droites à cet instant.
--- apres ---
À $8$ s, le chariot est à $3 \times 8 = 24$ m et le robot à $40 - 2 \times 8 = 24$ m. Les deux droites se coupent là. Avec un curseur, on tâtonne ; la carte suivante donne une équation.
:::

:::carte kp=PHYS-102.C2:rencontre lire=prop-rencontre figure=rencontre ref=K30 titre="La phrase devient une équation"
« Au même endroit au même instant » s'écrit $x_A(t) = x_B(t)$, avec le même axe et le même chronomètre pour les deux. L'inconnue est l'instant $t$. Sur le graphe, c'est le point où les deux droites se coupent.
:::

:::exemple kp=PHYS-102.C2:rencontre ref=K31 pourquoi_apres=2 titre="Deux kayakistes, résolu"
Exemple fictif. Deux kayakistes sont à $45$ m l'un de l'autre et avancent l'un vers l'autre, $A$ à $2$ m/s, $B$ à $2{,}5$ m/s. Où et quand se croisent-ils ?
--- etape but="Écrire les deux équations horaires" ---
Origine au départ de $A$, sens positif vers $B$ : $x_A(t) = 2t$ et $x_B(t) = 45 - 2{,}5t$.
--- etape but="Trouver l'instant" ---
$2t = 45 - 2{,}5t$, donc $4{,}5t = 45$ et $t = 10$ s.
--- etape but="Trouver le lieu" ---
$x_A(10) = 2 \times 10 = 20$ m. Contrôle : $x_B(10) = 45 - 25 = 20$ m.
:::

:::estompe ref=K32 kp=PHYS-102.C2:rencontre montrer=1 parties=b,c titre="Une fourmi et un scarabée, avec de l'aide"
Même méthode, en centimètres. Les équations sont écrites ; termine.
--- etape but="Écrire les deux équations horaires" ---
$x_A(t) = 3t$ et $x_B(t) = 63 - 4t$.
--- etape but="Trouver l'instant" ---
$3t = 63 - 4t$, donc $7t = 63$ et $t = 9$ s.
--- etape but="Trouver le lieu" ---
$x_A(9) = 3 \times 9 = 27$ cm.
:::

:::piege ref=K33 kp=PHYS-102.C2:rencontre confiance=oui titre="Deux voitures face à face"
--- apres ---
Vue de l'une, l'autre arrive très vite : l'écart se réduit de la somme des deux vitesses, chaque seconde. C'est pour cela que doubler sur une route à double sens demande tant de marge.
:::

:::carte ref=K34 kp=PHYS-102.C2:rencontre titre="À toi, sans aide"
Deux réponses à donner : quand, puis où.
:::

:::python kp=PHYS-102.C2:rencontre titre="Chercher la rencontre par essais"
```python
for t in range(0, 16):
    a = 5 * t
    b = 90 - 4 * t
    if a == b:
        print(t, a)
```
```sortie
10 50
```
--- apres ---
La boucle essaie $t = 0$, $1$, $2$… jusqu'à $15$ et n'affiche que l'instant où les deux positions sont égales : à $10$ s, à $50$ m. L'équation $5t = 90 - 4t$ donne la même chose en une ligne.
:::

:::carte ref=K35 kp=PHYS-102.C2:rencontre titre="La boucle qui ne trouve rien"
On change un seul nombre du programme. Demande-toi quels instants la boucle essaie.
:::

:::recap refs=P4,K34 titre="Sans regarder"
:::

## Rattraper celui qui est devant {#S5}

:::predire ref=K36 kp=PHYS-102.C2:rattrapage confiance=oui titre="New Horizons contre Voyager 1"
Deux sondes quittent le Système solaire. L'une est partie bien avant l'autre.
--- apres ---
L'écart grandit de $17 - 13 = 4$ km chaque seconde, environ $126$ millions de kilomètres par an. Sur un graphe, les deux droites s'écartent.
:::

:::carte kp=PHYS-102.C2:rattrapage lire=prop-rattrapage ref=K37 titre="Suivre l'écart"
Dans le même sens, l'écart diminue de la différence des deux vitesses à chaque seconde. Si le poursuivant est le plus rapide, l'écart devient nul à l'instant

$$t = \dfrac{\text{avance}}{\text{différence des vitesses}}$$
:::

:::manipuler modele=position ref=K38 kp=PHYS-102.C2:rattrapage titre="Régler la poursuite" x0=0 v=2 v_min=1 v_max=8 v_pas=0.5 x0b=30 vb=2 t=10 t_max=12 x_min=0 x_max=100 nom_a=poursuivant nom_b=fuyard
Le chronomètre est arrêté à $10$ s. Règle la vitesse du poursuivant pour qu'il soit alors exactement à la hauteur du fuyard.
--- apres ---
En $10$ s, il doit combler $30$ m d'avance : $3$ m par seconde de plus que le fuyard, donc $2 + 3 = 5$ m/s. Plus vite, il le rattrape avant ; moins vite, après ; à $2$ m/s, jamais.
:::

:::exemple kp=PHYS-102.C2:rattrapage ref=K39 pourquoi_apres=1 titre="Partie quatre minutes après, résolu"
Exemple fictif. Une marcheuse part à $1{,}5$ m/s. Quatre minutes plus tard, une coureuse part du même endroit à $3{,}5$ m/s. Quand la rattrape-t-elle ?
--- etape but="Déclencher le chronomètre au départ de la coureuse" ---
La marcheuse a déjà marché $240$ s : $1{,}5 \times 240 = 360$ m d'avance.
--- etape but="Diviser l'avance par la différence des vitesses" ---
$\dfrac{360}{3{,}5 - 1{,}5} = \dfrac{360}{2} = 180$ s.
--- etape but="Relire la question" ---
$3$ min après le départ de la coureuse, $7$ min après celui de la marcheuse, à $3{,}5 \times 180 = 630$ m.
:::

:::estompe ref=K40 kp=PHYS-102.C2:rattrapage montrer=1 parties=b,c titre="Un autocar après l'autre, avec de l'aide"
Même méthode, en kilomètres et en heures. L'avance est calculée ; termine.
--- etape but="Calculer l'avance" ---
Le premier autocar a roulé $0{,}5$ h : $60 \times 0{,}5 = 30$ km.
--- etape but="Diviser par la différence des vitesses" ---
$\dfrac{30}{80 - 60} = 1{,}5$ h.
--- etape but="Trouver le lieu" ---
$80 \times 1{,}5 = 120$ km du dépôt.
:::

:::piege ref=K41 kp=PHYS-102.C2:rattrapage confiance=oui titre="Compté depuis quel départ ?"
--- apres ---
Le calcul donne la durée depuis le départ du second. Si la question compte depuis le départ du premier, il faut ajouter le décalage. Écris toujours à quel instant ton chronomètre démarre.
:::

:::carte ref=K42 kp=PHYS-102.C2:rattrapage titre="À toi, sans aide"
Combien l'écart diminue-t-il à chaque seconde ?
:::

:::memo ref=K43 kp=PHYS-102.C2:rattrapage titre="À retenir : somme ou différence ?"
:::

:::recap refs=P5,K17 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S6}

:::classer ref=K44 kp=PHYS-102.C2:rencontre titre="Quelle équation pour quelle question ?"
Quatre questions sur des mobiles à vitesse constante. Choisis comment commencer, sans aller au bout.
:::

:::carte ref=P6 kp=PHYS-102.C2:rattrapage titre="Point de contrôle"
Avant de calculer, demande-toi si l'écart diminue vite ou lentement.
:::

:::recap refs=K08,K42,K25,K34 titre="Tout le chapitre, sans regarder"
Quatre questions à nouvelles valeurs, une par grande idée : l'équation horaire, le graphe, la pente, la rencontre.
:::
