## Douze colis, un camion {#S1}

:::mission ref=K01 kp=LOG-103.C5:tournee retour=S2 titre="Sept heures, sur le quai"
Le moteur tourne. Le chauffeur te tend la liste.
--- apres ---
**Une tournée est une boucle, et son ordre se décide sur une carte.** On la construit vite, on l'améliore, puis on vérifie qu'elle tient dans la journée.
:::

:::predire ref=K02 kp=LOG-103.C5:modes titre="Deux devis sur la table"
Un acheteur entoure déjà le plus petit prix.
--- apres ---
**Le prix du transport n'est qu'un morceau du coût.** Pendant le voyage, l'argent mis dans la marchandise ne sert à rien d'autre.
:::

## Une boucle, pas une liste {#S2}

:::estompe ref=K03 kp=LOG-103.C5:tournee montrer=0 titre="Trois clients pour commencer"
**L'idée** : on avance de proche en proche, en partant de l'endroit où l'on est.
--- etape but="L'ordre" ---
À chaque arrêt, compare seulement les clients qui restent.
--- etape but="La longueur" ---
Additionne les trajets que le camion roule vraiment.
--- etape but="Sans tournée" ---
Imagine un aller et un retour pour chacun.
:::

:::carte ref=K04 kp=LOG-103.C5:tournee titre="Compter les trajets"
Dessine des points, puis relie-les.
:::

:::exemple ref=K05/3 kp=LOG-103.C5:tournee pourquoi_apres=1 titre="100 km et dix arrêts"
Le camion roule à 50 km/h de moyenne. Chaque arrêt prend 15 minutes.
--- etape but="La route" ---
$100 \div 50 = 2$ heures, soit 120 minutes.
--- etape but="Les arrêts" ---
$10 \times 15 = 150$ minutes.
--- etape but="La tournée" ---
$120 + 150 = 270$ minutes. Ici, les arrêts prennent plus de temps que la route.
:::

:::carte ref=K08 kp=LOG-103.C5:tournee titre="Et si on les essayait tous ?"
Quatre noms sur un papier. Tu les ranges, puis tu recommences.
:::

:::piege ref=K06 kp=LOG-103.C5:tournee confiance=oui titre="Le plus proche, à chaque fois"
Chaque choix semblait bon au moment où tu l'as fait.
--- apres ---
**Une suite de bons petits choix ne donne pas forcément le meilleur ensemble.** Cette règle sert de point de départ.
:::

:::carte ref=K07 kp=LOG-103.C5:tournee titre="Avec un crayon"
Cinq gestes, et tu as une première boucle.
:::

:::recap refs=P1,K05/1 kp=LOG-103.C5:tournee titre="Mesurer une boucle"
:::

## Gagner des kilomètres {#S3}

:::estompe ref=K09 kp=LOG-103.C5:ameliorer montrer=0 titre="La boucle mal fermée"
**L'idée** : cherche l'endroit où la tournée se paie le plus cher.
--- etape but="Où regarder" ---
Compare ce que chaque trajet peut faire gagner.
--- etape but="La baisse" ---
Compare l'écart à la tournée de départ.
--- etape but="Sur une année" ---
Pars du gain d'une seule journée.
:::

:::carte ref=K10 kp=LOG-103.C5:ameliorer titre="Un X sur la carte"
Tu recules d'un pas, et tu le vois.
:::

:::exemple ref=K11/3 kp=LOG-103.C5:ameliorer pourquoi_apres=1 titre="Un client de plus sur le chemin"
De A à B : 12 km. Le nouveau client est à 9 km de A et à 6 km de B.
--- etape but="Le nouveau chemin" ---
$9 + 6 = 15$ km.
--- etape but="Le détour" ---
$15 - 12 = 3$ km : le trajet direct n'est plus roulé. On fait ce calcul pour chaque place possible, et on garde le plus petit détour.
:::

:::carte ref=K13 kp=LOG-103.C5:ameliorer titre="Inverser deux clients"
Deux noms changent de place. Le reste ne bouge pas.
:::

:::piege ref=K12 kp=LOG-103.C5:ameliorer confiance=oui titre="Cinq essais, aucun gain"
Ta gomme est usée. Tu as envie de t'arrêter.
--- apres ---
**« Je n'ai pas trouvé mieux » ne veut pas dire « il n'y a pas mieux ».** On peut s'arrêter quand un essai de plus coûte plus qu'il ne rapporte.
:::

:::carte ref=K14 kp=LOG-103.C5:ameliorer titre="Quatre kilomètres de moins"
Tu montres le nouveau plan. Il secoue la tête.
:::

:::recap refs=P2,K11/1 kp=LOG-103.C5:ameliorer titre="Le prix d'un détour"
:::

## Tenir dans la journée {#S4}

