## Monter ou descendre {#S1}

:::mission ref=K01 kp=MATH-106.C1:affine retour=S6 titre="Avant la conférence de presse"
La directrice des vélos te rattrape dans le couloir. La maire parle dans dix secondes, et son chiffre lui paraît louche. Tu réponds quoi, au jugé ? (Villes et comptes sont fictifs ; un nombre de vélos à virgule est une moyenne.)
--- apres ---
Quand une perte grandit avec la quantité et que l'ajout reste fixe, la suite va vers un niveau où les deux se compensent. Trouve ce niveau avant de calculer mois par mois.
:::

:::predire ref=K02 kp=MATH-106.C1:monotonie titre="Cinq mois, cinq baisses"
La maire veut fermer le bassin du soir : « Les abonnés s'en vont, tout le monde le voit. » Il te reste une formule et deux minutes.
--- apres ---
Les cinq premiers termes étaient justes, et ils ne disaient rien de la suite. Il faut un outil qui surveille **tous** les rangs d'un coup.
:::

:::carte ref=K03 kp=MATH-106.C1:monotonie lire=def-monotone titre="Surveiller le pas"
Le **pas** au rang $n$ est $u_{n+1} - u_n$. S'il est positif ou nul à chaque rang, la suite est **croissante**. S'il est négatif ou nul à chaque rang, elle est **décroissante**. Dans les deux cas, on dit qu'elle est **monotone**.
:::

:::exemple ref=K04 kp=MATH-106.C1:monotonie pourquoi_apres=2 titre="La meilleure semaine d'une affiche"
La semaine $n$, une affiche amène $u_n = n \times 0{,}85^n$ centaines d'abonnés. Quand rapporte-t-elle le plus ? Le pas est pénible ici. Devant un produit, compare deux voisins par leur **quotient**.
--- etape but="Écrire le quotient" ---
$\dfrac{u_{n+1}}{u_n} = \dfrac{(n+1) \times 0{,}85^{n+1}}{n \times 0{,}85^n} = 0{,}85 \times \dfrac{n+1}{n}$.
--- etape but="Le comparer à 1" ---
$0{,}85(n+1) > n$ équivaut à $0{,}85 > 0{,}15n$, soit $n < 5{,}67$.
--- etape but="Conclure" ---
La suite monte jusqu'à $u_6$, puis descend. La sixième semaine est la meilleure : environ $226$ abonnés.
:::

:::carte ref=K05 kp=MATH-106.C1:monotonie titre="À toi : l'affiche qui dure"
Celle-ci s'use moins vite.
:::

:::piege ref=K06 kp=MATH-106.C1:monotonie confiance=oui titre="Toujours plus grand que 1"
--- apres ---
Doubler un nombre négatif l'enfonce. Le test du quotient ne vaut que si tous les termes sont **strictement positifs**. Dans le doute, reviens au pas : il marche partout.
:::

:::recap refs=P1,K05/2 titre="Sans regarder"
:::

## Un plafond {#S2}

:::predire ref=K07 kp=MATH-106.C1:majoree titre="La piste qui n'avance plus"
Chaque semaine, les ouvriers posent un peu moins que la semaine d'avant.
--- apres ---
Des pas qui tendent vers $0$ n'arrêtent pas une suite : celle-ci dépasse n'importe quel nombre, si l'on attend assez. Pour être sûr qu'une suite se calme, il faut autre chose : un **plafond**.
:::

:::carte ref=K08 kp=MATH-106.C1:majoree lire=def-bornee titre="Plafond, plancher"
$M$ est un **majorant** de la suite si $u_n \leq M$ à chaque rang : un plafond. Un **minorant** est un plancher. Une suite qui a un majorant est **majorée**, une suite qui a un minorant est **minorée**. Si elle a les deux, elle est **bornée**.
:::

:::classer ref=K09 kp=MATH-106.C1:majoree titre="Enfermées ou en fuite ?"
Pour chacune, calcule deux ou trois termes lointains avant de choisir.
:::

