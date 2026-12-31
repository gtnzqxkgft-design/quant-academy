## Une clé et un code {#S1}

:::mission ref=K01 kp=IA-506.C1:apport retour=S2 titre="Une clé et un code"
Le coffre est ouvert. Ana et Bob te demandent de partager.
--- apres ---
**« Sans moi, rien » ne suffit pas à fixer une part.** Chacun peut le dire, et les demandes dépassent le total. On regarde donc ce que chacun ajoute, dans tous les ordres d'arrivée, puis on fait la moyenne.
:::

:::predire ref=K02 kp=IA-506.C1:liees titre="Le loyer que personne ne lit"
Un client conteste son refus. L'explication tient sur une page.
--- apres ---
**Une part dépend du modèle, et aussi d'un choix de calcul.** Pour cacher le revenu, il faut mettre quelque chose à la place. Si on le devine d'après le loyer, le loyer compte.
:::

## Ce que chacun ajoute {#S2}

:::exemple ref=K03/3 kp=IA-506.C1:apport pourquoi_apres=1 titre="L'apport de Bob"
Ana seule : 30. Avec Bob : 42. Avec Chloé en plus : 100.
--- etape but="Avant et après" ---
Avant Bob, l'équipe rapporte 30. Après son arrivée, 42.
--- etape but="La différence" ---
$42 - 30 = 12$. Les 100 ne servent pas ici : Chloé n'est pas encore arrivée.
:::

:::carte ref=K04 kp=IA-506.C1:apport lire=def-apport titre="10, puis 40"
Le même Bob, le même jour.
:::

:::estompe ref=K07 kp=IA-506.C1:apport montrer=0 titre="Deux ordres, un total"
**L'idée** : on fait entrer les gens un par un, puis on recommence dans l'autre sens.
--- etape but="Ana ouvre la porte" ---
Bob trouve déjà quelqu'un.
--- etape but="Bob ouvre la porte" ---
Cette fois, c'est Ana qui complète.
--- etape but="Les deux sommes" ---
Une addition par ordre.
:::

:::carte ref=K05 kp=IA-506.C1:apport titre="Cinq personnes à la porte"
La porte est étroite : une seule passe à la fois.
:::

:::carte ref=K06 kp=IA-506.C1:apport titre="Les apports, en code"
Huit équipes possibles, équipe vide comprise. Une liste suffit.
:::

:::piege ref=K08 kp=IA-506.C1:apport confiance=oui titre="« 40 et 40 font 80 »"
Le calcul tient sur un ticket de caisse.
--- apres ---
**Deux pertes mesurées séparément ne s'additionnent pas.** Quelle mesure manque ? Celle de l'équipe où les deux sont absents.
:::

:::recap refs=P1,K03/1 kp=IA-506.C1:apport titre="L'apport"
:::

## La moyenne des ordres {#S3}

:::predire ref=K09 kp=IA-506.C1:shapley titre="Quel ordre choisir ?"
Ana préfère l'ordre où elle arrive la dernière. Bob aussi, pour lui.
--- apres ---
**La valeur de Shapley est la moyenne des apports d'un joueur sur tous les ordres d'arrivée.** Aucun ordre n'est favorisé.
:::

:::exemple ref=K10/3 kp=IA-506.C1:shapley pourquoi_apres=2 titre="La part d'Ana"
Ana seule : 40. Bob seul : 20. Ensemble : 100.
--- etape but="Ana en première" ---
Elle apporte 40.
--- etape but="Ana en seconde" ---
Bob est là : $100 - 20 = 80$.
--- etape but="La moyenne" ---
$(40 + 80) / 2 = 60$. Bob reçoit les 40 restants.
:::

:::carte ref=K11 kp=IA-506.C1:shapley titre="La recette"
Elle marche pour trois joueurs comme pour dix.
:::

:::estompe ref=K12 kp=IA-506.C1:shapley montrer=0 titre="Trois parts, à la main"
**L'idée** : six ordres, mais seulement quatre situations pour chaque personne.
--- etape but="Ana arrive la dernière" ---
Deux personnes l'attendent.
--- etape but="La part d'Ana" ---
Certaines situations reviennent dans deux ordres.
--- etape but="La part de Bob" ---
Mêmes poids, autres nombres.
--- etape but="La part de Chloé" ---
Que sais-tu de la somme des trois parts ?
:::

:::carte ref=K13 kp=IA-506.C1:shapley lire=def-shapley titre="La part, en code"
Six ordres écrits en dur, une boucle.
:::

:::carte ref=K14 kp=IA-506.C1:shapley titre="Trente variables"
Tu lances le calcul exact ce soir. Quand rentres-tu ?
:::

:::piege ref=K15 kp=IA-506.C1:shapley confiance=oui titre="« S'il part, on perd sa part »"
Bob a donné sa démission.
--- apres ---
**La part répond à « comment partager ? », la perte à « et s'il partait ? ».** Laquelle des deux questions te pose-t-on ?
:::

:::recap refs=P2,K10/1 kp=IA-506.C1:shapley titre="La moyenne des ordres"
:::

## D'une équipe à un modèle {#S4}

:::predire ref=K16 kp=IA-506.C1:modele titre="Combien à partager ?"
Les joueurs sont maintenant les variables : revenu, dettes, ancienneté.
--- apres ---
**L'équipe vide vaut la réponse de référence.** Ici, c'est la moyenne des réponses sur les clients. Si l'on comparait à un seul client, ce serait la réponse donnée à celui-là. Les parts s'additionnent jusqu'à l'écart avec cette référence.
:::