:::classer ref=K15 kp=LOG-103.C5:tenir titre="Trois limites"
La place, la porte du client, le temps du chauffeur.
:::

:::manipuler ref=K16 kp=LOG-103.C5:tenir modele=fonction famille=affine m=20 p=60 x=4 x_min=0 x_max=24 x_pas=1 y_min=0 y_max=600 niveau=420 nom_x="nombre d'arrêts" nom_y="minutes" sans=formule masquer=antecedent titre="Un arrêt de plus, puis un autre"
Ajoute des arrêts et regarde la journée se remplir.
:::

:::exemple ref=K17/3 kp=LOG-103.C5:tenir pourquoi_apres=1 titre="Arriver avant la fermeture"
Le client ferme 300 minutes après le départ. Avant lui : 110 minutes de route et 7 arrêts de 20 minutes.
--- etape but="L'arrivée" ---
$110 + 7 \times 20 = 250$ minutes après le départ.
--- etape but="L'avance" ---
$300 - 250 = 50$ minutes. C'est la marge pour un bouchon ou un quai occupé.
:::

:::piege ref=K18 kp=LOG-103.C5:tenir confiance=oui titre="En avance devant la grille"
Le chauffeur coupe le moteur. Personne dans la cour.
--- apres ---
**Arriver trop tôt coûte aussi du temps.** L'attente décale tous les clients suivants. On l'écrit dans le plan, comme un arrêt.
:::

:::carte ref=K19 kp=LOG-103.C5:tenir titre="Remplir les camions"
Les palettes sont alignées, client par client.
:::

:::carte ref=K20 kp=LOG-103.C5:tenir titre="Vingt-cinq minutes de trop"
Le tableur affiche la durée en rouge. Le départ est dans une heure.
:::

:::recap refs=P3,K17/1 kp=LOG-103.C5:tenir titre="Compter le temps"
:::

## Route, rail ou mer {#S5}

:::estompe ref=K21 kp=LOG-103.C5:modes montrer=0 titre="Trois devis, un envoi"
**L'idée** : ajoute au transport ce que coûtent les jours.
--- etape but="Le total d'un mode" ---
Deux morceaux : la facture, puis les jours.
--- etape but="La comparaison" ---
Refais le même calcul pour les deux autres.
--- etape but="Une autre marchandise" ---
Garde les factures, change seulement le prix du jour.
:::

:::carte ref=K22 kp=LOG-103.C5:modes titre="De gare à gare"
Le devis du train est court et très lisible.
:::

:::exemple ref=K23/3 kp=LOG-103.C5:modes pourquoi_apres=1 titre="25 tonnes sur 1 200 km"
Ce mode émet 10 grammes de CO2 pour une tonne sur un km. Le nombre est inventé.
--- etape but="En grammes" ---
$10 \times 25 \times 1\,200 = 300\,000$ grammes.
--- etape but="En kilos" ---
$300\,000 \div 1\,000 = 300$ kg. Pour un vrai envoi, on prend un facteur publié et on cite sa source.
:::

:::piege ref=K24 kp=LOG-103.C5:modes confiance=oui titre="Trente jours en moyenne"
Le chiffre est juste. Ton étagère, elle, attend une date.
--- apres ---
**Un délai a une moyenne et des écarts.** Plus il varie, plus il faut garder de stock d'avance. Ce stock fait partie du coût du mode.
:::

:::classer ref=K25 kp=LOG-103.C5:modes titre="Trois demandes ce matin"
Avant de calculer, élimine ce qui ne convient pas.
:::

:::carte ref=K26 kp=LOG-103.C5:modes titre="Le prix de la vitesse"
Payer plus pour arriver plus tôt : jusqu'où ?
:::

:::recap refs=P4,K23/1 kp=LOG-103.C5:modes titre="Coût et émissions"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-103.C5:ameliorer titre="Une carte et un crayon"
On pousse la feuille vers toi. On regarde ta méthode, plus que ton dessin.
--- apres ---
**Une première version, une mesure, une correction.** Dis les trois à voix haute, et ajoute ce que tu demanderais au chauffeur.
:::

:::predire ref=K28 kp=LOG-103.C5:tenir titre="« À 9 h précises »"
Le commercial a presque déjà promis.
--- apres ---
**Entre oui et non, il y a un prix.** Montre ce que coûte cet horaire, puis une solution moins chère.
:::

:::carte ref=K29 kp=LOG-103.C5:tenir titre="« Est-ce que ça tient ? »"
On te laisse une minute et un bout de papier.
:::

:::carte ref=K30 kp=LOG-103.C5:modes titre="« On passe tout par la mer »"
Le directeur a l'air décidé. Il attend un calcul.
:::

:::recap refs=K17/2 kp=LOG-103.C5:tenir titre="Avant de partir"
:::
