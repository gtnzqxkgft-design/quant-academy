## Mille périodes {#S1}

:::mission ref=K01 kp=IA-507.C3:derive retour=S2 titre="Lequel laisses-tu tourner ?"
Le calcul part ce soir. Personne ne le regardera avant lundi.
--- apres ---
**Le sens d'une erreur compte plus que sa taille.** Un gain de 1 % par période, répété mille fois, multiplie l'énergie par environ 21 000. Un écart de 3 % qui revient reste un écart de 3 %.
:::

:::predire ref=K02 kp=IA-507.C3:apprendre titre="Il se relit lui-même"
Au premier pas, on ne voit aucune différence avec le vrai pendule.
--- apres ---
**Une bonne prédiction à chaque pas ne suffit pas.** L'énergie sert de témoin : sans frottement, elle doit rester la même. Si elle glisse, les petites erreurs poussent dans le même sens.
:::

## L'énergie qui dérive {#S2}

:::carte ref=K03 kp=IA-507.C3:derive titre="Un nombre à surveiller"
Pour de petits balancements, un pendule se comporte comme ce ressort.
:::

:::exemple ref=K04/3 kp=IA-507.C3:derive pourquoi_apres=1 titre="Un pas, et déjà trop"
Départ : position 1, vitesse 0. Le pas vaut 0,6.
--- etape but="Le nouvel état" ---
Position : $1 + 0{,}6 \times 0 = 1$. Vitesse : $0 - 0{,}6 \times 1 = -0{,}6$.
--- etape but="Son énergie" ---
$(1 + 0{,}36)/2 = 0{,}68$. Elle valait $0{,}5$. Le vrai ressort, lui, n'aurait rien gagné.
:::

:::estompe ref=K05 kp=IA-507.C3:derive montrer=0 titre="Est-ce vrai partout ?"
**L'idée** : développer deux carrés, puis regarder ce qui s'annule.
--- etape but="Le premier carré" ---
Il a trois termes.
--- etape but="La somme" ---
Deux termes sont opposés.
--- etape but="En nombres" ---
Un petit pas, une petite hausse.
:::

:::carte ref=K06 kp=IA-507.C3:derive lire=prop-euler titre="Mesurer la dérive"
Le programme compare la fin au départ.
:::

:::manipuler ref=K07 kp=IA-507.C3:derive modele=fonction famille=exponentielle u0=256 taux=0.25 x=1 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=1000 niveau=625 nom_x="nombre de pas" nom_y="énergie" sans=formule masquer=antecedent titre="La courbe qui s'envole"
Avance pas à pas. Où la courbe touche-t-elle le niveau ?
--- apres ---
**Une hausse répétée se compose.** La courbe se redresse, car chaque pas prend sa part d'une énergie déjà trop haute.
:::

:::piege ref=K08 kp=IA-507.C3:derive confiance=oui titre="« Dix fois plus petit »"
Le calcul sera dix fois plus long. Il est prêt à attendre.
--- apres ---
Que vaut la dérive sur une durée $T$ ? **Environ $e^{hT}$**, car il y a $T/h$ pas. Réduire $h$ repousse le problème. Allonger $T$ le ramène.
:::

:::recap refs=P1,K04/1 kp=IA-507.C3:derive titre="La dérive"
:::

## Un pas qui tient {#S3}

:::predire ref=K09 kp=IA-507.C3:tenir titre="Une seule ligne"
Même coût, même force, même pas.
--- apres ---
Cette méthode s'appelle **Euler symplectique**. Ici, « symplectique » veut dire qu'elle garde les aires : un petit carré de départs voisins se déforme, mais sa surface ne change pas.
:::

:::exemple ref=K10/3 kp=IA-507.C3:tenir pourquoi_apres=1 titre="La vitesse d'abord"
Position 6, vitesse 5, pas 0,5.
--- etape but="La nouvelle vitesse" ---
$5 - 0{,}5 \times 6 = 2$.
--- etape but="La nouvelle position" ---
$6 + 0{,}5 \times 2 = 7$. Euler ordinaire aurait pris l'ancienne vitesse, et donné $8{,}5$ : trop loin.
:::

:::carte ref=K11 kp=IA-507.C3:tenir titre="L'ordre des gestes"
Deux lignes échangées, et tout change.
:::

:::carte ref=K13 kp=IA-507.C3:tenir titre="Réparer Euler"
`v` contient la vitesse mise à jour.
:::

:::estompe ref=K12 kp=IA-507.C3:tenir montrer=0 titre="Pourquoi elle tient"
**L'idée** : l'énergie bouge un peu. Une autre grandeur, toute proche, ne bouge pas.
--- etape but="Revenir en arrière" ---
On exprime l'ancien état avec la nouvelle vitesse.
--- etape but="Ce que l'énergie gagne" ---
On soustrait, terme par terme.
--- etape but="La grandeur gardée" ---
Deux variations égales.
:::

:::carte ref=K14 kp=IA-507.C3:tenir lire=prop-tenir titre="Un pas beaucoup trop grand"
La méthode a bonne réputation. Le pas est énorme.
:::

