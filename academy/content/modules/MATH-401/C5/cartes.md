## Quelle erreur préfères-tu ? {#S1}

:::mission ref=K01 kp=MATH-401.C5:normes retour=S2 titre="Deux météorologues"
Ana se trompe un peu, tous les jours. Ben se trompe rarement, mais alors il se trompe beaucoup. Tu dois en garder un.
--- apres ---
**Une fonction a plusieurs longueurs, et chacune répond à une autre question.** Le total, la taille typique, le pire cas. Avec ces longueurs, les fonctions deviennent des points : on peut dire qu'elles sont proches, qu'elles se rapprochent, qu'elles forment un angle.
:::

:::predire ref=K02 kp=MATH-401.C5:holder titre="Jamais plus que un"
Des milliers de tableaux de données, des milliers de corrélations. Aucune ne dépasse 1. Pas une seule.
--- apres ---
**Un théorème sur les fonctions décide de ce que peuvent montrer les données.** Cauchy-Schwarz limite la moyenne d'un produit. On l'utilise en probabilité, en physique, en apprentissage. C'est l'inégalité la plus rentable des mathématiques.
:::

## Trois façons de mesurer {#S2}

:::estompe ref=K03 kp=MATH-401.C5:normes montrer=0 titre="Sept et un"
**L'idée** : la même fonction, trois règles graduées.
--- etape but="Le total" ---
Chaque valeur, fois sa longueur.
--- etape but="La taille typique" ---
Carrés, longueurs, puis la racine.
--- etape but="Le pire" ---
Aucune longueur, cette fois.
:::

:::piege ref=K04 kp=MATH-401.C5:normes confiance=oui titre="Le facteur quatre"
Il double la fonction, il recalcule, il fronce les sourcils. Une longueur devrait doubler, pas quadrupler.
--- apres ---
**La racine finale remet tout à l'échelle.** Elle rend l'unité de départ, et la règle « deux fois plus grand, deux fois plus long ». Sans elle, on compare des mètres et des mètres carrés.
:::

:::exemple ref=K05/3 kp=MATH-401.C5:normes pourquoi_apres=1 titre="Quatre sur un centième"
La fonction vaut 4 sur une longueur de 0,01, et 0 ailleurs.
--- etape but="Carré et longueur" ---
$16 \times 0{,}01 = 0{,}16$.
--- etape but="Racine" ---
$\sqrt{0{,}16} = 0{,}4$. La norme 1, elle, vaut 0,04 : dix fois moins. L'écart entre les deux normes révèle un pic. Quand un écart type est bien plus grand que l'écart moyen, cherche des valeurs extrêmes.
:::

:::carte ref=K06 kp=MATH-401.C5:normes titre="Concentrer les erreurs"
Le même total d'erreurs, mais tout le même jour. Une seule des trois règles ne voit rien.
:::

:::predire ref=K07 kp=MATH-401.C5:normes titre="Petite, vraiment ?"
Une aiguille de plus en plus haute. Elle devient fine, très fine, encore plus fine que d'habitude.
--- apres ---
**« Tend vers zéro » n'a de sens qu'avec une norme.** Avant de dire qu'une erreur devient petite, dis comment tu la mesures. Deux chercheurs peuvent être en désaccord, et avoir raison tous les deux.
:::

:::carte ref=K08 kp=MATH-401.C5:normes lire=def-normes titre="Un million, sur un point"
La règle dit « la plus grande valeur ». La plus grande valeur est là, sous tes yeux. Méfie-toi.
:::

:::recap refs=P1,K05/1 kp=MATH-401.C5:normes titre="Carré, longueur, racine"
:::

## Un produit sous contrôle {#S3}

:::carte ref=K09 kp=MATH-401.C5:holder lire=prop-cs titre="Comme deux flèches"
Deux flèches dans le plan, leur produit scalaire, leurs longueurs. Remplace les flèches par des fonctions.
:::

:::estompe ref=K10 kp=MATH-401.C5:holder montrer=0 titre="Vingt-quatre sur vingt-cinq"
**L'idée** : voir l'inégalité sur le plus petit exemple possible.
--- etape but="Le produit" ---
Point par point, puis on additionne.
--- etape but="Une longueur" ---
Un triangle rectangle que tu connais.
--- etape but="La limite" ---
Les deux fonctions ont la même longueur.
:::

