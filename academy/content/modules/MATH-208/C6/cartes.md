## Un disque rayé {#S1}

:::mission ref=K01 kp=MATH-208.C6:corriger retour=S5 titre="La musique continue"
Une rayure bien visible, en travers du disque. Tu appuies quand même sur lecture, en fermant un œil.
--- apres ---
**Réparer, ce n'est pas deviner : c'est résoudre une équation.** Il faut pour cela un monde fini où l'on sait diviser. Les horloges ordinaires n'y suffisent pas. On va donc en fabriquer un sur mesure.
:::

:::predire ref=K02 kp=MATH-208.C6:tailles titre="Le corps absent"
Sept mondes rangés sur une étagère. Entre 5 et 7, une place vide, et un peu de poussière.
--- apres ---
**Les tailles permises sont les puissances des nombres premiers.** Pour chacune, il existe un corps, et un seul, aux noms près. Entre les deux, rien.
:::

## Quatre, puis huit {#S2}

:::estompe ref=K03 kp=MATH-208.C6:construire montrer=0 titre="Le plus petit monde nouveau"
**L'idée** : fais comme pour les nombres complexes, mais avec 0 et 1 pour seuls coefficients.
--- etape but="Compter" ---
Un reste a deux coefficients. Chacun a deux valeurs.
--- etape but="La règle" ---
$X^2 + X + 1$ vient de devenir zéro. Fais passer deux termes de l'autre côté.
--- etape but="Un pas de plus" ---
Multiplie par $X$, et applique la règle encore une fois.
:::

:::piege ref=K04 kp=MATH-208.C6:construire confiance=oui titre="Quatre et quatre"
Il a compté les éléments des deux côtés. Quatre ici, quatre là. L'affaire est classée.
--- apres ---
**La taille ne dit pas tout.** L'horloge à 4 heures a un seul générateur pour l'addition. Le corps à 4 éléments, lui, s'additionne comme le matelas du chapitre 1.
:::

:::exemple ref=K05/3 kp=MATH-208.C6:construire pourquoi_apres=1 titre="$6 + 3$, sans retenue"
Trois interrupteurs : 4, 2 et 1. Ajouter, c'est basculer.
--- etape but="Écrire" ---
$6 = 4 + 2$, et $3 = 2 + 1$.
--- etape but="Barrer" ---
Le 2 est là deux fois : il s'efface. Il reste $4 + 1 = 5$. C'est une addition de polynômes, $X^2 + X$ plus $X + 1$, où $X + X = 0$.
:::

:::carte ref=K06 kp=MATH-208.C6:construire lire=def-huit titre="Huit devient trois"
Un nombre trop grand frappe à la porte. On le laisse entrer, mais il doit changer de nom.
:::

:::predire ref=K07 kp=MATH-208.C6:construire titre="Le même, deux fois"
Tu allumes la lumière. Tu appuies encore une fois sur le même bouton.
--- apres ---
**Ajouter et retrancher sont une seule opération.** Dans un corps où $1 + 1 = 0$, on n'écrit plus jamais de signe moins. Une erreur ajoutée deux fois disparaît.
:::

:::carte ref=K08 kp=MATH-208.C6:construire lire=def-huit titre="Un polynôme incassable"
Tu cherches une fissure. Il n'y a que deux endroits où regarder.
:::

:::recap refs=P1,K05/1 kp=MATH-208.C6:construire titre="Construire, puis ajouter"
:::

## Les tailles permises {#S3}

:::carte ref=K09 kp=MATH-208.C6:tailles lire=prop-taille titre="Un, plus un, plus un"
On ajoute la même brique, jusqu'à ce que la tour disparaisse.
:::

:::classer ref=K10 kp=MATH-208.C6:tailles titre="Permis, ou interdit ?"
Pour chaque taille, cherche ses nombres premiers. S'il y en a deux différents, c'est fini.
:::

