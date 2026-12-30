## Une fois tous les cent ans {#S1}

:::mission ref=K01 kp=INFO-204.C1:ajuster retour=S5 titre="Une fois tous les cent ans"
L'écran est rouge, et le calcul disait que cela n'arriverait pas.
--- apres ---
**Une loi se choisit, puis se vérifie.** On compte les jours extrêmes, on les compare à ce que la loi promettait, et l'on change de loi quand elle se trompe.
:::

:::predire ref=K02 kp=INFO-204.C1:echelle titre="Trois nombres"
Une seule ligne de Python remplace la table à la fin du manuel.
--- apres ---
**Le seuil, le centre, l'échelle.** Toutes les lois de SciPy suivent cet ordre. Confondre l'échelle et la variance est l'erreur la plus fréquente, et Python ne la signale pas.
:::

## D'un seuil à une part {#S2}

:::exemple ref=K03/3 kp=INFO-204.C1:cdf pourquoi_apres=1 titre="Avant, et après"
`norm.cdf(1.5)` affiche 0.933.
--- etape but="Avant" ---
93,3 % des valeurs sont sous 1,5 écart type.
--- etape but="Après" ---
$1 - 0{,}933 = 0{,}067$. `cdf` compte toujours depuis la gauche, jusqu'au seuil.
:::

:::carte ref=K05 kp=INFO-204.C1:cdf titre="Des deux côtés"
Une cloche, pliée en deux.
:::

:::estompe ref=K07 kp=INFO-204.C1:cdf montrer=2 titre="Entre deux seuils"
**L'idée** : tout ce qui est avant le haut, moins tout ce qui est avant le bas.
--- etape but="Le bas" ---
La part avant `a`, avec le bon centre et la bonne échelle.
--- etape but="Le haut" ---
La même chose, avec `b`.
--- etape but="L'écart" ---
Le plus grand moins le plus petit.
:::

:::carte ref=K04 kp=INFO-204.C1:cdf titre="Zéro, ou presque"
Deux façons d'écrire la même chose. Ou pas.
:::

:::piege ref=K08 kp=INFO-204.C1:cdf confiance=oui titre="« 40 % de chances »"
Le sommet de la cloche est à 0,40.
--- apres ---
Quelle est alors la probabilité d'obtenir exactement zéro ? **Nulle.** Avec une loi continue, on demande toujours une probabilité entre deux seuils.
:::

:::recap refs=P1,K03/1 kp=INFO-204.C1:cdf titre="D'un seuil à une part"
:::

## D'une part à un seuil {#S3}

:::exemple ref=K09/3 kp=INFO-204.C1:ppf pourquoi_apres=1 titre="Un mauvais jour sur vingt"
5 000 €, un écart type de 3 % par jour.
--- etape but="Un écart type" ---
3 % de 5 000 €, soit 150 €.
--- etape but="Le seuil" ---
$1{,}645 \times 150 = 246{,}75$ €. Cette perte porte un nom dans les banques : la valeur en risque à 95 %.
:::

:::classer ref=K10 kp=INFO-204.C1:ppf figure=cloche titre="Quelle méthode ?"
Regarde ce que l'on te donne, pas ce que l'on te demande.
:::

:::carte ref=K12 kp=INFO-204.C1:ppf lire=prop-aller-retour titre="Aller, retour"
Deux appels, l'un dans l'autre.
:::

:::manipuler modele=fonction famille=affine ref=K13 kp=INFO-204.C1:ppf titre="Le risque que tu acceptes" m=1.6 p=0 x=1 x_min=0 x_max=4 x_pas=0.25 y_min=0 y_max=7 nom_x="écart type, %" nom_y="perte, %" niveau=4 sans=formule,racines masquer=antecedent
Augmente l'écart type. Quand le mauvais jour atteint-il 4 % ?
--- apres ---
**Un risque accepté fixe la taille du placement.** Avec un actif deux fois plus agité, on en achète deux fois moins.
:::

:::carte ref=K11 kp=INFO-204.C1:ppf titre="La perte, en code"
Une somme, un écart type, une part.
:::

:::piege ref=K14 kp=INFO-204.C1:ppf confiance=oui titre="« nan »"
Aucune erreur, aucun message. Trois lettres.
--- apres ---
Que devient une somme qui contient `nan` ? **Elle vaut `nan` à son tour.** Le premier endroit où il apparaît est le bon endroit où chercher.
:::

:::recap refs=P2,K09/1 kp=INFO-204.C1:ppf titre="D'une part à un seuil"
:::

