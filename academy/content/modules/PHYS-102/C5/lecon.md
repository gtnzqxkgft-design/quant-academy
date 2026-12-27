## Tout tombe pareil {#S1}

:::presentation
Où ? Quand ? Dans quelle direction ? Et si la vitesse change ? Tu as déjà quatre réponses. Ce chapitre les applique au plus vieux mouvement accéléré du monde : la chute. Tu vas prévoir la durée et la vitesse d'une chute de 110 mètres dans le vide, lancer une capsule vers le haut, comprendre pourquoi un parachutiste cesse d'accélérer. Puis tu poseras la dernière question du module : et si l'on n'a plus de formule ? Un ordinateur avance alors pas à pas, vitesse puis position, des milliers de fois. C'est ainsi que l'on calcule une trajectoire de fusée, et tu vas écrire ton premier programme de ce genre en dix lignes.
:::

:::objectifs
- Dire pourquoi tous les objets tombent avec la même accélération dans le vide, et choisir la bonne valeur de $g$ selon l'astre.
- Calculer la durée d'une chute, sa hauteur et la vitesse d'arrivée, en m/s et en km/h.
- Étudier un objet lancé vers le haut : durée de la montée, hauteur du sommet, vitesse au retour.
- Dire quand l'air rend la formule fausse, et ce qu'est une vitesse limite.
- Simuler une chute pas à pas avec une boucle Python, et prévoir comment l'écart avec la formule change avec le pas.
:::

Les données sur la tour de Brême viennent de l'ESA et du ZARM, celles d'Apollo 15 et des pesanteurs de la Lune et de Mars de la NASA, celles du saut de Felix Baumgartner et des parachutistes de la Fédération aéronautique internationale, celles du vol parabolique du CNES. Les autres objets sont des exemples fictifs.

Le 2 août 1971, sur la Lune, l'astronaute David Scott tient un marteau de $1{,}32$ kg dans une main et une plume de faucon dans l'autre. Il les lâche ensemble. Ils touchent le sol ensemble. Sur Terre, la plume flotterait : c'est l'air qui la retient, pas sa légèreté.

:::definition id=def-chute-libre titre="Chute libre"
Un objet est en **chute libre** quand la pesanteur est la seule à agir sur lui : pas d'air qui freine, pas de moteur, pas de main qui retient. Un objet lancé vers le haut est aussi en chute libre dès qu'il a quitté la main, même pendant qu'il monte.
:::

:::propriete id=prop-g titre="Une seule accélération pour tous" admis="mit-8-01sc"
En un même lieu, tous les objets en chute libre ont la même accélération, verticale et dirigée vers le bas. Sa valeur se note $g$ ; elle est toujours positive. Elle ne dépend ni de la masse, ni de la forme, ni de la matière de l'objet.
:::

Pourquoi la masse ne compte-t-elle pas ? Un objet deux fois plus lourd est attiré deux fois plus fort. Mais il est aussi deux fois plus difficile à mettre en mouvement. Les deux effets se compensent exactement. En revanche, $g$ dépend de l'astre :

| Astre | $g$ (m/s²) |
|---|---|
| Terre | $9{,}81$ |
| Mars | $3{,}73$ |
| Lune | $1{,}62$ |

Sur la Terre, un objet en chute libre gagne donc $9{,}81$ m/s à chaque seconde, environ $35$ km/h par seconde. En partant de l'arrêt, sa vitesse après la durée $t$ vaut $g t$, et la hauteur dont il est tombé vaut $d(t) = \dfrac{1}{2} g t^2$ : ce sont les formules du chapitre précédent, avec une accélération de $g$.

:::exemple titre="La même seconde, trois astres"
On lâche un caillou. Quelle est sa vitesse après $3$ s de chute sur la Terre, sur Mars et sur la Lune ?

--- solution ---

La vitesse vaut $g t$, avec $t = 3$ s.

1. Terre : $9{,}81 \times 3 \approx 29{,}4$ m/s, environ $106$ km/h.
2. Mars : $3{,}73 \times 3 \approx 11{,}2$ m/s, environ $40$ km/h, si l'on néglige sa mince atmosphère.
3. Lune : $1{,}62 \times 3 \approx 4{,}9$ m/s, environ $17$ km/h.
:::

