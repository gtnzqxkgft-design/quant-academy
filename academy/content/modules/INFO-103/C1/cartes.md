## La sauvegarde qui n'en était pas une {#S1}

:::mission ref=K01 kp=INFO-103.C1:alias retour=S5 titre="La sauvegarde qui n'en était pas une"
Une seule ligne, et tes données de départ ont disparu.
--- apres ---
Une liste peut avoir plusieurs noms. Savoir combien de listes existent vraiment évite les erreurs les plus sournoises.
:::

:::predire ref=K02 kp=INFO-103.C1:tranche titre="Deux nombres entre crochets"
Un indice prend un élément. Et deux indices ?
--- apres ---
On appelle ce morceau une **tranche**. L'indice de droite marque l'arrêt : il n'est jamais pris.
:::

## Couper un morceau {#S2}

:::exemple ref=K03/1 kp=INFO-103.C1:tranche pourquoi_apres=1 titre="Compter sans regarder"
Combien d'éléments dans `p[4:9]` ?
--- etape but="Les indices pris" ---
4, 5, 6, 7 et 8.
--- etape but="Le compte" ---
$9 - 4 = 5$.
:::

:::classer ref=K04 kp=INFO-103.C1:tranche titre="Début ou fin ?"
Regarde de quel côté des deux-points se trouve le nombre.
:::

:::carte ref=K05 kp=INFO-103.C1:tranche lire=def-tranche titre="Les trois derniers jours"
Ton premier programme du chapitre.
:::

:::recap refs=P1,K03/2 kp=INFO-103.C1:tranche titre="Compter une tranche"
:::

## Changer sur place {#S3}

:::carte ref=K06 kp=INFO-103.C1:modifier lire=prop-surplace titre="Remplacer, ajouter"
Suis la liste, ligne après ligne.
:::

:::carte ref=K07 kp=INFO-103.C1:modifier titre="Sortir un élément"
`pop` fait deux choses à la fois.
:::

:::piege ref=K08 kp=INFO-103.C1:modifier confiance=oui titre="Une ligne de trop"
Elle a l'air raisonnable. Elle détruit ta liste.
--- apres ---
Retiens le signe : une méthode qui **modifie** une liste ne renvoie rien.
:::

:::classer ref=K09 kp=INFO-103.C1:modifier titre="Changée ou intacte ?"
Repère le point, et le signe égal.
:::

:::carte ref=K10 kp=INFO-103.C1:modifier titre="Un écran de prix"
C'est ainsi que l'on garde seulement les données récentes.
:::

:::recap refs=P2 kp=INFO-103.C1:modifier titre="Après le changement"
:::

## Une boucle en une ligne {#S4}

:::predire ref=K11 kp=INFO-103.C1:comprehension titre="Lis-la à voix haute"
De gauche à droite, comme une phrase.
--- apres ---
C'est une **compréhension** de liste. Les quants en écrivent tous les jours.
:::

:::estompe ref=K12 kp=INFO-103.C1:comprehension montrer=2 titre="Des euros aux dollars"
**L'idée** : la même opération, sur chaque prix.
--- etape but="Parcourir" ---
`for x in p` : `x` est un prix, l'un après l'autre.
--- etape but="Ranger" ---
Les crochets fabriquent une nouvelle liste.
--- etape but="Calculer" ---
Chaque prix est multiplié par le change.
:::

:::classer ref=K13 kp=INFO-103.C1:comprehension titre="Trois morceaux, trois rôles"
Parcourir, choisir, calculer.
:::

:::carte ref=K14 kp=INFO-103.C1:comprehension lire=def-comprehension titre="Filtrer"
Le `if` se place à la fin.
:::

:::estompe ref=K15 kp=INFO-103.C1:comprehension montrer=2 titre="D'un jour à l'autre"
**L'idée** : il faut deux jours pour faire un écart.
--- etape but="Combien d'écarts ?" ---
Un de moins que de jours : `len(p) - 1`.
--- etape but="Parcourir les positions" ---
`i` va de 0 à l'avant-dernier jour.
--- etape but="Calculer l'écart" ---
Le lendemain, moins le jour même.
:::

