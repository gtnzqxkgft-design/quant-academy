## « C'est loin ? » {#S1}

:::mission ref=K01 kp=IA-501.C6:octets retour=S2 titre="« C'est loin ? »"
Une valise, un train dans vingt minutes.
--- apres ---
**Moins de chiffres, et l'on décide aussi bien.** On peut écrire les poids d'un modèle avec quatre fois moins de place. Un modèle qui demandait un serveur tient alors sur une seule carte, et répond presque pareil.
:::

:::predire ref=K02 kp=IA-501.C6:geants titre="La maison et la fourmi"
La même règle pour les deux.
--- apres ---
**Un seul très grand nombre peut effacer tous les petits.** C'est le piège de ce chapitre. Tu vas le voir faire tomber un modèle de 91 % à 13 %, puis le désamorcer.
:::

## La place d'un nombre {#S2}

:::exemple ref=K03/3 kp=IA-501.C6:octets pourquoi_apres=1 titre="70 milliards de poids"
À 4 bits par poids.
--- etape but="Un poids" ---
$4 / 8 = 0{,}5$ octet.
--- etape but="Tous les poids" ---
$70 \times 0{,}5 = 35$ Go. À 16 bits, ce serait 140. Garde ce calcul : il te dira en dix secondes si un modèle tient sur une machine.
:::

:::carte ref=K04 kp=IA-501.C6:octets titre="30 dans 24"
La carte est neuve. Le modèle aussi.
:::

:::carte ref=K05 kp=IA-501.C6:octets titre="Quatre petits interrupteurs"
Chacun est ouvert, ou fermé.
:::

:::carte ref=K06 kp=IA-501.C6:octets titre="La taille, en code"
Une ligne à garder dans ta boîte à outils.
:::

:::carte ref=K07 kp=IA-501.C6:octets titre="De 16 à 4"
Le fichier descend sous tes yeux.
:::

:::piege ref=K08 kp=IA-501.C6:octets confiance=oui titre="« Seize valeurs »"
Dit ainsi, cela fait peur.
--- apres ---
Pourquoi « en partie » seulement ? **Les erreurs se compensent si elles vont dans tous les sens.** Si elles poussent toutes du même côté, la somme dérive. D'où l'intérêt d'arrondir au plus proche.
:::

:::recap refs=P1,K03/1 kp=IA-501.C6:octets titre="La place"
:::

## Arrondir sur une règle {#S3}

:::carte ref=K09 kp=IA-501.C6:arrondir figure=regle titre="Un poids sur une règle"
Le point est tombé entre deux traits.
:::

:::exemple ref=K10/3 kp=IA-501.C6:arrondir pourquoi_apres=1 titre="Écrire, puis relire"
Le pas vaut 0,5. Le poids vaut 1,8.
--- etape but="Écrire" ---
$1{,}8 / 0{,}5 = 3{,}6$. On range l'entier 4.
--- etape but="Relire" ---
$4 \times 0{,}5 = 2$. L'erreur est de 0,2. Elle ne peut jamais dépasser la moitié du pas : au-delà, une autre graduation serait plus proche.
:::

:::carte ref=K13 kp=IA-501.C6:arrondir lire=prop-arrondi titre="Au pire"
Cherche le poids le plus malchanceux.
:::

:::carte ref=K12 kp=IA-501.C6:arrondir titre="Les gestes, dans l'ordre"
Une table de seize millions de poids attend.
:::

:::estompe ref=K15 kp=IA-501.C6:arrondir montrer=0 titre="À la main, une fois"
**L'idée** : le pas, l'entier, la valeur relue.
--- etape but="Le pas" ---
Le plus grand poids tombe sur 7.
--- etape but="L'entier" ---
Au plus proche.
--- etape but="La relecture" ---
Entier fois pas.
:::

:::estompe ref=K11 kp=IA-501.C6:arrondir montrer=2 titre="Ranger, en code"
**L'idée** : combien de pas dans chaque poids ?
--- etape but="Le plus grand entier" ---
La moitié des valeurs pour les négatifs, la moitié pour les positifs.
--- etape but="Le pas" ---
Le plus grand poids, sans son signe.
--- etape but="L'entier" ---
Un poids, un pas, le plus proche.
:::

:::piege ref=K14 kp=IA-501.C6:arrondir confiance=oui titre="« Cela ne se voit jamais »"
Jusqu'ici, tout s'est bien passé.
--- apres ---
Comment trouver la falaise ? **On mesure à 8, 6, 4, 3 et 2 bits, sur le même test.** Cinq points, une courbe, et l'on voit où elle tombe.
:::

