## Plusieurs prix, un seul nom {#S1}

:::mission ref=K01 kp=INFO-101.C4:boucle retour=S2 titre="La moyenne impossible"
Aucun message rouge, et pourtant le résultat est absurde. À la section 2, tu répares ce programme en déplaçant une seule ligne.
--- apres ---
Une boucle recommence **tout** son bloc. Ce qui doit rester en mémoire se prépare donc avant elle.
:::

:::predire ref=K02 kp=INFO-101.C4:liste titre="La première place"
Un an de Bourse, c'est environ 250 prix. Impossible de leur donner 250 noms : on les met dans une liste.
--- apres ---
L'indice compte les pas depuis le début. Le premier prix est à zéro pas : `prix[0]`.
:::

:::carte ref=K03 kp=INFO-101.C4:liste lire=def-liste titre="Trouver sa place"
Pose ton doigt sur le premier prix et dis « zéro ». Puis avance.
:::

:::carte ref=K04 kp=INFO-101.C4:liste titre="Combien, et lequel est le dernier"
Tu ne sais pas toujours combien de prix il y a. Python, lui, le sait.
:::

:::piege ref=K05 kp=INFO-101.C4:liste confiance=oui titre="La quatrième place"
Quatre prix, et tu veux le dernier.
--- apres ---
Avec quatre éléments, le dernier indice est 3. Pour le dernier prix, écris `prix[-1]` : c'est juste à tous les coups.
:::

:::carte ref=K06 kp=INFO-101.C4:liste titre="Un prix de plus"
Demain, il y aura un nouveau prix. La liste doit s'allonger.
:::

:::recap refs=K07/1,P1 kp=INFO-101.C4:liste titre="Sans regarder"
:::

## Répéter sans recopier {#S2}

:::predire ref=K08 kp=INFO-101.C4:boucle titre="Pour chaque prix"
Le même travail, pour chaque prix de la liste. Tu l'écris une fois, Python le répète.
--- apres ---
C'est une **boucle**. Le bloc décalé est répété ; la ligne au bord attend la fin.
:::

:::exemple ref=K09 kp=INFO-101.C4:boucle pourquoi_apres=2 titre="Suivre un total"
Trois prix à additionner, un par tour. On note ce que contient `total` après chaque tour, comme sur un ticket de caisse.
--- etape but="Avant la boucle" ---
`total` vaut 0 : rien n'est encore compté.
--- etape but="À chaque tour" ---
Le nouveau `total`, c'est l'ancien, plus le prix du tour.
--- etape but="Après la boucle" ---
`total` contient la somme de tous les prix.
:::

:::carte ref=K10 kp=INFO-101.C4:boucle lire=def-for titre="La ligne du tour"
Tu viens de le faire à la main. Écris-le pour Python.
:::

:::piege ref=K16 kp=INFO-101.C4:boucle confiance=oui titre="Un total sorti de nulle part"
Deux lignes seulement, et Python refuse déjà.
--- apres ---
Un total se prépare **avant** la boucle : `total = 0`. Oublié, Python s'arrête. Placé dans la boucle, il se tait, et le résultat est faux.
:::

:::estompe ref=K11 kp=INFO-101.C4:boucle montrer=2 titre="Réparer la moyenne"
La moyenne de 30, 36 et 45 ne peut pas être 15.
--- etape but="Trouver ce qui est répété à tort" ---
`total = 0` est décalé : il est donc relu à chaque tour.
--- etape but="Le sortir de la boucle" ---
Une remise à zéro, une seule fois, avant le `for`.
--- etape but="Vérifier" ---
111 divisé par 3 : 37, entre 30 et 45. C'est plausible.
:::

:::carte ref=K12 kp=INFO-101.C4:boucle titre="Remettre dans l'ordre"
Cinq morceaux. Demande-toi pour chacun : avant, pendant, ou après la boucle ?
:::

:::carte ref=K13 kp=INFO-101.C4:boucle titre="Compter les hausses"
Une question dans une boucle : le `if` du chapitre précédent sert à trier.
:::

:::carte ref=K14 kp=INFO-101.C4:boucle lire=def-range titre="Compter les tours"
Parfois, ce sont les **places** qu'il faut parcourir, pas les prix.
:::

:::recap refs=K15/1,P2 kp=INFO-101.C4:boucle titre="Sans regarder"
:::

## Fabriquer tes propres commandes {#S3}

:::predire ref=K17 kp=INFO-101.C4:fonction titre="Une machine à doubler"
`print` et `len` sont des fonctions que d'autres ont écrites. Voici la première fabriquée maison.
--- apres ---
Une valeur entre, une réponse sort. Tu écris le calcul une fois, tu l'appelles autant que tu veux.
:::

:::carte ref=K18 kp=INFO-101.C4:fonction titre="Écrire n'est pas lancer"
Une recette dans un livre ne prépare pas le repas.
:::

:::carte ref=K19 kp=INFO-101.C4:fonction lire=def-fonction titre="Ta fonction du rendement"
Le calcul le plus fréquent de la finance. Après cette carte, tu ne le réécris plus.
:::

