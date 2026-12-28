## Le compteur qui monte {#S1}

:::mission ref=K01 kp=MATH-104.C3:cumul retour=S5 titre="Couper au sommet ?"
Réunion au studio. La productrice : « On coupe les serveurs quand le jeu est au plus haut, en beauté. » Le développeur : « Non, quand il retombe à son niveau de départ. » La comptable lève les yeux : « Et si on regardait **le total** ? » Tu tranches.
--- apres ---
Le total grandit tant que le jeu rapporte, même de moins en moins. Il est au plus haut quand le résultat tombe à zéro.
:::

:::predire ref=K02 kp=MATH-104.C3:cumul confiance=oui titre="Cinq semaines, un compteur"
Commence petit : cinq semaines d'un autre jeu, et un compteur qui additionne.
--- apres ---
La semaine record et le total record ne tombent pas au même moment. Le total s'est nourri de semaines moins bonnes, jusqu'à la première perte.
:::

:::manipuler modele=secante f="24*x + 5*x^2 - x^3/3" a=1 a_min=1 a_max=14 a_pas=1 h=0.1 h_crans=0.01,0.1 x_min=0 x_max=15 sans=formule,image,derivee nom_x=semaine nom_y=total unite_x=sem. unite_y=k€ ref=K03 kp=MATH-104.C3:cumul titre="Le total raconte autre chose"
Cette courbe est le **total** gagné, pas le résultat de la semaine. Fais avancer le point et surveille la pente.
--- apres ---
La pente du total, c'est ce que le jeu rapporte à cet instant. Pente record à $5$, pente nulle à $12$ : le sommet de l'une n'est pas le sommet de l'autre.
:::

:::carte ref=K04 kp=MATH-104.C3:cumul lire=def-cumul figure=courbe-et-total titre="Le mot : un cumul"
Une aire dont le bout **avance** est un **cumul** :
$$A(x) = \int_a^x f(t)\,\mathrm{d}t.$$
Le départ $a$ ne bouge pas, et $A(a) = 0$. On écrit $x$ pour le bout, $t$ pour les instants d'avant : deux rôles, deux lettres. Essaie sur une aire que tu sais déjà calculer.
:::

:::classer ref=K05 kp=MATH-104.C3:cumul titre="Monte, baisse, et à quel rythme ?"
Deux questions à chaque fois. Le résultat est-il positif ? Devient-il plus gros, ou plus petit ?
:::

:::carte ref=K06 kp=MATH-104.C3:cumul titre="À toi : le meilleur jour pour arrêter"
Un nouveau jeu, une nouvelle réunion. Cette fois, personne ne te donne la courbe du total.
:::

:::recap refs=P1 kp=MATH-104.C3:cumul titre="Sans regarder"
:::

## Sa vitesse, c'est la courbe {#S2}

:::predire ref=K07 kp=MATH-104.C3:derivee-cumul confiance=oui titre="Un dixième de semaine"
Zoome sur un court instant de la vie du jeu.
--- apres ---
Le vrai gain est $4{,}81$ k€. Sur un temps très court, la courbe n'a pas le temps de bouger : la tranche est presque un rectangle.
:::

:::manipuler modele=secante f="24*x + 5*x^2 - x^3/3" a=3 h=2 h_crans=-2,-1,-0.5,-0.1,0.1,0.5,1,2 x_min=0 x_max=14 sans=formule,image,derivee nom_x=semaine nom_y=total unite_x=sem. unite_y=k€ ref=K08 kp=MATH-104.C3:derivee-cumul titre="Le total, de plus près"
Voici de nouveau le total, que la figure appelle $f$. Le taux affiché est le gain entre $3$ et $3 + h$, divisé par $h$. Resserre, des deux côtés.
--- apres ---
$45$, c'est exactement ce que le jeu rapporte à $t = 3$ : $24 + 30 - 9$ k€ par semaine. Coïncidence, ou loi ?
:::

:::carte ref=K09 kp=MATH-104.C3:derivee-cumul lire=prop-tfa titre="La loi : la vitesse du cumul, c'est la courbe"
Si $f$ est **continue**, $A(x) = \int_a^x f(t)\,\mathrm{d}t$ est dérivable et $A'(x) = f(x)$. Tu l'avais déjà vu : le cumul de $2t$ est $x^2$, dont la dérivée est $2x$. C'est la première moitié du **théorème fondamental**.
:::

