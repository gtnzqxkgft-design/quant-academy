## La vieille douche {#S1}

:::mission ref=K01 kp=IA-401.C2:pas retour=S2 titre="La vieille douche"
Trop froid, trop chaud, trop froid. Tu connais.
--- apres ---
**La taille du geste décide de tout.** Trop grand, on passe du glacé au brûlant. Trop petit, on y passe la matinée. Un réseau qui apprend vit exactement le même problème, des milliers de fois.
:::

:::predire ref=K02 kp=IA-401.C2:depart titre="Cent copies"
On cherche des idées. On a recruté cent fois la même personne.
--- apres ---
**Des copies identiques restent identiques.** Au départ, on tire donc les poids au sort : le hasard donne à chaque neurone son propre point de vue.
:::

## La taille du pas {#S2}

:::exemple ref=K03/3 kp=IA-401.C2:pas pourquoi_apres=1 titre="Compter les pas"
3 000 exemples, paquets de 30, deux passages.
--- etape but="Un passage" ---
$3\,000 / 30 = 100$ pas.
--- etape but="Deux passages" ---
200. Avec le fichier entier à chaque fois, on n'aurait fait que deux corrections. Les paquets donnent une pente moins précise, mais cent fois plus souvent.
:::

:::manipuler modele=fonction famille=affine ref=K04 kp=IA-401.C2:pas titre="Un seul saut" m=-4 p=1 x=0.05 x_min=0 x_max=0.6 x_pas=0.05 y_min=-1.5 y_max=1.2 nom_x="taille du pas" nom_y="facteur sur l'écart" sans=formule masquer=racines nom_zero="un seul saut"
Augmente le pas. À chaque pas, l'écart au fond est multiplié par ce facteur. Où devient-il nul ?
--- apres ---
**Entre 0 et 0,5, on s'approche. Au-delà, on s'éloigne.** La limite dépend de la courbure : plus le creux est serré, plus le pas doit être petit.
:::

:::estompe ref=K05 kp=IA-401.C2:pas montrer=0 titre="Un pas de trop"
**L'idée** : le même facteur, encore et encore.
--- etape but="Le facteur" ---
Un moins trois.
--- etape but="Trois pas" ---
On multiplie trois fois.
--- etape but="La décision" ---
L'écart grandit. Que changer ?
:::

:::carte ref=K06 kp=IA-401.C2:pas titre="Faire des paquets"
Du premier au dernier, sans en oublier.
:::

:::classer ref=K08 kp=IA-401.C2:pas titre="Trois maladies"
Une courbe, un diagnostic.
:::

:::carte ref=K25 kp=IA-401.C2:pas titre="Dix minutes bien placées"
Avant de lancer une nuit de calcul.
:::

:::piege ref=K07 kp=IA-401.C2:pas confiance=oui titre="« C'est cassé »"
Une courbe en dents de scie. L'équipe s'inquiète.
--- apres ---
Comment y voir clair ? **Trace la moyenne des cinquante derniers pas.** Si elle descend, tout va bien.
:::

:::recap refs=P1,K03/1 kp=IA-401.C2:pas titre="Le pas"
:::

## Prendre de l'élan {#S3}

:::exemple ref=K09/3 kp=IA-401.C2:moment pourquoi_apres=1 titre="La bille prend de la vitesse"
Frein de 0,8. La pente vaut 5, deux fois.
--- etape but="Premier pas" ---
5.
--- etape but="Deuxième pas" ---
$0{,}8 \times 5 + 5 = 9$. La pente n'a pas changé, mais on va presque deux fois plus vite. C'est l'élan. En anglais, on dit *momentum*.
:::

:::carte ref=K11 kp=IA-401.C2:moment figure=vallee titre="La vallée étroite"
Sans élan, le chemin ressemble à ça. Et avec ?
:::

:::carte ref=K10 kp=IA-401.C2:moment lire=prop-vitesse titre="La vitesse de croisière"
Elle monte, mais pas sans fin.
:::

:::estompe ref=K12 kp=IA-401.C2:moment montrer=2 titre="Deux lignes de plus"
**L'idée** : on ne suit plus la pente, on suit la vitesse.
--- etape but="Au départ" ---
La vitesse est nulle.
--- etape but="Avancer" ---
Le poids recule de pas × vitesse.
--- etape but="La vitesse" ---
Un reste d'élan, et quoi d'autre ?
:::

:::carte ref=K14 kp=IA-401.C2:moment titre="Une mémoire courte"
0,9, puis 0,81, puis 0,73…
:::

