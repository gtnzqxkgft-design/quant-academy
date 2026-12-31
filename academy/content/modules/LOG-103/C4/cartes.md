## Dix petites commandes {#S1}

:::mission ref=K01 kp=LOG-103.C4:commande retour=S4 titre="Un client fidèle au téléphone"
Il est pressé, il attend ta réponse. Pour lui, rien ne change vraiment.
--- apres ---
**Un entrepôt vend des gestes autant que des articles.** Compter les gestes qui se répètent à chaque commande permet de répondre avec un chiffre, puis de proposer mieux qu'un refus.
:::

:::predire ref=K02 kp=LOG-103.C4:volume titre="Un mois calme"
Une **ligne**, c'est un article différent demandé sur une commande. Les allées sont vides, l'équipe est là.
--- apres ---
**Une dépense qui ne bouge pas pèse plus lourd quand il y a moins de lignes.** Personne n'a moins bien travaillé, et le coût par ligne a pourtant monté.
:::

## Le prix d'une ligne {#S2}

:::estompe ref=K03 kp=LOG-103.C4:ligne montrer=0 titre="Cinq personnes, une journée"
**L'idée** : une équipe coûte des heures, et ces heures se partagent.
--- etape but="Les heures payées" ---
Compte toute l'équipe, pas une seule personne.
--- etape but="Les euros" ---
Chaque heure a un prix.
--- etape but="Une seule ligne" ---
Qui partage quoi ?
:::

:::carte ref=K04 kp=LOG-103.C4:ligne titre="Le bon de commande"
La feuille sort de l'imprimante. Tu prends un chariot.
:::

:::exemple ref=K05/3 kp=LOG-103.C4:ligne pourquoi_apres=1 titre="56 heures, 400 lignes"
L'heure coûte 25 €. Ce sont des articles encombrants.
--- etape but="L'équipe entière" ---
$56 \times 25 = 1\,400$ €.
--- etape but="Une ligne" ---
$1\,400 \div 400 = 3{,}5$ €.
:::

:::piege ref=K06 kp=LOG-103.C4:ligne confiance=oui titre="Les heures qui ne se voient pas"
Un tableau affiché au mur ne montre que les heures de préparation.
--- apres ---
**Le coût part des heures payées.** Les heures de préparation servent à autre chose : comprendre où passe la journée.
:::

:::carte ref=K07 kp=LOG-103.C4:ligne titre="Deux équipes, deux coûts"
Le directeur veut un classement pour ce soir.
:::

:::carte ref=K08 kp=LOG-103.C4:ligne titre="Gagner dix minutes"
Le chef est sous pression. Il attend ton accord.
:::

:::recap refs=P1,K05/1 kp=LOG-103.C4:ligne titre="Des heures aux lignes"
:::

## Quand le volume bouge {#S3}

:::estompe ref=K09 kp=LOG-103.C4:volume montrer=0 titre="Un jour calme, un jour chargé"
**L'idée** : une partie de la dépense est là avant la première ligne. On l'appelle le **coût fixe**.
--- etape but="La journée calme" ---
Le fixe, puis ce qu'ajoutent les lignes : le **coût variable**.
--- etape but="Une ligne, jour calme" ---
Partage toute la dépense.
--- etape but="Une ligne, jour chargé" ---
Refais les deux étapes.
:::

:::manipuler ref=K10 kp=LOG-103.C4:volume modele=fonction famille=affine m=0.4 p=400 x=200 x_min=0 x_max=2000 x_pas=100 y_min=0 y_max=1200 niveau=1000 nom_x="lignes du jour" nom_y="dépense en €" sans=formule masquer=antecedent titre="La dépense monte, ligne après ligne"
Regarde d'abord où part la droite, quand il n'y a aucune ligne.
:::

:::exemple ref=K11/3 kp=LOG-103.C4:volume pourquoi_apres=1 titre="1 200 € avant la première ligne"
Puis 0,40 € par ligne, pour 1 500 lignes.
--- etape but="La part du fixe" ---
$1\,200 \div 1\,500 = 0{,}8$ € dans chaque ligne.
--- etape but="Le coût complet" ---
$0{,}8 + 0{,}4 = 1{,}2$ €.
:::

:::piege ref=K12 kp=LOG-103.C4:volume confiance=oui titre="Une ligne de plus"
Il reste de la place et du temps dans la journée.
--- apres ---
**Le coût moyen dit ce qu'une ligne a coûté. Le coût d'une ligne de plus dit ce que ta décision va ajouter.** Pour décider d'un petit changement, c'est le second qu'il faut.
:::

:::classer ref=K13 kp=LOG-103.C4:volume titre="Demain, le double"
Trois dépenses, la même question.
:::

:::recap refs=P2,K11/1 kp=LOG-103.C4:volume titre="Fixe et variable"
:::

