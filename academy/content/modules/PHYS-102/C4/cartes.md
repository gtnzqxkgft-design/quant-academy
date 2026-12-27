## La vitesse aussi peut changer {#S1}

:::mission ref=K01 kp=PHYS-102.C4:freinage retour=S6 titre="Un TGV à 300 km/h freine : où s'arrête-t-il ?"
Tu sais dire où, quand et dans quelle direction, tant que la vitesse reste la même. Ici, elle change à chaque seconde. Choisis une réponse et indique ta confiance : à la fin du chapitre, tu sauras la calculer en deux lignes.
--- apres ---
$\dfrac{300}{3{,}6} \approx 83{,}3$ m/s, donc $83{,}3$ s de freinage. La distance est l'aire du triangle sous la vitesse : $\dfrac{83{,}3^{2}}{2 \times 1} \approx 3\,470$ m, environ $3{,}5$ km. Les Techniques de l'Ingénieur annoncent plus de $3$ km : le conducteur ne peut pas s'arrêter à vue, la vitesse à tenir s'affiche donc dans sa cabine.
:::

:::predire ref=K02 kp=PHYS-102.C4:acceleration confiance=oui titre="Laquelle pousse le plus fort ?"
La plus rapide n'est pas forcément celle qui accélère le plus.
--- apres ---
La voiture A gagne $12{,}5$ km/h par seconde, la voiture B seulement $10$. Ce que la vitesse gagne par seconde a un nom : l'accélération.
:::

:::carte ref=K03 kp=PHYS-102.C4:acceleration lire=def-acceleration titre="La vitesse gagnée par seconde"
L'accélération moyenne est la variation de vitesse divisée par la durée :
$$a = \dfrac{\Delta v}{\Delta t} = \dfrac{v_2 - v_1}{t_2 - t_1}.$$
Des m/s, par seconde : on écrit m/s². Si un mobile avance, $a > 0$ veut dire qu'il va plus vite, $a < 0$ qu'il ralentit ; on parle alors de décélération, le nombre positif $\lvert a \rvert$.
:::

:::exemple kp=PHYS-102.C4:acceleration ref=K04 pourquoi_apres=1 titre="Une moto qui accélère, résolu"
Une moto passe de $36$ km/h à $108$ km/h en $5$ s. Quelle est son accélération moyenne ?
--- etape but="Convertir les vitesses" ---
$\dfrac{36}{3{,}6} = 10$ m/s et $\dfrac{108}{3{,}6} = 30$ m/s.
--- etape but="Arrivée moins départ" ---
$\Delta v = 30 - 10 = 20$ m/s.
--- etape but="Diviser par la durée" ---
$a = \dfrac{20}{5} = 4$ m/s² : la moto gagne $4$ m/s à chaque seconde.
:::

:::estompe ref=K05 kp=PHYS-102.C4:acceleration montrer=1 parties=b,c titre="Une voiture qui ralentit, avec de l'aide"
Même méthode. Les vitesses sont converties ; termine, sans perdre le signe.
--- etape but="Convertir les vitesses" ---
$\dfrac{90}{3{,}6} = 25$ m/s et $\dfrac{54}{3{,}6} = 15$ m/s.
--- etape but="Arrivée moins départ" ---
$\Delta v = 15 - 25 = -10$ m/s.
--- etape but="Diviser par la durée" ---
$a = \dfrac{-10}{4} = -2{,}5$ m/s².
:::

:::piege ref=K07 kp=PHYS-102.C4:acceleration confiance=oui titre="Une accélération négative"
--- apres ---
Le signe de la vitesse donne le sens du mouvement. Le signe de l'accélération dit seulement comment la vitesse change.
:::

:::carte ref=K06 kp=PHYS-102.C4:acceleration titre="À toi, sans aide"
Un train n'accélère pas comme une voiture : attends-toi à un nombre plus petit que $1$.
:::

:::pont ref=K08 kp=PHYS-102.C4:acceleration domaine=physique titre="Sept minutes pour se poser sur Mars"
L'astromobile arrive très vite et doit toucher le sol au pas. L'atmosphère, un parachute puis des moteurs se relaient pour la freiner.
--- apres ---
$\dfrac{5\,556}{420} \approx 13$ m/s², en moyenne : presque deux fois un freinage d'urgence en voiture, mais pendant sept minutes. Le freinage réel est très inégal, bien plus fort par moments.
:::

:::memo ref=K09 kp=PHYS-102.C4:acceleration titre="À retenir : l'accélération"
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## La vitesse gagne toujours autant {#S2}

