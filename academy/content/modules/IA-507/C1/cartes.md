## Une courbe pour ce soir {#S1}

:::mission ref=K01 kp=IA-507.C1:schema retour=S5 titre="Une courbe pour ce soir"
Un thé refroidit. On te demande sa température, minute par minute, pour la prochaine heure.
--- apres ---
**Mettre une équation dans une perte ne remplace pas un bon calcul classique.** Avec la loi et le départ, Euler répond en quelques centaines de pas. Le réseau mérite un essai quand quelque chose manque, par exemple une constante que des mesures peuvent fixer.
:::

:::predire ref=K02 kp=IA-507.C1:ecart titre="La courbe du collègue"
Il a l'air sûr de lui. Aucune formule sur la feuille.
--- apres ---
**Une équation est un correcteur.** Elle ne donne pas la réponse, mais elle note n'importe quelle proposition. C'est cette note que l'on va faire apprendre à un réseau.
:::

## Ce qui reste à gauche {#S2}

:::exemple ref=K03/3 kp=IA-507.C1:ecart pourquoi_apres=1 titre="Noter une droite"
La droite $1 - 0{,}6\,t$, en $t = 0{,}5$.
--- etape but="La pente" ---
Elle vaut $-0{,}6$ partout.
--- etape but="La hauteur" ---
$1 - 0{,}6 \times 0{,}5 = 0{,}7$.
--- etape but="Le résidu" ---
$-0{,}6 + 0{,}7 = 0{,}1$. La loi demandait une pente de $-0{,}7$ : la droite descend un peu trop lentement.
:::

:::carte ref=K04 kp=IA-507.C1:ecart titre="Zéro partout"
Le contrôle est passé mille fois. Mille zéros.
:::

:::carte ref=K07 kp=IA-507.C1:ecart titre="La pente d'un neurone"
Un réseau est une courbe avec des réglages.
:::

:::carte ref=K05 kp=IA-507.C1:ecart lire=def-residu titre="Quelle dérivée ?"
Il y en a plusieurs dans un réseau.
:::

:::carte ref=K06 kp=IA-507.C1:ecart titre="Le résidu, en code"
Un seul neurone, deux réglages, un instant.
:::

:::classer ref=K08 kp=IA-507.C1:ecart titre="La loi, le départ"
Trois courbes se présentent.
:::

:::recap refs=P1,K03/1 kp=IA-507.C1:ecart titre="Le résidu"
:::

## Une perte sans mesures {#S3}

:::predire ref=K09 kp=IA-507.C1:perte titre="Aucune donnée"
Le dossier des mesures est vide.
--- apres ---
**On choisit des instants de contrôle, et on y calcule le résidu.** Pour ces instants, il ne faut aucune valeur connue. Le départ, lui, reste une information que l'on fournit.
:::

:::exemple ref=K10/3 kp=IA-507.C1:perte pourquoi_apres=1 titre="Deux termes, une note"
Résidus 0,1 et −0,3. Le départ est raté de 0,2.
--- etape but="La loi" ---
$(0{,}01 + 0{,}09)/2 = 0{,}05$.
--- etape but="Le départ" ---
$0{,}2^2 = 0{,}04$.
--- etape but="La perte" ---
$0{,}05 + 0{,}04 = 0{,}09$. Les carrés empêchent un résidu négatif d'en cacher un positif.
:::

:::estompe ref=K12 kp=IA-507.C1:perte montrer=0 titre="Le minimum, à la main"
**L'idée** : un seul réglage, donc une seule dérivée à annuler.
--- etape but="Le second résidu" ---
La pente, plus la hauteur en $t = 1$.
--- etape but="La dérivée" ---
Deux carrés, dérivés l'un après l'autre.
--- etape but="La pente" ---
Une équation du premier degré.
--- etape but="La prédiction" ---
Retour à la droite.
:::

:::carte ref=K11 kp=IA-507.C1:perte lire=def-perte titre="La perte, en code"
Une droite, une liste d'instants, une note.
:::

:::carte ref=K13 kp=IA-507.C1:perte titre="Un tour d'entraînement"
Six gestes, répétés des milliers de fois.
:::

:::carte ref=K15 kp=IA-507.C1:perte lire=prop-borne titre="Un résidu qui ne part pas"
L'entraînement s'est arrêté trop tôt.
:::

:::piege ref=K14 kp=IA-507.C1:perte confiance=oui titre="« 0,0001 de la vraie »"
Le chiffre est déjà dans la présentation.
--- apres ---
Quand un petit résidu donne-t-il une petite erreur ? **Pour $y' = -y$, s'il est petit partout et si le départ est juste.** Pour $y' = y$, la loi amplifie l'erreur : après cinq unités de temps, elle peut valoir 147 fois le résidu.
:::

:::recap refs=P2,K10/1 kp=IA-507.C1:perte titre="La perte"
:::

## Quand un terme écrase l'autre {#S4}

