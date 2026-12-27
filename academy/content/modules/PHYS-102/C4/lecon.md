## La vitesse aussi peut changer {#S1}

:::presentation
Tu sais dire où est un mobile, quand il passe quelque part et dans quelle direction il va, à condition que sa vitesse reste la même. Dans la vraie vie, elle change sans arrêt : une voiture démarre, un TGV freine, une fusée va de plus en plus vite. Ce chapitre répond à la question suivante : et si la vitesse change ? Tu vas mesurer ce changement avec un seul nombre, l'accélération, puis découvrir que la distance parcourue se cache sous le graphe de la vitesse, comme une aire. De cette aire sort une formule qui permet de prévoir où s'arrête une voiture, un métro ou un TGV lancé à 300 km/h, et pourquoi rouler deux fois plus vite demande quatre fois plus de place pour freiner.
:::

:::objectifs
- Calculer une accélération moyenne, avec son signe et son unité, et dire ce que ce signe raconte.
- Utiliser $v(t) = v_0 + a t$ pour trouver une vitesse ou un instant, et lire l'accélération sur le graphe de la vitesse.
- Lire une distance comme l'aire sous le graphe de la vitesse.
- Utiliser $x(t) = x_0 + v_0 t + \frac{1}{2} a t^2$ et savoir d'où vient cette formule.
- Calculer une durée de freinage, une distance de freinage et une distance d'arrêt.
:::

Les distances d'arrêt en voiture viennent d'un dépliant de la Sécurité routière, la distance d'arrêt d'un TGV des Techniques de l'Ingénieur, l'accélération maximale de la navette spatiale et l'arrivée de Perseverance sur Mars de la NASA. Les autres voitures, trains, métros et chariots sont des exemples fictifs, avec des valeurs plausibles. Sauf mention contraire, l'axe est orienté dans le sens où le mobile avance au départ, et les calculs se font en mètres et en secondes.

Deux voitures accélèrent. La première passe de $0$ à $50$ km/h en $4$ s ; la seconde passe de $100$ à $130$ km/h en $3$ s. La seconde va bien plus vite, mais laquelle a le moteur qui pousse le plus fort ? Pour répondre, on ne compare pas les vitesses : on compare ce que chacune **gagne par seconde**. La première gagne $\dfrac{50}{4} = 12{,}5$ km/h par seconde, la seconde $\dfrac{30}{3} = 10$ km/h par seconde. C'est la première.

:::definition id=def-acceleration titre="Accélération moyenne"
Entre les instants $t_1$ et $t_2$, la vitesse d'un mobile sur un axe passe de $v_1$ à $v_2$. Son **accélération moyenne** est la variation de vitesse divisée par la durée :
$$a = \dfrac{v_2 - v_1}{t_2 - t_1} = \dfrac{\Delta v}{\Delta t}.$$
Avec des vitesses en m/s et des durées en s, elle s'exprime en mètres par seconde, par seconde : on écrit **m/s²**. Une accélération de $3$ m/s² veut dire que la vitesse augmente de $3$ m/s à chaque seconde.
:::

L'accélération a un signe, comme la vitesse. Pour un mobile qui avance, avec une vitesse positive, $a > 0$ veut dire qu'il va de plus en plus vite, et $a < 0$ qu'il ralentit. Dans ce second cas, on parle souvent de **décélération** : c'est le nombre positif $\lvert a \rvert$. Une accélération de $-2$ m/s² est une décélération de $2$ m/s².

:::exemple titre="Une moto qui accélère"
Une moto passe de $36$ km/h à $108$ km/h en $5$ s. Quelle est son accélération moyenne, en m/s² ?

--- solution ---

1. Convertir d'abord : $\dfrac{36}{3{,}6} = 10$ m/s et $\dfrac{108}{3{,}6} = 30$ m/s.
2. Variation de vitesse, arrivée moins départ : $30 - 10 = 20$ m/s.
3. Diviser par la durée : $a = \dfrac{20}{5} = 4$ m/s². Chaque seconde, la moto gagne $4$ m/s, soit $14{,}4$ km/h.
:::

:::exemple titre="Arriver sur Mars"
Le 18 février 2021, l'astromobile Perseverance entre dans l'atmosphère de Mars à environ $20\,000$ km/h. Environ sept minutes plus tard, elle est posée. Quelle est sa décélération moyenne ?

--- solution ---

