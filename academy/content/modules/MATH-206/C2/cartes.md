## Un écart suspect {#S1}

:::mission ref=K01 kp=MATH-206.C2:triangle retour=S6 figure=comptes titre="Trois euros vingt"
Il est $23$ h. Des trottinettes en libre-service, une avenue, $500$ trajets dans la journée. La responsable des comptes pose les deux totaux sur la table. « C'est l'arrondi », dit le développeur, déjà en manteau. Tu le laisses partir ?
--- apres ---
Quand des erreurs s'ajoutent, le total ne dépasse jamais la somme de leurs tailles. Cette inégalité ne trouve pas la panne, mais elle dit ce que l'arrondi ne peut pas expliquer.
:::

:::predire ref=K02 kp=MATH-206.C2:triangle titre="Un seul ticket"
Commence petit. Le serveur a calculé un prix avec une ribambelle de décimales ; le ticket affiche $2{,}37$ €. Tu ne connaîtras jamais l'erreur exacte. Que peux-tu en dire quand même ?
--- apres ---
Tu ne connais pas l'erreur. Tu connais son **plafond**. Tout le chapitre travaille avec des plafonds.
:::

:::predire ref=K03 kp=MATH-206.C2:distance titre="Regarde, presque pas d'erreur"
Le développeur sort deux tickets au hasard. Pour chacun, il calcule « affiché moins exact ». Il additionne les deux résultats, et se frotte les mains. Refais son calcul, puis fais le tien.
--- apres ---
Avec les signes, deux erreurs bien réelles s'effacent. Il nous faut un outil qui garde la **taille** et oublie le signe.
:::

## Une distance, pas un signe {#S2}

:::predire ref=K04/1 kp=MATH-206.C2:distance titre="La tournée de minuit"
Le mécanicien part ramasser les trottinettes à plat. L'avenue est droite, longue de $10$ km. Une position est un nombre : des kilomètres depuis le début. Sa consigne tient en une phrase.
--- apres ---
Un intervalle dit où commencer et où finir. La consigne disait mieux : un **centre**, et une **marge**.
:::

:::carte ref=K05 kp=MATH-206.C2:distance lire=def-distance figure=avenue titre="Le mot : valeur absolue"
$\lvert x - a \rvert$ est la **distance** entre $x$ et $a$. « À $\varepsilon$ au plus de $a$ » s'écrit $\lvert x - a \rvert \leq \varepsilon$, et se lit $a - \varepsilon \leq x \leq a + \varepsilon$. La lettre $\varepsilon$ (« epsilon ») est une marge, strictement positive. À toi de faire le chemin inverse.
:::

:::classer ref=K06 kp=MATH-206.C2:distance titre="Le dépôt est au km −3"
Le dépôt se trouve $3$ km **avant** le début de l'avenue : sa position est $-3$. Quelqu'un a écrit quatre formules au feutre sur la porte du fourgon. Chacune est une distance. Mais à quoi ?
--- apres ---
Une distance se lit avec un **moins** au milieu : $x + 3 = x - (-3)$. Et $\lvert 3 - x \rvert = \lvert x - 3 \rvert$ : à l'aller ou au retour, le trajet a la même longueur.
:::

:::manipuler modele=limite f="abs(2x - 3)" en=1.5 limite=0 epsilon=1 delta=1 delta_min=0.1 delta_max=1 delta_pas=0.1 x_min=0 x_max=3 ref=K07 kp=MATH-206.C2:distance titre="Le boîtier qui compte double"
Ce vieux boîtier devrait donner la distance au km $1{,}5$. Il affiche $\lvert 2x - 3 \rvert$, et il sonne au-dessus de $1$, le haut de la bande grise. Resserre $\delta$ (« delta »), l'éloignement permis, jusqu'à ce que la courbe ne sorte plus de la bande.
--- apres ---
$\lvert 2x - 3 \rvert = 2 \lvert x - 1{,}5 \rvert$ : sors le $2$, et la distance réapparaît. L'affichage grossit deux fois, donc la marge fond de moitié.
:::

:::estompe ref=K08 kp=MATH-206.C2:distance montrer=1 titre="Sortir le facteur d'abord"
On cherche les $x$ tels que $\lvert 4x + 8 \rvert \leq 6$. **L'idée** : faire apparaître « $x$ moins quelque chose ».
--- etape but="Sortir le facteur" ---
$4x + 8 = 4(x + 2)$, donc $\lvert 4x + 8 \rvert = 4 \lvert x + 2 \rvert$.
--- etape but="Isoler la distance" ---
$4 \lvert x + 2 \rvert \leq 6$ équivaut à $\lvert x - (-2) \rvert \leq 1{,}5$.
--- etape but="Lire l'intervalle" ---
À $1{,}5$ au plus de $-2$ : de $-3{,}5$ à $-0{,}5$, bornes comprises.
:::

