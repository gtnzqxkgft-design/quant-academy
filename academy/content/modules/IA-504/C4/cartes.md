## Dix places {#S1}

:::mission ref=K01 kp=IA-504.C4:continu retour=S3 titre="Neuf places vides"
Ton service écrit dix réponses à la fois sur une seule puce, le processeur qui fait les calculs. Les dix sont parties ensemble.
--- apres ---
**On décide à chaque jeton, pas à chaque lot.** Une place vide n'écrit rien, alors que la part fixe du pas est payée quand même. Le gain dépend des longueurs : si toutes les réponses finissent ensemble, il est nul.
:::

:::predire ref=K02 kp=IA-504.C4:attente titre="Un client de marge"
Le guichet ouvre. Personne n'attend encore.
--- apres ---
**Une moyenne cache des vagues.** Le temps perdu pendant un creux ne se rattrape pas. Plus la puce est occupée, moins il reste de creux pour absorber la vague suivante.
:::

## Grouper les demandes {#S2}

:::predire ref=K04 kp=IA-504.C4:lot titre="Vingt pour le prix de deux"
On mesure la durée d'un pas : le temps d'écrire un jeton pour chaque demande présente.
--- apres ---
**Un pas a une part fixe et une part par demande.** Grouper, c'est partager la part fixe. L'ensemble des demandes servies en même temps s'appelle un **lot**.
:::

:::exemple ref=K03/3 kp=IA-504.C4:lot pourquoi_apres=1 titre="Du pas au débit"
20 ms fixes, 2 ms par demande, 15 demandes.
--- etape but="La durée d'un pas" ---
$20 + 2 \times 15 = 50$ ms.
--- etape but="Le débit" ---
$1\,000 / 50 = 20$ pas par seconde, et 15 jetons par pas : 300 jetons par seconde. Chaque lecteur, lui, en reçoit 20.
:::

:::manipuler modele=fonction famille=affine ref=K05 kp=IA-504.C4:lot titre="Le délai promis" m=0.5 p=20 x=10 x_min=0 x_max=100 x_pas=1 y_min=0 y_max=80 nom_x="demandes" nom_y="ms par pas" niveau=50 sans=formule,racines masquer=antecedent
Ajoute des demandes au lot. Où le pas atteint-il 50 ms ?
--- apres ---
**Le délai promis fixe la taille du lot.** La droite ne part pas de zéro : la part fixe mange déjà une partie du délai avant la première demande.
:::

:::carte ref=K06 kp=IA-504.C4:lot lire=def-lot titre="Le débit, en code"
Trois nombres suffisent pour comparer deux tailles de lot.
:::

:::carte ref=K08 kp=IA-504.C4:lot titre="Un lot immense"
La mémoire est supposée sans limite.
:::

:::piege ref=K07 kp=IA-504.C4:lot confiance=oui titre="« Il doublera »"
La direction veut plus de jetons, dès ce soir.
--- apres ---
Et chaque lecteur, que voit-il ? **Un jeton toutes les 100 ms au lieu de 60.** Au-delà d'une certaine taille, on allonge l'attente de tous pour presque rien.
:::

:::recap refs=P1,K03/1 kp=IA-504.C4:lot titre="Le lot"
:::

## Remplir les places vides {#S3}

:::exemple ref=K09/3 kp=IA-504.C4:continu pourquoi_apres=1 titre="Les cases perdues"
Quatre demandes : 10, 10, 20 et 80 jetons. On suppose des pas de même durée.
--- etape but="Les cases réservées" ---
On attend la plus longue : 4 places pendant 80 pas, soit 320 cases.
--- etape but="Les cases utiles" ---
$10 + 10 + 20 + 80 = 120$. Donc $120 / 320 = 37{,}5\,\%$. Une seule réponse longue laisse trois places vides.
:::

:::estompe ref=K10 kp=IA-504.C4:continu montrer=0 titre="La même file, deux fois"
**L'idée** : dessine deux lignes, une par place, et remplis-les.
--- etape but="Les lots fixes" ---
Personne n'entre avant la fin du lot.
--- etape but="La première place libre" ---
Qui finit en premier ?
--- etape but="La dernière réponse" ---
D prend la place que C vient de quitter.
--- etape but="Ce qui reste vide" ---
Compte les cases des deux lignes.
:::

:::carte ref=K12 kp=IA-504.C4:continu titre="Un tour de service"
Un pas vient de se terminer.
:::

:::carte ref=K11 kp=IA-504.C4:continu titre="Les lots continus, en code"
Une liste retient quand chaque place sera libre.
:::

:::carte ref=K13 kp=IA-504.C4:continu titre="Quarante réponses jumelles"
Un service qui remplit des fiches, une par une.
:::

:::carte ref=K15 kp=IA-504.C4:continu titre="Le texte se fige"
Lire une question et écrire une réponse occupent la même puce.
:::

:::piege ref=K14 kp=IA-504.C4:continu confiance=oui titre="« Par vingt »"
Le graphique est en couleur, et la barre de droite est immense.
--- apres ---
Que demander aux auteurs ? **Contre quoi ils comparent, et avec quelles longueurs de réponse.** Un gain énorme vient souvent d'un point de comparaison très lent.
:::