**Le signe.** Avec un axe vertical orienté vers le **haut**, noté $y$, un objet qui tombe a une vitesse négative et une accélération de $-g$ : environ $-9{,}81$ m/s² sur la Terre. C'est le choix habituel dans les programmes. Quand on veut seulement la hauteur dont l'objet est tombé, on compte $d$ vers le bas, en positif.

:::point id=P1 type=nombre reponse="14.9" unite="m/s" tolerance="0.05"
Sur Mars, $g = 3{,}73$ m/s². On lâche un caillou et on néglige l'air. Quelle est sa vitesse après $4$ s de chute, en m/s ? Arrondis au dixième.
:::

## Combien de temps, à quelle vitesse {#S2}

Dans l'autre sens, maintenant : on connaît la hauteur, on cherche la durée et la vitesse d'arrivée.

:::propriete id=prop-chute titre="Durée de chute et vitesse d'arrivée"
Un objet lâché sans vitesse d'une hauteur $h$, en chute libre, touche le sol au bout de la durée
$$t = \sqrt{\dfrac{2h}{g}},$$
à la vitesse
$$v = g t = \sqrt{2 g h}.$$
:::

:::demonstration de=prop-chute
**Idée.** Écrire que la hauteur de chute vaut $h$, puis isoler $t$.

1. La hauteur tombée vaut $\dfrac{1}{2} g t^2$. Au moment de l'arrivée, elle vaut $h$ : $\dfrac{1}{2} g t^2 = h$.
2. On multiplie par $2$ et on divise par $g$ : $t^2 = \dfrac{2h}{g}$.
3. La durée est positive : $t = \sqrt{\dfrac{2h}{g}}$.
4. La vitesse vaut $v = g t$. Son carré vaut $v^2 = g^2 t^2 = g^2 \times \dfrac{2h}{g} = 2 g h$, donc $v = \sqrt{2 g h}$.
:::

Dans le module sur les ordres de grandeur, l'analyse des unités avait donné la forme $t = k \sqrt{\dfrac{h}{g}}$, sans pouvoir dire combien vaut $k$. Voici la réponse : $k = \sqrt{2} \approx 1{,}41$.

:::exemple titre="Un caillou du haut d'une falaise"
Exemple fictif. On lâche un caillou d'une falaise de $45$ m, et on néglige l'air. Combien de temps tombe-t-il ? À quelle vitesse arrive-t-il ?

--- solution ---

1. Durée : $t = \sqrt{\dfrac{2 \times 45}{9{,}81}} \approx \sqrt{9{,}174} \approx 3{,}03$ s.
2. Vitesse : $v = g t = 9{,}81 \times 3{,}03 \approx 29{,}7$ m/s.
3. En km/h : $29{,}7 \times 3{,}6 \approx 107$ km/h. La formule donne des m/s : une vitesse en km/h demande toujours cette dernière étape.
:::

:::attention
D'une hauteur double, la chute ne dure pas deux fois plus longtemps. La durée suit la racine de la hauteur : elle est multipliée par $\sqrt{2} \approx 1{,}41$. De $5$ m, on tombe en une seconde environ ; de $10$ m, en $1{,}4$ s ; pour deux secondes, il faut environ $20$ m. Hauteur quadruple, durée double.
:::

:::exemple titre="Le marteau d'Apollo 15"
David Scott lâche le marteau d'environ $1{,}6$ m. Combien de temps tombe-t-il sur la Lune ? Et sur la Terre, sans air ?

--- solution ---

1. Lune : $\sqrt{\dfrac{2 \times 1{,}6}{1{,}62}} \approx 1{,}41$ s.
2. Terre : $\sqrt{\dfrac{2 \times 1{,}6}{9{,}81}} \approx 0{,}57$ s.
3. La chute dure environ $2{,}5$ fois plus longtemps sur la Lune : c'est $\sqrt{\dfrac{9{,}81}{1{,}62}} \approx 2{,}46$, et la hauteur n'y change rien.
:::

:::point id=P2 type=nombre reponse="1.6" unite="s" tolerance="0.05"
Un pot de fleurs tombe d'un balcon situé à $12$ m du sol. On néglige l'air et on prend $g = 9{,}81$ m/s². Combien de temps dure sa chute, en secondes ? Arrondis au dixième.
:::

## Lancer vers le haut {#S3}

Lance une balle vers le haut. Elle ralentit, s'arrête un instant au sommet, puis redescend de plus en plus vite. On dirait trois mouvements. Il n'y en a qu'un : du début à la fin, l'accélération vaut $-g$.

