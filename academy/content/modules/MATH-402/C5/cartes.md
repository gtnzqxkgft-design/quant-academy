## Toute mesure linéaire est un produit scalaire {#S1}

:::mission ref=K01 kp=MATH-402.C5:forme retour=S2 titre="Le secret de la caisse"
Une caisse avale un panier et affiche un nombre. Tu ne vois rien de ce qui se passe à l'intérieur. Que te faut-il pour la remplacer ?
--- apres ---
**Une mesure linéaire cache un vecteur.** Une caisse cache une liste de prix. Un capteur cache une fonction. Un marché cache un facteur, qui dit ce que vaut un euro dans chaque situation. Le même théorème s'applique aux trois, et tu vas le démontrer.
:::

:::predire ref=K02 kp=MATH-402.C5:sensible titre="Lire en un seul point"
Tu poses le doigt sur la courbe, à l'abscisse 0,5, et tu lis la hauteur. Rien de plus simple, en apparence.
--- apres ---
**La lecture en un point est la mesure la plus nerveuse qui soit.** $L^2$ regarde l'énergie totale. Une aiguille n'a presque pas d'énergie, et elle suffit à fausser la lecture.
:::

## Une mesure est un vecteur {#S2}

:::estompe ref=K03 kp=MATH-402.C5:forme montrer=0 titre="Interroger une machine"
**L'idée** : une machine linéaire se trahit, si l'on pose les bonnes questions.
--- etape but="La direction manquante" ---
$(0 ; 1)$, c'est $(1 ; 1)$ moins $(1 ; 0)$.
--- etape but="Prévoir une réponse" ---
Un produit scalaire, et c'est tout.
--- etape but="La plus forte montée" ---
Pense à l'angle, pas à la plus grande coordonnée.
:::

:::piege ref=K04 kp=MATH-402.C5:forme confiance=oui titre="Une droite, donc linéaire ?"
La courbe du prix est une droite. Le mot « linéaire » semble fait pour elle.
--- apres ---
**Passe-lui zéro.** Une machine linéaire rend zéro quand on ne lui donne rien. C'est le test le plus rapide. S'il échoue, on retire la constante, et on travaille sur ce qui reste.
:::

:::exemple ref=K05/3 kp=MATH-402.C5:forme pourquoi_apres=1 titre="Mesurer $x^8$"
$\ell(f) = \int_0^1 x\, f(x)\, dx$, appliquée à $x^8$.
--- etape but="Le produit" ---
$x \times x^8 = x^9$.
--- etape but="L'intégrale" ---
$\frac{1}{10}$. Le nombre 0,1 dit à quel point $x^8$ ressemble à $x$, compte tenu de leurs tailles. C'est un produit scalaire, caché dans une intégrale.
:::

:::carte ref=K06 kp=MATH-402.C5:forme lire=prop-riesz titre="Le grand théorème"
Il date du début du XXe siècle, et il tient en une ligne. Laquelle ?
:::

:::predire ref=K07 kp=MATH-402.C5:forme titre="Ce que la machine ne voit pas"
Certaines fonctions donnent zéro. La machine est aveugle à leur présence.
--- apres ---
**Ce qu'une mesure ignore dit ce qu'elle est.** L'ensemble des zéros est un mur. Son angle droit donne la direction du vecteur caché. Il ne reste qu'à trouver sa longueur.
:::

:::carte ref=K08 kp=MATH-402.C5:forme titre="La preuve, dans l'ordre"
Cinq lignes. La troisième a l'air tombée du ciel : elle fabrique exprès un vecteur que la machine ne voit pas.
:::

:::recap refs=P1,K05/1 kp=MATH-402.C5:forme titre="Le vecteur derrière la mesure"
:::

## Une mesure plus ou moins nerveuse {#S3}

:::carte ref=K09 kp=MATH-402.C5:sensible lire=prop-norme-forme titre="La fonction qui la fait réagir le plus"
Toutes les fonctions ont la même longueur. Une seule fait bondir l'aiguille.
:::

:::estompe ref=K10 kp=MATH-402.C5:sensible montrer=0 titre="Huit et quinze"
**L'idée** : lis le vecteur caché, puis raisonne avec des longueurs et des angles.
--- etape but="La norme" ---
La longueur du vecteur caché.
--- etape but="Un vecteur ignoré" ---
Calcule, puis regarde l'angle.
--- etape but="Le record" ---
Dans la meilleure direction, avec une longueur de 2.
:::

