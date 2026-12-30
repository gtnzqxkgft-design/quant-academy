## Tout, ou un peu chaque jour {#S1}

:::mission ref=K01 kp=LOG-102.C2:deux retour=S2 titre="Mille six cents filtres"
L'usine en a besoin toute l'année, au même rythme.
--- apres ---
**Deux coûts tirent chacun de leur côté.** Commander souvent coûte des livraisons. Commander gros coûte du stock. Il existe un lot où leur somme est la plus basse.
:::

:::predire ref=K02 kp=LOG-102.C2:plat titre="Deux cents ou deux cent quarante"
Le vendeur attend ton chiffre au téléphone.
--- apres ---
**Le meilleur lot n'est pas une pointe d'aiguille : c'est le fond d'un bol.** On peut s'en écarter un peu sans rien sentir.
:::

## Deux coûts qui se battent {#S2}

:::estompe ref=K03 kp=LOG-102.C2:deux montrer=0 titre="Par lots de cent"
**L'idée** : compter une année de commandes, puis une année de stock.
--- etape but="Les commandes" ---
Combien de lots dans l'année ?
--- etape but="Leur prix" ---
Chacune coûte pareil.
--- etape but="La garde" ---
Le stock se vide peu à peu. Pense à sa moyenne.
:::

:::carte ref=K05 kp=LOG-102.C2:deux figure=scie titre="Des dents de scie"
Un camion arrive, l'étagère se vide, un camion arrive.
:::

:::exemple ref=K04/3 kp=LOG-102.C2:deux pourquoi_apres=1 titre="Neuf cents pièces, dix commandes"
Lots de 90. 25 € par commande, 4 € de garde.
--- etape but="Commandes" ---
$900 \div 90 = 10$ commandes, soit 250 €.
--- etape but="Garde" ---
45 pièces en moyenne, soit 180 €. Total : 430 €.
:::

:::classer ref=K06 kp=LOG-102.C2:deux titre="On double le lot"
Le même changement pousse un coût et en retient un autre.
:::

:::piege ref=K07 kp=LOG-102.C2:deux confiance=oui titre="Un simple clic"
Le site du fournisseur est ouvert. Le bouton est vert.
--- apres ---
Comment trouver le coût d'une commande ? **Suis-la à pied**, du clic jusqu'à l'étagère, et note le temps de chacun.
:::

:::recap refs=P1,K04/1 kp=LOG-102.C2:deux titre="Les deux coûts"
:::

## La quantité la moins chère {#S3}

:::manipuler ref=K08 kp=LOG-102.C2:quantite modele=fonction famille=cout a=80000 b=2 x=80 x_min=50 x_max=500 x_pas=10 y_min=0 y_max=1800 nom_x="taille du lot" nom_y="coût (€ par an)" sans=formule titre="Au fond du creux"
Le coût total, commandes et garde. Déplace le lot.
:::

:::estompe ref=K09 kp=LOG-102.C2:quantite montrer=0 titre="Ce qui se passe au fond"
**L'idée** : séparer les deux coûts, au lot de 200.
--- etape but="Les commandes" ---
Combien par an, à quel prix ?
--- etape but="La garde" ---
La moitié du lot, toute l'année.
--- etape but="Compare" ---
Pose les deux nombres côte à côte.
:::

:::estompe ref=K11 kp=LOG-102.C2:quantite montrer=0 titre="Pourquoi l'égalité ?"
**L'idée** : le produit des deux coûts ne bouge pas. On cherche la plus petite somme.
--- etape but="Le produit" ---
Double le lot, et regarde le produit.
--- etape but="La somme" ---
Essaie 5 et 20, puis deux nombres plus proches.
:::

:::exemple ref=K10/3 kp=LOG-102.C2:quantite pourquoi_apres=1 titre="La formule, une fois"
2 400 par an, 75 € par commande, 4 € de garde.
--- etape but="Sous la racine" ---
$\frac{2 \times 2400 \times 75}{4} = 90000$.
--- etape but="La racine" ---
$\sqrt{90000} = 300$. Vérifie : 8 commandes, 600 € ; 150 pièces gardées, 600 €. Égaux.
:::

:::carte ref=K12 kp=LOG-102.C2:quantite titre="La demande s'envole"
Les ventes grandissent. Le lot, moins vite.
:::

:::piege ref=K13 kp=LOG-102.C2:quantite confiance=oui titre="Quatre fois plus de tout"
Le directeur a déjà réservé l'entrepôt d'à côté.
--- apres ---
Pourquoi un gros volume demande-t-il moins de stock par vente ? **Le lot suit la racine des ventes**, pas les ventes elles-mêmes.
:::