1. Convertir la vitesse : $\dfrac{20\,000}{3{,}6} \approx 5\,556$ m/s. Convertir la durée : $7 \times 60 = 420$ s.
2. Variation de vitesse : $0 - 5\,556 = -5\,556$ m/s.
3. $a \approx \dfrac{-5\,556}{420} \approx -13$ m/s² : une décélération moyenne d'environ $13$ m/s². C'est une moyenne sur toute la descente : le freinage réel est très inégal, brutal dans l'atmosphère, plus doux ensuite.
:::

:::attention
Une accélération négative ne veut pas dire « marche arrière ». C'est le signe de la **vitesse** qui donne le sens du mouvement ; le signe de l'accélération dit comment la vitesse change. Un train à $40$ m/s dont l'accélération vaut $-0{,}5$ m/s² continue d'avancer : au bout de dix secondes, il roule encore à $35$ m/s.
:::

La même distinction sert en économie, où elle est souvent mal comprise.

:::finance sans_donnees="exemple fictif : trois années d'inflation inventées"
Exemple fictif. Dans un pays, l'inflation, c'est-à-dire la hausse des prix sur un an, passe de $6$ % à $4$ %, puis à $2$ %. On lit : « l'inflation baisse ». Les prix baissent-ils ? Non. Un panier qui coûte $100$ € coûte $100 \times 1{,}06 = 106$ € un an plus tard, puis $106 \times 1{,}04 = 110{,}24$ €, puis $110{,}24 \times 1{,}02 \approx 112{,}44$ €. L'inflation joue le rôle d'une vitesse, celle des prix : elle ralentit, son « accélération » est négative, mais elle reste positive, donc les prix montent encore. Pour qu'ils baissent, il faudrait que l'inflation elle-même devienne négative.
:::

:::point id=P1 type=nombre reponse="-0.5" unite="m/s²"
Un train ralentit de $40$ m/s à $28$ m/s en $24$ s. Quelle est son accélération moyenne, en m/s², avec son signe ?
:::

## La vitesse gagne toujours autant {#S2}

Au décollage, la navette spatiale devenait de plus en plus légère à mesure qu'elle brûlait ses ergols, et poussait donc de plus en plus fort sur ses occupants. En fin de poussée, elle réduisait ses moteurs pour ne pas dépasser $3$ g, une limite d'environ $29{,}4$ m/s². À ce rythme constant, sa vitesse gagnait la même quantité à chaque seconde. C'est le mouvement le plus simple après le mouvement uniforme.

:::definition id=def-mua titre="Mouvement uniformément accéléré"
Un mouvement sur un axe est **uniformément accéléré** si son accélération $a$ est constante : la vitesse change de la même quantité à chaque seconde. On note $v_0$ la vitesse à l'instant $t = 0$, et $v(t)$ la vitesse à l'instant $t$. Le nom ne change pas quand $a$ est négative : un freinage régulier est aussi un mouvement uniformément accéléré.
:::

:::propriete id=prop-vitesse titre="La vitesse à l'instant t"
Dans un mouvement uniformément accéléré d'accélération $a$, parti avec la vitesse $v_0$ à $t = 0$ :
$$v(t) = v_0 + a t.$$
Le graphe de la vitesse est une droite. Elle part de $v_0$, et sa pente est l'accélération $a$.
:::

:::demonstration de=prop-vitesse
**Idée.** Appliquer la définition de l'accélération entre l'instant $0$ et l'instant $t$.

1. L'accélération est la même à tout moment, donc elle est égale à l'accélération moyenne entre $0$ et $t$ : $a = \dfrac{v(t) - v_0}{t - 0}$.
2. On multiplie les deux membres par $t$ : $v(t) - v_0 = a t$.
3. On ajoute $v_0$ : $v(t) = v_0 + a t$.
4. Cette égalité a la même forme que $x(t) = x_0 + v t$, vue avec le mouvement uniforme : son graphe est une droite, qui part de $v_0$, et la quantité ajoutée à chaque seconde, $a$, est sa pente.
:::

:::exemple titre="Un avion qui freine sur la piste"
Un avion touche la piste à $70$ m/s et freine avec une accélération de $-2$ m/s². Quelle est sa vitesse après $10$ s ? Quand roule-t-il à $10$ m/s ?

--- solution ---

1. $v(t) = 70 - 2t$.
2. Après $10$ s : $v(10) = 70 - 2 \times 10 = 50$ m/s.
3. On cherche $t$ tel que $70 - 2t = 10$ : $2t = 60$, donc $t = 30$ s. Il faut $60$ m/s de moins, à raison de $2$ m/s par seconde : trente secondes.
:::

