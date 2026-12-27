## L'équation horaire {#S1}

:::presentation
Une sonde quitte le Système solaire sans moteur, toujours à la même allure. Où sera-t-elle dans dix ans ? Dans combien de temps aura-t-elle doublé sa distance ? Quand la vitesse ne change pas, une seule formule très courte répond à ces deux questions. Le chapitre précédent demandait *où ?* ; celui-ci ajoute *quand ?*. Tu vas écrire la position d'un mobile à chaque instant, la dessiner, lire une vitesse sur un dessin, puis prévoir le moment exact où deux mobiles se croisent, ou celui où l'un rattrape l'autre. Les mêmes idées servent à approcher un cargo de la Station spatiale, à suivre la Lune qui s'éloigne, et à comprendre pourquoi l'on ne prolonge pas la courbe d'un indice boursier à la règle.
:::

:::objectifs
- Écrire la position d'un mobile à vitesse constante, $x(t) = x_0 + v t$, et l'utiliser pour trouver une position ou un instant.
- Lire sur un graphe une position, un arrêt, un demi-tour.
- Calculer une vitesse, avec son signe, comme la pente du graphe de la position.
- Trouver où et quand deux mobiles se croisent, ou quand l'un rattrape l'autre, avec une équation du premier degré.
:::

Une capsule cargo s'éloigne lentement d'une station. Quand on déclenche le chronomètre, elle est déjà à $250$ m, et elle s'éloigne de $2$ m chaque seconde. Au bout de $100$ s, elle a parcouru $200$ m ; elle n'est pas à $200$ m de la station, mais à $450$ m. Toute la section tient dans cette différence entre le chemin parcouru et la position.

:::definition id=def-mouvement-uniforme titre="Mouvement uniforme"
Un mobile a un **mouvement uniforme** sur un axe si sa vitesse est constante, en valeur et en signe : il se déplace d'autant pendant des durées égales. Sa vitesse moyenne est alors la même sur n'importe quel intervalle de temps ; on l'appelle simplement sa **vitesse**, notée $v$.
:::

On note $x(t)$, qui se lit « x de t », la position du mobile à l'instant $t$, et $x_0$ sa **position de départ**, celle de l'instant $t = 0$, quand le chronomètre démarre.

:::propriete id=prop-equation-horaire titre="Équation horaire du mouvement uniforme"
Un mobile part de $x_0$ à l'instant $t = 0$ et garde la vitesse constante $v$. À l'instant $t$, sa position est
$$x(t) = x_0 + v t.$$
:::

:::demonstration de=prop-equation-horaire
**Idée.** Position à l'instant $t$ : là où il était, plus ce dont il s'est déplacé.

1. Entre l'instant $0$ et l'instant $t$, la durée est $\Delta t = t - 0 = t$ et le déplacement est $\Delta x = x(t) - x_0$.
2. La vitesse est constante, donc égale à la vitesse moyenne : $v = \dfrac{x(t) - x_0}{t}$ pour $t > 0$.
3. On multiplie les deux membres par $t$ : $v t = x(t) - x_0$. On ajoute $x_0$ : $x(t) = x_0 + v t$. À $t = 0$, la formule donne bien $x_0$.
:::

:::exemple titre="La capsule qui s'éloigne"
Exemple fictif. L'origine est la station, le sens positif est celui de l'éloignement. Une capsule est à $250$ m à l'instant $0$ et s'éloigne à $2$ m/s. Écris son équation horaire, puis calcule sa position à $100$ s.

--- solution ---

$x_0 = 250$ m et $v = 2$ m/s, donc $x(t) = 250 + 2t$, en mètres et en secondes. À $100$ s : $x(100) = 250 + 2 \times 100 = 450$ m. Contrôle : à $t = 0$, la formule rend $250$ m, le point de départ.
:::

:::exemple titre="Un mobile qui recule"
Exemple fictif. Un chariot est à $12$ m à l'instant $0$ et se déplace à $-4$ m/s. Où est-il à $5$ s ?

