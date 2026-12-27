## La moyenne ne signe pas {#S1}

:::mission ref=K01 kp=FIN-110.C5:assurance retour=S5 titre="Trois cents euros de trop ?"
Demain, Oriane part photographier des ours. Au guichet de Paravent, l'assureur pousse un contrat vers elle. Elle calcule, fronce les sourcils, garde le stylo en l'air. Puis elle se tourne vers toi. Réponds au jugé et indique ta confiance.
:::

:::classer ref=K02 kp=FIN-110.C5:esperance titre="Descends jusqu'à hésiter"
On te propose $3\,000$ € à pile ou face : pile, ils sont à toi ; face, tu n'as rien. Ou bien une somme sûre à la place. À $1\,400$ € sûrs, tu prends quoi ? À $1\,200$ ? À $800$ ? Le montant où tu hésites est **ton** nombre. Ensuite, juge ceux des autres.
--- apres ---
Ton nombre n'est ni juste ni faux : il te décrit. Malo abandonne $500$ € de moyenne pour être tranquille. Est-ce trop, pas assez ? Il faudrait un moyen de calculer ce nombre au lieu de le sentir.
:::

:::carte ref=K03 kp=FIN-110.C5:esperance lire=def-esperance titre="Quand la pièce est déséquilibrée"
À pile ou face, on prend le milieu. Sinon, on pondère. **Espérance** : chaque montant fois sa probabilité, puis on additionne. Une chance sur cinq de perdre $12\,500$ € : $0{,}8 \times 0 + 0{,}2 \times 12\,500 = 2\,500$ €. Au bout de mille expéditions, la perte moyenne s'en approche. Demain, ce sera tout ou rien.
:::

:::piege ref=K04 kp=FIN-110.C5:esperance confiance=oui titre="« C'est pareil, madame »"
Trois risques sont posés sur le comptoir. Chacun coûte $2\,500$ € en moyenne. L'assureur hausse les épaules.
--- apres ---
L'espérance résume toutes les issues en un seul nombre. Pour décider, regarde ce qu'il **reste** dans chacune. Encore faut-il savoir ce que vaut ce reste, pour elle.
:::

:::recap refs=P1 kp=FIN-110.C5:esperance titre="Sans regarder"
:::

## Combien pèse un euro de plus {#S2}

:::predire ref=K05 kp=FIN-110.C5:utilite confiance=oui titre="La pièce d'un ami"
Un an plus tôt. Au retour d'un voyage, il restait à Oriane $2\,500$ € pour tenir jusqu'à la prochaine commande. Un ami avait sorti une pièce de sa poche.
--- apres ---
Avec $1\,600$ €, il aurait fallu vendre un objectif. Avec $3\,500$, le mois aurait juste été plus doux. Il nous faut donc une règle qui note les **richesses**, pas les gains.
:::

:::carte ref=K06 kp=FIN-110.C5:utilite lire=def-utilite figure=marches titre="Noter une richesse"
Donnons une note à chaque richesse $x$ : sa **satisfaction** $u(x)$, « utilité » dans les livres. Avoir plus vaut mieux, donc elle monte ; mais chaque euro ajoute un peu moins que le précédent. Pour Oriane, on suppose $u(x) = \sqrt{x}$. C'est un modèle : personne ne mesure une satisfaction.
:::

:::manipuler modele=secante f="racine(x)" a=2500 h=-900 h_crans=-900,500,700,900,1100,1300 x_min=0 x_max=4000 sans=derivee,formule nom_x="richesse" nom_y="satisfaction" unite_x=€ ref=K07 kp=FIN-110.C5:utilite titre="À quel prix aurait-elle joué ?"
Perdre $900$ € la fait tomber de $50$ à $40$. Règle $h$, son gain ou sa perte, pour qu'elle **monte** d'autant.
--- apres ---
Le gain doit dépasser la perte. À $1\,000$ € contre $900$, la pièce de son ami ne payait pas assez : son refus se calcule.
:::