:::exemple titre="Lire une accélération sur un graphe"
Le graphe de la vitesse d'un mobile est une droite. Elle passe par $9$ m/s à $t = 2$ s et par $17$ m/s à $t = 6$ s. Quelle est son accélération ?

--- solution ---

L'accélération est la pente de la droite : $a = \dfrac{17 - 9}{6 - 2} = \dfrac{8}{4} = 2$ m/s². On a besoin de deux points : diviser $17$ par $6$ supposerait que la vitesse était nulle au départ, alors que la droite part de $9 - 2 \times 2 = 5$ m/s.
:::

:::attention
Ne lis pas un graphe de vitesse comme un graphe de position. Sur le graphe de la position, un palier veut dire « arrêté ». Sur le graphe de la **vitesse**, un palier à $20$ m/s veut dire « avance à vitesse constante » : le mobile est arrêté seulement quand la courbe touche zéro.
:::

:::point id=P2 type=nombre reponse="10" unite="s"
Une voiture roule à $5$ m/s et accélère de $1{,}5$ m/s². Au bout de combien de secondes roule-t-elle à $20$ m/s ?
:::

## Une distance cachée sous la courbe {#S3}

Quelle distance parcourt un métro entre deux stations ? Sa vitesse monte, reste stable, puis redescend : aucune formule de la forme $x_0 + v t$ ne convient. La réponse se lit pourtant sur le graphe de sa vitesse, à condition de regarder la surface plutôt que la ligne.

Commençons par le cas facile. Un cycliste roule à $6$ m/s pendant $10$ s : il parcourt $6 \times 10 = 60$ m. Sur le graphe de la vitesse, c'est un palier à la hauteur $6$, long de $10$. Le rectangle sous ce palier a pour aire hauteur fois largeur, $6 \times 10 = 60$. L'aire est la distance. Les unités le confirment : des m/s multipliés par des s donnent des m.

:::propriete id=prop-aire titre="Le déplacement est une aire"
Entre deux instants, le déplacement d'un mobile sur un axe est l'aire comprise entre l'axe du temps et le graphe de sa vitesse. Une aire située **au-dessus** de l'axe compte en positif, une aire située **au-dessous** compte en négatif. Si la vitesse ne change pas de signe, cette aire donne aussi la distance parcourue, au signe près.
:::

:::demonstration de=prop-aire
**Idée.** Découper la durée en tranches si courtes que la vitesse n'a presque pas le temps de changer.

1. Vitesse constante $v$ pendant une durée $\Delta t$ : le déplacement vaut $v \times \Delta t$. C'est l'aire d'un rectangle de hauteur $v$ et de largeur $\Delta t$, comptée avec le signe de $v$.
2. Si la vitesse change, on découpe la durée en tranches très fines. Dans chacune, la vitesse est presque constante : le déplacement est presque l'aire d'un rectangle étroit.
3. Les déplacements s'additionnent, les aires aussi. Le déplacement total est presque l'aire d'un escalier de rectangles.
4. Plus les tranches sont fines, mieux l'escalier épouse la courbe, et plus l'erreur est petite. À la limite, le déplacement est exactement l'aire sous le graphe.

Retiens cette idée des tranches fines : au chapitre suivant, elle deviendra une méthode de simulation.
:::

:::exemple titre="Un métro entre deux instants"
Un métro démarre et sa vitesse monte régulièrement de $0$ à $15$ m/s en $10$ s. Il garde ensuite cette vitesse pendant $20$ s. Quelle distance a-t-il parcourue ?

--- solution ---

1. Démarrage : sous la droite qui monte, l'aire est celle d'un triangle, $\dfrac{1}{2} \times 10 \times 15 = 75$ m.
2. Palier : l'aire est celle d'un rectangle, $20 \times 15 = 300$ m.
3. Total : $75 + 300 = 375$ m. Pendant le démarrage, le métro a parcouru la moitié de ce qu'il aurait parcouru à $15$ m/s pendant $10$ s : sa vitesse moyenne y vaut $7{,}5$ m/s.
:::

:::exemple titre="Une aire sous l'axe"
Un chariot motorisé avance à $6$ m/s, puis son moteur inverse la poussée : $v(t) = 6 - 2t$, en m/s. Où est-il à $t = 6$ s, par rapport à sa position de départ ?

--- solution ---