:::manipuler modele=fonction famille=trinome a=-0.5 b=1.5 c=0 x=0.1 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=1 compare=affine compare_m=1 compare_p=0 nom_x="part aujourd'hui" nom_y="part demain" nom_a=demain nom_b=aujourd'hui sans=racines,delta,sommet trace=complet ref=K10 kp=MATH-106.C1:monotone-bornee titre="La rumeur court la ville"
Un service vient d'ouvrir, et l'on en parle. L'espace entre la courbe et la droite est le gain d'un jour : cherche où il est le plus grand.
--- apres ---
Tu n'as aucune formule pour $u_{365}$, et pourtant tu sais où elle va : elle monte, et un plafond l'attend. Peut-on en faire une règle générale ?
:::

:::carte ref=K11 kp=MATH-106.C1:monotone-bornee lire=prop-monotone titre="Un sens, une barrière"
Une suite **converge** si elle tend vers un nombre. Sinon, elle **diverge**, même quand elle tend vers $+\infty$. **Théorème** : une suite croissante et majorée converge ; une suite décroissante et minorée aussi. On l'admet ; il sera prouvé dans un prochain module. Croissante et sans plafond, elle tend vers $+\infty$.
:::

:::estompe ref=K12 kp=MATH-106.C1:monotone-bornee montrer=1 titre="La rumeur converge : la preuve"
Il faut un sens et un plafond. L'un des deux est déjà fait.
--- etape but="Trouver le sens" ---
Le pas vaut $0{,}5\,u(1 - u)$ : positif quand $0 < u < 1$. La rumeur monte.
--- etape but="Trouver le plafond" ---
Demain, il manque $(1 - u)(1 - 0{,}5u)$ pour arriver à $1$. Ce produit est strictement positif : la part reste sous $1$.
--- etape but="Répéter et conclure" ---
Sous $1$ aujourd'hui, donc sous $1$ demain, puis après-demain, et de proche en proche à chaque rang. Croissante et majorée par $1$ : elle converge.
:::

:::piege ref=K13/1 kp=MATH-106.C1:monotone-bornee confiance=oui titre="Un plafond trop haut"
--- apres ---
Le théorème dit **que** la suite s'arrête, pas **où**. Tout nombre au-dessus d'un plafond est encore un plafond. La limite, elle, est inférieure ou égale à chacun d'eux. Reste à savoir où.
:::

:::recap refs=P2,K13/2 titre="Sans regarder"
:::

## Où va-t-elle s'arrêter ? {#S3}

:::predire ref=K14 kp=MATH-106.C1:point-fixe titre="Deux quartiers, une même règle"
Le quartier Sud est riche, le quartier Nord commence à peine. La directrice veut appliquer la même règle aux deux : « Ce sera juste. » Le sera-t-il ?
--- apres ---
Le départ s'oublie. Les deux parcs glissent vers le même niveau, l'un en montant, l'autre en descendant. Ce niveau, c'est la règle qui le choisit.
:::

:::manipuler modele=fonction famille=affine m=0.9 p=40 x=100 x_min=0 x_max=700 x_pas=50 compare=affine compare_m=1 compare_p=0 nom_x="ce mois-ci" nom_y="le mois prochain" nom_a="avec la règle" nom_b=inchangé sans=racines trace=complet ref=K15 kp=MATH-106.C1:point-fixe titre="Le parc qui ne bouge plus"
Une droite montre la règle, l'autre un parc inchangé. Avance le nombre de vélos jusqu'à ce que « le mois prochain » ressemble à « ce mois-ci ».
--- apres ---
En dessous, on ajoute plus qu'on ne perd ; au-dessus, c'est l'inverse. À ce niveau-là, les deux se compensent exactement.
:::

:::carte ref=K16 kp=MATH-106.C1:point-fixe lire=def-point-fixe figure=escalier titre="Le point fixe"
Un **point fixe** de la règle $u_{n+1} = f(u_n)$ est un nombre $\ell$ que la règle laisse en place : $f(\ell) = \ell$. Sur le dessin, la suite monte l'escalier entre les deux droites. Si une suite **converge** et si $f$ est continue, sa limite est un point fixe.
:::

:::piege ref=K17 kp=MATH-106.C1:point-fixe confiance=oui titre="La dette qui devait se calmer"
--- apres ---
Résoudre $\ell = f(\ell)$ ne prouve pas que la suite y va : on n'obtient que des **candidats**. Avec $3\,900$ € de dette, les mêmes $60$ € suffiraient à l'éteindre. Avec $5\,000$, elle s'envole.
:::

