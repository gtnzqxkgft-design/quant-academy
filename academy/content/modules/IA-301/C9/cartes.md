## Trois cents pièces {#S1}

:::mission ref=K01 kp=IA-301.C9:groupes retour=S2 titre="Trois cents pièces"
Un sac renversé sur une table. Aucune étiquette.
--- apres ---
**On peut apprendre sans réponse.** On regroupe ce qui se ressemble, et l'ordre apparaît. La machine fait la même chose avec des clients, des images ou des journées de Bourse.
:::

:::predire ref=K02 kp=IA-301.C9:acp titre="L'ombre d'un vélo"
Trois dimensions, un mur plat. On perd forcément quelque chose.
--- apres ---
**Une bonne ombre garde le plus d'étalement possible.** Résumer un tableau de cent colonnes, c'est chercher sa meilleure ombre.
:::

## Faire des groupes {#S2}

:::exemple ref=K03/3 kp=IA-301.C9:groupes pourquoi_apres=1 titre="Le centre d'un groupe"
Points : 1, 2 et 9.
--- etape but="La moyenne" ---
$12 / 3 = 4$.
--- etape but="Ce que cela implique" ---
Le centre n'est sur aucun point. Et le 9 l'a tiré vers lui : un point très éloigné peut déplacer tout un centre.
:::

:::manipuler modele=fonction famille=trinome ref=K04 kp=IA-301.C9:groupes titre="Le meilleur centre" a=3 b=-30 c=101 x=1 x_min=0 x_max=10 x_pas=0.5 y_min=0 y_max=110 nom_x="position du centre" nom_y="total des carrés" sans=racines,delta,formule masquer=sommet
Fais glisser le centre entre les points 2, 4 et 9. Où le total est-il le plus bas ?
--- apres ---
**La moyenne est le point qui rend ce total le plus petit.** C'est pour cela que l'algorithme y place ses centres.
:::

:::estompe ref=K05 kp=IA-301.C9:groupes montrer=0 figure=ligne titre="Deux tours, à la main"
**L'idée** : ranger, puis déplacer.
--- etape but="Ranger" ---
Chaque point choisit le centre le plus proche.
--- etape but="Déplacer" ---
Le centre va à la moyenne des siens.
--- etape but="Ranger encore" ---
Les centres ont bougé : quelqu'un change-t-il d'avis ?
:::

:::carte ref=K06 kp=IA-301.C9:groupes titre="Le plus proche"
Une distance n'a pas de signe.
:::

:::carte ref=K08 kp=IA-301.C9:groupes lire=def-kmoyennes titre="Dans quel ordre ?"
Quatre gestes, dont deux qui se répètent.
:::

:::piege ref=K07 kp=IA-301.C9:groupes confiance=oui titre="« Il est cassé »"
Deux lancements, deux réponses.
--- apres ---
Comment choisir le meilleur des vingt ? **Celui dont l'inertie est la plus basse.** C'est le sujet de la section suivante.
:::

:::recap refs=P1,K03/1 kp=IA-301.C9:groupes titre="Les groupes"
:::

## Combien de groupes ? {#S3}

:::exemple ref=K09/3 kp=IA-301.C9:combien pourquoi_apres=1 titre="Mesurer le désordre"
Distances aux centres : 1, 4 et 2.
--- etape but="Les carrés" ---
1, 16 et 4.
--- etape but="La somme" ---
21. Le point le plus éloigné apporte à lui seul 16. Une inertie basse veut dire des groupes serrés autour de leurs centres.
:::

:::carte ref=K10 kp=IA-301.C9:combien titre="Dix points, dix groupes"
Chacun chez soi.
:::

:::carte ref=K11 kp=IA-301.C9:combien titre="Lire la descente"
100, 40, 15, 13, 12. Où s'arrêter ?
:::

:::estompe ref=K12 kp=IA-301.C9:combien montrer=2 titre="Calculer l'inertie"
**L'idée** : groupe par groupe, autour de son centre.
--- etape but="Le centre" ---
La moyenne du groupe.
--- etape but="Le total" ---
On ajoute chaque groupe.
--- etape but="Un point" ---
Que compte-t-on pour lui ?
:::

:::carte ref=K14 kp=IA-301.C9:combien titre="Euros et années"
Deux colonnes, une seule distance.
:::

:::piege ref=K13 kp=IA-301.C9:combien confiance=oui titre="« La plus basse »"
La courbe est imprimée, et elle descend bien.
--- apres ---
Et si l'on ne voit aucun coude ? **C'est une réponse : il n'y a peut-être pas de groupes nets.** Dis-le, au lieu d'en inventer.
:::