:::pont ref=K08 kp=FIN-110.C5:utilite domaine=maths titre="La pente, c'est l'euro de plus"
Un euro de plus change la satisfaction d'environ $u'(x)$ : c'est la pente de la courbe. Tu sais dériver $\sqrt{x}$. Compare Oriane fauchée et Oriane à l'aise.
--- apres ---
Neuf fois plus riche, et l'euro de plus compte trois fois moins pour elle. On compare ici **une** personne à deux moments de sa vie. Les notes de deux personnes, elles, ne se comparent pas.
:::

:::classer ref=K09 kp=FIN-110.C5:prime-risque figure=trois-courbes titre="À chacun sa courbe"
Tu te souviens de Malo, qui lâche le pari pour $1\,000$ € ; de Zélie, pour $1\,500$ ; de Gaspard, qui en réclame $1\,900$. Chacun a sa courbe de satisfaction.
--- apres ---
Courbe qui s'aplatit : perdre fait plus mal que gagner ne fait de bien. La droite compte les euros, rien d'autre. Courbe qui se redresse : le gros lot attire plus que la perte ne retient.
:::

:::carte ref=K10 kp=FIN-110.C5:prime-risque lire=def-concave titre="Le mot juste : concave"
Une courbe **concave** s'aplatit : sa pente diminue quand on avance. Celui qui a cette satisfaction a une **aversion au risque**. Une droite : il est **neutre**, seule la moyenne compte. Une courbe **convexe** se redresse : il a le **goût du risque**.
:::

:::recap refs=K07,P2 kp=FIN-110.C5:utilite titre="Sans regarder"
:::

## Le montant sûr qui fait hésiter {#S3}

:::predire ref=K11 kp=FIN-110.C5:equivalent-certain confiance=oui titre="Le chiffre que l'agence attend"
Un magazine publiera le reportage d'Oriane, ou pas : c'est vraiment pile ou face. Une agence préfère acheter tout de suite, à prix fixe. « Votre prix ? » Annonce trop haut, et elle raccroche.
--- apres ---
$900$ € sûrs valent, pour elle, une chance sur deux d'en toucher $2\,000$. Comment trouver ce nombre sans deviner ? En quatre gestes.
:::

:::exemple ref=K12 kp=FIN-110.C5:equivalent-certain pourquoi_apres=3 titre="Aller en notes, revenir en euros"
Même prix, mais trouvé pas à pas. Oriane possède $1\,600$ €. À pile ou face, elle touchera $2\,000$ € ou rien. Satisfaction : $\sqrt{x}$.
--- etape but="Écrire ce qu'elle possédera" ---
$1\,600 + 2\,000 = 3\,600$ €, ou $1\,600$ €. Toujours la richesse **finale**, pas le gain seul.
--- etape but="Noter chaque richesse" ---
$\sqrt{3\,600} = 60$ et $\sqrt{1\,600} = 40$.
--- etape but="Faire la moyenne des notes" ---
$0{,}5 \times 60 + 0{,}5 \times 40 = 50$.
--- etape but="Revenir en euros" ---
$50^2 = 2\,500$ € en tout. Elle en a déjà $1\,600$ : l'agence doit en offrir au moins $900$.
:::

:::carte ref=K13 kp=FIN-110.C5:equivalent-certain lire=def-ec titre="L'équivalent certain"
La moyenne des satisfactions s'appelle l'**espérance d'utilité**. La richesse sûre qui donne la même satisfaction est l'**équivalent certain**, $EC$ (*certainty equivalent*). Il compte **tout** ce qu'elle possède : $2\,500$ €, pas le seul chèque de $900$ €. Au-dessus de $EC$, elle préfère le sûr. Au-dessous, elle garde le risque.
:::

:::piege ref=K14 kp=FIN-110.C5:equivalent-certain confiance=oui titre="Cherche la ligne fausse"
Un camarade rend une copie propre. Chaque calcul est exact à la calculatrice. Sa conclusion : « le hasard ne coûte rien à personne ».
--- apres ---
La note de la moyenne n'est pas la moyenne des notes. Sur une courbe qui s'aplatit, la première est plus haute que la seconde. C'est dans cet écart qu'un assureur gagne sa vie.
:::

