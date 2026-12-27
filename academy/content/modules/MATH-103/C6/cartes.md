## Au sommet, la pente est nulle {#S1}

:::mission ref=K01 kp=MATH-103.C6:accroissements retour=S5 titre="Deux radars et un freinage"
Le contrôle de vitesse moyenne existe. Les nombres de cette histoire, eux, sont inventés. Au bout du chapitre, tu pourras **démontrer** ta réponse.
--- apres ---
La position est dérivable. La vitesse moyenne est la pente d'une corde, et une tangente lui est parallèle. Le théorème des accroissements finis est la preuve que le conducteur réclamait.
:::

:::predire ref=K02 kp=MATH-103.C6:sommet titre="Une évidence à prouver"
« Au sommet, la pente est nulle. » Sur un dessin, c'est évident. Quel calcul le prouve ?
--- apres ---
D'un côté des taux positifs ou nuls, de l'autre des taux négatifs ou nuls. La suite tient en une phrase.
:::

:::carte ref=K03 kp=MATH-103.C6:sommet lire=prop-sommet figure=sommet titre="Sommet, donc pente nulle"
Si $f$ est dérivable et atteint son plus haut (ou son plus bas) point en $a$, **à l'intérieur** de l'intervalle, alors $f'(a) = 0$.
:::

:::estompe ref=K04 kp=MATH-103.C6:sommet montrer=0 titre="Sommet, pente nulle : la preuve"
**L'idée** : regarder la même limite depuis deux côtés.
--- etape but="Depuis la droite" ---
Des taux négatifs ou nuls : la limite est $\leq 0$.
--- etape but="Depuis la gauche" ---
Des taux positifs ou nuls : la limite est $\geq 0$.
--- etape but="Conclure" ---
Les deux limites sont le même nombre, $f'(a)$. Il est à la fois $\leq 0$ et $\geq 0$ : il est nul.
:::

:::piege ref=K05 kp=MATH-103.C6:sommet confiance=oui titre="Tout en haut, mais au bord"
--- apres ---
Une hypothèse n'est pas une décoration. « À l'intérieur » veut dire : avec des points des **deux** côtés. Sans elle, la preuve s'arrête à la moitié.
:::

:::predire ref=K06 kp=MATH-103.C6:rolle titre="Le ballon que personne n'a filmé"
Dessine trois trajets différents. Qu'ont-ils tous en commun ?
--- apres ---
Partir et revenir à la même hauteur oblige à faire demi-tour. C'est le théorème de Rolle, sans une seule formule.
:::

:::carte ref=K07 kp=MATH-103.C6:rolle lire=prop-rolle titre="Le théorème de Rolle"
$f$ est continue sur $[a \, ; b]$, dérivable à l'intérieur, et $f(a) = f(b)$. Alors $f'(c) = 0$ pour au moins un $c$ **strictement** entre $a$ et $b$.
:::

:::piege ref=K08 kp=MATH-103.C6:rolle confiance=oui titre="Une pointe au milieu du chemin"
--- apres ---
Avant d'utiliser un théorème, coche ses conditions une par une. S'il en manque une, il ne dit **rien** : ni oui, ni non.
:::

:::carte ref=K09 kp=MATH-103.C6:rolle titre="À toi, sans aide : plusieurs fois la même hauteur"
Applique le théorème plusieurs fois, sur des intervalles qui se suivent.
:::

:::recap refs=P1,K03 titre="Sans regarder"
:::

## Une moyenne est atteinte {#S2}

:::manipuler modele=secante f="x^3/12" a=-1 a_min=-2 a_max=4 a_pas=0.5 h=0.1 h_crans=-0.1,0.01,0.1 x_min=-3 x_max=5 ref=K10 kp=MATH-103.C6:accroissements titre="Cherche la parallèle"
Calcule d'abord la pente de la corde entre $-2$ et $4$. Puis promène le point jusqu'à trouver la même pente.
--- apres ---
Fais glisser la corde sans la tourner : au moment où elle quitte la courbe, elle est tangente. Il y a donc toujours une parallèle.
:::

:::carte ref=K11 kp=MATH-103.C6:accroissements lire=prop-accroissements figure=corde-et-parallele titre="Les accroissements finis"
$f$ est continue sur $[a \, ; b]$ et dérivable à l'intérieur. Alors, pour au moins un $c$ strictement entre $a$ et $b$ : $f'(c) = \dfrac{f(b) - f(a)}{b - a}$. La pente **moyenne** est atteinte.
:::

