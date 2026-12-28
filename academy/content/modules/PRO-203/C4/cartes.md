## Un mois ne se tient pas tranquille {#S1}

:::mission ref=K01 kp=PRO-203.C4:bande retour=S6 titre="+ 30 % de pannes : tu signes la rupture ?"
Lundi, 18 heures. Le directeur du parc a déjà le stylo en main. Il veut un oui ou un non.
--- apres ---
Avec cette moyenne, le hasard seul promène un mois entre $11$ et $29$ pannes. Un mois à $26$ ou plus tombe une fois sur neuf environ, sans que rien n'ait changé. Demande donc d'abord : « et si je me trompais, de combien ? » Ici, la réponse valait $40\,000$ €.
:::

:::predire ref=K02 kp=PRO-203.C4:bande confiance=oui figure=deux-feuilles titre="Un stagiaire a triché"
Il devait recopier le relevé des pannes. Il a perdu le carnet et inventé douze nombres. Le directeur a les deux feuilles sous les yeux et n'y voit rien.
--- apres ---
Quand on invente du hasard, on le fait trop sage. Le vrai saute. Reste à savoir **de combien** il a le droit de sauter.
:::

:::manipuler modele=loi famille=binomiale ref=K03 kp=PRO-203.C4:bande titre="Jusqu'où le hasard va tout seul" n=100 p=0.2 seuil=20 seuil_min=18 seuil_max=34 seuil_pas=1 cote=droite nom_x="jours avec panne"
Un vieux manège cale un jour sur cinq. Pousse le seuil vers la droite et surveille la probabilité d'en compter au moins autant. Arrête-toi dès qu'elle passe sous $5$ %.
--- apres ---
Tu viens de tracer une frontière : le centre, plus deux écarts-types. En deçà, le hasard suffit. Au-delà, il suffit rarement.
:::

:::estompe ref=K04 kp=PRO-203.C4:bande montrer=1 parties=b,c titre="Le raccourci qui tient sur une serviette"
En réunion, tu n'auras ni $n$ ni $p$. Tu auras un seul nombre : la moyenne. Voyons si elle suffit.
--- etape but="Combien de pannes attendues ?" ---
$600$ journées de manège, une panne sur $30$ : $600 \times \frac{1}{30} = 20$ par mois.
--- etape but="L'écart-type exact" ---
$\sqrt{np(1-p)} = \sqrt{20 \times \frac{29}{30}} \approx 4{,}40$.
--- etape but="Le raccourci" ---
$1 - p$ vaut presque $1$ : on l'oublie. Il reste $\sqrt{20} \approx 4{,}47$. La moyenne suffit.
:::

:::carte ref=K05 kp=PRO-203.C4:bande lire=def-bande figure=bande titre="La bande du hasard habituel"
Pour un nombre d'événements **rares et sans lien** entre eux :
$$\text{écart-type} \approx \sqrt{\text{moyenne}}.$$
La **bande du hasard habituel** va de la moyenne moins **deux** écarts-types à la moyenne plus deux. Quand rien ne change, environ $95$ mois sur $100$ tombent dedans.
:::

:::exemple ref=K06 kp=PRO-203.C4:bande pourquoi_apres=1 titre="Juin passe à l'interrogatoire"
« $26$ contre $20$, tu ne vas pas me dire que c'est pareil ! » Réponds au directeur, dans l'ordre.
--- etape but="Le repère" ---
La moyenne des douze mois d'avant : $20$ pannes. Pas le chiffre de mai, même s'il vaut aussi $20$.
--- etape but="Le hasard habituel d'un mois" ---
$\sqrt{20} \approx 4{,}5$ pannes.
--- etape but="La bande" ---
$20 - 9 = 11$ et $20 + 9 = 29$.
--- etape but="La distance de juin" ---
$\dfrac{26 - 20}{4{,}5} \approx 1{,}3$ écart-type.
--- etape but="La phrase à dire" ---
« $26$ est dans la bande. **On ne sait pas encore** si quelque chose a changé. »
:::

:::carte ref=K07 kp=PRO-203.C4:bande titre="Le guichet des doudous perdus"
Le parc tient aussi un guichet d'objets trouvés, et son responsable panique plus vite que le directeur. Donne-lui un nombre d'écarts-types, avec son signe : plus si le mois est au-dessus de la moyenne, moins s'il est au-dessous.
:::

:::carte ref=K08 kp=PRO-203.C4:bande titre="Le classement qui se retourne"
Cinq services arrivent en réunion, chacun avec sa hausse. Le plus gros pourcentage parle le plus fort. A-t-il raison ?
--- apres ---
Dans les rapports, au-delà du hasard habituel se dit « **significatif** ». Le mot ne veut pas dire « important » : $8$ % de plus peuvent être bien réels et ne rien coûter.
:::