:::piege ref=K09 kp=MATH-206.C2:distance confiance=oui titre="« Je retire le moins »"
Le développeur relit le programme du boîtier et soupire : « $\lvert -a \rvert = a$, évidemment. Une valeur absolue, ça retire le signe moins. » Il a raison. Parfois.
--- apres ---
Une lettre cache son signe : $-a$ peut très bien être positif. $\lvert a \rvert$ est **le plus grand** des deux nombres $a$ et $-a$. C'est aussi $\sqrt{a^2}$.
:::

:::recap refs=P1,K04/2 titre="Deux consignes, de tête"
:::

## Au pire, les erreurs s'ajoutent {#S3}

:::manipuler modele=secante f="abs(x - 2) + abs(x - 7)" a=0 a_min=0 a_max=9 a_pas=0.5 h=0.5 h_crans=0.25,0.5 x_min=0 x_max=10 sans=derivee,formule nom_x="position (km)" nom_y="total (km)" ref=K10 kp=MATH-206.C2:triangle titre="Où garer le fourgon ?"
Deux bornes à réparer, aux km $2$ et $7$. Le mécanicien se gare **une seule fois**, puis va à pied à chacune. La courbe donne le total des deux distances. Déplace le fourgon avec $a$ : le total s'affiche sous le nom $f(a)$. À partir d'où cesse-t-il de baisser ?
--- apres ---
Entre les deux bornes, toutes les places se valent : ce que l'on gagne d'un côté, on le perd de l'autre. Dehors, c'est plus long. Un détour ne **raccourcit jamais** un trajet.
:::

:::carte ref=K11/1 kp=MATH-206.C2:triangle lire=prop-triangle titre="L'inégalité triangulaire"
Pour tous réels : $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$. En distances : $\lvert a - b \rvert \leq \lvert a - c \rvert + \lvert c - b \rvert$, passer par $c$ ne raccourcit rien. Une trottinette avance de $x$, puis de $y$ : à gauche, la distance entre départ et arrivée ; à droite, ce qu'elle a **roulé**.
:::

:::estompe ref=K12 kp=MATH-206.C2:triangle montrer=1 titre="La preuve : encadrer, ajouter, relire"
À prouver : $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$, pour **tous** les réels. **L'idée** : ne jamais demander quel est le signe.
--- etape but="Encadrer chaque nombre" ---
$x$ vaut $\lvert x \rvert$ ou $-\lvert x \rvert$. Donc $-\lvert x \rvert \leq x \leq \lvert x \rvert$, et de même $-\lvert y \rvert \leq y \leq \lvert y \rvert$.
--- etape but="Ajouter les deux encadrements" ---
$-(\lvert x \rvert + \lvert y \rvert) \leq x + y \leq \lvert x \rvert + \lvert y \rvert$.
--- etape but="Relire comme une distance à zéro" ---
$x + y$ est entre $-M$ et $M$, avec $M = \lvert x \rvert + \lvert y \rvert$. C'est exactement $\lvert x + y \rvert \leq M$.
:::

:::predire ref=K13/1 kp=MATH-206.C2:triangle figure=deux-points titre="Deux points bleus qui mentent"
La carte du mécanicien montre deux trottinettes sur l'avenue. Mais un point bleu ment toujours un peu, et personne ne sait dans quel sens. Combien de mètres les séparent **vraiment** ?
--- apres ---
Les deux points peuvent mentir l'un vers l'autre, ou dos à dos. Tu ignores ce qui s'est passé cette nuit, et tu garantis quand même un intervalle.
:::

:::carte ref=K14 kp=MATH-206.C2:triangle lire=prop-ecart figure=extremes titre="Et au moins ?"
L'inégalité triangulaire **majore**. Retournée, elle **minore** : $\big\lvert \lvert x \rvert - \lvert y \rvert \big\rvert \leq \lvert x - y \rvert$. L'écart entre deux tailles ne dépasse jamais la distance entre les deux nombres. La preuve ajoute $y$ et le retire aussitôt. Le vent a mélangé ses lignes : range-les.
:::

