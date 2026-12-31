## Vibrer sur ses propres notes {#S1}

:::mission ref=K01 kp=MATH-402.C6:propre retour=S2 titre="Le secret de la balançoire"
Un enfant te demande d'aller plus haut. Tes bras sont fatigués : pas question de pousser plus fort. Il reste le rythme.
--- apres ---
**Chaque système a ses propres notes.** Une corde, un pont, un atome, une courbe de taux. Ce chapitre apprend à les trouver, puis démontre le théorème qui les réunit toutes. C'est le point d'arrivée du module, et l'un des plus beaux résultats des mathématiques.
:::

:::predire ref=K02 kp=MATH-402.C6:compact titre="Une oreille un peu sourde"
Une oreille qui entend mal les aigus. On lui joue des notes de plus en plus hautes, toutes aussi fortes.
--- apres ---
**Une infinité d'entrées, presque rien à la sortie.** Un tel opérateur est infini sur le papier, et presque fini dans les faits. C'est ce « presque » que l'on va rendre précis.
:::

## Des fonctions qui gardent leur forme {#S2}

:::estompe ref=K03 kp=MATH-402.C6:propre montrer=0 titre="Les notes d'une corde"
**L'idée** : dériver deux fois, puis vérifier les deux bouts.
--- etape but="La valeur propre" ---
Chaque dérivée fait sortir un 3.
--- etape but="La note d'après" ---
Une bosse de plus sur la corde.
--- etape but="Une note interdite" ---
Regarde ce qui se passe en $\pi$.
:::

:::piege ref=K04 kp=MATH-402.C6:propre confiance=oui titre="Une règle des matrices, encore"
Il n'a jamais vu une matrice sans vecteur propre. Il en conclut qu'un opérateur en a un, lui aussi.
--- apres ---
**Il faut une raison pour rester sur place.** En dimension finie, l'algèbre en donne une. En dimension infinie, il faut une hypothèse de plus. Celle du chapitre sera « compact et autoadjoint ».
:::

:::exemple ref=K05/3 kp=MATH-402.C6:propre pourquoi_apres=1 titre="La sixième d'un la grave"
Fondamentale : 55 hertz. On cherche la sixième fréquence.
--- etape but="Le rang" ---
Six bosses sur la corde.
--- etape but="La fréquence" ---
$6 \times 55 = 330$ hertz. C'est un mi, trois fois plus haut qu'un la à 110. Les rapports simples entre ces fréquences expliquent une partie de l'harmonie musicale.
:::

:::carte ref=K06 kp=MATH-402.C6:propre lire=def-propre titre="La forme que la dérivée respecte"
Trois candidates. Une seule ressort identique, à un facteur près.
:::

:::predire ref=K07 kp=MATH-402.C6:propre titre="Deux notes, un angle"
On ne te donne aucune coordonnée. Seulement deux valeurs propres différentes, et le mot « autoadjoint ».
--- apres ---
**Des notes différentes sont perpendiculaires.** C'est la raison cachée des miracles du chapitre 3 : les sinus étaient perpendiculaires parce qu'ils sont les fonctions propres d'un opérateur autoadjoint.
:::

:::carte ref=K08 kp=MATH-402.C6:propre titre="Pincer au milieu"
La corde forme un triangle, sommet au centre. Tu lâches. Certaines notes ne sortiront pas.
:::

:::recap refs=P1,K05/1 kp=MATH-402.C6:propre titre="Rang et fréquence"
:::

## Des notes de plus en plus faibles {#S3}

:::carte ref=K09 kp=MATH-402.C6:compact lire=def-compact titre="Presque fini"
Le mot « compact » vient de la géométrie, et il n'aide pas beaucoup. Que veut-il dire ici ?
:::

:::estompe ref=K10 kp=MATH-402.C6:compact montrer=0 titre="Résumer sans mentir"
**L'idée** : l'erreur d'un résumé est la plus grande valeur que l'on a jetée.
--- etape but="Trois directions" ---
Lis la liste, et compte.
--- etape but="Une erreur choisie d'avance" ---
Continue la liste jusqu'à passer sous 0,1.
--- etape but="Et au bout du compte ?" ---
La liste est divisée par 2 à chaque pas.
:::

