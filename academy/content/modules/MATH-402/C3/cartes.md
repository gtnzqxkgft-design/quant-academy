## Une seule courbe, trois notes {#S1}

:::mission ref=K01 kp=MATH-402.C3:frequences retour=S2 titre="Trois notes dans une seule courbe"
Le pianiste pose trois doigts. L'air vibre une fois, d'une seule façon. Dans la salle, quelqu'un nomme les trois notes.
--- apres ---
**Toute courbe est un mélange d'ondes.** On sait les séparer, mesurer chacune, jeter les plus faibles et recoller le reste. La musique en ligne, les photos du téléphone et l'imagerie médicale reposent sur ce tour de main.
:::

:::predire ref=K02 kp=MATH-402.C3:coefficients titre="Des angles faits avec des vagues"
Un créneau, raide comme un mur de château. Pour le construire, tu n'as que des vagues.
--- apres ---
**L'infini fait ce que le fini ne peut pas.** Chaque vague ajoutée corrige un peu la précédente. À la limite, le rond devient carré. Reste à savoir ce que « à la limite » veut dire, et ce sera la dernière partie.
:::

## Des fréquences à angle droit {#S2}

:::estompe ref=K03 kp=MATH-402.C3:frequences montrer=0 titre="Lire sans calculer"
**L'idée** : la fonction est déjà écrite dans la bonne base. Ses coordonnées sont sous tes yeux.
--- etape but="Une coordonnée" ---
Elle est écrite devant l'onde.
--- etape but="La longueur" ---
Pythagore, avec deux côtés.
--- etape but="Une onde absente" ---
Que contient $f$ de cette fréquence ?
:::

:::piege ref=K04 kp=MATH-402.C3:frequences confiance=oui titre="Jumeaux, et pourtant perpendiculaires"
Superpose les deux courbes. Même hauteur, même longueur, même élégance. Il conclut trop vite.
--- apres ---
**La forme ne compte pas, l'accord compte.** Un produit scalaire demande : à chaque instant, êtes-vous du même signe ? Ici, un quart du temps oui, un quart du temps non, et cela recommence. Total : zéro.
:::

:::exemple ref=K05/3 kp=MATH-402.C3:frequences pourquoi_apres=1 titre="Quinze et huit"
$f = 15\sin(2x) + 8\cos(5x)$.
--- etape but="Les carrés" ---
$225 + 64 = 289$.
--- etape but="La racine" ---
$\sqrt{289} = 17$. Tu n'as pas eu à tracer la courbe, ni à trouver son maximum. La norme ne dépend que des coefficients. Change les fréquences 2 et 5 pour 40 et 71, et le résultat reste 17.
:::

:::carte ref=K06 kp=MATH-402.C3:frequences lire=def-base titre="Ne manque-t-il personne ?"
Tu as une infinité de directions perpendiculaires. C'est beaucoup. Est-ce assez ?
:::

:::predire ref=K07 kp=MATH-402.C3:frequences titre="Monter toute la courbe"
Tu prends la courbe entière et tu la fais glisser vers le haut. Tous ses points ont bougé.
--- apres ---
**Chaque coefficient ne voit que sa fréquence.** On peut corriger la moyenne sans toucher aux notes, ou les aigus sans toucher aux graves. Les boutons d'une table de mixage reposent sur cet angle droit.
:::

:::carte ref=K08 kp=MATH-402.C3:frequences titre="La même note, un autre timbre"
Une corde ne vibre pas d'une seule façon. Elle ajoute, plus faiblement, toute une série de notes.
:::

:::recap refs=P1,K05/1 kp=MATH-402.C3:frequences titre="La longueur d'un accord"
:::

## Extraire une fréquence {#S3}

:::carte ref=K09 kp=MATH-402.C3:coefficients lire=prop-coefficients titre="Pêcher une seule onde"
Un signal compliqué. Tu veux une réponse simple : combien y a-t-il de cette onde-là ?
:::

:::estompe ref=K10 kp=MATH-402.C3:coefficients montrer=0 titre="Le créneau, onde par onde"
**L'idée** : le signal est impair, on n'intègre que la moitié droite.
--- etape but="Une arche de sinus" ---
L'aire la plus connue du chapitre.
--- etape but="La première onde" ---
Multiplie par $\frac{2}{\pi}$.
--- etape but="La deuxième onde" ---
Une arche en haut, une arche en bas.
:::

