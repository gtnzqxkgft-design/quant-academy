## Le contenu d'une poche {#S1}

:::mission ref=K01 kp=MATH-401.C3:etagee retour=S2 titre="Payer sa dette"
Le vendeur attend. Ta poche déborde de pièces et de billets froissés, sans aucun ordre.
--- apres ---
**Trier par valeur, compter chaque tas, additionner.** Lebesgue décrivait ainsi son intégrale à un ami. Ce geste suffit pour les fonctions, les probabilités et les sommes infinies. Trois idées de calcul, au lieu de trois cours séparés.
:::

:::predire ref=K02 kp=MATH-401.C3:monter titre="Des marches sous une courbe"
Tu sais calculer avec des marches. La courbe devant toi n'en a pas une seule.
--- apres ---
**On définit l'inconnu par le connu, en s'approchant d'un seul côté.** Par en dessous, on est sûr de ne jamais dépasser. Il suffit que la fonction soit positive. Pour les autres, on fera deux comptes.
:::

## Trier avant de compter {#S2}

:::estompe ref=K03 kp=MATH-401.C3:etagee montrer=0 titre="Sept objets dans une main"
**L'idée** : l'ordre de sortie n'a aucune importance.
--- etape but="Un tas" ---
Compte les pièces de 2 €.
--- etape but="Sa valeur" ---
Effectif, multiplié par valeur.
--- etape but="Tout" ---
Trois tas, trois produits.
:::

:::piege ref=K04 kp=MATH-401.C3:etagee confiance=oui titre="Deux couches de peinture"
Une couche de 2, une couche de 3. Elles se recouvrent un peu. Il ne l'a pas vu.
--- apres ---
**Un même escalier peut s'écrire de plusieurs façons, et l'intégrale n'en dépend pas.** Avec ou sans recouvrement, on trouve 10. C'est ce qui permet d'additionner deux intégrales sans réfléchir à leurs marches.
:::

:::exemple ref=K05/3 kp=MATH-401.C3:etagee pourquoi_apres=1 titre="Douze sur presque rien"
12 sur une partie de longueur 0,2, et 1 sur le reste d'un segment de longueur 2.
--- etape but="Le reste" ---
$2 - 0{,}2 = 1{,}8$.
--- etape but="Le total" ---
$12 \times 0{,}2 + 1 \times 1{,}8 = 4{,}2$. La grande valeur, prise sur un dixième du segment, rapporte plus que tout le reste. Beaucoup de choses ressemblent à cela : les gros sinistres d'un assureur, les quelques grands clients d'une entreprise.
:::

:::carte ref=K06 kp=MATH-401.C3:etagee lire=def-etagee titre="Des marches, ou de la poussière"
Le mot fait penser à un escalier. La définition, elle, ne parle pas de dessin.
:::

:::predire ref=K07 kp=MATH-401.C3:etagee titre="La revanche"
La fonction qui a mis Riemann en échec revient. Cette fois, tu as d'autres outils.
--- apres ---
**Un problème impossible devient une multiplication par zéro.** C'est souvent le signe d'une bonne définition : ce qui était un cas étrange devient un cas banal.
:::

:::carte ref=K08 kp=MATH-401.C3:etagee titre="Un seul point s'envole"
Partout la même courbe, sauf en un endroit. Là, la valeur sort de l'écran.
:::

:::recap refs=P1,K05/1 kp=MATH-401.C3:etagee titre="Une valeur, et le reste"
:::

## Monter par en dessous {#S3}

:::carte ref=K09 kp=MATH-401.C3:monter lire=def-positive titre="Le plafond"
Un escalier, puis un meilleur, puis un meilleur encore. Où s'arrête la liste de leurs aires ?
:::

:::estompe ref=K10 kp=MATH-401.C3:monter montrer=0 titre="Quatre marches sous une droite"
**L'idée** : on arrondit les valeurs, pas les positions.
--- etape but="Une marche" ---
Entre quelles valeurs de $x$ la fonction passe-t-elle de 1 à 1,5 ?
--- etape but="L'escalier" ---
Quatre marches de même longueur.
--- etape but="La vraie valeur" ---
C'est un triangle.
:::