1. La vitesse s'annule à $t = 3$ s. De $0$ à $3$ s, l'aire au-dessus de l'axe est un triangle : $\dfrac{1}{2} \times 3 \times 6 = 9$ m vers l'avant.
2. De $3$ à $6$ s, la vitesse est négative et descend jusqu'à $6 - 2 \times 6 = -6$ m/s. L'aire au-dessous de l'axe vaut aussi $9$ m, comptée en négatif : le chariot recule de $9$ m.
3. Déplacement : $9 - 9 = 0$ m. Il est revenu à son point de départ, après avoir parcouru $18$ m.
:::

L'escalier de la démonstration se programme en quelques lignes. À chaque tour, `v` est la vitesse au début de la tranche, ici $v(t) = 2t$, et `v * dt` l'aire du rectangle.

:::python
```python
def distance(duree, n):
    dt = duree / n       # en s
    x = 0
    for k in range(n):
        v = 2 * (k * dt)
        x = x + v * dt
    return x


for n in [5, 10, 100, 1000]:
    print(n, round(distance(5, n), 3))
```
```sortie
5 20.0
10 22.5
100 24.75
1000 24.975
```
:::

Un mobile part de l'arrêt et accélère de $2$ m/s² pendant $5$ s. L'aire exacte, celle du triangle, vaut $\dfrac{1}{2} \times 5 \times 10 = 25$ m. Avec $5$ tranches, l'escalier donne $20$ m : chaque rectangle prend la vitesse du début de sa tranche, trop petite. Avec $1\,000$ tranches, il ne manque plus que $2{,}5$ cm.

:::point id=P3 type=nombre reponse="200" unite="m"
La vitesse d'une voiture passe régulièrement de $12$ m/s à $28$ m/s en $10$ s. Quelle distance parcourt-elle pendant ces $10$ s, en mètres ?
:::

## L'équation de la position {#S4}

Une voiture part de l'arrêt et accélère de $2$ m/s². Après une seconde, elle a parcouru $1$ m. Après deux secondes, combien ? Pas $2$ m : $4$ m. Après trois secondes, $9$ m. La distance grandit comme le **carré** du temps, et l'aire explique pourquoi : quand la durée double, le triangle sous la vitesse est deux fois plus large **et** deux fois plus haut.

:::propriete id=prop-equation-position titre="La position à l'instant t"
Dans un mouvement uniformément accéléré d'accélération $a$, parti de la position $x_0$ avec la vitesse $v_0$ à $t = 0$ :
$$x(t) = x_0 + v_0 t + \dfrac{1}{2} a t^2.$$
$x_0$ est en m, $v_0$ en m/s, $a$ en m/s² et $t$ en s : chaque terme est bien en mètres.
:::

:::demonstration de=prop-equation-position
**Idée.** Le déplacement est l'aire sous le graphe de la vitesse, et cette surface est un trapèze.

1. Sous la droite $v(t) = v_0 + a t$, entre $0$ et $t$, la surface est un trapèze. Ses deux côtés parallèles sont les vitesses de départ et d'arrivée, $v_0$ et $v_0 + a t$ ; sa hauteur est la durée $t$.
2. L'aire d'un trapèze est la moyenne des deux côtés parallèles, multipliée par la hauteur : $\dfrac{v_0 + (v_0 + a t)}{2} \times t = \dfrac{2 v_0 + a t}{2} \times t$.
3. On développe : $\dfrac{2 v_0}{2} \times t + \dfrac{a t}{2} \times t = v_0 t + \dfrac{1}{2} a t^2$. C'est le déplacement.
4. La position est la position de départ plus le déplacement : $x(t) = x_0 + v_0 t + \dfrac{1}{2} a t^2$.

Sur le dessin, on lit les deux morceaux : le rectangle $v_0 t$ est ce que le mobile aurait parcouru sans accélérer ; le triangle, de largeur $t$ et de hauteur $a t$, est le supplément, d'aire $\dfrac{1}{2} \times t \times a t = \dfrac{1}{2} a t^2$. Si $a$ est négative, le triangle se retire du rectangle : la même formule convient, car une aire sous l'axe compte en négatif.
:::

:::exemple titre="S'insérer sur l'autoroute"
Une voiture entre sur la voie d'accès à $20$ m/s et accélère de $1{,}5$ m/s² pendant $8$ s. Quelle longueur de voie utilise-t-elle ?

--- solution ---

