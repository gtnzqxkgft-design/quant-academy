## Une phrase dans un contrat {#S1}

:::mission ref=K01 kp=FIN-107.C4:minimum retour=S6 titre="La promesse faite à un autre"
Verrelune attend une réponse pour changer son four. Si ta banque dit oui, tu signes vendredi. En relisant ses papiers, tu tombes sur le contrat de son ancienne banque. Une phrase te fait poser ton stylo.
--- apres ---
Avant de prêter, lis les promesses faites aux autres. Une clause signée chez une banque limite ce que les suivantes peuvent prêter. Et si elle casse, la première peut réclamer son argent, selon le contrat.
:::

:::predire ref=K02 kp=FIN-107.C4:minimum confiance=oui titre="Elle n'a rien fait de mal"
Quittons la verrerie pour le bord de mer. Embruns possède une quarantaine d'hôtels. Elle n'a pas emprunté un euro de plus, et elle n'a jamais payé en retard.
--- apres ---
Rien n'a bougé du côté de la dette. C'est l'autre moitié du calcul qui a glissé. Une saison ratée suffit à rendre fausse une promesse tenue la veille.
:::

:::carte ref=K03 kp=FIN-107.C4:suite lire=def-clause titre="Payer ne suffit pas"
Une **clause bancaire** (*covenant*) est un engagement écrit dans le contrat de prêt. Celle d'Embruns fixe la limite d'un **ratio**, une division entre deux montants, et le contrat dit quand on la vérifie. Elle s'ajoute au devoir de payer, elle ne le remplace pas.
:::

:::predire ref=K04 kp=FIN-107.C4:minimum titre="Jusqu'où peut-elle glisser ?"
Reviens au jour de la signature : $100$ M€ d'EBITDA, le résultat avant intérêts, impôt et amortissements. La dette ne bougera pas avant des années. Cherche le bord.
--- apres ---
À $90$ pile, la promesse tient encore : la dette **ne dépasse pas** le plafond. Un euro plus bas, elle casse. Tu viens de trouver l'**EBITDA minimal**.
:::

:::carte ref=K05 kp=FIN-107.C4:minimum lire=prop-minimum titre="Traduire des « fois » en millions"
Un banquier parle en « fois », un directeur d'hôtel compte en millions. Pour passer de l'un à l'autre : **EBITDA minimal = dette / plafond**. Si la dette vaut au plus plafond × EBITDA, alors l'EBITDA vaut au moins dette / plafond. Essaie sur une autre chaîne.
:::

:::piege ref=K06 kp=FIN-107.C4:minimum confiance=oui titre="« Un chiffre plus bas, c'est plus prudent »"
Même jour, une heure plus tôt : rien n'est encore signé. Tu conseilles Embruns, pas la banque. Le banquier pousse vers toi une nouvelle version du contrat, avec un sourire.
--- apres ---
Plus le plafond est bas, plus tôt la banque est prévenue. « Prudent », oui, mais pour elle. L'emprunteur, lui, négocie de la place.
:::

## Ce que l'EBITDA peut perdre {#S2}

:::predire ref=K07 kp=FIN-107.C4:marge-restante titre="Une demi-fois d'écart"
La directrice financière d'Embruns te rassure : « Nous sommes à $4{,}5$ fois, le plafond est à $5$. Une demi-fois d'écart, nous dormons bien. » Traduis sa phrase en chambres vides.
--- apres ---
De $70$ chambres pleines sur $100$ à $62$ : une saison médiocre y suffit. « Une demi-fois » n'effrayait personne. Huit points de remplissage, un directeur d'hôtel voit très bien à quoi cela ressemble.
:::

:::carte ref=K08 kp=FIN-107.C4:marge-restante lire=def-marge figure=marge-restante titre="Quatre chaînes au bord de l'eau"
**Marge restante** (*headroom*) : la part de l'EBITDA que l'on peut perdre avant de casser la clause. Embruns peut perdre $10$ sur $100$, soit $10$ %. Raccourci : $1 - \text{ratio} / \text{plafond}$, ici $1 - 4{,}5 / 5$. Voici ses quatre concurrentes.
:::