:::piege ref=K11 kp=MATH-208.C6:tailles confiance=oui titre="Huit fois un"
Il compte sur ses doigts. Il en est à sept, et il a l'air de savoir où il va.
--- apres ---
**Le nombre de fois 1 qui donne 0 s'appelle la caractéristique.** Elle est première. Pour les corps à 4, 8, 16 ou 256 éléments, c'est 2.
:::

:::exemple ref=K12/3 kp=MATH-208.C6:tailles pourquoi_apres=1 titre="Sept heures, degré 2"
On part d'une horloge, et l'on monte d'un étage.
--- etape but="Un reste" ---
$a + bX$ : deux coefficients, sept choix pour chacun.
--- etape but="Compter" ---
$7^2 = 49$ éléments. L'horloge à 49 heures a la même taille, mais $7 \times 7 = 0$ là-bas. Seul le quotient sait diviser.
:::

:::carte ref=K13 kp=MATH-208.C6:tailles titre="L'inventaire"
Neuf étiquettes, de 2 à 10. Certaines n'auront jamais de boîte.
:::

:::predire ref=K14 kp=MATH-208.C6:tailles titre="Deux recettes"
Deux cuisines, deux recettes, et un gâteau à huit parts dans chaque four.
--- apres ---
**Un corps fini est déterminé par sa taille.** On note $\mathbb{F}_q$ celui qui a $q$ éléments. Le choix du polynôme ne change que les étiquettes, et l'on prend celui qui rend les calculs commodes.
:::

:::recap refs=P2,K12/1 kp=MATH-208.C6:tailles titre="Combien d'éléments ?"
:::

## Un nombre les fait tous {#S4}

:::predire ref=K15 kp=MATH-208.C6:generateur titre="Doubler, encore et encore"
Un mille-feuille de multiplications. À la septième, quelqu'un reconnaît la première assiette.
--- apres ---
**Tous les éléments non nuls tiennent sur un seul cercle.** Les multiplications deviennent des additions de numéros. On note $\alpha$ un nombre qui fait le tour complet.
:::

:::estompe ref=K16 kp=MATH-208.C6:generateur montrer=0 titre="Une liste au lieu d'une table"
**L'idée** : chaque nombre a un numéro. Travaille avec les numéros, puis reviens aux nombres.
--- etape but="Lire un numéro" ---
Attention au premier de la liste. Il porte le numéro 0.
--- etape but="Multiplier" ---
Deux numéros, une somme, et un tour de sept pas.
--- etape but="Trouver un inverse" ---
Combien de pas manque-t-il pour revenir à 1 ?
:::

:::exemple ref=K17/3 kp=MATH-208.C6:generateur pourquoi_apres=1 titre="$\alpha^{20} \times \alpha^{17}$, parmi 32"
Deux grands exposants, et un cercle un peu plus petit qu'on ne le croit.
--- etape but="Ajouter" ---
$20 + 17 = 37$.
--- etape but="Enlever un tour" ---
31 éléments ne sont pas nuls : le tour fait 31 pas, et $37 - 31 = 6$. Avec 32, on aurait compté zéro, qui n'est la puissance de personne.
:::

:::manipuler ref=K18 kp=MATH-208.C6:generateur modele=fonction famille=affine m=3 p=0 x=1 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=30 niveau=21 nom_x="multiplications par 3" nom_y="pas" sans=formule masquer=antecedent titre="Trois pas à la fois"
Chaque multiplication avance de trois pas sur un cercle de sept. Guette le retour au départ.
:::

:::carte ref=K19 kp=MATH-208.C6:generateur lire=prop-cyclique titre="La preuve en morceaux"
Quatre lignes. La dernière sort d'un chapitre que tu viens de quitter.
:::

:::piege ref=K20 kp=MATH-208.C6:generateur confiance=oui titre="Une case sur deux"
Il a dessiné le cercle, colorié une case sur deux, et posé son crayon trop tôt.
--- apres ---
**Sauter $k$ cases visite tout, si $k$ et la longueur du tour n'ont pas de diviseur commun.** C'est la règle du premier chapitre, sur un nouveau cercle.
:::

