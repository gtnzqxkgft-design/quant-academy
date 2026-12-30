## Dans le brouillard {#S1}

:::mission ref=K01 kp=IA-301.C2:pente retour=S2 titre="Dans le brouillard"
Tu ne vois pas tes chaussures. Le refuge est tout en bas.
--- apres ---
**Presque toute l'IA apprend ainsi : tâter la pente, faire un pas vers le bas, recommencer.** La montagne, c'est la perte. Ta position, ce sont les réglages du modèle.
:::

:::predire ref=K02 kp=IA-301.C2:pas titre="Un pas de géant"
Le bon sens, mais de grandes jambes.
--- apres ---
Le sens ne suffit pas : la **taille du pas** compte autant. Trop petit, on y passe la nuit. Trop grand, on s'éloigne.
:::

## Descendre {#S2}

:::exemple ref=K03/3 kp=IA-301.C2:pente pourquoi_apres=1 titre="La pente d'un seul exemple"
x = 4, y = 8. Le réglage vaut a = 3.
--- etape but="L'erreur" ---
$3 \times 4 - 8 = 4$ : on prédit trop haut.
--- etape but="La pente" ---
$2 \times 4 \times 4 = 32$. Elle est positive : augmenter a augmenterait la perte. Donc on le baisse. Plus x est grand, plus un petit changement de a compte : voilà pourquoi x apparaît.
:::

:::estompe ref=K04 kp=IA-301.C2:pente figure=vallee montrer=0 titre="Un pas complet"
**L'idée** : mesurer la pente, reculer un peu, vérifier.
--- etape but="La pente" ---
Deux fois l'écart au fond.
--- etape but="Le pas" ---
On retire le pas fois la pente.
--- etape but="La vérification" ---
Compare les deux pertes.
:::

:::carte ref=K05 kp=IA-301.C2:pente titre="Pente négative"
La courbe descend vers la droite. Et toi ?
:::

:::carte ref=K06 kp=IA-301.C2:pente titre="Un pas, en Python"
Une seule ligne à compléter. C'est la plus célèbre du métier.
:::

:::piege ref=K07 kp=IA-301.C2:pente confiance=oui titre="« C'est plat, on est arrivés »"
Sous tes pieds, plus aucune pente.
--- apres ---
Que se passe-t-il avec une perte pleine de bosses ? **On peut s'arrêter dans un creux qui n'est pas le plus profond.** On relance alors depuis plusieurs départs.
:::

:::recap refs=P1,K03/1 kp=IA-301.C2:pente titre="La pente"
:::

## La taille du pas {#S3}

:::exemple ref=K08/3 kp=IA-301.C2:pas pourquoi_apres=1 titre="Deux grands pas"
Départ en 20, pas de 0,4.
--- etape but="Le premier" ---
Pente 40. $20 - 0{,}4 \times 40 = 4$.
--- etape but="Le second" ---
Pente 8. $4 - 0{,}4 \times 8 = 0{,}8$. Le pas n'a pas changé, mais la pente a fondu : près du fond, on avance doucement, tout seul.
:::

:::manipuler modele=fonction famille=trinome ref=K09 kp=IA-301.C2:pas titre="Choisis ton pas" a=400 b=-400 c=100 x=0.1 x_min=0 x_max=1.2 x_pas=0.05 y_min=0 y_max=200 nom_x="taille du pas" nom_y="perte après un pas" sans=racines,delta,formule masquer=sommet
La perte vaut 100 au départ. Fais glisser la taille du pas, et regarde la perte après un seul pas.
--- apres ---
À **1**, on se retrouve à la même hauteur, de l'autre côté. **Au-delà de 1, on monte.** Chaque perte a ainsi une taille de pas à ne pas dépasser.
:::

:::estompe ref=K10 kp=IA-301.C2:pas montrer=2 titre="La boucle"
**L'idée** : le même pas, recommencé.
--- etape but="Répéter" ---
Une boucle de n tours.
--- etape but="Mesurer la pente ici" ---
En w, elle vaut deux fois w.
--- etape but="Reculer" ---
On retire le pas fois la pente.
:::

:::classer ref=K11 kp=IA-301.C2:pas titre="Trois courbes de perte"
Le premier écran que regarde un ingénieur le matin.
:::

:::carte ref=K12 kp=IA-301.C2:pas titre="Grand, puis petit ?"
Les deux tailles ont un défaut. Dans quel ordre les prendre ?
:::

:::piege ref=K13 kp=IA-301.C2:pas confiance=oui titre="« Double le pas »"
La démonstration est à dix-huit heures.
--- apres ---
Comment chercher vite ? **Essaie 0,001, 0,01, 0,1 et 1** sur quelques pas seulement. Garde le plus grand qui fait encore baisser la perte.
:::