:::piege ref=K11 kp=MATH-402.C6:compact confiance=oui titre="Ne rien faire, est-ce simple ?"
Elle rend chaque fonction telle quelle. On ne peut pas faire plus simple.
--- apres ---
**Compact veut dire résumable.** L'identité garde tout, donc on ne peut rien jeter. C'est l'opérateur le plus facile à décrire, et le plus impossible à résumer.
:::

:::exemple ref=K12/3 kp=MATH-402.C6:compact pourquoi_apres=1 titre="Neuf directions sur une infinité"
Valeurs propres $\frac{1}{n^2}$. On garde les 9 premières.
--- etape but="La première jetée" ---
Celle de rang 10.
--- etape but="L'erreur" ---
$\frac{1}{100} = 0{,}01$. Pour n'importe quelle fonction de longueur 1, le résumé se trompe d'au plus un centième. Neuf nombres, et une garantie valable partout.
:::

:::carte ref=K13 kp=MATH-402.C6:compact titre="Compter ce que l'on garde"
Le programme parcourt les valeurs propres, et compte celles qui dépassent le seuil. Il manque la condition.
:::

:::predire ref=K14 kp=MATH-402.C6:compact titre="Une photo en cinquante couches"
Une image est un tableau. On la découpe en couches, de la plus forte à la plus faible, et l'on jette la fin.
--- apres ---
**Une couche a deux côtés.** Pour un tableau quelconque, on utilise les directions propres de $A^*A$ et de $AA^*$. C'est la décomposition en valeurs singulières. Elle existe pour toutes les matrices, même celles qui ne sont pas symétriques.
:::

:::recap refs=P2,K12/1 kp=MATH-402.C6:compact titre="La première que l'on jette"
:::

## Un tableau réduit à sa diagonale {#S4}

:::predire ref=K15 kp=MATH-402.C6:spectral titre="Le bon point de vue"
Le tableau d'un opérateur dépend de la base choisie. On choisit la meilleure.
--- apres ---
**Changer de base, c'est changer de question.** Dans la base propre, les directions ne se parlent plus. Chacune suit sa route, multipliée par son nombre.
:::

:::estompe ref=K16 kp=MATH-402.C6:spectral montrer=0 titre="Cinq fois de suite"
**L'idée** : trouver ce que le tableau ne tourne pas, puis répéter sans effort.
--- etape but="La première direction" ---
Applique, et compare.
--- etape but="La seconde" ---
Même chose, avec un signe moins.
--- etape but="Cinq passages" ---
Un nombre, multiplié cinq fois par lui-même.
:::

:::exemple ref=K17/3 kp=MATH-402.C6:spectral pourquoi_apres=1 titre="Un polynôme d'opérateur"
$A e = 6e$. On cherche $(A^2 + A) e$.
--- etape but="Le carré" ---
$A^2 e = A(6e) = 36e$.
--- etape but="La somme" ---
$36 + 6 = 42$. On peut faire de même avec $\sqrt{A}$, $e^{A}$ ou $\frac{1}{A}$ : on applique la fonction à chaque valeur propre. Un opérateur se manipule alors comme un nombre.
:::

:::manipuler ref=K18 kp=MATH-402.C6:spectral modele=fonction famille=exponentielle u0=80 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=90 niveau=5 nom_x="minutes" nom_y="amplitude" sans=formule masquer=antecedent titre="Une onde de chaleur s'éteint"
Une barre chaude, une seule onde. Elle garde sa forme, et perd de la hauteur. Avance minute par minute.
:::

:::carte ref=K19 kp=MATH-402.C6:spectral lire=prop-spectral titre="La chasse aux vecteurs propres"
Cinq étapes. La troisième est celle où le mot « autoadjoint » sert à quelque chose.
:::

:::piege ref=K20 kp=MATH-402.C6:spectral confiance=oui titre="Aucun zéro, donc inversible ?"
Il a vérifié toute la liste. Aucune valeur propre n'est nulle. Il se frotte les mains.
--- apres ---
**Tendre vers zéro suffit pour tout casser.** Aucune n'est nulle, mais elles s'en approchent sans fin. L'inverse les renverse, et s'envole. C'est la définition même d'un problème mal posé.
:::

