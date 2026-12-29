## Impossible en un an, et en deux ? {#S1}

:::mission ref=K01 kp=PROB-402.C1:etapes retour=S6 figure=notes titre="Le défaut par étapes"
Suis les flèches, une par année.
--- apres ---
Ce qui est impossible en un pas peut devenir possible en deux. Il suffit de compter les trajets.
:::

:::predire ref=K02 kp=PROB-402.C1:trajet titre="Ton pion a-t-il une mémoire ?"
Le dé est lancé depuis ta case actuelle.
--- apres ---
**Propriété de Markov** : le présent suffit pour prévoir la suite.
:::

## Un tableau de départs et d'arrivées {#S2}

:::predire ref=K03 kp=PROB-402.C1:ecrire titre="Demain, vu d'aujourd'hui"
Une ligne par état de départ.
--- apres ---
C'est une **matrice de transition** : ligne de départ, colonne d'arrivée.
:::

:::estompe ref=K04 kp=PROB-402.C1:ecrire montrer=0 titre="Compter pour estimer"
**L'idée** : une ligne, un total.
--- etape but="Rester calme" ---
Une part des journées calmes.
--- etape but="Quitter le calme" ---
Le reste de la ligne.
--- etape but="Se calmer" ---
Nouvelle ligne, nouveau total.
:::

:::classer ref=K05 kp=PROB-402.C1:ecrire titre="Valable, ou pas ?"
Regarde les signes, puis les lignes.
:::

:::carte ref=K06 kp=PROB-402.C1:ecrire lire=def-matrice titre="Lire une case"
Départ, puis arrivée.
:::

:::piege ref=K07 kp=PROB-402.C1:ecrire confiance=oui titre="Et les colonnes ?"
Vérifie avec le tableau du marché.
--- apres ---
Que raconte une colonne ? Ceux qui **arrivent** dans un état. Il peut en arriver beaucoup, ou presque personne.
:::

:::recap refs=P1,K08/1 kp=PROB-402.C1:ecrire titre="Deux nombres cachés"
:::

## Une étape de plus {#S3}

:::predire ref=K09 kp=PROB-402.C1:loi figure=etats titre="Cent marchés demain"
Suis les flèches qui arrivent dans « calme ».
--- apres ---
On additionne **tous ceux qui arrivent**, d'où qu'ils viennent.
:::

:::estompe ref=K10 kp=PROB-402.C1:loi montrer=0 titre="80 A et 20 B"
**L'idée** : chaque groupe avance, puis on rassemble.
--- etape but="Celles qui restent" ---
Une part des 80.
--- etape but="Celles qui montent" ---
Une part des 20.
--- etape but="Le nouveau total" ---
Deux groupes au même endroit.
:::

:::carte ref=K11 kp=PROB-402.C1:loi lire=prop-loi titre="La loi de demain"
Une ligne multipliée par un tableau.
:::

:::manipuler ref=K12 kp=PROB-402.C1:loi modele=fonction famille=affine m=0.6 p=30 x=0 x_min=0 x_max=100 x_pas=10 niveau=60 y_min=0 y_max=100 nom_x="calmes ce jour" nom_y="calmes demain" unite_x=% unite_y=% sans=formule,racines masquer=antecedent titre="D'aujourd'hui à demain"
Avance de 10 en 10.
:::

:::piege ref=K13 kp=PROB-402.C1:loi confiance=oui titre="Ligne, ou colonne ?"
Qui arrive dans « calme » ?
--- apres ---
Que cherche-t-on : d'où l'on part, ou où l'on arrive ? L'arrivée, donc la colonne.
:::

:::recap refs=P2,K14/1 kp=PROB-402.C1:loi titre="Deux étapes à calculer"
:::

## Un trajet {#S4}

:::predire ref=K15 kp=PROB-402.C1:trajet titre="Deux jours calmes de suite"
Il faut réussir deux fois.
--- apres ---
Un trajet plus long est moins probable : on **multiplie** ses pas.
:::

