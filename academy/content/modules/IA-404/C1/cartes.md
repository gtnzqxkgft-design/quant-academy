## Trente minutes à vélo {#S1}

:::mission ref=K01 kp=IA-404.C1:part retour=S3 titre="À qui envoyer l'abonnement ?"
Tu loues des vélos. Tu veux proposer un abonnement aux habitués, pas aux touristes. Tu ne connais que la durée des trajets.
--- apres ---
**Deux choses décident : la hauteur de chaque cloche au point mesuré, et le poids de chaque groupe.** À mi-chemin, les hauteurs sont égales, et le poids tranche. Ailleurs, on multiplie les deux.
:::

:::predire ref=K02 kp=IA-404.C1:tour titre="L'œuf ou la poule"
Aucun trajet ne porte d'étiquette. Tu vois un seul nuage de durées.
--- apres ---
**On devine, on corrige, on recommence.** Les centres donnent les parts, les parts donnent de meilleurs centres. Cette boucle s'appelle l'algorithme espérance-maximisation, ou EM.
:::

## Un nuage, deux cloches {#S2}

:::predire ref=K07 kp=IA-404.C1:melange titre="Combien de bosses ?"
Deux groupes, posés presque l'un sur l'autre.
--- apres ---
**Deux groupes ne font pas forcément deux bosses.** Regarder la courbe ne suffit donc pas. Il faut écrire le mélange, puis calculer.
:::

:::exemple ref=K03/3 kp=IA-404.C1:melange pourquoi_apres=1 titre="La hauteur du mélange"
A pèse 0,7 et vaut 0,2 en ce point. B vaut 0,1.
--- etape but="Le poids de B" ---
$1 - 0{,}7 = 0{,}3$.
--- etape but="Ce que chacun apporte" ---
A : $0{,}7 \times 0{,}2 = 0{,}14$. B : $0{,}3 \times 0{,}1 = 0{,}03$.
--- etape but="La somme" ---
$0{,}17$. C'est plus près de A, le groupe le plus lourd.
:::

:::carte ref=K04 kp=IA-404.C1:melange lire=def-melange titre="Le mélange, en code"
La première fonction trace une cloche. La seconde en réunit deux.
:::

:::carte ref=K05 kp=IA-404.C1:melange titre="Combien de boutons ?"
Imagine une machine qui dessine des mélanges. Chaque nombre libre est un bouton.
:::

:::estompe ref=K08 kp=IA-404.C1:melange montrer=0 titre="Quand le creux apparaît"
**L'idée** : comparer la hauteur au milieu et la hauteur au centre.
--- etape but="Au centre de A" ---
A est à son sommet, B à deux largeurs.
--- etape but="Au milieu" ---
Compare avec ce que tu viens de trouver.
--- etape but="Plus loin" ---
On écarte les centres, et on refait le rapport.
:::

:::piege ref=K06 kp=IA-404.C1:melange confiance=oui titre="« Le même nuage »"
Deux recettes, les mêmes ingrédients.
--- apres ---
Qu'ont-elles en commun ? **La moyenne, 5, et rien d'autre.** Mélanger des groupes, c'est choisir une origine pour chaque point. Ce n'est pas additionner des mesures.
:::

:::recap refs=P1,K03/1 kp=IA-404.C1:melange titre="Le mélange"
:::

## De quel groupe vient ce point ? {#S3}

:::predire ref=K09 kp=IA-404.C1:part titre="Que veut dire 0,8 ?"
Le trajet est terminé. Une seule personne pédalait.
--- apres ---
**La part est une probabilité, sachant la mesure.** Dans les livres, on l'appelle souvent la « responsabilité » du groupe. Pour un même point, les parts de tous les groupes font 1.
:::

:::exemple ref=K10/3 kp=IA-404.C1:part pourquoi_apres=1 titre="Le gros groupe peut perdre"
A pèse 0,8, mais ne vaut que 0,1 en ce point. B vaut 0,6.
--- etape but="Ce que chacun apporte" ---
A : $0{,}8 \times 0{,}1 = 0{,}08$. B : $0{,}2 \times 0{,}6 = 0{,}12$.
--- etape but="La part de A" ---
$0{,}08 / 0{,}20 = 0{,}4$. A est quatre fois plus lourde, et B reste plus probable ici.
:::

:::carte ref=K11 kp=IA-404.C1:part lire=def-part titre="La part, en code"
La ligne de b est écrite. Celle de a manque.
:::

:::manipuler modele=fonction famille=affine ref=K12 kp=IA-404.C1:part titre="Jusqu'où envoyer l'offre ?" m=-0.2 p=8 x=10 x_min=0 x_max=60 x_pas=1 y_min=-4 y_max=8 nom_x="durée (minutes)" nom_y="avance (doublements)" niveau=1 sans=formule,racines masquer=antecedent
Allonge le trajet. Où l'avance devient-elle trop faible ?
--- apres ---
**À largeur égale, l'avance est une droite.** Changer les poids la monte ou la descend, sans changer sa pente. La frontière se déplace alors vers le groupe le plus léger.
:::

:::estompe ref=K13 kp=IA-404.C1:part montrer=0 titre="Proche, mais improbable"
**L'idée** : mesurer les distances en largeurs.
--- etape but="Vu de A" ---
A est très étroite.
--- etape but="Vu de B" ---
B est dix fois plus large.
--- etape but="La décision" ---
Quelle cloche est encore vivante à cet endroit ?
:::

:::piege ref=K14 kp=IA-404.C1:part confiance=oui titre="« Un cas typique »"
Plus de 0,999. Le tableau de bord passe au vert.
--- apres ---
Que regarder en plus de la part ? **La hauteur du mélange en ce point.** Si elle est presque nulle, la mesure est étrangère aux deux groupes, ou elle est mal saisie.
:::

