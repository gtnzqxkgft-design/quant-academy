## Deux courbes et un zéro {#S1}

:::mission ref=K01 kp=MATH-402.C1:produit retour=S2 titre="Deux courbes, un seul nombre"
Deux ondes avancent côte à côte. Par moments elles montent ensemble. Par moments, l'une monte quand l'autre descend.
--- apres ---
**Une fonction est un vecteur.** Elle a une longueur, elle fait des angles, elle projette une ombre. Avec cette seule idée, on filtre un son, on compresse une image, on fait une régression et l'on décrit un atome. Tout le module en découle.
:::

:::predire ref=K02 kp=MATH-402.C1:norme titre="Un pic immense, presque invisible"
Un éclair monte très haut, puis s'éteint aussitôt. Sur le graphique, on ne voit que lui.
--- apres ---
**La norme mesure l'énergie, pas la hauteur.** Un pic très fin en a peu. C'est la bonne mesure pour un son ou un signal électrique. Ce serait la mauvaise pour la solidité d'un pont, où un seul point qui casse suffit.
:::

## Multiplier, puis additionner {#S2}

:::estompe ref=K03 kp=MATH-402.C1:produit montrer=0 titre="Trois intégrales, un angle droit"
**L'idée** : un produit, une intégrale, un nombre.
--- etape but="Avec une constante" ---
Multiplier par 1 ne change rien.
--- etape but="Avec deux puissances" ---
Ajoute les exposants d'abord.
--- etape but="Fabriquer un angle droit" ---
Retire à $x$ juste ce qu'il faut.
:::

:::piege ref=K04 kp=MATH-402.C1:produit confiance=oui titre="Il manque la moitié du travail"
Il multiplie deux fonctions, il obtient une fonction. Il pose son crayon, satisfait.
--- apres ---
**Deux fonctions entrent, un nombre sort.** Si ta réponse contient encore $x$, tu n'as pas fini. Ce contrôle prend une seconde, et il sert à chaque fois.
:::

:::exemple ref=K05/3 kp=MATH-402.C1:produit pourquoi_apres=1 titre="$x^2$ et $x^5$"
On cherche $\langle x^2, x^5\rangle$ sur $[0 ; 1]$.
--- etape but="Le produit" ---
$x^2 \times x^5 = x^7$.
--- etape but="L'intégrale" ---
$\int_0^1 x^7\, dx = \frac{1}{8} = 0{,}125$. Le résultat est positif : sur $[0 ; 1]$, ces deux fonctions ne s'opposent jamais. Toutes les puissances de $x$ y font entre elles des angles aigus.
:::

:::carte ref=K06 kp=MATH-402.C1:produit lire=def-produit-scalaire titre="Une contrefaçon"
La formule est courte, élégante, facile à calculer. Avant de l'accepter, relis les trois règles.
:::

:::predire ref=K07 kp=MATH-402.C1:produit titre="De la liste à la courbe"
D'un côté dix nombres sur une feuille. De l'autre une courbe, tracée d'un seul geste.
--- apres ---
**Une intégrale est une somme, avec un pas très fin.** Donc tout ce que tu sais sur les vecteurs va resservir : longueur, angle, projection, base. La nouveauté tient en un mot, l'infini, et il faudra le surveiller.
:::

:::carte ref=K08 kp=MATH-402.C1:produit titre="Deux escaliers"
Pas de formule savante, juste des marches. Ici, l'intégrale se fait de tête.
:::

:::recap refs=P1,K05/1 kp=MATH-402.C1:produit titre="Exposants, puis aire"
:::

## Longueurs et angles {#S3}

:::carte ref=K09 kp=MATH-402.C1:norme lire=def-norme titre="Une distance nulle"
Deux fonctions à distance zéro. On a envie de dire qu'elles sont égales. Presque.
:::

:::estompe ref=K10 kp=MATH-402.C1:norme montrer=0 titre="L'angle entre une droite et une constante"
**L'idée** : la formule des flèches, appliquée à des fonctions. La norme de 1 vaut 1.
--- etape but="Une longueur" ---
Au carré, puis on intègre.
--- etape but="Un cosinus" ---
Le produit scalaire, divisé par les deux normes.
--- etape but="Un angle" ---
Un cosinus célèbre.
:::

