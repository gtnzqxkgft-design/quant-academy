## Dix variantes, une question {#S1}

:::mission ref=K01 kp=REC-202.C1:pont retour=S7 titre="Tu as trente secondes"
Premier entretien. La recruteuse pose son stylo : « Je vous donne cinq chiffres. Donnez-moi la valeur des actions. » Pas de feuille, pas de calculatrice. Réponds au jugé.
--- apres ---
Deux lignes se retirent, parce que d'autres passent avant l'actionnaire. Deux s'ajoutent, parce que la société possède plus que son activité.
:::

:::predire ref=K02 kp=REC-202.C1:sens titre="Une maison et son crédit"
Oublie la finance une minute. Quelqu'un vend sa maison, avec un crédit en cours.
--- apres ---
Tu viens de faire un passage de la valeur d'entreprise aux actions. Tout le reste est du détail.
:::

## Qui passe avant toi ? {#S2}

:::carte ref=K03 kp=REC-202.C1:sens lire=def-pont figure=droits titre="Une valeur, plusieurs ayants droit"
La **valeur d'entreprise** est celle de l'activité, pour tous ceux qui la financent. La **valeur des actions** est ce qui reste aux actionnaires. Entre les deux, une seule question : qui est servi avant eux ?
:::

:::classer ref=K04 kp=REC-202.C1:sens titre="Retirer, ajouter, laisser"
Quatre lignes. Pour chacune, demande-toi qui a droit à cet argent.
--- apres ---
Le BFR et les capitaux propres comptables sont les deux intrus favoris des recruteurs.
:::

:::carte ref=K05/1 kp=REC-202.C1:pont titre="Le chrono, version courte"
Dette moins trésorerie : c'est la **dette nette**. À l'oral, retire d'abord la dette, puis rends la trésorerie : un signe à la fois, et tu ne te trompes pas.
:::

:::estompe ref=K06 kp=REC-202.C1:pont montrer=0 titre="Les cinq chiffres, posément"
**L'idée** : trois phrases, trois petits calculs, toujours dans le même ordre.
--- etape but="La dette nette" ---
$300 - 50 = 250$.
--- etape but="Ce qui est à d'autres" ---
$1\,000 - 250 - 40 = 710$.
--- etape but="Ce qu'on possède ailleurs" ---
$710 + 20 = 730$ M€.
:::

:::recap refs=P1,K05/2 titre="Sans regarder"
:::

## Ce qui est à d'autres {#S3}

:::predire ref=K09 kp=REC-202.C1:filiales titre="Quatre-vingts pour cent, comptés cent"
Une filiale contrôlée entre **en entier** dans les comptes du groupe, même s'il n'en possède pas tout.
--- apres ---
Ne dis pas « c'est une dette ». Dis : « l'EBITDA est trop large, je rends la part des autres ».
:::

:::carte ref=K10/1 kp=REC-202.C1:filiales lire=prop-perimetre figure=perimetre titre="Trop large, ou trop étroit"
Un EBITDA **trop large** : on retire la part des autres. Un EBITDA **trop étroit** : on ajoute ce qu'il a oublié. Commençons par le premier cas.
:::

:::carte ref=K11 kp=REC-202.C1:sens titre="L'autre cas"
Même figure, second groupe. Cette fois, la société possède un morceau de quelque chose que ses comptes ne montrent pas.
:::

:::carte ref=K13/1 kp=REC-202.C1:filiales lire=prop-retraites titre="Des retraites promises"
Promettre une retraite, c'est devoir de l'argent. Mais le verser réduira l'impôt : seule la charge **après impôt** pèse sur l'actionnaire.
:::

:::piege ref=K14 kp=REC-202.C1:filiales confiance=oui titre="Les loyers des magasins"
Une ligne qui fait trébucher, parce que la réponse dépend de l'EBITDA choisi.
--- apres ---
**Même traitement en haut et en bas.** Loyers absents de l'EBITDA : on les retire dans le pont. Loyers déjà payés : on n'y touche plus.
:::

:::classer ref=K12 kp=REC-202.C1:sens titre="Les lignes qui font hésiter"
Deux questions à chaque fois. Qui y a droit ? Est-ce déjà compté ?
:::

:::recap refs=P2,K13/2,K10/2 titre="Trois lignes, trois raisons"
:::

## La dette amplifie {#S4}

:::manipuler modele=fonction famille=affine ref=K07 kp=REC-202.C1:levier m=1 p=-270 x=1000 x_min=600 x_max=1200 x_pas=50 nom_x="valeur d'entreprise" nom_y="valeur des actions" unite_x=M€ unite_y=M€ sans=formule masquer=racines nom_zero="actions à zéro" titre="Dix pour cent, ou plus ?"
Fais glisser l'entreprise de $1\,000$ à $1\,100$, et regarde les actions.
--- apres ---
L'entreprise gagne $100$ M€, et les prêteurs n'en touchent rien. Tout va à une part plus petite.
:::

