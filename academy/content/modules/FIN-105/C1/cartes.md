## Une somme, deux dates {#S1}

:::mission ref=K01 kp=FIN-105.C1:dates retour=S5 titre="Six millions au lieu de trois ?"
Tess arrête sa carrière de handballeuse. Tu viens d'entrer chez son agent, et elle veut ton avis avant de signer quoi que ce soit. Sur la table, la lettre du club : plus du double, à condition de patienter. Réponds au jugé, puis indique ta confiance.
--- apres ---
Deux sommes à des dates différentes ne s'additionnent pas et ne se comparent pas. On les ramène d'abord au même jour ; ensuite seulement, on lit laquelle est la plus grande.
:::

:::predire ref=K02 kp=FIN-105.C1:voyage titre="On retire tes 5 %"
Premier dossier, tout petit. Le directeur sportif du club de Querlande est aimable et pressé : il veut solder une prime avant ce soir. Son calcul tient en une phrase.
--- apres ---
Les $5$ % qu'il retire portent sur $1\,000$ €. Ceux que Tess gagnerait portent sur la somme placée, qui est plus petite. Même pourcentage, pas la même base : il manque donc quelques euros.
:::

:::carte ref=K03 kp=FIN-105.C1:voyage titre="Alors, quelle somme fallait-il dire ?"
L'offre juste existe. C'est la somme qui, placée ce soir, redonne **exactement** la prime dans un an. Avancer d'un an, tu sais faire : à $5$ %, on multiplie par $1{,}05$. Ici, on connaît l'arrivée et on cherche le départ.
:::

:::manipuler modele=fonction famille=exponentielle u0=40000 taux=0.05 x=0 x_min=-20 x_max=4 x_pas=1 niveau=20000 nom_x="années après la prime" unite_x=ans unite_y=€ sans=formule masquer=antecedent ref=K04 kp=FIN-105.C1:voyage titre="Recule, année par année"
Zéro, c'est le jour où la prime est versée. Vers la gauche, tu recules dans le temps : $-6$ veut dire six ans avant. Fais glisser, et regarde ce qu'elle perd à chaque pas.
--- apres ---
Personne n'a touché à cette prime, et pourtant elle fond. C'est le prix de l'attente : plus l'argent est loin, moins il en faut ce soir pour le fabriquer.
:::

:::carte ref=K05 kp=FIN-105.C1:voyage lire=def-voyage figure=frise-temps titre="Deux sens, deux mots"
Avancer dans le temps, c'est **capitaliser**. Reculer, c'est **actualiser** : on divise, une fois par année. La valeur future $V_n$ donne la **valeur actuelle** $V_0 = \dfrac{V_n}{(1 + r)^n}$. Le taux $r$ s'écrit en décimal : $0{,}05$ pour $5$ %.
:::

:::predire ref=K06 kp=FIN-105.C1:meme-date titre="Trois offres sur la table"
Une même prime, trois façons de la payer. Le club sourit : « prenez celle que vous voulez ». Est-ce un cadeau, ou un test ? Choisis au jugé, sans calculer.
--- apres ---
Moins de deux cents euros séparent la meilleure de la moins bonne. À l'œil, personne ne peut trancher. Avec la bonne méthode, il faut trois lignes.
:::

:::estompe ref=K07 kp=FIN-105.C1:meme-date montrer=1 parties=b,c,d titre="Un seul jour pour tout le monde"
Choisis un jour, et amène-y chaque versement. Prenons aujourd'hui. L'offre A y est déjà. Le premier voyage est fait.
--- etape but="L'offre B, vue d'aujourd'hui" ---
$\dfrac{44\,000}{1{,}05^2} = 39\,909$ €.
--- etape but="L'offre C : son second versement" ---
$\dfrac{23\,000}{1{,}05^3} = 19\,868$ €.
--- etape but="L'offre C entière" ---
$20\,000 + 19\,868 = 39\,868$ €.
--- etape but="Et si l'on compare dans trois ans ?" ---
$46\,305$, puis $46\,200$, puis $46\,152{,}50$ € : même ordre.
:::

:::carte ref=K08 kp=FIN-105.C1:meme-date lire=def-meme-date titre="Deux dates, deux monnaies"
Tu n'additionnes pas des euros et des yens. Un euro de ce soir et un euro de plus tard sont aussi deux **monnaies**, et le taux sert de taux de change. On convertit d'abord, on additionne ensuite.
:::

:::piege ref=K09 kp=FIN-105.C1:meme-date confiance=oui titre="La banque rappelle"
Le club n'a rien changé à ses trois offres. C'est la banque de Tess qui téléphone : son placement rapportera moins que prévu.
--- apres ---
Changer de date garde le classement. Changer de taux peut le retourner. Quand l'argent rapporte peu, attendre coûte peu, et les offres lointaines redeviennent belles. Garde cela en tête pour la lettre du club.
:::

