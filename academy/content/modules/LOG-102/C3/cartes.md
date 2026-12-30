## Avant que l'étagère soit vide {#S1}

:::mission ref=K01 kp=LOG-102.C3:moment retour=S2 titre="Vingt cafetières par jour"
Le camion met cinq jours. Les clients, eux, viennent tous les matins.
--- apres ---
**On commande avant d'en avoir besoin.** Le bon moment dépend de deux choses : la vitesse des ventes, et la durée de l'attente.
:::

:::predire ref=K02 kp=LOG-102.C3:reserve titre="Un an sans retard"
Le chauffeur connaît même le prénom du magasinier.
--- apres ---
**Une réserve se décide avec deux questions** : de combien ça peut déborder, et ce que coûte une rupture.
:::

## Le niveau d'alerte {#S2}

:::estompe ref=K03 kp=LOG-102.C3:moment montrer=0 titre="Tenir cinq jours"
**L'idée** : regarder ce qui part pendant que le camion roule.
--- etape but="Pendant l'attente" ---
Cinq jours de clients.
--- etape but="Le niveau" ---
Il faut en avoir juste assez pour eux.
--- etape but="La date" ---
Combien partent avant d'arriver à ce niveau ?
:::

:::carte ref=K06 kp=LOG-102.C3:moment figure=alerte titre="Les ventes doublent"
Sur le dessin, l'alerte sonne au jour 10. Imagine une pente deux fois plus raide.
:::

:::exemple ref=K04/3 kp=LOG-102.C3:moment pourquoi_apres=1 titre="Deux cent cinquante par jour"
Trois jours d'attente.
--- etape but="Ce qui part" ---
$250 \times 3 = 750$ pièces.
--- etape but="La règle" ---
Dès que le stock touche 750, la commande part.
:::

:::manipuler ref=K05 kp=LOG-102.C3:moment modele=fonction famille=affine m=-25 p=400 niveau=150 x=0 x_min=0 x_max=16 x_pas=1 y_min=0 y_max=420 nom_x="jours" nom_y="stock" sans=formule,racines masquer=antecedent titre="Quand sonne l'alerte ?"
Le stock descend. Le trait marque l'alerte.
:::

:::piege ref=K07 kp=LOG-102.C3:moment confiance=oui titre="Cinq cents et cinq cents"
Deux nombres égaux, c'est facile à retenir.
--- apres ---
Comment ne plus les confondre ? **« Combien » se paie en camions et en étagères. « Quand » se compte en jours d'attente.**
:::

:::recap refs=P1,K04/1 kp=LOG-102.C3:moment titre="Le bon moment"
:::

## Quand le délai s'allonge {#S3}

:::estompe ref=K08 kp=LOG-102.C3:retard montrer=0 titre="Trois jours de trop"
**L'idée** : suivre l'étagère, jour après jour.
--- etape but="Elle se vide" ---
Combien de jours tient le stock de l'alerte ?
--- etape but="Le manque" ---
Combien de jours sans rien à vendre ?
--- etape but="Le bon niveau" ---
Refais le premier calcul avec le vrai délai.
:::

:::exemple ref=K09/3 kp=LOG-102.C3:retard pourquoi_apres=1 titre="Deux jours sans rien"
100 ventes par jour. L'alerte couvre 3 jours, le camion en met 5.
--- etape but="Les jours sans stock" ---
$5 - 3 = 2$ jours.
--- etape but="Les ventes perdues" ---
$2 \times 100 = 200$ clients repartent.
:::

:::carte ref=K10 kp=LOG-102.C3:retard titre="Huit jours, pour de bon"
Le fournisseur a déménagé. Il roule plus longtemps, mais toujours à l'heure.
:::

:::carte ref=K11 kp=LOG-102.C3:retard titre="Des camions à la file"
Le premier n'est pas arrivé que le suivant est déjà parti.
:::

:::carte ref=K12 kp=LOG-102.C3:retard titre="Cent sur l'étagère"
Et deux points qui avancent sur la carte du transporteur.
:::

:::piege ref=K13 kp=LOG-102.C3:retard confiance=oui titre="C'est leur faute"
Le contrat est clair, le retard aussi.
--- apres ---
De quoi es-tu responsable, face au client ? **Du produit sur l'étagère.** Le reste se règle entre professionnels.
:::

:::recap refs=P2,K09/1 kp=LOG-102.C3:retard titre="Quand ça traîne"
:::

