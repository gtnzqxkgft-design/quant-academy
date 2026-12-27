## Tout tombe pareil {#S1}

:::mission ref=K01 kp=PHYS-102.C5:duree-chute retour=S7 titre="110 mètres de vide à Brême"
Des scientifiques lâchent leurs expériences dans ce tube : pendant la chute, à bord, rien ne pèse. Choisis une réponse et indique ta confiance : à la fin du chapitre, tu sauras la calculer, puis la retrouver avec un programme de dix lignes.
--- apres ---
$\sqrt{\dfrac{2 \times 110}{9{,}81}} \approx 4{,}74$ s, avec une arrivée à environ $167$ km/h. Et sans formule ? Pas à pas, sur la même durée, la chute simulée mesure $121$ m avec $10$ pas, $112{,}2$ m avec $50$, $110{,}22$ m avec $500$. L'écart suit le pas : tu sais maintenant lequel choisir.
:::

:::predire ref=K02 kp=PHYS-102.C5:acceleration-g confiance=oui titre="Un marteau et une plume sur la Lune"
L'expérience a été filmée à la fin de la dernière sortie d'Apollo 15.
--- apres ---
Ils arrivent ensemble. Un objet soumis à la seule pesanteur, sans air ni moteur, est en **chute libre**.
:::

:::carte ref=K03 kp=PHYS-102.C5:acceleration-g lire=prop-g titre="Une seule accélération pour tous"
En chute libre, tous les objets d'un même lieu ont la même accélération, vers le bas. Sa valeur se note $g$, toujours positive : $9{,}81$ m/s² sur la Terre, $3{,}73$ sur Mars, $1{,}62$ sur la Lune. Sans vitesse de départ :
$$v = g t \qquad \text{et} \qquad d = \dfrac{1}{2} g t^{2}.$$
:::

:::manipuler modele=acceleration ref=K04 kp=PHYS-102.C5:acceleration-g titre="Quel est cet astre ?" confiance=oui v0=0 a=9.5 a_min=1 a_max=12 a_pas=0.5 t=3 t_max=3 lettre=d x_min=0 x_max=60
Le caillou est tombé de $18$ m en $3$ s. Règle l'accélération pour retrouver cette hauteur de chute $d$ à la fin des $3$ s.
--- apres ---
Mesurer une chute, c'est peser un astre : une hauteur, une durée, et l'on connaît $g$. Aucun besoin de savoir ce qui tombe.
:::

:::piege ref=K05 kp=PHYS-102.C5:acceleration-g confiance=oui titre="Deux fois plus lourd"
--- apres ---
Attirée deux fois plus, deux fois plus dure à mettre en mouvement : la masse disparaît. C'est vrai pour une bille comme pour un rocher.
:::

:::carte ref=K06 kp=PHYS-102.C5:acceleration-g titre="Le signe, c'est l'axe qui décide"
$g$ est toujours un nombre positif. L'accélération, elle, a un signe : il dépend du sens dans lequel tu orientes l'axe vertical.
:::

:::carte ref=K07 kp=PHYS-102.C5:duree-chute titre="À toi : la hauteur de chute"
C'est le triangle sous la vitesse, avec $g$ à la place de $a$.
:::

:::memo ref=K08 kp=PHYS-102.C5:acceleration-g titre="À retenir : ce qui change g"
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## Combien de temps, à quelle vitesse {#S2}

:::predire ref=K09 kp=PHYS-102.C5:duree-chute confiance=oui titre="Deux fois plus haut"
Imagine la pierre au milieu de sa chute : elle va déjà vite.
--- apres ---
Hauteur double, durée multipliée par $\sqrt{2} \approx 1{,}4$ seulement. Une racine carrée se cache dans la durée : on va la faire apparaître.
:::

:::exemple kp=PHYS-102.C5:duree-chute ref=K10 pourquoi_apres=1 titre="De la hauteur à la durée"
Un objet est lâché d'une hauteur $h$. Au bout de combien de temps touche-t-il le sol, et à quelle vitesse ?
--- etape but="Écrire l'arrivée" ---
La hauteur tombée vaut $h$ : $\dfrac{1}{2} g t^{2} = h$.
--- etape but="Isoler le carré" ---
$t^{2} = \dfrac{2h}{g}$.
--- etape but="Prendre la racine" ---
La durée est positive : $t = \sqrt{\dfrac{2h}{g}}$.
--- etape but="En déduire la vitesse" ---
$v = g t = \sqrt{2 g h}$.
:::

