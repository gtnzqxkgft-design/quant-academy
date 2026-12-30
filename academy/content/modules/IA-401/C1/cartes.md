## Un euro de plus {#S1}

:::mission ref=K01 kp=IA-401.C1:graphe retour=S2 titre="Un euro de plus"
Un fournisseur augmente ses prix. Ton prix de vente suit.
--- apres ---
**Un changement traverse les calculs un par un, et chacun le modifie à sa façon.** Un réseau de cent couches, c'est la même histoire, en plus long.
:::

:::predire ref=K02 kp=IA-401.C1:moteur titre="Le dollar, deux fois"
Le même nombre se cache à deux endroits du calcul.
--- apres ---
**Quand un nombre agit par plusieurs chemins, on additionne leurs effets.** Retiens-le : toute la rétropropagation tient dans « multiplier le long, additionner entre ».
:::

## Le graphe de calcul {#S2}

:::exemple ref=K03/3 kp=IA-401.C1:graphe figure=graphe pourquoi_apres=1 titre="Remonter trois étages"
a = 1, b = 1, c = 3. On cherche la pente de $((a + b) \times c)^2$.
--- etape but="L'aller" ---
$2$, puis $6$, puis $36$.
--- etape but="Le retour" ---
Le carré : $2 \times 6 = 12$. Le produit : $12 \times 3 = 36$. L'addition recopie : 36. À chaque étage, une petite pente locale, facile à connaître. Sur le dessin, on lirait le même chemin de droite à gauche.
:::

:::estompe ref=K04 kp=IA-401.C1:graphe montrer=0 titre="Trois opérations, trois règles"
**L'idée** : si l'entrée bouge un peu, de combien bouge le résultat ?
--- etape but="L'addition" ---
Un de plus donne un de plus.
--- etape but="Le produit" ---
Un de plus donne l'autre nombre en plus.
--- etape but="Le maximum" ---
Le plus petit ne sort pas.
:::

:::carte ref=K05 kp=IA-401.C1:graphe titre="La courbe en S"
Elle freine tout ce qui la traverse.
:::

:::manipuler modele=fonction famille=trinome ref=K06 kp=IA-401.C1:graphe titre="Ce qu'elle laisse passer" a=-1 b=1 c=0 x=0.1 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=0.3 nom_x="sortie s" nom_y="part transmise" sans=racines,delta,formule masquer=sommet
Fais varier la sortie de la courbe en S. Où transmet-elle le plus ?
--- apres ---
**Même au mieux, elle ne transmet qu'un quart.** Dix de ces courbes à la suite, et il ne reste presque rien. Voilà pourquoi on leur préfère la coupure à zéro.
:::

:::piege ref=K07 kp=IA-401.C1:graphe confiance=oui titre="« Un million de calculs »"
Le raisonnement se tient. Il a même retardé la discipline pendant des années.
--- apres ---
D'où vient l'économie ? **Le haut du chemin est commun à tous les poids du bas.** On le calcule une fois, on s'en sert partout.
:::

:::recap refs=P1,K03/1 kp=IA-401.C1:graphe titre="Remonter le graphe"
:::

## Tout un paquet à la fois {#S3}

:::exemple ref=K08/3 kp=IA-401.C1:matrices figure=tailles pourquoi_apres=1 titre="La taille d'une pente"
100 exemples, 50 entrées, 4 sorties.
--- etape but="La taille de W" ---
$50 \times 4 = 200$ poids.
--- etape but="La taille de sa pente" ---
200 aussi : une pente par poids. Les cent exemples ont disparu, car leurs effets se sont additionnés. C'est le premier contrôle à faire, toujours.
:::

:::carte ref=K09 kp=IA-401.C1:matrices titre="Deux exemples, un poids"
Chacun donne son avis. On additionne.
:::

:::carte ref=K10 kp=IA-401.C1:matrices lire=prop-couche titre="La formule en une ligne"
Les tailles t'aident à la retrouver.
:::

:::carte ref=K11 kp=IA-401.C1:matrices titre="Et le biais ?"
Un seul nombre, ajouté partout.
:::

:::classer ref=K12 kp=IA-401.C1:matrices titre="À chacun sa taille"
Un poids ne connaît pas le nombre d'exemples.
:::

:::carte ref=K14 kp=IA-401.C1:matrices titre="La toute première pente"
C'est d'elle que part toute la remontée.
:::

:::piege ref=K13 kp=IA-401.C1:matrices confiance=oui titre="« Les tailles collent »"
Aucun message d'erreur. Tout a l'air en ordre.
--- apres ---
Que faire de plus ? **Bouge trois poids au hasard, et mesure.** Une minute de contrôle peut épargner une semaine de recherche.
:::

