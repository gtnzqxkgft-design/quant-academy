## Le titre dit 0,8 {#S1}

:::mission ref=K01 kp=PROB-204.C6:colonnes retour=S7 figure=tableau titre="Rester, ou partir pour $3\,200$ € ?"
Claire a deux feuilles devant elle : l'offre d'une banque concurrente, et l'article d'un site qui lui conseille la fidélité. Le site cite une vraie étude, avec un vrai tableau. Elle te demande de le lire pour elle.
--- apres ---
Le site a choisi la colonne la plus spectaculaire. Aucun de ses chiffres n'est inventé, et son titre est pourtant faux pour Claire. Tout le chapitre tient dans ce tableau : on le démonte case par case.
:::

:::predire ref=K02 kp=PROB-204.C6:anatomie confiance=oui titre="Une case contre deux entreprises"
Commence par une seule case, avant toute théorie. Deux PME, même profil, une seule différence.
--- apres ---
« À égalité de tout le reste » : ces mots ne sont pas dans la case. Ils sont dans la **colonne**.
:::

:::classer ref=K03 kp=PROB-204.C6:anatomie figure=cases titre="Cinq cases, cinq étiquettes"
Le même tableau, avec cinq cases repérées. Même la case vide dit quelque chose.
--- apres ---
Une colonne est une régression à elle seule. Une ligne suit une variable d'une régression à l'autre.
:::

:::carte ref=K04/1 kp=PROB-204.C6:anatomie lire=def-case titre="La parenthèse change d'un article à l'autre"
En haut, le **coefficient**. Dessous, le plus souvent, l'**erreur type** ; parfois le rapport $t$. Seule la note du tableau le dit. Réflexe : la lire avant le premier chiffre.
:::

:::pont ref=K05 kp=PROB-204.C6:etoiles domaine=physique titre="La même écriture, à deux millions d'années-lumière"
Les astronomes écrivent leur doute autrement, mais c'est le même doute.
--- apres ---
Un physicien annonce $\pm$ une erreur type, un sondeur annonce souvent $\pm$ deux. Avant de comparer deux marges, demande laquelle c'est.
:::

:::recap refs=K04 titre="Sans regarder"
:::

## Les parenthèses et les étoiles {#S2}

:::predire ref=K06 kp=PROB-204.C6:etoiles confiance=oui titre="Trois étoiles contre deux"
Deux lignes d'un tableau. L'une brille plus que l'autre.
--- apres ---
Les étoiles ne mesurent pas la taille d'un effet. Elles disent seulement qu'il n'est sans doute pas nul.
:::

:::exemple ref=K07 kp=PROB-204.C6:etoiles pourquoi_apres=2 titre="Derrière les deux étoiles"
La ligne de la relation : $-0{,}030$ ($0{,}012$). On retrouve ce que l'auteur a caché derrière ses étoiles.
--- etape but="Compter en erreurs types" ---
$t = \dfrac{-0{,}030}{0{,}012} = -2{,}5$ : au-delà de $1{,}96$, donc deux étoiles.
--- etape but="Refaire l'intervalle" ---
$-0{,}030 \pm 2 \times 0{,}012$ : de $-0{,}054$ à $-0{,}006$.
--- etape but="Lire ce qu'on ignore" ---
L'avantage existe sans doute. Il peut être neuf fois plus grand d'un bout à l'autre de l'intervalle.
:::

:::estompe ref=K08 kp=PROB-204.C6:etoiles montrer=1 parties=b,c titre="Un dossier noté « risqué »"
La plus grosse ligne du tableau. Combien vaut-elle vraiment, au moins et au plus ?
--- etape but="Compter en erreurs types" ---
$t = \dfrac{0{,}90}{0{,}11} \approx 8{,}2$ : très loin de zéro.
--- etape but="Descendre de deux erreurs types" ---
$0{,}90 - 2 \times 0{,}11 = 0{,}68$ point.
--- etape but="Monter d'autant" ---
$0{,}90 + 0{,}22 = 1{,}12$ point. Au pire comme au mieux, l'écart est lourd.
:::

:::carte ref=K09/1 kp=PROB-204.C6:etoiles lire=def-etoiles titre="À toi : la case et ses étoiles"
Une case, une parenthèse. Refais le travail de l'auteur : les deux bornes, puis les étoiles.
:::

:::piege ref=K10 kp=PROB-204.C6:etoiles confiance=oui titre="Pas d'étoile"
--- apres ---
« Non significatif » veut dire « je ne sais pas ». Pour dire « il n'y a presque rien », il faudrait un intervalle **court** autour de zéro.
:::

