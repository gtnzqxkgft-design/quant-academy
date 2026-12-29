## Deux actions qui ne se parlaient pas {#S1}

:::mission ref=K01 kp=INFO-106.C4:limites retour=S5 titre="Deux actions qui ne se parlaient pas"
Elles devaient se protéger l'une l'autre.
--- apres ---
Une corrélation change avec le temps. Elle monte souvent **pendant les crises**, au pire moment.
:::

:::predire ref=K02 kp=INFO-106.C4:calcul titre="Un seul jour"
Le signe compte plus que le nombre.
--- apres ---
**Covariance** : la moyenne de ces produits. Positive si les deux bougent ensemble.
:::

## Mesurer un lien {#S2}

:::estompe ref=K03 kp=INFO-106.C4:calcul montrer=0 titre="Cinq jours à la main"
**L'idée** : le lien, sans l'effet de la taille des mouvements.
--- etape but="Les produits" ---
Un par jour.
--- etape but="La covariance" ---
Quatre, et non cinq.
--- etape but="La corrélation" ---
Divise par les deux écarts types.
:::

:::classer ref=K07 kp=INFO-106.C4:calcul figure=nuages titre="Trois nuages"
Cherche la droite que suivent les points.
:::

:::piege ref=K04 kp=INFO-106.C4:calcul confiance=oui titre="Pourcents ou décimales ?"
Regarde aussi le bas de la fraction.
--- apres ---
Une corrélation a-t-elle une unité ? Non : c'est pour cela qu'on peut les comparer.
:::

:::carte ref=K06 kp=INFO-106.C4:calcul titre="La corrélation en Python"
Trois sommes dans une seule boucle.
:::

:::recap refs=P1,K05/1 kp=INFO-106.C4:calcul titre="De la covariance à la corrélation"
:::

## Toutes les paires d'un coup {#S3}

:::predire ref=K09 kp=INFO-106.C4:matrice titre="Trois actions"
Une paire n'a pas de sens de lecture.
--- apres ---
**Matrice de corrélation** : une ligne et une colonne par action, des 1 sur la diagonale.
:::

:::estompe ref=K10 kp=INFO-106.C4:matrice montrer=0 titre="Quatre cases, un portefeuille"
**L'idée** : le risque d'un mélange se lit dans la matrice.
--- etape but="La diagonale" ---
Elle porte des carrés.
--- etape but="Hors diagonale" ---
Divise par les deux écarts types.
--- etape but="Le mélange" ---
Moitié-moitié : chaque case compte pour un quart.
:::

:::manipuler ref=K11 kp=INFO-106.C4:matrice modele=fonction famille=trinome a=24 b=-12 c=4 x=0 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=16 nom_x="part de B" nom_y="variance" sans=racines,delta,sommet,formule titre="Un peu d'agitation"
Ajoute de l'action agitée, petit à petit.
:::

:::carte ref=K12 kp=INFO-106.C4:matrice titre="La bonne case"
NumPy compare aussi chaque série à elle-même.
:::

:::piege ref=K14 kp=INFO-106.C4:matrice confiance=oui titre="Dans l'autre sens"
Or et pétrole, pétrole et or.
--- apres ---
Faut-il lire toute la matrice ? Non : la moitié suffit, l'autre la répète.
:::

:::recap refs=P2,K13/1 kp=INFO-106.C4:matrice titre="Compter les paires"
:::

## Une fenêtre qui avance {#S4}

:::predire ref=K15 kp=INFO-106.C4:glissant titre="Dix ans en un nombre"
Un résumé peut cacher une année.
--- apres ---
**Corrélation glissante** : on ne garde que les derniers jours, et on recommence chaque soir.
:::

:::estompe ref=K16 kp=INFO-106.C4:glissant montrer=0 figure=fenetre titre="Soixante jours, chaque soir"
**L'idée** : un jour entre, un jour sort.
--- etape but="Compter les fenêtres" ---
La première finit au jour 60.
--- etape but="Deux voisines" ---
Presque les mêmes jours.
--- etape but="La trace d'un krach" ---
Il entre, puis il finit par sortir.
:::

:::carte ref=K17 kp=INFO-106.C4:glissant titre="Faire avancer la fenêtre"
Où finit la première ? Où finit la dernière ?
:::

:::exemple ref=K19/2 kp=INFO-106.C4:glissant pourquoi_apres=1 titre="Le hasard sur seize jours"
Deux actions sans lien, observées seize jours.
--- etape but="La racine" ---
$\sqrt{16} = 4$.
--- etape but="L'écart typique" ---
$1 \div 4 = 0{,}25$ : voir 0,25 ne prouve rien.
:::

:::piege ref=K18 kp=INFO-106.C4:glissant confiance=oui titre="De 0,1 à 0,5"
Vingt jours, c'est peu.
--- apres ---
Un saut est-il un signal ? Compare-le d'abord à ce que le hasard fait tout seul.
:::

:::recap refs=P3,K19/1 kp=INFO-106.C4:glissant titre="Fenêtres et hasard"
:::

## Ce que le nombre ne dit pas {#S5}

:::predire ref=K20 kp=INFO-106.C4:limites titre="Un lien exact"
B se calcule à partir de A. Et pourtant.
--- apres ---
La corrélation ne voit que les liens **en ligne droite**.
:::

:::estompe ref=K21 kp=INFO-106.C4:limites montrer=0 titre="Un jour qui change tout"
**L'idée** : le même calcul, avec et sans un jour extrême.
--- etape but="Quatre jours calmes" ---
Deux produits positifs, deux négatifs.
--- etape but="Une nouvelle moyenne" ---
Le krach la déplace.
--- etape but="Cinq jours" ---
La racine de 24 × 24.
:::

:::piege ref=K22 kp=INFO-106.C4:limites confiance=oui titre="0,96, vraiment ?"
Que font les deux courbes depuis vingt ans ?
--- apres ---
Faut-il corréler des cours ? Presque jamais : deux tendances suffisent à tromper.
:::

:::classer ref=K23 kp=INFO-106.C4:limites titre="Glaces, pétrole, paires"
Cherche l'explication la plus simple.
:::

:::recap refs=P4,K24/1 kp=INFO-106.C4:limites titre="Des liens qui n'existent pas"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=INFO-106.C4:glissant lire=def-glissante titre="Du cours à la courbe"
Quelle vérification vient avant tout calcul ?
:::

:::piege ref=K26 kp=INFO-106.C4:limites confiance=oui titre="Le jour où tout baisse"
Pense à la mission.
--- apres ---
La diversification marche-t-elle le jour du krach ? Moins bien, et c'est ce jour-là qui compte.
:::

:::carte ref=K27 kp=INFO-106.C4:limites titre="Tokyo dort quand New York chute"
Regarde les horaires.
:::

:::carte ref=K28 kp=INFO-106.C4:matrice titre="Deux fonds, un seul pari"
Que fait le second quand le premier tombe ?
:::

:::carte ref=K29 kp=INFO-106.C4:calcul titre="La moitié ou le quart ?"
Un carré se cache dans la question.
:::

:::recap refs=K30/1,K30/2 kp=INFO-106.C4:calcul titre="Le chemin inverse"
:::