:::piege ref=K15 kp=IA-507.C3:tenir confiance=oui titre="« Au bon endroit »"
La courbe d'énergie est plate, à peine tremblante.
--- apres ---
De combien se décale-t-il ? Avec $h = 0{,}1$, il avance trop vite d'environ **0,04 %**. Après mille périodes, il a **presque une demi-période d'avance** : il est à gauche quand le vrai est à droite.
:::

:::recap refs=P2,K10/1 kp=IA-507.C3:tenir titre="Le pas qui tient"
:::

## Apprendre une énergie {#S4}

:::exemple ref=K16/3 kp=IA-507.C3:apprendre pourquoi_apres=1 titre="De l'énergie au mouvement"
$H = 4q^2 + 2p^2$, en $q = 1$, $p = 3$.
--- etape but="La pente selon la position" ---
$2 \times 4 \times 1 = 8$.
--- etape but="Le changement d'impulsion" ---
$p' = -8$. $H$ donne aussi la vitesse : $q' = 2 \times 2 \times 3 = 12$. Elle diffère de $p$, car la masse n'est pas 1. Un réseau qui apprend $H$ s'appelle **réseau hamiltonien**.
:::

:::estompe ref=K17 kp=IA-507.C3:apprendre montrer=0 titre="Pourquoi H ne bouge pas"
**L'idée** : une pente multipliée par un déplacement donne une variation.
--- etape but="La variation de H" ---
Deux variables bougent, donc deux termes.
--- etape but="Remplacer" ---
Regarde bien les signes.
--- etape but="Et si l'on ajoute une constante ?" ---
Que voient les pentes ?
:::

:::carte ref=K18 kp=IA-507.C3:apprendre titre="Retrouver l'énergie"
Tu as filmé un ressort. Personne n'a mesuré son énergie.
:::

:::estompe ref=K19 kp=IA-507.C3:apprendre montrer=0 titre="Deux réseaux, un pendule"
**L'idée** : deux erreurs, deux questions différentes.
--- etape but="La tenue" ---
On compare les erreurs d'énergie.
--- etape but="La justesse" ---
On regarde l'erreur de test.
:::

:::carte ref=K20 kp=IA-507.C3:apprendre lire=prop-ham titre="Et si elle est mal apprise ?"
La vraie énergie a $a = b = 0{,}5$.
:::

:::piege ref=K21 kp=IA-507.C3:apprendre confiance=oui titre="« La vraie énergie »"
La phrase est sur la première diapositive.
--- apres ---
Un exemple : il a appris $0{,}5q^2 + 0{,}6p^2$, et part de $q = 1$, $p = 0$. **La vraie énergie va et vient entre 0,417 et 0,5.** Elle est bornée, sans être constante.
:::

:::recap refs=P3,K16/1 kp=IA-507.C3:apprendre titre="L'énergie apprise"
:::

## Quand l'énergie se perd {#S5}

:::predire ref=K22 kp=IA-507.C3:frotter titre="Dans une heure"
Dans la pièce, le balancement faiblit déjà.
--- apres ---
**Une règle inscrite dans le modèle s'applique aussi quand elle est fausse.** Avant de l'imposer, demande-toi ce qui entre et ce qui sort du système.
:::

:::exemple ref=K23/3 kp=IA-507.C3:frotter pourquoi_apres=1 titre="Ce que prend le frottement"
$c = 0{,}4$, vitesse 5.
--- etape but="D'où vient la formule" ---
$E' = qq' + pp' = qp + p(-q - cp) = -cp^2$.
--- etape but="En nombres" ---
$-0{,}4 \times 25 = -10$. Au bout de sa course, la vitesse est nulle : à cet instant, il ne perd rien.
:::

:::carte ref=K26 kp=IA-507.C3:frotter titre="Mesurer le frottement"
Un chronomètre, une énergie avant, une énergie après.
:::

:::classer ref=K24 kp=IA-507.C3:frotter titre="Ce qui entre, ce qui sort"
Trois demandes sur ton bureau.
:::

:::piege ref=K25 kp=IA-507.C3:frotter confiance=oui titre="« Il gagne aussi en vrai »"
Il pointe la plus grosse différence du tableau.
--- apres ---
Que construire alors ? **Une énergie apprise, plus un terme de perte appris.** On garde la tenue, et on laisse le frottement exister.
:::

:::recap refs=P4,K23/1 kp=IA-507.C3:frotter titre="Le frottement"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-507.C3:derive titre="« De tête ? »"
Pas de calculatrice sur la table.
--- apres ---
Dis-le en deux phrases : **« Elle double en 7 000 pas, soit onze périodes. Sur mille périodes, cela fait environ 90 doublements : le résultat n'a plus de sens. »**
:::

:::carte ref=K28 kp=IA-507.C3:tenir titre="« Plus précis, non ? »"
Une question courte, et un regard sur ton schéma.
:::

:::carte ref=K29 kp=IA-507.C3:apprendre lire=prop-double titre="« Et le gradient ? »"
Elle a déjà entraîné des réseaux. Celui-ci l'intrigue.
:::

:::predire ref=K30 kp=IA-507.C3:frotter titre="« Trois pour cent »"
La courbe descend doucement sur l'écran.
--- apres ---
Ajoute un second contrôle : **« Je divise aussi le pas par deux. Une perte physique ne change presque pas, une erreur de calcul diminue. »**
:::

:::recap refs=K04/2,K16/2 kp=IA-507.C3:derive titre="Avant de partir"
:::
