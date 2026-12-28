## Un contrat entre la balance et le chat {#S1}

:::mission ref=K01 kp=FIN-201.C4:pont retour=S5 titre="Signature à 19 heures"
Vendredi, 9 h. Salomé est vétérinaire. Ce soir, avec trois associés et un fonds, elle rachète les cliniques **Grand Museau**. Elle pousse le chat de la balance, y pose le contrat et te regarde. « Anselme dit que son groupe vaut plus de soixante millions. Il m'en demande cinquante. » Derrière elle, Banco, le perroquet de la salle d'attente : « Plus de soixante ! »
--- apres ---
Une entreprise porte deux prix : le gâteau entier, et la part des actionnaires. On signe sur le second. Salomé propose $40$, plus un complément si les résultats promis arrivent, et Banco a changé de refrain : « Dette nette ! »
:::

:::predire ref=K02 kp=FIN-201.C4:horizon confiance=oui titre="Quarante colonnes"
9 h 10. Salomé a pris de l'avance : un tableau de **quarante** colonnes, une par année. Elle a prévu des flux jusqu'à ses soixante-dix ans. « Je continue ? » Tu connais une formule qui avale une infinité de flux d'un coup. Où peut-elle commencer ?
--- apres ---
Trente-huit colonnes s'effacent. « Mais alors, pourquoi en garder deux ? Et pas une, ou vingt ? »
:::

:::carte ref=K03 kp=FIN-201.C4:horizon lire=def-horizon figure=frise titre="Le moment où l'on arrête de compter"
Les années prévues une par une forment l'**horizon**. Après lui, une seule croissance, pour toujours. L'horizon dure donc le temps que l'entreprise **se calme**. En pratique, souvent cinq à dix ans. Et pour les chats de Miaou Plage ?
--- apres ---
Il n'y a pas de bon nombre d'années. Il y a une croissance calmée, ou pas encore. Celle de Grand Museau se calme vite : deux années à la main suffisent.
:::

## Tout le reste, en un nombre {#S2}

:::predire ref=K04 kp=FIN-201.C4:valeur-terminale confiance=oui titre="De quel côté est l'argent ?"
9 h 40. « Si je comprends bien, tu calcules avec soin les deux années que je connais. Et tout ce que je ne connais pas tient dans une formule ? » C'est exactement cela. Avant de compter, une question gênante.
--- apres ---
Presque toute la valeur est dans les années que personne ne connaît. Ce n'est pas un défaut du calcul : les cliniques ne ferment pas dans deux ans. Mais ce nombre-là mérite des égards.
:::

:::predire ref=K05 kp=FIN-201.C4:valeur-terminale confiance=oui titre="Soixante-cinq millions, mais quand ?"
La formule avale toute la suite et rend un seul nombre : $65$ M€. Salomé tient son feutre au-dessus du calendrier des vaccins. « Je l'écris à quelle date ? »
--- apres ---
Elle entoure la fin de l'année 2. Ce nombre s'appelle la **valeur terminale** (*terminal value*) : ce que vaudrait l'entreprise ce jour-là, pour celui qui reprendrait toute la suite.
:::

:::carte ref=K06 kp=FIN-201.C4:valeur-terminale lire=prop-vt titre="En haut, l'année d'après"
On la note $VT_n$, à la fin de la dernière année prévue, $n$. Le flux du haut est celui de l'année **suivante**. Le calendrier de Salomé est plein : prends une autre société.
--- apres ---
Deux indices différents, $n$ et $n + 1$ : c'est là que presque toutes les erreurs se logent. La suivante t'attend dans deux cartes.
:::

:::exemple ref=K07 kp=FIN-201.C4:valeur-terminale pourquoi_apres=3 titre="Grand Museau, vu de ce matin"
10 h 15. Un labrador dort sur tes pieds. Tout est prêt : deux flux prévus, une valeur terminale, un CMPC de $8$ %. Il reste à tout ramener à aujourd'hui.
--- etape but="Les deux années prévues" ---
$\frac{3{,}0}{1{,}08} + \frac{3{,}6}{1{,}08^2} = 2{,}78 + 3{,}09$, soit $5{,}9$ M€.
--- etape but="Tout le reste" ---
$65$ M€ à la fin de l'année 2 : $\frac{65}{1{,}08^2} = 55{,}7$ M€.
--- etape but="L'entreprise" ---
$5{,}9 + 55{,}7 = 61{,}6$ M€. La part du reste : $\frac{55{,}7}{61{,}6} = 90$ %.
--- apres ---
« Plus de soixante », disait Anselme. Il n'a pas menti. Mais tu viens de dire à qui revient ce gâteau, et il y a du monde à table.
:::