:::carte ref=K08/1 kp=REC-202.C1:levier lire=prop-levier titre="Le calcul en une ligne"
La dette ne bouge pas : les actionnaires prennent **tout** le changement, dans les deux sens.
$$\text{variation des actions} = \text{variation de l'entreprise} \times \frac{\text{entreprise}}{\text{actions}}$$
:::

:::piege ref=K25 kp=REC-202.C1:pont confiance=oui titre="Cent millions de dette en plus"
La recruteuse change **un** chiffre et te regarde. Réponds sans refaire tout le calcul.
--- apres ---
Un emprunt gardé en caisse fait monter deux lignes à la fois. Cherche toujours la seconde.
:::

:::recap refs=P3,K08/2 titre="De tête"
:::

## Compter les actions {#S5}

:::predire ref=K15 kp=REC-202.C1:dilution titre="Le cadeau des salariés"
Une **option** donne le droit d'acheter une action neuve à un prix fixé d'avance.
--- apres ---
Deux effets à la fois : plus d'actions, et un peu d'argent en plus. Oublier l'un ou l'autre fausse le prix.
:::

:::estompe ref=K16 kp=REC-202.C1:dilution montrer=0 titre="L'argent en haut, les actions en bas"
**L'idée** : faire comme si les options étaient toutes utilisées ce matin.
--- etape but="L'argent qui entre" ---
$10 \times 5 = 50$ M€.
--- etape but="La valeur totale" ---
$730 + 50 = 780$ M€.
--- etape but="Une action" ---
$780 / 80 = 9{,}75$ €, plus que $5$ : elles servent bien.
:::

:::carte ref=K17/1 kp=REC-202.C1:dilution lire=def-dilution titre="La formule, d'un trait"
$$\frac{\text{valeur des actions} + \text{argent des options}}{\text{actions} + \text{options}}$$
Puis le contrôle : le résultat doit dépasser le prix fixé. Sinon, personne n'utilise ces options.
:::

:::piege ref=K18 kp=REC-202.C1:dilution confiance=oui titre="Une dernière ligne d'options"
Une ligne de plus apparaît dans la note, en petits caractères.
--- apres ---
On les écarte, et on le dit : « à ce prix, elles ne servent pas ». Si l'action monte, il faudra les recompter.
:::

:::carte ref=K19/1 kp=REC-202.C1:dilution lire=prop-rachat titre="La méthode du rachat"
Autre récit, même prix. La société reçoit l'argent des options et s'en sert pour racheter ses actions au prix du marché. On ne compte que celles qui **restent**.
:::

:::carte ref=K20 kp=REC-202.C1:dilution titre="Dette ou actions ?"
Une **obligation convertible** se rembourse, ou s'échange contre des actions. Au choix de celui qui la détient.
:::

:::recap refs=P5,K17/2,K19/2 titre="Options, sans notes"
:::

## Ce qui ne crée rien {#S6}

:::classer ref=K21 kp=REC-202.C1:neutre titre="Quatre annonces, un matin"
Regarde seulement l'**activité** : a-t-elle grandi, maigri, ou l'argent a-t-il juste changé de poche ?
:::

:::exemple ref=K22/1 kp=REC-202.C1:neutre pourquoi_apres=2 titre="Lever de l'argent au juste prix"
Exemple : $300$ M€ d'actions, pour $30$ millions d'actions. La société lève $60$ M€. À toi ensuite, avec d'autres chiffres.
--- etape but="Le prix du jour" ---
$300 / 30 = 10$ €.
--- etape but="Les actions neuves" ---
$60 / 10 = 6$ millions.
--- etape but="Le prix d'après" ---
$\frac{300 + 60}{30 + 6} = 10$ €. Rien n'a bougé.
:::

:::carte ref=K23 kp=REC-202.C1:neutre lire=prop-neutre titre="Le lendemain du dividende"
L'argent quitte la caisse de la société et arrive sur le compte des actionnaires. Suis-le.
:::

:::carte ref=K28 kp=REC-202.C1:neutre titre="Trois phrases entendues"
Deux sont justes. L'une ferait lever un sourcil au recruteur.
:::

:::recap refs=P4,P6,K22/2 titre="Avant l'entretien"
:::

## Comme en entretien {#S7}

:::carte ref=K24 kp=REC-202.C1:neutre titre="Trente secondes, quatre phrases"
La question la plus posée de toutes. Une réponse bien rangée s'arrête d'elle-même.
:::

:::carte ref=K26/1 kp=REC-202.C1:pont lire=prop-envers titre="Le pont, à l'envers"
On te donne le prix en Bourse, et on veut l'entreprise. Mêmes lignes, signes retournés : tu **ajoutes** ce que tu retirais.
:::

:::carte ref=K27/1 kp=REC-202.C1:pont titre="Tout, de tête"
Quatre chiffres, trois opérations. Annonce chaque étape à voix haute : si tu te trompes, on saura où, et on t'aidera.
:::

:::carte ref=K29 kp=REC-202.C1:sens titre="Une caisse trop belle"
La date des comptes compte autant que le chiffre. Ce magasin vend surtout des jouets.
:::

:::recap refs=K30/1,K27/2,K26/2 titre="Le chrono final"
:::
