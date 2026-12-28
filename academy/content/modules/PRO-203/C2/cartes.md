## Régler la machine {#S1}

:::mission ref=K01 kp=PRO-203.C2:cloche retour=S5 titre="« On est au-dessus de 500, non ? »"
Dans cette coopérative de miel, le directeur est pressé : « Règle sur $502$, et on n'en parle plus. » La cheffe d'atelier fait la moue. C'est toi qui tournes la vis. Trop bas, l'enseigne renvoie le lot. Trop haut, tu offres du miel dans chaque pot. Réponds au jugé, et indique ta confiance.
--- apres ---
Le directeur regardait l'étiquette : deux grammes au-dessus. La cheffe regardait la machine : quatre grammes d'écart, d'ordinaire. « Et si je me trompais, de combien ? » Une marge ne se compte pas en grammes, elle se compte en **écarts-types**.
:::

:::predire ref=K02 kp=PRO-203.C2:cloche titre="Vingt pots sur la balance"
La cheffe ne discute pas. Elle règle la machine sur $502$, prend vingt pots à la suite et les pèse. À toi de compter.
--- apres ---
Réglée **au-dessus** de l'étiquette, la machine envoie quand même environ un pot sur trois en dessous. Un réglage n'est pas un plancher : c'est un **centre**, et les pots tombent des deux côtés.
:::

:::predire ref=K03 kp=PRO-203.C2:cloche confiance=oui titre="Quatre petits riens"
Pourquoi le poids bouge-t-il ? Une bulle, une goutte de trop, un miel plus froid. Prenons quatre de ces petits riens, tous de la même force.
--- apres ---
Un seul chemin mène tout en haut, à $+4$ g. Beaucoup mènent au milieu. Le centre ne gagne pas parce que la machine vise bien : il gagne parce qu'il y a **plus de façons** d'y arriver.
:::

:::manipuler modele=loi famille=binomiale ref=K04 kp=PRO-203.C2:cloche titre="De dix à cent petits riens" n=10 n_min=10 n_max=100 n_pas=10 p=0.1 nom_x="gouttes en plus" sans=esperance,ecart_type
Chaque petit rien ajoute une goutte une fois sur dix, sinon rien. Avec $10$, la forme penche : presque tout est collé à zéro. Monte jusqu'à $100$ et compare les deux côtés du sommet.
--- apres ---
Aucun de ces petits riens n'est équilibré, et pourtant leur somme le devient presque. Voilà pourquoi la même forme revient pour des poids de pots, des erreurs de mesure ou des pièces usinées.
:::

:::carte ref=K05 kp=PRO-203.C2:cloche lire=def-cloche titre="La courbe en cloche"
Beaucoup de petites causes, **sans lien** entre elles, dont **aucune ne domine** : leur somme dessine une cloche, la **loi normale**. Deux nombres la fixent : son centre $m$ et son écart-type $\sigma$, qui dit sa largeur. Une surface sous la courbe est une part des cas.
--- apres ---
Ici, « en cloche » voudra dire : suit cette loi-là. C'est un modèle : aucune vraie machine ne le suit exactement. Qu'une somme de petites causes y mène est admis ici ; un cours de probabilités plus avancé le démontre.
:::

:::piege ref=K06 kp=PRO-203.C2:cloche confiance=oui titre="Trouve l'intruse"
Quatre mesures. Chacune dépend de beaucoup de choses. Pour l'une d'elles, la cloche va pourtant se tromper lourdement.
--- apres ---
Une seule cause pèse plus que toutes les autres, et les trajets se coupent en deux groupes : barrière levée, barrière baissée. Autre façon de casser la cloche : des causes qui bougent **ensemble**, comme tous les pots d'un après-midi trop chaud.
:::

## Compter en écarts-types {#S2}

:::predire ref=K07 kp=PRO-203.C2:trois-regles confiance=oui titre="Et à moins d'un seul ?"
Tu connais déjà un repère : à moins de **deux** écarts-types du centre, environ $95$ cas sur $100$. Maintenant, coupe la distance en deux.
--- apres ---
Deux pots sur trois, à peu près. La moitié de la distance contient bien plus que la moitié des pots : ils se serrent près du centre.
:::

