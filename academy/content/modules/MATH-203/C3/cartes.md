## L'enclos {#S1}

:::mission ref=K01 kp=MATH-203.C3:contrainte retour=S4 titre="Quarante mètres de clôture"
Un agriculteur te tend un rouleau : « Fais-moi le plus grand enclos possible. »
--- apres ---
Tu sais faire mieux que trouver le bon enclos : tu sais dire ce que vaut **un mètre de clôture en plus**, avant même de l'acheter. Ce prix caché s'appelle un multiplicateur. Il existe dans tout problème où quelque chose manque : temps, argent, risque.
:::

:::predire ref=K02 kp=MATH-203.C3:contrainte confiance=oui figure=enclos titre="Le même périmètre"
Trois enclos, tous faits avec 40 m de clôture.
--- apres ---
La contrainte ne gêne pas le problème : elle le **crée**.
:::

:::manipuler ref=K08 kp=MATH-203.C3:contrainte modele=fonction famille=trinome a=-1 b=24 c=0 x=3 x_min=0 x_max=24 x_pas=1 nom_x="côté x" nom_y="surface" unite_x=m unite_y=m² sans=racines,delta,formule masquer=sommet titre="Le long de la clôture"
Allonge un côté : l'autre raccourcit d'autant.
:::

:::estompe ref=K03 kp=MATH-203.C3:contrainte montrer=1 parties=b titre="Une variable de moins"
$x + y = 20$, donc $y = 20 - x$.
--- etape but="Chercher le sommet" ---
Surface : $20x - x^2$. Dérivée : $20 - 2x = 0$, donc $x = 10$.
--- etape but="Calculer la surface" ---
L'autre côté se déduit de la contrainte.
:::

:::carte ref=K04/1 kp=MATH-203.C3:contrainte titre="À toi : une somme, un produit"
Même geste, sans figure.
:::

:::recap refs=K04/2,P1 kp=MATH-203.C3:contrainte titre="Sans regarder"
:::

## Le sentier dans la montagne {#S2}

:::predire ref=K05 kp=MATH-203.C3:tangence confiance=oui titre="Le plus haut du sentier"
Une ligne de niveau relie les points de même altitude. Toi, tu suis ton sentier.
--- apres ---
C'est toute l'idée de Lagrange. Le reste n'est que du calcul.
:::

:::carte ref=K06 kp=MATH-203.C3:tangence lire=prop-lagrange figure=sentier titre="Deux flèches"
Le gradient de la montagne montre où ça monte. Celui de la contrainte montre comment en sortir.
:::

:::classer ref=K07 kp=MATH-203.C3:tangence titre="Parallèles, ou pas ?"
Deux points de l'enclos de 40 m. Calcule $(y \,; x)$, puis compare à $(1 \,; 1)$.
--- apres ---
Quand les flèches ne sont pas parallèles, on peut encore gagner en glissant le long de la contrainte.
:::

## La méthode {#S3}

:::exemple ref=K09 kp=MATH-203.C3:lagrangien pourquoi_apres=1 titre="Le point le plus proche"
Quel point de la droite $x + 2y = 10$ est le plus proche de l'origine ?
--- etape but="Annuler les deux pentes" ---
$2x - \lambda = 0$ et $2y - 2\lambda = 0$, donc $y = 2x$.
--- etape but="Ajouter la contrainte" ---
$x + 2 \times 2x = 10$.
--- etape but="Retrouver le multiplicateur" ---
On revient à la première équation.
:::

:::carte ref=K10/1 kp=MATH-203.C3:lagrangien lire=def-lagrangien titre="À toi : une autre droite"
Le point cherché est toujours dans la direction des coefficients de la droite.
:::

:::carte ref=K11 kp=MATH-203.C3:lagrangien titre="Dans l'ordre"
Cinq gestes, toujours les mêmes.
:::

:::piege ref=K12 kp=MATH-203.C3:lagrangien confiance=oui titre="Compte tes inconnues"
--- apres ---
Autant d'équations que d'inconnues : si le compte n'y est pas, il manque la contrainte.
:::

:::recap refs=K10/2,P2 kp=MATH-203.C3:lagrangien titre="Sans regarder"
:::

## Le prix de la contrainte {#S4}

:::predire ref=K13 kp=MATH-203.C3:prix confiance=oui titre="Un mètre de plus"
L'agriculteur retrouve un mètre de clôture au fond de sa grange.
--- apres ---
Chaque contrainte a un prix. Le mètre de clôture vaut 5 m² ; un peu plus loin, il en vaudra un peu plus.
:::

:::estompe ref=K14 kp=MATH-203.C3:prix montrer=1 parties=b,c figure=un-metre titre="Par deux chemins"
Le meilleur carré a pour surface $\frac{c^2}{16}$, avec $c$ mètres de clôture.
--- etape but="Dériver la meilleure surface" ---
$S'(c) = \frac{c}{8}$, donc $S'(40) = 5$.
--- etape but="Doubler la clôture, et calculer le multiplicateur" ---
Compare les deux gradients.
--- etape but="Dériver au même endroit" ---
Le premier chemin, avec 80 m.
:::