:::piege ref=K11 kp=MATH-402.C3:coefficients confiance=oui titre="Vingt zéros suspects"
Vingt lignes, vingt zéros. Il a relu son programme trois fois. Il n'y a pas d'erreur.
--- apres ---
**Un zéro peut être une information.** Il dit que ton signal est perpendiculaire à tout un pan de l'espace. Avant une intégrale, regarde la symétrie : c'est la dépense la plus rentable du chapitre.
:::

:::exemple ref=K12/3 kp=MATH-402.C3:coefficients pourquoi_apres=1 titre="La huitième onde de la scie"
On cherche $b_8$ pour $f(x) = x$.
--- etape but="La taille" ---
$2 \div 8 = 0{,}25$.
--- etape but="Le signe" ---
8 est pair, donc $b_8 = -0{,}25$. Les signes alternent parce que l'intégration par parties laisse un $\cos(n\pi)$, qui vaut 1 ou −1. La démonstration est dans la leçon.
:::

:::carte ref=K13 kp=MATH-402.C3:coefficients titre="Ce que fait ton téléphone"
Huit mesures d'un signal, une boucle, un coefficient. Il manque la ligne qui écoute la bonne fréquence.
:::

:::predire ref=K14 kp=MATH-402.C3:coefficients titre="Siffler ou claquer"
Deux sons. L'un est long et calme. L'autre dure un centième de seconde.
--- apres ---
**Bref dans le temps, large en fréquences.** On ne peut pas être précis des deux côtés à la fois. Les ingénieurs du radar le savent, et les physiciens aussi : c'est la racine du principe d'incertitude de Heisenberg.
:::

:::recap refs=P2,K12/1 kp=MATH-402.C3:coefficients titre="Une taille, un signe"
:::

## Ce que l'on garde, ce que l'on jette {#S4}

:::predire ref=K15 kp=MATH-402.C3:energie titre="Jeter sans regarder"
Un million de coefficients, dont beaucoup sont minuscules. Ta main hésite au-dessus de la corbeille.
--- apres ---
**Avec une base orthonormée, on connaît le prix de chaque oubli.** On fixe la qualité, on trie, on coupe. Sans l'angle droit, il faudrait reconstruire et comparer à chaque essai.
:::

:::estompe ref=K16 kp=MATH-402.C3:energie montrer=0 titre="Deux ondes pour un créneau"
**L'idée** : l'énergie totale d'abord, puis la part de chacune.
--- etape but="Le tout" ---
Le carré de −1 est 1.
--- etape but="La première onde" ---
Son carré, rapporté au tout.
--- etape but="Avec la troisième" ---
Deux carrés, une seule division.
:::

:::exemple ref=K17/3 kp=MATH-402.C3:energie pourquoi_apres=1 titre="Six, sur quarante"
Énergie totale 40, coefficient gardé 6.
--- etape but="L'énergie gardée" ---
$6^2 = 36$.
--- etape but="La part" ---
$36 \div 40 = 90\,\%$. Un seul nombre, et l'on a presque tout. L'erreur a pourtant une norme de 2, sur une longueur totale de 6,3 : un tiers. Dix pour cent d'énergie, c'est plus que cela n'en a l'air.
:::

:::manipuler ref=K18 kp=MATH-402.C3:energie modele=fonction famille=exponentielle u0=80 taux=-0.75 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=80 niveau=1.25 nom_x="fréquences gardées" nom_y="énergie restante" sans=formule masquer=antecedent titre="Presque rien ne reste"
Ajoute des fréquences, une par une. Regarde à quelle vitesse la courbe s'écrase.
:::

:::carte ref=K19 kp=MATH-402.C3:energie lire=prop-parseval titre="Une somme célèbre, par la musique"
Euler l'a trouvée autrement. Toi, tu vas la lire dans l'énergie d'une dent de scie.
:::

