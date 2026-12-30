## Le trophée {#S1}

:::mission ref=K01 kp=IA-401.C7:attention retour=S3 titre="Le trophée"
Une phrase, un pronom, deux objets.
--- apres ---
**Comprendre un mot, c'est savoir lesquels relire.** Pour « il », tu as regardé « trophée » et « grand ». L'attention fait ce geste avec des nombres, pour tous les mots à la fois.
:::

:::predire ref=K02 kp=IA-401.C7:memoire titre="Une seule page"
Tu gommes, tu réécris, tu gommes encore.
--- apres ---
**Une mémoire que l'on réécrit sans cesse oublie le début.** Les premiers réseaux qui lisaient avaient exactement ce défaut. Tu vas voir comment on l'a contourné.
:::

## Lire mot après mot {#S2}

:::exemple ref=K03/3 kp=IA-401.C7:memoire figure=deroule pourquoi_apres=1 titre="Un mot de plus"
Garde 0,2. Ancienne mémoire 5. Entrée 1, multipliée par 3.
--- etape but="Ce qu'on garde" ---
$0{,}2 \times 5 = 1$.
--- etape but="Ce qu'on ajoute" ---
$3 \times 1 = 3$. Total : 4. La même règle recommence au mot suivant, avec les mêmes nombres. C'est ce qu'on appelle un réseau **récurrent**.
:::

:::estompe ref=K05 kp=IA-401.C7:memoire montrer=0 titre="Trois mots"
**L'idée** : la moitié de l'ancienne mémoire, plus l'entrée.
--- etape but="Premier mot" ---
La mémoire était vide.
--- etape but="Deuxième mot" ---
L'entrée est nulle, mais la mémoire vit encore.
--- etape but="Troisième mot" ---
On recommence, avec ce qui reste.
:::

:::carte ref=K04 kp=IA-401.C7:memoire lire=prop-trace titre="La trace du premier"
Chaque mot efface un peu les autres.
:::

:::carte ref=K06 kp=IA-401.C7:memoire titre="Une ligne qui lit"
Une boucle, une mémoire.
:::

:::carte ref=K07 kp=IA-401.C7:memoire titre="Toujours les mêmes poids"
Une phrase peut être courte ou longue.
:::

:::piege ref=K08 kp=IA-401.C7:memoire confiance=oui titre="« Une mémoire plus grande »"
L'idée semble évidente. Tout le monde l'a eue.
--- apres ---
Alors, que faire ? **Ne plus tout résumer : garder tous les mots, et aller relire le bon.** C'est la section suivante.
:::

:::carte ref=K09 kp=IA-401.C7:memoire titre="Des portes"
On n'efface plus tout, tout le temps.
:::

:::recap refs=P1,K03/1 kp=IA-401.C7:memoire titre="La mémoire"
:::

## Regarder au bon endroit {#S3}

:::exemple ref=K10/3 kp=IA-401.C7:attention figure=regard pourquoi_apres=1 titre="Un mélange"
Valeurs 20 et 10, poids 0,9 et 0,1.
--- etape but="Chacun sa part" ---
$0{,}9 \times 20 = 18$ et $0{,}1 \times 10 = 1$.
--- etape but="Le mélange" ---
19 en tout : presque la valeur du mot regardé. La distance entre les mots n'entre nulle part dans le calcul. Un mot vieux de mille pages compte autant que le voisin.
:::

:::classer ref=K13 kp=IA-401.C7:attention titre="La bibliothèque"
Trois rôles, un seul livre.
:::

:::carte ref=K11 kp=IA-401.C7:attention titre="Un score"
La question de l'un rencontre la clé de l'autre.
:::

:::carte ref=K14 kp=IA-401.C7:attention titre="Aucune préférence"
Que fait-on quand rien ne dépasse ?
:::

:::estompe ref=K12 kp=IA-401.C7:attention montrer=2 titre="L'attention en quatre lignes"
**L'idée** : comparer, transformer en parts, mélanger.
--- etape but="Comparer" ---
La question multiplie chaque clé. Une puissance rend le tout positif.
--- etape but="Mélanger" ---
Chaque valeur est multipliée par son poids.
--- etape but="Des parts" ---
Par quoi diviser pour que les poids fassent 1 ?
:::

:::piege ref=K15 kp=IA-401.C7:attention confiance=oui titre="« À cause de lui »"
Le graphique est joli. Le mot est tout rouge.
--- apres ---
Comment montrer une vraie cause ? **On change une chose, et on regarde l'effet.** Sans le mot, la réponse bouge-t-elle ? C'est la seule question qui compte.
:::