:::recap refs=P2,K09/1 kp=IA-504.C4:continu titre="Les lots continus"
:::

## Quand l'attente explose {#S4}

:::exemple ref=K16/3 kp=IA-504.C4:attente pourquoi_apres=1 titre="La part libre"
Sans mémoire : savoir depuis quand une réponse dure n'apprend rien sur ce qui reste. Service de 4 s, usage de 80 %.
--- etape but="La part libre" ---
$1 - 0{,}8 = 0{,}2$.
--- etape but="Le temps passé" ---
$4 / 0{,}2 = 20$ s, dont 16 s d'attente. C'est une moyenne : certains passeront bien plus de temps.
:::

:::estompe ref=K17 kp=IA-504.C4:attente montrer=0 titre="D'où vient la formule"
**L'idée** : se mettre à la place de celui qui arrive.
--- etape but="L'usage" ---
Combien de secondes de travail arrivent en une seconde ?
--- etape but="Ce que l'on trouve en arrivant" ---
Les durées sont sans mémoire : même la réponse en cours prendra encore 2 s en moyenne.
--- etape but="Remplacer N" ---
Une seule inconnue doit rester.
--- etape but="Résoudre" ---
Rassemble les $T$ du même côté.
:::

:::carte ref=K18 kp=IA-504.C4:attente titre="Combien sont là ?"
Pas de calculatrice : un ordre de grandeur suffit pour savoir s'il faut une puce ou cent.
:::

:::carte ref=K19 kp=IA-504.C4:attente titre="La file, en code"
La puce sert une demande à la fois, dans l'ordre d'arrivée.
:::

:::carte ref=K20 kp=IA-504.C4:attente lire=prop-dispersion titre="Quelques réponses très longues"
Arrivées au hasard, une demande servie à la fois. La formule d'avant ne suffit plus.
:::

:::piege ref=K21 kp=IA-504.C4:attente confiance=oui titre="« Encore sous la limite »"
Une puce libre un cinquième du temps, cela fait mauvais effet dans le rapport.
--- apres ---
À quoi sert la part libre ? **À absorber les vagues.** Une tâche sans lecteur pressé, comme résumer des archives la nuit, peut accepter un usage bien plus haut.
:::

:::recap refs=P3,K16/1 kp=IA-504.C4:attente titre="L'attente"
:::

## La mémoire par pages {#S5}

:::exemple ref=K22/3 kp=IA-504.C4:pages pourquoi_apres=1 titre="Réserver le pire"
48 Go libres, 0,5 Mo par jeton, 6 000 jetons au maximum.
--- etape but="Une demande" ---
$0{,}5 \times 6\,000 = 3\,000$ Mo, soit 3 Go.
--- etape but="Le nombre de demandes" ---
$48 / 3 = 16$. Une réponse de 600 jetons bloque pourtant autant de mémoire qu'une réponse de 6 000.
:::

:::estompe ref=K23 kp=IA-504.C4:pages montrer=0 titre="Page après page"
**L'idée** : donner la mémoire au fur et à mesure.
--- etape but="Compter les pages" ---
Une page entamée compte pour une page.
--- etape but="Compter le vide" ---
Compare les cases reçues et les jetons gardés.
--- etape but="Le pire cas" ---
Que contient la dernière page, au minimum ?
:::

:::carte ref=K24 kp=IA-504.C4:pages titre="Les pages, en code"
Chaque demande a ses propres pages.
:::

:::classer ref=K25 kp=IA-504.C4:pages titre="La vie d'une page"
Trois moments d'un service bien rempli.
:::

:::piege ref=K26 kp=IA-504.C4:pages confiance=oui titre="« Autant que l'on veut »"
La mémoire paraît à moitié vide.
--- apres ---
Comment choisir la limite ? **On garde une réserve pour la croissance des réponses déjà entrées.** Trop petite, elle provoque des pauses. Trop grande, elle laisse de la mémoire inutile.
:::

:::recap refs=P4,K22/1 kp=IA-504.C4:pages titre="Les pages"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-504.C4:lot titre="« Quelle taille de lot ? »"
Elle attend un nombre. Tu n'as pas encore le délai promis.
--- apres ---
Demande les données manquantes : **la durée d'un pas selon la taille, et le délai accepté.** Puis donne la méthode, avec un exemple chiffré.
:::

:::predire ref=K28 kp=IA-504.C4:continu titre="« En deux phrases ? »"
Le feutre est déjà dans ta main.
--- apres ---
Ajoute la limite : **« Le gain dépend de la dispersion des longueurs. »** Dessine deux lignes, une réponse courte et une longue : le vide se voit.
:::

:::carte ref=K29 kp=IA-504.C4:attente titre="« Quand s'effondre-t-il ? »"
Le tableau de bord affiche l'usage de la puce, en vert.
:::

:::carte ref=K30 kp=IA-504.C4:pages titre="« Qu'est-ce qui casse ? »"
Le service ouvre au public lundi.
:::

:::recap refs=K03/2,K16/2 kp=IA-504.C4:attente titre="Avant de partir"
:::