:::recap refs=K07,P1 kp=PRO-203.C4:bande titre="Sans regarder"
:::

## Ta bande à toi {#S2}

:::predire ref=K09 kp=PRO-203.C4:propre-historique confiance=oui titre="Le voisin appelle, affolé"
Le directeur du parc du lac a entendu parler de ta bande. Il l'a calculée tout seul, au téléphone.
--- apres ---
Même moyenne, même calcul, et pourtant ta règle aurait menti. Il y a donc quelque chose dans son parc que la racine ne voit pas.
:::

:::carte lire=def-propre kp=PRO-203.C4:propre-historique figure=voisin titre="Un orage, dix pannes d'un coup"
Ligne électrique fragile : chez lui, les pannes arrivent **en paquets**. La racine suppose des événements un par un, sans lien. Sinon, on **mesure** : une douzaine de mois où rien n'a changé, puis leur moyenne $\bar x$ et leur écart-type $s$ (`ECARTYPE.STANDARD`). La bande devient $\bar x \pm 2s$.
:::

:::estompe ref=K11 kp=PRO-203.C4:propre-historique montrer=1 titre="Rappelle le voisin"
Il attend au bout du fil. Refais son calcul avec le bon écart-type.
--- etape but="Choisir l'écart-type" ---
Ses pannes viennent en paquets : on prend $s = 9{,}66$, mesuré sur ses douze mois, et non $\sqrt{20}$.
--- etape but="Le haut de sa bande" ---
$20 + 2 \times 9{,}66 \approx 39{,}3$ pannes.
--- etape but="La distance de ce mois-ci" ---
$\dfrac{32 - 20}{9{,}66} \approx 1{,}2$ écart-type : un mois banal, chez lui.
:::

:::classer ref=K12 kp=PRO-203.C4:propre-historique titre="Racine, mesure, ou même mois ?"
Le lundi suivant, quatre chefs de service veulent chacun leur bande. Donne à chacun le bon repère.
:::

:::piege ref=K13 kp=PRO-203.C4:propre-historique confiance=oui titre="La comptable a trouvé une bande magique"
Elle a appliqué ta racine à la caisse. En euros, tout l'inquiète. En milliers d'euros, plus rien ne l'inquiète.
--- apres ---
Avant de prendre une racine, une question : est-ce que je **compte** des choses, ou est-ce que je **mesure** une quantité ?
:::

## Deux mois qui bougent tous les deux {#S3}

:::predire ref=K14 kp=PRO-203.C4:deux-mesures confiance=oui titre="« D'accord, mais par rapport à mai ? »"
Le directeur n'a pas lâché son stylo. Il ne veut pas de ta moyenne, il veut comparer deux mois. Avant de calculer, devine.
--- apres ---
Un mois peut tomber bas, l'autre haut. Quand les deux bougent, leur écart bouge **plus** que chacun d'eux.
:::

:::carte ref=K15 kp=PRO-203.C4:deux-mesures lire=prop-ecart titre="Les deux hasards s'ajoutent"
Deux comptages sans lien, $a$ puis $b$. Leurs variances valent environ $a$ et $b$. Les variances **s'ajoutent**, même quand on soustrait les nombres :
$$\text{écart-type de } (b - a) \approx \sqrt{a + b}.$$
:::

:::estompe ref=K16 kp=PRO-203.C4:deux-mesures montrer=2 parties=c,d titre="Deux dossiers sur le bureau"
Même mois de mai, deux mois de juin. Un seul des deux dossiers mérite que l'on se lève.
--- etape but="Grand Huit : le hasard de la différence" ---
$\sqrt{20 + 26} = \sqrt{46} \approx 6{,}8$ arrêts.
--- etape but="Grand Huit : la distance" ---
$\dfrac{26 - 20}{6{,}8} \approx 0{,}9$ écart-type. Rien à voir ici, pour l'instant.
--- etape but="Train fantôme : le hasard de la différence" ---
$\sqrt{20 + 45} = \sqrt{65} \approx 8{,}1$ arrêts.
--- etape but="Train fantôme : la distance" ---
$\dfrac{45 - 20}{8{,}1} \approx 3{,}1$ écarts-types. C'est un **signal, à vérifier**.
:::

:::carte ref=K17 kp=PRO-203.C4:deux-mesures titre="Les barques du lac"
Le loueur de barques n'a que deux mois de carnet. Pas de moyenne, donc : seulement deux nombres, et deux hasards.
:::