:::piege ref=K11 kp=MATH-402.C1:norme confiance=oui titre="Un six de trop"
Il a passé dix minutes sur son intégrale. Il est sûr de lui. Tu n'as besoin que de trois secondes.
--- apres ---
**Cauchy-Schwarz est un détecteur d'erreurs.** Multiplie les deux normes : le produit scalaire ne peut pas dépasser ce nombre, ni descendre sous son opposé. Une corrélation de 1,2 est fausse pour la même raison.
:::

:::exemple ref=K12/3 kp=MATH-402.C1:norme pourquoi_apres=1 titre="Une constante, sur 25"
Une fonction vaut 2 partout, sur un intervalle de longueur 25.
--- etape but="L'aire sous le carré" ---
$2^2 \times 25 = 100$.
--- etape but="La racine" ---
$\sqrt{100} = 10$. La longueur de l'intervalle compte, mais par sa racine : quatre fois plus long, deux fois plus grand. Tu as déjà croisé cette racine, dans l'écart type d'une somme de tirages.
:::

:::carte ref=K13 kp=MATH-402.C1:norme titre="La boucle des ingénieurs"
Un ordinateur ne voit pas de courbes. Il voit des mesures, à intervalles réguliers. Complète sa boucle.
:::

:::predire ref=K14 kp=MATH-402.C1:norme titre="Un nom que tu connais"
Deux colonnes de chiffres, centrées. On calcule l'angle entre elles, comme s'il s'agissait de flèches.
--- apres ---
**Une corrélation est un cosinus.** Zéro : à angle droit. Un : même direction. Moins un : directions opposées. Tu peux maintenant dessiner une statistique, au lieu de la réciter.
:::

:::recap refs=P2,K12/1 kp=MATH-402.C1:norme titre="La racine de la longueur"
:::

## Pythagore, sans dessin {#S4}

:::predire ref=K15 kp=MATH-402.C1:pythagore titre="Six et huit"
Deux placements qui s'ignorent. Tu les achètes tous les deux, et tu veux connaître le risque de l'ensemble.
--- apres ---
**Les risques forment un triangle rectangle.** L'hypoténuse est plus courte que la somme des côtés, et cette différence est gratuite. Retiens la condition : aucun lien entre les deux. Quand tout chute ensemble, l'angle se referme, et le cadeau disparaît.
:::

:::estompe ref=K16 kp=MATH-402.C1:pythagore montrer=0 titre="Une intégrale offerte"
**L'idée** : $2x$ se coupe en deux morceaux perpendiculaires, 1 et $2x - 1$.
--- etape but="L'angle droit" ---
L'intégrale de $2x - 1$.
--- etape but="Le petit côté" ---
Développe le carré, puis intègre.
--- etape but="L'hypoténuse" ---
Rien à intégrer, deux nombres à ajouter.
:::

:::exemple ref=K17/3 kp=MATH-402.C1:pythagore pourquoi_apres=1 titre="Neuf et douze"
$\lVert f\rVert = 9$, $\lVert g\rVert = 12$, et $\langle f, g\rangle = 0$.
--- etape but="Les carrés" ---
$81 + 144 = 225$.
--- etape but="La racine" ---
$\sqrt{225} = 15$. Et $\lVert f - g\rVert$ ? 15 aussi : à angle droit, le signe ne change rien. Les deux diagonales d'un rectangle ont la même longueur.
:::

:::manipuler ref=K18 kp=MATH-402.C1:pythagore modele=fonction famille=affine m=-2 p=8 x=0 x_min=0 x_max=8 x_pas=0.5 y_min=-8 y_max=8 niveau=0 nom_x="retrait a" nom_y="produit scalaire" sans=formule masquer=antecedent titre="Mettre à angle droit"
Fais glisser le point. Le produit scalaire baisse, touche zéro, puis devient négatif. Arrête-toi à l'angle droit.
:::

:::carte ref=K19 kp=MATH-402.C1:pythagore lire=prop-pythagore titre="Quatre lignes, aucune figure"
Tu connais ce théorème depuis longtemps. Voici sa preuve la plus courte.
:::

:::piege ref=K20 kp=MATH-402.C1:pythagore confiance=oui titre="Une taille sans angles"
Mesurer une fonction par son point le plus haut : c'est simple, c'est clair, et cela semble innocent.
--- apres ---
**Certaines normes n'ont pas d'angles.** Sans produit scalaire, plus de perpendiculaire, plus de Pythagore, plus de projection facile. Voilà pourquoi $L^2$ a une place à part parmi tous les espaces $L^p$.
:::