:::manipuler modele=loi famille=binomiale ref=K11 kp=PROB-204.C6:etoiles n=1 n_min=1 n_max=40 n_pas=1 p=0.05 seuil=1 cote=droite sans=esperance,ecart_type nom_x="étoiles par hasard" titre="Fabriquer une découverte"
Un auteur essaie des variables qui ne servent à rien, une par une. Ajoute des essais et surveille la probabilité d'avoir au moins une étoile.
--- apres ---
Treize essais : $48{,}7$ %. Quatorze : $51{,}2$ %. Devant une étoile, demande combien d'essais n'ont pas été montrés.
:::

:::pont ref=K12/1 kp=PROB-204.C6:etoiles domaine=finance titre="Mille signaux, un gagnant"
Un fonds teste des signaux par paquets. Si chacun a le droit de se tromper $5$ fois sur $100$, le paquet se trompe presque à coup sûr.
--- apres ---
Partager le risque entre les essais est un remède simple et sévère : il écarte aussi de vrais signaux. C'est le prix pour ne pas acheter du hasard.
:::

:::recap refs=K09,K12 titre="Sans regarder"
:::

## Est-ce beaucoup ? {#S3}

:::predire ref=K13 kp=PROB-204.C6:ordre-grandeur confiance=oui titre="Significatif, d'accord. Mais grand ?"
Deux étoiles pour la relation. Compare maintenant à ce qui sépare d'ordinaire deux entreprises.
--- apres ---
Un effet peut être bien établi et peser peu. Ce sont deux questions, donc deux calculs.
:::

:::exemple ref=K14 kp=PROB-204.C6:ordre-grandeur pourquoi_apres=2 titre="Une garantie, combien d'euros ?"
La ligne « Garantie demandée » porte $0{,}25$. L'entreprise emprunte $300\,000$ €.
--- etape but="Retrouver l'unité" ---
La variable expliquée est un taux en % : $0{,}25$ se compte en **points**.
--- etape but="Convertir" ---
$300\,000 \times \dfrac{0{,}25}{100} = 750$ € par an.
--- etape but="Garder le doute" ---
Erreur type $0{,}10$ : l'écart va de $0{,}05$ à $0{,}45$ point, soit de $150$ à $1\,350$ € par an.
:::

:::estompe ref=K15 kp=PROB-204.C6:ordre-grandeur montrer=1 parties=b,c titre="Claire exporte : combien, en euros ?"
La ligne sans étoile, traduite en argent. L'incertitude devient très concrète.
--- etape but="L'estimation" ---
$-0{,}06 \times 8\,000 = -480$ € par an.
--- etape but="Le bas de l'intervalle" ---
$-0{,}06 - 0{,}20 = -0{,}26$ point, soit $-2\,080$ €.
--- etape but="Le haut" ---
$-0{,}06 + 0{,}20 = 0{,}14$ point, soit $+1\,120$ €. Même le signe est inconnu.
:::

:::carte ref=K16/1 kp=PROB-204.C6:ordre-grandeur lire=def-ordre-grandeur titre="À toi : du coefficient à la facture"
Trois étapes : combien d'années, combien de points, combien d'euros.
:::

:::piege ref=K17 kp=PROB-204.C6:ordre-grandeur confiance=oui titre="Point ou pour cent ?"
--- apres ---
De $4{,}2$ % à $3{,}9$ % : $0{,}3$ **point** de moins, et environ $7$ **%** d'intérêts en moins. Les deux sont vrais, à condition de choisir le bon mot.
:::

:::carte ref=K18/1 kp=PROB-204.C6:ordre-grandeur titre="À toi : grandir ou rester ?"
Devant un logarithme, on ne pense plus « un de plus » mais « deux fois plus ». Doubler $x$ ajoute $\ln 2 \approx 0{,}693$ à $\ln x$.
:::

:::carte ref=K19 kp=PROB-204.C6:ordre-grandeur titre="Le plus petit nombre n'est pas dernier"
Quatre coefficients, quatre unités différentes. Convertis avant de ranger.
--- apres ---
Le plus petit coefficient imprimé, $-0{,}030$, finit presque en tête : dix ans, cela fait dix fois l'unité.
:::

:::predire ref=K20 kp=PROB-204.C6:etoiles figure=ecarts titre="Le mieux connu des quatre"
Les mêmes écarts, avec leur doute. Regarde la longueur des barres, pas leur position.
--- apres ---
Position : la taille de l'effet. Longueur : ce qu'on ignore encore. Une barre courte près de zéro en apprend plus qu'une longue barre loin de lui.
:::