:::estompe ref=K10 kp=MATH-104.C3:derivee-cumul montrer=0 figure=tranche-mince titre="Pourquoi ça marche toujours"
**L'idée** : coincer une tranche entre deux rectangles, puis la faire maigrir.
--- etape but="Essayer avec des nombres" ---
La tranche tient sous un rectangle de hauteur $46{,}75$ et de largeur $0{,}5$ : au plus $23{,}375$ k€.
--- etape but="Écrire le gain comme une aire" ---
$A(x + h) - A(x) = \int_x^{x+h} f(t)\,\mathrm{d}t$, d'après la relation de Chasles.
--- etape but="Coincer la tranche" ---
$m\,h \leq A(x + h) - A(x) \leq M\,h$ : c'est l'inégalité de la moyenne.
--- etape but="Diviser par h, puis le faire fondre" ---
$m \leq \dfrac{A(x + h) - A(x)}{h} \leq M$. Comme $f$ est continue en $x$, $m$ et $M$ tendent vers $f(x)$. Les gendarmes concluent : $A'(x) = f(x)$. Avec $h < 0$, la même idée marche.
:::

:::piege ref=K11 kp=MATH-104.C3:derivee-cumul confiance=oui titre="Le jour où le prix change"
--- apres ---
Le cumul adoucit les sauts : il n'en garde qu'une pointe. Mais en ce point, plus de dérivée. Voilà pourquoi le théorème réclame une fonction continue.
:::

:::pont ref=K12 kp=MATH-104.C3:derivee-cumul domaine=maths titre="L'affaire classée se rouvre"
Personne n'a jamais écrit de primitive de $e^{x^2}$ avec les fonctions que tu connais, et l'on a prouvé que c'est impossible. Affaire classée ? Tu as maintenant une nouvelle pièce au dossier.
--- apres ---
**Toute** fonction continue a une primitive : son cumul. La célèbre courbe en cloche des probabilités est dans ce cas : pas de formule pour ses aires, mais une machine les calcule très bien.
:::

:::pont ref=K13 kp=MATH-104.C3:derivee-cumul domaine=physique titre="Deux cadrans, un seul trajet"
Ton tableau de bord contient ce chapitre. Le compteur kilométrique est un cumul ; l'aiguille de vitesse est sa dérivée. Chacun permet de retrouver l'autre.
--- apres ---
Certains radars marchent ainsi : deux passages, une durée, une vitesse moyenne. Freiner devant la caméra ne sert à rien.
:::

:::recap refs=P2,K06/2 titre="Sans regarder"
:::

## Deux hauteurs suffisent {#S3}

:::predire ref=K14 kp=MATH-104.C3:calculer confiance=oui titre="Adieu, les rectangles"
Cette aire a déjà demandé des sommes de carrés et une limite. Recommence, avec deux indices seulement.
--- apres ---
Deux lignes au lieu d'une page. Et ce n'est pas un coup de chance : cela marche avec toutes les fonctions continues dont tu connais une primitive.
:::

:::carte ref=K15 kp=MATH-104.C3:calculer lire=prop-calcul titre="La méthode, en une ligne"
Si $f$ est continue sur $[a\,;b]$ et si $F$ est **une** primitive de $f$ :
$$\int_a^b f(x)\,\mathrm{d}x = \big[F(x)\big]_a^b = F(b) - F(a).$$
La borne du haut, moins celle du bas : c'est la seconde moitié du théorème. Avant de t'en servir, mets ses gestes dans l'ordre.
:::

:::exemple ref=K16 kp=MATH-104.C3:calculer pourquoi_apres=2 titre="Un calcul complet, contrôle compris"
Calcule $\int_1^3 \left(2x + \dfrac{6}{x^2}\right)\mathrm{d}x$.
--- etape but="Vérifier, puis remonter" ---
Continue sur $[1\,;3]$ : $0$ est dehors. Une primitive : $x^2 - \dfrac{6}{x}$.
--- etape but="Calculer deux hauteurs, soustraire" ---
En $3$ : $9 - 2 = 7$. En $1$ : $1 - 6 = -5$. Donc $7 - (-5) = 12$.
--- etape but="Contrôler" ---
Entre $1$ et $3$, la fonction reste entre $5$ et $8$. Largeur $2$ : l'aire est entre $10$ et $16$. $12$ est possible.
:::

:::estompe ref=K17 kp=MATH-104.C3:calculer montrer=0 titre="Pourquoi n'importe quelle primitive convient"
**L'idée** : comparer ta primitive $F$ au cumul $A$. Ce sont deux sœurs.
--- etape but="Dériver la différence" ---
$(A - F)' = f - f = 0$ : sur un intervalle, $A - F$ est constante.
--- etape but="Trouver la constante au départ" ---
$A(a) - F(a) = 0 - F(a) = -F(a)$.
--- etape but="Lire à l'arrivée" ---
$A(b) - F(b) = -F(a)$ aussi, donc $\int_a^b f(t)\,\mathrm{d}t = A(b) = F(b) - F(a)$. Ici, $11 - (-4) = 15$.
:::

