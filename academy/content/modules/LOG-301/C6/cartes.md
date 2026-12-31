## Cinq minutes avant le départ {#S1}

:::mission ref=K01 kp=LOG-301.C6:regle retour=S2 titre="Les moteurs tournent"
Six heures moins cinq. Les chauffeurs ont leur café à la main. Ils attendent une feuille, pas une preuve.
--- apres ---
**Une réponse correcte à l'heure bat une réponse idéale en retard.** On peut pourtant être rapide et sérieux à la fois : une règle simple donne le plan, et une borne dit ce qu'il vaut. C'est ainsi que travaillent la plupart des outils de tournées.
:::

:::predire ref=K02 kp=LOG-301.C6:echange titre="Un nœud dans la ligne"
Tu traces la tournée au feutre. À un endroit, le feutre repasse sur lui-même.
--- apres ---
**L'œil trouve ce que le calcul met longtemps à chercher.** Dessine toujours une tournée avant de la discuter. Les croisements sautent aux yeux, et les chauffeurs savent les défaire.
:::

## Une règle simple {#S2}

:::estompe ref=K03 kp=LOG-301.C6:regle montrer=0 titre="Toujours au plus près"
**L'idée** : la règle ne regarde jamais plus loin que le prochain arrêt.
--- etape but="Deux arrêts faciles" ---
Attention au point de départ de chaque trajet.
--- etape but="Le troisième" ---
Ceux qui restent : C, D et E.
--- etape but="La boucle entière" ---
Il faut encore rentrer.
:::

:::piege ref=K04 kp=LOG-301.C6:regle confiance=oui titre="Le plus court, à chaque pas"
Son raisonnement tient en deux phrases. La seconde a l'air de découler de la première.
--- apres ---
**Bien choisir chaque pas n'est pas bien choisir le chemin.** Une règle de ce genre s'appelle **gloutonne**. Tu en connais déjà une, au chapitre 4 : la case la moins chère. Même force, même faiblesse.
:::

:::exemple ref=K05/3 kp=LOG-301.C6:regle pourquoi_apres=1 titre="Quarante arrêts, sans effort"
La règle compare 40 distances, puis 39, puis 38.
--- etape but="La somme" ---
$40 \times 41 \div 2 = 820$ comparaisons.
--- etape but="Et l'exact ?" ---
Le nombre d'ordres de 40 arrêts s'écrit avec 48 chiffres. Doubler le nombre d'arrêts multiplie le travail de la règle par quatre environ. Pour l'énumération, il n'y a même plus de mot.
:::

:::carte ref=K06 kp=LOG-301.C6:regle lire=def-heuristique titre="Un mot savant pour une idée simple"
Tu l'entendras en entretien. Il vaut mieux savoir ce qu'il promet, et ce qu'il ne promet pas.
:::

:::predire ref=K07 kp=LOG-301.C6:regle titre="Six départs"
Le programme tourne en un clin d'œil. Alors tu le lances encore, d'ailleurs, puis encore.
--- apres ---
**Quand une règle est rapide, lance-la plusieurs fois.** Change le départ, l'ordre des ex æquo, un petit détail. Puis garde le meilleur résultat. C'est l'amélioration la moins chère qui existe.
:::

:::carte ref=K08 kp=LOG-301.C6:regle titre="Le jour où tout va mal"
Cent jours d'essais, deux nombres. La salle n'a que trente secondes à te donner.
:::

:::recap refs=P1,K05/1 kp=LOG-301.C6:regle titre="Au plus près, puis retour"
:::

## Améliorer par échanges {#S3}

:::carte ref=K09 kp=LOG-301.C6:echange lire=def-echange titre="Retourner un morceau"
Prends la fin de la tournée, et parcours-la dans l'autre sens. C'est tout.
:::

:::estompe ref=K10 kp=LOG-301.C6:echange montrer=0 titre="Quatre trajets à regarder"
**L'idée** : l'intérieur du morceau ne change pas de longueur.
--- etape but="Ce qui disparaît" ---
L'entrée et la sortie du morceau.
--- etape but="Ce qui apparaît" ---
La nouvelle entrée, la nouvelle sortie.
--- etape but="Le bilan" ---
Pars de 30.
:::