:::piege ref=K11 kp=MATH-402.C5:sensible confiance=oui titre="Toujours plus fin"
Une fenêtre d'une seconde, puis d'un dixième, puis d'un millième. Le détail apparaît. Autre chose aussi.
--- apres ---
**La finesse se paie en nervosité.** Diviser la fenêtre par cent multiplie par dix la réaction au bruit. Le bon réglage dépend du bruit, pas seulement du détail que l'on cherche.
:::

:::exemple ref=K12/3 kp=MATH-402.C5:sensible pourquoi_apres=1 titre="Un quart de seconde"
La fenêtre mesure 0,25.
--- etape but="La racine" ---
$\sqrt{0{,}25} = 0{,}5$.
--- etape but="L'inverse" ---
$1 \div 0{,}5 = 2$. La fonction cachée vaut 4 sur la fenêtre, et son énergie est $16 \times 0{,}25 = 4$. Sa longueur est donc bien 2.
:::

:::carte ref=K13 kp=MATH-402.C5:sensible titre="Trois questions, trois réponses"
Le programme ne sait rien de la machine. Il l'interroge direction par direction. Il manque la question.
:::

:::predire ref=K14 kp=MATH-402.C5:sensible titre="D'où vient le gradient ?"
On te l'a présenté comme une liste de dérivées. Il y a une meilleure raison.
--- apres ---
**Le gradient est le représentant de la dérivée.** Il dépend donc du produit scalaire choisi. En changeant la façon de mesurer les angles, on change la direction de plus forte pente. Certaines méthodes d'apprentissage en profitent.
:::

:::recap refs=P2,K12/1 kp=MATH-402.C5:sensible titre="Fenêtre étroite, capteur nerveux"
:::

## Comparer sans écrire les coordonnées {#S4}

:::predire ref=K15 kp=MATH-402.C5:noyau titre="Un problème plat, une solution en relief"
Sur la feuille, les deux couleurs sont emmêlées comme une cible et son centre. Et si l'on soulevait les points ?
--- apres ---
**Plus de coordonnées, moins de courbes.** Un problème impossible à trancher avec une droite devient facile avec un plan. Reste une question : comment travailler avec des millions de coordonnées sans les écrire ?
:::

:::estompe ref=K16 kp=MATH-402.C5:noyau montrer=0 titre="Le raccourci"
**L'idée** : le carré d'un produit scalaire est déjà un produit scalaire, dans un espace plus grand.
--- etape but="Le chemin court" ---
Un produit scalaire, puis un carré.
--- etape but="Le terme croisé" ---
Deux racines de 2 se rencontrent.
--- etape but="La vérification" ---
Le total doit redonner le chemin court.
:::

:::exemple ref=K17/3 kp=MATH-402.C5:noyau pourquoi_apres=1 titre="Trois et deux"
$k(3, 2) = (1 + 3 \times 2)^2$.
--- etape but="La parenthèse" ---
$1 + 6 = 7$.
--- etape but="Le carré" ---
$49$. En développant, on trouve $1 + 2xy + x^2 y^2$ : le produit scalaire de $(1 ;\ \sqrt{2}\, x ;\ x^2)$ et de $(1 ;\ \sqrt{2}\, y ;\ y^2)$. Ce noyau connaît donc toutes les paraboles.
:::

:::manipuler ref=K18 kp=MATH-402.C5:noyau modele=fonction famille=exponentielle u0=1 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=1.1 niveau=0.125 nom_x="distance" nom_y="ressemblance" sans=formule masquer=antecedent titre="La ressemblance s'éteint"
Deux points se ressemblent de moins en moins quand ils s'éloignent. Avance d'une unité à la fois.
:::

:::carte ref=K19 kp=MATH-402.C5:noyau lire=def-rkhs titre="Un espace où l'on peut lire"
Dans $L^2$, on ne pouvait pas poser le doigt sur la courbe. Ici, on peut. Qu'a-t-on gagné, exactement ?
:::

