## Quarante-cinq minutes de marche {#S1}

:::mission ref=K01 kp=LOG-103.C2:marche retour=S2 titre="Ton premier lundi"
Un entrepôt inventé, qui vend des articles de cuisine. Les commandes s'empilent. On te demande d'aller plus vite.
--- apres ---
**On gagne du temps là où il se perd.** Dans beaucoup de tournées, ce n'est pas la main qui est lente : c'est l'étagère qui est loin.
:::

:::predire ref=K02 kp=LOG-103.C2:placement titre="Deux articles changent de place"
Personne ne marche plus vite. Personne n'est embauché.
--- apres ---
**Une distance ne pèse que par le nombre de fois où on la parcourt.** Rapprocher un article très demandé peut effacer bien plus de marche que l'autre n'en ajoute.
:::

## Où passe le temps {#S2}

:::estompe ref=K03 kp=LOG-103.C2:marche montrer=0 titre="Une heure derrière une préparatrice"
**L'idée** : découpe l'heure, puis change un seul morceau.
--- etape but="La part de la marche" ---
Les minutes de marche, sur toutes les minutes.
--- etape but="Le temps d'une ligne" ---
Toute l'heure, partagée entre les lignes.
--- etape but="Un tiers de marche en moins" ---
Quels morceaux ne changent pas ?
:::

:::carte ref=K04 kp=LOG-103.C2:marche titre="Compter les lignes"
Le bon de commande est sur ton chariot. Combien d'arrêts vas-tu faire ?
:::

:::exemple ref=K05/3 kp=LOG-103.C2:marche pourquoi_apres=1 titre="48 secondes de marche, 24 de prise"
On cherche le nombre de lignes en une heure.
--- etape but="Le temps d'une ligne" ---
$48 + 24 = 72$ secondes.
--- etape but="Les lignes en une heure" ---
$3\,600 \div 72 = 50$ lignes.
:::

:::piege ref=K06 kp=LOG-103.C2:marche confiance=oui titre="Karim et Zoé"
Les deux nombres sont côte à côte, sur le bureau du directeur.
--- apres ---
**Un rythme mesure la personne et son trajet.** Tant que les trajets diffèrent, on ne sait pas lequel des deux on compare.
:::

:::carte ref=K07 kp=LOG-103.C2:marche titre="Un seul changement"
Les deux fournisseurs t'attendent. Leurs prix sont les mêmes.
:::

:::recap refs=P1,K05/1 kp=LOG-103.C2:marche titre="Le temps d'une ligne"
:::

## Trois façons de préparer {#S3}

:::estompe ref=K08 kp=LOG-103.C2:facons montrer=0 titre="Six petites commandes"
**L'idée** : un tour par commande, ou un tour pour toutes.
--- etape but="Un tour chacune" ---
Combien de tours, et de quelle longueur ?
--- etape but="Un tour pour six" ---
Compare les deux distances.
--- etape but="Ce qui reste à faire" ---
Regarde dans le bac, à la fin du tour.
:::

:::manipuler ref=K09 kp=LOG-103.C2:facons modele=fonction famille=affine m=0.5 p=10 x=10 x_min=0 x_max=80 x_pas=5 y_min=0 y_max=60 niveau=30 nom_x="lignes dans la tournée" nom_y="minutes" sans=formule masquer=antecedent titre="Remplir un tour"
Même à vide, le tour prend du temps. Ajoute des lignes jusqu'au trait.
:::

:::carte ref=K10 kp=LOG-103.C2:facons titre="La vague du matin"
Le camion est annoncé. Par quoi commences-tu ?
:::

:::exemple ref=K11/3 kp=LOG-103.C2:facons pourquoi_apres=1 titre="Douze commandes, un seul tour"
Une par une : 4 minutes chacune. Par vague : 15 minutes de tour, 1 minute de tri par commande.
--- etape but="Une par une" ---
$12 \times 4 = 48$ minutes.
--- etape but="Par vague, tri compris" ---
$15 + 12 \times 1 = 27$ minutes.
--- etape but="Le gain" ---
$48 - 27 = 21$ minutes.
:::

:::piege ref=K12 kp=LOG-103.C2:facons confiance=oui titre="Trois zones, trois personnes"
Chacun connaît son secteur par cœur. Presque plus personne ne marche.
--- apres ---
**Par zone, on partage les lignes, pas les mètres carrés.** Une zone trop chargée retient toutes les commandes qui passent par elle.
:::

:::carte ref=K13 kp=LOG-103.C2:facons titre="La grosse commande urgente"
Le client a déjà appelé deux fois.
:::

:::recap refs=P2,K11/1 kp=LOG-103.C2:facons titre="Un tour ou plusieurs"
:::

## La bonne place {#S4}

:::predire ref=K14 kp=LOG-103.C2:placement titre="Une seule place près de la sortie"
Deux articles la veulent. Tu as leurs ventes sous les yeux.
--- apres ---
**Pour la marche, compte les visites, pas les pièces.** Un article qui part par palettes entières peut attendre plus loin.
:::