:::estompe ref=K12 kp=MATH-103.C6:accroissements montrer=0 titre="Retirer la corde : la preuve"
**L'idée** : redresser la figure pour que les deux bouts soient à la même hauteur.
--- etape but="Retirer la pente" ---
$m = 3$ et $g(x) = f(x) - 3x$ : $g(1) = -1$, $g(4) = -1$.
--- etape but="Appliquer Rolle" ---
Mêmes hauteurs aux deux bouts : $g'(c) = 0$ quelque part entre $1$ et $4$.
--- etape but="Revenir à f" ---
$g'(c) = f'(c) - 3 = 0$, donc $f'(c) = 3$ : la pente de la corde.
:::

:::piege ref=K13 kp=MATH-103.C6:accroissements confiance=oui titre="Au milieu, forcément ?"
--- apres ---
Un théorème d'existence ne donne pas d'adresse. Il dit « il y en a un », jamais « il est là », ni « il est seul ».
:::

:::pont ref=K14 kp=MATH-103.C6:accroissements domaine=physique titre="Deux relevés de température"
Deux mesures, et rien entre les deux. On sait pourtant quelque chose de la vitesse.
--- apres ---
C'est exactement la situation des deux radars : deux relevés, une moyenne, et un instant où elle est atteinte.
:::

:::carte ref=K15 kp=MATH-103.C6:accroissements titre="À toi, sans aide : une courbe qui descend"
La corde descend, la tangente aussi. Attention aux signes des deux côtés de l'égalité.
:::

:::recap refs=P2,K07 titre="Sans regarder"
:::

## Borner, puis démontrer {#S3}

:::predire ref=K16 kp=MATH-103.C6:borner titre="Au plus de combien ?"
La tangente donnait une estimation. Ici, on veut un nombre que la vraie valeur ne dépassera **jamais**.
--- apres ---
Si ta voiture ne dépasse jamais $50$ km/h, tu ne feras pas plus de $100$ km en deux heures. Le raisonnement est le même.
:::

:::carte ref=K17 kp=MATH-103.C6:borner lire=prop-borne titre="Une pente bridée"
Si $\lvert f'(x) \rvert \leq M$ sur tout l'intervalle, alors $\lvert f(b) - f(a) \rvert \leq M \times \lvert b - a \rvert$. L'écart ne dépasse pas la plus grande pente multipliée par la longueur.
:::

:::piege ref=K18 kp=MATH-103.C6:borner confiance=oui titre="La pente, oui, mais où ?"
--- apres ---
Une borne se prend au **pire** endroit de l'intervalle, pas au départ ni au milieu. Sinon, elle est fausse quelque part.
:::

:::pont ref=K19 kp=MATH-103.C6:borner domaine=finance titre="La perte qui ne sera pas dépassée"
Un contrôleur des risques ne demande pas : « combien va-t-on perdre ? » Il demande : « combien **au plus** ? »
--- apres ---
Une estimation peut se tromper dans les deux sens. Une borne, non. Pour fixer une limite, on préfère la borne.
:::

:::estompe ref=K20 kp=MATH-103.C6:variations montrer=0 titre="La dette est payée : la preuve"
Au chapitre précédent, on a **admis** qu'une pente positive fait monter. Voici pourquoi c'est vrai.
--- etape but="Le théorème" ---
$f(y) - f(x) = f'(c)(y - x)$, avec $c$ entre $x$ et $y$.
--- etape but="Les signes" ---
$f'(c) \geq 0$ et $y - x > 0$ : le produit est $\geq 0$.
--- etape but="Conclure" ---
$f(x) \leq f(y)$, pour tous $x < y$ de l'intervalle. $f$ est croissante.
:::

:::carte ref=K21 kp=MATH-103.C6:variations lire=prop-constante titre="Pente nulle partout"
Si $f' = 0$ sur **un intervalle**, $f$ y est constante. Et si deux fonctions ont la même dérivée sur un intervalle, elles ne diffèrent que d'un nombre fixe.
:::

:::piege ref=K22 kp=MATH-103.C6:variations confiance=oui titre="Plate, mais coupée en deux"
--- apres ---
Le théorème relie deux points par un chemin **d'un seul tenant**. S'il y a un trou entre eux, il se tait.
:::

:::estompe ref=K23 kp=MATH-103.C6:compter montrer=0 titre="Exactement une"
« Exactement une », ce sont deux phrases : au moins une, et au plus une.
--- etape but="Au moins une" ---
$f$ est continue, $f(1) = 3$ et $f(2) = 12$ : elle passe par $7$.
--- etape but="Au plus une" ---
$f'(x) = 3x^2 + 2 > 0$ : elle monte strictement, sans jamais revenir.
--- etape but="Conclure" ---
Une seule solution, entre $1$ et $2$.
:::