:::predire ref=K10 kp=PHYS-102.C4:vitesse-instant confiance=oui titre="Quatre secondes plus tard"
Un gain identique à chaque seconde : c'est le cas le plus simple après la vitesse constante.
--- apres ---
On part de la vitesse de départ, puis on ajoute le même gain à chaque seconde. On va écrire cette phrase avec des lettres.
:::

:::carte ref=K11 kp=PHYS-102.C4:vitesse-instant lire=prop-vitesse titre="La vitesse à l'instant t"
Quand l'accélération $a$ est constante, le mouvement est **uniformément accéléré**, même s'il ralentit. Avec $v_0$ la vitesse à $t = 0$ :
$$v(t) = v_0 + a t.$$
C'est la même forme que $x_0 + v t$ : le graphe de la vitesse est une droite, et sa pente est $a$.
:::

:::exemple kp=PHYS-102.C4:vitesse-instant ref=K13 pourquoi_apres=2 titre="Un avion freine sur la piste, résolu"
Un avion touche la piste à $70$ m/s et freine à $-2$ m/s². Quelle est sa vitesse après $10$ s ? Quand roule-t-il à $10$ m/s ?
--- etape but="Écrire la vitesse" ---
$v(t) = 70 - 2t$.
--- etape but="Une vitesse : remplacer t" ---
$v(10) = 70 - 2 \times 10 = 50$ m/s.
--- etape but="Un instant : résoudre" ---
Il doit perdre $60$ m/s, à $2$ m/s par seconde : $t = \dfrac{60}{2} = 30$ s.
:::

:::estompe ref=K14 kp=PHYS-102.C4:vitesse-instant montrer=1 titre="Un train ralentit, avec de l'aide"
La vitesse est écrite. Une question demande une vitesse, l'autre un instant.
--- etape but="Écrire la vitesse" ---
$v(t) = 36 - 0{,}6\,t$.
--- etape but="Remplacer t" ---
$v(20) = 36 - 0{,}6 \times 20 = 24$ m/s.
--- etape but="Résoudre" ---
$36 - 0{,}6\,t = 15$, donc $t = \dfrac{21}{0{,}6} = 35$ s.
:::

:::piege ref=K17 kp=PHYS-102.C4:vitesse-instant confiance=oui titre="Un palier sur le graphe"
--- apres ---
Lis d'abord l'axe vertical. Position constante : le mobile est arrêté. Vitesse constante : il avance.
:::

:::carte ref=K12 kp=PHYS-102.C4:vitesse-instant titre="Lire l'accélération sur le graphe"
Sur le graphe de la vitesse, l'accélération est la pente : choisis deux points et divise la variation verticale par la durée.
:::

:::pont ref=K16 kp=PHYS-102.C4:vitesse-instant domaine=physique titre="La navette spatiale, limitée à 3 g"
En brûlant ses ergols, la navette s'allégeait et accélérait de plus en plus. En fin de poussée, elle réduisait ses moteurs pour ménager l'équipage et la structure.
--- apres ---
$294$ m/s, soit $1\,058$ km/h gagnés en dix secondes. Avec $3$ g, on se sent trois fois plus lourd, enfoncé dans son siège.
:::

:::python kp=PHYS-102.C4:vitesse-instant titre="Une seconde par tour de boucle"
```python
v = 20         # en m/s
a = -3         # en m/s²
for k in range(5):
    v = v + a  # une seconde
print(v)
```
```sortie
5
```
--- apres ---
Cinq tours, cinq secondes : $20 - 3 \times 5 = 5$ m/s. La boucle ajoute ; la formule $v_0 + a t$ va droit au résultat.
:::

:::carte ref=K15 kp=PHYS-102.C4:vitesse-instant titre="Deux unités dans la même question"
La vitesse arrive en km/h, l'accélération en m/s². Range tout dans la même unité avant de calculer.
:::

:::pont ref=K18 kp=PHYS-102.C4:acceleration domaine=finance titre="L'inflation ralentit : les prix baissent-ils ?"
L'inflation est la vitesse des prix. Quand un titre annonce qu'elle baisse, il parle de l'accélération.
--- apres ---
$100$ €, puis $106$ €, $110{,}24$ € et environ $112{,}44$ € : ça monte encore, moins vite. Pour que les prix baissent, il faudrait une inflation négative, comme il faut une vitesse négative pour reculer.
:::

:::memo ref=K45 kp=PHYS-102.C4:vitesse-instant titre="À retenir : le graphe de la vitesse"
:::

:::recap refs=K12,P2 titre="Sans regarder"
:::

## Une distance cachée sous la courbe {#S3}

