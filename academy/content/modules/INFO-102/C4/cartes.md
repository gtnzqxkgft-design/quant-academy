## Écrire une fois {#S1}

:::mission ref=K01 kp=INFO-102.C4:definir retour=S6 titre="Dix fois la même chose"
Tu as trouvé la bonne formule. Reste à t'en servir partout, sans te répéter.
--- apres ---
Une fonction, c'est un calcul qui a un nom. `print`, `len`, `round` : tu en utilises depuis le début. Maintenant, tu fabriques les tiennes.
:::

:::predire ref=K02 kp=INFO-102.C4:definir titre="Ranger n'est pas lancer"
La première ligne donne un nom à la deuxième.
--- apres ---
Une recette dans un livre ne remplit pas ton assiette. Il faut la faire : c'est l'**appel**.
:::

## Un nom, une entrée, une sortie {#S2}

:::classer ref=K30 kp=INFO-102.C4:definir titre="Qui est qui ?"
Une fonction ressemble à une machine : quelque chose entre, quelque chose sort.
:::

:::carte ref=K03/1 kp=INFO-102.C4:definir lire=def-fonction titre="L'appel devient son résultat"
Partout où tu écris l'appel, imagine sa valeur à la place.
:::

:::carte ref=K04 kp=INFO-102.C4:definir titre="Ta première fonction"
Deux points à la fin de la première ligne, et la suite décalée.
:::

:::carte ref=K05 kp=INFO-102.C4:definir titre="Dans le bon sens"
Définir d'abord, appeler ensuite.
:::

:::piege ref=K06 kp=INFO-102.C4:definir confiance=oui titre="Le programme muet"
Deux lignes, aucune erreur.
--- apres ---
Quand un programme n'affiche rien, cherche d'abord l'appel oublié.
:::

:::recap refs=P1,K03/2 kp=INFO-102.C4:definir titre="Appeler, puis calculer"
:::

## Rendre, ou montrer {#S3}

:::piege ref=K07 kp=INFO-102.C4:renvoyer confiance=oui titre="Montrer n'est pas donner"
L'erreur la plus fréquente de ce chapitre.
--- apres ---
`print` montre un nombre à l'écran. `return` le donne à ton programme, qui peut alors le garder, l'additionner, le comparer.
:::

:::carte ref=K08 kp=INFO-102.C4:renvoyer lire=prop-return titre="Donne-moi le résultat"
On voudrait additionner plusieurs gains.
:::

:::carte ref=K09 kp=INFO-102.C4:renvoyer titre="La porte de sortie"
Deux `return` dans la même fonction : c'est permis.
:::

:::estompe ref=K10 kp=INFO-102.C4:renvoyer montrer=2 titre="Le plus grand des deux"
**L'idée** : répondre tout de suite dans le cas facile, puis traiter l'autre.
--- etape but="Le cas facile" ---
Si `a > b`, la réponse est `a`. On quitte la fonction.
--- etape but="Ce que l'on sait ensuite" ---
Si l'on est encore là, `a` n'est **pas** plus grand que `b`.
--- etape but="Conclure" ---
La réponse est donc `b`.
:::

:::recap refs=P2,K29/1 kp=INFO-102.C4:renvoyer titre="Un appel à la fois"
:::

## Plusieurs entrées {#S4}

:::exemple ref=K28/1 kp=INFO-102.C4:plusieurs pourquoi_apres=1 titre="Chacun sa place"
`def prix_total(prix, nombre):` puis `return prix * nombre + 2`. On appelle `prix_total(7, 3)`.
--- etape but="Remplir les cases" ---
Dans l'ordre : `prix` reçoit 7, et `nombre` reçoit 3.
--- etape but="Calculer" ---
7 × 3 + 2 = 23.
--- etape but="Rendre" ---
L'appel vaut 23.
:::

:::carte ref=K11/1 kp=INFO-102.C4:plusieurs lire=prop-ordre titre="Le bon ordre"
Une division ne pardonne pas.
:::

:::carte ref=K12 kp=INFO-102.C4:plusieurs titre="Sauf mention contraire"
La plupart du temps, le taux est le même. Pourquoi l'écrire à chaque fois ?
:::