:::carte ref=K15/1 kp=MATH-203.C3:prix lire=prop-prix titre="Prévoir sans tout recalculer"
La contrainte bouge un peu. Le multiplicateur donne la réponse, à peu près.
:::

:::piege ref=K16 kp=MATH-203.C3:prix confiance=oui titre="Louer une heure de machine"
--- apres ---
Comparer un prix proposé à un multiplicateur : voilà à quoi servent les maths dans une usine.
:::

:::piege ref=K17 kp=MATH-203.C3:prix confiance=oui titre="Mille mètres de plus"
--- apres ---
Une dérivée est une promesse à courte distance.
:::

:::recap refs=K15/2,P3 kp=MATH-203.C3:prix titre="Sans regarder"
:::

## Vérifier {#S5}

:::piege ref=K24 kp=MATH-203.C3:limites confiance=oui titre="Le plus petit produit"
--- apres ---
Lagrange répond « ici, la pente le long de la contrainte est nulle ». Creux ou bosse : à toi de voir.
:::

:::carte ref=K25 kp=MATH-203.C3:limites titre="Le cas tranquille"
Souviens-toi du chapitre 1.
:::

:::carte ref=K26 kp=MATH-203.C3:limites titre="Le test du voisin"
Trente secondes de vérification, avec n'importe quel optimum.
:::

:::recap refs=K04/3,K10/3 kp=MATH-203.C3:limites titre="Sans regarder"
:::

## Le portefeuille le moins risqué {#S6}

:::predire ref=K18 kp=MATH-203.C3:variance confiance=oui titre="Le calme et l'agité"
Faut-il mettre un seul euro dans l'actif agité ?
--- apres ---
La diversification marche même avec un actif plus risqué, à petite dose.
:::

:::estompe ref=K19 kp=MATH-203.C3:variance montrer=1 parties=b,c titre="La bonne dose"
Minimiser $0{,}01w_1^2 + 0{,}09w_2^2$ sous $w_1 + w_2 = 1$.
--- etape but="Comparer les deux conditions" ---
$0{,}02w_1 = 0{,}18w_2$, donc $w_1 = 9w_2$.
--- etape but="Utiliser la contrainte" ---
La somme des poids vaut 1.
--- etape but="Mesurer le risque obtenu" ---
Variance, puis racine.
:::

:::carte ref=K20/1 kp=MATH-203.C3:variance lire=prop-variance titre="À toi : la règle"
Sans corrélation, chaque poids est proportionnel à l'inverse de la variance.
:::

:::carte ref=K21 kp=MATH-203.C3:variance figure=creux-risque titre="Au fond du creux"
Pourquoi s'arrête-t-on exactement là ?
:::

:::carte ref=K22 kp=MATH-203.C3:variance titre="Avec cinq cents actifs"
Les conditions de Lagrange forment un système linéaire. Tu connais déjà.
:::

:::exemple ref=K23 kp=MATH-203.C3:variance pourquoi_apres=1 titre="Quand ils sont corrélés"
On résout $\Sigma z = \mathbf{1}$, puis on ramène la somme à 100 %.
--- etape but="Égaler les deux lignes" ---
Elles valent 1 toutes les deux.
--- etape but="Passer aux poids" ---
On compte en parts, puis on divise par le total.
:::

:::recap refs=K20/2,P4 kp=MATH-203.C3:variance titre="Sans regarder"
:::

## Comme un quant {#S7}

:::carte ref=K31 kp=MATH-203.C3:lagrangien titre="Ton budget de cours"
Une contrainte de 60 €, deux matières, une progression à maximiser.
:::

:::exemple ref=K27 kp=MATH-203.C3:prix pourquoi_apres=2 titre="Deux contraintes, deux prix"
Le portefeuille de Markowitz : le moins de risque possible, pour un rendement choisi.
--- etape but="Compter les prix" ---
Une contrainte, un multiplicateur.
--- etape but="Compter les inconnues" ---
Les poids, et les prix.
--- etape but="Lire le second prix" ---
Que se passe-t-il si l'on demande un peu plus de rendement ?
:::

:::pont ref=K30 kp=MATH-203.C3:tangence domaine=physique titre="La perle sur son fil"
Le poids tire vers le bas. Le fil interdit de descendre plus.
:::

:::carte ref=K28 kp=MATH-203.C3:prix titre="« Que représente lambda ? »"
La question départage ceux qui calculent de ceux qui comprennent.
:::

:::carte ref=K29 kp=MATH-203.C3:tangence titre="Relis ce candidat"
Trois phrases, une seule erreur.
:::

:::recap refs=K15/3,K20/3 kp=MATH-203.C3:prix titre="Sans regarder"
:::