:::exemple ref=K09 kp=FIN-107.C4:marge-restante pourquoi_apres=3 titre="Les Pins, du contrat au pourcentage"
Une chaîne de campings (exemple fictif), en M€. Dette $360$, plafond $4{,}5$ fois l'EBITDA, EBITDA $96$.
--- etape but="Inverser la promesse : le plus petit EBITDA permis" ---
$360 / 4{,}5 = 80$ M€.
--- etape but="Soustraire : ce qu'elle peut perdre" ---
$96 - 80 = 16$ M€.
--- etape but="Transformer ces 16 millions en pourcentage" ---
$16 / 96 \approx 16{,}7$ %.
:::

:::estompe ref=K10 kp=FIN-107.C4:marge-restante montrer=1 parties=b,c titre="Une station thermale, à trous"
Même chemin, autre métier. Le premier geste est fait.
--- etape but="Inverser" ---
$180 / 4{,}5 = 40$ M€.
--- etape but="Soustraire" ---
$50 - 40 = 10$ M€.
--- etape but="Rapporter" ---
$10 / 50 = 20$ %.
:::

:::carte ref=K11 kp=FIN-107.C4:marge-restante titre="À toi, du contrat au pourcentage"
Inverser, soustraire, rapporter. Le dernier nombre est celui que tu écrirais dans un dossier de prêt.
:::

:::manipuler ref=K12 kp=FIN-107.C4:marge-restante modele=fonction famille=affine m=3 m_min=3 m_max=6 m_pas=0.5 p=0 niveau=240 x_min=0 x_max=100 nom_x="EBITDA" nom_y="dette permise" unite_x=M€ unite_y=M€ sans=racines,formule titre="Choisir son plafond avant de signer"
Le curseur « pente » est le plafond, la ligne « niveau » est la dette. Au point de croisement, tu lis l'EBITDA minimal. Amène-le où la chaîne veut encore tenir.
--- apres ---
On part de la mauvaise année que l'on veut pouvoir traverser, et le plafond en découle. Dans l'autre sens, on signe un chiffre rond et on croise les doigts.
:::

:::piege ref=K13 kp=FIN-107.C4:marge-restante confiance=oui titre="Dix d'un côté, et de l'autre ?"
Un plafond casse par deux chemins : l'EBITDA qui baisse, ou la dette qui monte. On connaît la longueur du premier.
--- apres ---
$10$ sur $100$ d'un côté, $50$ sur $450$ de l'autre : le même mur, deux distances. Quand on t'annonce une marge, demande : en pourcentage de quoi ?
:::

:::recap refs=K05,P2 kp=FIN-107.C4:marge-restante titre="Deux contrats, sans regarder"
:::

## Une deuxième promesse {#S3}

:::predire ref=K14 kp=FIN-107.C4:plancher confiance=oui titre="Laquelle casse la première ?"
Page suivante du contrat d'Embruns : une autre promesse, sur les intérêts cette fois. Le même EBITDA doit tenir les deux.
--- apres ---
Pars de $100$ et descends : tu rencontres $90$ avant $72$. La promesse la plus serrée est la première que l'on croise en descendant. Mais garde l'autre à l'œil : si les intérêts montent, son seuil monte aussi.
:::

:::classer ref=K15 kp=FIN-107.C4:plancher titre="Au plus, ou au moins ?"
Un **plafond** promet « au plus ». Un **plancher** promet « au moins ». Les vrais contrats ne disent ni l'un ni l'autre aussi clairement. Range ces cinq phrases.
--- apres ---
Méfie-toi du « ne pas » : « ne dépasse pas » est un plafond, « ne descend pas sous » est un plancher. Demande-toi de quel côté se trouve le danger.
:::

:::carte ref=K16 kp=FIN-107.C4:plancher lire=def-plancher figure=deux-seuils titre="À toi : un plancher"
Avec un plancher, on multiplie : **EBITDA minimal = plancher × intérêts**. Chez Embruns, les intérêts valent $36$ et le plancher est à $2$ : c'est le seuil du bas. Quand un contrat a deux clauses, retiens le seuil le plus haut.
:::

:::recap refs=K11,P1 kp=FIN-107.C4:plancher titre="Retour au plafond, sans regarder"
:::

## Quatre trimestres, une fenêtre {#S4}