--- solution ---

$x(t) = 12 - 4t$, donc $x(5) = 12 - 4 \times 5 = 12 - 20 = -8$ m. Il est passé par l'origine et l'a dépassée de $8$ m. La multiplication se fait avant la soustraction : calculer $(12 - 4) \times 5$ donnerait $40$ m, du mauvais côté.
:::

:::methode titre="Où ? Quand ?"
1. Écris l'origine, le sens positif et l'instant $0$. Relève $x_0$ et $v$, avec leurs signes, dans des unités qui vont ensemble : mètres et m/s, ou kilomètres et km/h.
2. Écris $x(t) = x_0 + v t$.
3. *Où, à l'instant $t$ ?* Remplace $t$ et calcule, multiplication d'abord.
4. *Quand, à la position $x$ ?* Remplace $x(t)$ et résous l'équation du premier degré d'inconnue $t$ : $t = \dfrac{x - x_0}{v}$.
5. Contrôle : remets ta réponse dans l'équation, et vérifie que $t \geq 0$.
:::

**Accoster une station.** Le cargo européen ATV finissait son approche de la Station spatiale à environ $7$ cm/s, depuis un dernier arrêt à $11$ m. À vitesse constante, les $11$ derniers mètres prennent $\dfrac{11}{0{,}07} \approx 157$ s, plus de deux minutes et demie. Pendant ce temps, les deux engins filent à environ $7{,}7$ km/s autour de la Terre ; dans le référentiel de la Station, seuls les $7$ cm/s comptent.

:::attention
$v t$ est un déplacement, pas une position : il manque $x_0$. Et si l'équation donne un instant négatif, le calcul n'est pas faux : le mobile passait par cette position avant le déclenchement du chronomètre, à condition d'avoir déjà eu la même vitesse. Après l'instant $0$, il n'y passera pas.
:::

:::point id=P1 type=nombre reponse="16" unite="m"
Exemple fictif. L'équation horaire d'un drone est $x(t) = 40 - 3t$, en mètres et en secondes. Quelle est sa position à l'instant $t = 8$ s, en mètres ?
:::

:::point id=P2 type=nombre reponse="25" unite="s"
Exemple fictif. Un robot part de $x_0 = -20$ m à la vitesse $0{,}8$ m/s. À quel instant, en secondes, passe-t-il par l'origine ?
:::

## Le graphe raconte le mouvement {#S2}

Une formule donne la position à un instant. Un dessin montre tous les instants d'un coup. Encore faut-il savoir ce qu'il montre.

:::definition id=def-graphe titre="Graphe de la position"
Pour tracer le **graphe de la position**, on gradue le temps sur un axe horizontal, de gauche à droite, et la position sur un axe vertical. À chaque instant correspond un point, noté $(t ; x)$ : l'instant d'abord, la position ensuite. L'ensemble de ces points est le graphe.
:::

Le point $(4 ; 10)$ se lit : « à l'instant $4$, le mobile est à la position $10$ ». Trois formes suffisent pour raconter un trajet.

- Le graphe **monte** : la position augmente, le mobile va dans le sens positif.
- Le graphe est **plat**, on dit qu'il forme un **palier** : la position ne change pas, le mobile est arrêté.
- Le graphe **descend** : la position diminue, le mobile va dans le sens négatif. Le sommet entre une montée et une descente est un demi-tour.

:::exemple titre="La sortie d'une cycliste"
Exemple fictif. Une cycliste part de chez elle, à l'origine. Son graphe relie les points $(0 ; 0)$, $(10 ; 3)$, $(20 ; 3)$ et $(35 ; 0)$, avec le temps en minutes et la position en kilomètres. Raconte sa sortie.

--- solution ---