:::estompe ref=K15 kp=FIN-110.C5:equivalent-certain montrer=1 parties=b,c titre="Trois chances sur quatre"
Une autre saison. Oriane finira avec $6\,400$ € trois fois sur quatre, avec $1\,600$ € sinon. Le premier geste est fait. Attention aux poids.
--- etape but="Noter chaque richesse" ---
$\sqrt{6\,400} = 80$ et $\sqrt{1\,600} = 40$.
--- etape but="Moyenne des notes" ---
$0{,}75 \times 80 + 0{,}25 \times 40 = 70$.
--- etape but="Revenir en euros" ---
$70^2 = 4\,900$ €. La richesse moyenne, elle, serait de $5\,200$ €.
:::

:::manipuler modele=fonction famille=logarithme base=3 x=9 x_min=1 x_max=10 x_pas=0.5 niveau=1 compare=affine compare_m=0.25 compare_p=-0.25 nom_a="satisfaction" nom_b="corde" nom_x="richesse" nom_y="note" unite_x=k€ sans=formule masquer=antecedent trace=complet ref=K16 kp=FIN-110.C5:prime-risque titre="La corde et la courbe"
Bastien finira avec $1$ ou $9$ milliers d'euros (k€), à pile ou face. Le « niveau » est sa note moyenne. Glisse jusqu'à ce que sa **courbe** l'atteigne.
--- apres ---
La corde relie les deux issues. Elle atteint le niveau à $5$ k€, la moyenne ; la courbe y arrive dès $3$. Ces $2$ k€ d'écart sont ce que le hasard lui coûte.
:::

:::carte ref=K17 kp=FIN-110.C5:prime-risque lire=def-prime-risque titre="La prime de risque"
**Prime de risque** : l'espérance moins l'équivalent certain, $E - EC$. C'est le plus que l'on accepte d'abandonner **en moyenne** pour que le hasard disparaisse. Courbe qui s'aplatit : elle est positive. Droite : nulle. Courbe qui se redresse : négative, on paierait pour jouer.
:::

:::carte ref=K18 kp=FIN-110.C5:prime-risque figure=corde titre="Où est-elle, sur le dessin ?"
$A$ et $B$ sont les deux issues, à pile ou face. $M$ est le milieu de la corde. $N$ est sur la courbe, à la même hauteur que $M$. $K$ est sur la courbe, juste au-dessus de $M$.
:::

:::piege ref=K20 kp=FIN-110.C5:utilite confiance=oui titre="« Cinquante, ça ne veut rien dire »"
Le client suivant a lu par-dessus ton épaule. « Une satisfaction de $50$ ? Pourquoi pas $5\,000$ ? » Il a raison : la note est inventée. Faut-il tout jeter ?
--- apres ---
On peut changer l'unité et le zéro des notes, comme on passe des degrés Celsius aux Fahrenheit. On ne peut pas courber l'échelle : face au hasard, c'est la **forme** de la courbe qui décide.
:::

:::travail duree=15 titre="Trois personnes, trois nombres"
Pose la question du début à trois personnes : $3\,000$ € à pile ou face, ou une somme sûre. Fais descendre la somme sûre, cent euros par cent euros, jusqu'à ce qu'elles hésitent. Personne ne joue pour de vrai.
--- grille ---
- J'ai noté trois montants, un par personne.
- J'ai calculé pour chacune l'écart entre la moyenne du pari et son montant.
- J'ai dit pour chacune ce que le risque lui fait : il pèse, il indiffère ou il plaît.
- J'ai noté la raison donnée par celle dont le montant est le plus bas.
--- apres ---
L'écart que tu as calculé est une prime de risque, à cent euros près. Tu viens d'en mesurer trois.
:::

:::recap refs=P3,K17 kp=FIN-110.C5:equivalent-certain titre="Sans regarder"
:::

## Le prix de l'assurance {#S4}