:::classer ref=K15 kp=LOG-103.C2:placement titre="Trois articles à ranger"
Près ou loin, haut ou bas : à toi de choisir.
:::

:::estompe ref=K16 kp=LOG-103.C2:placement montrer=0 titre="Quatre places, quatre articles"
**L'idée** : multiplie les visites par la distance, puis additionne.
--- etape but="La marche d'aujourd'hui" ---
Un produit pour chaque article.
--- etape but="Le meilleur rangement" ---
Qui mérite la place à 10 m ?
--- etape but="La part gagnée" ---
Les mètres évités, sur les mètres d'avant.
:::

:::piege ref=K17 kp=LOG-103.C2:placement confiance=oui titre="L'allée des vedettes"
Sur le plan, la marche n'a jamais été aussi courte.
--- apres ---
**La distance n'est pas le seul temps perdu.** Attendre derrière un chariot compte aussi, et une allée pleine augmente le risque de choc.
:::

:::exemple ref=K18/3 kp=LOG-103.C2:placement pourquoi_apres=1 titre="Échanger deux articles"
A : 25 demandes par jour, à 42 m. B : 5 demandes, à 12 m.
--- etape but="L'écart de distance" ---
$42 - 12 = 30$ m.
--- etape but="Ce que A gagne" ---
$25 \times 30 = 750$ m.
--- etape but="Ce que B perd" ---
$5 \times 30 = 150$ m : il reste 600 m gagnés.
:::

:::carte ref=K19 kp=LOG-103.C2:placement titre="Un an plus tard"
Tu ressors le plan de l'an dernier. Les chaussures s'usent de nouveau.
:::

:::recap refs=P3,K18/1 kp=LOG-103.C2:placement titre="Rapprocher, éloigner"
:::

## Mesurer sans faire courir {#S5}

:::predire ref=K20 kp=LOG-103.C2:mesure titre="La prime"
L'idée plaît au directeur. Elle tient sur une ligne.
--- apres ---
**Un nombre récompensé seul pousse à négliger les autres.** Avant de le choisir, demande-toi comment quelqu'un pourrait l'atteindre en travaillant plus mal.
:::

:::estompe ref=K21 kp=LOG-103.C2:mesure montrer=0 titre="Le mois de la prime"
**L'idée** : une ligne fausse n'est pas finie.
--- etape but="Les lignes fausses" ---
Une part des lignes d'une heure.
--- etape but="Le temps de réparer" ---
Autant de fois un quart d'heure.
--- etape but="Le vrai rythme" ---
Ajoute ce temps à l'heure de préparation, avant et après.
:::

:::carte ref=K22 kp=LOG-103.C2:mesure titre="« Juste cette fois »"
Le chauffeur attend, moteur coupé. Tout le monde te regarde.
:::

:::piege ref=K23 kp=LOG-103.C2:mesure confiance=oui titre="De 35 à 42"
Le directeur prépare déjà son message à toute l'équipe.
--- apres ---
**Avant de comparer deux semaines, compare le travail demandé.** Trajet moyen, lignes par commande, poids : si cela a bougé, le rythme bouge aussi.
:::

:::exemple ref=K24/3 kp=LOG-103.C2:mesure pourquoi_apres=1 titre="245 lignes en 7 heures"
14 lignes sont fausses.
--- etape but="Les lignes justes" ---
$245 - 14 = 231$.
--- etape but="Par heure" ---
$231 \div 7 = 33$ lignes justes par heure.
:::

:::carte ref=K25 kp=LOG-103.C2:mesure titre="L'affiche au mur"
Toute l'équipe passera devant, chaque matin.
:::

:::carte ref=K26 kp=LOG-103.C2:mesure titre="Elle court"
Tu l'as vue tourner au bout de l'allée, les bras chargés.
:::

:::recap refs=P4,K24/1 kp=LOG-103.C2:mesure titre="Des lignes justes"
:::

## Comme en entretien {#S6}

:::carte ref=K27 kp=LOG-103.C2:marche titre="« Cette équipe est lente »"
Le recruteur attend de voir si tu juges, ou si tu regardes.
:::

:::predire ref=K28 kp=LOG-103.C2:facons titre="« Faut-il passer par vague ? »"
Il a lu un article sur le sujet. Il voudrait un oui.
--- apres ---
**Réponds par la condition, puis par le calcul.** Dire de quoi dépend le choix montre plus de métier que défendre une méthode.
:::

:::predire ref=K29 kp=LOG-103.C2:placement titre="« Vous avez un samedi »"
Mille articles, cinq déplacements, une journée.
--- apres ---
**Commence là où visites et distance sont grandes ensemble.** L'une sans l'autre fait gagner peu de mètres.
:::

:::carte ref=K30 kp=LOG-103.C2:mesure titre="« Sans faire courir personne »"
Il pose un stylo et une feuille devant toi.
:::

:::recap refs=K18/2 kp=LOG-103.C2:placement titre="Avant de partir"
:::
