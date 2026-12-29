## Toujours le meilleur prix {#S1}

:::mission ref=K01 kp=INFO-205.C4:tas retour=S6 titre="Des milliers d'ordres"
Ils arrivent, ils repartent, et le meilleur doit rester à portée de main.
--- apres ---
La façon de **ranger** les données décide de la vitesse. Chaque structure rend un geste rapide.
:::

:::predire ref=K02 kp=INFO-205.C4:pile titre="Poser, reprendre"
Trois lettres posées, deux reprises.
--- apres ---
`append` et `pop` travaillent tous les deux au bout de la liste.
:::

## Pile et file {#S2}

:::classer ref=K03 kp=INFO-205.C4:pile titre="Dernier ou premier ?"
Trois situations de tous les jours.
:::

:::estompe ref=K04 kp=INFO-205.C4:pile montrer=2 titre="Des parenthèses bien fermées"
**L'idée** : la dernière ouverte doit être la première fermée.
--- etape but="Ouvrir" ---
On empile chaque ouverture.
--- etape but="Fermer" ---
Le dessus de la pile doit correspondre.
--- etape but="À la fin" ---
Que doit-il rester ?
:::

:::piege ref=K05 kp=INFO-205.C4:pile confiance=oui titre="Une file dans une liste"
Tout marche, mais lentement.
--- apres ---
Pour une file, on prend `deque` : arriver à droite, partir à gauche, sans rien décaler.
:::

:::carte ref=K06 kp=INFO-205.C4:pile lire=def-pile titre="Premier arrivé, premier servi"
Cinq lignes mélangées.
:::

:::recap refs=P1,K07/1 kp=INFO-205.C4:pile titre="Ce qu'il reste"
:::

## Le tas {#S3}

:::predire ref=K08 kp=INFO-205.C4:tas titre="La plus petite en tête"
Quatre valeurs entrent, une sort.
--- apres ---
Un tas garde la plus petite valeur au sommet, à chaque arrivée et à chaque départ.
:::

:::carte ref=K09 kp=INFO-205.C4:tas figure=tas titre="Des parents plus petits"
Chaque case domine les deux cases du dessous.
:::

:::carte ref=K10 kp=INFO-205.C4:tas lire=def-tas titre="Un tas n'est pas trié"
Cinq valeurs, un doute.
:::

:::estompe ref=K12 kp=INFO-205.C4:tas montrer=2 titre="Les meilleurs, sans tout trier"
**L'idée** : un petit groupe, dont on chasse le plus faible.
--- etape but="Entrer" ---
Chaque valeur entre dans le groupe.
--- etape but="Compter" ---
Le groupe dépasse `k` ?
--- etape but="Sortir" ---
Une valeur doit partir.
:::

:::piege ref=K13 kp=INFO-205.C4:tas confiance=oui titre="Et le plus grand ?"
`heapq` ne connaît que le plus petit.
--- apres ---
On range $-p$ à la place de $p$, et on remet le signe en sortant.
:::

:::exemple ref=K11/1 kp=INFO-205.C4:tas pourquoi_apres=1 titre="Compter les étages"
Un tas de 7 valeurs.
--- etape but="Les étages" ---
$1 + 2 + 4 = 7$ : trois étages.
--- etape but="Le chemin" ---
Du bas au sommet, on franchit deux étages : deux échanges au plus.
:::

:::recap refs=P2,K11/2 kp=INFO-205.C4:tas titre="Remonter vers le sommet"
:::

## La table de hachage {#S4}

:::predire ref=K14 kp=INFO-205.C4:hachage titre="Une case calculée"
Dix cases, trois clés.
--- apres ---
La clé donne sa case par un calcul. Il n'y a rien à parcourir.
:::

:::carte ref=K15 kp=INFO-205.C4:hachage lire=def-hachage titre="Deux clés, une case"
34 et 74 se rencontrent.
:::

:::estompe ref=K16 kp=INFO-205.C4:hachage montrer=2 titre="Un petit dictionnaire à toi"
**L'idée** : une petite liste par case.
--- etape but="Ranger" ---
La clé et sa valeur vont dans la case calculée.
--- etape but="Retrouver la case" ---
Le même calcul donne la même case.
--- etape but="Comparer" ---
Plusieurs clés peuvent s'y trouver.
:::

:::piege ref=K18 kp=INFO-205.C4:hachage confiance=oui titre="Toutes au même endroit"
Le calcul rend toujours la même case.
--- apres ---
Une table est rapide si les clés sont bien **réparties** entre les cases.
:::

:::recap refs=P3,K17/1 kp=INFO-205.C4:hachage titre="Trouver la case"
:::

## Choisir sa structure {#S5}

:::classer ref=K20 kp=INFO-205.C4:choisir titre="Trois besoins"
Un nom, une urgence, un ordre d'arrivée.
:::

:::predire ref=K21 kp=INFO-205.C4:choisir titre="Le prix, puis l'heure"
Trois ordres entrent dans un tas.
--- apres ---
Un couple se compare au premier nombre, puis au second en cas d'égalité.
:::

:::carte ref=K23 kp=INFO-205.C4:choisir titre="Ton premier carnet d'ordres"
Un acheteur arrive avec son prix.
:::

:::recap refs=P4,K22 kp=INFO-205.C4:choisir titre="Lire un carnet"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=INFO-205.C4:choisir titre="Un ordre annulé"
Il est perdu au milieu du tas.
:::

:::carte ref=K25 kp=INFO-205.C4:choisir titre="Sauter les annulés"
Le sommet n'est pas toujours valable.
:::

:::carte ref=K27 kp=INFO-205.C4:choisir lire=def-carnet titre="Qui passe d'abord ?"
Deux ordres au même prix.
:::

:::carte ref=K28 kp=INFO-205.C4:choisir titre="Une médiane en direct"
Les prix arrivent un par un.
:::

:::recap refs=K30,K29 kp=INFO-205.C4:choisir titre="Avant de continuer"
:::