:::piege ref=K20 kp=MATH-402.C3:energie confiance=oui titre="Les premiers ne sont pas les meilleurs"
Il garde les fréquences 1 à 10. Le son était un sifflet de train. Il n'en reste rien.
--- apres ---
**Trie par taille, pas par numéro.** C'est la différence entre une approximation linéaire, qui garde toujours les mêmes places, et une approximation qui s'adapte au signal.
:::

:::recap refs=P3,K17/1 kp=MATH-402.C3:energie titre="Au carré, puis en pour cent"
:::

## Comment la somme arrive {#S5}

:::predire ref=K21 kp=MATH-402.C3:arrivee titre="Pile sur le saut"
Le signal ne sait pas s'il vaut −1 ou 1. Ses vagues, elles, n'hésitent jamais.
--- apres ---
**Au saut, la série coupe la poire en deux.** Elle ne connaît ni la gauche ni la droite, seulement des intégrales, et une intégrale ne voit pas un point isolé. La moyenne des deux côtés est la seule réponse équitable.
:::

:::estompe ref=K22 kp=MATH-402.C3:arrivee montrer=0 titre="Le pic qui ne veut pas descendre"
**L'idée** : un pourcentage du saut, et non du signal.
--- etape but="Le saut" ---
Du bas vers le haut.
--- etape but="Le dépassement" ---
Neuf pour cent de ce nombre.
--- etape but="Avec beaucoup de termes" ---
Une largeur et une hauteur : laquelle change ?
:::

:::carte ref=K23 kp=MATH-402.C3:arrivee lire=prop-vitesse titre="La douceur se lit dans la liste"
Deux signaux, même période, même hauteur. L'un saute, l'autre plie. Leurs coefficients le savent.
:::

:::exemple ref=K24/3 kp=MATH-402.C3:arrivee pourquoi_apres=1 titre="Trente-deux, puis le quatrième"
Premier coefficient : 32. Décroissance en $\frac{1}{n^2}$.
--- etape but="Le diviseur" ---
$4^2 = 16$.
--- etape but="Le coefficient" ---
$32 \div 16 = 2$. Son énergie est divisée par 256. Les hautes fréquences d'un signal continu sont si faibles que l'on peut en jeter beaucoup sans rien entendre.
:::

:::piege ref=K25 kp=MATH-402.C3:arrivee confiance=oui titre="En moyenne n'est pas partout"
La distance tend vers zéro. Il en tire une conclusion sur chaque point, un par un.
--- apres ---
**Dis toujours « converge en quel sens ».** En moyenne quadratique : facile, c'est un théorème de ce chapitre. En un point donné : cela dépend du signal. Presque partout : vrai, et il a fallu attendre 1966.
:::

:::carte ref=K26 kp=MATH-402.C3:arrivee titre="La barre qui oublie"
Chaud, froid, chaud, froid. On laisse la barre tranquille, et l'on revient un peu plus tard.
:::

:::recap refs=P4,K24/1 kp=MATH-402.C3:arrivee titre="Plus vite que l'on ne croit"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-402.C3:frequences titre="« Fourier, en une phrase »"
On te coupera au bout de dix secondes. Choisis bien tes mots.
--- apres ---
**Le mot qui compte est « coordonnées ».** Il dit que la fonction est un vecteur, que les ondes sont des axes, et que chaque nombre se calcule à part. Tout le reste s'en déduit.
:::

:::carte ref=K28 kp=MATH-402.C3:coefficients titre="« Par où commencez-vous ? »"
Un tableau, une craie, une fonction. Tu ne poses pas l'intégrale tout de suite.
:::

:::piege ref=K29 kp=MATH-402.C3:energie confiance=oui titre="« Et Parseval ? »"
Un nom que l'on cite souvent, un énoncé que l'on déforme souvent.
--- apres ---
**Des carrés des deux côtés.** À gauche, l'intégrale d'un carré. À droite, une somme de carrés. Si l'un des deux carrés manque dans ta réponse, recommence.
:::

:::carte ref=K30 kp=MATH-402.C3:arrivee titre="« Converge-t-elle ? »"
Une question par oui ou non. Elle attend pourtant une question en retour.
:::

:::recap refs=K24/2 kp=MATH-402.C3:arrivee titre="Encore un signal sans saut"
:::