:::carte ref=K11 kp=PHYS-102.C5:duree-chute lire=prop-chute titre="Une racine, pas une proportion"
$$t = \sqrt{\dfrac{2h}{g}} \qquad \text{et} \qquad v = \sqrt{2 g h}$$
Dans le module sur les ordres de grandeur, l'analyse des unités donnait $t = k \sqrt{\dfrac{h}{g}}$ sans dire combien vaut $k$. Voilà la réponse : $k = \sqrt{2}$.
:::

:::exemple kp=PHYS-102.C5:vitesse-arrivee ref=K12 pourquoi_apres=1 titre="Du haut d'une falaise, résolu"
Exemple fictif. On lâche un caillou d'une falaise de $45$ m, sans tenir compte de l'air. Quand arrive-t-il, et à quelle vitesse ?
--- etape but="La durée" ---
$t = \sqrt{\dfrac{2 \times 45}{9{,}81}} \approx 3{,}03$ s.
--- etape but="La vitesse en m/s" ---
$v = g t = 9{,}81 \times 3{,}03 \approx 29{,}7$ m/s.
--- etape but="La vitesse en km/h" ---
$29{,}7 \times 3{,}6 \approx 107$ km/h.
:::

:::estompe ref=K13 kp=PHYS-102.C5:vitesse-arrivee montrer=1 titre="Un boulon tombe d'une grue, avec de l'aide"
La durée est posée ; termine le calcul, puis passe à la vitesse.
--- etape but="Poser la durée" ---
$t = \sqrt{\dfrac{2 \times 35}{9{,}81}}$.
--- etape but="La calculer" ---
$t = \sqrt{7{,}136} \approx 2{,}67$ s.
--- etape but="En déduire la vitesse" ---
$v = 9{,}81 \times 2{,}67 \approx 26$ m/s.
:::

:::piege ref=K14 kp=PHYS-102.C5:vitesse-arrivee confiance=oui titre="La tuile et le vélo"
--- apres ---
Avec $g$ en m/s² et $h$ en m, la formule donne toujours des m/s. Le nombre était juste, l'unité non.
:::

:::carte ref=K15 kp=PHYS-102.C5:duree-chute titre="À toi : la durée"
Pars de $\dfrac{1}{2} g t^{2} = h$ si tu as oublié la formule : elle se retrouve en deux lignes.
:::

:::pont ref=K17 kp=PHYS-102.C5:duree-chute domaine=physique titre="Tomber au ralenti sur la Lune"
Sur le film d'Apollo 15, le marteau semble tomber au ralenti. Le film n'est pas truqué : c'est la pesanteur qui est faible.
--- apres ---
$1{,}41$ s contre $0{,}57$ s : environ $2{,}5$ fois plus longtemps. Pourtant $g$ est $6$ fois plus petite : la durée ne suit que sa racine carrée. La hauteur, elle, disparaît du rapport.
:::

:::carte ref=K16 kp=PHYS-102.C5:vitesse-arrivee titre="À toi : la vitesse"
Deux chemins mènent au même nombre. Choisis le tien.
:::

:::recap refs=K07,P2 titre="Sans regarder"
:::

## Lancer vers le haut {#S3}

:::predire ref=K18 kp=PHYS-102.C5:lancer-vertical confiance=oui titre="L'instant du sommet"
La balle monte, s'arrête un instant, redescend.
--- apres ---
La vitesse traverse zéro, l'accélération ne bouge pas. Montée, sommet et descente ne sont qu'un seul mouvement, avec la même accélération du début à la fin.
:::

:::carte kp=PHYS-102.C5:lancer-vertical figure=lancer-vertical lire=prop-lancer titre="Un seul mouvement"
L'axe est orienté vers le haut, donc $a = -g$ du début à la fin :
$$v(t) = v_0 - g t.$$
Le sommet arrive quand $v = 0$, à l'instant $t = \dfrac{v_0}{g}$. La descente jusqu'au départ dure autant que la montée.
:::

:::carte ref=K19 kp=PHYS-102.C5:lancer-vertical titre="La hauteur à chaque instant"
C'est l'équation du chapitre précédent, avec $-g$ à la place de $a$ :
$$y(t) = y_0 + v_0 t - \dfrac{1}{2} g t^{2}.$$
:::

