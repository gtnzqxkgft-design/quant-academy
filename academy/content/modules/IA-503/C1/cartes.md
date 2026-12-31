## Avant d'appuyer sur « lancer » {#S1}

:::mission ref=K01 kp=IA-503.C1:memoire retour=S3 titre="28 Go dans 80 Go"
La carte est louée à l'heure. Le bouton est sous ton doigt.
--- apres ---
**Un modèle qui apprend prend plus de place qu'un modèle qui répond.** Quatre nombres par poids, au lieu d'un. Cette multiplication tient sur un coin de papier, et elle évite une nuit perdue.
:::

:::predire ref=K02 kp=IA-503.C1:compter titre="Deux fois plus large"
Un seul réglage change dans le fichier.
--- apres ---
**La taille suit le carré de la largeur.** Doubler les couches double les poids. Doubler la largeur les quadruple. Ce carré explique presque toute la taille des grands modèles.
:::

## Compter les poids {#S2}

:::exemple ref=K03/3 kp=IA-503.C1:compter pourquoi_apres=1 titre="Une couche, six matrices"
La largeur vaut 100.
--- etape but="L'attention" ---
Questions, clés, valeurs, sortie : $4 \times 100 \times 100 = 40\,000$.
--- etape but="Le bloc dense" ---
$2 \times 100 \times 400 = 80\,000$.
--- etape but="La couche" ---
$120\,000$, soit $12 \times 100^2$. Le 12 vient de 4 et de 8, et il ne dépend pas de la largeur.
:::

:::predire ref=K04 kp=IA-503.C1:compter titre="Huit têtes"
Huit regards sur la même phrase.
--- apres ---
**Les têtes se partagent la largeur.** On peut donc compter une couche sans demander combien elle a de têtes, tant que leurs largeurs réunies font $d$.
:::

:::manipuler modele=fonction famille=affine ref=K05 kp=IA-503.C1:compter titre="Empiler des couches" m=0.2 p=1 x=10 x_min=0 x_max=80 x_pas=1 y_min=0 y_max=20 nom_x="couches" nom_y="milliards de poids" niveau=9 sans=formule,racines masquer=antecedent
Ajoute des couches. Où la droite atteint-elle 9 milliards ?
--- apres ---
**Sans aucune couche, le modèle pèse déjà quelque chose.** C'est la table des jetons. Ensuite, chaque couche ajoute le même poids.
:::

:::carte ref=K06 kp=IA-503.C1:compter lire=def-couche titre="Le compteur de poids"
Trois nombres entrent, un seul sort.
:::

:::estompe ref=K07 kp=IA-503.C1:compter montrer=0 titre="Retrouver GPT-3"
**L'idée** : partir de deux nombres publics, et comparer au total annoncé.
--- etape but="Une couche" ---
Douze fois le carré de la largeur.
--- etape but="Toutes les couches" ---
Elles ont la même taille.
--- etape but="Ce qui manque" ---
Compare l'écart au poids d'une couche.
:::

:::carte ref=K09 kp=IA-503.C1:compter titre="Vérifier une annonce"
Un article, un tableau, un crayon.
:::

:::piege ref=K08 kp=IA-503.C1:compter confiance=oui titre="Quatre contre deux"
Il a compté les matrices sur le schéma.
--- apres ---
Quelle largeur cachée donnerait l'égalité ? **$2d$.** Avec $4d$, le bloc dense prend les deux tiers de la couche.
:::

:::recap refs=P1,K03/1 kp=IA-503.C1:compter titre="Les poids"
:::

## La mémoire de chaque poids {#S3}

:::predire ref=K11 kp=IA-503.C1:memoire titre="Mille petits ajouts"
Une calculette bon marché, et beaucoup de patience.
--- apres ---
**Une correction se perd quand elle est trop petite par rapport au poids.** La machine fait de même, en base 2, avec plus de chiffres. On calcule donc souvent en 16 bits, avec une copie plus précise à côté.
:::

:::exemple ref=K10/3 kp=IA-503.C1:memoire pourquoi_apres=1 titre="Quatre nombres par poids"
3 milliards de poids, 4 octets par nombre.
--- etape but="Le modèle seul" ---
$3 \times 4 = 12$ Go.
--- etape but="Pour apprendre" ---
Le poids, son gradient, la moyenne des gradients, la moyenne de leurs carrés : quatre nombres.
--- etape but="Le total" ---
$4 \times 12 = 48$ Go, avant même de lire un texte.
:::

:::carte ref=K12 kp=IA-503.C1:memoire titre="La calculette, en code"
La même correction, à côté de 1, puis à côté de 0,001.
:::

:::estompe ref=K13 kp=IA-503.C1:memoire montrer=0 titre="Le gain attendu"
**L'idée** : compter chaque jeu de nombres avec ses propres octets.
--- etape but="Ce qui est court" ---
Les poids de travail et les gradients.
--- etape but="Ce qui reste long" ---
Trois nombres par poids chez l'optimiseur.
--- etape but="La comparaison" ---
Écris les deux totaux avant de répondre.
:::

:::piege ref=K14 kp=IA-503.C1:memoire confiance=oui titre="« Autant que l'on veut »"
Le service ouvre lundi. Il reste 10 Go libres.
--- apres ---
Qu'est-ce qui remplit la carte, alors ? **La longueur des conversations, autant que leur nombre.** Le poids du modèle ne suffit plus à décider.
:::

