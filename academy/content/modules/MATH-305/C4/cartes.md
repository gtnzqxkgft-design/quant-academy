## La calculette et le trou {#S1}

:::mission ref=K01 kp=MATH-305.C4:cauchy retour=S2 titre="Une calculette têtue"
Elle ne connaît que les fractions, et elle ne se décourage jamais. À chaque étape, elle est deux fois plus sûre d'elle.
--- apres ---
**Une suite peut avoir tout ce qu'il faut pour converger, sauf un endroit où aller.** Ce chapitre apprend à reconnaître ces suites, à repérer les trous, puis à les boucher. À la fin, les points de l'espace seront des fonctions, et les trous seront bien plus surprenants.
:::

:::predire ref=K02 kp=MATH-305.C4:complet titre="Sans connaître l'arrivée"
Tu suis des gens dans la brume. Tu ne vois pas où ils vont, mais tu les vois, eux.
--- apres ---
**Ils se serrent les uns contre les autres : ils approchent.** Reste une question : y a-t-il quelqu'un, là où ils arrivent ? Elle ne dépend plus de la suite. Elle dépend de l'espace.
:::

## Se rapprocher entre soi {#S2}

:::estompe ref=K03 kp=MATH-305.C4:cauchy montrer=0 titre="Loin dans la suite"
**L'idée** : prends deux termes très éloignés l'un de l'autre, et mesure.
--- etape but="Dix et vingt" ---
Écris les deux nombres en décimales.
--- etape but="Dix et mille" ---
Le second est presque nul.
--- etape but="À partir d'un rang" ---
Tous les termes suivants sont coincés entre 0 et lui.
:::

:::piege ref=K04 kp=MATH-305.C4:cauchy confiance=oui titre="De plus petits pas"
Il a tracé les premiers termes. La courbe s'aplatit, c'est très net.
--- apres ---
**Se rapprocher de son voisin, ce n'est pas se rapprocher de tout le monde.** Beaucoup de programmes s'arrêtent quand « ça ne bouge presque plus ». Sur $\sqrt n$, ils rendraient un nombre qui ne veut rien dire.
:::

:::exemple ref=K05/3 kp=MATH-305.C4:cauchy pourquoi_apres=1 titre="Quatre fois plus court"
Un pas de 6, puis chaque pas quatre fois plus court.
--- etape but="La somme" ---
$6 + 1{,}5 + 0{,}375 + \ldots = 6 \div (1 - 0{,}25)$.
--- etape but="Le résultat" ---
8. On sait donc où s'arrêter **sans connaître la limite** : elle est à 8 au plus. Un rapport plus petit que 1, et la suite est de Cauchy. C'est la clé du prochain chapitre.
:::

:::carte ref=K06 kp=MATH-305.C4:cauchy lire=def-cauchy titre="Tous à la même adresse"
Mille invités ont rendez-vous au même endroit. Que peut-on dire de la distance entre deux d'entre eux ?
:::

:::predire ref=K07 kp=MATH-305.C4:cauchy titre="Une fuite très lente"
Elle avance à pas de souris. Elle a l'éternité devant elle.
--- apres ---
**Une seule suite d'arguments, trois fois utile** : une suite qui converge est de Cauchy, une suite de Cauchy est bornée, et une suite de Cauchy qui a une extraite convergente converge.
:::

:::carte ref=K08 kp=MATH-305.C4:cauchy titre="Un éclaireur"
Une partie de la troupe a trouvé le refuge. Et les autres ?
:::

:::recap refs=P1,K05/1 kp=MATH-305.C4:cauchy titre="Tout le chemin qui reste"
:::

## Un espace sans trou {#S3}

:::carte ref=K09 kp=MATH-305.C4:complet lire=def-complet titre="Un morceau de droite"
On a découpé un morceau de droite, et l'on a jeté tout le reste. Il n'y a plus de « dehors ».
:::