:::pont ref=K21/1 kp=PROB-204.C6:ordre-grandeur domaine=physique titre="La notice du panneau solaire"
Même geste sur un toit : un coefficient, une unité, un écart. Attention à ce que veut dire « par degré ».
:::

:::recap refs=K16,K18 titre="Sans regarder"
:::

## D'une colonne à l'autre {#S4}

:::predire ref=K22 kp=PROB-204.C6:colonnes confiance=oui titre="Où est passé le reste ?"
De la première à la deuxième colonne, l'avantage des fidèles perd plus d'un tiers. Mêmes PME, une variable de plus.
--- apres ---
La fidélité recevait un mérite qui revenait à la taille.
:::

:::carte ref=K23/1 kp=PROB-204.C6:colonnes figure=chemins titre="Le détour par la taille"
Sans $z$, le coefficient de $x$ ramasse aussi ce qui passe par $z$ :
$$b_{\text{sans}} = b_{\text{avec}} + g \times d.$$
$g$ : le coefficient de $z$. $d$ : ce que $z$ gagne quand $x$ augmente de $1$. Dans l'étude : $-0{,}050 - 0{,}30 \times 0{,}10 = -0{,}080$.
:::

:::classer ref=K24 kp=PROB-204.C6:colonnes titre="Vers zéro, plus loin, ou nulle part"
On ajoute une variable. Avant de lancer le calcul, devine le mouvement à partir des deux liens.
--- apres ---
Il faut les **deux** liens pour faire bouger un coefficient : un avec $x$, un avec $y$. S'il en manque un, il ne se passe presque rien.
:::

:::piege ref=K25 kp=PROB-204.C6:colonnes confiance=oui titre="Regarde l'avant-dernière ligne"
--- apres ---
Une colonne peut changer pour deux raisons : d'autres variables, ou d'autres entreprises. La ligne des effectifs est la plus oubliée du tableau.
:::

:::estompe ref=K26 kp=PROB-204.C6:colonnes montrer=1 parties=b,c titre="Séparer les deux raisons"
L'auteur accepte de refaire sa colonne (2) sur les $740$ PME notées. On peut enfin compter.
--- etape but="Seules les PME changent" ---
De $-0{,}050$ à $-0{,}045$ : $0{,}005$.
--- etape but="Seules les variables changent" ---
De $-0{,}045$ à $-0{,}030$ : $0{,}015$.
--- etape but="La part de chacun" ---
$\dfrac{0{,}005}{0{,}020} = 25$ % vient des entreprises, $75$ % des variables. L'auteur avait raison, aux trois quarts.
:::

:::carte ref=K27/2 kp=PROB-204.C6:colonnes titre="À toi : la part des variables"
Même méthode, autre tableau. Passe par la valeur du milieu.
:::

:::recap refs=K23,K27 titre="Sans regarder"
:::

## Trois phrases {#S5}

:::predire ref=K28 kp=PROB-204.C6:trois-phrases titre="Quatre journalistes, un tableau"
Ils ont tous lu la même case. Un seul peut dormir tranquille.
--- apres ---
Les autres se trompent d'un mot chacun. En statistique, un mot suffit.
:::

:::classer ref=K29 kp=PROB-204.C6:trois-phrases titre="Répare le communiqué"
Un résumé exact dit la **comparaison**, le **doute** et la **limite**. Celui de la banque rate les trois.
--- apres ---
« À profil égal, un an de relation de plus va avec $0{,}03$ point de moins ; l'intervalle va de $0{,}006$ à $0{,}054$ ; cela porte sur les PME de cette banque. »
:::

:::pont ref=K30 kp=PROB-204.C6:trois-phrases domaine=finance titre="Douze annonces, une phrase"
Un petit relevé, bien réel cette fois. Que permet-il de signer ?
--- apres ---
Neuf sur douze, c'est un fait. « $75$ % des offres », c'est une généralisation que ce relevé ne permet pas.
:::

:::carte ref=K31/1 kp=PROB-204.C6:trois-phrases lire=def-trois-phrases titre="À toi : dix ans en une phrase"
Pour dix ans, tout se multiplie par dix : l'écart, et aussi l'erreur type.
:::