:::exemple ref=K17/3 kp=IA-506.C1:modele pourquoi_apres=1 titre="La part du revenu"
Coefficient 4. Revenu du client : 32. Revenu moyen : 27.
--- etape but="L'écart à la moyenne" ---
$32 - 27 = 5$ milliers d'euros.
--- etape but="En points" ---
$4 \times 5 = 20$. Un client au revenu moyen aurait une part nulle, même avec ce coefficient.
:::

:::manipuler ref=K18 kp=IA-506.C1:modele modele=fonction famille=affine m=0.5 p=-12 x=10 x_min=0 x_max=80 x_pas=1 y_min=-20 y_max=30 niveau=10 nom_x="revenu (milliers)" nom_y="part (points)" sans=formule,racines masquer=antecedent titre="Déplace le revenu"
Fais varier le revenu. Où la part atteint-elle la ligne ?
--- apres ---
**La part change de signe à la moyenne.** Au-dessous, le même coefficient positif retire des points.
:::

:::estompe ref=K19 kp=IA-506.C1:modele montrer=0 titre="Pourquoi l'ordre ne compte plus"
**L'idée** : on découvre les données une par une, comme on faisait entrer les joueurs.
--- etape but="Tout est caché" ---
Le point de départ.
--- etape but="On découvre x" ---
L'autre variable reste à sa moyenne.
--- etape but="L'autre ordre" ---
Compare juste avant et juste après.
--- etape but="La comparaison" ---
Deux apports de la même variable.
:::

:::carte ref=K20 kp=IA-506.C1:modele lire=def-absence titre="Quand les variables se multiplient"
Une somme était facile. Voici un produit.
:::

:::piege ref=K21 kp=IA-506.C1:modele confiance=oui titre="+12 ou −6 ?"
Deux rapports sur le même bureau, le même jour.
--- apres ---
**Une part sans sa référence ne se lit pas.** Que faut-il écrire à côté de chaque graphique ? À qui l'on compare.
:::

:::recap refs=P3,K17/1 kp=IA-506.C1:modele titre="La part d'une variable"
:::

## Quand deux variables sont liées {#S5}

:::predire ref=K22 kp=IA-506.C1:liees titre="Six pièces, 20 m²"
Le modèle estime un loyer. On lui cache la surface.
--- apres ---
**Il y a deux façons de remplir.** Au hasard, sans regarder le reste : on crée des cas impossibles. D'après ce que l'on connaît : les cas sont réalistes, mais les variables liées se partagent le mérite.
:::

:::exemple ref=K23/3 kp=IA-506.C1:liees pourquoi_apres=2 titre="Une part sans être lue"
Le modèle calcule $8x$. Le client a $x = 5$. Son $y$ fait prévoir $x = 3$.
--- etape but="y arrive le premier" ---
La réponse prévue passe de 0 à $8 \times 3 = 24$.
--- etape but="y arrive le second" ---
$x$ est déjà connu. $y$ n'apporte rien : 0.
--- etape but="La moyenne" ---
$(24 + 0) / 2 = 12$, pour une variable absente de la formule.
:::

:::estompe ref=K24 kp=IA-506.C1:liees montrer=0 titre="Une copie, deux réponses"
**L'idée** : le même modèle, le même client, deux façons de remplir.
--- etape but="Au hasard" ---
On ne se sert pas de y.
--- etape but="D'après y" ---
On se sert de y.
--- etape but="La part de la copie" ---
Deux ordres, une moyenne.
--- etape but="Ce qu'elle veut dire" ---
Regarde la formule du modèle.
:::

:::carte ref=K25 kp=IA-506.C1:liees lire=prop-copie titre="Le lien, en code"
Fais varier `p`, et regarde le mérite changer de main.
:::

:::piege ref=K26 kp=IA-506.C1:liees confiance=oui titre="« Le seul partage possible »"
Une présentation inventée.
--- apres ---
**Un théorème ne choisit pas la question à ta place.** Que faut-il ajouter au rapport ? La référence, et la façon de remplir : ce sont elles qui fixent le jeu.
:::

:::recap refs=P4,K23/1 kp=IA-506.C1:liees titre="Les variables liées"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-506.C1:apport titre="« Retirez-les une par une »"
Elle attend, le stylo levé.
--- apres ---
Donne un cas en deux phrases : **« Deux thermomètres identiques. J'en retire un, je réentraîne, rien ne change ; j'en conclus à tort que la température ne sert pas. »**
:::

:::carte ref=K29 kp=IA-506.C1:modele titre="« Refaites la note »"
Trois barres sur un graphique, et un seul repère.
:::

:::predire ref=K28 kp=IA-506.C1:shapley titre="« Expliquez-la à un client »"
Il n'a pas fait de mathématiques depuis le lycée.
--- apres ---
Garde un exemple court : **une clé, un code, un coffre.** Il montre à la fois l'ordre d'arrivée et la moyenne.
:::

:::carte ref=K30 kp=IA-506.C1:liees titre="« C'est un bogue ? »"
Le rapport part chez le client dans une heure.
:::

:::recap refs=K10/2,K17/2 kp=IA-506.C1:shapley titre="Avant de partir"
:::
