## Des matrices sans fin {#S1}

:::mission ref=K01 kp=MATH-402.C4:norme retour=S2 titre="Deux amplificateurs, un haut-parleur"
Deux appareils sur l'établi, un seul haut-parleur, et il coûte cher. Lequel branches-tu avec prudence ?
--- apres ---
**Une transformation se juge au pire des cas.** Filtrer un son, flouter une image, dériver, intégrer : ce sont des matrices sans fin. Ce chapitre leur donne une taille, puis montre lesquelles sont dangereuses, et comment les apprivoiser.
:::

:::predire ref=K02 kp=MATH-402.C4:rupture titre="Un bruit que personne ne voyait"
Sur l'écran, la courbe est lisse. Il faudrait une loupe pour voir le tremblement.
--- apres ---
**Certaines opérations réveillent le bruit.** La dérivée ne regarde pas la hauteur d'une vague, elle regarde sa pente. Une vague minuscule et très serrée a des pentes énormes.
:::

## Le plus grand allongement {#S2}

:::estompe ref=K03 kp=MATH-402.C4:norme montrer=0 titre="Un allongement par direction"
**L'idée** : transformer, mesurer, comparer à la longueur de départ.
--- etape but="La longueur d'arrivée" ---
Deux coordonnées, un triangle rectangle.
--- etape but="Le facteur" ---
L'arrivée, rapportée au départ, qui vaut 5.
--- etape but="Le record" ---
Où faut-il viser pour allonger le plus ?
:::

:::piege ref=K04 kp=MATH-402.C4:norme confiance=oui titre="Fini pour chacun, fini pour tous ?"
Il a essayé cent polynômes. Cent réponses finies. Il écrit sa conclusion en gros caractères.
--- apres ---
**L'ordre des mots change tout.** « Pour chaque fonction, il y a un plafond » est une phrase faible. « Il y a un plafond pour toutes les fonctions » est une phrase forte. Seule la seconde veut dire borné.
:::

:::exemple ref=K05/3 kp=MATH-402.C4:norme pourquoi_apres=1 titre="Trois, plus cinq fois $x$"
$A$ multiplie par $3 + 5x$, sur $[0 ; 1]$.
--- etape but="Le facteur le plus grand" ---
En $x = 1$ : $3 + 5 = 8$.
--- etape but="Est-il atteint ?" ---
Aucune fonction n'est allongée de 8 exactement. Une fonction concentrée tout près de 1 s'en approche autant que l'on veut. La norme est un plafond : on peut le frôler sans le toucher.
:::

:::carte ref=K06 kp=MATH-402.C4:norme lire=prop-continu titre="Un seul mot pour deux idées"
Ici, deux propriétés qui semblent différentes n'en font qu'une. Laquelle ?
:::

:::predire ref=K07 kp=MATH-402.C4:norme titre="Deux machines à la suite"
La sortie de la première entre dans la seconde. Tu connais seulement leurs deux records.
--- apres ---
**Les plafonds se multiplient.** $\lVert AB\rVert \leq \lVert A\rVert\, \lVert B\rVert$. L'inégalité est souvent très large. Elle suffit pour garantir qu'une chaîne de traitements ne s'emballe pas.
:::

:::carte ref=K08 kp=MATH-402.C4:norme titre="L'allongement d'une ombre"
Une ombre à midi raccourcit presque tout. Presque.
:::

:::recap refs=P1,K05/1 kp=MATH-402.C4:norme titre="Le pire des facteurs"
:::

## Une matrice avec une infinité de lignes {#S3}

:::carte ref=K09 kp=MATH-402.C4:integral lire=def-noyau titre="Une formule déjà vue"
Elle a l'air savante, avec son intégrale et ses deux variables. Regarde bien qui se multiplie avec qui.
:::

:::estompe ref=K10 kp=MATH-402.C4:integral montrer=0 titre="Beaucoup d'entrées, une seule forme"
**L'idée** : $x$ ne participe pas à l'intégrale. On peut le sortir.
--- etape but="L'image de la constante" ---
L'aire sous la droite, douze fois.
--- etape but="L'image de la droite" ---
L'aire sous la parabole, douze fois.
--- etape but="Ce qui sort toujours" ---
Regarde ce qui reste devant.
:::