:::piege ref=K11 kp=MATH-401.C3:monter confiance=oui titre="Une tour sur une aiguille"
Il montre la courbe qui grimpe le long de l'axe. Elle sort du tableau. Pour lui, l'affaire est réglée.
--- apres ---
**Haut ne veut pas dire lourd.** Il faut regarder la hauteur et la place occupée. Riemann devait ajouter une limite à la main pour ce cas. Ici, la définition s'en occupe toute seule.
:::

:::exemple ref=K12/3 kp=MATH-401.C3:monter pourquoi_apres=1 titre="Trois étages empilés"
Au moins 1 sur 0,75, au moins 2 sur 0,5, et 3 sur 0,25.
--- etape but="Trois couches de hauteur 1" ---
0,75, puis 0,5, puis 0,25.
--- etape but="Le total" ---
$0{,}75 + 0{,}5 + 0{,}25 = 1{,}5$. Vérifie en triant : 1 sur 0,25, 2 sur 0,25, 3 sur 0,25, soit encore 1,5. Trier donne des tas. Empiler donne des étages. Le total ne change pas.
:::

:::carte ref=K13 kp=MATH-401.C3:monter titre="Compter par étages"
La machine ne regarde pas les nombres un par un. Elle monte, étage par étage, et compte les présents.
:::

:::predire ref=K14 kp=MATH-401.C3:monter titre="Une montée sans plafond"
3,3. Puis 5,6. Puis 7,9. La progression semble raisonnable. Regarde les écarts.
--- apres ---
**L'infini est une réponse, pas un échec.** Une fonction positive a toujours une intégrale, finie ou non. On dit qu'elle est **intégrable** quand cette intégrale est finie.
:::

:::recap refs=P2,K12/1 kp=MATH-401.C3:monter titre="Des étages de hauteur un"
:::

## Les gains et les pertes {#S4}

:::predire ref=K15 kp=MATH-401.C3:signe titre="Une soirée de jeu"
Une bonne heure, puis deux mauvaises. Tu veux savoir où tu en es.
--- apres ---
**Deux fonctions positives valent mieux qu'une fonction qui change de signe.** On sépare ce qui monte de ce qui descend. Chaque partie est positive, donc on sait déjà l'intégrer.
:::

:::estompe ref=K16 kp=MATH-401.C3:signe montrer=0 titre="Un bilan à zéro"
**L'idée** : un compte pour les gains, un compte pour les pertes.
--- etape but="Ce qui entre" ---
Une valeur haute, sur peu de place.
--- etape but="Le bilan" ---
Retire ce qui sort.
--- etape but="Le mouvement total" ---
Cette fois, oublie les signes.
:::

:::exemple ref=K17/3 kp=MATH-401.C3:signe pourquoi_apres=1 titre="Dix d'un côté, moins quatre de l'autre"
10 sur une longueur de 0,3, et −4 sur une longueur de 0,5.
--- etape but="Les gains" ---
$10 \times 0{,}3 = 3$.
--- etape but="Les pertes" ---
$4 \times 0{,}5 = 2$. Bilan : $3 - 2 = 1$. Les deux comptes sont finis : la fonction est intégrable. Si l'un des deux était infini, le bilan le serait aussi. Si les deux l'étaient, il n'y aurait pas de bilan.
:::

:::manipuler ref=K18 kp=MATH-401.C3:signe modele=fonction famille=affine m=0.25 p=-0.75 x=0 x_min=0 x_max=8 x_pas=0.5 y_min=-1 y_max=1.5 niveau=0 nom_x="gain g" nom_y="espérance" sans=formule masquer=antecedent titre="Rendre un jeu équitable"
Augmente le gain. La probabilité de perdre, elle, ne bouge pas.
:::

:::carte ref=K19 kp=MATH-401.C3:signe lire=def-integrable titre="Quatre marches et une porte"
Tout le chapitre tient en cinq lignes. Elles sont mélangées.
:::