:::carte ref=K08 kp=PRO-203.C2:trois-regles lire=prop-trois figure=trois-zones titre="68, 95, 99,7"
Pour toute courbe en cloche, à moins d'**un**, de **deux** ou de **trois** écarts-types du centre, on trouve environ $68$ %, $95$ % ou $99{,}7$ % des cas. Grammes, minutes ou euros : ces trois nombres ne changent pas.
:::

:::estompe ref=K09 kp=PRO-203.C2:trois-regles montrer=1 parties=b,c figure=un-seul-cote titre="Combien de pots trop légers ?"
La cheffe propose $508$ g. L'écart-type de la machine est de $4$ g. Le premier pas est fait : à toi de finir.
--- etape but="Compter la distance en écarts-types" ---
De $500$ à $508$, il y a $8$ g, soit **deux** fois $4$ g.
--- etape but="Regarder ce qui sort" ---
$100 - 95 = 5$ % des pots sont à plus de deux écarts-types : des trop légers **et** des trop lourds.
--- etape but="Ne garder que le mauvais côté" ---
La cloche est symétrique : $5 \div 2 = 2{,}5$ %. Un tableur, plus précis que la règle, dira $2{,}3$ %.
:::

:::carte ref=K10 kp=PRO-203.C2:trois-regles titre="À toi : un seul côté"
Un boulanger pèse ses pains. Les clients qui en ont plus ne se plaignent pas, mais la farine se paie.
:::

:::piege ref=K11 kp=PRO-203.C2:trois-regles confiance=oui titre="« Alors réglons sur 512 ! »"
Le directeur a changé d'avis : il veut maintenant être tranquille **pour de bon**. Chaque palier de $4$ g coûte le même miel. Protège-t-il autant de pots ?
--- apres ---
Même dépense, presque six fois moins de pots sauvés. Au bout, chaque gramme n'achète presque plus rien. On ne vise pas zéro raté : on choisit le nombre de ratés que l'on accepte.
:::

:::predire ref=K12 kp=PRO-203.C2:cote confiance=oui titre="Trois grammes de moins, le même contrat"
Un second atelier rejoint la coopérative. Sa machine est réglée plus bas. Le directeur y voit de la triche.
--- apres ---
$8$ g de marge d'un côté, $5$ g de l'autre, et le même risque : dans les deux cas, l'étiquette est à **deux** écarts-types. Compter en grammes ne suffit pas.
:::

:::carte ref=K13 kp=PRO-203.C2:cote lire=def-cote titre="La cote"
La **cote** $z$ dit à combien d'écarts-types du centre se trouve une valeur :
$$z = \dfrac{x - m}{\sigma}.$$
Positive au-dessus du centre, négative en dessous. Elle n'a pas d'unité : des grammes divisés par des grammes. Dans un rapport en anglais, on lit *z-score*.
:::

:::exemple ref=K14 kp=PRO-203.C2:cote pourquoi_apres=1 titre="Quatorze en droit, quinze en marketing"
Exemple fictif. Tu as $14$ en droit : la classe a $11$ de moyenne, avec un écart-type de $2$. Tu as $15$ en marketing : $13$ de moyenne, écart-type $4$. Les deux séries de notes sont en cloche. Où es-tu le mieux placé ?
--- etape but="Mesurer l'avance en points" ---
Droit : $14 - 11 = 3$ points. Marketing : $15 - 13 = 2$ points.
--- etape but="La compter en écarts-types" ---
Droit : $3 \div 2 = 1{,}5$. Marketing : $2 \div 4 = 0{,}5$.
--- etape but="Comparer" ---
En droit : $1{,}5$ écart-type au-dessus de la classe, contre un demi. Face à ta classe, ton $14$ vaut mieux que ton $15$.
:::