1. Origine à l'entrée de la voie : $x_0 = 0$, $v_0 = 20$ m/s, $a = 1{,}5$ m/s².
2. Rectangle : $v_0 t = 20 \times 8 = 160$ m.
3. Triangle : $\dfrac{1}{2} a t^2 = \dfrac{1}{2} \times 1{,}5 \times 8^2 = \dfrac{1}{2} \times 1{,}5 \times 64 = 48$ m.
4. $x(8) = 160 + 48 = 208$ m, à une vitesse finale de $20 + 1{,}5 \times 8 = 32$ m/s, environ $115$ km/h.
:::

:::exemple titre="Combien de temps pour 100 mètres ?"
Une voiture part de l'arrêt avec une accélération de $2$ m/s². En combien de temps parcourt-elle $100$ m ?

--- solution ---

1. $x_0 = 0$ et $v_0 = 0$ : il reste $x(t) = \dfrac{1}{2} \times 2 \times t^2 = t^2$.
2. $t^2 = 100$ avec $t > 0$, donc $t = \sqrt{100} = 10$ s.
:::

:::attention
Deux oublis reviennent sans cesse. Le facteur $\dfrac{1}{2}$ : sans lui, on compte le rectangle entier au lieu du triangle. Et le carré ne porte que sur $t$ : $\dfrac{1}{2} \times 3 \times 4^2 = \dfrac{1}{2} \times 3 \times 16 = 24$, et non $\dfrac{1}{2} \times (3 \times 4)^2 = 72$.
:::

:::point id=P4 type=nombre reponse="78" unite="m"
Un mobile part de l'origine avec une vitesse de $4$ m/s et une accélération de $3$ m/s². Où est-il à $t = 6$ s, en mètres ?
:::

## Freiner {#S5}

Un conducteur de TGV ne peut pas se fier à ce qu'il voit devant lui : à $300$ km/h, il faut plus de $3$ km pour s'arrêter. La vitesse à tenir s'affiche donc dans sa cabine. Pour une voiture, la distance est plus courte, mais la même formule la donne, et elle réserve une surprise.

:::propriete id=prop-freinage titre="Durée et distance de freinage"
Un mobile lancé à la vitesse $v_0 > 0$ freine avec une accélération constante $a < 0$, de décélération $\lvert a \rvert$. Il s'arrête au bout de la durée
$$t = \dfrac{v_0}{\lvert a \rvert},$$
après avoir parcouru
$$d = \dfrac{v_0^{2}}{2 \lvert a \rvert}.$$
La distance de freinage est proportionnelle au **carré** de la vitesse : à deux fois plus vite, quatre fois plus de distance.
:::

:::demonstration de=prop-freinage
**Idée.** Trouver quand la vitesse s'annule, puis calculer l'aire du triangle sous la vitesse.

1. $v(t) = v_0 + a t = v_0 - \lvert a \rvert t$, car $a = -\lvert a \rvert$.
2. Arrêt quand $v_0 - \lvert a \rvert t = 0$, donc $t = \dfrac{v_0}{\lvert a \rvert}$.
3. Entre $0$ et cet instant, la surface sous la vitesse est un triangle de hauteur $v_0$ et de largeur $t$. Son aire est la distance parcourue : $d = \dfrac{1}{2} v_0 t = \dfrac{1}{2} v_0 \times \dfrac{v_0}{\lvert a \rvert} = \dfrac{v_0^{2}}{2 \lvert a \rvert}$.
4. Si l'on remplace $v_0$ par $2 v_0$, le numérateur devient $(2 v_0)^2 = 4 v_0^{2}$ : la distance est multipliée par $4$. Sur le dessin, le triangle est deux fois plus haut et deux fois plus large.
:::

:::exemple titre="Freiner à 90 km/h"
Une voiture roule à $90$ km/h et freine avec une décélération de $5$ m/s². Quelle est sa distance de freinage ?

--- solution ---

1. Convertir avant tout : $\dfrac{90}{3{,}6} = 25$ m/s.
2. Durée : $t = \dfrac{25}{5} = 5$ s.
3. Distance : $d = \dfrac{25^2}{2 \times 5} = \dfrac{625}{10} = 62{,}5$ m. Contrôle par l'aire : $\dfrac{1}{2} \times 5 \times 25 = 62{,}5$ m.
:::

:::attention
Les formules $v(t)$ et $x(t)$ ne valent que **pendant** le freinage. Une voiture à $20$ m/s qui freine à $5$ m/s² s'arrête au bout de $4$ s, après $40$ m. Si tu remplaces $t$ par $6$ dans $20t - 2{,}5t^2$, tu trouves $30$ m : la formule croit que la voiture repart en arrière. Cherche toujours l'instant de l'arrêt avant de calculer une position.
:::