:::piege ref=K08 kp=FIN-201.C4:valeur-terminale confiance=oui titre="Neuf millions de plus"
10 h 50. Le comptable d'Anselme pose son tableur à côté du tien. Mêmes flux, même taux, mêmes $65$ M€. Et neuf millions de plus en bas. Il est très sûr de lui.
--- apres ---
L'erreur est fréquente : la formule rend un nombre si propre que l'on a envie de l'ajouter tout de suite. Le réflexe qui sauve : écrire une **date** à côté de chaque montant.
:::

:::manipuler ref=K09 kp=FIN-201.C4:valeur-terminale modele=fonction famille=exponentielle u0=1 taux=0.05 x=0 x_min=0 x_max=500 x_pas=10 echelle=log compare=exponentielle compare_u0=1000 compare_taux=0.03 nom_a="la société" nom_b="son pays" nom_x=années nom_y=taille sans=formule titre="« Mettez cinq pour cent »"
11 h. Anselme passe la tête. « Deux pour cent par an ? C'est triste. Mettez cinq ! » Fais glisser les années : une société à $+5$ %, son pays à $+3$ %. En hauteur, chaque graduation **multiplie** la taille.
--- apres ---
Avec $g = 5$ %, les $65$ M€ deviendraient $130$. Voilà ce que coûte un chiffre tapé sans y penser. « Sans fin », on reste au rythme de l'économie, ou en dessous. Anselme retourne à ses lapins.
:::

:::recap refs=P1,K06,K10 kp=FIN-201.C4:valeur-terminale titre="Pendant que l'on vaccine un furet"
:::

## Le flux de croisière {#S3}

:::predire ref=K11 kp=FIN-201.C4:flux-normal confiance=oui titre="La troisième colonne"
11 h 30. Salomé tapote la troisième colonne. « Les ventes n'y montent presque plus, et c'est là que le flux bondit. C'est justement le chiffre qui porte toute la suite. Il me prend pour qui ? »
--- apres ---
Un flux d'année de course n'est pas un flux d'année de **croisière**. Ton téléphone vibre. C'est ton chef : « Valeur par action d'Astrévane, cet après-midi. Tu as tout. »
:::

:::exemple ref=K12 kp=FIN-201.C4:flux-normal pourquoi_apres=3 titre="Toison lève le pied"
Astrévane attendra cinq minutes. D'abord en petit : Toison, des salons de toilettage (exemple fictif). Ventes de $100$ à $110$ M€, puis $+2$ % par an, sans fin.
--- etape but="La dernière année de course" ---
REX après impôt, plus dotations, moins investissements : $7$ % des ventes, soit $7{,}7$ M€. Le BFR passe de $20$ à $22$. Flux : $5{,}7$ M€.
--- etape but="Les ventes de l'année normale" ---
$110 \times 1{,}02 = 112{,}2$. Avant le BFR : $0{,}07 \times 112{,}2 = 7{,}85$ M€.
--- etape but="Le BFR en plus" ---
$22 \times 0{,}02 = 0{,}44$ M€.
--- etape but="Le flux normal" ---
$7{,}85 - 0{,}44 = 7{,}41$ M€. Le dernier flux prolongé, $5{,}7 \times 1{,}02$, donnait $5{,}81$.
--- apres ---
Prolonger $5{,}7$, c'était payer pour toujours les stocks d'une croissance que l'on n'aura plus.
:::

:::carte ref=K13 kp=FIN-201.C4:flux-normal lire=def-flux-normal figure=croisiere titre="Courir coûte cher"
Le **flux normal** repart des ventes de l'année suivante, avec la croissance que l'on garde. Le BFR ne coûte plus que sa propre hausse. À toi, sur une autre société.
--- apres ---
On ne multiplie donc jamais les yeux fermés le dernier flux par $1 + g$. C'est permis si la dernière année prévue tournait déjà au rythme de croisière.
:::

:::estompe ref=K14 kp=FIN-201.C4:flux-normal montrer=1 parties=b,c titre="Astrévane ralentit aussi"
Au tour d'Astrévane. Année 3 : ventes à $+5$ %. Ensuite, $+2$ %, sans fin. Les proportions ne changent pas, le rythme oui. La première ligne est posée.
--- etape but="Les ventes de l'année 4" ---
$693 \times 1{,}02 = 706{,}86$ M€.
--- etape but="Le BFR en plus" ---
$103{,}95 \times 0{,}02 = 2{,}08$ M€.
--- etape but="Le flux normal" ---
$706{,}86 \times (0{,}09 + 0{,}05 - 0{,}06) - 2{,}08 = 54{,}47$ M€.
--- apres ---
Trois millions d'écart avec le flux prolongé. Sur une seule année, ce n'est rien. Devant une suite sans fin, c'est cinquante.
:::