:::recap refs=P1,K05 kp=FIN-105.C1:meme-date titre="Sans regarder"
:::

## Une file de paiements {#S2}

:::predire ref=K10 kp=FIN-105.C1:rente titre="Vingt ans de chaussures"
Volcane fabrique des chaussures et veut le visage de Tess sur ses boîtes. Tess préférerait tout toucher ce soir. Quelqu'un est prêt à lui racheter son contrat. À quel prix ?
--- apres ---
Vingt divisions et une addition donneraient le prix exact. C'est long, et la lettre du club compte vingt-cinq versements. Il existe un raccourci, et tu vas le trouver toi-même.
:::

:::estompe ref=K11 kp=FIN-105.C1:rente figure=file-decalee montrer=1 parties=b,c,d titre="Décaler pour tout effacer"
L'astuce : imaginer la même file payée un an plus tôt, et poser les deux l'une sous l'autre. Chaque barre est un versement. Regarde d'abord la figure.
--- etape but="La file avancée d'un an" ---
Chaque versement attend un an de moins. La file avancée vaut $1{,}04 \times V$.
--- etape but="Soustraire les deux files" ---
Dix-neuf versements s'effacent. Il reste le premier d'en haut et le dernier d'en bas.
--- etape but="Le dernier versement, vu d'aujourd'hui" ---
$\dfrac{1\,000}{1{,}04^{20}} = 456{,}39$ €.
--- etape but="Isoler V" ---
$0{,}04 \times V = 543{,}61$, donc $V = 13\,590$ €.
:::

:::carte ref=K12 kp=FIN-105.C1:rente lire=def-rente titre="Un seul nombre pour toute la file"
Une **rente** est une file de versements réguliers. Pour $1$ € par an pendant $n$ ans, le premier dans un an, elle vaut $A_n = \dfrac{1 - (1 + r)^{-n}}{r}$, le **facteur de rente**. Pour $C$ € par an, multiplie : $V = C \times A_n$.
:::

:::piege ref=K13 kp=FIN-105.C1:rente confiance=oui titre="Deux fois plus long"
Volcane propose de prolonger : quarante ans au lieu de vingt. « Deux fois plus long, donc deux fois plus cher », dit son avocat.
--- apres ---
Les versements les plus lointains ne pèsent presque rien. Une très longue promesse fait beaucoup de bruit, et peu de valeur en plus.
:::

:::predire ref=K14 kp=FIN-105.C1:dates titre="Cinq primes, après les travaux"
Un tournoi promet cinq primes à Tess, mais seulement quand son stade sera reconstruit. Tu appliques la formule. Le résultat est juste. Est-ce pour autant le prix d'aujourd'hui ?
--- apres ---
Un versement déplacé d'une seule année, et le prix bouge de $4$ %. Sur un contrat à plusieurs millions, cela fait cher l'erreur. Il faut donc savoir **où** la formule pose sa valeur.
:::

:::carte ref=K15 kp=FIN-105.C1:dates lire=def-avant figure=un-an-avant titre="Où la valeur se pose"
$C \times A_n$ ne sait pas quel jour on est. La formule pose la valeur **une période avant le premier versement**, où qu'il soit. Cherche ce versement sur la frise, recule d'un cran : la valeur est là. Ensuite, elle voyage.
:::

:::exemple ref=K16 kp=FIN-105.C1:dates pourquoi_apres=1 titre="Un contrat qui se fait attendre"
Une chaîne de télévision paiera Tess $30\,000$ € par an, six fois, le premier versement dans cinq ans. Taux : $4$ % par an (exemple fictif). Deux gestes.
--- etape but="Appliquer la formule" ---
$30\,000 \times A_6 = 30\,000 \times 5{,}2421 = 157\,264$ €.
--- etape but="Ramener la valeur à aujourd'hui" ---
$\dfrac{157\,264}{1{,}04^4} = 134\,430$ €, au lieu de $180\,000$ € promis.
:::

:::carte ref=K17 kp=FIN-105.C1:dates titre="À toi : la formule, puis le voyage"
Avant de toucher la calculatrice, dis à voix haute la date où tombe la valeur. C'est là que se perdent les points, pas dans le calcul.
:::

:::piege ref=K18 kp=FIN-105.C1:dates confiance=oui titre="La première, ce soir"
Le tournoi change d'avis : plus de travaux, plus d'attente. Tess négocie bien, et la première prime tombe dès la signature.
--- apres ---
Loyers et abonnements se paient ainsi, d'avance. Les tableurs ont une option exprès. L'oublier décale tout le contrat d'une année.
:::