:::recap refs=P2,K11/2 kp=IA-401.C7:attention titre="L'attention"
:::

## Le transformeur {#S4}

:::exemple ref=K16/3 kp=IA-401.C7:transformeur pourquoi_apres=1 titre="Combien de regards ?"
50 mots, 2 têtes.
--- etape but="Une tête" ---
$50 \times 50 = 2\,500$ scores.
--- etape but="Toutes les têtes" ---
$2 \times 2\,500 = 5\,000$. Chaque tête a ses propres poids, donc sa façon de regarder. Leurs résultats sont mis bout à bout, puis mélangés.
:::

:::carte ref=K17 kp=IA-401.C7:transformeur titre="Du texte à la réponse"
Cinq étapes. Les deux du milieu se répètent.
:::

:::carte ref=K18 kp=IA-401.C7:transformeur lire=prop-ordre titre="Qui poursuit qui ?"
Les mêmes mots. Pas la même histoire.
:::

:::carte ref=K20 kp=IA-401.C7:transformeur titre="Ne regarde pas la suite"
On apprend à deviner le mot suivant.
:::

:::piege ref=K21 kp=IA-401.C7:transformeur confiance=oui titre="« Comme nous »"
On imagine un petit doigt qui suit les lignes.
--- apres ---
D'où vient alors l'ordre ? **On ajoute à chaque mot des nombres qui disent sa place.** Sans eux, les deux phrases du chat et du chien seraient identiques.
:::

:::recap refs=P3,K16/1 kp=IA-401.C7:transformeur titre="Le transformeur"
:::

## Quel réseau pour quoi ? {#S5}

:::exemple ref=K23/3 kp=IA-401.C7:choisir pourquoi_apres=1 titre="Dix fois plus long"
Un texte dix fois plus long.
--- etape but="Les mots" ---
Dix fois plus de mots posent leur question.
--- etape but="Les regards" ---
Chacun regarde dix fois plus de mots : 100 fois plus de scores. Voilà pourquoi les textes longs coûtent cher, et pourquoi tant de chercheurs essaient de réduire ce carré.
:::

:::classer ref=K22 kp=IA-401.C7:choisir titre="Trois projets, trois outils"
Regarde la forme des données, pas la mode.
:::

:::manipuler modele=fonction famille=affine ref=K19 kp=IA-401.C7:choisir titre="Un mot après l'autre" m=0.01 p=0.5 x=50 x_min=0 x_max=400 x_pas=10 y_min=0 y_max=5 nom_x="mots lus" nom_y="secondes" niveau=3 sans=formule,racines masquer=antecedent
Avance dans le texte. Où en est-il après 3 secondes ?
--- apres ---
**Lire à la suite, c'est attendre.** Mille machines n'y changent rien : le mot 200 a besoin du mot 199. L'attention, elle, se partage entre toutes les machines.
:::

:::carte ref=K24 kp=IA-401.C7:choisir titre="Mille mains"
Une carte graphique fait des milliers de calculs à la fois.
:::

:::carte ref=K25 kp=IA-401.C7:choisir titre="500 messages"
Le client les a classés à la main. C'est tout ce qu'il a.
:::

:::piege ref=K26 kp=IA-401.C7:choisir confiance=oui titre="« Dans tous mes projets »"
C'est le réseau dont tout le monde parle.
--- apres ---
Comment décider ? **Essaie d'abord le modèle simple, et note son résultat.** Le grand réseau devra le battre, et valoir son prix.
:::

:::recap refs=P4,K23/1 kp=IA-401.C7:choisir titre="Le choix"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-401.C7:memoire titre="« Leur limite ? »"
Pense à la page que tu gommes.
--- apres ---
Enchaîne : **« L'attention répond aux deux : elle relit tout, et tout se calcule en même temps. Le prix, c'est le carré de la longueur. »**
:::

:::predire ref=K28 kp=IA-401.C7:attention titre="« En une phrase »"
Il chronomètre.
--- apres ---
Garde l'image de la bibliothèque pour quelqu'un qui n'est pas du métier. **La question, l'étiquette, le contenu.**
:::

:::carte ref=K29 kp=IA-401.C7:transformeur titre="« Plusieurs têtes ? »"
Une seule paire d'yeux ne suffit pas.
:::

:::carte ref=K30 kp=IA-401.C7:choisir titre="« Un million de mots »"
Il espère que tu connais le prix.
:::

:::recap refs=K04/2,K16/2 kp=IA-401.C7:transformeur titre="Avant de partir"
:::