:::piege ref=K13 kp=INFO-102.C4:plusieurs confiance=oui titre="Tout à l'envers"
Le taux d'abord, le montant ensuite.
--- apres ---
Avec trois nombres ou plus, écris les noms. Ton programme se relira sans effort dans six mois.
:::

:::estompe ref=K14 kp=INFO-102.C4:plusieurs montrer=0 titre="Un placement"
**L'idée** : la même fonction, trois appels, et une surprise.
--- etape but="Un an" ---
$100 \times 1{,}1 = 110$.
--- etape but="Deux ans" ---
$110 \times 1{,}1 = 121$.
--- etape but="La mauvaise unité" ---
$100 \times (1 + 10) = 1\,100$.
:::

:::recap refs=P3,K11/2 kp=INFO-102.C4:plusieurs titre="Chacun sa case"
:::

## Ce qui se passe dedans reste dedans {#S5}

:::predire ref=K15 kp=INFO-102.C4:portee titre="Deux x"
Le même nom, à deux endroits.
--- apres ---
Heureusement : sinon, chaque fonction pourrait casser les variables des autres, sans prévenir.
:::

:::piege ref=K16 kp=INFO-102.C4:portee confiance=oui titre="Où est passé s ?"
La fonction l'a bien calculé, pourtant.
--- apres ---
Ce qui se passe dans la fonction reste dans la fonction. Seul le `return` en sort.
:::

:::carte ref=K17/1 kp=INFO-102.C4:portee lire=def-locale titre="Le n du dedans, le n du dehors"
Une fonction reçoit une copie du nombre, pas ta variable.
:::

:::carte ref=K18 kp=INFO-102.C4:portee titre="Tout par la porte"
Une bonne fonction n'a pas de secrets : on voit tout ce qui entre.
:::

:::recap refs=P4,K17/2 kp=INFO-102.C4:portee titre="Dedans, dehors"
:::

## Assembler {#S6}

:::predire ref=K19/1 kp=INFO-102.C4:composer titre="Une machine dans l'autre"
Le résultat de l'une entre dans l'autre.
--- apres ---
C'est ainsi que l'on construit les grands programmes : de petites pièces, vérifiées une par une, puis assemblées.
:::

:::carte ref=K20 kp=INFO-102.C4:composer titre="Sorti trop tôt"
Un seul décalage, et tout change.
:::

:::estompe ref=K21 kp=INFO-102.C4:composer montrer=2 titre="Ne pas refaire le travail"
**L'idée** : la moyenne, c'est une somme divisée par un nombre de prix.
--- etape but="La somme" ---
Elle existe déjà : `total(p)`.
--- etape but="Le nombre de prix" ---
`len(p)`.
--- etape but="Assembler" ---
L'une divisée par l'autre.
:::

:::piege ref=K22 kp=INFO-102.C4:composer confiance=oui titre="La liste vide"
Un cas que l'on oublie toujours.
--- apres ---
Une solution : commencer la fonction par `if len(prix) == 0:`, et décider de la réponse.
:::

:::recap refs=P5,K19/2 kp=INFO-102.C4:composer titre="Du dedans vers le dehors"
:::

## Comme un quant {#S7}

:::carte ref=K23 kp=INFO-102.C4:composer titre="La formule qui sert toute la vie"
Trois entrées, une ligne.
:::

:::carte ref=K24 kp=INFO-102.C4:composer titre="La pire journée"
Tous les fonds surveillent ce nombre.
:::

:::carte ref=K25 kp=INFO-102.C4:portee titre="Deux réponses pour une question"
Un bug très difficile à voir.
:::

:::carte ref=K27 kp=INFO-102.C4:composer titre="Le serpent qui se mord la queue"
Suis les appels, l'un après l'autre.
:::

:::carte ref=K26/1 kp=INFO-102.C4:composer titre="Le programme trop lent"
Le résultat est juste. Mais il se fait attendre.
:::

:::recap refs=K26/2,K17/3,K19/3 kp=INFO-102.C4:composer titre="Trois réflexes"
:::
