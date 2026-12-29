## Un bon traitement à la poubelle {#S1}

:::mission ref=K01 kp=PROB-203.C2:puissance retour=S6 titre="Un bon traitement à la poubelle"
Un laboratoire renonce après huit patients.
--- apres ---
Un test peut se taire parce qu'il n'y a rien, ou parce qu'il est trop faible. La puissance mesure cette force.
:::

:::predire ref=K02 kp=PROB-203.C2:erreurs titre="Le détecteur et la tartine"
Une machine qui décide peut se tromper dans les deux sens.
--- apres ---
On parle d'**erreur de première espèce** pour la fausse alerte, et de **seconde espèce** pour l'effet raté.
:::

## Deux façons de se tromper {#S2}

:::classer ref=K03 kp=PROB-203.C2:erreurs titre="Alerte, silence, vérité"
Compare ce que dit le test à la vérité.
:::

:::carte ref=K04/1 kp=PROB-203.C2:erreurs lire=def-puissance titre="Le bruit des fausses alertes"
Même sans aucun effet, un test sonne parfois.
:::

:::carte ref=K05/1 kp=PROB-203.C2:erreurs titre="Ce que l'on ne voit pas"
Personne ne publie la liste des effets ratés.
:::

:::estompe ref=K06 kp=PROB-203.C2:erreurs montrer=0 titre="Mille idées, combien de vraies ?"
**L'idée** : compter des idées, pas des pourcentages.
--- etape but="Les bonnes" ---
80 % de 100 : 80 trouvées.
--- etape but="Les mauvaises" ---
5 % de 900 : 45 fausses alertes.
--- etape but="Le mélange" ---
$45 \div 125 = 36$ % des découvertes sont fausses.
:::

:::recap refs=P1,K05/2 kp=PROB-203.C2:erreurs titre="Compter les deux erreurs"
:::

## Calculer la puissance {#S3}

:::predire ref=K07 kp=PROB-203.C2:puissance figure=deux-cloches titre="Deux mondes possibles"
Le trait est le seuil. À sa droite, on annonce un effet.
--- apres ---
Quand l'effet grandit, la courbe de droite s'éloigne, et la puissance augmente.
:::

:::exemple ref=K09/1 kp=PROB-203.C2:puissance pourquoi_apres=1 titre="D'abord, compter l'effet"
Vrai effet : 10. Erreur-type : 4.
--- etape but="Diviser" ---
$10 \div 4 = 2{,}5$.
--- etape but="Lire" ---
En moyenne, la statistique vaudra 2,5.
:::

:::estompe ref=K08 kp=PROB-203.C2:puissance montrer=0 titre="Quatre chances sur cinq"
**L'idée** : la statistique tombe au hasard autour de sa moyenne. Quelle part dépasse le seuil ?
--- etape but="La moyenne" ---
$14 \div 5 = 2{,}8$.
--- etape but="La distance au seuil" ---
$1{,}96 - 2{,}8 = -0{,}84$.
--- etape but="La table" ---
La cloche dépasse $-0{,}84$ avec une probabilité de $0{,}80$.
:::

:::piege ref=K10 kp=PROB-203.C2:puissance confiance=oui titre="Juste au seuil"
Un effet qui atteint pile le seuil. Cela suffit ?
--- apres ---
Beaucoup d'études sont prévues ainsi, sans que leurs auteurs le sachent : autant jouer à pile ou face.
:::

:::carte ref=K11/1 kp=PROB-203.C2:puissance lire=prop-puissance titre="La part du silence"
Deux événements contraires, une seule lecture.
:::

:::carte ref=K28 kp=PROB-203.C2:puissance titre="La recette complète"
Cinq gestes, dans le bon ordre.
:::

:::carte ref=K29/1 kp=PROB-203.C2:puissance titre="Deux équipes d'accord ?"
Même un effet réel ne se laisse pas voir à chaque fois.
:::

:::recap refs=P2,K09/2,K29/2 kp=PROB-203.C2:puissance titre="La statistique attendue"
:::

## Combien de mesures ? {#S4}