:::piege ref=K11 kp=LOG-301.C6:echange confiance=oui titre="J'ai tout essayé"
Il a passé la matinée dessus. Sa feuille est couverte de petites croix.
--- apres ---
**« Rien de mieux autour » n'est pas « rien de mieux ».** Demande toujours : autour de quoi ? Un plan, une carrière ou un prix peuvent être bloqués ainsi, à deux pas d'une solution bien meilleure.
:::

:::exemple ref=K12/3 kp=LOG-301.C6:echange pourquoi_apres=1 titre="Sept kilomètres d'un coup"
On retire 20 et 15 km. On ajoute 12 et 16 km.
--- etape but="Retirés, ajoutés" ---
35 d'un côté, 28 de l'autre.
--- etape but="Le gain" ---
$35 - 28 = 7$ km. L'un des trajets ajoutés, 16 km, est plus long qu'un des trajets retirés, 15 km. Comme pour les boucles du chapitre 4, seul le total compte.
:::

:::carte ref=K13 kp=LOG-301.C6:echange titre="Le gain, en Python"
Six lignes. Une seule difficulté : qui se retrouve à côté de qui, après le retournement ?
:::

:::predire ref=K14 kp=LOG-301.C6:echange titre="Un pas en arrière"
Le programme avait 26 km. Il accepte une tournée à 28, sans hésiter. Tu regardes l'écran, surpris.
--- apres ---
**Accepter de perdre un peu, au bon moment, c'est une méthode.** On note toujours le meilleur plan rencontré, pour ne pas le perdre en route. Puis on explore plus loin.
:::

:::recap refs=P2,K12/1 kp=LOG-301.C6:echange titre="Quatre trajets, un gain"
:::

## Remplir des camions {#S4}

:::predire ref=K15 kp=LOG-301.C6:camion titre="Le quai déborde"
Des palettes hautes, des cartons, une caisse énorme au milieu du passage. Le premier camion ouvre ses portes.
--- apres ---
**Place d'abord ce qui a le moins de choix.** Une réunion à dix personnes avant un appel à deux. Le cours le plus rare avant le plus fréquent. La règle marche bien au-delà des camions.
:::

:::estompe ref=K16 kp=LOG-301.C6:camion montrer=0 titre="Un tri, un camion de moins"
**L'idée** : la même règle, avec un autre ordre de départ.
--- etape but="Comme ils arrivent" ---
4, puis 5, puis 6, puis 5.
--- etape but="Du plus gros au plus petit" ---
6, puis 5, puis 5, puis 4.
--- etape but="Peut-on faire mieux ?" ---
Compte les tonnes.
:::

:::exemple ref=K17/3 kp=LOG-301.C6:camion pourquoi_apres=1 titre="Cinquante-huit palettes"
Des camions de 12.
--- etape but="La division" ---
$58 \div 12$ vaut un peu plus de 4,8.
--- etape but="Vers le haut" ---
Quatre camions en prennent 48. Il en reste 10, donc **5** camions au moins. Il en faudra peut-être 6, si les colis se rangent mal. La borne dit « pas moins », elle ne dit pas « exactement ».
:::

:::carte ref=K18 kp=LOG-301.C6:camion titre="Cinq et cinq"
Deux nombres identiques, trouvés de deux façons différentes. Ce n'est pas un hasard à ignorer.
:::

:::carte ref=K19 kp=LOG-301.C6:camion lire=prop-camions titre="La recette du quai"
Elle s'affiche au mur, à côté de la porte. Encore faut-il la suivre dans l'ordre.
:::

:::piege ref=K20 kp=LOG-301.C6:camion confiance=oui titre="Trente pour cent de vide"
Il montre la photo d'une remorque. On voit bien le vide, tout au fond.
--- apres ---
**Avant d'accuser la règle, calcule ce qui était possible.** Parfois, le vide vient des colis, des délais ou du camion choisi. On ne corrige pas cela en chargeant autrement.
:::