:::piege ref=K15/1 kp=MATH-206.C2:triangle confiance=oui titre="Soustraire, donc effacer ?"
La trottinette n° $12$ avait $80$ % de batterie ce matin, $35$ % ce soir. Chaque relevé se trompe de $2$ points au plus. « J'ai soustrait, dit le développeur, alors les erreurs se soustraient aussi. $45$ points, pile. »
--- apres ---
On soustrait les mesures, jamais les erreurs. Un relevé trop haut, puis un relevé trop bas : les deux fautes poussent **du même côté**.
:::

:::exemple ref=K16 kp=MATH-206.C2:triangle pourquoi_apres=1 titre="Dix relevés valent-ils mieux qu'un ?"
Le mécanicien relève dix fois la même position, à $5$ m près chaque fois, puis fait la moyenne. « Dix fois plus de relevés, dix fois moins d'erreur. » Peut-il le **garantir** ?
--- etape but="Borner le total des erreurs" ---
L'inégalité triangulaire, terme après terme : la somme des dix erreurs ne dépasse pas $10 \times 5 = 50$ m.
--- etape but="Diviser" ---
La moyenne divise cette somme par $10$ : son erreur ne dépasse pas $\dfrac{50}{10} = 5$ m.
--- etape but="Se demander si le pire peut arriver" ---
Oui : si les dix relevés sont tous trop longs de $5$ m, la moyenne aussi. Souvent, les erreurs se compensent en partie. « Souvent » relève des probabilités, pas d'une garantie.
:::

:::pont ref=K17 kp=MATH-206.C2:triangle domaine=physique titre="Dix milliardièmes de seconde"
D'où viennent ces mètres en trop ? En partie des horloges. Un signal part d'un satellite, ton téléphone mesure sa durée de trajet, puis multiplie par la vitesse de la lumière : $299\,792\,458$ m/s. Une horloge qui tousse, et te voilà sur le trottoir d'en face.
--- apres ---
C'est pourquoi les satellites de navigation emportent des horloges atomiques. Un retard qu'aucun humain ne peut sentir vaut déjà plusieurs mètres.
:::

:::recap refs=P2,K13/2 titre="Au pire, deux fois"
:::

## Plus petit que tout {#S4}

:::predire ref=K18 kp=MATH-206.C2:nul confiance=oui titre="Le prix qui ne finit pas"
Une heure du matin. L'imprimante crache un ticket bizarre : « $0{,}999\dots$ € », avec des $9$ sans fin. La responsable refuse de le compter pour un euro : « C'est un peu moins. »
--- apres ---
Tu n'es pas convaincu ? Très bien. Alors dis **de combien** il manque. Un écart, un seul, aussi petit que tu veux.
:::

:::predire ref=K19/1 kp=MATH-206.C2:nul titre="Donne ton écart"
Le développeur répond à la place de la responsable : « Il manque un millionième. Ça existe, un millionième, non ? » Compte les $9$ qu'il te faut pour lui donner tort.
--- apres ---
Il peut annoncer n'importe quel écart : quelques $9$ de plus le démentent. Ce qui sépare $0{,}999\dots$ de $1$ est plus petit que **tout** nombre strictement positif.
:::

:::carte ref=K20 kp=MATH-206.C2:nul lire=prop-nul titre="Plus petit que tout, donc nul"
Si un nombre positif ou nul est plus petit que **tous** les $\varepsilon > 0$, c'est $0$. Pour deux réels : si $\lvert a - b \rvert \leq \varepsilon$ **pour tout** $\varepsilon > 0$, alors $a = b$. Une distance nulle, c'est un seul et même nombre. Mais attention aux phrases qui ressemblent à celle-là.
:::

:::estompe ref=K21 kp=MATH-206.C2:nul montrer=1 titre="La preuve, en trois lignes"
À prouver : si $\lvert a - b \rvert \leq \varepsilon$ pour tout $\varepsilon > 0$, alors $a = b$. **L'idée** : s'il restait un écart, on le prendrait à son propre jeu.
--- etape but="Supposer le contraire" ---
Par l'absurde, $a \neq b$. L'écart $d = \lvert a - b \rvert$ est donc strictement positif.
--- etape but="Choisir un ε gênant" ---
On prend $\varepsilon = \dfrac{d}{2}$, strictement positif. L'hypothèse vaut pour tout $\varepsilon$, donc pour celui-là : $d \leq \dfrac{d}{2}$.
--- etape but="Conclure" ---
Un nombre strictement positif n'est jamais plus petit que sa moitié. Contradiction : $a = b$.
:::