:::recap refs=P2,K10/1 kp=IA-404.C1:part titre="La part"
:::

## Un tour, puis un autre {#S4}

:::carte ref=K16 kp=IA-404.C1:tour titre="La boucle"
Un nuage, aucune étiquette, un carnet.
:::

:::exemple ref=K15/3 kp=IA-404.C1:tour pourquoi_apres=1 titre="Un centre avec des morceaux de points"
Points 4 et 12. Parts dans A : 0,3 et 0,9.
--- etape but="La taille du groupe" ---
$0{,}3 + 0{,}9 = 1{,}2$ point.
--- etape but="Le total pondéré" ---
$0{,}3 \times 4 + 0{,}9 \times 12 = 12$.
--- etape but="Le centre" ---
$12 / 1{,}2 = 10$. Le point 12 tire trois fois plus fort que le point 4.
:::

:::estompe ref=K17 kp=IA-404.C1:tour montrer=0 titre="Premier tour, à la main"
**L'idée** : des parts d'abord, la cloche ensuite.
--- etape but="Une part" ---
Le point 0 est à 1 de A et à 2 de B.
--- etape but="Le poids de A" ---
Combien de points A contient-elle, sur quatre ?
--- etape but="Le centre de A" ---
Une moyenne pondérée par les parts.
--- etape but="La variance de A" ---
Les mêmes parts, avec les carrés.
:::

:::estompe ref=K18 kp=IA-404.C1:tour montrer=0 titre="Deuxième tour, à la main"
**L'idée** : les mêmes gestes, avec les nouveaux centres et la nouvelle variance.
--- etape but="L'avance" ---
Deux carrés, une soustraction, une division.
--- etape but="La part" ---
Une exponentielle, puis une part.
--- etape but="Le centre de A" ---
Va-t-il bouger autant qu'au premier tour ?
--- etape but="La variance de A" ---
La cloche s'élargit-elle, ou se resserre-t-elle ?
:::

:::carte ref=K19 kp=IA-404.C1:tour titre="Tes deux tours, vérifiés"
Le programme refait les parts, le centre, puis la variance. Il te manque la dernière ligne.
:::

:::carte ref=K25 kp=IA-404.C1:tour titre="Le temps d'un café ?"
Quelqu'un attend ta réponse avant de lancer le calcul.
:::

:::piege ref=K20 kp=IA-404.C1:tour confiance=oui titre="« Cela revient au même »"
Des points entiers, c'est plus simple à compter.
--- apres ---
Quand les deux méthodes se rejoignent-elles ? **Quand aucun point n'hésite.** Si les groupes se recouvrent, compter en entier écarte trop les centres.
:::

:::recap refs=P3,K15/1 kp=IA-404.C1:tour titre="Un tour"
:::

## Quand le mélange trompe {#S5}

:::predire ref=K23 kp=IA-404.C1:pieges titre="Un départ bien rangé"
Pour ne favoriser personne, tu superposes les deux cloches.
--- apres ---
**Il faut une différence au départ.** Deux cloches identiques reçoivent les mêmes parts, donc font les mêmes calculs, tour après tour.
:::

:::exemple ref=K21/3 kp=IA-404.C1:pieges pourquoi_apres=1 titre="Une aiguille dans le nuage"
A pèse 0,3. Sa largeur tombe à 0,002.
--- etape but="La cloche seule" ---
$0{,}4 / 0{,}002 = 200$.
--- etape but="Avec son poids" ---
$0{,}3 \times 200 = 60$. Divise encore la largeur par 10 : tu obtiens 600. Rien n'arrête la montée.
:::

:::carte ref=K22 kp=IA-404.C1:pieges titre="Un score sans plafond"
Trois mesures seulement. La cloche A se referme sur la première.
:::

:::classer ref=K26 kp=IA-404.C1:pieges titre="Trois fins de calcul"
Le programme s'arrête. Tu lis les nombres.
:::

:::piege ref=K24 kp=IA-404.C1:pieges confiance=oui titre="« Deux familles de crabes »"
Weldon a mesuré les fronts, rapportés à la longueur du corps.
--- apres ---
Pearson était-il le premier ? **Les sources ne sont pas d'accord.** Un article le présente ainsi, un autre cite des usages plus anciens, dont Quetelet en 1852. Et il n'utilisait pas EM : il ajustait ses cinq nombres aux moments observés, des moyennes de puissances des mesures.
:::

:::recap refs=P4,K21/1 kp=IA-404.C1:pieges titre="Les pièges"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-404.C1:melange titre="« Pourquoi pas une seule cloche ? »"
Elle a dessiné une cloche au tableau, et attend.
--- apres ---
Donne aussi la limite : **« Le mélange dit combien de jours sont agités, pas lesquels viendront demain. »** Il ignore l'ordre des journées.
:::

:::predire ref=K28 kp=IA-404.C1:part titre="« Sûr à 97 % ? »"
Il entoure le chiffre en rouge.
--- apres ---
Pour raisonner, demande-toi ce qui est supposé. Puis dis-le : **« La part est exacte dans mon modèle. Je contrôle donc le modèle. »** Un contrôle simple : parmi les points à 0,97 dont on connaît l'origine, combien viennent de A ?
:::

:::carte ref=K29 kp=IA-404.C1:tour titre="« En une phrase ? »"
L'ascenseur arrive au troisième étage.
:::

:::carte ref=K30 kp=IA-404.C1:pieges titre="« Il y a donc 5 groupes »"
Le graphique du score monte de gauche à droite.
:::

:::recap refs=K10/2,K15/2 kp=IA-404.C1:part titre="Avant de partir"
:::