:::piege ref=K18 kp=MATH-104.C3:calculer confiance=oui titre="L'exponentielle, de zéro à un"
--- apres ---
« En zéro, ça fait zéro » : vrai pour $x^2$ ou $x^3$, faux ici. Écris toujours la valeur du bas, même quand elle paraît évidente.
:::

:::carte ref=K19 kp=MATH-104.C3:calculer titre="À toi : le verdict en chiffres"
La productrice voulait couper à $t = 5$. Combien cela aurait-il coûté ? Calcule les deux totaux, et tu auras de quoi lui répondre.
:::

:::python kp=MATH-104.C3:calculer titre="Sept hausses, une soustraction"
```python
def F(t):
    a = 24*t + 5*t**2
    return a - t**3/3

somme = 0
for k in range(5, 12):
    hausse = F(k + 1) - F(k)
    somme = somme + hausse
print(round(somme, 2))
```
```sortie
228.67
```
--- apres ---
C'est $432 - 203{,}33$. Chaque hauteur du milieu est ajoutée une fois, retirée une fois : il ne reste que la dernière et la première. Couper au sommet aurait fait perdre plus de la moitié du total.
:::

:::piege ref=K20 kp=MATH-104.C3:calculer confiance=oui titre="Une aire négative sous une courbe positive"
--- apres ---
Une primitive juste ne suffit pas. Avant de calculer, cherche entre les bornes un point où la fonction n'existe pas : un bas qui s'annule, un logarithme de zéro.
:::

:::predire ref=K21 kp=MATH-104.C3:variation confiance=oui titre="La cuve"
Pour un débit, l'intégrale compte des litres. Mais lesquels ?
--- apres ---
L'intégrale d'une vitesse dit ce qui a **changé**. Elle ne sait pas d'où l'on part : c'est à toi de l'ajouter.
:::

:::carte ref=K22 kp=MATH-104.C3:variation lire=prop-variation titre="Niveau final = départ + variation"
$F(b) - F(a) = \int_a^b F'(t)\,\mathrm{d}t$ se lit aussi comme une recette :
$$F(b) = F(a) + \int_a^b F'(t)\,\mathrm{d}t.$$
Un débit donne un volume, une vitesse donne une distance, une accélération donne une vitesse. Le théorème est le même, les unités changent.
:::

:::pont ref=K23 kp=MATH-104.C3:variation domaine=finance titre="Tout n'a pas été gagné"
Un gérant annonce fièrement que son portefeuille a pris $3{,}3$ millions en cinq jours. Tu as la liste des résultats. Fais le tri.
--- apres ---
Un niveau qui monte ne prouve pas que l'on a gagné. Avant de juger, on sépare toujours les résultats et l'argent apporté.
:::

:::estompe ref=K24 kp=MATH-104.C3:variation montrer=0 titre="Une vieille règle, retrouvée en deux lignes"
« Dérivée positive, donc fonction croissante. » Tu l'as prouvé avec les accroissements finis. Voici un autre chemin.
--- etape but="Écrire l'écart comme une aire" ---
$f(b) - f(a) = \int_a^b f'(t)\,\mathrm{d}t$.
--- etape but="Lire le signe" ---
$f' \geq 0$ et $a < b$ : l'aire est positive ou nulle, donc $f(b) \geq f(a)$.
--- etape but="Aller plus loin" ---
Si $f' \geq 2$ sur une largeur de $5$, $f$ monte d'au moins $10$. Une vitesse minimale garantit une distance minimale.
:::

:::recap refs=P3,K25 kp=MATH-104.C3:variation titre="Sans regarder"
:::

## Entre deux courbes, et des bornes qui bougent {#S4}

:::predire ref=K26 kp=MATH-104.C3:entre-courbes confiance=oui titre="Un concurrent est lancé le même jour"
Son jeu démarre plus lentement que le tien, puis il accélère.
--- apres ---
Ton avance est une aire : celle qui sépare les deux courbes. Reste à la mesurer.
:::

:::manipuler modele=fonction famille=trinome a=1 b=0 c=0 x=0 x_min=-3 x_max=3 x_pas=0.5 compare=affine compare_m=1 compare_p=2 trace=complet sans=racines,delta,sommet nom_a=parabole nom_b=droite ref=K27 kp=MATH-104.C3:entre-courbes titre="Où la région commence-t-elle ?"
Une droite et une parabole enferment une région. Promène le point et compare les deux hauteurs : il te faut les deux bouts.
--- apres ---
Les bornes n'étaient pas données : les croisements les fournissent. Entre $-1$ et $2$, la droite est au-dessus.
:::

