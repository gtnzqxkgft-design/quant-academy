## Appuyer, puis lâcher {#S1}

:::mission ref=K01 kp=MATH-204.C3:amorti retour=S8 titre="Le test du garagiste"
Il appuie de tout son poids sur l'avant de la voiture, puis retire ses mains d'un coup. Il regarde la caisse.
--- apres ---
Ressort, freinage, masse : une équation **du second ordre**. Ses solutions rebondissent, reviennent d'un trait ou traînent. Un seul nombre, le discriminant, dit laquelle des trois.
:::

:::predire ref=K30 kp=MATH-204.C3:deux titre="Même départ, même trajet ?"
Imagine la scène avant de répondre : l'une est lâchée, l'autre est lancée.
--- apres ---
Une équation avec $y''$ réclame **deux** renseignements de départ : où, et à quelle vitesse.
:::

## Essayer une exponentielle {#S2}

:::carte ref=K02 kp=MATH-204.C3:essai titre="Dériver deux fois"
Une exponentielle se retrouve dans sa dérivée. Et dans la dérivée de sa dérivée.
:::

:::carte ref=K04 kp=MATH-204.C3:essai lire=def-caracteristique titre="L'équation qui se cache dessous"
Remplace $y$, $y'$ et $y''$, puis simplifie par $e^{rx}$.
:::

:::carte ref=K03/1 kp=MATH-204.C3:essai titre="Du calcul de collège"
Une équation différentielle, et il ne reste qu'un trinôme à factoriser.
:::

:::carte ref=K05 kp=MATH-204.C3:essai titre="Sans terme en y'"
Ici, la dérivée seconde est quatre fois la fonction.
:::

:::recap refs=P1,K03/2,K29/1 kp=MATH-204.C3:essai titre="Racines, dans les deux sens"
:::

## Deux racines {#S3}

:::carte ref=K06 kp=MATH-204.C3:deux lire=prop-superposition titre="Mélanger deux solutions"
Tu en as deux. Peut-on en fabriquer d'autres ?
:::

:::estompe ref=K07 kp=MATH-204.C3:deux montrer=0 titre="Deux conditions, deux constantes"
**L'idée** : écris la position en $0$, la vitesse en $0$, puis résous.
--- etape but="La position" ---
$y(0) = A + B = 1$.
--- etape but="La vitesse" ---
$y'(0) = 2A + 3B = 0$.
--- etape but="Le système" ---
$B = 1 - A$, donc $2A + 3 - 3A = 0$ et $A = 3$.
:::

:::carte ref=K08/1 kp=MATH-204.C3:deux titre="Choisir la bonne solution"
Même méthode, autres racines.
:::

:::recap refs=P2,K08/2,K08/3 titre="Trouver les constantes"
:::

## Une seule racine {#S4}

:::carte ref=K10/1 kp=MATH-204.C3:double titre="Un carré parfait"
Le discriminant est nul. Les deux racines se confondent.
:::

:::predire ref=K11 kp=MATH-204.C3:double titre="Il manque une solution"
Deux conditions à satisfaire, une seule exponentielle. Que faut-il ajouter ?
--- apres ---
On multiplie par $x$. Avec $y = xe^{2x}$ : $y' = (1 + 2x)e^{2x}$, $y'' = (4 + 4x)e^{2x}$, et tout s'annule.
:::

:::carte ref=K12/1 kp=MATH-204.C3:double titre="Une droite fois une exponentielle"
Dérive le produit en entier avant de remplacer.
:::

:::recap refs=P3,K12/2,K26/1 titre="Racine double"
:::

## Des racines complexes {#S5}

:::classer ref=K13 kp=MATH-204.C3:complexe titre="Le signe décide"
Calcule $\Delta = b^2 - 4c$ à chaque fois.
:::

:::carte ref=K15/1 kp=MATH-204.C3:complexe lire=prop-trois-cas titre="La partie réelle"
Elle dira si les oscillations s'éteignent ou s'emballent.
:::

:::carte ref=K14/1 kp=MATH-204.C3:complexe titre="La partie imaginaire"
Elle dira à quel rythme ça oscille.
:::

:::piege ref=K16 kp=MATH-204.C3:complexe confiance=oui titre="Qui va où ?"
Deux nombres, deux places : l'exponentielle et le cosinus.
--- apres ---
$e^{(-1 + 2i)x} = e^{-x}(\cos 2x + i\sin 2x)$. Le $-1$ **fait fondre**, le $2$ **fait tourner**.
:::

