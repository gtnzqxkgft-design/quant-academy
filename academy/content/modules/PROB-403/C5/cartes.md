## Comparer sans bruit {#S1}

:::mission ref=K01 kp=PROB-403.C5:memes retour=S6 titre="Deux gâteaux presque pareils"
Qu'est-ce qui pourrait fausser la comparaison ?
--- apres ---
Pour mesurer un petit écart, on garde tout le reste identique. En simulation : les **mêmes tirages** des deux côtés.
:::

:::predire ref=K02 kp=PROB-403.C5:regulier figure=jardins titre="40 graines"
Regarde les paquets, et les trous.
--- apres ---
Des points mieux répartis donnent une meilleure moyenne. Cela s'appelle le **quasi-Monte Carlo**.
:::

## Des points bien répartis {#S2}

:::predire ref=K03 kp=PROB-403.C5:regulier titre="Le trou suivant"
Chaque point coupe un intervalle en deux.
--- apres ---
On parle de suite à **faible discrépance** : à tout moment, elle remplit presque également tous les intervalles.
:::

:::estompe ref=K04 kp=PROB-403.C5:regulier montrer=0 titre="Retourner les chiffres"
**L'idée** : un numéro, lu à l'envers.
--- etape but="La base 2" ---
Des 4, des 2 et des 1.
--- etape but="Le miroir" ---
Additionne ce que vaut chaque chiffre.
--- etape but="Un autre" ---
Même recette.
:::

:::carte ref=K07 kp=PROB-403.C5:regulier lire=def-vdc titre="La suite, en Python"
Le dernier chiffre est lu en premier.
:::

:::piege ref=K06 kp=PROB-403.C5:regulier confiance=oui titre="Remplir un carré"
Place les trois premiers points dans ta tête.
--- apres ---
Une suite bien répartie suffit-elle ? Pas pour deux directions : il en faut une par direction.
:::

:::carte ref=K14 kp=PROB-403.C5:regulier titre="Un chemin trop sage"
Écris le début : point 1, point 2, point 3.
:::

:::recap refs=P1,K05/1 kp=PROB-403.C5:regulier titre="Deux numéros"
:::

## Combien y gagne-t-on ? {#S3}

:::predire ref=K08 kp=PROB-403.C5:gain titre="Doubler les points"
Compare les deux premières erreurs.
--- apres ---
Au hasard, il faudrait 4 fois plus de points pour diviser l'erreur par 2.
:::

:::estompe ref=K09 kp=PROB-403.C5:gain montrer=0 titre="Hasard contre régularité"
**L'idée** : deux vitesses.
--- etape but="Au hasard" ---
Une racine.
--- etape but="Points réguliers" ---
Sans racine.
--- etape but="Le gain" ---
Compare les deux erreurs.
:::

:::classer ref=K10 kp=PROB-403.C5:gain titre="Où cela aide-t-il ?"
Compte les dimensions, et cherche les sauts.
:::

:::piege ref=K12 kp=PROB-403.C5:gain confiance=oui titre="La fourchette habituelle"
D'où vient cette formule ?
--- apres ---
Peut-on alors mesurer l'erreur ? Oui, en remettant un peu de hasard : on décale toute la suite, plusieurs fois.
:::

:::exemple ref=K11/1 kp=PROB-403.C5:gain pourquoi_apres=1 titre="Décaler toute la suite"
Trois points : 0,5 ; 0,25 ; 0,75. Décalage tiré au hasard : 0,6.
--- etape but="On ajoute 0,6" ---
1,1 ; 0,85 ; 1,35.
--- etape but="On revient sous 1" ---
0,1 ; 0,85 ; 0,35.
--- etape but="Le constat" ---
Les écarts entre points sont restés les mêmes.
:::

:::recap refs=P2,K13/1 kp=PROB-403.C5:gain titre="Erreur et décalages"
:::

## Mesurer une pente {#S4}

:::predire ref=K15 kp=PROB-403.C5:bosse titre="Deux prix, une pente"
De 99 à 101 €.
--- apres ---
Quand il n'y a pas de formule, on bouge un peu le cours, et on recalcule le prix.
:::

:::manipuler ref=K16 kp=PROB-403.C5:bosse modele=secante lettre=x f="x^2/20" a=10 h=8 h_crans=1,2,4,8 x_min=0 x_max=20 y_min=0 y_max=20 sans=derivee,formule nom_x="cours en €" nom_y="valeur en €" titre="Rapprocher les deux points"
Change l'écart, cran par cran.
:::

:::estompe ref=K17 kp=PROB-403.C5:bosse montrer=0 titre="Un côté, ou deux ?"
**L'idée** : comparer à une pente connue.
--- etape but="Un seul côté" ---
Prends les carrés.
--- etape but="Des deux côtés" ---
De 2 à 4, combien d'écart ?
--- etape but="L'erreur" ---
La vraie pente vaut 6.
:::

:::carte ref=K28/1 kp=PROB-403.C5:bosse titre="Le prix d'un tableau de risques"
Chaque mesure demande de nouveaux prix.
:::

:::piege ref=K19 kp=PROB-403.C5:bosse confiance=oui titre="Un pas minuscule"
Deux prix bruités, puis une division.
--- apres ---
Le plus petit pas est-il le meilleur ? Non, si les deux prix ont chacun leur hasard.
:::

:::recap refs=P3,K18/1 kp=PROB-403.C5:bosse titre="Deux deltas"
:::

## Les mêmes tirages {#S5}

:::predire ref=K21 kp=PROB-403.C5:memes figure=pentes titre="Deux façons de simuler"
Suis chaque courbe du doigt.
--- apres ---
C'est la dégustation du début : les mêmes juges pour les deux gâteaux.
:::

:::estompe ref=K20 kp=PROB-403.C5:memes montrer=0 titre="Le bruit d'un delta"
**L'idée** : des erreurs indépendantes, puis une division.
--- etape but="La différence" ---
Une racine de carrés.
--- etape but="Le delta" ---
Deux fois le pas.
--- etape but="Un pas plus fin" ---
Que devient la division ?
:::

:::carte ref=K25 kp=PROB-403.C5:memes lire=met-delta titre="La méthode"
Quatre gestes, dans l'ordre.
:::

:::carte ref=K24 kp=PROB-403.C5:memes titre="Un delta en Python"
Une liste, deux prix.
:::

:::piege ref=K26 kp=PROB-403.C5:memes confiance=oui titre="Tout ou rien"
Quelles trajectoires font bouger le prix ?
--- apres ---
Les mêmes tirages suffisent-ils toujours ? Non : un gain qui saute redonne un problème d'événement rare.
:::

:::recap refs=P4,K22/1 kp=PROB-403.C5:memes titre="Deux erreurs"
:::

## Comme un quant {#S6}

:::carte ref=K23/1 kp=PROB-403.C5:memes titre="Ce que la corrélation efface"
Deux gains qui bougent ensemble.
:::

:::carte ref=K29/1 kp=PROB-403.C5:bosse titre="La courbure"
Trois prix, au lieu de deux.
:::

:::carte ref=K27/1 kp=PROB-403.C5:bosse titre="Un delta sans second prix"
On dérive le gain de chaque trajectoire.
:::

:::carte ref=K30 kp=PROB-403.C5:gain titre="252 dates"
Qu'est-ce qui décide surtout du résultat ?
:::

:::recap refs=K18/2,K18/3 kp=PROB-403.C5:bosse titre="Deux derniers deltas"
:::