:::estompe ref=K18 kp=MATH-106.C1:point-fixe montrer=1 titre="Où finit la rumeur ?"
Tu avais deviné. Maintenant, prouve-le.
--- etape but="S'assurer qu'une limite existe" ---
Croissante et majorée par $1$ : elle converge vers un nombre $\ell$.
--- etape but="Lister les candidats" ---
$\ell = \ell + 0{,}5\,\ell(1 - \ell)$ donne $\ell(1 - \ell) = 0$ : $0$ ou $1$.
--- etape but="Choisir" ---
La suite part de $0{,}1$ et monte : elle ne peut pas finir à $0$. La limite est $1$.
:::

:::carte ref=K19 kp=MATH-106.C1:point-fixe titre="La méthode, dans l'ordre"
La rumeur et la dette avaient chacune un point fixe. Une seule y est allée. L'ordre des étapes ci-dessous est ce qui t'évite l'erreur.
:::

:::recap refs=P3,K16/2 titre="Sans regarder"
:::

## L'écart qui fond {#S4}

:::predire ref=K20 kp=MATH-106.C1:affine titre="Ne compte plus les vélos"
Retour au dossier de la maire. Cette fois, ne regarde pas le parc : regarde ce qui lui manque.
--- apres ---
Le nombre de vélos suit une règle à deux opérations. Le **manque**, lui, est simplement multiplié. Est-ce un coup de chance avec ces nombres-là ?
:::

:::estompe ref=K21 kp=MATH-106.C1:affine montrer=1 titre="Ce n'est pas un hasard : la preuve"
Prends n'importe quelle règle $u_{n+1} = q\,u_n + b$, avec $q \neq 1$.
--- etape but="Écrire deux lignes" ---
La règle : $u_{n+1} = q\,u_n + b$. Le point fixe : $\ell = q\,\ell + b$.
--- etape but="Soustraire" ---
Les $b$ disparaissent : $u_{n+1} - \ell = q\,u_n - q\,\ell = q(u_n - \ell)$.
--- etape but="Répéter" ---
$u_n - \ell = q^n(u_0 - \ell)$, donc $u_n = \ell + (u_0 - \ell)\,q^n$.
:::

:::exemple ref=K22 kp=MATH-106.C1:affine pourquoi_apres=3 titre="Le quartier Nord dans dix mois"
$u_0 = 100$ et $u_{n+1} = 0{,}9u_n + 40$. Combien de vélos dans dix mois, sans calculer les neuf premiers ?
--- etape but="Trouver le point fixe" ---
$0{,}1\ell = 40$, donc $\ell = 400$.
--- etape but="Mesurer l'écart de départ" ---
$100 - 400 = -300$ : le parc part $300$ vélos trop bas.
--- etape but="Faire fondre l'écart" ---
$u_n = 400 - 300 \times 0{,}9^n$.
--- etape but="Calculer" ---
$0{,}9^{10} \approx 0{,}349$, donc $u_{10} \approx 400 - 105 = 295$ vélos.
:::

:::carte ref=K23 kp=MATH-106.C1:affine titre="À toi : un parc trop grand"
Même méthode, autre règle. Attention au signe de l'écart.
:::

:::carte ref=K24 kp=MATH-106.C1:affine titre="À toi : la commande d'antivols"
La directrice commandera de nouveaux antivols quand le parc atteindra ce nombre. Elle veut une date.
:::

:::manipuler modele=limite u="28 + 10*(-0.8)^n" limite=28 epsilon=4 epsilon_crans=1,2,4 rang=1 rang_min=1 rang_max=24 rang_pas=1 n_max=40 y_min=18 y_max=38 unite_y=°C ref=K25 kp=MATH-106.C1:affine titre="Le régulateur trop nerveux"
La correction est trop forte : l'eau saute du trop chaud au trop froid. Mets l'écart permis à $1$ °C, puis avance $N$ jusqu'à ce que plus rien ne sorte.
--- apres ---
L'écart est multiplié par $-0{,}8$ : il change de côté à chaque fois, et il fond quand même. Pour converger, il suffit que $q$ soit strictement entre $-1$ et $1$.
:::