:::piege ref=K22 kp=MATH-206.C2:nul confiance=oui titre="À un milliardième près"
Le développeur compare $\dfrac{1}{3}$ et $0{,}3333333333$, avec dix chiffres $3$. « Testé : moins d'un milliardième d'écart. Autant dire rien. C'est le même nombre. » Donne-lui tort avec **un seul** $\varepsilon$.
--- apres ---
« Pour tout $\varepsilon$ » ne se teste pas, il se **démontre**. Dix essais réussis ne disent rien du onzième.
:::

:::python kp=MATH-206.C2:nul titre="La caisse a sa propre idée de l'égalité"
```python
# == : « sont-ils égaux ? »
# True : oui    False : non
print(0.1 + 0.2 == 0.3)
# abs : la valeur absolue
# 1e-9 : un milliardième
ecart = abs(0.1 + 0.2 - 0.3)
print(ecart < 1e-9)
```
```sortie
False
True
```
--- apres ---
Pas égaux : la machine range $0{,}1$ à peu près, et l'erreur se voit. Mais **proches**, oui. Entre deux résultats de calcul, pose toujours la seconde question : elle parle de distance.
:::

## Couper, puis glisser une fraction {#S5}

:::predire ref=K23/1 kp=MATH-206.C2:decimales titre="Le panneau d'à côté"
Deux heures. Une trottinette est restée sur la route du dépôt, avant le début de l'avenue. Un panneau marque chaque kilomètre, y compris du côté négatif. « Coupe après la virgule », conseille le développeur.
--- apres ---
Couper après la virgule rapproche de $0$ : du côté négatif, on part donc vers la **droite**. En Python, `int(-2.3)` répond `-2`, et le mécanicien cherche sa trottinette au mauvais endroit.
:::

:::carte ref=K24 kp=MATH-206.C2:decimales lire=def-entiere titre="Le mot : partie entière"
$E(x)$ est le **plus grand entier au plus égal à** $x$ : $E(x) \leq x < E(x) + 1$. Donc $E(7{,}9) = 7$ et $E(7) = 7$. Les livres écrivent aussi $\lfloor x \rfloor$. Elle arrondit vers la gauche. La caisse, elle, facture toute minute commencée : il lui faut l'inverse.
:::

:::carte ref=K25 kp=MATH-206.C2:decimales lire=prop-decimales figure=regle titre="Une règle de plus en plus fine"
Gradue la règle tous les $\dfrac{1}{10^n}$. Garde le trait juste à gauche de $x$, ou $x$ lui-même s'il est sur un trait : $d_n = \dfrac{E(10^n x)}{10^n}$. Alors
$$d_n \leq x < d_n + \dfrac{1}{10^n}.$$
Une décimale de plus, et l'erreur garantie est divisée par $10$.
:::

:::pont ref=K26/1 kp=MATH-206.C2:decimales domaine=pro titre="Le graphique qui fâche"
La responsable répartit les pannes du mois entre les quartiers. Tous à égalité : chacun la même part. Elle arrondit chaque part au pour cent le plus proche, dessine son graphique, puis additionne les étiquettes pour vérifier.
--- apres ---
Personne ne s'est trompé : chaque étiquette a bougé d'un demi-point au plus, et ces demi-points s'ajoutent. D'où la note en bas de certains rapports : « total différent de $100$ en raison des arrondis ».
:::

:::predire ref=K27 kp=MATH-206.C2:densite titre="Moins de six mètres"
Deux trottinettes sont garées à $\sqrt{2}$ km et à $1{,}42$ km. Il faut planter une borne **entre** les deux, et le logiciel n'accepte que des fractions de kilomètre. Cherche, calculatrice permise.
--- apres ---
Trouvé, avec une liste toute faite. Et si elles étaient à un millimètre l'une de l'autre ? À un milliardième de millimètre ? Il faut une recette qui ne rate **jamais**.
:::

