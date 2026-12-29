## Une fois en 14 000 ans {#S1}

:::mission ref=K01 kp=INFO-106.C3:normale retour=S3 titre="Une fois en 14 000 ans"
Le modèle dit « impossible ». Les cours disent « encore ».
--- apres ---
Les rendements ont des **queues épaisses** : les jours extrêmes sont bien plus fréquents que ne le dit la cloche.
:::

:::predire ref=K02 kp=INFO-106.C3:normale titre="Loin de la moyenne"
Des deux côtés réunis.
--- apres ---
Loi normale : 32 % au-delà d'un écart type, 5 % au-delà de deux, 0,3 % au-delà de trois.
:::

## Compter en marchant {#S2}

:::estompe ref=K03 kp=INFO-106.C3:repartition montrer=0 titre="Cinq marches"
**L'idée** : on avance vers la droite, et on compte les jours dépassés.
--- etape but="À −1 %" ---
Ce jour-là compte aussi.
--- etape but="À 0,5 %" ---
Entre deux jours, rien ne bouge.
--- etape but="Très loin" ---
Tous les jours sont derrière.
:::

:::carte ref=K04 kp=INFO-106.C3:repartition figure=escalier titre="Lire à l'envers"
Pars de la hauteur, descends vers l'axe.
:::

:::carte ref=K06 kp=INFO-106.C3:repartition titre="Tracer l'escalier"
Au premier jour, on en a déjà compté un.
:::

:::piege ref=K07 kp=INFO-106.C3:repartition confiance=oui titre="Et si le marché baisse ?"
Que montre l'axe du bas ?
--- apres ---
Un cumul peut-il diminuer ? Jamais : on ajoute des jours, on n'en retire pas.
:::

:::recap refs=P1,K05/1 kp=INFO-106.C3:repartition titre="Deux hauteurs"
:::

## La cloche face aux faits {#S3}

:::predire ref=K13 kp=INFO-106.C3:normale titre="Quatre écarts types"
Convertis des jours en années.
--- apres ---
On compare ce que la cloche **prévoit** à ce que l'on **compte**.
:::

:::estompe ref=K09 kp=INFO-106.C3:normale montrer=0 titre="Prévoir, compter, comparer"
**L'idée** : un simple rapport.
--- etape but="Prévoir" ---
0,3 % de mille jours.
--- etape but="Comparer" ---
12 contre ce nombre.
--- etape but="Conclure" ---
Trop de jours loin du centre.
:::

:::piege ref=K12 kp=INFO-106.C3:normale confiance=oui figure=cloches titre="Plus calme et plus violente"
Compte les jours de chaque sorte.
--- apres ---
Le même écart type donne-t-il la même forme ? Non : il faut regarder les bords.
:::

:::exemple ref=K10/2 kp=INFO-106.C3:normale pourquoi_apres=1 titre="À quelle distance ?"
Moyenne 0,3 %, écart type 1,1 %, un jour à −3 %.
--- etape but="La distance" ---
$-3 - 0{,}3 = -3{,}3$.
--- etape but="En écarts types" ---
$-3{,}3 \div 1{,}1 = -3$.
:::

:::carte ref=K11 kp=INFO-106.C3:normale titre="Compter les jours fous"
Des deux côtés de la moyenne.
:::

:::recap refs=P2,K10/1 kp=INFO-106.C3:normale titre="Combien d'écarts types ?"
:::

## La forme en deux nombres {#S4}

:::predire ref=K14 kp=INFO-106.C3:forme titre="35 bons mois"
Où se place le dernier ?
--- apres ---
L'**asymétrie** porte le signe du côté extrême. L'**aplatissement** mesure l'épaisseur des bords.
:::

:::classer ref=K15 kp=INFO-106.C3:forme titre="Assureur, loterie, équilibre"
Cherche la valeur la plus lointaine.
:::

:::estompe ref=K16 kp=INFO-106.C3:forme montrer=0 titre="Des carrés, des cubes"
**L'idée** : le cube garde le signe.
--- etape but="Les carrés" ---
Ils donnent l'écart type.
--- etape but="Les cubes" ---
$(-4)^3 = -64$.
--- etape but="L'asymétrie" ---
Divise par $2^3$.
:::

:::carte ref=K17 kp=INFO-106.C3:forme titre="À la puissance 4"
Le signe disparaît, l'extrême explose.
:::

:::piege ref=K19 kp=INFO-106.C3:forme confiance=oui titre="Un mot qui trompe"
Quels jours comptent le plus ?
--- apres ---
Aplati ? Un grand nombre décrit surtout des bords épais.
:::

:::recap refs=P3,K18/1 kp=INFO-106.C3:forme titre="Asymétrie, puis aplatissement"
:::

## Quantile contre quantile {#S5}

:::predire ref=K20 kp=INFO-106.C3:qq titre="Le prévu et le réel"
Et si les deux sont d'accord ?
--- apres ---
**Diagramme quantile-quantile** : une droite si la forme est bonne. Aux bords, on voit les queues.
:::

:::manipuler ref=K22 kp=INFO-106.C3:qq modele=fonction famille=affine m=2 p=0.5 x=2 x_min=-3 x_max=3 x_pas=0.5 niveau=-3.5 y_min=-6 y_max=8 nom_x="écarts types" nom_y="rendement" unite_y=% sans=formule,racines masquer=antecedent titre="Sur la droite"
Descends vers les mauvais jours.
:::

:::estompe ref=K21 kp=INFO-106.C3:qq montrer=0 figure=qq titre="Les points quittent la droite"
**L'idée** : comparer aux deux bouts.
--- etape but="À gauche" ---
Observé moins prévu.
--- etape but="À droite" ---
La même différence.
--- etape but="Conclure" ---
Quel bout s'éloigne le plus ?
:::

:::carte ref=K24 kp=INFO-106.C3:qq titre="Le diagramme en Python"
Au milieu de chaque marche.
:::

:::recap refs=P4,K23/1 kp=INFO-106.C3:qq titre="Deux quantiles normaux"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=INFO-106.C3:qq lire=def-qq titre="Cinq gestes, un verdict"
Quelle étape vient avant de compter les places ?
:::

:::piege ref=K26 kp=INFO-106.C3:normale confiance=oui titre="Le pire jour sur mille"
Où se trompe-t-on le plus ?
--- apres ---
Un modèle juste au centre l'est-il au bord ? Pas forcément, et c'est le bord qui ruine.
:::

:::carte ref=K27 kp=INFO-106.C3:forme titre="Soixante mois sans perte"
Que vend cette stratégie, au juste ?
:::

:::carte ref=K28 kp=INFO-106.C3:forme titre="Un jour sur mille"
De 25 à 4.
:::

:::carte ref=K08 kp=INFO-106.C3:repartition titre="Deux dessins, une série"
Qu'ont-ils choisi chacun de leur côté ?
:::

:::carte ref=K29 kp=INFO-106.C3:normale titre="Du jour à l'année"
Beaucoup de hasards additionnés.
:::

:::recap refs=K30/1,K30/2 kp=INFO-106.C3:normale titre="Prévu contre compté"
:::