:::estompe ref=K16 kp=PROB-402.C1:trajet montrer=0 titre="Calme, agité, agité"
**L'idée** : à chaque pas, change de ligne.
--- etape but="Premier pas" ---
Depuis calme.
--- etape but="Deuxième pas" ---
Encore depuis calme.
--- etape but="Troisième pas" ---
Cette fois, depuis agité.
:::

:::classer ref=K17 kp=PROB-402.C1:trajet titre="Multiplier, ou additionner ?"
Compte les trajets possibles.
:::

:::piege ref=K18 kp=PROB-402.C1:trajet confiance=oui titre="Dix jours calmes"
Où en est le marché ce soir ?
--- apres ---
Le tableau a-t-il une ligne « calme depuis dix jours » ? Non. Dans ce modèle, l'ancienneté ne compte pas.
:::

:::carte ref=K19/1 kp=PROB-402.C1:trajet titre="Aller et retour"
Trois pas, trois nombres.
:::

:::recap refs=P3,K19/2 kp=PROB-402.C1:trajet titre="Deux trajets"
:::

## Plusieurs étapes {#S5}

:::predire ref=K20 kp=PROB-402.C1:etapes titre="Combien de trajets ?"
Le départ et l'arrivée sont fixés.
--- apres ---
Tout se joue à l'**étape du milieu**.
:::

:::exemple ref=K25/1 kp=PROB-402.C1:etapes pourquoi_apres=1 titre="Y être encore dans deux pas"
On reste avec probabilité 0,5. Une fois parti, on revient avec probabilité 0,1.
--- etape but="Rester deux fois" ---
$0{,}5 \times 0{,}5 = 0{,}25$.
--- etape but="Partir, puis revenir" ---
$0{,}5 \times 0{,}1 = 0{,}05$.
--- etape but="Additionner" ---
$0{,}25 + 0{,}05 = 0{,}3$.
:::

:::estompe ref=K21 kp=PROB-402.C1:etapes montrer=0 figure=chemins titre="Calme après-demain"
**L'idée** : deux chemins mènent au même endroit.
--- etape but="Le chemin du haut" ---
Deux pas à multiplier.
--- etape but="Le chemin du bas" ---
Deux autres pas.
--- etape but="Rassembler" ---
Les deux chemins s'ajoutent.
:::

:::carte ref=K22 kp=PROB-402.C1:etapes lire=prop-ck titre="Le tableau à deux pas"
Quatre cases, deux chemins chacune.
:::

:::piege ref=K23 kp=PROB-402.C1:etapes confiance=oui titre="Deux jours, deux fois plus ?"
Relis la première ligne de $P^2$.
--- apres ---
Un marché agité demain le sera-t-il encore après-demain ? Pas toujours. Les probabilités ne s'ajoutent pas jour après jour.
:::

:::carte ref=K24 kp=PROB-402.C1:etapes titre="La recette"
Quatre gestes, toujours les mêmes.
:::

:::recap refs=P4,K25/2 kp=PROB-402.C1:etapes titre="Encore deux pas"
:::

## Comme un quant {#S6}

:::carte ref=K26/1 kp=PROB-402.C1:etapes figure=notes titre="Défaut en trois ans"
Deux années possibles pour le défaut.
:::

:::carte ref=K27/1 kp=PROB-402.C1:ecrire titre="Le nombre de cases à estimer"
Certaines se déduisent des autres.
:::

:::carte ref=K28 kp=PROB-402.C1:trajet titre="Quand le passé compte"
Le modèle est-il vraiment sans mémoire ?
:::

:::carte ref=K29 kp=PROB-402.C1:etapes titre="Quatre jours en un calcul"
Réutilise le tableau à deux pas.
:::

:::carte ref=K30 kp=PROB-402.C1:etapes titre="Très loin dans le futur"
Compare les deux lignes.
:::

:::recap refs=K26/2,K25/3 kp=PROB-402.C1:etapes titre="Deux derniers calculs"
:::
