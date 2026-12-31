## Une machine, trois clients {#S1}

:::mission ref=K01 kp=LOG-202.C2:courte retour=S2 titre="Le gros travail d'abord ?"
Trois clients attendent devant la même imprimante. Le premier a un catalogue entier. Le deuxième, une affichette.
--- apres ---
**L'ordre ne coûte rien, et il change tout.** Pas une heure de travail en plus, pas une machine de plus. Reste à savoir ce que l'on veut améliorer : la moyenne, le pire retard, ou l'argent. Chaque réponse a sa règle.
:::

:::predire ref=K02 kp=LOG-202.C2:date titre="Le pire retard"
Un seul client très en retard fait plus de bruit que dix clients un peu en retard.
--- apres ---
**La règle des dates promises ignore les durées.** Cela paraît imprudent, et c'est pourtant exact. À la fin du chapitre, tu sauras le prouver en échangeant deux tâches, sans un seul calcul compliqué.
:::

## La plus courte d'abord {#S2}

:::estompe ref=K03 kp=LOG-202.C2:courte montrer=0 titre="Quatre tâches à ranger"
**L'idée** : une heure de fin, c'est tout ce qui est passé avant, plus soi-même.
--- etape but="Une fin" ---
Range d'abord. Puis additionne jusqu'à la troisième.
--- etape but="La moyenne" ---
Quatre clients, quatre heures de fin. La dernière est connue d'avance.
--- etape but="La comparaison" ---
Même calcul, mais dans l'ordre où elles sont arrivées.
:::

:::piege ref=K04 kp=LOG-202.C2:courte confiance=oui titre="Dix heures, c'est dix heures"
Il pose sa calculatrice, content. L'addition est juste, on ne peut pas dire le contraire.
--- apres ---
**La fin de la journée n'intéresse que le dernier client.** Une addition juste peut répondre à une question que personne n'a posée.
:::

:::exemple ref=K05/3 kp=LOG-202.C2:courte pourquoi_apres=1 titre="Neuf heures, une heure, trois heures"
Trois tâches, dans le désordre. La plus longue s'est présentée la première, bien sûr.
--- etape but="Ranger, puis additionner" ---
$1$, puis $1 + 3 = 4$, puis $4 + 9 = 13$.
--- etape but="La moyenne" ---
$(1 + 4 + 13) \div 3 = 6$ heures. La première durée compte trois fois dans la somme, la deuxième deux fois, la dernière une fois. On met donc la plus petite là où elle compte le plus.
:::

:::carte ref=K06 kp=LOG-202.C2:courte titre="Celui que l'on oublie"
La moyenne est au plus bas. Tout le monde applaudit, sauf une personne, assise au fond.
:::

:::predire ref=K07 kp=LOG-202.C2:courte titre="Moins de dix articles"
Un seul yaourt à la main, derrière un chariot rempli pour l'hiver.
--- apres ---
**La règle est partout, sans son nom.** Urgences légères, petites impressions, petits colis. On la suit chaque fois que l'on dit « vas-y, tu n'as que ça ».
:::

:::carte ref=K08 kp=LOG-202.C2:courte titre="Moins de monde dans l'atelier"
Quatre clients, dix heures. Combien sont assis là, à un moment pris au hasard ?
:::

:::recap refs=P1,K05/1 kp=LOG-202.C2:courte titre="Ranger, additionner, partager"
:::

## La date promise d'abord {#S3}

:::carte ref=K09 kp=LOG-202.C2:date lire=def-retard titre="Le pire des trois"
Trois commandes, trois promesses. Une seule fera sonner le téléphone.
:::

:::estompe ref=K10 kp=LOG-202.C2:date montrer=0 titre="Tout le monde à l'heure"
**L'idée** : oublie les durées pour ranger. Ne t'en sers que pour calculer les fins.
--- etape but="Le premier" ---
Une seule chose à regarder : la date.
--- etape but="Une fin" ---
B, puis A, puis D. Additionne.
--- etape but="L'autre règle" ---
Change l'ordre, et regarde ce qui arrive à A.
:::