:::recap refs=P3,K17/1 kp=MATH-208.C6:generateur titre="Le tour fait un pas de moins"
:::

## Retrouver ce qui est perdu {#S5}

:::predire ref=K21 kp=MATH-208.C6:corriger titre="Un trou dans la liste"
Une goutte de café est tombée sur un nombre. On voit très bien lequel, mais on ne le lit plus.
--- apres ---
**Un trou connu coûte une équation.** Une erreur cachée en coûte deux, parce qu'il faut aussi la localiser. Il va donc falloir une seconde somme, différente de la première.
:::

:::estompe ref=K22 kp=MATH-208.C6:corriger montrer=0 titre="Où, et de combien ?"
**L'idée** : une erreur $e$ dans la case $i$ ajoute $e$ à la première somme, et $2^i \times e$ à la seconde.
--- etape but="Lire la première somme" ---
Tout devrait faire zéro. Ce n'est pas le cas.
--- etape but="Trouver la case" ---
Divise la seconde par la première, avec les numéros.
--- etape but="Réparer" ---
Ajouter deux fois la même chose, dans ce monde, n'a aucun effet.
:::

:::carte ref=K23 kp=MATH-208.C6:corriger titre="Pourquoi pas une horloge ?"
Elle était là, au mur, gratuite, avec ses huit heures. On l'a pourtant laissée de côté.
:::

:::exemple ref=K24/3 kp=MATH-208.C6:corriger pourquoi_apres=1 titre="$A = \alpha^3$ et $B = \alpha^1$"
Deux sommes qui auraient dû être nulles. Elles parlent, si l'on sait les écouter.
--- etape but="Diviser" ---
$\alpha^1 \div \alpha^3 = \alpha^{-2}$.
--- etape but="Revenir dans le tour" ---
$-2 + 7 = 5$ : c'est la case 5. Si $A$ était nul et $B$ non nul, aucune case ne conviendrait : on saurait alors qu'il y a plus d'une erreur.
:::

:::piege ref=K25 kp=MATH-208.C6:corriger confiance=oui titre="Deux contrôles, deux erreurs"
Il a fait le compte sur le coin de la table. Un pour un, cela lui paraît honnête.
--- apres ---
**Deux contrôles par erreur, un par trou.** C'est la règle des codes de Reed et Solomon, publiés en 1960. Avec quatre contrôles, on répare deux erreurs cachées, ou quatre trous.
:::

:::carte ref=K26 kp=MATH-208.C6:corriger titre="Multiplier sans multiplier"
La machine a une liste de sept nombres, et la permission de regarder dedans.
:::

:::recap refs=P4,K24/1 kp=MATH-208.C6:corriger titre="Quelle case ?"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-208.C6:construire titre="« Donnez-m'en un »"
On te demande un objet, pas une définition. Tu as une craie, et trente secondes.
--- apres ---
**Donner les éléments, la règle, et la raison.** Trois informations, dans cet ordre. La raison tient en quatre mots : le polynôme est irréductible.
:::

:::carte ref=K28 kp=MATH-208.C6:tailles titre="« Pourquoi pas six ? »"
Trois raisons te viennent. Deux sont vraies aussi pour des tailles qui marchent très bien.
:::

:::piege ref=K29 kp=MATH-208.C6:generateur confiance=oui titre="« Toujours un seul ? »"
Tu as une preuve toute fraîche. On te propose de l'appliquer un peu plus loin.
--- apres ---
**Cherche la ligne qui casse.** Sur 8 heures, $X^2 - 1$ a quatre racines. La preuve reposait sur « pas plus de racines que le degré », et cette ligne demande un corps.
:::

:::carte ref=K30 kp=MATH-208.C6:corriger titre="« À quoi cela sert-il ? »"
La salle se tait. C'est la question que tout le monde se posait depuis le chapitre 1.
:::

:::recap refs=K24/2 kp=MATH-208.C6:corriger titre="Encore une case abîmée"
:::
