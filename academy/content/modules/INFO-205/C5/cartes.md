## Un million de milliards de chemins {#S1}

:::mission ref=K01 kp=INFO-205.C5:memoire retour=S6 titre="Cinquante pas"
Le même calcul, mais en un instant.
--- apres ---
On calcule chaque case **une seule fois**, puis on relit sa valeur. C'est la programmation dynamique.
:::

:::predire ref=K02 kp=INFO-205.C5:memoire titre="Fibonacci avec un carnet"
Un compteur surveille les calculs.
--- apres ---
Une réponse gardée se relit : le nombre de calculs suit le nombre de questions différentes.
:::

## Se souvenir {#S2}

:::carte ref=K03 kp=INFO-205.C5:memoire lire=def-memo titre="Quand garder ?"
Un carnet n'aide pas toujours.
:::

:::estompe ref=K04 kp=INFO-205.C5:memoire montrer=2 titre="Monter un escalier"
**L'idée** : le dernier pas fait 1 ou 2 marches.
--- etape but="Le carnet" ---
Il connaît déjà les deux premières réponses.
--- etape but="Les deux cas" ---
On demande la marche précédente, et celle d'avant.
--- etape but="Garder" ---
On range la réponse dans le carnet.
:::

:::piege ref=K06 kp=INFO-205.C5:memoire confiance=oui titre="Un cours gardé trop longtemps"
Le carnet se souvient. Trop bien.
--- apres ---
Un carnet convient seulement si la même question a **toujours** la même réponse.
:::

:::carte ref=K05 kp=INFO-205.C5:memoire titre="Le raccourci de Python"
Une ligne au-dessus de la fonction.
:::

:::recap refs=P1,K07/1 kp=INFO-205.C5:memoire titre="Compter les questions"
:::

## Remplir une table {#S3}

:::predire ref=K08 kp=INFO-205.C5:table titre="Du plus petit au plus grand"
Une liste qui grandit toute seule.
--- apres ---
On part des petites cases, et chaque nouvelle case relit les précédentes.
:::

:::carte ref=K09 kp=INFO-205.C5:table lire=def-table titre="Les cinq étapes"
Une phrase d'abord, le programme ensuite.
:::

:::estompe ref=K10 kp=INFO-205.C5:table montrer=2 titre="Rendre la monnaie"
**L'idée** : poser une pièce, puis bien rendre le reste.
--- etape but="La case" ---
`t[s]` : le moins de pièces pour rendre `s`.
--- etape but="Les choix" ---
On essaie chaque pièce qui ne dépasse pas `s`.
--- etape but="Le coût d'un choix" ---
Une pièce, plus une réponse déjà connue.
:::

:::piege ref=K11 kp=INFO-205.C5:table confiance=oui titre="La plus grosse d'abord"
Une idée rapide et tentante.
--- apres ---
Une méthode **gloutonne** choisit le meilleur tout de suite. Elle peut manquer le meilleur total.
:::

:::exemple ref=K12/1 kp=INFO-205.C5:table pourquoi_apres=2 titre="Trois cases à la main"
`t[0] = 3`, `t[1] = 4`, et chaque case est la somme des deux d'avant.
--- etape but="La case 2" ---
$4 + 3 = 7$.
--- etape but="La case 3" ---
$7 + 4 = 11$.
--- etape but="La case 4" ---
$11 + 7 = 18$.
:::

:::recap refs=P2,K12/2 kp=INFO-205.C5:table titre="Case après case"
:::

## Parcourir un graphe {#S4}

:::predire ref=K14 kp=INFO-205.C5:graphe figure=graphe titre="Des points et des liens"
Un dictionnaire de voisins.
--- apres ---
Un graphe se décrit par la liste des voisins de chaque point.
:::

:::estompe ref=K15 kp=INFO-205.C5:graphe montrer=2 titre="Tout ce qu'on peut atteindre"
**L'idée** : avancer par cercles, sans repasser deux fois.
--- etape but="Le départ" ---
Il est vu, et il attend dans la file.
--- etape but="Le prochain" ---
On sort un point, on regarde ses voisins.
--- etape but="Un nouveau voisin" ---
Que fait-on de lui ?
:::

:::piege ref=K16 kp=INFO-205.C5:graphe confiance=oui titre="Sans mémoire"
A mène à B, B mène à A.
--- apres ---
Sans la liste des points déjà vus, un parcours peut tourner en rond pour toujours.
:::

:::carte ref=K17 kp=INFO-205.C5:graphe lire=def-largeur titre="Par cercles"
Voisins, puis voisins des voisins.
:::

:::classer ref=K19 kp=INFO-205.C5:graphe titre="Trois questions sur un plan"
Correspondances, minutes, tâches.
:::

:::recap refs=P3,K13 kp=INFO-205.C5:graphe titre="Deux idées à garder"
:::

## Du graphe à la finance {#S5}

:::carte ref=K20 kp=INFO-205.C5:choisir lire=def-treillis titre="L'option, case par case"
On part des gains à la fin.
:::

:::predire ref=K22 kp=INFO-205.C5:choisir titre="Exercer plus tôt"
Un droit de plus, à chaque pas.
--- apres ---
Une décision s'ajoute dans la table avec un simple `max`.
:::

:::carte ref=K24 kp=INFO-205.C5:choisir titre="Une banque ne paie plus"
Les prêts forment un graphe.
:::

:::recap refs=P4,K21/1 kp=INFO-205.C5:choisir titre="Des cases, pas des chemins"
:::

## Comme un quant {#S6}

:::carte ref=K23 kp=INFO-205.C5:choisir titre="Le meilleur aller-retour"
Un achat, puis une vente, sur un passé connu.
:::

:::carte ref=K25 kp=INFO-205.C5:choisir titre="Trois monnaies en boucle"
Des taux inventés pour l'exercice.
:::

:::carte ref=K26 kp=INFO-205.C5:choisir titre="Une occasion qui s'efface"
Tu n'es pas la seule personne à regarder.
:::

:::carte ref=K27 kp=INFO-205.C5:choisir titre="Dans quel ordre remplir ?"
Une case, deux voisines.
:::

:::recap refs=K29,K30 kp=INFO-205.C5:choisir titre="Avant de continuer"
:::