:::carte ref=K16/1 kp=INFO-103.C1:comprehension titre="Combien passent ?"
`x % 2 == 0` veut dire « x est pair ».
:::

:::recap refs=P3,K16/2 kp=INFO-103.C1:comprehension titre="Parcourir et filtrer"
:::

## Une liste, deux noms {#S5}

:::predire ref=K17 kp=INFO-103.C1:alias titre="Le deuxième nom"
On ajoute un élément à `b`. On regarde `a`.
--- apres ---
On dit que `b` est un **alias** de `a` : deux étiquettes, une seule boîte.
:::

:::classer ref=K18 kp=INFO-103.C1:alias titre="Vraie copie, ou pas ?"
Cherche ce qui fabrique une nouvelle liste.
:::

:::piege ref=K19 kp=INFO-103.C1:alias confiance=oui titre="La fonction qui range chez toi"
Elle devait seulement lire tes données.
--- apres ---
Dans une équipe, une fonction qui modifie en cachette ce qu'on lui prête crée des erreurs très longues à trouver.
:::

:::carte ref=K20 kp=INFO-103.C1:alias lire=prop-alias titre="Réparer la fonction"
La faute est dans une seule ligne.
:::

:::carte ref=K31/1 kp=INFO-103.C1:alias titre="Ajouter par un autre nom"
Compte d'abord les listes. Les éléments ensuite.
:::

:::recap refs=P4,K31/2 kp=INFO-103.C1:alias titre="Compter les listes"
:::

## Les outils tout prêts {#S6}

:::carte ref=K22 kp=INFO-103.C1:outils titre="Le plus haut, le plus bas"
Trois fonctions qui avalent une liste entière.
:::

:::carte ref=K23 kp=INFO-103.C1:outils lire=prop-outils titre="La moyenne, sans accident"
Le cas de la liste vide est déjà traité pour toi.
:::

:::predire ref=K24 kp=INFO-103.C1:outils titre="Deux listes, une fermeture éclair"
Deux quantités, deux prix.
--- apres ---
`zip` évite de jongler avec les indices, et donc bien des erreurs.
:::

:::estompe ref=K25 kp=INFO-103.C1:outils montrer=2 titre="Que vaut ton portefeuille ?"
**L'idée** : une ligne par action, puis le total.
--- etape but="Avancer ensemble" ---
`zip(q, p)` donne une quantité et son prix.
--- etape but="Additionner" ---
`sum(v)` fait le total.
--- etape but="La valeur d'une ligne" ---
La quantité, fois le prix.
:::

:::carte ref=K32/1 kp=INFO-103.C1:outils titre="Deux longueurs différentes"
Que fait la fermeture éclair, quand un côté est plus court ?
:::

:::carte ref=K26 kp=INFO-103.C1:outils titre="Est-ce dedans ?"
Un petit mot, qui pose une question.
:::

:::recap refs=P5,K32/2 kp=INFO-103.C1:outils titre="Somme et longueur"
:::

## Comme un quant {#S7}

:::carte ref=K28 kp=INFO-103.C1:outils titre="Le classement"
Trier, couper, afficher.
:::

:::carte ref=K27 kp=INFO-103.C1:outils titre="Le pire jour"
Un premier nombre de risque, avec tes propres outils.
:::

:::carte ref=K29/1 kp=INFO-103.C1:tranche titre="Une fenêtre qui glisse"
Avance d'un jour à la fois.
:::

:::carte ref=K30 kp=INFO-103.C1:outils titre="La moyenne mobile"
La courbe lisse que l'on voit sur tous les graphiques de bourse.
:::

:::piege ref=K21 kp=INFO-103.C1:alias confiance=oui titre="Le tableau hanté"
On change une seule case. Vraiment ?
--- apres ---
Beaucoup de recruteurs posent cette question. La réponse montre que tu sais combien de listes existent.
:::

:::recap refs=K29/2,K16/3 kp=INFO-103.C1:tranche titre="Deux comptes rapides"
:::