:::recap refs=P2,K10/1 kp=LOG-102.C2:quantite titre="Le meilleur lot"
:::

## Se tromper un peu {#S4}

:::carte ref=K14 kp=LOG-102.C2:plat titre="Deux fois trop"
Un coût fond, l'autre gonfle.
:::

:::exemple ref=K15/3 kp=LOG-102.C2:plat pourquoi_apres=1 titre="Une fois et demie"
Au meilleur lot : 300 € de commandes, 300 € de garde.
--- etape but="Les commandes" ---
$300 \div 1.5 = 200$ €.
--- etape but="La garde" ---
$300 \times 1.5 = 450$ €. Total : 650 €, au lieu de 600. Moitié plus gros, 8 % plus cher.
:::

:::manipuler ref=K16 kp=LOG-102.C2:plat modele=fonction famille=cout a=80000 b=2 niveau=1000 x=200 x_min=50 x_max=500 x_pas=10 y_min=0 y_max=1800 nom_x="taille du lot" nom_y="coût (€ par an)" sans=formule masquer=antecedent titre="Jusqu'où s'éloigner ?"
Tu pars du fond. Le trait marque ce que tu acceptes de payer.
:::

:::carte ref=K17 kp=LOG-102.C2:plat titre="Cinquante ou soixante euros"
La comptable hésite. Le camion attend.
:::

:::carte ref=K18 kp=LOG-102.C2:plat titre="Le même écart, vu de haut"
Les achats pèsent bien plus que tout le reste.
:::

:::piege ref=K19 kp=LOG-102.C2:plat confiance=oui titre="213,8 pièces"
Le tableau affiche même deux décimales.
--- apres ---
À quoi sert un calcul précis sur des données floues ? **À trouver la bonne zone.** Ensuite, choisis le carton.
:::

:::recap refs=P3,K15/2 kp=LOG-102.C2:plat titre="La zone plate"
:::

## Remises et vraie vie {#S5}

:::estompe ref=K20 kp=LOG-102.C2:limites montrer=0 titre="Cinquante centimes de moins"
**L'idée** : une année avec la remise, une année sans.
--- etape but="Ce qu'elle rapporte" ---
Sur toutes les pièces de l'année.
--- etape but="Ce qu'elle coûte" ---
Commandes et garde, avec des lots de 800.
--- etape but="La réponse" ---
Compare la hausse des coûts et la remise.
:::

:::carte ref=K21 kp=LOG-102.C2:limites titre="La remise qu'il te faut"
Cette fois, c'est toi qui annonces le chiffre.
:::

:::carte ref=K22 kp=LOG-102.C2:limites titre="La date sur le carton"
En petit, sous le code-barres.
:::

:::classer ref=K23 kp=LOG-102.C2:limites titre="La formule tient-elle ?"
Elle suppose une demande qui coule comme un robinet.
:::

:::carte ref=K24 kp=LOG-102.C2:limites titre="Attaquer le coût d'une commande"
Au lieu de subir le creux, on le déplace.
:::

:::carte ref=K25 kp=LOG-102.C2:limites titre="Changer de moule en dix minutes"
Avant, il fallait une journée entière.
:::

:::piege ref=K26 kp=LOG-102.C2:limites confiance=oui titre="La vérité"
La démonstration est au tableau, encadrée.
--- apres ---
Que vérifier avant d'appliquer une formule ? **Ses hypothèses, une par une**, avec l'article dans la main.
:::

:::recap refs=P4,K21/2 kp=LOG-102.C2:limites titre="Avec ses limites"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-102.C2:deux titre="« Quels deux coûts ? »"
Fais un geste avec chaque main.
--- apres ---
**Un qui descend, un qui monte** : dessine les deux, puis leur somme.
:::

:::predire ref=K28 kp=LOG-102.C2:quantite titre="« Sans formule ? »"
On t'a pris ta calculatrice.
--- apres ---
C'est aussi une façon de **vérifier** un calcul : commandes et garde doivent être presque égales.
:::

:::carte ref=K29 kp=LOG-102.C2:plat titre="« Le double, c'est grave ? »"
Donne deux pourcentages, pas un.
:::

:::carte ref=K30 kp=LOG-102.C2:limites titre="« Deux pour cent de remise »"
Annonce ta méthode avant ta réponse.
:::

:::recap refs=K12/2,K24/2 kp=LOG-102.C2:limites titre="Avant de partir"
:::
