## Deux formules pour un film {#S1}

:::mission ref=K01 kp=IA-507.C5:candidats retour=S4 titre="Deux formules pour un film"
Tu as filmé un mobile au bout d'un ressort. Deux formules prédisent son accélération : une longue, une courte. Il faut en choisir une pour la suite.
--- apres ---
**Une loi courte se vérifie mieux qu'une formule longue.** On part d'une liste de termes, on ajuste, on efface les petits, on réajuste. Reste le plus important : un film que la loi n'a pas vu.
:::

:::predire ref=K02 kp=IA-507.C5:derivees titre="Filmer plus vite"
La règle est graduée en millimètres. La caméra, elle, est neuve.
--- apres ---
**Dériver amplifie le bruit.** Deux positions très proches diffèrent à peine : l'erreur de lecture prend toute la place. Une loi du mouvement se cherche pourtant dans les vitesses et les accélérations.
:::

## Une liste de termes {#S2}

:::exemple ref=K03/3 kp=IA-507.C5:candidats pourquoi_apres=1 titre="Une loi est une somme"
Coefficients : −2 pour $x$ et −0,5 pour $v$. À cet instant, $x = 3$ et $v = 4$.
--- etape but="Le terme en x" ---
$-2 \times 3 = -6$ : le ressort tire vers le centre.
--- etape but="Le terme en v" ---
$-0{,}5 \times 4 = -2$, donc $-8$ en tout. Chercher la loi, c'est faire le chemin inverse : on connaît le total, on cherche les coefficients.
:::

:::carte ref=K04 kp=IA-507.C5:candidats lire=def-liste titre="Remplir la liste"
Une feuille blanche, deux grandeurs.
:::

:::carte ref=K06 kp=IA-507.C5:candidats titre="Une ligne par instant"
Un film de mille images donnera mille lignes.
:::

:::carte ref=K05 kp=IA-507.C5:candidats titre="Tous les trios"
Et si on les essayait tous ?
:::

:::classer ref=K07 kp=IA-507.C5:candidats titre="Le terme oublié"
Trois expériences, une liste trop courte.
:::

:::piege ref=K08 kp=IA-507.C5:candidats confiance=oui titre="« Mille termes »"
Un ordinateur puissant attend dans la pièce à côté.
--- apres ---
Comment séparer deux termes qui se ressemblent ? **Par un film où ils diffèrent.** À 0,1 radian, $x$ et $\sin x$ se confondent. À 2 radians, l'un vaut 2 et l'autre environ 0,91.
:::

:::recap refs=P1,K03/1 kp=IA-507.C5:candidats titre="La liste"
:::

## Des vitesses tirées de mesures {#S3}

:::exemple ref=K09/3 kp=IA-507.C5:derivees pourquoi_apres=1 titre="La vitesse au milieu"
3 m un pas avant, 4 m un pas après. Un pas dure 0,1 s.
--- etape but="Le déplacement" ---
$4 - 3 = 1$ m.
--- etape but="La durée" ---
Deux pas : 0,2 s, donc 5 m/s. En prenant un voisin de chaque côté, les erreurs dues à la courbure se compensent en partie.
:::

:::carte ref=K10 kp=IA-507.C5:derivees titre="Toutes les vitesses"
Une liste de positions entre, une liste de vitesses sort.
:::

:::manipuler modele=fonction famille=affine ref=K11 kp=IA-507.C5:derivees titre="Combien de bruit ?" m=20 p=10 x=0.5 x_min=0 x_max=5 x_pas=0.5 y_min=0 y_max=120 nom_x="bruit (mm)" nom_y="erreur (mm/s)" niveau=50 sans=formule,racines masquer=antecedent
Augmente le bruit. Où l'erreur touche-t-elle la limite ?
--- apres ---
**Même sans bruit, l'erreur n'est pas nulle.** La courbe du mouvement est remplacée par un segment. Un meilleur appareil ne corrige pas cette part : seul un pas plus court le fait.
:::

:::estompe ref=K12 kp=IA-507.C5:derivees montrer=0 titre="Le meilleur pas"
**L'idée** : une part baisse avec le pas, l'autre monte.
--- etape but="Le bruit" ---
L'erreur de lecture, divisée par le pas.
--- etape but="La courbure" ---
Elle grandit comme le carré du pas.
--- etape but="L'équilibre" ---
Au point le plus bas, la pente est nulle.
--- etape but="Le pas" ---
Il reste une racine à prendre.
:::

:::carte ref=K13 kp=IA-507.C5:derivees titre="Plusieurs caméras"
Elles filment le même instant, chacune avec ses erreurs.
:::

:::piege ref=K14 kp=IA-507.C5:derivees confiance=oui titre="« Plus on lisse »"
La courbe devient de plus en plus jolie.
--- apres ---
Quelle fenêtre choisir ? **Longue face au bruit, courte face au mouvement.** Essaies-en plusieurs. Si la loi trouvée change avec la fenêtre, c'est la fenêtre que tu mesures.
:::