:::propriete id=prop-lancer titre="L'objet lancé vers le haut"
L'axe $y$ est orienté vers le haut. Un objet part de la hauteur $y_0$ avec la vitesse $v_0 > 0$, en chute libre :
$$v(t) = v_0 - g t$$
$$y(t) = y_0 + v_0 t - \dfrac{1}{2} g t^2$$
Il atteint son sommet à l'instant $t = \dfrac{v_0}{g}$, à une hauteur $\dfrac{v_0^{2}}{2g}$ au-dessus du départ. La descente jusqu'à la hauteur de départ dure autant que la montée, et l'objet y repasse à la vitesse $-v_0$.
:::

:::demonstration de=prop-lancer
**Idée.** Reprendre les équations du mouvement uniformément accéléré avec $a = -g$ : la montée est un freinage.

1. Avec $a = -g$ : $v(t) = v_0 - g t$ et $y(t) = y_0 + v_0 t - \dfrac{1}{2} g t^2$.
2. Au sommet, l'objet ne monte plus et ne descend pas encore : $v(t) = 0$, donc $t = \dfrac{v_0}{g}$.
3. La hauteur gagnée est une distance de freinage, avec la décélération $g$ : $\dfrac{v_0^{2}}{2g}$.
4. L'objet repasse au départ quand $v_0 t - \dfrac{1}{2} g t^2 = 0$, soit $t \left( v_0 - \dfrac{1}{2} g t \right) = 0$. La solution $t = 0$ est le lancer ; l'autre est $t = \dfrac{2 v_0}{g}$, le double de la durée de montée.
5. À cet instant, $v = v_0 - g \times \dfrac{2 v_0}{g} = -v_0$ : même vitesse qu'au départ, dans l'autre sens.
:::

:::attention
Au sommet, la vitesse est nulle, mais pas l'accélération. Si elle l'était aussi, la vitesse ne changerait plus : la balle resterait suspendue en l'air. Zéro n'est qu'une valeur que la vitesse traverse, en passant du positif au négatif.
:::

:::exemple titre="Une balle lancée à 15 m/s"
On lance une balle vers le haut à $15$ m/s et on néglige l'air. Quand atteint-elle son sommet, et à quelle hauteur au-dessus de la main ?

--- solution ---

1. Durée de la montée : $t = \dfrac{15}{9{,}81} \approx 1{,}53$ s.
2. Hauteur : $\dfrac{15^2}{2 \times 9{,}81} = \dfrac{225}{19{,}62} \approx 11{,}5$ m, la hauteur d'un immeuble de quatre étages.
3. Elle revient dans la main après $2 \times 1{,}53 \approx 3{,}06$ s, à $-15$ m/s.
:::

:::exemple titre="La catapulte de Brême"
Sous la tour de Brême, une catapulte lance la capsule vers le haut à $168$ km/h. En montant puis en retombant, elle reste en chute libre bien plus longtemps que si on la lâchait d'en haut. Combien de temps, d'après la formule ?

--- solution ---

1. $\dfrac{168}{3{,}6} \approx 46{,}7$ m/s.
2. Montée : $\dfrac{46{,}7}{9{,}81} \approx 4{,}76$ s. Avec la descente : $2 \times 4{,}76 \approx 9{,}5$ s.
3. Hauteur atteinte : $\dfrac{46{,}67^2}{2 \times 9{,}81} \approx 111$ m, à peu près la hauteur de chute de la tour. Le ZARM annonce $9{,}3$ s : la formule donne le bon ordre de grandeur, à environ $2$ % près.
:::

Pendant toute la montée, la capsule est en chute libre : à bord, rien ne pèse. Un avion peut faire la même chose. L'Airbus A310 Zero-G des vols paraboliques du CNES monte, réduit ses moteurs et suit la trajectoire d'un objet lancé : ses passagers flottent pendant $22$ s, onze en montant et onze en descendant. Vers le haut, il part donc à environ $9{,}81 \times 11 \approx 108$ m/s, et son sommet se trouve environ $590$ m plus haut que le début de la parabole.

:::point id=P3 type=nombre reponse="20.4" unite="m" tolerance="0.05"
On lance une balle vers le haut à $20$ m/s. On néglige l'air et on prend $g = 9{,}81$ m/s². Quelle hauteur maximale atteint-elle au-dessus du point de départ, en mètres ? Arrondis au dixième.
:::