De $0$ à $10$ min, le graphe monte : elle s'éloigne jusqu'à $3$ km. De $10$ à $20$ min, il est plat : elle s'arrête $10$ min, à $3$ km de chez elle. De $20$ à $35$ min, il descend jusqu'à $0$ : elle rentre. Déplacement total : $0$ km. Distance parcourue : $3 + 3 = 6$ km. La route peut être toute plate : le graphe ne dit rien des côtes et des descentes.
:::

Python remplit le tableau de points à partir de l'équation horaire.

:::python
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
:::

La position baisse de $3$ à chaque seconde, toujours du même nombre : les points s'alignent. C'est le cas de tout mouvement uniforme, et la section suivante dit ce que vaut l'inclinaison de cette droite.

:::attention
Le graphe n'est pas la route vue de côté. Une cycliste qui rentre chez elle sur du plat a un graphe qui descend. Et le point le plus haut n'est pas le moment où l'on va le plus vite : c'est l'instant où l'on est à la position la plus grande.
:::

:::point id=P3 type=nombre reponse="110" unite="m"
Exemple fictif. Le graphe d'un chien relie les points $(0 ; 10)$, $(8 ; 60)$, $(20 ; 60)$ et $(35 ; 0)$, avec le temps en secondes et la position en mètres. Quelle distance le chien a-t-il parcourue en tout, en mètres ?
:::

## La pente, c'est la vitesse {#S3}

Deux robots se déplacent sur la même ligne. Le graphe du premier finit plus haut que celui du second. Est-il le plus rapide ? Pas forcément : il est peut-être simplement parti plus loin. La vitesse ne se lit pas à la hauteur, elle se lit à l'inclinaison.

:::definition id=def-pente titre="Pente"
La **pente** d'une droite qui passe par les points $(t_1 ; x_1)$ et $(t_2 ; x_2)$ est
$$\dfrac{x_2 - x_1}{t_2 - t_1} :$$
ce dont on monte, divisé par ce dont on avance vers la droite. Elle est négative si la droite descend.
:::

:::propriete id=prop-pente titre="La pente est la vitesse"
Le graphe de la position d'un mouvement uniforme est une droite, et sa pente est la vitesse $v$. Plus la droite est raide, plus la vitesse est grande en valeur ; si la droite descend, la vitesse est négative ; si elle est plate, la vitesse est nulle.
:::

:::demonstration de=prop-pente
**Idée.** On calcule la pente entre deux instants quelconques et l'on trouve toujours $v$.

1. Deux points du graphe : $x_1 = x_0 + v t_1$ et $x_2 = x_0 + v t_2$, avec $t_2 > t_1$.
2. Leur différence : $x_2 - x_1 = (x_0 + v t_2) - (x_0 + v t_1) = v t_2 - v t_1 = v (t_2 - t_1)$. La position de départ a disparu.
3. On divise par $t_2 - t_1$ : la pente vaut $v$, quels que soient les deux points choisis. L'inclinaison est partout la même : les points sont sur une droite.
:::

:::exemple titre="Lire une vitesse entre deux points"
Exemple fictif. Le graphe d'un sous-marin de recherche est une droite qui passe par $(5 ; 40)$ et $(25 ; -20)$, en secondes et en mètres. Quelle est sa vitesse ? Où était-il à l'instant $0$ ?

--- solution ---

$v = \dfrac{-20 - 40}{25 - 5} = \dfrac{-60}{20} = -3$ m/s : la droite descend, le mobile va dans le sens négatif. Pour $x_0$, on se sert d'un point : $40 = x_0 - 3 \times 5$, donc $x_0 = 40 + 15 = 55$ m. L'équation est $x(t) = 55 - 3t$. Contrôle avec l'autre point : $55 - 3 \times 25 = -20$ m.
:::

**La Lune s'éloigne.** Des tirs laser vers des miroirs posés sur la Lune montrent qu'elle s'éloigne de la Terre d'environ $3{,}8$ cm par an. En $57$ ans, cela fait $57 \times 3{,}8 = 216{,}6$ cm, environ $2{,}2$ m sur près de $384\,400$ km. Le graphe est une droite sur quelques dizaines d'années ; la prolonger sur des milliards d'années serait faux, car le rythme a changé au cours du temps.