## Centre et échelle {#S4}

:::exemple ref=K15/3 kp=INFO-204.C1:echelle pourquoi_apres=1 titre="Combien d'écarts types ?"
`norm.cdf(130, loc=100, scale=15)`.
--- etape but="La distance" ---
$130 - 100 = 30$.
--- etape but="En écarts types" ---
$30 / 15 = 2$. SciPy fait ce calcul pour toi, avec toutes ses lois : il suffit de connaître celle qui est réduite.
:::

:::carte ref=K16 kp=INFO-204.C1:echelle titre="Une variance arrive"
Le manuel écrit un carré. Python, non.
:::

:::classer ref=K17 kp=INFO-204.C1:echelle titre="Quelle loi ?"
Compter, attendre, ou varier.
:::

:::carte ref=K18 kp=INFO-204.C1:echelle titre="Le prochain ordre"
Le téléphone du courtier sonne deux fois par minute.
:::

:::carte ref=K19 kp=INFO-204.C1:echelle titre="Une loi plus étalée"
La même cloche, avec des bords plus lourds.
:::

:::carte ref=K20 kp=INFO-204.C1:echelle titre="Une loi qui a un nom"
Deux questions, une seule loi.
:::

:::piege ref=K21 kp=INFO-204.C1:echelle confiance=oui titre="« norm(0, 0.0004) »"
Le programme tourne, et le résultat rassure tout le monde.
--- apres ---
Comment l'attraper ? **Demande `loi.std()` et compare à un rendement ordinaire.** Un écart type de 0,04 % par jour, pour une action, ne ressemble à rien.
:::

:::recap refs=P3,K15/1 kp=INFO-204.C1:echelle titre="Centre et échelle"
:::

## Ajuster, puis douter {#S5}

:::exemple ref=K22/3 kp=INFO-204.C1:ajuster pourquoi_apres=1 titre="Ce que la loi promet"
5 000 jours, soit vingt ans de bourse.
--- etape but="La part" ---
0,0027 par jour, des deux côtés réunis.
--- etape but="Le compte" ---
$5\,000 \times 0{,}0027 = 13{,}5$ jours. Une promesse chiffrée peut être vérifiée. C'est tout l'intérêt d'un modèle.
:::

:::carte ref=K23 kp=INFO-204.C1:ajuster titre="Deux nombres en retour"
Dix ans de rendements entrent. Deux nombres sortent.
:::

:::estompe ref=K24 kp=INFO-204.C1:ajuster montrer=0 titre="Promis, compté"
**L'idée** : on met la promesse et le compte côte à côte.
--- etape but="La promesse" ---
Les jours, fois la part.
--- etape but="Le rapport" ---
Le compte, divisé par la promesse.
--- etape but="La conclusion" ---
Est-ce la largeur de la cloche, ou ses bords ?
:::

:::carte ref=K25 kp=INFO-204.C1:ajuster titre="Compter les jours loin"
Le vrai contrôle tient en dix lignes.
:::

:::piege ref=K26 kp=INFO-204.C1:ajuster confiance=oui titre="« Il a répondu »"
Deux nombres propres, avec six chiffres après la virgule.
--- apres ---
Alors, à quoi sert `fit` ? **À poser une question précise** : « si c'était normal, avec cette moyenne et cet écart type, que verrais-je ? » La réponse est dans les données.
:::

:::recap refs=P4,K22/1 kp=INFO-204.C1:ajuster titre="Ajuster, puis douter"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=INFO-204.C1:ppf titre="« Quelle différence ? »"
La première question, pour voir si tu as vraiment programmé.
--- apres ---
Donne un exemple avec : « `cdf(-2)` donne 2,3 %, et `ppf(0.023)` redonne −2 ». **Un aller-retour prouve que tu as compris.**
:::

:::predire ref=K28 kp=INFO-204.C1:ajuster titre="« Pourquoi Student ? »"
La loi normale est dans tous les manuels. Pas dans tous les marchés.
--- apres ---
Ajoute la limite : une loi de Student voit mieux les extrêmes, mais **elle ne dit pas quand ils arrivent**. Les mauvais jours viennent souvent en groupe.
:::

:::carte ref=K29 kp=INFO-204.C1:ppf titre="« Un jour sur cent »"
De tête, et à voix haute.
:::

:::carte ref=K30 kp=INFO-204.C1:ajuster titre="« Deux fois cette année »"
Le ton est poli. La question, moins.
:::

:::recap refs=K06/2,K15/2 kp=INFO-204.C1:cdf titre="Avant de partir"
:::
