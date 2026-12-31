## Cinquante gourdes de plus {#S1}

:::mission ref=K01 kp=LOG-201.C6:etages retour=S3 titre="Une deuxième équipe ?"
Lundi matin. Ton chef d'atelier veut une réponse avant midi. Les contrats sont imprimés.
--- apres ---
**Une commande n'est pas une vente.** Elle mélange ce que les clients ont pris et ce que chaque étage ajoute à son propre stock. Embaucher sur ce mélange, c'est parfois embaucher pour une vague.
:::

:::predire ref=K02 kp=LOG-201.C6:vague titre="Cinq pour cent en magasin"
Boutique, grossiste, distributeur, fabrique. Réponds au jugé, sans calcul.
--- apres ---
**La hausse grossit à chaque étage.** On appelle cela le *coup de fouet* : la main bouge un peu, le bout de la lanière beaucoup.
:::

## Une petite hausse, une grosse commande {#S2}

:::estompe ref=K03 kp=LOG-201.C6:vague montrer=0 titre="Dix gourdes de plus"
**L'idée** : une commande remplace ce qui est parti, et ajuste la taille du stock.
--- etape but="Le stock voulu" ---
Deux semaines, au nouveau rythme.
--- etape but="La commande" ---
Du stock qui reste au stock voulu.
--- etape but="La semaine d'après" ---
Le stock doit-il encore changer de taille ?
:::

:::carte ref=K04 kp=LOG-201.C6:vague titre="Le grossiste ouvre son courrier"
Il n'a jamais vu l'intérieur de la boutique.
:::

:::exemple ref=K05/3 kp=LOG-201.C6:vague pourquoi_apres=1 titre="Quatre semaines d'avance"
Les ventes passent de 60 à 65.
--- etape but="La hausse du stock voulu" ---
$4 \times 5 = 20$.
--- etape but="La commande" ---
$65 + 20 = 85$ : cinq ventes de plus, vingt-cinq gourdes commandées de plus.
:::

:::piege ref=K06 kp=LOG-201.C6:vague confiance=oui titre="Retour au calme"
La mode est passée. Les clients reviennent à leurs habitudes.
--- apres ---
**La vague a deux côtés.** Le stock ajouté pendant la hausse devient un stock en trop. On le vide en commandant moins.
:::

:::manipuler ref=K07 kp=LOG-201.C6:vague modele=fonction famille=affine m=10 p=110 x=1 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=200 niveau=150 nom_x="semaines de stock" nom_y="commande" sans=formule masquer=antecedent titre="De plus en plus d'avance"
Les ventes sont les mêmes tout le long de la droite. Seule la prudence change.
:::

:::recap refs=P1,K05/1 kp=LOG-201.C6:vague titre="Remplacer, puis agrandir"
:::

## Quatre étages, une seule hausse {#S3}

:::estompe ref=K08 kp=LOG-201.C6:etages montrer=0 titre="Quatre gourdes remontent la chaîne"
**L'idée** : la commande d'un étage est la demande que voit le suivant.
--- etape but="Le premier étage" ---
Remplacer, puis agrandir le stock.
--- etape but="Le quatrième étage" ---
Refais le même geste, d'étage en étage.
--- etape but="La semaine d'après" ---
Compare ce que la fabrique reçoit à ce qu'elle recevait.
:::

:::carte ref=K09 kp=LOG-201.C6:etages titre="Deux courbes sur le même mur"
L'une est presque plate. L'autre ressemble à la mer.
:::

:::carte ref=K10 kp=LOG-201.C6:etages titre="À qui la faute ?"
Réunion tendue. Chacun regarde son voisin.
:::

:::exemple ref=K11/3 kp=LOG-201.C6:etages pourquoi_apres=1 titre="Cinq gourdes, trois étages"
Chacun garde une semaine de ce qu'on lui demande.
--- etape but="Un étage" ---
$5 \times 2 = 10$ : la hausse à remplacer, et autant pour le stock.
--- etape but="Trois étages" ---
$5 \times 2^3 = 40$.
:::

:::carte ref=K12 kp=LOG-201.C6:etages titre="Rejouer la vague"
La boucle passe une fois par étage. Il manque le geste que chacun répète.
:::

:::piege ref=K13 kp=LOG-201.C6:etages confiance=oui titre="« Les clients nous quittent »"
Le directeur est pâle. Il pose la feuille sur la table.
--- apres ---
**Avant de conclure sur les clients, va voir les clients.** Une chute de commandes peut venir d'un stock que l'on vide, trois étages plus bas.
:::

:::recap refs=P2,K11/1 kp=LOG-201.C6:etages titre="D'étage en étage"
:::

## Lots, promotions, pénuries {#S4}

:::carte ref=K14 kp=LOG-201.C6:causes titre="Un camion bien rempli"
Le magasin est fier : il ne paie qu'un transport.
:::