:::carte ref=K18 kp=PRO-203.C4:deux-mesures titre="Mêmes pour cent, autre histoire"
Pour deux parts $p_1$ et $p_2$, mesurées chacune sur $n$ réponses, même idée : les variances s'ajoutent. L'écart-type de la différence est
$$\sqrt{\frac{p_1(1-p_1)}{n} + \frac{p_2(1-p_2)}{n}}.$$
--- apres ---
Ne demande donc pas seulement « combien de points ? ». Demande aussi « **sur combien de réponses ?** ».
:::

:::piege ref=K19 kp=PRO-203.C4:deux-mesures confiance=oui titre="+ 83 %, cette fois c'est grave"
Le directeur brandit un autre dossier, celui d'un parc de la région. Le pourcentage est exact.
--- apres ---
Un mois très bas fabrique une hausse énorme le mois d'après. Si tu as un an de recul, compare à l'année, pas au mois d'avant.
:::

:::recap refs=K10,K17 kp=PRO-203.C4:deux-mesures titre="Sans regarder"
:::

## Vingt manèges, un rouge {#S4}

:::predire ref=K20 kp=PRO-203.C4:vingt-regards confiance=oui figure=vingt-cases titre="Une case rouge, un coupable ?"
Nouveau tableau de bord : une case par manège, rouge si le mois sort de sa bande. Le directeur pointe une case : « Convoque-moi le mécanicien de celui-là. »
--- apres ---
Près de deux mois sur trois, ce tableau désigne donc quelqu'un qui n'a rien fait. Le mécanicien peut finir son café.
:::

:::manipuler modele=loi famille=binomiale ref=K21 kp=PRO-203.C4:vingt-regards titre="Combien de cases avant la première injustice ?" n=5 n_min=1 n_max=40 n_pas=1 p=0.05 seuil=1 cote=droite nom_x="indicateurs en rouge" sans=esperance,ecart_type
Commence à cinq indicateurs. Ajoutes-en un par un, et regarde grandir la probabilité d'en voir au moins un rouge, alors que rien n'a changé.
--- apres ---
Chaque case ajoutée semble gratuite. Elle apporte pourtant sa part de fausses alertes, et quelqu'un devra y répondre.
:::

:::estompe ref=K22 kp=PRO-203.C4:vingt-regards montrer=1 parties=b,c titre="Les douze caisses"
La comptable surveille douze caisses de la même façon. Combien de mois accusera-t-elle un caissier pour rien ?
--- etape but="Une caisse reste calme" ---
$1 - 0{,}05 = 0{,}95$.
--- etape but="Les douze restent calmes" ---
Sans lien entre elles, on multiplie : $0{,}95^{12} \approx 0{,}54$.
--- etape but="Au moins une rouge" ---
C'est le contraire : $1 - 0{,}54 = 0{,}46$.
:::

:::carte ref=K23 kp=PRO-203.C4:vingt-regards lire=prop-vingt titre="Le prix d'un regard de plus"
$k$ indicateurs sans lien, chacun rouge $5$ % des mois quand rien ne change :
$$P(\text{au moins un rouge}) = 1 - 0{,}95^k.$$
En moyenne, $0{,}05\,k$ rouges pour rien. C'est le piège des cinquante opérateurs à pile ou face : avant d'admirer ou d'accuser, demande **combien on en regarde**.
:::

:::fichier nom=vingt-maneges.csv corrige=vingt-maneges-corrige.xlsx ref=K24 kp=PRO-203.C4:vingt-regards titre="Trouve la case rouge, puis juge-la"
Ouvre le fichier dans ton tableur : une ligne, un manège, et ses petits arrêts de chaque mois. Construis la bande de chacun avec les mois 1 à 12, puis regarde juin.
--- apres ---
Regarde maintenant juillet : M04 est rentré dans sa bande. Trois autres en sortent, M02, M07 et M15. Ces données sont simulées et **rien n'a changé** nulle part. Voilà pourquoi on revoit une case rouge avant de dépenser.
:::

:::pont ref=K25 kp=PRO-203.C4:vingt-regards domaine=finance titre="Vingt ratios, une alerte à 17 heures"
Dans une banque, un **ratio** est un rapport entre deux chiffres d'un client, comme sa dette sur son bénéfice. On en suit souvent plusieurs à la fois.
--- apres ---
Les ratios d'une même entreprise sont liés : plusieurs rouges **ensemble** peuvent venir d'un seul fait. Compte les histoires, pas les cases.
:::

:::recap refs=K23,K15 kp=PRO-203.C4:vingt-regards titre="Sans regarder"
:::