:::predire ref=K19 kp=PHYS-102.C4:aire-vitesse confiance=oui titre="La surface sous un palier"
Le graphe est une ligne. Et si la surface située dessous avait un sens ?
--- apres ---
$6 \times 10 = 60$ m. Quand la vitesse est constante, l'aire du rectangle sous le graphe est la distance. Reste à savoir si cela marche encore quand la vitesse change.
:::

:::carte kp=PHYS-102.C4:aire-vitesse figure=tranches lire=prop-aire titre="Découper en tranches fines"
Découpe la durée en tranches. Dans chacune, la vitesse change peu : la distance est presque l'aire d'un rectangle étroit. Plus les tranches sont fines, plus l'escalier épouse la droite. À la limite, la distance est exactement l'aire sous le graphe de la vitesse.
:::

:::manipuler modele=acceleration ref=K20 kp=PHYS-102.C4:aire-vitesse titre="S'arrêter en 5 secondes" confiance=oui v0=15 a=-1 a_min=-7 a_max=0 a_pas=0.5 t=5 t_max=5 v_min=-20 v_max=20 masquer=x
Règle l'accélération pour que la vitesse arrive à zéro pile à la fin des $5$ s. Regarde la forme de la surface colorée, puis calcule son aire.
--- apres ---
La surface est un triangle, la moitié du rectangle $5 \times 15$. Avec une décélération plus forte, la droite passe sous l'axe : l'aire y compte en négatif, le mobile recule.
:::

:::exemple kp=PHYS-102.C4:aire-vitesse ref=K21 pourquoi_apres=1 titre="Un métro démarre, résolu"
La vitesse d'un métro monte régulièrement de $0$ à $15$ m/s en $10$ s, puis reste à $15$ m/s pendant $20$ s. Quelle distance parcourt-il ?
--- etape but="Le démarrage, un triangle" ---
$\dfrac{1}{2} \times 10 \times 15 = 75$ m.
--- etape but="Le palier, un rectangle" ---
$20 \times 15 = 300$ m.
--- etape but="Additionner" ---
$75 + 300 = 375$ m.
:::

:::estompe ref=K22 kp=PHYS-102.C4:aire-vitesse montrer=1 parties=b,c titre="Un trapèze, avec de l'aide"
Cette fois, la vitesse ne part pas de zéro : la surface est un triangle posé sur un rectangle.
--- etape but="Le rectangle" ---
Hauteur, la vitesse de départ : $10 \times 8 = 80$ m.
--- etape but="Le triangle" ---
Hauteur $28 - 8 = 20$ m/s : $\dfrac{1}{2} \times 10 \times 20 = 100$ m.
--- etape but="Additionner" ---
$80 + 100 = 180$ m.
:::

:::piege ref=K24 kp=PHYS-102.C4:aire-vitesse confiance=oui titre="Sous l'axe du temps"
--- apres ---
$9$ m vers l'avant, puis $9$ m vers l'arrière. Sous l'axe, la vitesse est négative : l'aire se retire. Pour la distance parcourue, en revanche, on additionne : $18$ m.
:::

:::carte ref=K23 kp=PHYS-102.C4:aire-vitesse titre="À toi, sans aide"
Un dessin rapide évite presque toutes les erreurs : trace le graphe de la vitesse avant de calculer.
:::

:::python kp=PHYS-102.C4:aire-vitesse titre="L'escalier en Python"
```python
x = 0
for k in range(5):
    v = 2 * k      # hauteur
    x = x + v * 1  # sur 1 s
print(x)
```
```sortie
20
```
--- apres ---
$0 + 2 + 4 + 6 + 8 = 20$ m. L'aire exacte du triangle vaut $\dfrac{1}{2} \times 5 \times 10 = 25$ m : chaque rectangle est un peu trop bas. Avec mille tranches, il ne manque plus que $2{,}5$ cm.
:::

:::recap refs=K15,P3 titre="Sans regarder"
:::

## L'équation de la position {#S4}

:::predire ref=K25 kp=PHYS-102.C4:position-acceleree confiance=oui titre="Un mètre, puis combien ?"
Pense à la surface sous la vitesse avant de répondre.
--- apres ---
Durée double, triangle deux fois plus large et deux fois plus haut. Au bout de trois secondes, ce sera $9$ m : au départ arrêté, la distance suit le carré du temps.
:::