:::carte ref=K28 kp=MATH-104.C3:entre-courbes lire=def-aire-entre figure=haut-moins-bas titre="Des bâtonnets entre deux courbes"
En chaque $x$, un bâtonnet relie la courbe du bas à celle du haut. Sa longueur est **haut moins bas**. L'aire additionne tous les bâtonnets : $\int_a^b (\text{haut} - \text{bas})\,\mathrm{d}x$. Et si la région glisse sous l'axe ?
:::

:::estompe ref=K29 kp=MATH-104.C3:entre-courbes montrer=0 titre="La région, mesurée"
Tu as les bornes, $-1$ et $2$. Tu sais qui est en haut. Il reste à remonter et à soustraire.
--- etape but="Remonter haut moins bas" ---
Une primitive de $x + 2 - x^2$ est $\dfrac{x^2}{2} + 2x - \dfrac{x^3}{3}$.
--- etape but="Soustraire les deux hauteurs" ---
En $2$ : $\dfrac{10}{3}$. En $-1$ : $-\dfrac{7}{6}$. Aire : $\dfrac{10}{3} + \dfrac{7}{6} = \dfrac{9}{2}$.
:::

:::carte ref=K30 kp=MATH-104.C3:entre-courbes titre="À toi : une droite, une parabole"
Ni bornes, ni dessin : tout est à trouver. Un croquis de dix secondes vaut mieux qu'une page de calcul.
:::

:::piege ref=K31 kp=MATH-104.C3:entre-courbes confiance=oui titre="Trois croisements"
--- apres ---
Quand les courbes se croisent, celle du haut change. Coupe à **chaque** croisement, sinon les régions se mangent entre elles.
:::

:::predire ref=K32 kp=MATH-104.C3:borne-variable confiance=oui titre="Un bout pressé"
Jusqu'ici, le bout avançait au même pas que $x$. Maintenant, il court.
--- apres ---
La courbe au bout donne $2x^2$, la vraie vitesse est $4x^3$ : $2x$ fois plus. Et $2x$, c'est la vitesse du bout.
:::

:::carte ref=K33 kp=MATH-104.C3:borne-variable lire=prop-borne figure=bout-qui-avance titre="Hauteur au bout, fois vitesse du bout"
Quand $x$ avance de $h$, le bout $u(x)$ avance d'environ $u'(x) \times h$. La tranche est plus large, donc le gain aussi. Pour $B(x) = \int_a^{u(x)} f(t)\,\mathrm{d}t$ :
$$B'(x) = f\big(u(x)\big) \times u'(x).$$
C'est la règle de la composée.
:::

:::estompe ref=K34 kp=MATH-104.C3:borne-variable montrer=0 titre="Dériver une aire qu'on ne sait pas calculer"
Trois petites questions : où est le bout, à quelle vitesse va-t-il, que vaut la courbe là-bas ?
--- etape but="Trouver la vitesse du bout" ---
$u(x) = x^3$, donc $u'(x) = 3x^2$.
--- etape but="Lire la hauteur au bout" ---
$\sqrt{1 + (x^3)^2} = \sqrt{1 + x^6}$.
--- etape but="Multiplier" ---
$B'(x) = 3x^2\sqrt{1 + x^6}$.
:::

:::pont ref=K35 kp=MATH-104.C3:borne-variable domaine=pro titre="Ce qu'il reste à gagner"
La productrice revient : « Oublie le passé. Combien ce jeu peut-il **encore** rapporter, et à quelle vitesse ce trésor fond-il ? » Cette fois, c'est la borne du bas qui bouge.
--- apres ---
Décider, c'est regarder ce qui reste à gagner, pas ce qui l'est déjà. Tant que ce reste est positif, on continue.
:::

:::recap refs=P4,K30/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K36 kp=MATH-104.C3:cumul titre="Un sommet sans calculer l'aire"
Une intégrale pénible, une question simple. Demande-toi d'abord ce dont tu as **vraiment** besoin.
:::

:::carte ref=K37 kp=MATH-104.C3:derivee-cumul titre="Zéro sur zéro, avec une aire en haut"
Personne ne sait calculer cette aire avec une formule. La limite, si.
:::

:::carte ref=K38 kp=MATH-104.C3:derivee-cumul titre="Deux inconnues, une seule ligne"
Une seule égalité pour trouver une fonction **et** un nombre. Elle est vraie pour tout $x$ : c'est ta chance.
:::

:::carte ref=K39 kp=MATH-104.C3:derivee-cumul titre="L'inconnue est sous l'intégrale"
La valeur dépend des intérêts, qui dépendent de la valeur. On dirait un serpent qui se mord la queue.
:::

:::carte ref=K40 kp=MATH-104.C3:calculer titre="Une addition qui n'en finit pas"
Chaque terme devient minuscule, mais il y en a de plus en plus. Qui gagne ? Une réponse exacte t'attend.
:::