:::finance faits="sp500_fin_2021,sp500_fin_2022,sp500_fin_2025"
Le S&P 500 clôture à $3\,839{,}50$ points fin 2022 et à $6\,845{,}50$ points fin 2025. La pente entre ces deux points vaut $\dfrac{6\,845{,}50 - 3\,839{,}50}{3} = 1\,002$ points par an. Il est tentant de prolonger la droite d'un an : on obtiendrait $7\,847{,}50$ points fin 2026. Ce n'est pas une prévision. Un indice n'est pas un mobile à vitesse constante : la seule année 2022 l'a fait passer de $4\,766{,}18$ à $3\,839{,}50$ points, une baisse de $926{,}68$ points. Une pente mesurée résume le passé ; seule une loi de mouvement, comme celle d'une sonde sans moteur, autorise à prolonger la droite.
:::

:::attention
La pente se calcule entre **deux** points. Diviser $x$ par $t$ en un seul point ne donne la vitesse que si le mobile est parti de l'origine. Et l'on met les positions en haut, les temps en bas : l'inverse donnerait des secondes par mètre.
:::

:::point id=P4 type=nombre reponse="-0.5" unite="m/s"
Exemple fictif. Le graphe d'un wagonnet est une droite qui passe par $(10 ; 18)$ et $(34 ; 6)$, en secondes et en mètres. Quelle est sa vitesse, en m/s, avec son signe ?
:::

## Deux mobiles se rencontrent {#S4}

Deux kayakistes partent l'un vers l'autre. Où et quand se croisent-ils ? Il ne suffit pas qu'ils passent au même endroit : il faut qu'ils y soient **au même instant**. Cette phrase est l'équation.

:::propriete id=prop-rencontre titre="Condition de rencontre"
Deux mobiles $A$ et $B$, repérés sur le même axe avec le même chronomètre, se rencontrent à l'instant $t$ si et seulement si $x_A(t) = x_B(t)$. S'ils sont uniformes, avec des vitesses différentes, cette équation du premier degré a une seule solution ; sur le graphe, c'est l'instant où les deux droites se coupent.
:::

:::demonstration de=prop-rencontre
**Idée.** On écrit les deux positions au même instant et l'on résout.

1. « Au même endroit au même instant » se traduit par $x_A(t) = x_B(t)$, c'est-à-dire $a + v t = b + w t$, où $a$ et $b$ sont les positions de départ, $v$ et $w$ les vitesses.
2. On retranche $w t$ et $a$ aux deux membres : $(v - w) t = b - a$.
3. Si $v \neq w$, on divise : $t = \dfrac{b - a}{v - w}$, une seule solution. Si elle est négative, la rencontre aurait eu lieu avant l'instant $0$.
:::

:::methode titre="Où et quand se croisent-ils ?"
1. Choisis un seul axe et un seul chronomètre pour les deux mobiles.
2. Écris les deux équations horaires. Celui qui va dans le sens négatif a une vitesse négative.
3. Écris $x_A(t) = x_B(t)$ et résous : tu obtiens l'**instant**.
4. Remets cet instant dans l'une des équations : tu obtiens la **position**.
5. Contrôle avec l'autre équation : elle doit donner la même position.
:::

:::exemple titre="Deux kayakistes"
Exemple fictif. Deux kayakistes sont à $45$ m l'un de l'autre et avancent l'un vers l'autre, $A$ à $2$ m/s et $B$ à $2{,}5$ m/s. Où et quand se croisent-ils ?

--- solution ---

Origine au départ de $A$, sens positif vers $B$ : $x_A(t) = 2t$ et $x_B(t) = 45 - 2{,}5t$. Rencontre : $2t = 45 - 2{,}5t$, donc $4{,}5t = 45$ et $t = 10$ s. Position : $x_A(10) = 20$ m. Contrôle : $x_B(10) = 45 - 25 = 20$ m. La distance entre eux diminue de $2 + 2{,}5 = 4{,}5$ m chaque seconde : face à face, les valeurs des vitesses s'ajoutent.
:::