:::recap refs=P2,K10/1 kp=IA-501.C6:arrondir titre="L'arrondi"
:::

## Quand un seul écrase les autres {#S4}

:::exemple ref=K16/3 kp=IA-501.C6:geants pourquoi_apres=1 titre="Le plus grand décide"
Des entiers de −7 à 7. Le plus grand poids vaut 3,5.
--- etape but="Le pas" ---
$3{,}5 / 7 = 0{,}5$.
--- etape but="Qui disparaît ?" ---
Tout poids plus petit que 0,25 devient zéro. Si le plus grand valait 35, ce serait tout poids plus petit que 2,5. Personne n'a touché aux petits, et pourtant ils ont disparu.
:::

:::carte ref=K17 kp=IA-501.C6:geants lire=prop-geant titre="Mille et un"
Mille se ressemblent. Un seul détonne.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-501.C6:geants titre="Un géant qui grandit" m=0.05 p=0 x=4 x_min=0 x_max=20 x_pas=1 y_min=0 y_max=1.05 nom_x="plus grand poids" nom_y="moitié du pas" niveau=0.5 sans=formule,racines masquer=antecedent
Fais grandir le plus grand poids. Quand le poids de 0,5 est-il menacé ?
--- apres ---
**Regarde le plus grand poids avant d'arrondir.** Comparé au poids typique, il te dit tout. Dix fois plus grand, cela passe. Mille fois plus grand, il faut agir.
:::

:::classer ref=K18 kp=IA-501.C6:geants titre="Quelle règle ?"
Trois tables sur l'établi.
:::

:::carte ref=K20 kp=IA-501.C6:geants titre="Jumeaux, et pourtant"
Avant l'arrondi, personne ne les distinguait.
:::

:::piege ref=K21 kp=IA-501.C6:geants confiance=oui titre="« 1 %, au pire »"
La règle de trois est vite faite.
--- apres ---
Comment trouver la table fautive ? **On remet les tables en nombres longs, une à la fois.** Celle qui fait remonter le score est la coupable.
:::

:::recap refs=P3,K16/1 kp=IA-501.C6:geants titre="Les géants"
:::

## Plus court, pour quoi faire ? {#S5}

:::exemple ref=K22/3 kp=IA-501.C6:service pourquoi_apres=1 titre="Combien de bits ?"
Une carte de 40 Go, un modèle de 40 milliards de poids.
--- etape but="En octets" ---
$40 / 40 = 1$ octet par poids.
--- etape but="En bits" ---
8 bits, au maximum. Mais il ne resterait rien pour les conversations. On descend donc à 4, et l'on garde 20 Go de marge.
:::

:::carte ref=K23 kp=IA-501.C6:service titre="Pourquoi plus vite ?"
Le chronomètre ne ment pas.
:::

:::classer ref=K24 kp=IA-501.C6:service titre="16, 4, ou rien ?"
Trois travaux, trois exigences.
:::

:::carte ref=K25 kp=IA-501.C6:service titre="Les deux idées réunies"
Le livre en petits caractères, la feuille en grands.
:::

:::piege ref=K26 kp=IA-501.C6:service confiance=oui titre="« Ce soir »"
Tout le monde a envie de rentrer.
--- apres ---
Que regardes-tu en premier ? **Les longs documents, les calculs, et les langues rares.** C'est souvent là que les petites erreurs s'accumulent.
:::

:::recap refs=P4,K22/1 kp=IA-501.C6:service titre="Le service"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-501.C6:octets titre="« Quelle mémoire ? »"
Pas de calculatrice.
--- apres ---
La règle tient en une phrase : **à 16 bits, deux fois le nombre de milliards. À 4 bits, la moitié.** Le reste est de la marge.
:::

:::predire ref=K29 kp=IA-501.C6:geants titre="« N'importe quoi »"
Il affiche la réponse du modèle. Ce ne sont que des virgules.
--- apres ---
Termine par une mesure : **« Je compare le score avec une seule table remise en nombres longs. »** Tu montres que tu sais chercher, pas seulement deviner.
:::

:::carte ref=K28 kp=IA-501.C6:arrondir titre="« Comment arrondit-on ? »"
Une question simple, posée très lentement.
:::

:::carte ref=K30 kp=IA-501.C6:service titre="« Une seule carte ? »"
Le budget est serré, et il le dit.
:::

:::recap refs=K03/2,K16/2 kp=IA-501.C6:octets titre="Avant de partir"
:::