:::piege ref=K20 kp=MATH-401.C3:signe confiance=oui titre="0,69, vraiment ?"
Il a additionné mille termes. L'écran affiche un nombre stable. Il connaît même ce nombre : le logarithme de 2.
--- apres ---
**Un total qui dépend de l'ordre n'est pas un total.** Range deux gains, puis une perte, puis deux gains : tu obtiens environ 1,04. Une intégrale trie par valeur, elle ne connaît pas l'ordre. Elle refuse donc ce cas.
:::

:::recap refs=P3,K17/1 kp=MATH-401.C3:signe titre="Gains moins pertes"
:::

## Une intégrale pour tout {#S5}

:::predire ref=K21 kp=MATH-401.C3:partout titre="Un dé sans courbe"
Six faces, six chances égales. Aucun axe, aucune tranche, aucun dessin.
--- apres ---
**L'intégrale n'a plus besoin de la droite.** Il lui faut un ensemble, une tribu et une mesure. Un tirage au sort convient. Toute la théorie des probabilités tient dans cette phrase.
:::

:::estompe ref=K22 kp=MATH-401.C3:partout montrer=0 titre="Une moyenne, et rien d'autre"
**L'idée** : trop de grandes valeurs feraient monter la moyenne.
--- etape but="Une seconde" ---
Combien de visiteurs à une seconde suffisent à faire 200 ms de moyenne ?
--- etape but="Deux secondes" ---
Il en faut deux fois moins.
--- etape but="À l'envers" ---
Pars de la part, trouve le seuil.
:::

:::carte ref=K23 kp=MATH-401.C3:partout titre="Compter, c'est mesurer"
Change de règle graduée. Celle-ci ne mesure pas des longueurs : elle compte.
:::

:::exemple ref=K24/3 kp=MATH-401.C3:partout pourquoi_apres=1 titre="Trente de moyenne"
Une quantité positive vaut 30 en moyenne. Atteint-elle souvent 50 ?
--- etape but="La borne" ---
$30 \div 50 = 0{,}6$.
--- etape but="Ce qu'elle dit" ---
Au plus six fois sur dix. C'est peu précis, et c'est normal : on ne connaît que la moyenne. La borne est atteinte si la quantité vaut 50 six fois sur dix, et 0 le reste du temps. On ne peut donc pas faire mieux sans autre information.
:::

:::piege ref=K25 kp=MATH-401.C3:partout confiance=oui titre="Rien, donc rien nulle part"
Le raisonnement semble solide. Des valeurs positives ne peuvent pas s'annuler entre elles.
--- apres ---
**L'intégrale ne voit pas les ensembles de mesure nulle.** On en tirera une règle au chapitre 5 : deux fonctions égales presque partout seront considérées comme la même.
:::

:::carte ref=K26 kp=MATH-401.C3:partout titre="Une file, et un coup de chance"
Parfois, personne devant toi. Sinon, il faut attendre, et tu ne sais pas combien.
:::

:::recap refs=P4,K24/1 kp=MATH-401.C3:partout titre="La moyenne contre le seuil"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-401.C3:etagee titre="« Avec vos mots »"
Pas de formule. On veut voir si tu as compris l'idée.
--- apres ---
**Une image, puis la traduction.** Les tas sont les ensembles où la fonction prend une valeur. Compter un tas, c'est le mesurer. Avec cela, tu peux retrouver toute la définition.
:::

:::carte ref=K28 kp=MATH-401.C3:monter titre="« Existe-t-elle toujours ? »"
Le mot « toujours » cache un piège. Réponds en deux temps.
:::

:::piege ref=K29 kp=MATH-401.C3:signe confiance=oui titre="« À quoi sert la valeur absolue ? »"
Une condition apprise par cœur, que personne n'explique. On te demande de l'expliquer.
--- apres ---
**Dis ce qui casserait sans elle.** Un exemple suffit : un, moins un demi, plus un tiers, et ainsi de suite. Deux ordres, deux totaux.
:::

:::carte ref=K30 kp=MATH-401.C3:partout titre="« Démontrez-la »"
Une inégalité célèbre. Sa preuve tient en trois phrases, et tu connais déjà l'outil.
:::

:::recap refs=K24/2 kp=MATH-401.C3:partout titre="Encore un seuil"
:::