## Quand l'air s'en mêle {#S4}

Le 14 octobre 2012, Felix Baumgartner saute d'un ballon et fait $36\,402{,}6$ m de chute libre, au sens des parachutistes : sans ouvrir son parachute. Sans air, la formule donnerait une vitesse d'arrivée de $\sqrt{2 \times 9{,}81 \times 36\,402{,}6} \approx 845$ m/s, environ $3\,040$ km/h. Sa vitesse maximale mesurée est de $1\,357{,}6$ km/h, moins de la moitié. L'air est passé par là.

L'air freine l'objet, et ce freinage grandit très vite avec la vitesse. Au début de la chute, il est presque nul : l'accélération vaut $g$. Puis il augmente, et l'objet accélère de moins en moins. Quand il compense exactement la pesanteur, l'accélération devient nulle : la vitesse ne change plus.

:::definition id=def-vitesse-limite titre="Vitesse limite"
La **vitesse limite** d'un objet qui tombe dans l'air est la vitesse constante qu'il finit par atteindre, quand le freinage de l'air compense la pesanteur. À partir de là, son mouvement est uniforme. Pour un parachutiste à plat ventre, parachute fermé, elle vaut environ $200$ km/h.
:::

:::exemple titre="Jusqu'où croire la formule ?"
Un parachutiste saute. D'après la formule sans air, au bout de combien de temps atteindrait-il $200$ km/h ?

--- solution ---

1. $\dfrac{200}{3{,}6} \approx 55{,}6$ m/s.
2. $t = \dfrac{55{,}6}{9{,}81} \approx 5{,}7$ s, après environ $157$ m de chute.
3. En réalité, il met plus longtemps, car l'air le freine déjà bien avant. Au bout de vingt secondes, la formule annonce $9{,}81 \times 20 \approx 196$ m/s, plus de $700$ km/h : elle n'a plus aucun sens.
:::

Un modèle n'est pas vrai ou faux : il est bon **dans certaines conditions**. La chute sans air convient pour un objet dense et compact qui tombe de quelques mètres, ou partout où il n'y a pas d'air : dans le tube de Brême, sur la Lune. Elle ne convient ni à une feuille, ni à un parachutiste, ni à la pluie.

## Avancer pas à pas {#S5}

Pour une chute sans air, on a une formule. Dès que l'air s'en mêle, l'accélération change à chaque instant et les formules du chapitre précédent ne marchent plus. Une fusée, dont la masse et la poussée changent, pose le même problème. La parade est une idée que tu connais déjà : découper le temps en tranches si courtes que presque rien n'a le temps de changer.

:::definition id=def-pas-a-pas titre="Simulation pas à pas"
On choisit une petite durée $\Delta t$, le **pas**. À partir de la position et de la vitesse de départ, on répète, dans cet ordre :

1. la vitesse change de $a \times \Delta t$ ;
2. la position change de $v \times \Delta t$, avec la **nouvelle** vitesse.

Une durée totale découpée en $n$ pas donne $\Delta t = \dfrac{\text{durée}}{n}$.
:::

:::exemple titre="Trois pas à la main"
On lâche une balle de $20$ m. Pour calculer à la main, on prend $g = 10$ m/s² et un pas de $0{,}5$ s. L'axe est orienté vers le haut : $a = -10$ m/s². Où est-elle après trois pas ?

--- solution ---

À chaque pas, la vitesse change de $-10 \times 0{,}5 = -5$ m/s ; puis la position change de $v \times 0{,}5$.

| Pas | $v$ (m/s) | $y$ (m) |
|---|---|---|
| départ | $0$ | $20$ |
| 1 | $-5$ | $20 - 2{,}5 = 17{,}5$ |
| 2 | $-10$ | $17{,}5 - 5 = 12{,}5$ |
| 3 | $-15$ | $12{,}5 - 7{,}5 = 5$ |

Après $1{,}5$ s, la simulation dit $5$ m. La formule dit $20 - \dfrac{1}{2} \times 10 \times 1{,}5^2 = 8{,}75$ m. Un pas de $0{,}5$ s est encore trop grossier.
:::

Un ordinateur fait la même chose, avec autant de pas que l'on veut. Le programme part de la hauteur $0$, avec un axe vers le haut : `y` devient négatif, et `-y` est la hauteur de chute.