:::recap refs=P2,K09/1 kp=IA-301.C9:combien titre="L'inertie"
:::

## Résumer les colonnes {#S4}

:::exemple ref=K15/3 kp=IA-301.C9:acp figure=nuage pourquoi_apres=1 titre="La meilleure ombre"
Variances des composantes : 8, 1 et 1.
--- etape but="Le total" ---
$8 + 1 + 1 = 10$.
--- etape but="La part de la première" ---
$8 / 10 = 80\,\%$. Une seule colonne nouvelle garde les quatre cinquièmes de l'étalement. Sur le dessin, c'est la longue flèche.
:::

:::estompe ref=K16 kp=IA-301.C9:acp montrer=0 titre="Deux colonnes liées"
**L'idée** : essayer deux directions, à angle droit.
--- etape but="Dans le sens du nuage" ---
On ajoute la covariance.
--- etape but="En travers" ---
On l'enlève.
--- etape but="La part" ---
La grande, sur le total.
:::

:::carte ref=K17 kp=IA-301.C9:acp titre="L'ACP en quatre lignes"
Une colonne qui ne bouge jamais ne doit rien peser.
:::

:::carte ref=K18 kp=IA-301.C9:acp lire=def-acp titre="Et la deuxième ?"
La première a déjà pris le meilleur.
:::

:::piege ref=K19 kp=IA-301.C9:acp confiance=oui titre="« La plus utile »"
Quatre-vingt-dix pour cent. On garde celle-là, on jette le reste.
--- apres ---
Comment choisir, si l'on veut prédire ? **Traite le nombre de composantes comme un réglage**, et choisis-le en validation.
:::

:::recap refs=P3,K15/1 kp=IA-301.C9:acp titre="L'ACP"
:::

## Interpréter {#S5}

:::exemple ref=K20/3 kp=IA-301.C9:usage pourquoi_apres=1 titre="Ce que l'on jette"
Variances 14, 3 et 3. On garde deux composantes.
--- etape but="La part perdue" ---
$3 / 20 = 15\,\%$.
--- etape but="Est-ce grave ?" ---
Cela dépend de l'usage. Pour dessiner un nuage, c'est sans importance. Pour repérer une fraude rare, elle se cache peut-être justement dans ces 15 %.
:::

:::classer ref=K21 kp=IA-301.C9:usage titre="Quel outil ?"
Demande-toi d'abord si la réponse est déjà dans le fichier.
:::

:::carte ref=K22 kp=IA-301.C9:usage titre="Donner un nom"
L'algorithme rend des numéros. Le reste est à toi.
:::

:::carte ref=K23 kp=IA-301.C9:usage titre="Compter les membres"
Un groupe d'une seule personne ? Méfiance.
:::

:::carte ref=K24 kp=IA-301.C9:usage titre="La courbe des taux"
Quatre taux, quatre poids presque égaux.
:::

:::carte ref=K25 kp=IA-301.C9:usage titre="Loin de tout"
Ni ici, ni là. Alors, où ?
:::

:::piege ref=K26 kp=IA-301.C9:usage confiance=oui titre="« Ils existent »"
Quatre portraits, quatre prénoms, une belle affiche.
--- apres ---
Comment en avoir le cœur net ? **Recommence sur l'autre moitié des clients.** Si les mêmes portraits reviennent, tu tiens quelque chose.
:::

:::recap refs=P4,K20/1 kp=IA-301.C9:usage titre="L'usage"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C9:groupes titre="« Simplement ? »"
Un tableau blanc, un feutre, une minute.
--- apres ---
Ajoute la limite tout de suite : **« Le résultat dépend du départ. Je relance donc plusieurs fois. »**
:::

:::predire ref=K28 kp=IA-301.C9:combien titre="« Combien ? »"
Il n'existe pas de formule. Il attend une méthode.
--- apres ---
Termine par l'usage : **« Trois groupes que l'on sait nommer valent mieux que huit que personne n'utilise. »**
:::

:::carte ref=K29 kp=IA-301.C9:acp titre="« Une ACP ? »"
Pense à l'ombre du vélo.
:::

:::carte ref=K30 kp=IA-301.C9:usage titre="« Sont-ils bons ? »"
Personne n'a la réponse. Il faut d'autres preuves.
:::

:::recap refs=K15/2,K20/2 kp=IA-301.C9:acp titre="Avant de partir"
:::