:::classer ref=K15 kp=LOG-201.C6:causes titre="Trois vagues, trois histoires"
Les clients n'ont rien changé. Cherche ce qui a changé pour les magasins.
:::

:::exemple ref=K16/3 kp=LOG-201.C6:causes pourquoi_apres=1 titre="Quatre cartons sur cinq"
On ne sert que 80 % de chaque commande. Il en faut 100.
--- etape but="Le lien" ---
Commande × 0,8 = 100.
--- etape but="La commande" ---
$100 \div 0{,}8 = 125$ : vingt-cinq cartons demandés sans aucun client derrière.
:::

:::piege ref=K17 kp=LOG-201.C6:causes confiance=oui titre="La pénurie est finie"
Les machines ont tourné tout le week-end. Le carnet de commandes est plein.
--- apres ---
**Une commande passée par peur n'a pas d'acheteur.** Pendant une pénurie, le carnet de commandes mesure l'inquiétude autant que le besoin.
:::

:::carte ref=K18 kp=LOG-201.C6:causes titre="Une bonne affaire en mars"
La réserve du magasin est pleine jusqu'au plafond.
:::

:::carte ref=K19 kp=LOG-201.C6:causes titre="Quatre camions"
Même total sur le mois. Pas la même semaine pour le grossiste.
:::

:::recap refs=P3,K16/1 kp=LOG-201.C6:causes titre="Grouper, gonfler"
:::

## Montrer les vraies ventes {#S5}

:::carte ref=K20 kp=LOG-201.C6:remedes titre="Le même écran pour tous"
Chaque soir, les ventes du magasin s'affichent à tous les étages.
:::

:::estompe ref=K21 kp=LOG-201.C6:remedes montrer=0 titre="La même hausse, à livre ouvert"
**L'idée** : on remplace la commande reçue, mais on règle son stock sur les ventes.
--- etape but="Le grossiste" ---
Que devient son stock voulu ?
--- etape but="La fabrique" ---
Chaque étage ajoute la même chose.
--- etape but="Ce qui reste" ---
D'où vient l'écart avec les ventes ?
:::

:::exemple ref=K22/3 kp=LOG-201.C6:remedes pourquoi_apres=1 titre="Deux étages, trois semaines"
Les ventes montent de 5. Chaque étage garde trois semaines des ventes du magasin.
--- etape but="Ce qu'ajoute un étage" ---
$3 \times 5 = 15$.
--- etape but="Au dernier étage" ---
$5 + 2 \times 15 = 35$. Sans partage, ce serait $5 \times 4^2 = 80$.
:::

:::estompe ref=K23 kp=LOG-201.C6:remedes montrer=0 titre="Livrer plus souvent"
**L'idée** : un remède a un prix. On le calcule avant de le proposer.
--- etape but="Chacun son camion" ---
Compte les livraisons qui s'ajoutent.
--- etape but="Un camion partagé" ---
Compare toujours sur quatre semaines.
--- etape but="En face du prix" ---
Que voit le grossiste, chaque lundi ?
:::

:::carte ref=K24 kp=LOG-201.C6:remedes titre="Partager ce qui manque"
Le téléphone sonne sans arrêt. Chacun dit que son besoin est urgent.
:::

:::carte ref=K25 kp=LOG-201.C6:remedes titre="« Mes chiffres sont à moi »"
La gérante referme son ordinateur.
:::

:::piege ref=K26 kp=LOG-201.C6:remedes confiance=oui titre="Un entrepôt tout neuf"
Dix mille mètres carrés, et la peinture est encore fraîche.
--- apres ---
**Encaisser une vague n'est pas la réduire.** Demande-toi si le remède change la façon de commander, ou seulement l'endroit où l'on range le surplus.
:::

:::recap refs=P4,K22/1 kp=LOG-201.C6:remedes titre="Le remède et son prix"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-201.C6:causes titre="« Tout a doublé en mars »"
La personne en face sourit. Elle attend de voir si tu souris aussi.
--- apres ---
**Cherche la cause avant de parler de capacité.** Nomme deux causes possibles, puis la donnée qui les départage.
:::

:::carte ref=K28 kp=LOG-201.C6:vague titre="Un seul calcul"
Il y a une feuille blanche et un stylo.
:::

:::predire ref=K29 kp=LOG-201.C6:remedes titre="Un seul remède"
Le budget tient sur une ligne.
--- apres ---
**Un remède répond à une cause.** Dis d'abord d'où vient la vague, puis ce que tu changes, puis ce que cela coûte.
:::

:::carte ref=K30 kp=LOG-201.C6:remedes titre="Le plus fort, ou le plus rentable"
Deux devis sont posés devant toi.
:::

:::recap refs=K11/2 kp=LOG-201.C6:etages titre="Avant de partir"
:::