:::estompe ref=K12 kp=PROB-203.C2:taille montrer=0 titre="À l'envers"
**L'idée** : partir de la puissance voulue, et remonter jusqu'au nombre de mesures.
--- etape but="L'erreur-type qu'il faut" ---
$6 \div 2{,}8 \approx 2{,}14$.
--- etape but="La racine de n" ---
$30 \div 2{,}14 \approx 14$.
--- etape but="Le nombre de mesures" ---
$14^2 = 196$.
:::

:::carte ref=K13/1 kp=PROB-203.C2:taille lire=prop-taille titre="La règle du 8"
Assez précise pour décider, assez courte pour s'en souvenir.
:::

:::piege ref=K14 kp=PROB-203.C2:taille confiance=oui titre="Deux fois plus petit"
Le bon sens répond trop vite.
--- apres ---
C'est pourquoi les petits effets coûtent si cher à prouver.
:::

:::manipuler modele=fonction famille=trinome a=8 b=0 c=0 x=1 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=850 nom_x="écart-type ÷ effet" nom_y="mesures" niveau=200 sans=racines,delta,sommet,formule masquer=antecedent ref=K15 kp=PROB-203.C2:taille titre="Le budget de l'étude"
Avance vers des effets de plus en plus petits.
--- apres ---
La courbe s'envole : au-delà d'un certain rapport, aucun budget ne suffit.
:::

:::carte ref=K16/1 kp=PROB-203.C2:taille titre="Et avec deux groupes ?"
Deux moyennes, deux hasards : la règle du 16.
:::

:::recap refs=P3,K13/2 kp=PROB-203.C2:taille titre="Prévoir une étude"
:::

## Ce qui aide, et ce que cela coûte {#S5}

:::classer ref=K17 kp=PROB-203.C2:leviers titre="Plus fort, ou plus faible ?"
Pense aux deux cloches : s'éloignent-elles ?
:::

:::piege ref=K18 kp=PROB-203.C2:leviers confiance=oui titre="Le test très prudent"
Un seuil sévère semble toujours préférable.
--- apres ---
À données égales, on échange une erreur contre l'autre. Il faut se demander laquelle coûte le plus cher.
:::

:::carte ref=K19/1 kp=PROB-203.C2:leviers titre="Le prix de la précision"
Combien de mesures pour réduire l'erreur-type ?
:::

:::carte ref=K20 kp=PROB-203.C2:leviers titre="Un budget fixe"
Il reste une bonne idée, vue au chapitre précédent.
:::

:::recap refs=P4,K19/2 kp=PROB-203.C2:leviers titre="Réduire l'erreur-type"
:::

## Que vaut un silence ? {#S6}

:::classer ref=K21 kp=PROB-203.C2:lecture titre="Deux silences très différents"
Le même résultat, deux puissances.
:::

:::predire ref=K22 kp=PROB-203.C2:lecture titre="La petite étude spectaculaire"
Peu de patients, un effet immense.
--- apres ---
On appelle cela la **malédiction du gagnant** : celui qui dépasse le seuil doit une partie de son succès à la chance.
:::

:::carte ref=K23/1 kp=PROB-203.C2:lecture lire=prop-visible titre="Le plus petit effet visible"
Une question à poser à toute étude.
:::

:::carte ref=K30 kp=PROB-203.C2:lecture titre="Cinq contre cinq"
Des études sérieuses, et des résultats contraires.
:::

:::carte ref=K25 kp=PROB-203.C2:lecture titre="Le bon moment"
La puissance sert à préparer une étude.
:::

:::recap refs=P5,K23/2 kp=PROB-203.C2:lecture titre="Ce qu'une étude peut voir"
:::

## Comme un quant {#S7}

:::carte ref=K26/1 kp=PROB-203.C2:taille titre="Combien d'années d'historique ?"
Une question classique, dans un fonds.
:::

:::carte ref=K27 kp=PROB-203.C2:taille titre="Un clic de plus sur cent"
Un grand site prépare un test.
:::

:::carte ref=K24/1 kp=PROB-203.C2:lecture titre="L'exagération, en chiffres"
Le seuil ne laisse passer que les grands écarts.
:::

:::carte ref=K16/2 kp=PROB-203.C2:taille titre="Deux groupes à prévoir"
Combien de personnes, en tout ?
:::

:::recap refs=K26/2,K24/2,K11/2 kp=PROB-203.C2:taille titre="Trois calculs de quant"
:::