Avant de freiner, il faut réagir. Pendant ce temps, la voiture roule à vitesse constante.

:::definition id=def-distance-arret titre="Distance d'arrêt"
La **distance de réaction** est parcourue à vitesse constante $v_0$ pendant le temps de réaction $t_r$ : $v_0 \times t_r$. La **distance d'arrêt** est la somme de la distance de réaction et de la distance de freinage :
$$v_0 \, t_r + \dfrac{v_0^{2}}{2 \lvert a \rvert}.$$
:::

:::exemple titre="Le tableau de la Sécurité routière"
Sur route sèche, avec une seconde de réaction, un dépliant de la Sécurité routière donne ces distances. Que deviennent-elles quand on passe de $50$ à $90$ km/h, une vitesse $1{,}8$ fois plus grande ?

| Vitesse | Réaction | Freinage | Arrêt |
|---|---|---|---|
| $50$ km/h | $14$ m | $14$ m | $28$ m |
| $90$ km/h | $25$ m | $45$ m | $70$ m |
| $130$ km/h | $36$ m | $93$ m | $129$ m |

--- solution ---

1. Réaction : $\dfrac{25}{14} \approx 1{,}8$. Elle est proportionnelle à la vitesse.
2. Freinage : $\dfrac{45}{14} \approx 3{,}2$. Elle est proportionnelle au carré de la vitesse : $1{,}8^2 = 3{,}24$.
3. À $50$ km/h, réagir et freiner coûtent la même distance ; à $130$ km/h, le freinage coûte plus de deux fois et demie la distance de réaction.
:::

:::python
```python
def distance_arret(v_kmh, a, tr):
    v = v_kmh / 3.6      # en m/s
    return v*tr + v**2 / (2*a)


for v in [50, 90, 130]:
    d = distance_arret(v, 7, 1)
    print(v, round(d))
```
```sortie
50 28
90 70
130 129
```
:::

Avec une décélération de $7$ m/s² et une seconde de réaction, ce programme retrouve les trois distances d'arrêt du dépliant. Sur route mouillée, les pneus accrochent moins : la décélération possible diminue, et la distance de freinage grandit d'autant.

:::point id=P5 type=nombre reponse="45" unite="m"
Une voiture roule à $20$ m/s. Son conducteur réagit en $1$ s, puis freine avec une décélération de $8$ m/s². Quelle est la distance d'arrêt, en mètres ?
:::

## Ce qu'il faut retenir {#S6}

:::resume
- L'accélération moyenne est la variation de vitesse divisée par la durée, $a = \dfrac{\Delta v}{\Delta t}$, en m/s². Son signe dit comment la vitesse change ; le sens du mouvement est donné par le signe de la vitesse.
- Accélération constante : $v(t) = v_0 + a t$. Le graphe de la vitesse est une droite de pente $a$.
- Le déplacement est l'aire sous le graphe de la vitesse : rectangle, triangle, trapèze ; négative sous l'axe.
- $x(t) = x_0 + v_0 t + \dfrac{1}{2} a t^2$ : départ, plus rectangle, plus triangle. Ne pas oublier le $\dfrac{1}{2}$ ; le carré ne porte que sur $t$.
- Freinage : durée $\dfrac{v_0}{\lvert a \rvert}$, distance $\dfrac{v_0^{2}}{2 \lvert a \rvert}$. Vitesse double, distance quadruple. Distance d'arrêt : réaction plus freinage.
- Les km/h se convertissent en m/s avant d'entrer dans une formule.
:::

:::references
- [mit-8-01sc] couvre : la cinématique à une dimension, vitesse, accélération et mouvement uniformément accéléré ; en anglais.
- [ti-signalisation-lgv] couvre : la distance d'arrêt d'un TGV à 300 km/h, supérieure à 3 km ; en français.
- [securite-routiere-vitesse-2008] couvre : les distances de réaction et de freinage en voiture à 50, 90 et 130 km/h ; en français.
- [nasa-navette-3g] couvre : la limite d'accélération de la navette spatiale en fin de poussée, 3 g ; en anglais.
- [uai-2012-b2] couvre : la valeur de l'unité astronomique, utilisée dans un exercice ; en français et en anglais.
- [nasa-perseverance-atterrissage] couvre : la vitesse d'entrée de Perseverance dans l'atmosphère de Mars et la durée de sa descente ; en anglais.
:::