:::exemple kp=PHYS-102.C4:position-acceleree ref=K26 pourquoi_apres=2 figure=aire-trapeze titre="D'où vient la formule"
Un mobile part de $x_0$ à la vitesse $v_0$. Son accélération $a$ est constante. Où est-il à l'instant $t$ ?
--- etape but="Reconnaître la surface" ---
Sous la droite $v_0 + a t$, la surface est un trapèze.
--- etape but="La découper" ---
Un rectangle de hauteur $v_0$ et de largeur $t$, surmonté d'un triangle de hauteur $a t$.
--- etape but="Calculer les aires" ---
Rectangle : $v_0 t$. Triangle : $\dfrac{1}{2} \times t \times a t = \dfrac{1}{2} a t^{2}$.
--- etape but="Ajouter le départ" ---
$x(t) = x_0 + v_0 t + \dfrac{1}{2} a t^{2}$.
:::

:::carte ref=K27 kp=PHYS-102.C4:position-acceleree lire=prop-equation-position titre="Trois morceaux"
$$x(t) = x_0 + v_0 t + \dfrac{1}{2} a t^{2}$$
Le départ, ce qu'on aurait parcouru sans accélérer, et le supplément dû à l'accélération. Si $a$ est négative, ce supplément se retire.
:::

:::exemple kp=PHYS-102.C4:position-acceleree ref=K28 pourquoi_apres=1 titre="S'insérer sur l'autoroute, résolu"
Une voiture entre sur la voie d'accès à $20$ m/s et accélère de $1{,}5$ m/s² pendant $8$ s. Quelle longueur utilise-t-elle ?
--- etape but="Le rectangle" ---
$v_0 t = 20 \times 8 = 160$ m.
--- etape but="Le triangle" ---
$\dfrac{1}{2} a t^{2} = \dfrac{1}{2} \times 1{,}5 \times 64 = 48$ m.
--- etape but="Additionner" ---
$160 + 48 = 208$ m.
:::

:::estompe ref=K29 kp=PHYS-102.C4:position-acceleree montrer=1 parties=b,c titre="Un train passe la borne, avec de l'aide"
Le train freine et ne part pas de zéro. Le premier terme est calculé ; termine.
--- etape but="Le rectangle" ---
$v_0 t = 15 \times 10 = 150$ m.
--- etape but="Le triangle, avec son signe" ---
$\dfrac{1}{2} a t^{2} = \dfrac{1}{2} \times (-1) \times 100 = -50$ m.
--- etape but="Ajouter le départ" ---
$20 + 150 - 50 = 120$ m.
:::

:::piege ref=K32 kp=PHYS-102.C4:position-acceleree confiance=oui titre="Le carré et la moitié"
--- apres ---
$\dfrac{1}{2} \times 3 \times 16 = 24$. Le carré ne porte que sur $t$, et la moitié vient du triangle.
:::

:::carte ref=K30 kp=PHYS-102.C4:position-acceleree titre="À toi, sans aide"
Un rectangle, un triangle, une somme.
:::

:::carte ref=K31 kp=PHYS-102.C4:position-acceleree titre="Écrire l'équation"
Dans l'autre sens, maintenant : pars des données et écris la formule entière.
:::

:::python kp=PHYS-102.C4:position-acceleree titre="La formule en Python"
```python
def position(v0, a, t):
    return v0*t + a*t**2 / 2


print(position(4, 6, 3))
```
```sortie
39.0
```
--- apres ---
$4 \times 3 + \dfrac{6 \times 9}{2} = 12 + 27 = 39$ m. Python calcule la puissance avant le produit, comme toi. Il affiche `39.0` parce que la division donne un nombre à virgule.
:::

:::carte ref=K33 kp=PHYS-102.C4:position-acceleree titre="Et si on cherche la durée ?"
Au départ arrêté, il ne reste que $\dfrac{1}{2} a t^{2}$ : isole $t^{2}$, puis prends la racine carrée.
:::

:::memo ref=K46 kp=PHYS-102.C4:position-acceleree titre="À retenir : la position"
:::

:::recap refs=K27,P4 titre="Sans regarder"
:::

## Freiner {#S5}

:::manipuler modele=acceleration ref=K34 kp=PHYS-102.C4:freinage titre="Deux fois plus vite" confiance=oui v0=10 v0_min=5 v0_max=20 v0_pas=5 a=-5 t=0 t_min=0 t_max=4 t_pas=0.5 v_min=-15 v_max=20 x_min=-20 x_max=40
Laisse $10$ m/s et avance le temps jusqu'à l'arrêt, quand la vitesse vaut zéro : note la distance. Recommence avec $20$ m/s.
--- apres ---
$10$ m pour $10$ m/s, $40$ m pour $20$ m/s : la distance est multipliée par $4$. Si tu laisses filer le temps après l'arrêt, la figure fait reculer le mobile. Un vrai frein, lui, immobilise la voiture.
:::