:::manipuler modele=fonction famille=affine ref=K15 kp=PRO-203.C2:cote titre="La vieille machine" m=0.2 p=-100 compare=affine compare_m=0.25 compare_p=-125 nom_a="la vieille" nom_b="la neuve" x=500 x_min=496 x_max=516 x_pas=1 niveau=2 nom_x="réglage" nom_y="écarts-types" unite_x=g sans=racines,formule masquer=antecedent
En hauteur : de combien d'écarts-types l'étiquette est **sous** le réglage. Monte la vieille machine, d'écart-type $5$ g, jusqu'au niveau $2$.
--- apres ---
La neuve, d'écart-type $4$ g, y arrive deux grammes plus tôt. Une machine irrégulière se paie en miel : deux grammes de plus dans chaque pot, tous les jours. La **régularité** a donc un prix, et tu le calculeras.
:::

:::recap refs=K10,P2 kp=PRO-203.C2:cote titre="Sans regarder"
:::

## Demander au tableur {#S3}

:::predire ref=K16 kp=PRO-203.C2:tableur titre="Ni un, ni deux : un demi"
Retour au réglage du directeur : $502$ g. L'étiquette est à un **demi**-écart-type plus bas. La règle n'en parle pas. Elle suffit pourtant à encadrer la réponse.
--- apres ---
Réglée sur $504$, environ $16$ % de pots trop légers. Réglée sur $500$, la moitié. À $502$, on est entre les deux. Encadre d'abord : une formule mal tapée se verra tout de suite.
:::

:::carte ref=K17 kp=PRO-203.C2:tableur lire=def-part titre="La question, en une formule"
`LOI.NORMALE.N` répond à une seule question : quelle part des cas est **en dessous** de ce seuil ? Elle veut d'abord ton seuil. Ensuite, elle dessine la cloche : où elle est, puis si elle est large. `VRAI` ferme la marche.
--- apres ---
Le tableur répond `0,3085`. Près d'un pot sur trois sous l'étiquette : voilà le réglage qui rendait le directeur tranquille. Le nom de la fonction change un peu d'un tableur à l'autre.
:::

:::estompe ref=K18 kp=PRO-203.C2:tableur montrer=1 parties=b,c titre="Trop lourd, le couvercle ne ferme plus"
Réglage $508$ g, écart-type $4$ g. Au-delà de $515$ g, le miel déborde. La fonction ne sait dire que « en dessous » : à toi d'en tirer le reste.
--- etape but="Lire ce que le tableur rend" ---
Sous $515$ g : `0,9599`. Sous $500$ g : `0,0228`.
--- etape but="Passer de l'autre côté" ---
$1 - 0{,}9599 = 0{,}0401$ : environ $4{,}0$ % des pots débordent.
--- etape but="Garder l'entre-deux" ---
$0{,}9599 - 0{,}0228 = 0{,}9371$ : $93{,}7$ % des pots sont assez pleins et se ferment.
:::

:::piege ref=K19 kp=PRO-203.C2:tableur confiance=oui titre="Le message part dans une minute"
Le responsable des tournées a découvert la fonction. Son message à toute l'équipe est prêt. Il te demande de le relire avant l'envoi.
--- apres ---
La formule est juste, la phrase est fausse. Le réflexe : dessine la cloche avant de croire le nombre. Au-dessus d'un seuil placé à droite du centre, il reste toujours moins de la moitié.
:::

:::predire ref=K20 kp=PRO-203.C2:tableur confiance=oui titre="Le contrat se durcit"
L'enseigne rappelle : désormais, au plus $1$ % de pots trop légers. « $512$ ! » crie le directeur. La cheffe demande : « Et un peu moins, ça passe ? »
--- apres ---
La courbe plonge vite, puis traîne. Dès $510$, il ne reste que $0{,}6$ % de pots trop légers. Le bon réglage est donc avant. Reste à le trouver au dixième.
:::