:::recap refs=P2,K09/1 kp=IA-507.C5:derivees titre="Les vitesses"
:::

## Garder peu de termes {#S4}

:::exemple ref=K15/3 kp=IA-507.C5:tri pourquoi_apres=1 titre="Le meilleur coefficient"
Terme : 2 puis 1. Mesures : 7 puis 6.
--- etape but="Le haut" ---
$2 \times 7 + 1 \times 6 = 20$.
--- etape but="Le bas" ---
$2^2 + 1^2 = 5$, donc 4. Aucun coefficient ne donne 7 et 6 à la fois : celui-ci rend la somme des carrés des erreurs la plus petite possible.
:::

:::carte ref=K16 kp=IA-507.C5:tri lire=prop-coef titre="Le coefficient, en code"
Aucun message d'erreur, et pourtant.
:::

:::estompe ref=K17 kp=IA-507.C5:tri montrer=0 titre="Ajuster, effacer, réajuster"
**L'idée** : deux termes se partagent la mesure, puis l'un s'en va.
--- etape but="Une somme" ---
Terme fois mesure, instant par instant.
--- etape but="Deux équations" ---
Chaque somme se calcule sur les trois instants.
--- etape but="Le second calcul" ---
Il ne reste qu'un terme.
:::

:::carte ref=K18 kp=IA-507.C5:tri titre="La méthode entière"
Six étiquettes tombées du tableau.
:::

:::carte ref=K19 kp=IA-507.C5:tri titre="Le tri, en code"
Le premier terme porte le numéro 0.
:::

:::estompe ref=K20 kp=IA-507.C5:tri montrer=0 titre="Dix termes, combien de vrais ?"
**L'idée** : comparer des tailles, sans les signes.
--- etape but="Le tri" ---
Un coefficient après l'autre.
--- etape but="Un seuil plus haut" ---
Lequel est le plus fragile ?
--- etape but="Le second ajustement" ---
Que faisaient les petits termes ?
:::

:::piege ref=K21 kp=IA-507.C5:tri confiance=oui titre="« 0,0005, autant dire zéro »"
Il a déjà la gomme en main.
--- apres ---
Comment éviter ce piège ? **Divise d'abord chaque colonne par sa taille typique.** Les coefficients se comparent alors, quelles que soient les unités. On revient aux unités d'origine à la fin.
:::

:::recap refs=P3,K15/1 kp=IA-507.C5:tri titre="Le tri"
:::

## Croire la loi trouvée {#S5}

:::exemple ref=K22/3 kp=IA-507.C5:juger pourquoi_apres=1 titre="Un petit retard s'accumule"
2 % de période de retard à chaque période.
--- etape but="Le retard visé" ---
Une demi-période, soit 50 %.
--- etape but="Le nombre de périodes" ---
$50 / 2 = 25$. Après une période, le retard est de 2 %. Après dix, il est déjà de 20 %. La durée acceptable dépend de l'erreur que tu tolères : annonce les deux.
:::

:::carte ref=K23 kp=IA-507.C5:juger titre="Le sinus absent"
Le pendule bouge à peine. Tout semble facile.
:::

:::carte ref=K24 kp=IA-507.C5:juger titre="Trois radians"
Cette fois, le pendule est presque à la verticale, tête en haut.
--- apres ---
La force de rappel a changé de sens : la loi pousse au lieu de retenir.
:::

:::classer ref=K25 kp=IA-507.C5:juger titre="Trois pannes"
Trois lois ratées, sur la même table.
:::

:::piege ref=K26 kp=IA-507.C5:juger confiance=oui titre="« Le physicien est remplacé »"
L'article est ouvert à la page des tourbillons.
--- apres ---
Que demander encore ? **Qui fait la comparaison.** Ici, les auteurs eux-mêmes. Un essai par une autre équipe, sur un système dont la loi est inconnue, en dirait davantage.
:::

:::recap refs=P4,K22/1 kp=IA-507.C5:juger titre="La confiance"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-507.C5:candidats titre="« Et votre liste ? »"
Elle a repéré que tout dépend de cette étape.
--- apres ---
Ajoute la limite : **« Si le bon terme manque, la méthode en propose un autre sans prévenir. »** C'est l'essai sur un grand mouvement qui le révèle.
:::

:::predire ref=K28 kp=IA-507.C5:derivees titre="« Des mesures bruitées »"
Il fait glisser vers toi une courbe qui tremble.
--- apres ---
Donne aussi une issue : **« Je peux dérouler la loi candidate et comparer des positions. »** On n'a plus besoin de dériver les mesures, mais chaque essai demande une simulation.
:::

:::carte ref=K29 kp=IA-507.C5:tri titre="« Et le seuil ? »"
Un seul nombre décide de la loi.
:::

:::carte ref=K30 kp=IA-507.C5:juger titre="« Pourquoi vous croire ? »"
La dernière question, posée calmement.
:::

:::recap refs=K09/2,K15/2 kp=IA-507.C5:tri titre="Avant de partir"
:::