:::carte kp=PHYS-102.C4:freinage figure=freinage-quadruple lire=prop-freinage titre="Durée et distance de freinage"
La vitesse $v_0$ s'épuise à raison de $\lvert a \rvert$ par seconde : l'arrêt vient après $t = \dfrac{v_0}{\lvert a \rvert}$. La distance est l'aire du triangle :
$$d = \dfrac{1}{2} v_0 t = \dfrac{v_0^{2}}{2 \lvert a \rvert}.$$
Vitesse double : triangle deux fois plus haut et deux fois plus large.
:::

:::exemple kp=PHYS-102.C4:freinage ref=K35 pourquoi_apres=2 titre="Freiner à 90 km/h, résolu"
Une voiture roule à $90$ km/h et freine avec une décélération de $5$ m/s². Quelle est sa distance de freinage ?
--- etape but="Convertir" ---
$\dfrac{90}{3{,}6} = 25$ m/s.
--- etape but="Durée du freinage" ---
$t = \dfrac{25}{5} = 5$ s.
--- etape but="Aire du triangle" ---
$d = \dfrac{1}{2} \times 5 \times 25 = 62{,}5$ m, comme avec la formule : $\dfrac{25^{2}}{2 \times 5} = 62{,}5$ m.
:::

:::estompe ref=K36 kp=PHYS-102.C4:freinage montrer=1 parties=b,c titre="Un métro entre en station, avec de l'aide"
La vitesse est convertie ; trouve la durée, puis la distance.
--- etape but="Convertir" ---
$\dfrac{72}{3{,}6} = 20$ m/s.
--- etape but="Durée du freinage" ---
$\dfrac{20}{1{,}25} = 16$ s.
--- etape but="Aire du triangle" ---
$\dfrac{1}{2} \times 16 \times 20 = 160$ m.
:::

:::piege ref=K38 kp=PHYS-102.C4:freinage confiance=oui titre="Six secondes après le coup de frein"
--- apres ---
La formule ne sait pas que la voiture est arrêtée : à $t = 6$ s, elle lui donne une vitesse de $-10$ m/s. Cherche l'instant de l'arrêt avant de calculer une position.
:::

:::carte ref=K37 kp=PHYS-102.C4:freinage titre="À toi, sans aide"
La vitesse est donnée en km/h. La formule, elle, attend des m/s.
:::

:::carte ref=K39 kp=PHYS-102.C4:distance-arret lire=def-distance-arret titre="Avant de freiner, il faut réagir"
La distance d'arrêt additionne deux morceaux : la distance de réaction, parcourue pendant le temps de réaction $t_r$, puis la distance de freinage.
$$v_0 \, t_r + \dfrac{v_0^{2}}{2 \lvert a \rvert}$$
:::

:::pont ref=K40 kp=PHYS-102.C4:distance-arret domaine=physique titre="Lire le tableau de la Sécurité routière"
| Vitesse | Réaction | Freinage |
|---|---|---|
| $50$ km/h | $14$ m | $14$ m |
| $90$ km/h | $25$ m | $45$ m |
| $130$ km/h | $36$ m | $93$ m |
--- apres ---
La réaction est multipliée par $1{,}8$, comme la vitesse ; le freinage par $3{,}2$, presque $1{,}8^{2}$. Une colonne grandit avec la vitesse, l'autre avec son carré : tu sais maintenant lire ce tableau, pas seulement le retenir.
:::

:::carte ref=K41 kp=PHYS-102.C4:distance-arret titre="Réagir, puis freiner"
Calcule les deux distances séparément, puis additionne.
:::

:::pont ref=K42 kp=PHYS-102.C4:distance-arret domaine=info titre="Le tableau officiel en Python"
Une fonction Python peut recalculer tout le tableau. Encore faut-il que chaque unité et chaque parenthèse soit à sa place.
--- apres ---
Avec `a = 7` et une seconde de réaction, cette fonction rend $28$, $70$ et $129$ m pour $50$, $90$ et $130$ km/h, une fois arrondie : le tableau de la Sécurité routière.
:::

:::memo ref=K43 kp=PHYS-102.C4:freinage titre="À retenir : le carré de la vitesse"
:::

:::recap refs=K37,P5 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S6}

:::classer ref=K44 kp=PHYS-102.C4:aire-vitesse titre="Pente, aire ou hauteur ?"
Un seul graphe répond à trois questions. Encore faut-il regarder au bon endroit.
:::

:::recap refs=K06,K23,K30,K41 titre="Tout le chapitre, mélangé"
:::