:::estompe ref=K19 kp=FIN-105.C1:dates montrer=1 parties=b,c titre="Et à la fin, combien ?"
Tess retourne la situation : cette fois, c'est elle qui met de l'argent de côté, chaque année. Combien aura-t-elle au bout ? Commence par ce que tu sais faire.
--- etape but="La file, vue d'aujourd'hui" ---
$6\,000 \times A_{10} = 48\,665$ €.
--- etape but="La même valeur, au dernier versement" ---
$48\,665 \times 1{,}04^{10} = 72\,037$ €.
--- etape but="La part des intérêts" ---
$72\,037 - 60\,000 = 12\,037$ €.
:::

:::recap refs=K08,P2 kp=FIN-105.C1:dates titre="Sans regarder"
:::

## Sans fin, ou de plus en plus {#S3}

:::predire ref=K20 kp=FIN-105.C1:croissante titre="Quatre-vingt-dix-neuf ans, ou toujours"
Tess possède un terrain que le stade veut louer. Deux baux possibles : l'un dure $99$ ans, l'autre ne finit jamais. Son frère insiste pour l'éternité. A-t-il raison d'insister ?
--- apres ---
Rappel : une rente sans fin vaut $\dfrac{C}{r}$, car ce capital produit $C$ € d'intérêts par an sans s'épuiser. Vue d'ici, l'éternité tient presque entière dans le premier siècle.
:::

:::manipuler modele=limite u="50*(1-1.05^(-n))/0.05" limite=1000 epsilon=100 epsilon_crans=50,100,200 rang=1 rang_min=1 rang_max=100 rang_pas=1 n_max=120 y_min=0 y_max=1100 unite_y=k€ sans=formule ref=K21 kp=FIN-105.C1:croissante titre="À partir de quand est-ce presque toujours ?"
Chaque point est la valeur d'un bail de $n$ ans, en k€. Ils montent vers $1\,000$, la valeur du bail sans fin. Choisis l'écart que tu acceptes, puis cherche la première durée qui convient.
--- apres ---
Une très longue file se remplace donc par une file sans fin : l'erreur est petite, et le calcul tient en une division. Les financiers s'en servent souvent.
:::

:::predire ref=K22 kp=FIN-105.C1:croissante titre="Le dernier sera le meilleur"
Un club étranger veut Tess comme entraîneuse, avec un salaire en hausse chaque année. « Le dernier sera votre meilleur salaire », promet le président.
--- apres ---
Le plus gros salaire n'est pas celui qui vaut le plus. Deux forces tirent en sens contraire, la hausse et l'attente. Reste à les mettre dans un seul nombre.
:::

:::estompe ref=K23 kp=FIN-105.C1:croissante montrer=1 parties=b,c titre="Le même rapport, quatre fois"
Cinq salaires, cinq dates. Vus d'aujourd'hui, on passe de l'un au suivant par une seule multiplication, toujours la même.
--- etape but="Le premier salaire, vu d'aujourd'hui" ---
$\dfrac{120}{1{,}05} = 114{,}29$ k€.
--- etape but="D'un salaire au suivant" ---
$\dfrac{1{,}03}{1{,}05} = 0{,}981$ : la hausse en haut, l'attente en bas.
--- etape but="Les cinq ensemble" ---
Une somme géométrique de cinq termes : $550{,}1$ k€.
:::

:::carte ref=K24 kp=FIN-105.C1:croissante lire=prop-croissante titre="La rente qui grandit"
Premier versement $C$ dans un an, puis une hausse $g$ chaque année. Si $r \neq g$ : $V = C \times \dfrac{1 - \left(\frac{1 + g}{1 + r}\right)^n}{r - g}$. Vérifie sur $g = 0$ : on retrouve la rente ordinaire.
:::

:::piege ref=K25 kp=FIN-105.C1:croissante confiance=oui titre="La calculatrice affiche « erreur »"
Un autre club propose une hausse exactement égale au taux. Tu tapes la formule, et la machine refuse. Le contrat, lui, existe bel et bien.
--- apres ---
Une formule qui casse ne veut pas dire une valeur qui n'existe pas. Et si la hausse dépasse le taux ? Sur une durée finie, la formule remarche. Sans fin, c'est une autre histoire : elle viendra avec les actions.
:::

## Quel taux, combien de temps ? {#S4}

:::predire ref=K26 kp=FIN-105.C1:taux-equivalent titre="Quatre étiquettes de prix"
Tess veut acheter un petit appartement. Quatre prêteurs, quatre étiquettes : l'un parle au mois, l'autre au trimestre. Le plus petit chiffre est-il le meilleur prix ?
--- apres ---
Un taux sans sa durée ne veut rien dire. Quand un vendeur annonce un petit pourcentage, la première question à poser est : « par quoi ? »
:::

