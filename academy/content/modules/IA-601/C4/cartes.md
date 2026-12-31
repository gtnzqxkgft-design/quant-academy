## Un seul essai chacune {#S1}

:::mission ref=K01 kp=IA-601.C4:graine retour=S2 titre="A devant, de peu"
Passer à A demande un mois de travail à ton équipe. La réunion commence dans dix minutes.
--- apres ---
**Un gain se compare au bruit.** Avant de croire un écart, on demande de combien chaque méthode bouge quand on recommence. Un seul essai chacune ne permet pas de le savoir.
:::

:::predire ref=K02 kp=IA-601.C4:graine titre="Dix fois le même programme"
Personne n'a touché au code entre deux lancements.
--- apres ---
**Cela s'est vu.** En 2017, Henderson et ses collègues ont fait cette expérience en apprentissage par renforcement, où un programme apprend par essais et récompenses. Leurs deux groupes de cinq semblaient venir de deux méthodes différentes.
:::

## Le hasard d'une graine {#S2}

:::exemple ref=K03/3 kp=IA-601.C4:graine pourquoi_apres=1 titre="Mesurer le bruit"
Les écarts à la moyenne : −3,5 ; −0,5 ; 0 ; 0,5 ; 3,5.
--- etape but="Les carrés" ---
$12{,}25 + 0{,}25 + 0 + 0{,}25 + 12{,}25 = 25$.
--- etape but="Diviser, puis la racine" ---
$25 / 4 = 6{,}25$, et $\sqrt{6{,}25} = 2{,}5$ points. Un écart de 1 point entre deux essais n'a donc rien d'étonnant ici.
:::

:::carte ref=K05 kp=IA-601.C4:graine lire=def-ecart-type titre="Le bruit, en code"
La moyenne, les carrés, puis un diviseur à choisir.
:::

:::classer ref=K04 kp=IA-601.C4:graine titre="Qu'est-ce qui a bougé ?"
Trois changements, trois causes.
:::

:::carte ref=K06 kp=IA-601.C4:graine titre="Dix fois plus d'essais"
La machine a tourné toute la semaine.
:::

:::piege ref=K07 kp=IA-601.C4:graine confiance=oui titre="« Le hasard est éliminé »"
La ligne est bien visible en haut du programme.
--- apres ---
À quoi sert alors une graine fixée ? **À refaire le même essai**, pour chercher une erreur par exemple. Pour juger une méthode, il en faut plusieurs, choisies avant de voir les résultats.
:::

:::recap refs=P1,K03/1 kp=IA-601.C4:graine titre="Le bruit"
:::

## Un intervalle sur cinq essais {#S3}

:::carte ref=K08 kp=IA-601.C4:intervalle titre="Un ± tout seul"
La légende du tableau est vide.
:::

:::exemple ref=K09/3 kp=IA-601.C4:intervalle pourquoi_apres=1 titre="La demi-largeur"
Cinq essais, un écart-type de 0,8.
--- etape but="Du bruit d'un essai à celui de la moyenne" ---
$0{,}8 / \sqrt{5} \approx 0{,}358$.
--- etape but="La valeur de la table" ---
$2{,}776 \times 0{,}358 \approx 0{,}99$. La moyenne se lit donc à ± 1 point environ. Raccourci pour cinq essais : 1,24 fois l'écart-type.
:::

:::estompe ref=K10 kp=IA-601.C4:intervalle montrer=0 titre="D'où vient la racine de 5 ?"
**L'idée** : suivre la variance, de la somme à la moyenne.
--- etape but="La somme" ---
Les essais sont indépendants. Que font leurs variances ?
--- etape but="La moyenne" ---
Une variance se compte en carrés.
--- etape but="Retour aux points" ---
Quelle opération défait un carré ?
--- etape but="Le cas général" ---
Refais les trois étapes avec des lettres.
:::

:::carte ref=K11 kp=IA-601.C4:intervalle lire=prop-intervalle titre="L'intervalle, en code"
Tout est prêt, sauf la marge.
:::

:::carte ref=K13 kp=IA-601.C4:intervalle titre="Le prix de cinq essais"
Deux valeurs dans la même table, au même niveau de 95 %.
:::

:::piege ref=K12 kp=IA-601.C4:intervalle confiance=oui titre="« À 95 % »"
Tout le monde l'écrit. Peu de gens l'expliquent pareil.
--- apres ---
Et pour prévoir **un** nouvel essai ? L'intervalle serait plus large : un essai bouge autour de la moyenne, et la moyenne elle-même est mal connue.
:::

:::estompe ref=K14 kp=IA-601.C4:intervalle montrer=0 titre="Quand la règle échoue"
**L'idée** : appliquer la règle, puis regarder si le résultat a un sens.
--- etape but="Le centre" ---
Les cinq essais comptent.
--- etape but="Le haut" ---
D'abord l'écart-type de la moyenne, puis la valeur de la table.
--- etape but="Le bon sens" ---
Une réussite se mesure de 0 à 100 %.
:::

:::recap refs=P2,K09/1 kp=IA-601.C4:intervalle titre="L'intervalle"
:::

## L'écart entre deux méthodes {#S4}