:::recap refs=P2,K08/2 kp=IA-301.C2:pas titre="Le pas"
:::

## La réponse d'un coup {#S4}

:::exemple ref=K14/3 kp=IA-301.C2:exacte pourquoi_apres=1 titre="Sans aucun pas"
Deux points : (1 ; 8) et (2 ; 11).
--- etape but="En haut" ---
$1 \times 8 + 2 \times 11 = 30$.
--- etape but="En bas" ---
$1 + 4 = 5$, donc $a = 6$. Ce n'est pas la moyenne des deux pentes, 8 et 5,5 : le point le plus loin de zéro pèse plus lourd.
:::

:::estompe ref=K15 kp=IA-301.C2:exacte montrer=0 titre="Où la pente s'annule"
**L'idée** : au fond, c'est plat. On cherche donc où la pente vaut zéro.
--- etape but="La pente au départ" ---
Remplace a par 0.
--- etape but="Le plat" ---
Une équation du premier degré.
--- etape but="La forme" ---
Pense à une cuvette.
:::

:::carte ref=K16 kp=IA-301.C2:exacte titre="Le point moyen"
Une fois la pente connue, la constante est gratuite.
:::

:::carte ref=K17 kp=IA-301.C2:exacte lire=prop-normales titre="Avec des matrices"
Une ligne de NumPy règle toutes les colonnes à la fois.
:::

:::carte ref=K18 kp=IA-301.C2:exacte titre="Deux fois la même colonne"
Une unité américaine s'est glissée dans le tableau.
:::

:::piege ref=K19 kp=IA-301.C2:exacte confiance=oui titre="« Elle ne sert à rien »"
Pourquoi marcher, si l'on peut sauter au fond ?
--- apres ---
Combien coûte la formule ? **Son temps de calcul grandit comme le cube du nombre de colonnes.** Dix fois plus de colonnes : mille fois plus long.
:::

:::recap refs=P3,K14/1 kp=IA-301.C2:exacte titre="La formule exacte"
:::

## Avec de vraies données {#S5}

:::exemple ref=K20/3 kp=IA-301.C2:pratique figure=etroite pourquoi_apres=1 titre="Un âge à l'échelle"
26 ans. Moyenne 40, écart-type 20.
--- etape but="Centrer" ---
$26 - 40 = -14$.
--- etape but="Réduire" ---
$-14 / 20 = -0{,}7$. Après cela, toutes les colonnes tournent autour de zéro, avec la même largeur. Un seul pas convient à toutes.
:::

:::carte ref=K21 kp=IA-301.C2:pratique titre="Elle zigzague"
Vue du ciel, la vallée a une drôle de forme.
:::

:::carte ref=K22 kp=IA-301.C2:pratique titre="Compter les pas"
Une lecture complète du fichier s'appelle une **époque**.
:::

:::carte ref=K23 kp=IA-301.C2:pratique titre="Couper en lots"
On ne lit pas un million de lignes avant de faire un pas.
:::

:::carte ref=K24 kp=IA-301.C2:pratique titre="Cent, ou un million ?"
Pense à un sondage.
:::

:::carte ref=K25 kp=IA-301.C2:pratique titre="Deux courbes qui se séparent"
L'une descend encore. L'autre a fait demi-tour.
:::

:::piege ref=K26 kp=IA-301.C2:pratique confiance=oui titre="« Tout le fichier »"
Un geste d'une ligne, fait trop tôt.
--- apres ---
Quel ordre retenir ? **Séparer, mesurer sur l'apprentissage, appliquer partout.** Le test reçoit la moyenne des autres, jamais la sienne.
:::

:::recap refs=P4,K20/1 kp=IA-301.C2:pratique titre="En pratique"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-301.C2:pente titre="« En deux phrases »"
La question tombe presque toujours.
--- apres ---
S'il en veut plus : **« Le réglage devient : réglage moins pas fois pente. »** Une phrase, et la formule est dite.
:::

:::predire ref=K28 kp=IA-301.C2:pas titre="« nan »"
L'écran affiche trois lettres : *not a number*.
--- apres ---
Regarde les pertes juste avant le nan : **si elles grandissent à chaque pas, le coupable est le pas.**
:::

:::carte ref=K29 kp=IA-301.C2:exacte titre="« Et la formule ? »"
Il attend une limite, pas une préférence.
:::

:::carte ref=K30 kp=IA-301.C2:pratique titre="« Ça ne bouge plus »"
Une perte haute, qui ne bouge plus du tout.
:::

:::recap refs=K20/2,K08/1 kp=IA-301.C2:pratique titre="Avant de partir"
:::