:::predire ref=K17 kp=FIN-107.C4:douze-mois confiance=oui titre="Un hôtel en mars"
Fin mars 2026 : première vérification. Les plages sont vides, trois hôtels sur quatre sont fermés. Le contrat dit « la dette ne dépasse pas $5$ fois l'EBITDA ». Oui, mais lequel ?
--- apres ---
Avec un seul trimestre, la banque paniquerait chaque hiver et s'endormirait chaque été. Une année entière contient un hiver, un été, et rien en double. Ici : $450 / 94 \approx 4{,}79$ fois. La clause tient.
:::

:::carte ref=K18 kp=FIN-107.C4:douze-mois lire=def-douze-mois figure=fenetre-douze-mois titre="Une fenêtre qui glisse"
Beaucoup de contrats prennent les **douze derniers mois** (*last twelve months*, LTM). À chaque vérification, la fenêtre avance d'un trimestre : le plus ancien sort, le nouveau entre. La voici fin mars. Fais-la glisser de tête jusqu'à fin juin.
:::

:::estompe ref=K19 kp=FIN-107.C4:douze-mois montrer=1 titre="Un printemps sous les algues"
Au printemps 2026, des algues couvrent les plages et les clients annulent. Trois mois à $22$, au lieu de $30$ l'année d'avant. Fin juin, la banque refait son calcul.
--- etape but="Sortir le vieux printemps du total de fin mars" ---
$94 - 30 = 64$ M€.
--- etape but="Faire entrer le nouveau" ---
$64 + 22 = 86$ M€.
--- etape but="Refaire le rapport" ---
$450 / 86 \approx 5{,}23$ fois.
--- etape but="Relire la promesse" ---
$5{,}23$ dépasse $5$ : la clause est cassée.
:::

:::piege ref=K20 kp=FIN-107.C4:douze-mois confiance=oui titre="« Le plus bel été de notre histoire »"
Octobre 2026. Le directeur d'Embruns t'appelle, ravi : $48$ M€ entre juillet et septembre, contre $45$ l'été d'avant. « Cette fois, la clause est sauvée ! » Vérifie avant de répondre.
--- apres ---
Sur un an, l'été a gagné $3$, mais l'hiver avait perdu $6$ et le printemps $8$. Ce qui compte n'est pas le trimestre lui-même, c'est l'écart avec celui qu'il remplace. Et le printemps des algues pèsera dans la somme jusqu'en mars 2027.
:::

:::pont ref=K21 kp=FIN-107.C4:douze-mois domaine=physique titre="Effacer la marée"
Un hôtel de plage monte et descend comme une marée, mais avec une période d'un an. Pour effacer une oscillation, un physicien additionne son signal sur une période **entière**. Que se passe-t-il si un banquier pressé n'en prend que la moitié ?
--- apres ---
Et six mois plus tard, il lirait $50$. La chaîne gagne pourtant $100$ par an, tous les ans. Une fenêtre trop courte invente des crises et des miracles.
:::

:::recap refs=K22,K16 kp=FIN-107.C4:douze-mois titre="Une fenêtre et un plancher, sans regarder"
:::

## Le téléphone sonne {#S5}

:::predire ref=K23 kp=FIN-107.C4:suite confiance=oui titre="Elle a tout payé"
Retour à la fin de juin 2026 : $5{,}23$ fois, pour un plafond de $5$. Embruns n'a jamais payé en retard, pas d'un seul jour. À la banque, le téléphone sonne : c'est la directrice financière d'Embruns, et la nouvelle n'est pas bonne.
--- apres ---
C'est un **droit**, pas une obligation. Souvent, la banque préfère parler d'abord. Reste à savoir ce qui se dit, et combien cela coûte.
:::

:::carte ref=K24 kp=FIN-107.C4:suite lire=def-suite titre="Autour de la table"
La banque peut accepter, par écrit, de ne pas se servir de son droit : c'est une **renonciation** (*waiver*). Elle la fait payer : des frais, un taux plus haut, un plafond revu. Sans accord, elle peut exiger le **remboursement anticipé**, selon le contrat.
:::