:::piege ref=K11 kp=MATH-401.C5:holder confiance=oui titre="Trois et trois"
Il aime la symétrie. Deux exposants égaux, cela lui semble juste.
--- apres ---
**Hölder fait un échange : plus d'un côté, moins de l'autre.** Aux extrêmes, on demande que $f$ soit bornée, et $g$ seulement intégrable. Au milieu, 2 et 2, c'est Cauchy-Schwarz.
:::

:::exemple ref=K12/3 kp=MATH-401.C5:holder pourquoi_apres=1 titre="Le conjugué de trois"
$p = 3$.
--- etape but="Isoler" ---
$\frac{1}{q} = 1 - \frac{1}{3} = \frac{2}{3}$.
--- etape but="Retourner" ---
$q = \frac{3}{2} = 1{,}5$. Recommence avec 1,5 : tu retombes sur 3. Les exposants vont par paires. Et 2 est son propre conjugué, ce qui rend l'espace $L^2$ si particulier.
:::

:::carte ref=K13 kp=MATH-401.C5:holder titre="Écart type, écart moyen"
Tu connais l'un, on te demande l'autre. Aucune loi n'est donnée. Il y a pourtant une réponse.
:::

:::predire ref=K14 kp=MATH-401.C5:holder titre="Toucher la limite"
24 sur 25. Presque. Que faudrait-il pour atteindre 25 ?
--- apres ---
**Le cas d'égalité dit ce que l'inégalité mesure.** Ici, elle mesure à quel point deux fonctions vont dans la même direction. Pour toute inégalité que tu apprends, demande quand elle est serrée.
:::

:::recap refs=P2,K12/1 kp=MATH-401.C5:holder titre="Les exposants par paires"
:::

## Qui entre dans l'espace ? {#S4}

:::predire ref=K15 kp=MATH-401.C5:quasi titre="Deux fonctions à distance zéro"
Elles sont différentes, et tu peux le prouver. La règle graduée, elle, affiche zéro.
--- apres ---
**On ne change pas la règle, on change ce que l'on appelle un point.** Un point est désormais un paquet de fonctions que l'intégrale ne distingue pas. C'est une décision, et elle rend tout le reste cohérent.
:::

:::estompe ref=K16 kp=MATH-401.C5:quasi montrer=0 titre="Un pic, trois examens"
**L'idée** : élever à la puissance multiplie l'exposant.
--- etape but="Au carré" ---
$2 \times 0{,}25$.
--- etape but="Au cube" ---
$3 \times 0{,}25$.
--- etape but="La limite" ---
Quand l'exposant atteint-il 1 ?
:::

:::exemple ref=K17/3 kp=MATH-401.C5:quasi pourquoi_apres=1 titre="Un pic presque trop haut"
$x^{-0{,}75}$ entre 0 et 1.
--- etape but="Le nouvel exposant" ---
$1 - 0{,}75 = 0{,}25$.
--- etape but="L'intégrale" ---
$\frac{1}{0{,}25} = 4$. Avec un exposant de 0,99, on aurait 100. Avec 1, l'infini. Il y a une frontière, et l'on voit l'aire exploser quand on s'en approche.
:::

:::manipuler ref=K18 kp=MATH-401.C5:quasi modele=fonction famille=affine m=0.25 p=0 x=1 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=2 niveau=1 nom_x="puissance p" nom_y="exposant" sans=formule masquer=antecedent titre="Jusqu'à la frontière"
Monte la puissance, un cran à la fois. Arrête-toi quand l'exposant devient interdit.
:::

:::carte ref=K19 kp=MATH-401.C5:quasi lire=prop-minkowski titre="Le côté d'un triangle"
Pour aller d'un point à un autre, un détour n'est jamais plus court. Prouve-le pour des fonctions.
:::