:::piege ref=K11 kp=LOG-202.C2:date confiance=oui titre="Le moins de retards"
Il a retenu la règle, et presque retenu ce qu'elle fait. Presque.
--- apres ---
**Avant de choisir une règle, nomme ce que tu veux réduire.** Le pire retard, le nombre de retards et l'attente moyenne sont trois souhaits différents. Ils donnent trois ordres différents.
:::

:::exemple ref=K12/3 kp=LOG-202.C2:date pourquoi_apres=1 titre="Deux, cinq et six heures"
Les tâches sont déjà rangées par date. Il ne reste qu'à regarder l'horloge.
--- etape but="Les fins" ---
$2$, puis $2 + 5 = 7$, puis $7 + 6 = 13$.
--- etape but="Les retards" ---
2 pour une promesse à 4 : à l'heure. 7 au lieu de 6 : 1 heure. 13 au lieu de 9 : 4 heures. Le pire retard vaut 4, et aucun autre ordre ne donnera moins.
:::

:::carte ref=K13 kp=LOG-202.C2:date titre="Un mot décide de la règle"
Dix lignes de code. Neuf calculent, une seule réfléchit.
:::

:::carte ref=K14 kp=LOG-202.C2:date titre="Celle qui bouche le passage"
Elle sera en retard, quoi que l'on fasse. Reste à choisir qui l'accompagne.
:::

:::recap refs=P2,K12/1 kp=LOG-202.C2:date titre="Le pire retard"
:::

## Échanger deux voisines {#S4}

:::predire ref=K15 kp=LOG-202.C2:echange titre="Deux places dans la file"
Deux personnes, côte à côte dans une longue file, changent de place sans rien dire.
--- apres ---
**Un échange de voisines ne dérange qu'elles.** On peut donc juger un ordre de cent tâches en n'en regardant que deux. Toute la preuve repose là-dessus.
:::

:::estompe ref=K16 kp=LOG-202.C2:echange montrer=0 titre="Sept heures, quatre heures"
**L'idée** : compare seulement les deux heures de fin, avant et après.
--- etape but="Avant" ---
La longue passe la première. Il est déjà 10 heures.
--- etape but="Après" ---
La courte passe la première. L'autre finit à la même heure qu'avant.
--- etape but="La différence" ---
Regarde d'où elle vient. Aurait-elle changé, s'il avait été midi ?
:::

:::exemple ref=K17/3 kp=LOG-202.C2:echange pourquoi_apres=1 titre="Quand attendre coûte cher"
A dure 3 heures, et son client perd 60 € par heure. B dure 2 heures, et le sien perd 90 €.
--- etape but="A puis B" ---
A attend 3 heures, B attend 5 heures : $3 \times 60 + 5 \times 90 = 630$ €.
--- etape but="L'autre ordre" ---
B puis A : $2 \times 90 + 5 \times 60 = 480$ €. B coûte 45 € par heure de machine, A seulement 20 €. Le plus grand rapport passe d'abord, et l'échange le prouve encore.
:::

:::manipuler ref=K18 kp=LOG-202.C2:echange modele=fonction famille=affine m=5 p=0 x=1 x_min=0 x_max=20 x_pas=1 y_min=0 y_max=100 niveau=60 nom_x="minutes de la tâche" nom_y="minutes d'attente" sans=formule masquer=antecedent titre="Cinq personnes derrière"
Allonge la tâche, minute par minute. Regarde ce que chacune d'elles distribue.
:::

:::carte ref=K19 kp=LOG-202.C2:echange titre="La preuve, en quatre phrases"
Une preuve complète tient sur un ticket de métro. Encore faut-il le lire dans le bon sens.
:::

:::piege ref=K20 kp=LOG-202.C2:echange confiance=oui titre="Le client le plus cher"
Cent euros par heure contre quarante. La décision a l'air déjà prise.
--- apres ---
**Compare ce que chaque heure de machine libère.** Une petite tâche moyenne peut passer devant une grosse tâche chère. C'est le même réflexe que le prix au kilo.
:::