:::piege ref=K11 kp=MATH-402.C4:integral confiance=oui titre="Un tableau de miettes"
Aucun coefficient ne dépasse un centième. Le tableau a l'air inoffensif.
--- apres ---
**Une foule de petits fait un grand.** Pour borner un opérateur, il faut contrôler une somme, pas chaque terme. La borne la plus simple additionne les carrés de tous les coefficients.
:::

:::exemple ref=K12/3 kp=MATH-402.C4:integral pourquoi_apres=1 titre="Deux, quatre, cinq, deux"
Les lignes sont $(2 ; 4)$ et $(5 ; 2)$.
--- etape but="Les carrés" ---
$4 + 16 + 25 + 4 = 49$.
--- etape but="La borne" ---
$\sqrt{49} = 7$. La vraie norme est un peu plus petite, environ 6,6. La borne vient de Cauchy-Schwarz, appliqué à chaque ligne. Elle s'appelle la norme de Hilbert-Schmidt, ou de Frobenius pour une matrice.
:::

:::carte ref=K13 kp=MATH-402.C4:integral titre="Deux boucles pour une intégrale"
La boucle du dehors choisit $x$. Celle du dedans parcourt $y$. Il manque le cœur du calcul.
:::

:::predire ref=K14 kp=MATH-402.C4:integral titre="La recette du flou"
Une goutte d'eau sur l'objectif. Chaque point de la photo déborde un peu sur les autres.
--- apres ---
**Le flou est le même partout.** Quand un noyau ne dépend que de l'écart $x - y$, les ondes de Fourier le traversent sans changer de forme. Chacune est seulement affaiblie. C'est le lien entre ce chapitre et le précédent.
:::

:::recap refs=P2,K12/1 kp=MATH-402.C4:integral titre="Une borne en une ligne"
:::

## Passer de l'autre côté {#S4}

:::predire ref=K15 kp=MATH-402.C4:adjoint titre="Changer de main"
L'opérateur est posé sur $f$. On aimerait le poser sur $g$, sans changer le résultat.
--- apres ---
**L'adjoint est l'ombre de l'opérateur, vue de l'arrivée.** Pour une matrice, on lit les colonnes au lieu des lignes. Un opérateur égal à son adjoint est dit autoadjoint. Ce sont les plus beaux, et le chapitre 6 leur est consacré.
:::

:::estompe ref=K16 kp=MATH-402.C4:adjoint montrer=0 titre="Deux chemins vers un nombre"
**L'idée** : transformer $f$, ou transformer $g$. Le produit scalaire ne voit pas la différence.
--- etape but="Par la gauche" ---
$Af$ d'abord, puis le produit scalaire.
--- etape but="Par la droite" ---
La seconde colonne de $A$, contre $g$.
--- etape but="Lequel choisir ?" ---
Compte les opérations, quand il y a mille entrées.
:::

:::exemple ref=K17/3 kp=MATH-402.C4:adjoint pourquoi_apres=1 titre="Cent quarante-quatre"
La plus grande valeur propre de $A^T A$ est 144.
--- etape but="Le lien" ---
$\lVert Au\rVert^2 = \langle Au, Au\rangle = \langle u, A^T A u\rangle$.
--- etape but="La racine" ---
Le plus grand carré possible est 144, donc la norme est 12. Voilà pourquoi $A^T A$ apparaît partout, en statistiques comme en mécanique : cette matrice mesure des longueurs au carré.
:::

:::manipuler ref=K18 kp=MATH-402.C4:adjoint modele=fonction famille=exponentielle u0=64 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=70 niveau=2 nom_x="passages" nom_y="écart d'angle" sans=formule masquer=antecedent titre="Tourner vers la bonne direction"
Chaque passage par $A^T A$ rapproche le vecteur de la direction cherchée. Avance d'un cran à la fois.
:::

:::carte ref=K19 kp=MATH-402.C4:adjoint lire=prop-noyau-image titre="Ce que l'on ne peut pas atteindre"
Trois équations, une seule inconnue. On fait au mieux, et il reste un écart. Où vit-il ?
:::