Un programme peut chercher la rencontre en essayant tous les instants.

:::python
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
:::

À $10$ s, les deux mobiles sont à $50$ m. Mais la boucle n'essaie que des secondes entières : avec `b = 88 - 4 * t`, la rencontre a lieu à $\dfrac{88}{9} \approx 9{,}8$ s, entre deux essais, et le programme n'affiche rien. L'équation, elle, donne la réponse exacte.

:::attention
Deux trajets peuvent se couper sans que les mobiles se rencontrent : tu passes chaque matin au même carrefour que des centaines de gens, à des heures différentes. Et une question « où et quand » attend deux réponses : résoudre l'équation donne l'instant, il reste à calculer la position.
:::

:::point id=P5 type=nombre reponse="16" unite="s"
Exemple fictif. Deux robots nettoyeurs avancent l'un vers l'autre dans un couloir de $24$ m, l'un à $0{,}7$ m/s, l'autre à $0{,}8$ m/s. Ils partent en même temps des deux bouts. Au bout de combien de secondes se croisent-ils ?
:::

## Rattraper celui qui est devant {#S5}

La sonde New Horizons s'éloigne du Soleil, elle aussi. Rattrapera-t-elle un jour Voyager 1, partie bien avant elle ? À $100$ unités astronomiques du Soleil, New Horizons ira à environ $13$ km/s ; Voyager 1 file à $17$ km/s. Ces deux vitesses sont mesurées par rapport au Soleil. Partie derrière et moins rapide, elle ne la rattrapera jamais : l'écart grandit de $4$ km chaque seconde, environ $126$ millions de kilomètres par an.

:::propriete id=prop-rattrapage titre="Instant du rattrapage"
Un poursuivant, à la vitesse $v$, et un fuyard, à la vitesse $w$, vont dans le même sens. À l'instant $0$, le fuyard a une avance $d > 0$. Si $v > w$, le poursuivant le rattrape à l'instant
$$t = \dfrac{d}{v - w}.$$
Si $v \leq w$, il ne le rattrape jamais.
:::

:::demonstration de=prop-rattrapage
**Idée.** On suit l'écart entre les deux, et non chacun d'eux.

1. Origine au poursuivant à l'instant $0$ : poursuivant $v t$, fuyard $d + w t$.
2. L'écart à l'instant $t$ vaut $d + w t - v t = d - (v - w) t$.
3. Si $v > w$, l'écart diminue de $v - w$ à chaque unité de temps ; il s'annule quand $(v - w) t = d$, donc à $t = \dfrac{d}{v - w}$.
4. Si $v \leq w$, l'écart reste au moins égal à $d$ : il ne s'annule jamais.
:::

:::exemple titre="Partie quatre minutes après"
Exemple fictif. Une marcheuse part à $1{,}5$ m/s. Quatre minutes plus tard, une coureuse part du même endroit, sur le même chemin, à $3{,}5$ m/s. Quand et où la rattrape-t-elle ?

--- solution ---

On déclenche le chronomètre au départ de la coureuse. À cet instant, la marcheuse a déjà $1{,}5 \times 240 = 360$ m d'avance. L'écart diminue de $3{,}5 - 1{,}5 = 2$ m par seconde : rattrapage à $\dfrac{360}{2} = 180$ s, soit $3$ min après le départ de la coureuse et $7$ min après celui de la marcheuse. Lieu : $3{,}5 \times 180 = 630$ m. Contrôle : la marcheuse a marché $420$ s, et $1{,}5 \times 420 = 630$ m.
:::