:::recap refs=P3,K17/1 kp=MATH-402.C6:spectral titre="La fonction d'un opérateur"
:::

## Le hasard en quelques notes {#S5}

:::predire ref=K21 kp=MATH-402.C6:covariance titre="Trente écrans, combien d'histoires ?"
Sur le mur d'une salle de marché, trente taux clignotent. Tu dois résumer la journée à ton chef, en une phrase.
--- apres ---
**Le hasard a des formes.** Des quantités liées entre elles bougent selon quelques directions communes. Les trouver, c'est chercher les vecteurs propres d'un tableau de covariance.
:::

:::estompe ref=K22 kp=MATH-402.C6:covariance montrer=0 titre="Deux taux, une seule histoire"
**L'idée** : la même matrice symétrique que tout à l'heure, lue comme du hasard.
--- etape but="La variance commune" ---
Applique le tableau à $(1 ; 1)$.
--- etape but="Sa part" ---
Le total, c'est la somme des deux variances de départ : 10.
--- etape but="Son sens" ---
Traduis le vecteur en une phrase.
:::

:::carte ref=K23 kp=MATH-402.C6:covariance lire=def-covariance titre="Le noyau du hasard"
Des courbes différentes chaque jour. Un seul noyau les décrit. Que contient-il ?
:::

:::exemple ref=K24/3 kp=MATH-402.C6:covariance pourquoi_apres=1 titre="Douze, cinq et trois"
Valeurs propres : 12, 5 et 3.
--- etape but="Le total" ---
$12 + 5 + 3 = 20$. C'est aussi la somme des variances de départ.
--- etape but="La part" ---
$\frac{17}{20}$, soit 85 %. Deux nombres par jour suffisent pour retrouver 85 % des mouvements. À toi de juger si les 15 % qui manquent comptent pour ta question.
:::

:::piege ref=K25 kp=MATH-402.C6:covariance confiance=oui titre="Les dix pour cent restants"
Il a construit un portefeuille insensible au mouvement général. Puis il regarde le mouvement général pour estimer son risque.
--- apres ---
**Ce qui pèse peu pour tous peut tout peser pour toi.** Une composante n'est pas grande ou petite dans l'absolu. Elle l'est par rapport à ce que tu détiens. C'est une erreur coûteuse, et fréquente.
:::

:::carte ref=K26 kp=MATH-402.C6:covariance titre="L'arche cachée du brownien"
Le mouvement brownien n'a de pente nulle part. Et pourtant, une seule courbe lisse en raconte la plus grande part.
:::

:::recap refs=P4,K24/1 kp=MATH-402.C6:covariance titre="Une part du total"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-402.C6:propre titre="« Avec vos mots »"
Une définition en une phrase, puis un exemple que l'on peut entendre.
--- apres ---
**« Il ne la déforme pas. »** Le mot juste est là. Ajoute la formule, puis la corde. Un jury retient l'image, et note la formule.
:::

:::carte ref=K28 kp=MATH-402.C6:compact titre="« Des matrices, vraiment ? »"
On te tend un piège : la ressemblance n'est pas une égalité. Trouve le mot exact.
:::

:::piege ref=K29 kp=MATH-402.C6:spectral confiance=oui titre="« L'énoncé, avec les hypothèses »"
Deux hypothèses, trois conclusions. N'en oublie aucune.
--- apres ---
**Compact, autoadjoint.** Puis : base orthonormée, valeurs propres réelles, qui tendent vers zéro. Si l'on te demande d'aller plus loin, cite les opérateurs autoadjoints non compacts : la somme y devient une intégrale.
:::

:::carte ref=K30 kp=MATH-402.C6:covariance titre="« Quel rapport avec mes données ? »"
Un recruteur connaît la méthode, pas le théorème. Fais le pont en une phrase.
:::

:::recap refs=K24/2 kp=MATH-402.C6:covariance titre="Encore une part de variance"
:::