:::python
```python
G = 9.81               # en m/s²


def chute(duree, n):
    dt = duree / n     # en s
    v = 0
    y = 0
    for k in range(n):
        v = v - G * dt
        y = y + v * dt
    return -y          # hauteur


exact = G * 2 ** 2 / 2
print("formule :", exact)
for n in [2, 4, 20, 200]:
    d = chute(2, n)
    print(n, "pas :", round(d, 3))
```
```sortie
formule : 19.62
2 pas : 29.43
4 pas : 24.525
20 pas : 20.601
200 pas : 19.718
```
:::

Avec deux pas, le programme se trompe de moitié. Avec deux cents, l'erreur tombe à dix centimètres. La boucle ne contient pourtant aucune racine et aucun carré : elle multiplie par le pas et elle additionne.

L'ordre des lignes compte, en physique comme en finance.

:::finance sans_donnees="exemple fictif : une épargne simulée mois par mois"
Exemple fictif. Une épargne de $1\,000$ € rapporte $1$ % par mois et reçoit $100$ € de versement chaque mois. Un programme la fait avancer mois par mois. S'il ajoute les intérêts **puis** le versement : $1\,000 \times 1{,}01 + 100 = 1\,110$ €, puis $1\,110 \times 1{,}01 + 100 = 1\,221{,}10$ €. S'il fait le versement **puis** les intérêts : $1\,100 \times 1{,}01 = 1\,111$ €, puis $1\,211 \times 1{,}01 = 1\,223{,}11$ €. Les deux ordres décrivent deux contrats différents : versement en fin de mois ou en début de mois. Le programme n'a pas d'avis : c'est toi qui dois savoir lequel tu simules.
:::

:::point id=P4 type=nombre reponse="47.2" unite="m"
Une bille est à $y = 50$ m avec une vitesse de $-12$ m/s, axe orienté vers le haut. On prend $g = 10$ m/s² et un pas de $0{,}2$ s. On avance d'un pas, vitesse puis position. Où est la bille, en mètres ?
:::

## Un pas plus petit {#S6}

De combien la simulation se trompe-t-elle ? Compare les hauteurs calculées pour une chute de $2$ s avec la valeur exacte, $19{,}62$ m.

| Nombre de pas | Pas | Hauteur calculée | Écart |
|---|---|---|---|
| $2$ | $1$ s | $29{,}43$ m | $9{,}81$ m |
| $4$ | $0{,}5$ s | $24{,}525$ m | $4{,}905$ m |
| $20$ | $0{,}1$ s | $20{,}601$ m | $0{,}981$ m |
| $200$ | $0{,}01$ s | $19{,}718$ m | $0{,}098$ m |

:::propriete id=prop-ecart titre="L'écart suit le pas"
Pour une même durée de chute, l'écart entre la hauteur simulée (vitesse puis position) et la hauteur exacte est proportionnel au pas : il vaut $\dfrac{1}{2} g \times \text{durée} \times \Delta t$. Deux fois plus de pas, deux fois moins d'écart ; dix fois plus de pas, dix fois moins.
:::

:::demonstration de=prop-ecart
**Idée.** Revenir au graphe de la vitesse et à son escalier de rectangles.

1. La vraie hauteur de chute est l'aire sous la droite de la vitesse. La simulation, elle, additionne des rectangles larges de $\Delta t$.
2. Chaque rectangle a pour hauteur la vitesse de la **fin** du pas : il dépasse la droite d'un petit triangle, de largeur $\Delta t$ et de hauteur $g \Delta t$.
3. L'aire de ce triangle est $\dfrac{1}{2} \times \Delta t \times g \Delta t = \dfrac{1}{2} g \, \Delta t^2$.
4. Il y a $n$ triangles : l'écart total vaut $n \times \dfrac{1}{2} g \, \Delta t^2$. Comme $n \times \Delta t$ est la durée, l'écart vaut $\dfrac{1}{2} g \times \text{durée} \times \Delta t$.
:::

:::exemple titre="La tour de Brême, simulée"
La capsule tombe de $110$ m dans le vide. La formule donne $\sqrt{\dfrac{2 \times 110}{9{,}81}} \approx 4{,}74$ s, et une arrivée à environ $167$ km/h. On simule cette durée avec $10$, puis $50$, puis $500$ pas. Quelle hauteur le programme trouve-t-il ?

--- solution ---