:::exemple ref=K28 kp=MATH-206.C2:densite pourquoi_apres=1 titre="Des pas plus courts que le fossé"
Entre $\sqrt{2}$ et $1{,}42$, un fossé. Pars de $0$ et avance par pas égaux de $\dfrac{1}{q}$. Des pas **plus courts que le fossé** ne peuvent pas l'enjamber.
--- etape but="Mesurer le fossé" ---
$1{,}42 - \sqrt{2} \approx 0{,}0058$. Un pas de $\dfrac{1}{100}$ est trop long : il peut sauter par-dessus.
--- etape but="Choisir un pas plus court" ---
$\dfrac{1}{200} = 0{,}005$ convient : on prend $q = 200$.
--- etape but="Poser le pied juste après le bord" ---
$200\sqrt{2} \approx 282{,}84$. Le premier pas qui dépasse $\sqrt{2}$ porte le numéro $p = E(200\sqrt{2}) + 1 = 283$.
--- etape but="Contrôler" ---
$\dfrac{283}{200} = 1{,}415$ : plus que $1{,}41421\dots$, moins que $1{,}42$.
:::

:::carte ref=K29 kp=MATH-206.C2:densite lire=prop-densite figure=pas titre="Partout, une fraction"
Entre deux réels $a < b$, il y a toujours une fraction. On dit que $\mathbb{Q}$ est **dense** dans $\mathbb{R}$. La recette marche pour tous les fossés à la fois, à condition de l'écrire avec des lettres. Range ses quatre lignes.
:::

:::estompe ref=K30/1 kp=MATH-206.C2:densite montrer=1 titre="La recette, sur un autre fossé"
Glisse une fraction entre $\sqrt{3} \approx 1{,}73205$ et $1{,}74$.
--- etape but="Mesurer le fossé" ---
$1{,}74 - \sqrt{3} \approx 0{,}00795$.
--- etape but="Choisir un pas plus court" ---
$\dfrac{1}{0{,}00795} \approx 125{,}8$ : tout $q$ à partir de $126$ convient. Prenons $130$.
--- etape but="Poser le pied juste après le bord" ---
$130\sqrt{3} \approx 225{,}17$, donc $p = 226$. Contrôle : $\dfrac{226}{130} \approx 1{,}7385$.
:::

:::piege ref=K31 kp=MATH-206.C2:densite confiance=oui titre="Des fractions partout, donc rien d'autre ?"
Le développeur tient enfin sa revanche : « Entre deux réels, toujours une fraction. Il n'y a donc de place pour rien d'autre. Tout réel est une fraction. »
--- apres ---
**Dense** veut dire « il y en a partout », pas « il n'y a que cela ». L'inverse est vrai aussi : entre deux fractions, il y a toujours un réel qui n'en est pas une. Tu le prouveras en exercice.
:::

:::pont ref=K32 kp=MATH-206.C2:densite domaine=pro titre="Une feuille, une règle, un pli"
Prends une feuille A4 et mesure-la, au millimètre. Plie-la en deux : la moitié a la même forme que la feuille entière. Un seul rapport permet cela. Et aucune machine ne sait le couper exactement.
--- apres ---
La moitié garde la forme quand $\dfrac{L}{l} = \dfrac{l}{L/2}$, donc quand $\left(\dfrac{L}{l}\right)^2 = 2$. Le rapport visé est $\sqrt{2}$. L'usine, elle, coupe à une fraction voisine : celle du carnet rouge, dans le cours sur les démonstrations.
:::

:::recap refs=P3,P4,P5 kp=MATH-206.C2:densite titre="Avant le lever du jour"
:::

## Comme un quant {#S6}

:::carte ref=K33 kp=MATH-206.C2:distance titre="À toi : sans séparer les cas"
La méthode du lycée ouvre un tableau de signes à trois colonnes. Range-le. Lis chaque valeur absolue à voix haute, comme une distance, et l'inégalité devient une phrase.
:::

:::carte ref=K34 kp=MATH-206.C2:triangle titre="À toi : un dépôt pour cinq bornes"
Une longue route, cinq bornes, dont une très loin des autres. Tout le monde a envie de calculer une moyenne. Avant de céder, repense au fourgon.
:::

:::carte ref=K35 kp=MATH-206.C2:nul titre="À toi : le programme de la nuit"
Trois heures du matin. Le programme du développeur devait ajouter $0{,}1$ jusqu'à arriver à $1$, puis s'éteindre. Le ventilateur de l'ordinateur souffle toujours.
:::

:::carte ref=K36 kp=MATH-206.C2:densite titre="À toi : onze nombres, dix tiroirs"
Avec un dénominateur $q$, on approche n'importe quel réel à $\dfrac{1}{2q}$ près : le trait le plus proche suffit. Certaines fractions font bien mieux. Pour prouver qu'il y en a toujours une, pas de calcul : des tiroirs.
:::