:::piege ref=K20 kp=MATH-402.C4:adjoint confiance=oui titre="L'hôtel qui a toujours une chambre"
Un hôtel infini, toutes les chambres sont prises. Un client arrive. Chacun se décale d'une porte.
--- apres ---
**En dimension infinie, une règle du lycée tombe.** Pour une matrice carrée, ne rien confondre et tout atteindre vont ensemble. Pour un opérateur, il faut vérifier les deux. L'hôtel infini de Hilbert raconte la même histoire.
:::

:::recap refs=P3,K17/1 kp=MATH-402.C4:adjoint titre="Le carré d'une norme"
:::

## Quand un petit bruit devient énorme {#S5}

:::predire ref=K21 kp=MATH-402.C4:rupture titre="Un doux qui a un frère violent"
La première fréquence passe entière. La deuxième, à moitié. La millième, à un millième. Maintenant, on fait marche arrière.
--- apres ---
**Effacer est facile, rétablir est dangereux.** Un opérateur qui lisse a un inverse qui hérisse. Les mathématiciens parlent de problème mal posé : la réponse existe, mais un rien la fait basculer.
:::

:::estompe ref=K22 kp=MATH-402.C4:rupture montrer=0 titre="Dériver une mesure"
**L'idée** : le même traitement, deux victimes très différentes.
--- etape but="Le bruit" ---
Petit, mais très rapide.
--- etape but="Le signal" ---
Grand, mais très lent.
--- etape but="Et dans l'autre sens ?" ---
Une intégrale fait la moyenne des bosses et des creux.
:::

:::carte ref=K23 kp=MATH-402.C4:rupture lire=prop-derivation titre="Un opérateur avec une adresse"
Il ne reçoit pas tout le monde. Avant de l'utiliser, demande qui a le droit d'entrer.
:::

:::exemple ref=K24/3 kp=MATH-402.C4:rupture pourquoi_apres=1 titre="Trois centièmes, sur un centième"
Atténuation 0,01, erreur de mesure 0,03.
--- etape but="Le signal revient" ---
On divise par 0,01 : le vrai coefficient est retrouvé.
--- etape but="L'erreur aussi" ---
$0{,}03 \div 0{,}01 = 3$. L'erreur était plus petite que tout ce que l'on regardait, elle dépasse maintenant la plupart des coefficients. Avant d'inverser, compare toujours l'atténuation au bruit.
:::

:::piege ref=K25 kp=MATH-402.C4:rupture confiance=oui titre="De la neige au lieu d'un visage"
La formule est exacte, le programme est juste, la machine est puissante. L'image est illisible.
--- apres ---
**Un calcul exact sur une donnée presque exacte peut être faux.** Le conditionnement mesure ce risque : le plus grand facteur, divisé par le plus petit. Ici, il était de mille.
:::

:::carte ref=K26 kp=MATH-402.C4:rupture lire=prop-regulariser titre="Un frein dans la formule"
Une petite constante, ajoutée au bon endroit. Regarde ce qu'elle fait quand $d$ est minuscule.
:::

:::recap refs=P4,K24/1 kp=MATH-402.C4:rupture titre="L'erreur aussi est divisée"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-402.C4:norme titre="« Une norme, pour une machine ? »"
On sait mesurer une flèche. On te demande de mesurer ce qui la transforme.
--- apres ---
**« Le pire des cas », puis la condition.** Ajoute que borné et continu sont ici la même chose. Puis donne une façon de calculer cette norme pour une matrice.
:::

:::carte ref=K28 kp=MATH-402.C4:integral titre="« Un exemple concret ? »"
On attend un objet de tous les jours. Tu en as un dans la poche, avec un objectif.
:::

:::piege ref=K29 kp=MATH-402.C4:adjoint confiance=oui titre="« Et l'adjoint, pour quoi faire ? »"
Une définition ne suffit pas. On veut un usage, et si possible un usage récent.
--- apres ---
**Trois usages, une seule égalité.** Moindres carrés, réseaux de neurones, opérateurs symétriques. Cite-en deux, et montre à chaque fois où le calcul change de côté.
:::

:::carte ref=K30 kp=MATH-402.C4:rupture titre="« Dans les films, ils y arrivent »"
Un enquêteur demande d'agrandir l'image. Le visage apparaît, net. Explique pourquoi c'est du cinéma.
:::

:::recap refs=K24/2 kp=MATH-402.C4:rupture titre="Encore une division risquée"
:::