Avec $n$ pas, la hauteur simulée vaut $110 \times \left( 1 + \dfrac{1}{n} \right)$ : l'écart est la $n$-ième partie de la hauteur.

1. $10$ pas : $110 \times 1{,}1 = 121$ m.
2. $50$ pas : $110 \times 1{,}02 = 112{,}2$ m.
3. $500$ pas : $110 \times 1{,}002 = 110{,}22$ m. L'écart n'est plus que de $22$ cm.
:::

Un pas plus petit coûte plus de tours de boucle : dix fois plus précis, dix fois plus de calculs. Et il ne corrige qu'une seule erreur, celle du découpage. Si le modèle oublie l'air, un million de pas donneront une réponse très précise à une mauvaise question. Pour simuler un vrai parachutiste, il faut changer une ligne du programme, celle de l'accélération : c'est la force de la méthode, et tu le feras en exercice.

L'intelligence artificielle avance aussi pas à pas. Pour apprendre, un modèle corrige ses nombres par petites étapes, dans la direction qui diminue son erreur. Exemple fictif : pour chercher le point le plus bas de la courbe $x^2$, on part de $x = 4$ et on retire à chaque étape $\text{pas} \times 2x$. Avec un pas de $0{,}1$, on obtient $3{,}2$, puis $2{,}56$, puis environ $2{,}05$ : on descend vers zéro. Avec un pas de $1{,}1$, on obtient $-4{,}8$, puis $5{,}76$, puis environ $-6{,}91$ : on s'éloigne à chaque étape. Dans la chute, un grand pas donne une réponse grossière ; ici, il fait tout exploser.

:::point id=P5 type=nombre reponse="0.12" unite="m"
Une chute est simulée avec $40$ pas : l'écart avec la formule est de $0{,}6$ m. On refait la simulation de la même durée avec $200$ pas. Quel est le nouvel écart, en mètres ?
:::

## Ce qu'il faut retenir {#S7}

:::resume
- En chute libre, tous les objets ont la même accélération $g$, vers le bas, quelle que soit leur masse : $9{,}81$ m/s² sur la Terre, $1{,}62$ m/s² sur la Lune. Avec un axe vers le haut, $a = -g$.
- D'une hauteur $h$, sans vitesse de départ : $t = \sqrt{\dfrac{2h}{g}}$ et $v = \sqrt{2 g h}$, en m/s. Hauteur quadruple, durée double.
- Vers le haut : sommet à $t = \dfrac{v_0}{g}$, hauteur $\dfrac{v_0^{2}}{2g}$ ; la vitesse y est nulle, pas l'accélération ; retour à $-v_0$.
- Dans l'air, l'accélération diminue jusqu'à zéro : c'est la vitesse limite. La formule sans air convient aux objets denses qui tombent de peu.
- Pas à pas : la vitesse change de $a \Delta t$, puis la position de $v \Delta t$, et on recommence. L'écart avec la formule est proportionnel au pas ; un petit pas ne corrige pas un mauvais modèle.
:::

:::references
- [mit-8-01sc] couvre : la chute libre et le mouvement uniformément accéléré en une dimension ; en anglais.
- [nist-guide-si] couvre : la valeur normale de la pesanteur terrestre, 9,80665 m/s² ; en anglais.
- [nasa-fiche-lune] couvre : la pesanteur à la surface de la Lune, 1,62 m/s² ; en anglais.
- [nasa-fiche-mars] couvre : la pesanteur à la surface de Mars, 3,73 m/s² ; en anglais.
- [esa-tour-breme] couvre : la hauteur de chute de la tour de Brême, 110 m, et la durée de la chute, 4,74 s ; en anglais.
- [zarm-catapulte] couvre : la vitesse de lancement de la catapulte de Brême, 168 km/h, et la durée du vol, 9,3 s ; en anglais.
- [nasa-apollo15-marteau-plume] couvre : l'expérience du marteau et de la plume sur la Lune, la hauteur du lâcher et la masse du marteau ; en anglais.
- [fai-stratos-2013] couvre : la distance de chute libre et la vitesse maximale de Felix Baumgartner ; en anglais.
- [fai-parachutisme] couvre : la vitesse limite d'un parachutiste à plat ventre, environ 200 km/h ; en anglais.
- [cnes-vols-paraboliques] couvre : la durée d'impesanteur d'une parabole de l'Airbus A310 Zero-G, 22 s ; en français.
:::