:::predire ref=K16 kp=IA-507.C1:equilibre titre="Un terme en moins"
« Ce terme nous ralentit », dit quelqu'un.
--- apres ---
**Le résidu seul laisse passer trop de courbes.** Et un terme trop léger est presque un terme absent : c'est la suite.
:::

:::exemple ref=K17/3 kp=IA-507.C1:equilibre pourquoi_apres=1 titre="Le poids tire vers zéro"
La loi pèse 4, le départ pèse 1.
--- etape but="La dérivée" ---
$8c + 2(c - 1) = 0$.
--- etape but="Le minimum" ---
$5c = 1$, donc $c = 0{,}2$. Le départ voulait 1. Avec un modèle trop pauvre, le terme lourd décide presque seul.
:::

:::carte ref=K18 kp=IA-507.C1:equilibre titre="Une loi très rapide"
Deux termes, deux échelles.
:::

:::carte ref=K20 kp=IA-507.C1:equilibre titre="Le terme lourd et le pas"
Un réglage, une perte, une descente.
:::

:::estompe ref=K19 kp=IA-507.C1:equilibre montrer=0 titre="Perte nulle, courbe fausse"
**L'idée** : une bosse cachée entre les contrôles.
--- etape but="Aux instants choisis" ---
Que valent les sinus aux nombres entiers ?
--- etape but="Entre deux" ---
La bosse, au quart du chemin.
--- etape but="Le résidu caché" ---
La pente ajoutée, plus la hauteur ajoutée.
--- etape but="Le contrôle" ---
Comment la voir la prochaine fois ?
:::

:::piege ref=K21 kp=IA-507.C1:equilibre confiance=oui titre="« Elle ne marche donc pas »"
Il a lu le résumé dans le train.
--- apres ---
Que faire avant d'essayer sur un cas dur ? **Partir d'un cas facile dont on connaît la solution, puis durcir peu à peu.** On voit alors où l'apprentissage casse.
:::

:::recap refs=P3,K17/1 kp=IA-507.C1:equilibre titre="L'équilibre"
:::

## Face au calcul classique {#S5}

:::exemple ref=K22/3 kp=IA-507.C1:schema pourquoi_apres=1 titre="Deux pas d'Euler"
Un pas de 0,1, départ 1.
--- etape but="Le premier pas" ---
$1 - 0{,}1 \times 1 = 0{,}9$.
--- etape but="Le deuxième pas" ---
$0{,}9 - 0{,}1 \times 0{,}9 = 0{,}81$. La vraie valeur, $e^{-0{,}2}$, est proche de 0,819. Deux multiplications, aucun entraînement.
:::

:::manipuler ref=K23 kp=IA-507.C1:schema modele=fonction famille=exponentielle u0=50 taux=-0.2 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=50 niveau=25.6 nom_x="pas d'Euler" nom_y="écart en degrés" sans=formule masquer=antecedent titre="Le thé, pas à pas"
Avance le curseur. Quand la courbe touche-t-elle la ligne ?
--- apres ---
**Euler suit la loi par construction, à un petit pas près.** Le réseau, lui, doit la découvrir en corrigeant ses poids.
:::

:::carte ref=K24 kp=IA-507.C1:schema titre="L'erreur d'Euler, en code"
Le calcul classique a aussi ses limites.
:::

:::carte ref=K25 kp=IA-507.C1:schema titre="Compter l'effort"
Deux factures de calcul, côte à côte.
:::

:::piege ref=K26 kp=IA-507.C1:schema confiance=oui titre="« Il gagne »"
Une phrase, tirée d'un article entier.
--- apres ---
Où le réseau garde-t-il une chance ? **Quand la loi a un trou.** On ajoute à la perte un troisième terme, l'écart aux mesures, et la constante inconnue s'apprend avec les poids.
:::

:::recap refs=P4,K22/1 kp=IA-507.C1:schema titre="La comparaison"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-507.C1:ecart titre="« C'est quoi ? »"
La question d'ouverture.
--- apres ---
Donne aussi la limite : **« L'équation y est une pénalité. Le réseau peut encore la violer un peu. »**
:::

:::predire ref=K28 kp=IA-507.C1:perte titre="« Où regardez-vous ? »"
Elle dessine un axe du temps au tableau.
--- apres ---
Raconte la bosse cachée : **une perte nulle aux instants 1, 2 et 3, et une erreur de 1,5 entre eux.** Un exemple chiffré vaut mieux qu'un principe.
:::

:::carte ref=K29 kp=IA-507.C1:equilibre titre="« Le départ est raté »"
Il montre une courbe qui commence à 0,6.
:::

:::carte ref=K30 kp=IA-507.C1:schema titre="« Alors, à quoi bon ? »"
Il vient de lire que le calcul classique gagne souvent.
:::

:::recap refs=K10/2,K17/2 kp=IA-507.C1:perte titre="Avant de partir"
:::