:::estompe ref=K15 kp=FIN-201.C4:valeur-terminale montrer=1 parties=b,c,d titre="« Alors ? »"
Midi. Ton chef : « Alors ? » Les trois années prévues sont faites. Il manque toute la suite, puis le total. Écris une date à côté de chaque montant.
--- etape but="Les trois années prévues, vues d'aujourd'hui" ---
$\frac{33{,}0}{1{,}08} + \frac{43{,}8}{1{,}08^2} + \frac{50{,}49}{1{,}08^3} = 108{,}2$ M€.
--- etape but="La valeur terminale, à sa date" ---
$\frac{54{,}47}{0{,}08 - 0{,}02} = 907{,}8$ M€, à la fin de l'année 3.
--- etape but="La même, aujourd'hui" ---
$\frac{907{,}8}{1{,}08^3} = 720{,}7$ M€.
--- etape but="L'entreprise" ---
$108{,}2 + 720{,}7 = 828{,}9$ M€.
--- apres ---
$87$ % de la valeur est dans la suite. Ton chef ne sursaute pas : c'est courant. Cela dit surtout **quoi vérifier** en premier : $g$, et le flux normal.
:::

:::piege ref=K16 kp=FIN-201.C4:flux-normal confiance=oui titre="Un collègue pressé trouve 922"
12 h 20. Un collègue envoie son propre calcul : $922$ M€ au lieu de $829$. « J'ai simplifié l'année 4. » Une seule ligne changée, qui a l'air raisonnable.
--- apres ---
Peu d'investissements **et** peu de croissance, c'est possible. L'un sans l'autre, non. Si les ventes montent sans fin, les investissements dépassent un peu les dotations, et le BFR grossit un peu.
:::

:::recap refs=P2,K13 kp=FIN-201.C4:flux-normal titre="Deux croisières avant le déjeuner"
:::

## Le courrier de Grand Museau {#S4}

:::predire ref=K17 kp=FIN-201.C4:pont confiance=oui titre="Première enveloppe"
13 h 20. Le facteur apporte le courrier du groupe. Première enveloppe : la banque. Salomé lit, et s'assoit sur le sac de litière. « Vingt-trois millions. C'est pour **moi**, ça ? »
--- apres ---
Acheter toutes les actions, c'est hériter de tout ce que la société doit, et de tout ce qu'elle possède. Voilà pourquoi $61{,}6$ n'est pas un prix d'actions. Ouvre le reste.
:::

:::classer ref=K18 kp=FIN-201.C4:pont titre="Trois bacs à radios"
Trois bacs en plastique, d'ordinaire réservés aux radios. Un pour ce qui se retire, un pour ce qui s'ajoute, un pour ce que tes flux comptent **déjà**. Une enveloppe peut mériter la corbeille.
--- apres ---
Bilan, banque comprise : $19$ de dette nette, $4{,}5$ pour la vétérinaire du port, $1$ pour les retraites, et $3$ de laboratoire en plus. Garde cette liste jusqu'à ce soir.
:::

:::carte ref=K19 kp=FIN-201.C4:pont lire=def-pont figure=pont titre="Le pont"
Les financiers appellent ce tri le **pont** (*equity bridge*) : il mène de la valeur d'entreprise à celle des fonds propres. Une question par ligne : à qui est cet argent ? Traverse-le avec un autre groupe.
--- apres ---
Quatre lignes ici, parfois quinze dans un vrai dossier. La question ne change pas.
:::

:::estompe ref=K20 kp=FIN-201.C4:pont montrer=1 parties=b,c,d titre="« Par ACTION »"
13 h 50. Ton chef écrit en majuscules, mauvais signe. « Par ACTION. » Astrévane aussi a son courrier : une banque, des retraités, et des salariés à qui l'on a promis des actions.
--- etape but="Ce qui revient à d'autres" ---
$150$ à la banque, $50$ aux retraités : $200$ M€.
--- etape but="Les fonds propres" ---
$828{,}9 - 200 = 628{,}9$ M€.
--- etape but="Le nombre d'actions" ---
$24 + 1 = 25$ millions, promesses tenues.
--- etape but="La valeur d'une action" ---
$\frac{628{,}9}{25} = 25{,}15$ €.
--- apres ---
$25{,}15$ €. En bourse, l'action s'échange à $30$ €. Ton chef répond un seul mot : « Intéressant. »
:::