:::recap refs=P3,K17/1 kp=LOG-202.C2:echange titre="Ce que coûte un ordre"
:::

## Deux machines à la suite {#S5}

:::predire ref=K21 kp=LOG-202.C2:deux titre="Laver, puis sécher"
Deux paniers de linge, une machine à laver, un séchoir. Et une envie de finir avant le film.
--- apres ---
**Avec deux machines, l'ennemi est l'attente de la seconde.** On commence par ce qui sort vite de la première. La règle d'une seule machine ne suffit plus.
:::

:::estompe ref=K22 kp=LOG-202.C2:deux montrer=0 titre="A, puis C, puis B"
**L'idée** : la machine 2 commence une pièce quand elle est libre, **et** quand la pièce est arrivée.
--- etape but="La première machine" ---
Elle ne s'arrête jamais. Une simple addition.
--- etape but="La seconde machine" ---
A la libère à 9 heures. C l'attend depuis 6 heures.
--- etape but="La fin" ---
Compare encore les deux moments, puis prends le plus tard.
:::

:::carte ref=K23 kp=LOG-202.C2:deux lire=met-johnson titre="Tête ou queue"
Une feuille avec six durées. On entoure la plus petite, et on regarde dans quelle colonne elle est.
:::

:::exemple ref=K24/3 kp=LOG-202.C2:deux pourquoi_apres=1 titre="Quatre et six, trois et cinq"
Deux pièces, deux machines, et un croisement au milieu.
--- etape but="Quand B peut-elle entrer ?" ---
B sort de la machine 1 à $4 + 3 = 7$. A quitte la machine 2 à $4 + 6 = 10$. Il faut attendre 10.
--- etape but="La fin" ---
$10 + 5 = 15$ heures. B a patienté trois heures entre les deux machines. Pour ne pas la faire attendre, on aurait pu la lancer plus tard : c'est le chapitre d'avant qui revient.
:::

:::piege ref=K25 kp=LOG-202.C2:deux confiance=oui titre="Il essaiera tout"
Vingt tâches, un ordinateur neuf, et une confiance entière.
--- apres ---
**Une bonne règle vaut mieux qu'une machine rapide.** Et quand il n'y a pas de règle exacte, on accepte un bon ordre trouvé en une minute, plutôt que le meilleur trouvé après la retraite.
:::

:::carte ref=K26 kp=LOG-202.C2:deux titre="Cinq tâches seulement"
Cinq cartes sur la table. Combien de façons de les aligner ?
:::

:::recap refs=P4,K24/1 kp=LOG-202.C2:deux titre="Le plus tard des deux"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-202.C2:courte titre="« Sans embaucher ni investir »"
Il croise les bras. Beaucoup ont répondu avant toi par « il faudrait plus de moyens ».
--- apres ---
**Propose une règle, sa limite et un essai.** La limite montre que tu as pensé à celui qui attend le plus. L'essai montre que tu ne crois pas tout savoir.
:::

:::carte ref=K28 kp=LOG-202.C2:date titre="« La plus en retard »"
Une seule commande décide de la facture. Laquelle, on ne le sait pas encore.
:::

:::piege ref=K29 kp=LOG-202.C2:echange confiance=oui titre="« Pourquoi la meilleure ? »"
Elle a fait des études de maths. Elle attend un raisonnement, et elle a tout son temps.
--- apres ---
**Une preuve courte se dit à voix haute.** Répète celle-ci deux fois devant un mur. Peu de candidats savent expliquer pourquoi leur règle marche.
:::

:::carte ref=K30 kp=LOG-202.C2:deux titre="« Et avec dix machines ? »"
La vraie usine entre dans la pièce. Elle est plus bruyante que celle du cours.
:::

:::recap refs=K24/2 kp=LOG-202.C2:deux titre="Deux machines, encore"
:::