:::estompe ref=K18 kp=MATH-204.C3:complexe montrer=0 titre="Un ressort sans frottement"
**L'idée** : la partie réelle est nulle, il ne reste que le cosinus et le sinus.
--- etape but="Le rythme" ---
$r^2 = -4$, donc $\beta = 2$.
--- etape but="La position" ---
$y(0) = A = 3$.
--- etape but="La vitesse" ---
$y'(0) = 2B = 8$, donc $B = 4$.
:::

:::carte ref=K17/1 kp=MATH-204.C3:complexe titre="Lâcher sans pousser"
Un départ sans vitesse ne veut pas dire « pas de sinus ».
:::

:::recap refs=P4,K14/2,K17/2 titre="Fondre et tourner"
:::

## Le rythme propre {#S6}

:::carte ref=K19/1 kp=MATH-204.C3:pulsation titre="Raideur contre masse"
Un ressort raide accélère le va-et-vient. Une masse lourde le ralentit.
:::

:::carte ref=K20/1 kp=MATH-204.C3:pulsation titre="Un aller-retour"
La pulsation compte des radians par seconde. Toi, tu veux des secondes.
:::

:::predire ref=K21 kp=MATH-204.C3:pulsation titre="Quatre fois plus lourd"
Le ressort est le même, on le lâche de la même hauteur.
--- apres ---
C'est ainsi qu'on pèse un astronaute en orbite : on le fait osciller sur un ressort, et on chronomètre.
:::

:::recap refs=P5,K19/2,K20/2 titre="Pulsation et durée"
:::

## L'amortisseur {#S7}

:::manipuler modele=secante f="4*exp(-0.2*t)*cos(pi*t/2)" lettre=t a=0 a_min=0 a_max=4 a_pas=1 h=1 h_min=1 h_max=8 h_pas=1 x_min=0 x_max=13 sans=derivee,formule masquer=taux unite_x=s nom_x=temps unite_y=cm nom_y=position ref=K09 kp=MATH-204.C3:amorti titre="Il s'essouffle, mais garde le rythme"
Déplace le point $a$, puis écarte $h$. Mesure une oscillation entière.
--- apres ---
Deux informations séparées : l'exponentielle donne la hauteur, le cosinus donne le tempo.
:::

:::carte ref=K22/1 kp=MATH-204.C3:amorti figure=regimes lire=def-regimes titre="La frontière"
Trois masses lâchées ensemble, trois freinages différents.
:::

:::classer ref=K23 kp=MATH-204.C3:amorti titre="Trois façons de revenir"
Compare chaque freinage à la valeur critique.
:::

:::piege ref=K24 kp=MATH-204.C3:amorti confiance=oui titre="Freiner encore plus"
Elle se ferme déjà au plus vite. Tu veux faire mieux.
--- apres ---
Freiner plus fort ralentit **tout**, même le retour. Le meilleur réglage est au milieu.
:::

:::carte ref=K25/1 kp=MATH-204.C3:amorti figure=enveloppe titre="La moitié de l'amplitude"
Seule l'exponentielle compte : le cosinus ne fait que passer.
:::

:::recap refs=P6,K22/2,K25/2 titre="Critique et amplitude"
:::

## Comme en examen {#S8}

:::piege ref=K27 kp=MATH-204.C3:amorti confiance=oui titre="Stable, vu des racines"
Aucune équation à résoudre : raisonne seulement sur les racines.
--- apres ---
Les ingénieurs lisent la stabilité d'un avion ou d'un robot exactement ainsi : le signe des parties réelles.
:::

:::exemple ref=K28/1 kp=MATH-204.C3:amorti pourquoi_apres=1 titre="Le rythme, avec frottement"
Exemple : $x'' + 6x' + 25x = 0$. À toi ensuite, avec d'autres nombres.
--- etape but="L'équation caractéristique" ---
$r^2 + 6r + 25 = 0$.
--- etape but="Le discriminant" ---
$36 - 100 = -64$.
--- etape but="La partie imaginaire" ---
$\frac{\sqrt{64}}{2} = 4$ rad/s, au lieu de $5$ sans frottement.
:::

:::carte ref=K26/2 kp=MATH-204.C3:double titre="Régler le freinage"
Trouve la frontière entre osciller et traîner.
:::

:::carte ref=K29/2 kp=MATH-204.C3:essai titre="Remonter à l'équation"
On te donne les solutions. Retrouve d'où elles viennent.
:::

:::recap refs=K28/2,K12/3,K03/3 kp=MATH-204.C3:amorti titre="Trois calculs d'examen"
:::