:::carte ref=K27 kp=FIN-105.C1:taux-equivalent lire=def-taux-equivalent titre="De l'année au mois"
Douze mois à la suite doivent redonner l'année entière : $(1 + r_m)^{12} = 1 + r$. Une puissance se défait par une racine : $r_m = (1 + r)^{1/12} - 1$. C'est le **taux équivalent** pour un mois.
:::

:::piege ref=K28 kp=FIN-105.C1:taux-equivalent confiance=oui titre="Volcane paiera tous les mois"
La marque change d'avis : plus de gros versement annuel, un virement chaque mois. La formule de la rente reste la même. Ce que tu mets dedans, non.
--- apres ---
Une règle : le taux et les versements parlent de la **même période**. Certains contrats divisent simplement le taux annuel par douze ; c'est alors écrit. Sans cette mention, ici, on prend le taux équivalent.
:::

:::predire ref=K29 kp=FIN-105.C1:duree titre="Il manque cent mille euros"
Tess rêve d'ouvrir une salle de sport. Il lui manque $100\,000$ €. Elle n'ajoutera rien à son placement : elle attend. Combien de temps ?
--- apres ---
Partager la hausse par le taux donne une durée trop longue, car les intérêts travaillent aussi. L'inconnue est dans l'exposant. Tu as déjà un outil pour l'en faire descendre.
:::

:::exemple ref=K30 kp=FIN-105.C1:duree pourquoi_apres=2 titre="Attraper l'exposant"
On cherche $n$ : $300\,000$ € à $5$ % par an, pour arriver à $400\,000$ € (exemple fictif).
--- etape but="Écrire l'égalité" ---
$300\,000 \times 1{,}05^n = 400\,000$, donc $1{,}05^n = \dfrac{4}{3}$.
--- etape but="Prendre le logarithme" ---
$n = \dfrac{\ln(4/3)}{\ln(1{,}05)} = 5{,}9$ ans.
--- etape but="Relire la question" ---
Après cinq ans : $382\,884$ €. Après six : $402\,029$ €.
:::

:::carte ref=K31 kp=FIN-105.C1:duree titre="À toi : le taux caché"
« Maintenant ou plus tard ? » Toute offre de ce genre cache un taux. Si ton argent rapporte plus que lui, prends la somme maintenant. S'il rapporte moins, attends. Encore faut-il le faire sortir.
:::

:::estompe ref=K32 kp=FIN-105.C1:duree montrer=1 parties=b,c titre="Vivre sur sa cagnotte"
Tess a vendu son terrain. Elle place l'argent et prélève la même somme chaque année, jusqu'au dernier euro. Vue de la banque, c'est une rente comme les autres.
--- etape but="La cagnotte est le prix d'une rente" ---
$30\,000 \times A_n = 500\,000$, donc $A_n = 16{,}667$.
--- etape but="Isoler la puissance" ---
$1{,}04^{-n} = 1 - 0{,}04 \times 16{,}667 = 0{,}333$.
--- etape but="Trouver n" ---
$n = \dfrac{\ln 3}{\ln 1{,}04} = 28{,}01$, donc $28$ retraits.
:::

:::piege ref=K33 kp=FIN-105.C1:duree confiance=oui titre="Elle retire un peu moins"
Prudente, Tess baisse son retrait annuel. Tu refais le calcul, et cette fois la calculatrice refuse de répondre.
--- apres ---
Un calcul sans solution peut cacher une bonne nouvelle. Retire moins que les intérêts, et l'argent grandit. Retire plus, et il finira par manquer. La frontière tient dans une multiplication : taux fois capital.
:::

:::recap refs=K17,K24,K31 kp=FIN-105.C1:duree titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K34 kp=FIN-105.C1:dates titre="Retour à la lettre du club"
Trois gestes : une formule, une date, un voyage. Réponds à Tess comme à un jury : un nombre d'abord, une phrase ensuite. Compare avec ce que tu avais répondu au jugé.
:::

:::carte ref=K35 kp=FIN-105.C1:rente titre="Dix paiements faits, dix à faire"
« J'ai remboursé la moitié de mon prêt », annonce Tess. Avant de calculer, demande-toi ce que la banque attend encore, et ce que cela vaut ce soir.
:::

:::carte ref=K36 kp=FIN-105.C1:taux-equivalent titre="Mille euros par mois, à vie"
Personne ne connaît la durée de ce contrat. On te demande pourtant un avis sur son prix. Commence par le cas le plus long possible.
:::

:::carte ref=K37 kp=FIN-105.C1:taux-equivalent titre="Seulement 5 % de plus"
Le vendeur du vélo de Tess est sincère : il ne sait pas quel taux il pratique. C'est la question la plus difficile du chapitre. Montre-lui.
--- apres ---
Tu sais donner un prix à une file de paiements. Une obligation n'est rien d'autre : de petits versements réguliers, puis une grosse somme à la fin. Tu sais donc presque déjà la valoriser. C'est le prochain chapitre.
:::