:::manipuler modele=frequence famille=pari valeurs=350,-2650 probas=9/10,1/10 graine=32 n=0 n_min=0 n_max=2000 n_pas=20 y_min=-400 y_max=400 unite_x=€ experience="un drone assuré, un an" masquer=esperance ref=K21 kp=FIN-110.C5:assurance titre="Tu fermes boutique ?"
Te voilà assureur. Drones à $3\,000$ €, un sur dix détruit, contrat à $350$ €. Arrête la série avant $300$, puis va à $2\,000$.
--- apres ---
Au début, tu perdais de l'argent. À $2\,000$ contrats, tu gagnes près de $50$ € sur chacun. L'assureur vit **dans** la moyenne, parce qu'il a deux mille drones : c'est la **mutualisation**. Oriane, elle, n'a qu'un sac.
:::

:::carte ref=K22 kp=FIN-110.C5:assurance lire=def-prime-juste titre="Prix de revient, prix affiché"
**Prime juste** (« prime pure » chez les assureurs) : $pL$, la probabilité fois la perte. C'est ce que l'assureur rembourse en moyenne. Il y ajoute un **chargement**, pour ses bureaux et son gain : c'est la **prime chargée**. Beaucoup de contrats sans lien lissent les remboursements ; ils ne paient pas les salaires.
:::

:::estompe ref=K23 kp=FIN-110.C5:assurance montrer=1 parties=b,c,d titre="Le contrat d'Oriane"
Retour au stylo en l'air : $22\,500$ € en tout, dont $12\,500$ € de matériel, une chance sur cinq de tout casser. Satisfaction $\sqrt{x}$. Jusqu'où peut-elle payer ?
--- etape but="Noter les deux richesses" ---
$\sqrt{22\,500} = 150$ et $\sqrt{10\,000} = 100$.
--- etape but="Moyenne des notes, sans assurance" ---
$0{,}8 \times 150 + 0{,}2 \times 100 = 140$.
--- etape but="Revenir en euros" ---
$140^2 = 19\,600$ € : l'équivalent certain de son risque.
--- etape but="Le prix qui la fait hésiter" ---
$22\,500 - 19\,600 = 2\,900$ €.
:::

:::carte ref=K24 kp=FIN-110.C5:assurance lire=def-prime-max figure=zone-accord titre="La place pour s'entendre"
**Prime maximale** : la richesse de départ moins l'équivalent certain. Elle contient la prime juste, que le risque coûte de toute façon, et la prime de risque. Entre la prime juste et la prime maximale, ils peuvent s'entendre : lui gagne en moyenne, elle achète sa tranquillité au-dessous de sa limite.
--- apres ---
Tu as maintenant de quoi trancher pour le contrat à $2\,800$ €. Garde ta réponse pour la fin.
:::

:::piege ref=K25 kp=FIN-110.C5:assurance confiance=oui titre="« Donc elle paiera 400 € »"
L'assureur a suivi tes calculs. Il range son stylo, déçu : « Sa prime de risque est de $400$ €. Je ne lui vendrai rien au-dessus. »
--- apres ---
Deux « primes », deux sens : le prix d'un contrat, et le coût du hasard. Dis toujours l'expression entière, surtout devant quelqu'un qui te teste.
:::

:::carte ref=K19 kp=FIN-110.C5:assurance figure=corde titre="Prouve-le pour toutes les courbes"
Avec des racines carrées, tu peux recalculer chaque fois. Mais c'est vrai de **toute** satisfaction concave : payer la prime juste vaut au moins autant que garder le risque. La preuve tient sur le dessin. Remets-la debout.
--- apres ---
En une ligne : $u(x - pL) \geq (1 - p)\,u(x) + p\,u(x - L)$. À gauche, elle a payé la prime juste ; à droite, elle a gardé le risque.
:::

:::predire ref=K26 kp=FIN-110.C5:quel-risque confiance=oui titre="« Et votre téléphone ? »"
L'assureur glisse un deuxième contrat sur le comptoir. Cette fois, Oriane ne lève même pas le stylo.
--- apres ---
Elle ne regarde pas si l'objet casse souvent. Elle regarde ce que sa vie devient quand il casse. Mesurons à quel point.
:::