:::pont ref=K26 kp=MATH-106.C1:affine domaine=physique titre="Corriger trop fort"
Le technicien veut aller encore plus vite. Tous les ingénieurs connaissent cette tentation, du thermostat au pilote automatique.
--- apres ---
L'écart est multiplié par $1 - k$. Entre $0$ et $2$, la force $k$ calme le système. Au-delà de $2$, chaque correction est pire que l'erreur : il s'emballe.
:::

:::python kp=MATH-106.C1:affine titre="Cinquante ans de vélos"
```python
u = 600
for mois in range(600):
    u = 0.94 * u + 90
print(round(u))
print(u < 1500)
```
```sortie
1500
True
```
--- apres ---
Même au bout de $600$ mois, le parc est **encore** sous son point fixe : l'écart est devenu minuscule, pas nul. En changeant `90`, tu testes n'importe quelle décision de la maire.
:::

:::recap refs=K24/2,K23/2 titre="Sans regarder"
:::

## Prise en étau {#S5}

:::predire ref=K27 kp=MATH-106.C1:adjacentes figure=polygones titre="Pi, sans calculatrice"
Il y a plus de deux mille ans, Archimède n'a ni machine ni écriture décimale. Il a un cercle, une règle et une idée.
--- apres ---
Deux polygones faciles à mesurer, et le nombre inconnu coincé entre eux. Pour resserrer, il suffit d'ajouter des côtés.
:::

:::pont ref=K28 kp=MATH-106.C1:adjacentes domaine=maths titre="Doubler les côtés"
Archimède ne redessine rien : une formule donne le polygone suivant à partir des deux précédents. À toi le premier tour.
--- apres ---
À $96$ côtés, on lit $3{,}1410$ d'un côté et $3{,}1427$ de l'autre. Une suite monte, une suite descend, l'écart fond. Aucune des deux n'arrive, mais à deux elles désignent un seul nombre.
:::

:::carte ref=K29 kp=MATH-106.C1:adjacentes lire=def-adjacentes titre="Deux suites adjacentes"
Deux suites sont **adjacentes** si l'une est croissante, l'autre décroissante, et si leur écart tend vers $0$. Alors elles convergent vers **la même limite**, et cette limite est entre les deux à chaque rang. Voici la preuve, en désordre.
:::

:::piege ref=K30 kp=MATH-106.C1:adjacentes confiance=oui titre="Collées, et pourtant"
--- apres ---
Deux danseurs collés peuvent traverser toute la salle. L'écart ne suffit pas : vérifie aussi que l'une monte et que l'autre descend.
:::

:::pont ref=K31/1 kp=MATH-106.C1:adjacentes domaine=finance titre="Le prix d'un vélo"
La ville négocie sa prochaine commande. Chacun fait un pas vers l'autre à chaque tour. On coupe la poire en deux, non ?
--- apres ---
Les offres montent, les demandes descendent, l'écart fond : deux suites adjacentes. Le prix final dépend du rythme des concessions autant que des premières offres.
:::

:::recap refs=P4,K31/2 titre="Sans regarder"
:::

## Comme un quant {#S6}

:::pont ref=K32 kp=MATH-106.C1:affine domaine=finance titre="Une fondation peut-elle durer toujours ?"
Tout gérant d'un capital destiné à durer se pose cette question. Taux constant, ni impôt ni frais.
:::

:::carte ref=K33 kp=MATH-106.C1:monotonie titre="Quand vendre le tonneau ?"
Plus il vieillit, plus il vaut cher. Mais attendre a un prix.
:::

:::carte ref=K34 kp=MATH-106.C1:monotone-bornee titre="Une suite dont on ne sait presque rien"
Aucune formule. Juste une promesse sur la taille des pas.
:::

:::carte ref=K35 kp=MATH-106.C1:adjacentes titre="Un terme sur deux"
Elle ne monte pas, elle ne descend pas. Et si tu en regardais la moitié ?
:::

:::carte ref=K36 kp=MATH-106.C1:affine titre="Le vrai chiffre pour la maire"
Elle tient à ses $2\,000$ vélos, et l'élection est dans deux ans. Trouve ce qu'il faut acheter.
:::