:::manipuler modele=acceleration ref=K20 kp=PHYS-102.C5:lancer-vertical titre="Lancer une balle sur la Lune" v0=6.5 v0_min=6.5 v0_max=10 v0_pas=0.1 a=-1.62 t=5 t_max=8 lettre=y v_min=-8 v_max=10 x_min=0 x_max=35
Le trait du temps est à $5$ s. Règle la vitesse de départ pour que la balle soit pile à son sommet à cet instant.
--- apres ---
Au sommet, la droite de la vitesse coupe l'axe, et la courbe de la hauteur est au plus haut. L'aire sous la vitesse, avant cet instant, est la hauteur gagnée.
:::

:::exemple kp=PHYS-102.C5:lancer-vertical ref=K21 pourquoi_apres=1 titre="Une balle à 15 m/s, résolu"
On lance une balle vers le haut à $15$ m/s, sur la Terre, sans air. Quand est-elle au sommet, et à quelle hauteur ?
--- etape but="Durée de la montée" ---
Elle perd $9{,}81$ m/s par seconde : $t = \dfrac{15}{9{,}81} \approx 1{,}53$ s.
--- etape but="Hauteur du sommet" ---
$\dfrac{v_0^{2}}{2g} = \dfrac{15^{2}}{2 \times 9{,}81} = \dfrac{225}{19{,}62} \approx 11{,}5$ m.
:::

:::estompe ref=K22 kp=PHYS-102.C5:lancer-vertical montrer=1 titre="La catapulte de Brême, avec de l'aide"
Pour doubler la durée d'une expérience, la tour ne la lâche pas d'en haut : elle la lance d'en bas, en un quart de seconde. La vitesse est convertie ; termine.
--- etape but="Convertir" ---
$\dfrac{168}{3{,}6} \approx 46{,}67$ m/s.
--- etape but="Durée de la montée" ---
$\dfrac{46{,}67}{9{,}81} \approx 4{,}76$ s.
--- etape but="Montée et descente" ---
$2 \times 4{,}76 \approx 9{,}5$ s. Le laboratoire annonce $9{,}3$ s.
--- etape but="Hauteur" ---
$\dfrac{46{,}67^{2}}{2 \times 9{,}81} \approx 111$ m.
:::

:::piege ref=K23 kp=PHYS-102.C5:lancer-vertical confiance=oui titre="Quand la balle repasse"
--- apres ---
Même hauteur, même vitesse, sens opposé. Sans air, une balle lancée en l'air revient aussi vite qu'elle est partie.
:::

:::carte ref=K24 kp=PHYS-102.C5:lancer-vertical titre="À toi, sans aide"
Tu connais déjà ce calcul : c'est une distance de freinage, à la verticale.
:::

:::pont ref=K25 kp=PHYS-102.C5:lancer-vertical domaine=physique titre="Flotter dans un avion"
L'Airbus A310 Zero-G monte, réduit ses moteurs et suit la trajectoire d'un objet lancé. L'avion et ses passagers tombent ensemble : ils flottent, même pendant la montée.
--- apres ---
Environ $590$ m de montée, autant de descente, pour $22$ s sans poids. Onze secondes de chute depuis le sommet suffisent pour le calcul : la montée est la descente à l'envers.
:::

:::memo ref=K26 kp=PHYS-102.C5:lancer-vertical titre="À retenir : l'aller et le retour"
:::

:::recap refs=K15,P3 titre="Sans regarder"
:::

## Quand l'air s'en mêle {#S4}

:::predire ref=K27 kp=PHYS-102.C5:limites-modele confiance=oui titre="Un saut depuis la stratosphère"
Là-haut, l'air est si rare qu'il ne freine presque pas. Plus bas, c'est une autre histoire.
--- apres ---
$1\,357{,}6$ km/h mesurés, contre $3\,040$ sans air. La formule n'est pas fausse : elle répond à une autre question, celle d'une chute dans le vide.
:::

:::carte ref=K28 kp=PHYS-102.C5:limites-modele lire=def-vitesse-limite titre="La vitesse limite"
Le freinage de l'air grandit avec la vitesse. L'objet accélère donc de moins en moins, jusqu'à ce que l'air compense exactement la pesanteur. Sa vitesse ne change plus : c'est sa **vitesse limite**. Pour un parachutiste à plat ventre, environ $200$ km/h.
:::