:::piege ref=K20 kp=INFO-101.C4:fonction confiance=oui titre="Vu, mais pas reçu"
L'écran montre la réponse. Le reste du programme peut-il s'en servir ?
--- apres ---
`print` montre à un humain, `return` donne au programme. Dans une fonction qui calcule, écris `return`.
:::

:::estompe ref=K22 kp=INFO-101.C4:fonction montrer=2 titre="Une moyenne qui ressert"
Ta boucle de la section 2, rangée dans une fonction.
--- etape but="Reconnaître la boucle" ---
`total` part de 0 et ramasse chaque nombre de `v`.
--- etape but="Attendre la fin" ---
La réponse n'est prête qu'après le dernier tour : on revient au niveau du `for`.
--- etape but="Répondre" ---
`return` donne la moyenne, et `print` peut enfin l'afficher.
:::

:::recap refs=K21/1,P3 kp=INFO-101.C4:fonction titre="Sans regarder"
:::

## Des prix aux rendements {#S4}

:::predire ref=K24 kp=INFO-101.C4:rendement titre="Combien d'écarts"
Un rendement compare deux jours qui se suivent.
--- apres ---
Avec quatre poteaux, il y a trois intervalles. Avec 250 prix, il y a 249 rendements.
:::

:::carte ref=K25 kp=INFO-101.C4:rendement titre="Aujourd'hui sur hier"
Il faut deux prix à la fois. On parcourt donc les indices, avec `range`.
:::

:::piege ref=K26 kp=INFO-101.C4:rendement confiance=oui titre="Le rendement fantôme"
Une seule différence avec ton programme : le départ de la boucle.
--- apres ---
C'est le pire genre d'erreur : aucun message, un nombre crédible, et il est faux. Compte toujours tes rendements : un de moins que de prix.
:::

:::carte ref=K27 kp=INFO-101.C4:rendement titre="Garder tous les rendements"
Les afficher ne suffit pas : la suite du cours en aura besoin. On les range dans une liste.
:::

:::carte ref=K29 kp=INFO-101.C4:rendement titre="Plus 50, moins 50"
Ton intuition dit peut-être « retour au départ ». Suis `cap`, tour après tour.
:::

:::recap refs=K28/1,P4 kp=INFO-101.C4:rendement titre="Sans regarder"
:::

## Lire un fichier {#S5}

:::predire ref=K30 kp=INFO-101.C4:csv titre="Une ligne coupée en morceaux"
Les vrais prix arrivent dans des fichiers. Le plus courant s'appelle CSV, et il s'ouvre aussi dans un tableur.
--- apres ---
Chaque ligne devient une liste de textes. Le jour est à l'indice 0, le prix à l'indice 1.
:::

:::carte ref=K31 kp=INFO-101.C4:csv lire=def-csv titre="La colonne des prix"
Un programme plus long, mais tu connais tout sauf deux lignes : `csv.reader` découpe, `next` saute une ligne.
:::

:::piege ref=K32 kp=INFO-101.C4:csv confiance=oui titre="Le titre pris pour un prix"
La ligne la plus utile du message est la dernière. Quel mot cite-t-elle ?
--- apres ---
Un nom de colonne dans le message : la ligne des titres n'a pas été sautée. Tu reverras cette erreur souvent.
:::

:::carte ref=K33 kp=INFO-101.C4:csv titre="Remettre dans l'ordre"
Six lignes, et presque toujours les mêmes pour un fichier de prix.
:::

:::carte ref=K35 kp=INFO-101.C4:csv titre="Une autre colonne"
Un petit portefeuille. Les colonnes : le titre, son prix `p`, le nombre d'actions `n`.
:::

:::carte ref=K36 kp=INFO-101.C4:csv titre="Avec un vrai fichier"
Sur ton ordinateur, une ligne remplace notre liste `f`. Tout le reste est identique.
:::

:::recap refs=K34/1,P5 kp=INFO-101.C4:csv titre="Sans regarder"
:::

## Comme un quant {#S6}

:::predire ref=K37 kp=INFO-101.C4:rendement titre="La question qui fait mal"
« Combien j'aurais pu perdre, au pire ? » C'est l'une des premières questions d'un investisseur à un fonds.
--- apres ---
On appelle cela la **perte maximale**, *maximum drawdown* en anglais. Elle part du plus haut, jamais du début.
:::

:::carte ref=K38 kp=INFO-101.C4:boucle titre="Retenir le record"
Une boucle peut se souvenir d'autre chose que d'un total.
:::

:::carte ref=K39 kp=INFO-101.C4:rendement titre="La pire chute, par toi"
Le même calcul que celui des rapports de fonds, en dix lignes.
:::

:::carte ref=K40 kp=INFO-101.C4:fonction titre="Trouver la phrase fausse"
Trois phrases dites avec assurance. Une seule ferait échouer un programme.
:::

:::recap refs=K41/1,P6 kp=INFO-101.C4:rendement titre="Sans regarder"
:::