:::predire ref=K21 kp=FIN-201.C4:dilution confiance=oui titre="La petite ligne de Rondepatte"
14 h 30. Le fonds de Salomé regarde aussi Rondepatte, un réseau coté. En bas de page, une ligne minuscule : des **options** (*stock options*) pour les vétérinaires. Encore des actions promises. Mais celles-ci se paient.
--- apres ---
Moins que $21$, plus que $17{,}50$. Les vétérinaires paient $15$ € ce qui en vaut $20$ : un cadeau de $10$ M€, payé par les anciens actionnaires. Un euro par action.
:::

:::carte ref=K22 kp=FIN-201.C4:dilution lire=def-dilution figure=dilution titre="La même eau, dans un bac plus large"
La surface est l'argent, la largeur le nombre d'actions, la hauteur la valeur d'une action. Le bloc de droite arrive plus bas : une fois tout mis à niveau, le premier descend. C'est la **dilution**.
--- apres ---
Autre chemin : avec les $30$ M€ reçus, la société rachète $1{,}5$ million d'actions à $20$ €. Il n'en reste que $0{,}5$ de plus, et $\frac{210}{10{,}5} = 20$. Un bon moyen de se vérifier.
:::

:::piege ref=K23 kp=FIN-201.C4:dilution confiance=oui titre="Une dilution qui enrichit ?"
Au fonds, un stagiaire s'occupe d'un troisième réseau, Moustachat. Il applique la formule des options, et l'action vaut **plus** qu'avant. « Une dilution qui enrichit tout le monde ! » Il a déjà prévenu son responsable.
--- apres ---
On ne compte que les options dont le prix est **sous** la valeur de l'action. Les autres attendent. Des actions en plus, et une valeur qui monte ? Relis ta ligne avant de prévenir quelqu'un.
:::

:::manipuler ref=K24 kp=FIN-201.C4:pont modele=fonction famille=affine m=0.04 p=-8 niveau=30 x=600 x_min=200 x_max=1200 x_pas=50 nom_x="valeur d'entreprise" nom_y="valeur par action" unite_x=M€ unite_y=€ sans=racines,formule masquer=antecedent titre="Ce que le marché a dans la tête"
15 h 10. Ton chef : « Le marché dit $30$ €. Combien vaut l'entreprise, pour lui ? » En bas, la valeur d'entreprise d'Astrévane. En hauteur, une action. Fais glisser jusqu'au cours.
--- apres ---
De $950$ à $712{,}5$ M€, l'entreprise perd $25$ %. L'action passe de $30$ à $20{,}50$ € : $-32$ %. La dette, elle, ne baisse pas. Ce qu'il faut croire pour arriver à $950$, tu le chercheras dans le chapitre 6.
:::

:::predire ref=K25 kp=FIN-201.C4:pont confiance=oui titre="Un point de rien du tout"
16 h. « Au fait, écrit ton chef, l'autre jour, on s'est disputés pour **un** point de CMPC. Ça valait la peine ? »
--- apres ---
Deux amplificateurs se suivent. La valeur terminale grossit l'effet du taux, puis la dette grossit l'effet sur l'action. Une valeur se donne donc avec ses hypothèses, pas toute seule.
:::

:::fichier nom=astrevane-dcf.xlsx ref=K26 kp=FIN-201.C4:pont titre="Laisse le tableur transpirer" corrige=astrevane-dcf-corrige.xlsx
16 h 20. « Et si leur marge montait d'un point ? » Refaire tout cela à la main, non. Les hypothèses sont posées, les formules manquent. Complète, retrouve $25{,}15$ €, puis change **une** cellule. Compte un quart d'heure.
--- apres ---
$3{,}31$ € par action pour un point de marge. Un bon modèle répond en une seconde, à condition qu'aucun nombre ne se cache dans une formule.
:::

:::recap refs=P3,P4,K22 kp=FIN-201.C4:dilution titre="Un pont, deux partages"
:::

## Dix-neuf heures {#S5}

:::carte ref=K27 kp=FIN-201.C4:horizon titre="Au dos d'une ordonnance"
17 h 45. Les trois associés arrivent dans dix minutes, avec un hamster enrhumé. Salomé prend une ordonnance vierge. « Tu m'écris le traitement complet, dans l'ordre. Six lignes. »
--- apres ---
Elle signe et tamponne, par habitude. À prendre avant tout achat.
:::

