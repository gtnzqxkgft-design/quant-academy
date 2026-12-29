## Un nom parmi un million {#S1}

:::mission ref=K01 kp=INFO-205.C2:moitie retour=S6 titre="Vingt regards"
Une liste rangée, un nom à trouver.
--- apres ---
Quand les valeurs sont rangées, chaque regard au milieu élimine la moitié de ce qui reste.
:::

:::predire ref=K02 kp=INFO-205.C2:moitie figure=moities titre="Les deux premiers regards"
On cherche 23 dans sept cases.
--- apres ---
Milieu trop petit : on garde la partie droite. Trop grand : la partie gauche.
:::

## Chercher par moitiés {#S2}

:::carte ref=K03 kp=INFO-205.C2:moitie titre="Le début de la recherche"
Cinq lignes mélangées.
:::

:::estompe ref=K04 kp=INFO-205.C2:moitie montrer=2 titre="Quelle borne bouge ?"
**L'idée** : jeter la moitié où la valeur ne peut pas être.
--- etape but="Les bornes" ---
`g` et `d` entourent toute la liste.
--- etape but="Le milieu" ---
Si c'est la bonne valeur, on rend sa place.
--- etape but="La bonne moitié" ---
Sinon, une des deux bornes passe de l'autre côté du milieu.
:::

:::piege ref=K05 kp=INFO-205.C2:moitie confiance=oui titre="Un plus un oublié"
Un seul caractère change tout.
--- apres ---
La zone doit rétrécir à **chaque** tour. On ne garde jamais le milieu déjà regardé.
:::

:::carte ref=K06 kp=INFO-205.C2:moitie lire=def-dicho titre="Une liste en désordre"
Aucune erreur, et pourtant.
:::

:::recap refs=P1,K07/1 kp=INFO-205.C2:moitie titre="Combien de regards ?"
:::

## Le tri par insertion {#S3}

:::predire ref=K08 kp=INFO-205.C2:inserer titre="Une carte recule"
Trois cartes rangées, une nouvelle.
--- apres ---
La nouvelle valeur recule d'une case à la fois, jusqu'à sa place.
:::

:::estompe ref=K09 kp=INFO-205.C2:inserer montrer=2 titre="Ranger comme une main de cartes"
**L'idée** : la partie gauche est toujours rangée, on y glisse la valeur suivante.
--- etape but="La valeur suivante" ---
On commence à la deuxième.
--- etape but="Reculer" ---
Deux voisins échangent leur place.
--- etape but="Quand s'arrêter" ---
Au bord de la liste, ou quand le voisin n'est pas plus grand.
:::

:::carte ref=K11 kp=INFO-205.C2:inserer lire=def-insertion titre="Compter les échanges"
Trois listes presque pareilles.
:::

:::piege ref=K12 kp=INFO-205.C2:inserer confiance=oui titre="Presque rangée"
Deux voisins inversés sur 100 000.
--- apres ---
Le meilleur choix dépend des données. L'insertion est imbattable sur une liste presque rangée.
:::

:::recap refs=P2,K10/1 kp=INFO-205.C2:inserer titre="Le pire des cas"
:::

## Le tri fusion {#S4}

:::predire ref=K14 kp=INFO-205.C2:fusionner titre="Deux paquets rangés"
Toujours la plus petite des deux premières cartes.
--- apres ---
Deux listes rangées se fusionnent en un seul passage.
:::

:::carte ref=K15 kp=INFO-205.C2:fusionner titre="Ne rien oublier"
Un paquet se vide avant l'autre.
:::

:::carte ref=K16 kp=INFO-205.C2:fusionner lire=def-fusion titre="Couper, ranger, fusionner"
Cinq étapes à remettre dans l'ordre.
:::

:::exemple ref=K17/1 kp=INFO-205.C2:fusionner pourquoi_apres=1 titre="Les étages"
Une liste de 8 valeurs.
--- etape but="Couper" ---
8, puis 4, puis 2, puis 1.
--- etape but="Fusionner" ---
On remonte : trois étages de fusion, car $2^3 = 8$.
:::

:::recap refs=P3,K18/1 kp=INFO-205.C2:fusionner titre="Étages et valeurs"
:::

## Trier dans la vraie vie {#S5}

:::carte ref=K20 kp=INFO-205.C2:choisir lire=def-python titre="Quel tri écrire ?"
Demain, dans un vrai programme.
:::

:::carte ref=K21 kp=INFO-205.C2:choisir titre="Ranger d'après une clé"
Du plus grand gain au plus petit.
:::

:::piege ref=K22 kp=INFO-205.C2:choisir confiance=oui titre="Deux prix égaux"
Qui passe en premier ?
--- apres ---
Un tri **stable** garde l'ordre de départ entre deux valeurs égales.
:::

:::carte ref=K23 kp=INFO-205.C2:choisir titre="Deux critères"
Le secteur, puis le prix.
:::

:::classer ref=K24 kp=INFO-205.C2:choisir titre="Trier, ou pas ?"
Un million de prix, trois demandes.
:::

:::recap refs=P4,K26/1 kp=INFO-205.C2:choisir titre="Compter sans parcourir"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=INFO-205.C2:choisir titre="Le dernier prix connu"
Sans jamais lire l'avenir.
:::

:::carte ref=K28 kp=INFO-205.C2:choisir titre="Résoudre une équation"
Un intervalle à la place d'une liste.
:::

:::carte ref=K27 kp=INFO-205.C2:choisir titre="La même idée"
Un prix inconnu, une fonction croissante.
:::

:::carte ref=K29 kp=INFO-205.C2:choisir titre="L'ordre des jours"
Lire la médiane sans rien abîmer.
:::

:::recap refs=K30,K13 kp=INFO-205.C2:choisir titre="Avant de continuer"
:::