:::piege ref=K13 kp=IA-401.C2:moment confiance=oui titre="« Jamais coincé »"
La bille roule vite. Rien ne l'arrête.
--- apres ---
Est-ce grave d'être dans un creux moyen ? **Souvent non.** Dans un grand réseau, beaucoup de creux donnent des résultats voisins. On juge en validation.
:::

:::recap refs=P2,K09/1 kp=IA-401.C2:moment titre="L'élan"
:::

## Un pas par poids {#S4}

:::exemple ref=K15/3 kp=IA-401.C2:adam pourquoi_apres=1 titre="Comparée à d'habitude"
Pente 10, taille habituelle 4, pas 0,2.
--- etape but="La pente relative" ---
$10 / 4 = 2{,}5$ : deux fois et demie plus que d'habitude.
--- etape but="Le déplacement" ---
$0{,}2 \times 2{,}5 = 0{,}5$. Si toutes les pentes étaient mille fois plus grandes, le résultat serait le même. C'est ce qui rend Adam facile à régler.
:::

:::estompe ref=K16 kp=IA-401.C2:adam montrer=0 titre="Redresser le début"
**L'idée** : une moyenne partie de zéro est en retard.
--- etape but="Le premier pas" ---
Un dixième de la pente.
--- etape but="La correction" ---
On divise par ce dixième.
--- etape but="Plus tard" ---
Le carré de 0,9 se rapproche de zéro.
:::

:::carte ref=K17 kp=IA-401.C2:adam titre="Adam, en huit lignes"
Il ne manque que le dernier geste.
:::

:::carte ref=K20 kp=IA-401.C2:adam titre="500, −3 et 0,02"
Trois pentes, un seul pas.
:::

:::carte ref=K18 kp=IA-401.C2:adam titre="Le mot rare"
Dix mille lignes sans lui. Puis le voilà.
:::

:::piege ref=K19 kp=IA-401.C2:adam confiance=oui titre="« Tout seul »"
Un outil moderne, réglé par des experts.
--- apres ---
Et par où commencer ? **0,001 est un bon premier essai pour Adam.** Ensuite, fais ton essai court, comme pour les autres.
:::

:::recap refs=P3,K15/1 kp=IA-401.C2:adam titre="Adam"
:::

## Bien partir {#S5}

:::exemple ref=K21/3 kp=IA-401.C2:depart figure=signal pourquoi_apres=1 titre="La taille du signal"
500 entrées de variance 1, poids de variance 0,01.
--- etape but="Un terme" ---
0,01.
--- etape but="Le total" ---
$500 \times 0{,}01 = 5$. Le signal est déjà cinq fois plus dispersé, après une seule couche. Sur le dessin, chaque barre est la taille du signal dans une couche.
:::

:::carte ref=K24 kp=IA-401.C2:depart titre="Trois couches plus loin"
Cent entrées, des poids de variance 0,02.
:::

:::carte ref=K22 kp=IA-401.C2:depart lire=prop-variance titre="La bonne taille"
La coupure jette la moitié du signal. Il faut compenser.
:::

:::carte ref=K23 kp=IA-401.C2:depart titre="Tout à zéro"
C'est propre, c'est simple. Et ensuite ?
:::

:::piege ref=K26 kp=IA-401.C2:depart confiance=oui titre="« Il en faut soixante »"
Trente couches, zéro progrès. On double.
--- apres ---
Que chercher ? **Une taille à peu près constante d'une couche à l'autre.** Si elle s'effondre ou explose, le départ est en cause, pas la profondeur.
:::

:::recap refs=P4,K21/1 kp=IA-401.C2:depart titre="Le départ"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-401.C2:pas titre="« Le pas ? »"
Il attend une façon de faire.
--- apres ---
Ajoute ce que tu regardes : **« Je trace la perte d'apprentissage et celle de validation, toujours ensemble. »**
:::

:::predire ref=K28 kp=IA-401.C2:moment titre="« Le moment ? »"
Un mot trompeur. Commence par une image.
--- apres ---
Donne l'ordre de grandeur : **« Avec un frein de 0,9, il se souvient d'une dizaine de pas. »**
:::

:::carte ref=K29 kp=IA-401.C2:adam titre="« Adam ? »"
Deux idées, une phrase chacune.
:::

:::carte ref=K30 kp=IA-401.C2:depart titre="« Pourquoi pas zéro ? »"
Pense aux cent employés.
:::

:::recap refs=K10/2,K22/2 kp=IA-401.C2:depart titre="Avant de partir"
:::