:::carte ref=K21 kp=PRO-203.C2:tableur lire=def-reglage titre="La question à l'envers"
Un contrat ne te donne pas un seuil : il te donne une **part**. `LOI.NORMALE.INVERSE.N` part de là. Tu tapes la part, le centre, l'écart-type ; elle rend le **seuil** sous lequel se trouve cette part. Avec un centre de $0$ et un écart-type de $1$, elle rend une cote.
:::

:::estompe ref=K22 kp=PRO-203.C2:tableur montrer=1 parties=b,c titre="Du contrat à la vis de réglage"
Au plus $1$ % de pots sous $500$ g, avec un écart-type de $4$ g. On cherche le réglage le plus bas.
--- etape but="Traduire le contrat en cote" ---
`=LOI.NORMALE.INVERSE.N(0,01 ; 0 ; 1)` rend $-2{,}33$. L'étiquette doit être $2{,}33$ écarts-types **sous** le réglage.
--- etape but="Passer aux grammes" ---
$2{,}33 \times 4 \approx 9{,}3$ g de marge.
--- etape but="Poser le réglage" ---
$500 + 9{,}3 = 509{,}3$ g, et non $512$.
:::

:::carte ref=K23 kp=PRO-203.C2:tableur titre="À toi : trouve le réglage"
L'acheteur d'une autre chaîne est au téléphone. Il veut un réglage, pas une leçon. Le tableur te souffle la cote ; tu n'as plus que ta calculatrice et une minute.
--- apres ---
Pour une part de $2{,}5$ %, le tableur rend $-1{,}96$ : c'est le « $2$ » de la règle, avant arrondi. Tu croiseras souvent ce $1{,}96$ dans les manuels.
:::

:::recap refs=P1,P3 kp=PRO-203.C2:tableur titre="Sans regarder"
:::

## Quand la cloche ment {#S4}

:::predire ref=K24 kp=PRO-203.C2:pas-cloche titre="Le directeur est conquis"
Il veut maintenant promettre un délai d'expédition, avec la même formule. On lui donne deux nombres. Applique la règle, sans te méfier.
--- apres ---
Un colis expédié près de trois jours **avant** la commande. Le tableur n'a pas protesté : il ne sait pas ce qu'est un délai. Toi, si.
:::

:::fichier nom=pots-et-delais.csv corrige=pots-et-delais-corrige.xlsx ref=K25 kp=PRO-203.C2:pas-cloche titre="Trois cents délais, un par un"
Exemple fictif, données simulées. Dans ton tableur, calcule la moyenne et l'écart-type de la colonne `delai_jours`. Compte ensuite les délais qui sont à moins d'un écart-type de la moyenne. Une cloche en mettrait environ $68$ %. Parie d'abord : plus, ou moins ?
--- apres ---
Près de neuf délais sur dix, au lieu de sept. Et la cloche annonçait $41$ délais **négatifs** : il n'y en a aucun. Beaucoup de colis partent vite, quelques-uns traînent des semaines.
:::

:::predire ref=K26 kp=PRO-203.C2:pas-cloche confiance=oui titre="Deux becs, une seule moyenne"
Une troisième machine remplit deux pots à la fois, avec deux becs. L'un est mal réglé. Le poids moyen, lui, semble correct.
--- apres ---
Presque aucun pot n'est « moyen » : la moyenne tombe dans un creux. Une cloche tracée avec la moyenne et l'écart-type de l'ensemble en promettrait $29$. Mélanger deux groupes éloignés donne une moyenne qui ne décrit personne.
:::

:::carte ref=K27 kp=PRO-203.C2:pas-cloche lire=def-pas-cloche figure=pas-cloche titre="Trois signes que la cloche ne va pas"
Un **bord** tout proche : un délai ne descend pas sous zéro. Une **queue** d'un seul côté : quelques valeurs énormes. **Deux groupes** mélangés. Un test en dix secondes : calcule la moyenne moins deux écarts-types. Si c'est impossible, oublie la cloche.
:::