## Trop peu pour voir {#S5}

:::predire ref=K26 kp=PRO-203.C4:petits-comptages confiance=oui titre="Le petit train se dégrade pour de vrai"
Jusqu'ici, tu as évité de crier pour rien. Changeons de camp. Cette fois, il y a **vraiment** un problème. Le verras-tu ?
--- apres ---
Six mois sur sept, la case resterait verte. Et tu dirais au directeur : « rien à signaler ».
:::

:::manipuler modele=loi famille=binomiale ref=K27 kp=PRO-203.C4:petits-comptages titre="Aggrave-le jusqu'à le voir" n=100 p=0.04 p_min=0.04 p_max=0.13 p_pas=0.01 seuil=9 cote=droite nom_x="pannes dans le mois"
Déplace $p$, la probabilité de panne d'un départ : la moyenne des pannes suit. La zone foncée commence à $9$, le premier nombre au-dessus de $8$. Aggrave le train jusqu'à ce qu'elle pèse au moins trois chances sur quatre.
--- apres ---
Il a fallu **presque tripler** les pannes pour les voir trois mois sur quatre. Sur un petit nombre, l'alerte est presque aveugle.
:::

:::carte lire=def-absence kp=PRO-203.C4:petits-comptages titre="Vert veut dire : on ne sait pas encore"
**Ne rien voir n'est pas voir qu'il n'y a rien.** Un mois dans la bande est compatible avec « rien n'a changé », et aussi avec une vraie hausse. Avant de rassurer, demande : si le problème existait, l'aurais-je vu ? Quand la réponse est non, il faut plus de données. On peut en **additionner**.
:::

:::exemple ref=K28 kp=PRO-203.C4:petits-comptages pourquoi_apres=2 figure=cumul titre="Six cases vertes, un total rouge"
Le Grand Huit attend $20$ petits arrêts par mois. Il en a eu $25$, $24$, $26$, $25$, $23$, $27$. Six mois verts, un par un. Additionne.
--- etape but="Le total, et le total attendu" ---
$150$ arrêts, pour $6 \times 20 = 120$ attendus.
--- etape but="Le hasard habituel du total" ---
$\sqrt{120} \approx 11$ arrêts.
--- etape but="La distance" ---
$\dfrac{150 - 120}{11} \approx 2{,}7$ écarts-types : un signal.
--- etape but="Depuis quand ?" ---
Sur la figure, le trait plein passe au-dessus des deux écarts-types dès le quatrième mois.
:::

:::carte ref=K29 kp=PRO-203.C4:petits-comptages titre="La fontaine dont personne ne parle"
Peu de pannes, donc jamais de case rouge, donc jamais à l'ordre du jour. Sors le carnet et fais le total.
:::

:::piege ref=K30 kp=PRO-203.C4:petits-comptages confiance=oui titre="La pièce à moitié prix"
Le responsable des achats est ravi : un mois d'essai sur le petit train, et tout va bien. Il veut équiper tout le parc.
--- apres ---
« Aucun écart visible » n'a de poids que si l'essai pouvait en montrer un. Demande-le **avant** l'essai, pas après.
:::

:::recap refs=K29,K05 kp=PRO-203.C4:petits-comptages titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K31 kp=PRO-203.C4:bande titre="Des chiffres trop beaux"
On te tend une page très propre. Le recruteur attend ta première question, pas un calcul.
:::

:::carte ref=K32 kp=PRO-203.C4:vingt-regards titre="Un rouge : tes quatre gestes"
« Vous arrivez lundi, une case est rouge. Vous faites quoi ? » On juge l'ordre, pas la liste.
:::

:::carte ref=K33 kp=PRO-203.C4:petits-comptages titre="Combien de temps avant de savoir ?"
« Si la hausse est réelle, quand le saurez-vous ? » Peu de candidats savent donner un nombre. Toi, pose l'inéquation.
:::

:::carte ref=K34 kp=PRO-203.C4:vingt-regards titre="« Trop de fausses alertes »"
La règle plus stricte paraît sans défaut. Cherche ce qu'elle coûte, et chiffre-le.
:::

:::carte ref=K35 kp=PRO-203.C4:petits-comptages titre="Trois mois plus tard, le stylo revient"
Fin août. Le directeur pose la même feuille sur la table, avec deux lignes de plus.
--- apres ---
Un signal ouvre une enquête. Il ne la referme pas. Comment prouver qu'une **décision** a produit un effet ? Il manque quelqu'un dans ce dossier : un parc où l'on n'a rien changé. C'est le chapitre suivant.
:::