:::recap refs=P2,K09/2 kp=IA-401.C1:matrices titre="En matrices"
:::

## Un moteur qui dérive seul {#S4}

:::exemple ref=K15/3 kp=IA-401.C1:moteur pourquoi_apres=1 titre="Trois chemins"
$y = a \times a + a$, avec a = 2.
--- etape but="Par le produit" ---
Première entrée : 2. Seconde entrée : 2.
--- etape but="Par l'addition" ---
1. Au total, 5. Le moteur n'a pas besoin de savoir que a est le même nombre partout : il additionne ce qui arrive, chemin après chemin.
:::

:::estompe ref=K16 kp=IA-401.C1:moteur montrer=2 titre="Quinze lignes"
**L'idée** : chaque nombre retient d'où il vient, et avec quelle pente locale.
--- etape but="Se souvenir" ---
Une liste d'origines.
--- etape but="Descendre" ---
On multiplie par la pente locale.
--- etape but="Recevoir" ---
Que fait un nombre de la pente qui arrive ?
:::

:::carte ref=K17 kp=IA-401.C1:moteur titre="Un pas, cinq gestes"
Le premier est celui que tout le monde oublie.
:::

:::carte ref=K18 kp=IA-401.C1:moteur titre="L'oubli"
Tout tourne, rien ne s'affiche en rouge.
:::

:::carte ref=K19 kp=IA-401.C1:moteur titre="Trois pas sans nettoyer"
La vraie pente vaut 2. Que lit-on ?
:::

:::piege ref=K20 kp=IA-401.C1:moteur confiance=oui titre="« Inutile de comprendre »"
Une seule commande, et toutes les pentes sont là.
--- apres ---
Quand cela sert-il vraiment ? **Le jour où la perte ne descend plus.** Celui qui a écrit son moteur sait quelles trois lignes relire.
:::

:::recap refs=P3,K15/1 kp=IA-401.C1:moteur titre="Le moteur"
:::

## Vérifier et protéger {#S5}

:::exemple ref=K21/3 kp=IA-401.C1:soin pourquoi_apres=1 titre="Raccourcir une pente"
Pente (5 ; 12), longueur limitée à 3,25.
--- etape but="La longueur" ---
$\sqrt{25 + 144} = 13$.
--- etape but="Le facteur" ---
$3{,}25 / 13 = 0{,}25$. Le vecteur garde sa direction, il est seulement plus court. Une pente immense ne peut plus détruire les poids en un seul pas.
:::

:::carte ref=K22 kp=IA-401.C1:soin titre="Étage après étage"
Un petit facteur, répété. Ou un grand.
:::

:::classer ref=K23 kp=IA-401.C1:soin titre="Que dit l'écart ?"
Deux nombres, une enquête.
:::

:::carte ref=K24 kp=IA-401.C1:soin titre="Des scores immenses"
L'exponentielle de 1000 n'entre pas dans l'ordinateur.
:::

:::carte ref=K25 kp=IA-401.C1:soin titre="Et le résultat ?"
On a triché avec les scores. Est-ce permis ?
:::

:::piege ref=K26 kp=IA-401.C1:soin confiance=oui titre="« On laisse »"
La courbe descend, la réunion est dans une heure.
--- apres ---
Quel écart accepter ? **Moins d'un millième, en général.** Au-delà, regarde d'abord les endroits où la perte fait un angle : la mesure y est moins sûre.
:::

:::recap refs=P4,K21/1 kp=IA-401.C1:soin titre="Les protections"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-401.C1:graphe titre="« Un graphe ? »"
Le mot est simple. Dis aussi à quoi il sert.
--- apres ---
Complète avec la règle : **« On multiplie le long d'un chemin, on additionne les chemins. »**
:::

:::predire ref=K28 kp=IA-401.C1:matrices titre="« Au tableau »"
On te tend un feutre. Trois lettres et une transposée.
--- apres ---
Montre comment tu vérifies, même si l'on ne te le demande pas : **« Entrées fois sorties : c'est la taille de W. »**
:::

:::carte ref=K29 kp=IA-401.C1:moteur titre="« Pourquoi zéro ? »"
Une ligne que tout le monde recopie, et que peu expliquent.
:::

:::carte ref=K30 kp=IA-401.C1:soin titre="« nan »"
Trois lettres à l'écran, et le silence dans la salle.
:::

:::recap refs=K22/2,K14/2 kp=IA-401.C1:soin titre="Avant de partir"
:::