## La petite commande {#S4}

:::estompe ref=K14 kp=LOG-103.C4:commande montrer=0 titre="Vingt lignes, ou une seule"
**L'idée** : certains gestes se font une fois par commande, d'autres une fois par ligne.
--- etape but="La grande commande" ---
Un emballage, vingt passages en rayon.
--- etape but="Une de ses lignes" ---
Vingt lignes se partagent la facture.
--- etape but="La ligne toute seule" ---
Avec qui partage-t-elle ?
:::

:::carte ref=K15 kp=LOG-103.C4:commande titre="Une fois par commande"
Suis la commande, du bon imprimé jusqu'au quai.
:::

:::exemple ref=K16/3 kp=LOG-103.C4:commande pourquoi_apres=1 titre="Une commande coupée en huit"
Ouvrir et emballer coûte 3 € à chaque fois.
--- etape but="Les commandes de plus" ---
$8 - 1 = 7$ : la première existait déjà.
--- etape but="Le surcoût" ---
$7 \times 3 = 21$ €, pour les mêmes articles.
:::

:::carte ref=K17 kp=LOG-103.C4:commande titre="Le minimum de commande"
Le site accepte tout, même une seule ligne.
:::

:::piege ref=K18 kp=LOG-103.C4:commande confiance=oui titre="Un nombre pour tout le monde"
Le commercial a trouvé le chiffre dans le rapport du mois.
--- apres ---
**Une moyenne décrit l'ensemble, pas chaque commande.** Pour fixer un prix, sépare ce qui se paie par commande et ce qui se paie par ligne.
:::

:::carte ref=K19 kp=LOG-103.C4:commande titre="Lui en parler"
Tu as le chiffre. Il faut maintenant décrocher le téléphone.
:::

:::recap refs=P3,K16/1 kp=LOG-103.C4:commande titre="Les gestes qui se répètent"
:::

## Du colis au camion {#S5}

:::predire ref=K20 kp=LOG-103.C4:colis titre="On ferme les portes"
Une **palette** est un plateau sur lequel on empile des colis. Au fond du camion, on voit encore le plancher.
--- apres ---
**Les places vides sont payées par les palettes chargées.** C'est le même partage que pour le loyer et les lignes.
:::

:::estompe ref=K21 kp=LOG-103.C4:colis montrer=0 titre="Du camion au colis"
**L'idée** : descends une marche à la fois.
--- etape but="Le remplissage" ---
Une part des places, en %.
--- etape but="Une palette" ---
Partage entre celles qui sont à bord.
--- etape but="Un colis" ---
Partage encore une fois.
:::

:::exemple ref=K22/3 kp=LOG-103.C4:colis pourquoi_apres=1 titre="1 100 € sur la route"
Le camion porte 25 palettes de 20 colis.
--- etape but="Les colis à bord" ---
$25 \times 20 = 500$.
--- etape but="Le transport d'un colis" ---
$1\,100 \div 500 = 2{,}2$ €.
:::

:::piege ref=K23 kp=LOG-103.C4:colis confiance=oui titre="Attendre demain"
Le coût par palette baisserait nettement.
--- apres ---
**Un coût qui baisse quelque part peut monter ailleurs.** Avant de retarder un départ, regarde ce qui a été promis, et à qui.
:::

:::carte ref=K24 kp=LOG-103.C4:colis titre="Les colis qui reviennent"
Un livreur en dépose une pile au quai, chaque matin.
:::

:::carte ref=K25 kp=LOG-103.C4:colis titre="Six euros, neuf euros"
Le carton est rouvert, l'article à moitié replié.
:::

:::carte ref=K26 kp=LOG-103.C4:colis titre="Une clé USB dans une grande boîte"
Il ne restait plus de petits cartons.
:::

:::recap refs=P4,K22/1 kp=LOG-103.C4:colis titre="Partager un camion"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-103.C4:ligne titre="« Dix pour cent de plus »"
On te montre une courbe qui monte, et on se tait.
--- apres ---
**Un ratio bouge par le haut ou par le bas.** Dire lequel des deux tu regardes, et pourquoi, montre que tu ne cherches pas un coupable.
:::

:::carte ref=K28 kp=LOG-103.C4:volume titre="Mars et avril"
Tu as une feuille, un crayon et deux minutes.
:::

:::predire ref=K29 kp=LOG-103.C4:commande titre="Livrer chaque jour"
Celui qui t'interroge joue le client. Il hausse un peu le ton.
--- apres ---
**Un chiffre, puis un choix.** Le client garde la main, et toi, tu sais ce que chaque option coûte.
:::

:::carte ref=K30 kp=LOG-103.C4:colis titre="Deux transporteurs"
Les deux devis sont posés côte à côte.
:::

:::recap refs=K16/2 kp=LOG-103.C4:commande titre="Avant de raccrocher"
:::