:::estompe ref=K10 kp=MATH-305.C4:complet montrer=0 titre="Héron, deux étapes"
**L'idée** : si $x$ est trop petit, $2/x$ est trop grand. La moyenne tombe entre les deux.
--- etape but="La première moyenne" ---
De 1 et de 2.
--- etape but="On contrôle" ---
Multiplie-le par lui-même.
--- etape but="La deuxième" ---
Deux multiplications, une soustraction.
:::

:::piege ref=K11 kp=MATH-305.C4:complet confiance=oui titre="Fermé, donc complet"
Son raisonnement est très propre. Il manque seulement un mot dans la règle qu'il cite.
--- apres ---
**Une partie fermée d'un espace complet est complète.** Le mot oublié est « complet ». Sans lui, on déduit que les fractions n'ont pas de trou.
:::

:::exemple ref=K12/3 kp=MATH-305.C4:complet pourquoi_apres=1 titre="La racine de 20"
On est à $x = 5$, un peu trop haut.
--- etape but="Diviser" ---
$20 \div 5 = 4$, un peu trop bas.
--- etape but="La moyenne" ---
4,5. Le carré vaut 20,25. L'étape suivante donne $4{,}4722\ldots$, juste à trois décimales. Cette méthode est attribuée à Héron d'Alexandrie, et les machines utilisent encore une cousine à elle.
:::

:::carte ref=K13 kp=MATH-305.C4:complet titre="Héron en Python"
Une seule ligne, répétée quelques fois. Et des dizaines de décimales au bout.
:::

:::predire ref=K14 kp=MATH-305.C4:complet titre="Un morceau bien fermé"
On découpe encore. Mais cette fois, on garde le bord.
--- apres ---
**On prouve rarement la complétude à partir de rien.** On part d'un espace complet connu, et l'on montre que le nôtre en est un morceau fermé. Deux lignes au lieu d'une page.
:::

:::recap refs=P2,K12/1 kp=MATH-305.C4:complet titre="Le trou, puis la moyenne"
:::

## L'espace des fonctions continues {#S4}

:::predire ref=K15 kp=MATH-305.C4:fonctions titre="Une courbe, point par point"
Des courbes qui se serrent. Pose une règle verticale quelque part, et regarde où elles la croisent.
--- apres ---
**Un problème sur des fonctions devient une infinité de problèmes sur des nombres.** On les résout tous d'un coup, avec la complétude de la droite. Reste à recoller les morceaux.
:::

:::estompe ref=K16 kp=MATH-305.C4:fonctions montrer=0 titre="La rampe qui se redresse"
**L'idée** : dessine une marche d'escalier dont le bord est une pente.
--- etape but="La largeur" ---
Il faut monter de 1, avec une pente de 10.
--- etape but="L'aire" ---
Entre la pente et le bord vertical, il reste un triangle.
--- etape but="Le plus grand écart" ---
Compare les deux rampes au même endroit.
:::

:::exemple ref=K17/3 kp=MATH-305.C4:fonctions pourquoi_apres=1 titre="Deux droites couchées"
$x/4$ et $x/10$, sur $[0 ; 1]$.
--- etape but="Où ?" ---
L'écart grandit avec $x$ : on regarde en 1.
--- etape but="Combien ?" ---
$0{,}25 - 0{,}1 = 0{,}15$. Il ne dépasse jamais $1/4$, quel que soit le second rang : la suite est donc de Cauchy. Ici, on devine la limite, la fonction nulle. La plupart du temps, on ne la devine pas.
:::

:::manipuler ref=K18 kp=MATH-305.C4:fonctions modele=fonction famille=exponentielle u0=64 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=64 niveau=8 nom_x="étapes" nom_y="écart à la limite" sans=formule masquer=antecedent titre="L'écart fond"
Avance d'une étape à la fois. Regarde ce qu'il reste.
:::

:::carte ref=K19 kp=MATH-305.C4:fonctions lire=prop-c01 titre="Une preuve en trois temps"
D'abord trouver qui. Ensuite prouver que l'on y va. Enfin vérifier qu'il est de la famille.
:::