:::carte ref=K29 kp=PHYS-102.C5:limites-modele titre="Jusqu'où croire la formule ?"
Calcule quand la formule sans air donnerait déjà cette vitesse : au-delà, elle n'a plus aucun sens.
:::

:::piege ref=K31 kp=PHYS-102.C5:limites-modele confiance=oui titre="La pluie à 700 km/h"
--- apres ---
Un résultat absurde est une bonne nouvelle : il montre qu'une hypothèse ne tient pas. Ici, c'est « sans air ».
:::

:::classer ref=K30 kp=PHYS-102.C5:limites-modele titre="Bon modèle ou mauvais modèle ?"
Un modèle n'est pas vrai ou faux : il convient, ou non, à une situation.
:::

:::recap refs=K11,K03 titre="Mélange : les sections précédentes"
:::

## Avancer pas à pas {#S5}

:::predire ref=K32 kp=PHYS-102.C5:pas-a-pas confiance=oui titre="Sans aucune formule"
Avec l'air, il n'y a plus de formule simple. Que peut-on encore faire ?
--- apres ---
Pendant un dixième de seconde, on fait comme si la vitesse ne changeait pas. Puis on la corrige, et on recommence. C'est la simulation pas à pas.
:::

:::carte ref=K33 kp=PHYS-102.C5:pas-a-pas lire=def-pas-a-pas titre="Deux lignes, à répéter"
Choisis une petite durée, le pas $\Delta t$. À chaque pas, dans cet ordre :

1. la vitesse change de $a \times \Delta t$ ;
2. la position change de $v \times \Delta t$, avec la **nouvelle** vitesse.
:::

:::exemple kp=PHYS-102.C5:pas-a-pas ref=K34 pourquoi_apres=2 titre="Deux pas à la main"
On lâche une balle de $20$ m. Pour calculer à la main : $g = 10$ m/s², pas de $0{,}5$ s, axe vers le haut. À chaque pas, la vitesse change de $-10 \times 0{,}5 = -5$ m/s.
--- etape but="Premier pas" ---
$v = 0 - 5 = -5$ m/s, puis $y = 20 - 5 \times 0{,}5 = 17{,}5$ m.
--- etape but="Deuxième pas, la vitesse" ---
$v = -5 - 5 = -10$ m/s.
--- etape but="Deuxième pas, la position" ---
$y = 17{,}5 - 10 \times 0{,}5 = 12{,}5$ m.
:::

:::estompe ref=K35 kp=PHYS-102.C5:pas-a-pas montrer=1 titre="Le troisième pas, avec de l'aide"
La balle continue sa chute. Tu as son état ; fais le pas suivant.
--- etape but="L'état de départ" ---
$v = -10$ m/s et $y = 12{,}5$ m.
--- etape but="La vitesse d'abord" ---
$v = -10 - 5 = -15$ m/s.
--- etape but="Puis la position" ---
$y = 12{,}5 - 15 \times 0{,}5 = 5$ m. La formule dit $8{,}75$ m : le pas est encore trop grand.
:::

:::python kp=PHYS-102.C5:pas-a-pas titre="Les deux mêmes lignes en Python"
```python
v = 0
y = 40      # en m
dt = 1      # en s
for k in range(2):
    v = v - 10 * dt
    y = y + v * dt
print(y)
```
```sortie
10
```
--- apres ---
Premier tour : $v = -10$, $y = 30$. Second tour : $v = -20$, $y = 10$. La boucle ne connaît ni carré ni racine : elle ne fait qu'additionner.
:::

:::carte ref=K36 kp=PHYS-102.C5:pas-a-pas titre="À toi : un pas complet"
La vitesse de départ n'est plus nulle, mais les deux lignes sont les mêmes.
:::

:::piege ref=K37 kp=PHYS-102.C5:pas-a-pas confiance=oui titre="Nombre de pas, durée d'un pas"
--- apres ---
On choisit le nombre de pas $n$, et l'on en déduit leur durée : `dt = duree / n`. Beaucoup de pas, donc des pas courts.
:::