:::piege ref=K20 kp=MATH-401.C5:quasi confiance=oui titre="Vrai ici, faux là-bas"
Il a démontré son inclusion sur un segment. Il l'étend à toute la droite, sans relire sa preuve.
--- apres ---
**Relis l'hypothèse que tu as utilisée sans la voir.** Sa preuve appliquait Cauchy-Schwarz avec la constante 1. Sur une longueur infinie, la constante 1 n'est plus dans l'espace, et la preuve s'effondre.
:::

:::recap refs=P3,K17/1 kp=MATH-401.C5:quasi titre="Des pics sous examen"
:::

## Un espace sans trou {#S5}

:::predire ref=K21 kp=MATH-401.C5:complet titre="Un nombre pour trois"
1, 2 et 9. Le client ne veut pas de tableau. Il veut un chiffre, et il le veut maintenant.
--- apres ---
**Derrière tout résumé, il y a une norme.** Souvent, personne ne l'a choisie : elle est venue avec l'outil. Maintenant, tu peux la choisir.
:::

:::estompe ref=K22 kp=MATH-401.C5:complet montrer=0 titre="Trois meilleurs résumés"
**L'idée** : une erreur à réduire, un gagnant différent.
--- etape but="Les écarts" ---
Essaie 1, puis 2, puis 4.
--- etape but="Les carrés" ---
Le point d'équilibre.
--- etape but="Le pire" ---
Seuls les deux extrêmes comptent.
:::

:::carte ref=K23 kp=MATH-401.C5:complet lire=prop-riesz-fischer titre="La promesse de l'espace complet"
Une suite de fonctions se resserre, terme après terme. Vers quoi ?
:::

:::exemple ref=K24/3 kp=MATH-401.C5:complet pourquoi_apres=1 titre="Un écart de 0,4"
Une distance de 0,2 en norme 2. On surveille les écarts d'au moins 0,4.
--- etape but="Le rapport" ---
$0{,}2 \div 0{,}4 = 0{,}5$.
--- etape but="Le carré" ---
$0{,}5^2 = 0{,}25$. Au plus un quart du segment. Une petite norme ne dit pas où se trouve l'erreur, mais elle dit qu'une grosse erreur occupe peu de place.
:::

:::piege ref=K25 kp=MATH-401.C5:complet confiance=oui titre="La fenêtre du phare"
Un rayon de lumière balaie la côte. Il devient de plus en plus fin. Il repasse, encore et encore.
--- apres ---
**Converger en norme et converger en chaque point sont deux choses.** Aucune n'entraîne l'autre : la bosse converge en chaque point sans converger en norme, le phare fait l'inverse. Seul un couvercle relie les deux.
:::

:::carte ref=K26 kp=MATH-401.C5:complet titre="Toutes les normes en six lignes"
Une liste, un exposant. La même fonction Python calcule la norme 1, la norme 2, et toutes les autres.
:::

:::recap refs=P4,K24/1 kp=MATH-401.C5:complet titre="Une grosse erreur, peu de place"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-401.C5:normes titre="« Absolue ou quadratique ? »"
Une question posée à chaque entretien sur les données. La réponse courte est bonne, la réponse complète est meilleure.
--- apres ---
**Va jusqu'à la conséquence.** Dire « l'une punit plus » est juste. Ajouter « donc l'une apprend la moyenne, l'autre la médiane » montre que tu sais t'en servir.
:::

:::carte ref=K28 kp=MATH-401.C5:holder titre="« Prouvez-le »"
Tout le monde sait qu'elle est entre moins un et un. Presque personne ne sait pourquoi.
:::

:::piege ref=K29 kp=MATH-401.C5:quasi confiance=oui titre="« Est-ce bien une fonction ? »"
La question semble absurde. On vient de passer un chapitre à parler de fonctions.
--- apres ---
**Donne la conséquence pratique.** La valeur en un point n'a pas de sens, la moyenne sur un intervalle en a un. En physique, c'est aussi ce qu'un appareil mesure.
:::

:::carte ref=K30 kp=MATH-401.C5:complet titre="« Et si l'espace avait un trou ? »"
Tu construis une solution pas à pas. Le dernier pas te fait sortir de la carte.
:::

:::recap refs=K24/2 kp=MATH-401.C5:complet titre="Encore une distance"
:::