:::travail duree=20 titre="Trois phrases pour Claire"
Reprends la colonne (3) du tableau, ligne « Garantie demandée » : $0{,}25$ ($0{,}10$), $740$ PME d'une banque. Écris à Claire les trois phrases, la comparaison, le doute, la limite, puis une question que tu poserais à l'auteur.
--- grille ---
- La première phrase dit « point », pas « % », et rappelle à quoi le profil est égal.
- La deuxième donne les deux bornes : $0{,}05$ et $0{,}45$ point.
- La troisième nomme les entreprises réellement étudiées.
- Aucune phrase ne contient « prouve », « cause » ou « fait monter ».
- La question porte sur la façon dont la banque choisit à qui demander une garantie.
--- apres ---
Une réponse possible : « À taille, risque, relation et export égaux, un prêt avec garantie coûte $0{,}25$ point de plus. L'intervalle va de $0{,}05$ à $0{,}45$. Cela décrit $740$ PME d'une banque, pas ce que gagnerait Claire en refusant. »
:::

:::recap refs=K31 titre="Sans regarder"
:::

## Deux objections {#S6}

:::classer ref=K32 kp=PROB-204.C6:objections titre="Sérieuse, vide ou fausse ?"
Cinq objections entendues dans une salle. Une seule fait avancer la discussion : elle dit **ce qui manque** et **dans quel sens** l'étude se trompe.
--- apres ---
« Une corrélation n'est pas une cause » marche contre toutes les études du monde. C'est pour cela qu'elle ne marche contre aucune.
:::

:::predire ref=K33 kp=PROB-204.C6:objections confiance=oui titre="Le taux baisse, personne n'y gagne"
Les mal servis s'en vont, les autres restent. On regarde ensuite « les anciennes clientes ».
--- apres ---
C'est un **biais de sélection** : la moyenne a changé parce que les gens ont changé, pas les taux. Il exagère l'avantage de rester.
:::

:::estompe ref=K34 kp=PROB-204.C6:objections figure=detour montrer=1 parties=b,c titre="Quand contrôler efface la réponse"
La seconde objection part dans l'autre sens. Et si la bonne note était une **conséquence** de la relation ?
--- etape but="Suivre la note" ---
La relation s'allonge, la banque connaît mieux l'entreprise : elle la note moins souvent « risquée ».
--- etape but="Comparer à note égale" ---
On ferme le détour par la note. L'avantage qui passait par là disparaît du coefficient.
--- etape but="Conclure sur le sens" ---
$-0{,}030$ est alors trop proche de zéro. Première objection : exagéré. Seconde : sous-estimé.
:::

:::carte ref=K35/1 kp=PROB-204.C6:objections lire=def-selection titre="À toi : qui reste ?"
Aucun taux ne bouge, seuls des clients partent. Compte ceux qui restent, puis refais la moyenne.
:::

:::carte ref=K36 kp=PROB-204.C6:objections lire=def-objection titre="À toi : construis l'objection"
Gabarit : « Il manque …, lié à la relation dans tel sens, et au taux dans tel sens ; l'avantage est donc … » Deux signes, un produit, un sens.
:::

## Comme en entretien {#S7}

:::piege ref=K37 kp=PROB-204.C6:objections confiance=oui titre="Refuser la garantie"
--- apres ---
**À dire** : « La banque demande une garantie aux dossiers qui l'inquiètent. $0{,}25$ mesure en partie cette inquiétude. »
:::

:::carte ref=K38 kp=PROB-204.C6:anatomie titre="À toi : « $R^2$ de $5$ %, poubelle ? »"
Question d'entretien. Un $R^2$ minuscule et un rapport $t$ énorme, dans la même colonne : erreur de l'auteur ?
--- apres ---
**À dire** : « Le $R^2$ dit combien d'écarts le modèle reproduit ; $t$ dit si la pente se distingue de zéro. Avec $1\,240$ entreprises, on peut bien mesurer un petit effet. »
:::

:::carte ref=K39 kp=PROB-204.C6:objections titre="À toi : colonne (2) ou colonne (3) ?"
Plus de contrôles, est-ce toujours mieux ? Cherche ce qui déciderait entre les deux.
--- apres ---
**À dire** : « Cela dépend de la date de la note. Avant la relation, je la contrôle. Après, elle fait partie de l'effet. »
:::

:::carte ref=K40 kp=PROB-204.C6:etoiles titre="Le dossier de Claire, dernière page"
Tu as tout ce qu'il faut pour lui répondre. Compare à $0{,}4$ point, pas à zéro.
--- apres ---
**À dire** : « L'étude penche pour l'offre, sans trancher. Et elle compare des entreprises : elle ne promet rien à celle qui reste. »
:::