:::classer ref=K25 kp=FIN-107.C4:suite titre="En retard, ou hors des clous ?"
Quatre moments dans la vie d'Embruns. Deux questions chaque fois : l'argent est-il arrivé à la bonne date ? Le ratio respecte-t-il le plafond ?
--- apres ---
Un retard de paiement se voit sur un compte en banque. Une clause cassée se voit dans un calcul, parfois des mois avant que l'argent ne manque. C'est une alarme : elle est faite pour sonner tôt.
:::

:::estompe ref=K26 kp=FIN-107.C4:suite montrer=1 parties=b,c titre="Le prix d'un pardon"
En juillet, la banque accepte de renoncer. Elle demande des frais, une seule fois, et un taux relevé d'un point : $1$ % de la dette, en plus, chaque année.
--- etape but="Les frais, une seule fois" ---
$0{,}5\ \% \times 450 = 2{,}25$ M€.
--- etape but="Le point de taux, sur un an" ---
$1\ \% \times 450 = 4{,}5$ M€.
--- etape but="La première année, les deux ensemble" ---
$2{,}25 + 4{,}5 = 6{,}75$ M€.
--- apres ---
À $1{,}25$ M€ le point de remplissage, ce pardon coûte plus de cinq points. Voilà pourquoi on négocie son plafond avant de signer, pas après.
:::

:::pont ref=K27 kp=FIN-107.C4:suite domaine=finance titre="Le domino"
Tu te souviens de Verrelune ? Imagine que tu signes quand même tes $600$ k€ vendredi. Sa dette passe à $2{,}08$ fois son EBITDA. À son ancienne banque, elle avait promis $2{,}0$.
--- apres ---
Elle payait tout à la bonne date. C'est **ta** signature qui l'aurait mise à terre, et toi avec : une société à court d'argent ne rembourse personne. Avant de prêter, lis les contrats des autres.
:::

:::travail duree=25 titre="Une vraie clause, dans un vrai rapport"
Ouvre le rapport annuel d'une société cotée qui a des dettes, au choix. Cherche « covenant » ou « ratio » dans les notes sur les emprunts. Relève une clause et calcule sa marge restante à la date du rapport.
--- grille ---
- J'ai recopié la limite et sa définition : dette brute ou nette, quel EBITDA.
- J'ai noté le ratio publié, sa date et la page.
- J'ai calculé la marge restante, en pourcentage.
- J'ai écrit une phrase sur ce qui pourrait faire casser cette clause.
--- apres ---
Pas de clause dans ton rapport ? C'est une information : certaines sociétés empruntent sans en promettre. Essaie avec une autre.
:::

:::recap refs=K28,K05 kp=FIN-107.C4:suite titre="Un pardon et un vieux plafond, sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K29 kp=FIN-107.C4:plancher titre="Deux clauses, un seul chiffre"
L'examinateur pose son stylo : « Deux promesses dans le même contrat. Dites-moi, en un seul pourcentage, à quelle distance se trouve la première casse. »
:::

:::carte ref=K30 kp=FIN-107.C4:suite titre="Un mois pour revenir"
« L'EBITDA ne remontera pas en un mois. La dette, elle, peut descendre en un jour. De quel montant est le chèque ? »
:::

:::carte ref=K31 kp=FIN-107.C4:suite titre="Une arme que l'on ne tire pas"
« Si votre banque renonce presque chaque fois, à quoi bon écrire la clause ? » Commence par le compte, la réponse viendra toute seule.
:::

:::carte ref=K32 kp=FIN-107.C4:douze-mois titre="Le coup de fil d'octobre"
Aujourd'hui, tout est en règle. Puis tu fais glisser la fenêtre d'un trimestre, et tu vois la suite. Il faut appeler la dirigeante. Pour lui dire quoi ?
:::

:::carte ref=K33 kp=FIN-107.C4:marge-restante titre="Une ligne pour Verrelune"
Tu voudrais prêter les $600$ k€ que Verrelune demande. Tu as lu l'ancien contrat jusqu'au bout : il n'interdit pas de te donner le four en garantie. Reste son plafond, à relever de $2{,}0$ à $2{,}5$. Vérifie que cela laisserait de la place, puis écris ta condition.
--- apres ---
Reste la question de vendredi, celle du premier écran. Cette fois, tu as tout pour y répondre.
:::