:::piege ref=K20 kp=MATH-402.C5:noyau confiance=oui titre="L'infini dans un tableau"
Une infinité de coordonnées, un ordinateur ordinaire, et une réponse exacte. Il croit à un tour de magie.
--- apres ---
**On ne demande que des ressemblances.** Pour cent observations, dix mille nombres. La limite de la méthode est là : pour un million d'observations, le tableau aurait mille milliards de cases.
:::

:::recap refs=P3,K17/1 kp=MATH-402.C5:noyau titre="La parenthèse, puis le carré"
:::

## Un prix est un produit scalaire {#S5}

:::predire ref=K21 kp=MATH-402.C5:prix titre="Le même gain, au mauvais moment"
Cent euros quand tout va bien. Cent euros quand tout va mal. Les chances sont égales.
--- apres ---
**Le moment compte autant que le montant.** Un prix ne pèse pas seulement les chances. Il pèse aussi le besoin. Il faut donc un second poids par état : c'est le facteur $m$.
:::

:::estompe ref=K22 kp=MATH-402.C5:prix montrer=0 titre="Trois contrats, un seul facteur"
**L'idée** : pour chaque état, la probabilité, fois le facteur, fois le paiement.
--- etape but="Le contrat sûr" ---
Les deux états comptent.
--- etape but="L'assurance" ---
Un seul état paie, le mauvais.
--- etape but="Le contrat des bons jours" ---
Tu peux le calculer de deux façons.
:::

:::carte ref=K23 kp=MATH-402.C5:prix lire=prop-prix titre="Une règle de cohérence"
Un café coûte 2 euros, un croissant 1 euro. Les deux ensemble, 3 euros. Cette banalité a une conséquence immense.
:::

:::exemple ref=K24/3 kp=MATH-402.C5:prix pourquoi_apres=1 titre="Quatre-vingts euros, un jour sur dix"
Paiement de 80 euros, probabilité 0,1, facteur 2.
--- etape but="L'espérance" ---
$0{,}1 \times 80 = 8$ euros.
--- etape but="Le prix" ---
$8 \times 2 = 16$ euros. Le contrat coûte deux fois son espérance. C'est cher pour un pari, raisonnable pour une protection. Le facteur mesure cette différence.
:::

:::piege ref=K25 kp=MATH-402.C5:prix confiance=oui titre="Que dit un prix, vraiment ?"
Les assurances contre un krach sont chères. Il en conclut que tout le monde attend un krach.
--- apres ---
**Un prix mélange deux choses.** La chance que cela arrive, et l'utilité de l'argent ce jour-là. Un prix élevé, seul, ne permet pas de les séparer. Beaucoup de titres de journaux l'oublient.
:::

:::carte ref=K26 kp=MATH-402.C5:prix titre="Le signe interdit"
Suppose, juste une minute, que $m$ devienne négatif quelque part. Suis l'argent.
:::

:::recap refs=P4,K24/1 kp=MATH-402.C5:prix titre="Chance, facteur, paiement"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-402.C5:forme titre="« Le théorème, s'il vous plaît »"
On attend un énoncé précis, avec ses hypothèses. Deux mots sont essentiels.
--- apres ---
**« Hilbert » et « continue ».** Sans espace complet, le vecteur peut manquer. Sans continuité, il n'existe pas. Donne les deux mots, puis une image, puis l'idée de la preuve : l'angle droit avec les zéros.
:::

:::carte ref=K28 kp=MATH-402.C5:sensible titre="« Et sans la continuité ? »"
Le jury veut savoir si tu récites, ou si tu comprends à quoi sert chaque hypothèse.
:::

:::piege ref=K29 kp=MATH-402.C5:noyau confiance=oui titre="« C'est une astuce, ou des maths ? »"
Une question d'entretien fréquente en science des données. Reste simple.
--- apres ---
**Les deux.** L'astuce remplace un produit scalaire par une fonction. Les mathématiques garantissent qu'un espace existe derrière, et que la meilleure réponse est une combinaison finie de noyaux.
:::

:::carte ref=K30 kp=MATH-402.C5:prix titre="« Pourquoi pas l'espérance ? »"
Une question courte, posée à presque tous les candidats en finance de marché. La réponse aussi peut être courte.
:::

:::recap refs=K24/2 kp=MATH-402.C5:prix titre="Encore un prix"
:::