## La réserve {#S4}

:::estompe ref=K15 kp=LOG-102.C3:reserve montrer=0 titre="Le pire cas"
**L'idée** : deux mondes, un habituel, un mauvais. La réserve est leur différence.
--- etape but="D'habitude" ---
Ventes habituelles, délai habituel.
--- etape but="Au pire" ---
Beaucoup de clients et un camion lent, en même temps.
--- etape but="La différence" ---
Combien manque-t-il ?
:::

:::carte ref=K14 kp=LOG-102.C3:reserve titre="L'alerte, avec sa réserve"
Le calcul d'avant, et un matelas.
:::

:::manipuler ref=K16 kp=LOG-102.C3:reserve modele=fonction famille=affine m=6 p=0 niveau=480 x=0 x_min=0 x_max=150 x_pas=5 y_min=0 y_max=900 nom_x="réserve (pièces)" nom_y="coût (€ par an)" sans=formule,racines masquer=antecedent titre="Ce que tu acceptes de payer"
Chaque pièce de réserve se paie. Le trait marque ton budget.
:::

:::carte ref=K17 kp=LOG-102.C3:reserve titre="Celle qui ne bouge pas"
Tout au fond de l'étagère, le carton du dessous a de la poussière.
:::

:::carte ref=K18 kp=LOG-102.C3:reserve titre="L'hôpital et le porte-clés"
Mêmes ventes, même camion.
:::

:::piege ref=K19 kp=LOG-102.C3:reserve confiance=oui titre="Deux ans sans y toucher"
Le magasinier en est fier.
--- apres ---
Comment régler une réserve avec le temps ? **Note chaque fois que tu y touches.** Trop souvent : elle est petite. Pas une seule fois en deux ans : elle est peut-être grande.
:::

:::recap refs=P3,K14/2 kp=LOG-102.C3:reserve titre="Le matelas"
:::

## À niveau ou à date {#S5}

:::classer ref=K20 kp=LOG-102.C3:rythme titre="Qu'est-ce qui bouge ?"
Deux règles simples. Chacune laisse une chose libre.
:::

:::exemple ref=K21/3 kp=LOG-102.C3:rythme pourquoi_apres=1 titre="Une fois par mois"
Commande tous les 30 jours, livraison en 10 jours, 5 ventes par jour.
--- etape but="La prochaine correction" ---
Dans 30 jours tu recommandes, dans 40 jours tu reçois.
--- etape but="Ce qu'il faut couvrir" ---
$40 \times 5 = 200$ pièces, stock compris.
:::

:::carte ref=K22 kp=LOG-102.C3:rythme titre="Ce que tu as déjà"
Sur l'étagère, et sur la route.
:::

:::carte ref=K23 kp=LOG-102.C3:rythme titre="Entre deux dates"
Mercredi, les ventes s'emballent. La prochaine commande est lundi.
:::

:::carte ref=K24 kp=LOG-102.C3:rythme titre="Soixante produits, un camion"
L'épicier note tout sur un seul bon.
:::

:::carte ref=K25 kp=LOG-102.C3:rythme titre="Le moteur"
Il y en a deux en stock, sous une bâche.
:::

:::piege ref=K26 kp=LOG-102.C3:rythme confiance=oui titre="Il commande tout seul"
Depuis janvier, l'écran affiche des coches vertes.
--- apres ---
Que surveiller dans un système automatique ? **Ses données d'entrée** : les ventes récentes, et les délais constatés.
:::

:::recap refs=P4,K21/2 kp=LOG-102.C3:rythme titre="Deux façons"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-102.C3:moment titre="« Quand commander ? »"
Une phrase, pas une formule.
--- apres ---
Donne ensuite **un exemple chiffré** : vingt par jour, cinq jours, donc cent.
:::

:::predire ref=K28 kp=LOG-102.C3:retard titre="« Trois jours de retard »"
Il regarde si tu accuses, ou si tu agis.
--- apres ---
**Protège le client d'abord, négocie ensuite.** Dans cet ordre, à voix haute.
:::

:::carte ref=K29 kp=LOG-102.C3:reserve titre="« Une réserve, comment ? »"
Il attend deux critères.
:::

:::carte ref=K30 kp=LOG-102.C3:rythme titre="« Lequel préférez-vous ? »"
Un piège de recruteur : la réponse dépend.
:::

:::recap refs=K11/2,K22/2 kp=LOG-102.C3:rythme titre="Avant de partir"
:::