:::classer ref=K28 kp=PRO-203.C2:pas-cloche titre="Quelle forme ?"
Tu n'as pas les données, seulement l'histoire. Elle suffit souvent. Pour chaque relevé, imagine le graphique avant de choisir.
--- apres ---
Demande-toi d'où viennent les valeurs : une foule de petites causes, une seule qui s'emballe, ou deux populations. La forme suit.
:::

:::predire ref=K29 kp=PRO-203.C2:bords confiance=oui titre="« Tu vois bien que ça marche ! »"
Le directeur a compté lui-même, et la règle des deux écarts-types tombe juste, ou presque. Il triomphe. Tu lui demandes où sont les autres.
--- apres ---
La cloche en attendait environ sept de chaque côté. Cinq de ces délais dépassent même **trois** écarts-types, là où elle n'en prévoyait presque aucun. Le compte est bon, et le client qui attend quatre semaines est quand même là.
:::

:::pont ref=K30 kp=PRO-203.C2:bords domaine=finance titre="Une année de bourse"
En bourse aussi, on compte souvent avec des cloches. Comparons-en une à une vraie année. Donne ton pronostic avant de voir le résultat.
--- apres ---
Bien moins que prévu. La bourse serait donc plus sage que la cloche ? Fais la carte suivante avant de le dire.
:::

:::carte ref=K31 kp=PRO-203.C2:bords titre="À toi : la séance du 9 avril 2025"
La plus forte séance de l'année. Avant de dire « c'était exceptionnel », compte sa cote, avec la moyenne et l'écart-type des $250$ séances.
--- apres ---
Pour une cloche, cela arrive moins d'une fois sur un million de milliards de séances. C'est arrivé un mercredi. Beaucoup de jours très calmes, quelques jours énormes : l'écart-type mélange les deux et ne décrit bien ni les uns ni les autres.
:::

:::carte ref=K32 kp=PRO-203.C2:bords lire=def-bords figure=bourse-2025 titre="Un bon total ne dit rien des bords"
Une cloche peut tomber à peu près juste près du **centre** et se tromper lourdement loin de lui. Or ce sont les **bords** qui coûtent : la grosse perte, la panne, le client furieux. Avant de citer une probabilité minuscule, compte ce qui s'est vraiment passé loin du centre.
:::

:::recap refs=K23,P4 kp=PRO-203.C2:pas-cloche titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K33 kp=PRO-203.C2:cote titre="Combien de pots faut-il préparer ?"
Le recruteur pousse une feuille blanche vers toi. « Trop peu, on perd des ventes ; trop, on immobilise de l'argent. Donnez-moi un nombre, et votre raisonnement. »
:::

:::carte ref=K34 kp=PRO-203.C2:cote titre="Combien vaut la régularité ?"
Le directeur ne veut pas verser plus de miel. Un technicien propose de réviser la machine chaque année. À partir de quel prix refuses-tu ?
--- apres ---
On t'interroge sur une machine, et tu réponds sur un budget. C'est souvent ce que le recruteur attendait : relier un écart-type à des euros.
:::

:::carte ref=K35 kp=PRO-203.C2:cote titre="L'enseigne pèse les cartons"
Nouveau contrat : on ne juge plus chaque pot, seulement le **poids moyen** d'un carton. Le hasard de l'un compense-t-il celui de l'autre ?
--- apres ---
$502$ g, le réglage du directeur. Il était mauvais pour des pots jugés un par un, il est juste pour des cartons. Un réglage n'est ni bon ni mauvais tant que l'on n'a pas lu ce qui sera contrôlé.
:::

:::piege ref=K36 kp=PRO-203.C2:bords confiance=oui titre="« Une fois en un milliard d'années »"
Une banque vient de perdre beaucoup en une journée. Son responsable des risques te montre le calcul, impeccable, et te demande ce que tu en penses.
--- apres ---
Ici, une seule journée suffit à condamner le modèle, parce qu'il la disait presque impossible. D'habitude, un cas ne prouve rien. Combien en faut-il avant de conclure ? C'est l'affaire du chapitre suivant.
:::