:::recap refs=P3,K17/1 kp=LOG-301.C6:camion titre="Au moins combien ?"
:::

## Assez bon ? {#S5}

:::predire ref=K21 kp=LOG-301.C6:assez titre="Vingt-quatre cents"
Pas d'ordinateur. Une liste d'aliments, des prix, un crayon, beaucoup de patience.
--- apres ---
**Une bonne règle, bien suivie, arrive souvent tout près.** Il ne le savait pas : personne ne pouvait le lui dire. Le vrai progrès, c'est de pouvoir mesurer l'écart.
:::

:::estompe ref=K22 kp=LOG-301.C6:assez montrer=0 titre="Une borne pour la tournée"
**L'idée** : chaque point est touché par deux trajets. Au mieux, ce sont ses deux plus courts.
--- etape but="Le point C" ---
Il est loin de tout.
--- etape but="La borne" ---
Le total des six sommes fait 42.
--- etape but="Et notre tournée ?" ---
24 km, comparés à la borne.
:::

:::carte ref=K23 kp=LOG-301.C6:assez titre="Un pour cent, vraiment ?"
Deux feuilles sur la table. Les chauffeurs en regardent une avec soulagement.
:::

:::exemple ref=K24/3 kp=LOG-301.C6:assez pourquoi_apres=1 titre="Huit pour cent, au plus"
La règle donne 200. La borne est de 184.
--- etape but="La différence" ---
$200 - 184 = 16$.
--- etape but="En pour cent du plan" ---
$16 \div 200 = 8\ \%$. On n'est donc pas à plus de 8 % du meilleur. Avant de chercher mieux, demande ce que valent ces 8 % en euros, et compare au temps qu'il faudrait y passer.
:::

:::piege ref=K25 kp=LOG-301.C6:assez confiance=oui titre="Trop de kilomètres"
Il a entouré le chiffre en rouge. Il s'apprête à envoyer un message à toute l'équipe.
--- apres ---
**La borne n'est pas un rival, c'est un repère.** Personne ne l'a jamais parcourue. Pour savoir ce que l'on perd vraiment, il faut un meilleur plan, pas une meilleure borne.
:::

:::manipuler ref=K26 kp=LOG-301.C6:assez modele=fonction famille=exponentielle u0=32 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=34 niveau=2 nom_x="minutes de calcul" nom_y="km en trop" sans=formule masquer=antecedent titre="Encore une minute ?"
Laisse tourner le programme, une minute de plus à chaque fois. Regarde ce que chaque minute rapporte.
:::

:::recap refs=P4,K24/1 kp=LOG-301.C6:assez titre="L'écart à la borne"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-301.C6:regle titre="« Une règle, sérieusement ? »"
La question est posée avec un petit sourire. Tu as deux bonnes raisons à donner.
--- apres ---
**Défends la règle par ses qualités, pas par la paresse.** Vitesse, clarté, solidité. Puis ajoute que tu sais la mesurer : c'est ce qui fait la différence.
:::

:::carte ref=K28 kp=LOG-301.C6:echange titre="« La tournée d'un chauffeur »"
Une photocopie un peu tachée. Des croix, des flèches, et l'écriture de quelqu'un qui connaît la route.
:::

:::piege ref=K29 kp=LOG-301.C6:camion confiance=oui titre="« Soixante-dix pour cent »"
Le chiffre est donné comme un reproche. On voudrait un coupable.
--- apres ---
**Commence par ce qui est possible.** Un minimum calculé en une minute change la conversation : on passe de « qui a mal fait ? » à « que peut-on changer ? ».
:::

:::carte ref=K30 kp=LOG-301.C6:assez titre="« Elle est bonne, votre règle ? »"
Dernière question du module. Elle revient dans tous les métiers où l'on décide vite.
:::

:::recap refs=K24/2 kp=LOG-301.C6:assez titre="Encore un écart"
:::