:::methode titre="Un départ décalé"
1. Dis à quel instant tu déclenches le chronomètre. Le plus simple est le départ du second mobile.
2. Calcule l'avance du premier à cet instant : sa vitesse multipliée par le temps déjà écoulé.
3. Divise l'avance par la différence des vitesses.
4. Relis la question : le temps demandé est-il compté depuis le départ du premier ou du second ? Est-ce une durée, une heure, un lieu ?
:::

**Vers le deuxième jour-lumière.** Le 18 novembre 2026, Voyager 1 était à un jour-lumière de la Terre, $25{,}9$ milliards de kilomètres. Pour doubler cette distance, il lui reste un jour-lumière à parcourir, pas deux : $x_0$ compte. À $17$ km/s par rapport au Soleil, il faut $\dfrac{25{,}9 \times 10^{9}}{17} \approx 1{,}524 \times 10^{9}$ s. Une année dure environ $3{,}156 \times 10^{7}$ s, donc cela fait $48{,}3$ ans : vers 2075. On a supposé la vitesse constante, ce qui est raisonnable pour une sonde sans moteur, déjà très loin du Soleil. La distance à la Terre oscille un peu, car la Terre tourne autour du Soleil : l'incertitude est de quelques mois, pas de quelques années.

:::attention
Face à face, l'écart diminue de la somme des valeurs des vitesses ; dans le même sens, de leur différence. En cas de doute, n'apprends pas la règle : écris $x_A(t) = x_B(t)$ avec les signes, elle donne la bonne réponse dans les deux cas.
:::

:::point id=P6 type=nombre reponse="50" unite="s"
Exemple fictif. Deux trottinettes roulent dans le même sens. Celle de devant roule à $4$ m/s et a $75$ m d'avance ; celle de derrière roule à $5{,}5$ m/s. Au bout de combien de secondes la seconde rattrape-t-elle la première ?
:::

## Ce qu'il faut retenir {#S6}

:::resume
- Mouvement uniforme : vitesse constante. Équation horaire : $x(t) = x_0 + v t$, où $x_0$ est la position à l'instant $0$ et $v$ la vitesse avec son signe.
- *Où ?* On remplace $t$. *Quand ?* On remplace $x(t)$ et l'on résout ; un instant négatif veut dire « avant le déclenchement du chronomètre ».
- Graphe de la position : temps à l'horizontale, position à la verticale. Il monte, on avance ; il est plat, on est arrêté ; il descend, on recule. Ce n'est pas le profil de la route.
- La vitesse est la pente du graphe : $v = \dfrac{x_2 - x_1}{t_2 - t_1}$, entre deux points.
- Rencontre : même position au même instant, $x_A(t) = x_B(t)$. L'équation donne l'instant, puis on calcule le lieu.
- Rattrapage : avance divisée par différence des vitesses, si le poursuivant est le plus rapide. Sinon, jamais.
- On ne prolonge une droite que si une raison physique garde la vitesse constante.
:::

:::references
- [mit-8-01sc] couvre : le mouvement à vitesse constante et la lecture des graphes de position ; cours en anglais.
- [nasa-voyager-jour-lumiere] couvre : la distance de Voyager 1 au 18 novembre 2026, un jour-lumière ; en anglais.
- [nasa-voyager1-vitesse] couvre : la vitesse de Voyager 1 par rapport au Soleil ; en anglais.
- [spacenews-new-horizons-voyager] couvre : la vitesse de New Horizons à 100 unités astronomiques du Soleil ; en anglais.
- [nasa-distance-lune-laser] couvre : l'éloignement de la Lune, mesuré par tirs laser ; en anglais.
- [esa-atv-phases] couvre : les étapes de l'approche du cargo ATV et sa vitesse d'accostage ; en anglais.
- [esa-fiche-iss] couvre : la vitesse orbitale de la Station spatiale internationale ; en anglais.
- [uai-2012-b2] couvre : la définition de l'unité astronomique ; en anglais.
- [cambridge-atmosphere-type] couvre : la vitesse du son dans l'air à 15 °C ; en anglais.
:::