:::recap refs=P3,K17/1 kp=MATH-402.C1:pythagore titre="L'hypoténuse"
:::

## Un espace sans trou {#S5}

:::predire ref=K21 kp=MATH-402.C1:complet titre="La rampe et la marche"
Une rampe pour fauteuil roulant. On la raccourcit, encore et encore. Au bout, elle ressemble à une marche.
--- apres ---
**Un espace peut avoir des trous.** On s'approche d'un point, et ce point n'est pas dans l'espace. Tu as déjà vu cela : 1,4 ; 1,41 ; 1,414… sont des fractions, $\sqrt{2}$ n'en est pas une.
:::

:::estompe ref=K22 kp=MATH-402.C1:complet montrer=0 titre="Près, et pourtant loin"
**L'idée** : la même rampe, mesurée de deux façons.
--- etape but="L'énergie de l'écart" ---
Un tiers de la largeur.
--- etape but="La distance" ---
Une racine carrée.
--- etape but="Le pire écart" ---
Place-toi juste après le saut.
:::

:::carte ref=K23 kp=MATH-402.C1:complet lire=def-hilbert titre="L'intrus"
Trois espaces, trois produits scalaires. L'un des trois laisse échapper des limites.
:::

:::exemple ref=K24/3 kp=MATH-402.C1:complet pourquoi_apres=1 titre="Six, puis quatre cinquièmes"
Une suite commence par 6. Chaque terme vaut 0,8 fois le précédent.
--- etape but="Les carrés" ---
$36$, puis $36 \times 0{,}64$, et ainsi de suite. La raison des carrés est $0{,}64$.
--- etape but="La somme" ---
$36 \div 0{,}36 = 100$. La norme vaut donc 10. Une infinité de coordonnées, une longueur finie : ce vecteur a le droit d'entrer dans $\ell^2$.
:::

:::piege ref=K25 kp=MATH-402.C1:complet confiance=oui titre="Trop lente pour entrer"
Ses termes rapetissent, sans fin. Il voit la suite s'éteindre, il l'admet dans l'espace.
--- apres ---
**Tendre vers zéro est nécessaire, pas suffisant.** Il faut une somme de carrés finie. Entre $\frac{1}{\sqrt{n}}$ et $\frac{1}{n}$, la frontière passe. L'œil ne la voit pas, le calcul la trouve.
:::

:::carte ref=K26 kp=MATH-402.C1:complet titre="À quoi bon ?"
Un mot abstrait, une garantie très concrète. Pense à ce que tu fais quand tu améliores une approximation, étape après étape.
:::

:::recap refs=P4,K24/1 kp=MATH-402.C1:complet titre="Une infinité de termes, une longueur"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-402.C1:produit titre="« Perpendiculaires, dites-vous ? »"
On te regarde avec un peu de scepticisme. Deux courbes à angle droit, vraiment ?
--- apres ---
**Donne la formule, puis un exemple calculé.** « La constante 1 et $x - 0{,}5$, sur $[0 ; 1]$ » : tout le monde peut vérifier de tête. Un bon exemple vaut mieux qu'une définition répétée deux fois.
:::

:::carte ref=K28 kp=MATH-402.C1:norme titre="« Énoncez, puis appliquez »"
Une inégalité à deux noms propres. Prépare l'énoncé, et surtout un usage.
:::

:::piege ref=K29 kp=MATH-402.C1:pythagore confiance=oui titre="« Pythagore, en finance ? »"
La question amuse la salle. Elle est pourtant sérieuse, et ta réponse tient en trois phrases.
--- apres ---
**N'oublie pas la condition.** La réponse complète dit ce qui se passe à angle droit, puis ce qui se passe quand l'angle se referme. Celui qui ne donne que la première moitié a appris une formule.
:::

:::carte ref=K30 kp=MATH-402.C1:complet titre="« Pourquoi pas les fonctions continues ? »"
Elles sont familières, elles sont jolies. Il y a pourtant une raison de les quitter.
:::

:::recap refs=K24/2 kp=MATH-402.C1:complet titre="Encore une somme de carrés"
:::