:::carte ref=K15 kp=IA-503.C1:memoire titre="Le prix d'une conversation"
Une seule personne écrit, longuement.
:::

:::recap refs=P2,K10/1 kp=IA-503.C1:memoire titre="La mémoire"
:::

## Les opérations d'un jeton {#S4}

:::predire ref=K17 kp=IA-503.C1:calcul titre="Aller, retour"
Le même chemin, dans les deux sens.
--- apres ---
**Un aller, puis l'équivalent de deux allers.** C'est pourquoi apprendre d'un jeton coûte environ trois fois plus d'opérations que le lire.
:::

:::exemple ref=K16/3 kp=IA-503.C1:calcul pourquoi_apres=1 titre="La règle de six"
7 milliards de poids, un seul jeton.
--- etape but="L'aller" ---
$2 \times 7 = 14$ milliards : une multiplication et une addition par poids.
--- etape but="Le retour" ---
Deux allers : 28 milliards.
--- etape but="Le total" ---
42 milliards d'opérations. La règle compte les poids des matrices, et rien d'autre.
:::

:::estompe ref=K18 kp=IA-503.C1:calcul montrer=0 titre="D'où vient le six ?"
**L'idée** : tout compter sur une matrice de 3 sur 2.
--- etape but="L'aller" ---
Une sortie, puis l'autre.
--- etape but="L'erreur qui remonte" ---
Une entrée, puis les autres.
--- etape but="Le retour entier" ---
Chaque poids reçoit sa correction, ajoutée au total.
--- etape but="Par poids" ---
Combien de poids dans cette matrice ?
:::

:::carte ref=K20 kp=IA-503.C1:calcul titre="Quand la règle échoue"
Le texte s'allonge. Les poids, eux, ne bougent pas.
:::

:::carte ref=K19 kp=IA-503.C1:calcul lire=prop-scores titre="La part des scores"
Un contexte court, puis un très long.
:::

:::piege ref=K21 kp=IA-503.C1:calcul confiance=oui titre="« Elle marche sur GPT-3 »"
Il montre deux nombres presque égaux.
--- apres ---
Comment tester la règle pour de bon ? **Compter les opérations d'un modèle étroit qui lit un long texte.** On cherche le cas où elle devrait rater.
:::

:::recap refs=P3,K16/1 kp=IA-503.C1:calcul titre="Les opérations"
:::

## Du compte au calendrier {#S5}

:::predire ref=K22 kp=IA-503.C1:estimer titre="Sur ton ordinateur"
Pas de calculette. Juste des puissances de dix.
--- apres ---
**Un ordre de grandeur suffit pour renoncer.** À dix pour cent près ou du simple au double, la décision est la même. On affine seulement quand la réponse est proche de la limite.
:::

:::exemple ref=K23/3 kp=IA-503.C1:estimer pourquoi_apres=1 titre="La vitesse que l'on obtient"
1 200 pétaflops-jours, 40 cartes, 25 % de vitesse utile.
--- etape but="La vitesse réelle" ---
$40 \times 0{,}25 = 10$ pétaflops par seconde.
--- etape but="La durée" ---
$1\,200 / 10 = 120$ jours. Avec la vitesse annoncée, on aurait promis 30 jours, et livré trois mois en retard.
:::

:::estompe ref=K24 kp=IA-503.C1:estimer montrer=0 titre="Le coût de GPT-3"
**L'idée** : un jeton, tous les jetons, puis une unité lisible.
--- etape but="Un jeton" ---
Six opérations par poids.
--- etape but="Tous les jetons" ---
Les exposants s'additionnent.
--- etape but="L'unité" ---
Une division, et les exposants se soustraient.
:::

:::carte ref=K25 kp=IA-503.C1:estimer titre="Un planning trop beau"
Le programme tourne sans erreur. Le chef est ravi. Pas toi.
:::

:::piege ref=K26 kp=IA-503.C1:estimer confiance=oui titre="« Fini demain »"
La division tombe juste.
--- apres ---
D'où tirer la part utile ? **D'un court essai sur les vraies machines.** On compte les jetons traités en une heure, et on compare à la vitesse annoncée.
:::

:::recap refs=P4,K23/1 kp=IA-503.C1:estimer titre="Les jours"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-503.C1:compter titre="« De tête ? »"
Elle a retiré la calculatrice de la table.
--- apres ---
Dis aussi ce que tu laisses de côté : **« Sans la table du vocabulaire, ni les biais. »** On juge autant la méthode que le nombre.
:::

:::predire ref=K28 kp=IA-503.C1:memoire titre="« Avec 16 Go ? »"
Il attend un nombre, et une raison.
--- apres ---
En deux phrases : **« Seize octets par poids à l'entraînement. J'ajoute les résultats de l'aller : jetons du lot, fois couches, fois largeur, fois une dizaine de vecteurs, à vérifier dans le code. »**
:::

:::carte ref=K29 kp=IA-503.C1:calcul titre="« Et avec un long contexte ? »"
La question qui sépare la formule de sa raison.
:::

:::carte ref=K30 kp=IA-503.C1:estimer titre="« Que demandez-vous ? »"
Un tableau d'article, imprimé en couleur.
:::

:::recap refs=K10/2,K23/2 kp=IA-503.C1:estimer titre="Avant de partir"
:::