:::carte ref=K38 kp=PHYS-102.C5:pas-a-pas titre="La balle qui monte toute seule"
Un programme faux ne prévient pas : il affiche un résultat. À toi de voir qu'il est impossible, puis de trouver la ligne coupable.
:::

:::pont ref=K39 kp=PHYS-102.C5:pas-a-pas domaine=finance titre="Une épargne avance aussi pas à pas"
Un solde qui rapporte des intérêts et reçoit des versements se simule comme une chute : un état, deux lignes, une boucle.
--- apres ---
Avec le versement avant les intérêts, on trouverait $1\,223{,}11$ €. Ici, les deux ordres décrivent deux contrats : versement en fin ou en début de mois. Le programme ne sait pas lequel est le bon ; toi, si.
:::

:::recap refs=K33,P4 titre="Sans regarder"
:::

## Un pas plus petit {#S6}

:::manipuler modele=pas_a_pas ref=K40 kp=PHYS-102.C5:erreur-pas titre="Du plongeoir de 10 mètres" confiance=oui x0=10 v0=0 a=-9.81 dt=0.4 dt_min=0.1 dt_max=0.4 dt_pas=0.1 t_max=1.2 lettre=y x_min=0 x_max=10
Note l'écart final pour un pas de $0{,}4$ s, puis pour $0{,}2$ s. Compare les deux nombres. Vérifie avec $0{,}1$ s.
--- apres ---
Pas deux fois plus petit, écart deux fois plus petit. On ne supprime jamais l'erreur, mais on choisit sa taille.
:::

:::carte ref=K41 kp=PHYS-102.C5:erreur-pas lire=prop-ecart titre="L'écart suit le pas"
Pour une même durée de chute, l'écart entre la simulation et la formule est proportionnel au pas. Deux fois plus de pas, deux fois moins d'écart. Dix fois plus de pas, dix fois moins.
:::

:::carte ref=K42 kp=PHYS-102.C5:erreur-pas figure=chute-pas-a-pas titre="D'où vient l'écart ?"
La courbe est la vraie chute ; les points sont ceux du programme. Ils partent ensemble, puis se séparent un peu plus à chaque pas.
:::

:::python kp=PHYS-102.C5:pas-a-pas titre="La chute dans une fonction"
```python
def chute(duree, n):
    dt = duree / n
    v = 0
    y = 0
    for k in range(n):
        v = v - 10 * dt
        y = y + v * dt
    return -y


print(chute(2, 2))
```
```sortie
30.0
```
--- apres ---
La formule donne $\dfrac{1}{2} \times 10 \times 2^{2} = 20$ m : avec deux pas, l'écart est de $10$ m. `chute(2, 200)` donne $20{,}1$ m : cent fois plus de pas, cent fois moins d'écart.
:::

:::carte ref=K43 kp=PHYS-102.C5:erreur-pas titre="Choisir le nombre de pas"
Dans l'autre sens : tu fixes la précision, et tu cherches combien de pas elle coûte.
:::

:::piege ref=K44 kp=PHYS-102.C5:erreur-pas confiance=oui titre="Un million de pas"
--- apres ---
Deux erreurs à ne pas confondre : celle du découpage, qu'un pas plus petit réduit, et celle du modèle, qu'aucun pas ne corrige.
:::

:::carte ref=K46 kp=PHYS-102.C5:pas-a-pas titre="Ajouter l'air"
Le vrai intérêt de la méthode : elle marche encore quand il n'y a plus de formule simple.
:::

:::pont ref=K45 kp=PHYS-102.C5:erreur-pas domaine=ia titre="L'intelligence artificielle apprend pas à pas"
Un modèle corrige ses nombres par petites étapes, dans la direction qui diminue son erreur. Voici la même idée avec un seul nombre, dans un exemple fictif.
--- apres ---
Avec un facteur $1{,}1$ et un départ à $4$, on obtiendrait $-4{,}8$, puis $5{,}76$, puis environ $-6{,}91$ : on s'éloigne à chaque étape. Dans la chute, un grand pas donne une réponse grossière ; ici, il fait tout exploser.
:::

:::recap refs=K43,P5 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S7}

:::classer ref=K47 kp=PHYS-102.C5:limites-modele titre="Formule ou simulation ?"
Une seule question à te poser : l'accélération reste-t-elle constante ?
:::

:::recap refs=K16,K24,K36,K41 titre="Tout le chapitre, mélangé"
:::