:::piege ref=K20 kp=MATH-305.C4:fonctions confiance=oui titre="Quelle que soit la distance ?"
La phrase est dans tous les livres, et il l'a recopiée sans la fin.
--- apres ---
**Toujours dire la distance avec l'espace.** « Complet » tout court ne veut rien dire. C'est comme donner une température sans dire en quelle unité.
:::

:::recap refs=P3,K17/1 kp=MATH-305.C4:fonctions titre="Écarts entre fonctions"
:::

## Boucher tous les trous {#S5}

:::predire ref=K21 kp=MATH-305.C4:completer titre="Fabriquer la droite"
Tu as toutes les fractions, un pot de colle, et tout ton temps.
--- apres ---
**Au lieu de chercher les absents un par un, on prend les suites qui les désignent.** Un nouveau point, c'est une suite de Cauchy qui n'avait nulle part où aller. L'idée est renversante, et elle marche dans tout espace métrique.
:::

:::estompe ref=K22 kp=MATH-305.C4:completer montrer=0 titre="Deux chemins, un endroit"
**L'idée** : on ne regarde pas les suites une par une, on regarde l'écart entre elles.
--- etape but="Au rang 3" ---
Une soustraction avec des zéros.
--- etape but="À la fin" ---
Que devient cet écart ?
--- etape but="Le bilan" ---
Un ou deux nouveaux points ?
:::

:::carte ref=K23 kp=MATH-305.C4:completer lire=def-complete titre="Une infinité de neuf"
La question la plus discutée des cours de récréation. Tu as maintenant de quoi la régler.
:::

:::exemple ref=K24/3 kp=MATH-305.C4:completer pourquoi_apres=1 titre="La distance entre deux chemins"
$x_n = 9 + 1/n$ et $y_n = 3 - 1/n$.
--- etape but="Au début" ---
Au rang 1 : $10 - 2 = 8$.
--- etape but="À la fin" ---
$9 - 3 = 6$. Voilà comment on mesure dans le complété : la distance entre deux nouveaux points est la limite des distances entre leurs suites. On démontre que cette limite existe toujours.
:::

:::piege ref=K25 kp=MATH-305.C4:completer confiance=oui titre="Fraction plus fraction"
Deux fractions donnent une fraction. Cent aussi. Un milliard aussi.
--- apres ---
**L'infini n'est pas un très grand nombre de fois.** C'est la troisième fois que ce module le rappelle, et ce ne sera pas la dernière.
:::

:::carte ref=K26 kp=MATH-305.C4:completer titre="Boucher les trous de l'aire"
La rampe tend vers un saut. Il faut donc accepter les sauts. Et quoi d'autre ?
:::

:::recap refs=P4,K24/1 kp=MATH-305.C4:completer titre="La distance à la fin"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-305.C4:cauchy titre="« Une suite de Cauchy ? »"
Une définition que beaucoup récitent de travers, au même endroit.
--- apres ---
**Le mot qui compte est « quelconques ».** Dis-le lentement. Puis donne $\sqrt n$, pour montrer pourquoi il est là.
:::

:::carte ref=K28 kp=MATH-305.C4:complet titre="« La même chose ? »"
Deux mots voisins. On te demande où passe la frontière.
:::

:::piege ref=K29 kp=MATH-305.C4:fonctions confiance=oui titre="« Pourquoi cette distance ? »"
Tu l'as utilisée tout le chapitre. As-tu une raison ?
--- apres ---
**Une distance se choisit pour ce qu'elle permet.** Ici, elle permet de construire sans perdre la continuité. Pour d'autres questions, l'aire sera meilleure, à condition d'avoir bouché ses trous.
:::

:::carte ref=K30 kp=MATH-305.C4:completer titre="« Un usage concret ? »"
Un ordinateur calcule, encore et encore. À quoi reconnaît-on qu'il va quelque part ?
:::

:::recap refs=K24/2 kp=MATH-305.C4:completer titre="Encore deux chemins"
:::