:::carte ref=K28 kp=FIN-201.C4:pont titre="Combien pour toutes les actions ?"
18 h 10. Le chat a repris la balance. Les flux, le taux, le courrier trié : tout est sur la table, et personne ne te souffle. Banco te fixe.
--- apres ---
Dix millions d'écart avec le contrat. Le stylo de Salomé tombe. Anselme l'a entendu depuis le couloir.
:::

:::piege ref=K29 kp=FIN-201.C4:pont confiance=oui titre="La caisse d'Anselme"
« Quarante ? » Anselme s'assoit entre deux sacs de croquettes. « Vous oubliez ma caisse. Quatre millions, ça ne se perd pas sous un tapis. »
--- apres ---
Anselme recompte sur ses doigts, et hoche la tête. Puis il sort une seconde feuille. Celle-là, il l'a mieux préparée.
:::

:::predire ref=K30 kp=FIN-201.C4:sortie-multiple confiance=oui titre="Le cousin a vendu douze fois"
18 h 25. « Laissez tomber votre formule. Mon cousin a vendu ses cliniques l'an dernier : **douze fois** l'EBITDA. Ça, c'est un vrai prix, avec un vrai chèque. » Les associés regardent Anselme. Puis toi.
--- apres ---
On peut donc traduire son multiple dans ta langue. Il suffit d'une ligne d'algèbre. Celle-là, il ne l'a pas préparée.
:::

:::carte ref=K31 kp=FIN-201.C4:sortie-multiple lire=prop-multiple titre="Ce que le cousin croyait, sans le savoir"
Un multiple donne une valeur terminale. La formule relie cette valeur à une croissance. Remets l'une dans l'autre, et cherche $g$.
--- apres ---
Le prix du cousin n'est pas faux. Il est **optimiste**, et maintenant cela se lit. Reste une politesse à faire à Anselme.
:::

:::estompe ref=K32 kp=FIN-201.C4:sortie-multiple montrer=1 parties=b,c,d titre="Se mettre à sa place"
Suppose qu'il ait raison. Refais tout le calcul avec **son** multiple : arrive-t-on à ses $50$ millions ?
--- etape but="Les deux années prévues, inchangées" ---
$2{,}78 + 3{,}09$, soit $5{,}9$ M€.
--- etape but="Sa valeur terminale, aujourd'hui" ---
$\frac{78}{1{,}08^2} = 66{,}9$ M€.
--- etape but="L'entreprise" ---
$5{,}9 + 66{,}9$, soit $72{,}7$ M€ avec les valeurs exactes.
--- etape but="Les actions" ---
$72{,}7 - 21{,}5 = 51{,}2$ M€.
--- apres ---
Personne ne ment dans cette pièce. $40$ ou $50$ millions, c'est $2$ ou $3$ % par an, pour toujours. Voilà la vraie discussion. Il est 18 h 40, et le contrat est toujours sur la balance.
:::

:::recap refs=K33,P5 kp=FIN-201.C4:sortie-multiple titre="Deux vendeurs démasqués"
:::

## Comme en entretien {#S6}

:::carte ref=K34 kp=FIN-201.C4:sortie-multiple titre="« Votre valeur ne repose sur rien »"
Autre décor : une salle sans fenêtre, une horloge en retard. L'examinateur vise l'endroit qui fait mal, la valeur terminale. Ne défends pas son poids. Montre ce qu'elle contient.
:::

:::carte ref=K35 kp=FIN-201.C4:valeur-terminale titre="Une erreur, une seule"
Une feuille glisse vers toi. Quatre fractions, un total. « Prenez votre temps », dit-il en regardant l'horloge.
:::

:::carte ref=K36 kp=FIN-201.C4:sortie-multiple titre="Quatorze fois, c'est le marché"
Il change de voix et joue le vendeur. Il est meilleur qu'Anselme : plus calme. Dis ta dernière réponse à voix haute avant de regarder les choix.
:::

:::carte ref=K37 kp=FIN-201.C4:dilution titre="Deux chemins, un seul nombre"
Il veut un nombre, puis le même nombre par un autre chemin. C'est moins cruel que cela en a l'air : le second vérifie le premier.
:::

:::carte ref=K38 kp=FIN-201.C4:pont titre="Emprunter pour verser"
Dernière question, la main déjà sur la poignée de la porte. Elle a l'air de demander un avis. Elle demande deux ponts.
:::