:::estompe ref=K27 kp=FIN-110.C5:quel-risque montrer=1 parties=b,c,d figure=petit-ecart titre="Le prix de la peur, au centime"
Mêmes gestes, en tout petit : un téléphone de $500$ €, détruit une fois sur vingt-cinq, pour $22\,500$ € de richesse. Sur le dessin de droite, la corde colle à la courbe. Parie sur la prime de risque, puis calcule.
--- etape but="Équivalent certain" ---
$0{,}96 \times 150 + 0{,}04 \times \sqrt{22\,000} \approx 149{,}93296$ ; au carré, $22\,479{,}89$ €.
--- etape but="Prime maximale" ---
$22\,500 - 22\,479{,}89 = 20{,}11$ €.
--- etape but="Prime juste" ---
$0{,}04 \times 500 = 20$ €.
--- etape but="Prime de risque" ---
$20{,}11 - 20 = 0{,}11$ €. À $45$ €, il n'y a rien à discuter.
:::

:::classer ref=K28 kp=FIN-110.C5:quel-risque titre="Quatre contrats d'un coup"
L'assureur vide son tiroir. Partout, il prend la prime juste plus $10$ %. Inutile de tout calculer : que regardes-tu en premier ?
--- apres ---
Le contrat le plus rare est signé, le plus fréquent est refusé. La fréquence est déjà payée dans la prime juste. C'est surtout la **taille** de la perte qui fait la prime de risque : sur un petit écart, la courbe est presque droite.
:::

:::pont ref=K29 kp=FIN-110.C5:prime-risque domaine=finance titre="Le même calcul, pour une créance"
Quelqu'un doit de l'argent et remboursera bien, ou très bien : pile ou face. Tu peux racheter cette promesse. Combien la paies-tu, au plus ?
--- apres ---
Quand les acheteurs n'aiment pas le risque, un placement risqué se vend **sous** sa moyenne : ce rabais paie le risque supporté. Ce n'est ni un cadeau, ni un signe de qualité. Que reste-t-il de ce risque quand on possède cent créances ? Un autre module y répondra.
:::

:::recap refs=P4,K24,P5 kp=FIN-110.C5:assurance titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K30 kp=FIN-110.C5:prime-risque titre="Quatre cents euros offerts"
Le recruteur pose une pièce sur la table. « Mon pari rapporte $400$ € en moyenne. Votre cliente ne se jette pas dessus. Expliquez-moi. »
:::

:::carte ref=K31 kp=FIN-110.C5:quel-risque titre="Dix ans plus tard"
Les photos d'ours se sont vendues. Oriane revient au guichet avec le même matériel et le même risque. L'assureur ressort son contrat à $2\,800$ €. Elle le lui rend. Il ne comprend pas.
:::

:::carte ref=K33 kp=FIN-110.C5:prime-risque titre="Le client qui paierait pour jouer"
« Et si la satisfaction se redresse au lieu de s'aplatir ? » Le recruteur attend un nombre, puis une phrase.
:::

:::piege ref=K32 kp=FIN-110.C5:utilite confiance=oui titre="Assurée lundi, au casino samedi"
« Une même personne achète une assurance et joue à la roulette. Votre modèle explique l'une. Et l'autre ? » Trouve la phrase qui casse, pas celle qui dérange.
:::

:::carte ref=K34 kp=FIN-110.C5:quel-risque titre="Trois mille camionnettes"
Le directeur d'une société de livraison étale ses factures d'assurance. « On paie pour chaque rayure de portière. C'est prudent, non ? » Réponds avec un nombre.
:::

:::carte ref=K35 kp=FIN-110.C5:assurance titre="Deux clientes, un seul prix"
Fin de journée au guichet. Deux photographes entrent. Pour l'assureur, elles se ressemblent en tout point. Elles, elles savent que non.
--- apres ---
Paravent avait fixé son prix pour un risque moyen. Regarde qui est resté au guichet, et demande-toi ce que ce contrat va lui coûter. Le chapitre suivant commence là.
:::