:::exemple ref=K15/3 kp=IA-601.C4:ecart pourquoi_apres=1 titre="Le bruit d'une différence"
A : 0,9. B : 1,2.
--- etape but="Les carrés s'ajoutent" ---
$0{,}81 + 1{,}44 = 2{,}25$.
--- etape but="La racine" ---
$\sqrt{2{,}25} = 1{,}5$. C'est plus que le bruit de chacune, et moins que leur somme : les deux hasards se compensent parfois.
:::

:::piege ref=K16 kp=IA-601.C4:ecart confiance=oui titre="« Ils se chevauchent »"
Sur le graphique, les deux barres se touchent.
--- apres ---
Et si les barres ne se touchaient pas du tout ? **L'écart serait visible.** C'est l'autre sens qui trompe : un chevauchement ne prouve rien. On calcule l'intervalle de l'écart.
:::

:::estompe ref=K17 kp=IA-601.C4:ecart montrer=0 titre="Graine par graine"
**L'idée** : cinq écarts, traités comme cinq essais.
--- etape but="Le gain moyen" ---
Soustrais sur chaque graine, puis fais la moyenne.
--- etape but="Son bruit" ---
Les carrés, le diviseur 4, puis le passage à la moyenne.
--- etape but="Le bas" ---
Que reste-t-il du gain dans le cas prudent ?
--- etape but="La comparaison" ---
Regarde la graine 1 et la graine 4, pour A et pour B.
:::

:::carte ref=K18 kp=IA-601.C4:ecart titre="Le gain prudent, en code"
Deux listes entrent, un seul nombre sort.
:::

:::predire ref=K19 kp=IA-601.C4:ecart titre="Un point, plus ou moins trois"
Il faut une phrase pour la conclusion de l'article.
--- apres ---
**Zéro dans l'intervalle ne prouve pas l'égalité.** Pour dire « elles se valent », il faut un intervalle étroit autour de zéro : assez étroit pour exclure tout gain qui compterait.
:::

:::manipuler ref=K20 kp=IA-601.C4:ecart modele=fonction famille=exponentielle u0=100 taux=-0.5 x=0 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=100 niveau=6.25 nom_x="graines" nom_y="chance en %" sans=formule masquer=antecedent titre="Gagner à chaque fois"
Ajoute des graines. Où la courbe rejoint-elle le niveau ?
--- apres ---
**Compter les victoires est un premier contrôle.** Il ne demande aucune forme en cloche. Mais il ignore la taille des écarts, et il lui faut plus de graines pour convaincre.
:::

:::classer ref=K21 kp=IA-601.C4:ecart titre="Où est zéro ?"
Trois lignes d'un même tableau.
:::

:::recap refs=P3,K15/1 kp=IA-601.C4:ecart titre="L'écart"
:::

## Choisir après coup {#S5}

:::exemple ref=K22/3 kp=IA-601.C4:choisir pourquoi_apres=1 titre="Cinq variantes, un faux gain"
Aucune des cinq n'apporte rien.
--- etape but="Aucune ne semble gagner" ---
$0{,}95^5 \approx 0{,}774$.
--- etape but="Au moins une" ---
$1 - 0{,}774 = 0{,}226$. Presque une fois sur quatre, tu aurais un gain à publier. D'où la question à poser : combien de variantes ont été essayées ?
:::

:::piege ref=K23 kp=IA-601.C4:choisir confiance=oui titre="La meilleure des cinq"
La note est en bas du tableau, en petits caractères.
--- apres ---
Peut-on comparer meilleur contre meilleur ? **C'est plus équitable, à nombre d'essais égal.** Mais le lecteur, lui, aura une graine ordinaire : la moyenne et sa dispersion lui parlent mieux.
:::

:::carte ref=K24 kp=IA-601.C4:choisir lire=prop-meilleur titre="Plus de tickets"
Une seule ligne ira dans le tableau : la plus haute.
:::

:::carte ref=K25 kp=IA-601.C4:choisir titre="Combien de graines ?"
Le calcul se fait avant de réserver les machines. C'est un minimum : un gain réel égal à cette demi-largeur serait encore manqué environ une fois sur deux.
:::

:::carte ref=K26 kp=IA-601.C4:choisir titre="Le protocole"
Rien n'est encore lancé.
:::

:::recap refs=P4,K22/1 kp=IA-601.C4:choisir titre="Le choix après coup"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-601.C4:graine titre="« Une seule graine ? »"
Elle a posé le doigt sur ton tableau.
--- apres ---
Si le calcul coûte trop cher pour recommencer, dis-le aussi : **« C'est un seul essai, je le présente comme une piste. »** Une limite écrite vaut mieux qu'un écart mal lu.
:::

:::carte ref=K28 kp=IA-601.C4:intervalle titre="« Pourquoi 2,776 ? »"
Il connaît 1,96 par cœur.
:::

:::carte ref=K29 kp=IA-601.C4:ecart titre="« Il est réel ? »"
Tu n'as pas de calculatrice. Le raccourci pour cinq essais suffit.
:::

:::carte ref=K30 kp=IA-601.C4:choisir titre="« Trois gains nets »"
On te demande ton avis en une minute.
:::

:::recap refs=K09/2,K15/2 kp=IA-601.C4:intervalle titre="Avant de partir"
:::