:::piege ref=K24 kp=MATH-103.C6:compter confiance=oui titre="Toujours croissante, et pourtant"
--- apres ---
« Au plus une » autorise zéro. Une preuve d'unicité ne prouve jamais l'existence.
:::

:::carte ref=K25 kp=MATH-103.C6:compter titre="À toi, sans aide : compter les passages"
Trace la courbe à main levée, avec la hauteur du sommet et celle du creux. Puis une droite horizontale.
:::

:::recap refs=P3,K11 titre="Sans regarder"
:::

## La tangente qui cherche {#S4}

:::manipuler modele=secante f="x^2 - 6" a=3 h=0.25 h_crans=-1,-0.75,-0.5,-0.25,0.25,0.5 x_min=0 x_max=4 approximation=oui ref=K26 kp=MATH-103.C6:newton titre="Où la tangente touche-t-elle l'axe ?"
La courbe coupe l'axe en $\sqrt{6}$, que l'on ne connaît pas. La tangente en $3$, elle, est une droite : on sait où elle coupe.
--- apres ---
On remplace une courbe difficile par une droite facile, et on avance jusqu'à l'axe. Puis on recommence de là.
:::

:::carte ref=K27 kp=MATH-103.C6:newton lire=def-newton figure=newton titre="La méthode de Newton"
Pour approcher une solution de $f(x) = 0$, on part d'un nombre $x$ et on le remplace par $x - \dfrac{f(x)}{f'(x)}$ : la hauteur, divisée par la pente. Puis on recommence.
:::

:::estompe ref=K28 kp=MATH-103.C6:newton montrer=0 titre="D'où vient la formule"
**L'idée** : écrire la tangente, et chercher où elle vaut $0$.
--- etape but="La tangente en 1" ---
$y = -1 + 2(x - 1) = 2x - 3$.
--- etape but="Son passage par l'axe" ---
$2x - 3 = 0$ : $x = 1{,}5$.
--- etape but="Un tour de plus" ---
$1{,}5 - \dfrac{0{,}25}{3} \approx 1{,}417$, à trois millièmes de $\sqrt{2}$.
:::

:::python kp=MATH-103.C6:newton titre="La racine de seize, en partant de huit"
```python
x = 8
for tour in range(2):
    x = (x + 16 / x) / 2
    print(x)
```
```sortie
5.0
4.1
```
:::

:::pont ref=K29 kp=MATH-103.C6:newton domaine=info titre="Le nombre de chiffres double"
En partant de $1$, un ordinateur trouve pour $\sqrt{2}$ : $1{,}5$, puis $1{,}4167$, puis $1{,}414216$, puis $1{,}41421356$.
--- apres ---
Beaucoup de calculs de racines et de divisions, sur une machine, suivent cette méthode ou une proche cousine.
:::

:::piege ref=K30 kp=MATH-103.C6:newton confiance=oui titre="Le manège"
--- apres ---
Deux défenses : choisir un départ proche, trouvé en coupant en deux, et vérifier la réponse dans l'équation. Un programme sérieux fait les deux.
:::

:::pont ref=K31 kp=MATH-103.C6:newton domaine=finance titre="Retrouver le taux à partir du prix"
Le marché affiche un prix. Il faut en déduire le taux, et l'équation n'a pas de solution facile à écrire.
--- apres ---
Hauteur à parcourir, divisée par la pente : c'est la sensibilité du chapitre précédent, utilisée à l'envers.
:::

:::recap refs=P4,K17 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K32 kp=MATH-103.C6:borner titre="Le moteur bridé"
Tu ne connais ni la formule, ni la courbe. Une seule information sur la pente.
:::

:::carte ref=K33 kp=MATH-103.C6:borner titre="Un logarithme entre deux fractions"
Pas une estimation : un encadrement dont tu es **certain**.
:::

:::carte ref=K34 kp=MATH-103.C6:rolle titre="Deux zéros en dessous, combien au-dessus ?"
On connaît la dérivée, on cherche la fonction. Le théorème de Rolle, à l'envers.
:::

:::carte ref=K35 kp=MATH-103.C6:variations titre="Toujours au-dessus"
Une inégalité pour une infinité de nombres. On ne peut pas les essayer tous.
:::

:::carte ref=K36 kp=MATH-103.C6:newton titre="Newton au ralenti"
D'habitude, trois ou quatre tours suffisent. Ici, quelque chose cloche.
:::
