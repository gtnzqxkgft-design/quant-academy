## Descendre la page {#S1}

:::mission ref=K01 kp=PRO-101.C2:net-debt retour=S5 titre="Cinq millions avant 18 h"
Isla prête l'argent d'une banque anglaise. Ce soir, elle te laisse un dossier, une règle et un message. Le client, *Jigmoor*, envoie des puzzles par la poste, sur abonnement. Des mots du tableau ne te disent rien ? Réponds au jugé : c'est prévu.
--- apres ---
Le calcul tient en trois lignes ; ce sont les mots qui déplacent les millions. Devant des comptes anglais, demande-toi donc quel nombre chaque mot ajoute, ou retire : *current* ajoute une dette, *depreciation* rend une charge, *deferred income* reste dehors.
:::

:::classer ref=K02 kp=PRO-101.C2:lignes titre="Trois fichiers, quatre questions"
Callum, le directeur financier de Jigmoor, envoie trois fichiers. Isla, elle, envoie quatre questions. Tu n'as pas le temps de tout lire : quel fichier ouvres-tu ?
--- apres ---
Le titre aide. *At 31 March 2026* : une photo, prise ce jour-là. C'est le bilan. *For the year ended 31 March 2026* : le film de douze mois. Ce sont les deux autres.
:::

:::predire ref=K03 kp=PRO-101.C2:lignes confiance=oui titre="« We made… » combien ?"
Premier fichier : l'*income statement*. Un nombre entre parenthèses se retire ; c'est ainsi que les comptables anglais écrivent le signe moins. Trois personnes de Jigmoor résument l'année, et n'ont pas l'air d'accord.
--- apres ---
« *We made* » ne dit pas où l'on s'arrête de compter. La question qui règle tout : « *Which profit: gross, operating or net?* »
:::

:::carte ref=K04 kp=PRO-101.C2:lignes lire=def-lignes titre="Un escalier, cinq paliers"
Tout en haut, *revenue* : les ventes. À chaque marche, on paie quelqu'un. D'abord ce que coûte la fabrication (*cost of sales*), puis la livraison et les bureaux, puis la banque (*finance costs*), puis l'État (*tax*). Après chaque marche, il reste un *profit*.
--- apres ---
En français, de haut en bas : chiffre d'affaires, marge brute, résultat d'exploitation, résultat avant impôt, résultat net. Au Royaume-Uni, *turnover* désigne aussi les ventes. Rien à voir, ici, avec les salariés qui s'en vont.
:::

:::predire ref=K05 kp=PRO-101.C2:ebitda titre="Le mot qui n'est pas là"
La règle d'Isla parle d'EBITDA. Tu fouilles les trois fichiers : le mot n'y est pas. Voici ce qu'il cache : *earnings before interest, taxes, depreciation and amortisation*. Un profit compté **avant** quatre charges.
--- apres ---
« *Stated after charging* » : calculé une fois ces charges retirées. Elles sont déjà parties. Pour revenir **avant**, on les rend.
:::

:::carte ref=K06 kp=PRO-101.C2:ebitda lire=def-ebitda titre="Un mot français, deux mots anglais"
**EBITDA** : *operating profit*, plus *depreciation*, plus *amortisation*. Les deux derniers étalent le prix d'un bien sur ses années de service. Le français dit « amortissement » pour tout. L'anglais sépare : *depreciation* pour ce qui se touche, *amortisation* pour ce qui ne se touche pas. L'**EBE** français s'en approche, sans se calculer tout à fait pareil.
:::

:::exemple ref=K07 kp=PRO-101.C2:ebitda pourquoi_apres=2 figure=escalier titre="Remonter depuis le bon palier"
Jigmoor, en millions de livres (M£). Les comptes ne donnent pas l'EBITDA : tu le reconstruis.
--- etape but="Partir du bon palier" ---
*Operating profit* : $6{,}0$. Ni la banque ni l'État ne sont encore passés.
--- etape but="Rendre l'usure, toute l'usure" ---
$6{,}0 + 2{,}0 + 0{,}8 = 8{,}8$ M£.
--- etape but="Le comparer aux ventes" ---
$8{,}8 / 48{,}0 \approx 18{,}3$ %. À dire : *eighteen point three per cent of revenue*.
:::

:::estompe ref=K08 kp=PRO-101.C2:ebitda montrer=1 parties=b,c titre="Descendre au lieu de remonter"
Une fabrique de cerfs-volants range ses charges par **nature** : matières, salaires, usure. L'EBITDA se trouve alors en chemin. Tape tes réponses à la française, avec une virgule : 1250,5.
--- etape but="Les charges, sans l'usure" ---
$9{,}5 + 8{,}0 + 6{,}0 = 23{,}5$ M£.
--- etape but="EBITDA" ---
$32{,}0 - 23{,}5 = 8{,}5$ M£.
--- etape but="Operating profit" ---
$8{,}5 - 2{,}9 = 5{,}6$ M£ : cette fois, l'usure s'en va.
:::

:::piege ref=K09 kp=PRO-101.C2:ebitda confiance=oui titre="Refusé pour un mot"
Un stagiaire refait ton calcul à partir de sa propre traduction. Il obtient un EBITDA plus petit, juge la dette trop lourde, et prépare déjà la lettre de refus.
--- apres ---
Deux millions de livres perdus dans une traduction. Tant que tu n'as pas trouvé *depreciation* **et** *amortisation*, tu n'as pas l'EBITDA.
:::

:::recap refs=K10,P1 kp=PRO-101.C2:ebitda titre="Deux pages inconnues"
:::

## Payé d'avance, dû plus tard {#S2}

:::predire ref=K11 kp=PRO-101.C2:differe titre="Douze boîtes payées, trois parties"
Deuxième fichier : le bilan. Une ligne de $3{,}0$ M£ t'arrête, *deferred income*. Pour la comprendre, oublie les millions et suis une seule cliente.
--- apres ---
Les $36$ livres sont bien sur le compte en banque. Mais neuf boîtes restent à fabriquer et à envoyer. Où ranger de l'argent reçu trop tôt ?
:::

:::manipuler modele=fonction famille=affine ref=K12 kp=PRO-101.C2:differe titre="Les mois passent, les boîtes partent" m=-3 p=36 x=0 x_min=0 x_max=12 x_pas=1 compare=affine compare_m=3 compare_p=0 nom_a="encore à livrer" nom_b="déjà gagné" nom_x="mois servis" nom_y="livres" unite_y=£ masquer=image sans=racines,formule
Le premier jour, tout reste à livrer. Avance mois par mois, jusqu'à ce que la part gagnée soit le **double** de l'autre.
--- apres ---
La somme des deux fait $36$ à chaque instant. Rien ne se perd : l'argent glisse d'un côté à l'autre, une boîte à la fois.
:::

:::carte ref=K13 kp=PRO-101.C2:differe lire=def-differe titre="Encaissé, pas encore gagné"
***Deferred income*** (produits constatés d'avance) : le client a payé, la société n'a pas encore livré. C'est une dette, inscrite au bilan. À chaque livraison, un morceau quitte cette ligne et devient *revenue*. Les Américains écrivent *deferred revenue*.
--- apres ---
Une dette, donc. Mais une dette que l'on rend en puzzles, pas en livres sterling. Garde cette idée : elle pèse trois millions dans ta mission.
:::

:::estompe ref=K14 kp=PRO-101.C2:differe montrer=1 parties=b,c titre="Mille abonnés d'un coup"
Avant Noël, Jigmoor lance une offre. *Upfront* veut dire « d'avance ». Les réponses sont en milliers de livres (k£).
--- etape but="Ce que vaut un mois" ---
$1\,000 \times 72 / 12 = 6\,000$ livres, soit $6$ k£.
--- etape but="Ce qui est gagné au 31 mars" ---
Décembre, janvier, février, mars : $4 \times 6 = 24$ k£.
--- etape but="Ce qui reste à livrer" ---
$72 - 24 = 48$ k£ de *deferred income*.
:::

:::piege ref=K15 kp=PRO-101.C2:differe confiance=oui titre="« L'argent arrive bientôt »"
Un traducteur automatique a rendu *deferred income* par « revenu différé ». Un collègue en tire une bonne nouvelle.
--- apres ---
*Deferred* : c'est la **vente** qui est remise à plus tard, pas l'argent. L'argent, lui, est arrivé le premier.
:::

:::predire ref=K16 kp=PRO-101.C2:accrual titre="La facture qui traîne"
Maintenant, l'histoire inverse. À l'atelier, les machines ont tourné tout le mois de mars. La facture d'électricité, elle, n'est pas là.
--- apres ---
Attendre la facture donnerait un mois de mars sans électricité, et un mois d'avril qui paie pour deux.
:::

:::carte ref=K17 kp=PRO-101.C2:accrual lire=def-accrual figure=frise titre="Consommé, pas encore facturé"
***Accrual*** (charge à payer) : la société a consommé, et personne ne lui a encore envoyé la note. Elle inscrit tout de suite la charge et la dette. Sur la frise, compare la place de l'argent : avant, ou après le service.
--- apres ---
Au bilan, la ligne s'appelle *accruals* ou *accrued expenses*. On n'y met que la part déjà consommée : le reste n'est encore dû à personne.
:::

:::classer ref=K18 kp=PRO-101.C2:accrual titre="Quatre histoires, quatre lignes"
Au téléphone, Callum raconte vite. Deux mots de plus pour le suivre. *Prepayment* : payé, pas encore utilisé. *Provision* : une dette probable, dont le montant ou la date reste incertain.
--- apres ---
Deux questions suffisent. Qui est passé en premier : l'argent, ou le service ? Et le montant, le connaît-on ?
:::

:::recap refs=K19,P4,E05 kp=PRO-101.C2:differe titre="Trop tôt, ou trop tard ?"
:::

## Ce que Jigmoor doit {#S3}

:::predire ref=K20 kp=PRO-101.C2:liabilities confiance=oui titre="Quatorze millions d'écart"
Un collègue français a saisi le même bilan, à la même date, dans son logiciel. Tu compares vos deux totaux. Ils devraient être égaux.
--- apres ---
*Liabilities* : ce que l'on **doit**. Les $14{,}4$ M£ restants reviennent aux actionnaires, pas à des créanciers. Lire « passif » comme *liabilities*, c'est inventer quatorze millions de dettes.
:::

:::carte ref=K21 kp=PRO-101.C2:liabilities lire=def-liabilities figure=deux-bilans titre="Qui doit à qui ?"
*Assets* (actif) : ce que la société possède, et ce qu'on lui doit. *Liabilities* : ce qu'elle doit. *Equity* (capitaux propres) : la part des actionnaires. Deux fins de mots donnent le sens : *receivable*, à recevoir ; *payable*, à payer.
--- apres ---
*Trade receivables*, *trade payables* : un mot change, et l'argent part dans l'autre sens.
:::

:::predire ref=K22 kp=PRO-101.C2:net-debt titre="Quatre lignes, un seul nombre"
La règle d'Isla porte sur la dette **nette** : la dette envers les prêteurs, moins l'argent en caisse. Voici quatre lignes du bilan. Lesquelles prends-tu ?
--- apres ---
*Current* ne veut dire ni « actuel » ni « en cours ». *Current borrowings* : la part des emprunts à rendre **dans les douze mois**. L'oublier, c'est offrir un million et demi de trop.
:::

:::carte ref=K23 kp=PRO-101.C2:net-debt lire=def-net-debt titre="Dedans, dehors, ou en moins ?"
***Net debt*** (dette nette) : tous les emprunts, *non-current* (à plus d'un an) et *current*, moins *cash*. On n'y met que l'argent dû à des **prêteurs**. Un fournisseur attend son paiement, une abonnée attend sa boîte : ils n'ont rien prêté.
--- apres ---
Chaque contrat de prêt écrit sa propre définition, parfois plus large : certains y ajoutent les locations de longue durée. Avant un vrai calcul, lis-la.
:::

:::exemple ref=K24 kp=PRO-101.C2:net-debt pourquoi_apres=2 figure=jauge titre="De la règle au montant"
La fabrique de cerfs-volants veut emprunter. En M£ : EBITDA $8{,}5$ ; emprunts $10{,}0$ à plus d'un an et $3{,}0$ à moins d'un an ; caisse $2{,}0$. Sa banque écrit : « *Net debt must not exceed 2.0 times EBITDA.* »
--- etape but="Où en est-elle ?" ---
$10{,}0 + 3{,}0 - 2{,}0 = 11{,}0$ M£ de dette nette.
--- etape but="Jusqu'où peut-elle aller ?" ---
$2{,}0 \times 8{,}5 = 17{,}0$ M£.
--- etape but="Ce qu'il reste" ---
$17{,}0 - 11{,}0 = 6{,}0$ M£ à emprunter et à dépenser.
:::

:::estompe ref=K25 kp=PRO-101.C2:net-debt montrer=1 parties=b,c titre="Au tour de Jigmoor"
Isla attend deux nombres. Le premier, dette nette divisée par EBITDA, s'appelle ***leverage*** (levier d'endettement). Le second est le plafond.
--- etape but="Dette nette" ---
$19{,}5 + 1{,}5 - 3{,}0 = 18{,}0$ M£.
--- etape but="Leverage" ---
$18{,}0 / 8{,}8 \approx 2{,}05$. À dire : *two point oh five times EBITDA*.
--- etape but="Le plafond" ---
$2{,}5 \times 8{,}8 = 22{,}0$ M£.
:::

:::piege ref=K26 kp=PRO-101.C2:net-debt confiance=oui titre="Emprunter pour rien"
Callum appelle, un peu inquiet : « *What if we borrow £2.0m and just leave it in the bank?* »
--- apres ---
Emprunter ne change pas la dette nette ; **dépenser**, si. Voilà pourquoi ta mission dit : emprunter **et** dépenser.
:::

## Où sont passés les 3,6 ? {#S4}

:::predire ref=K27 kp=PRO-101.C2:flux titre="Une hausse négative ?"
Dernier fichier : le *cash flow statement*. Jigmoor a gagné $3{,}6$ M£, et pourtant sa caisse a baissé. Une ligne semble même se contredire.
--- apres ---
*Receivables* : ce que les clients doivent encore. La ligne **monte**, donc l'argent n'est **pas entré**. La hausse parle de la créance ; la parenthèse parle de la caisse.
:::

:::carte ref=K28 kp=PRO-101.C2:flux lire=def-flux titre="Le scanner a mangé les parenthèses"
Trois règles suffisent pour réparer la page. Un **actif** qui monte, la caisse mise à part, avale de l'argent : parenthèses. Une **dette** qui monte en laisse dans la caisse. Et une charge qui n'a rien fait sortir se rajoute au profit.
--- apres ---
*Increase* ou *decrease* raconte un poste du bilan. Le signe, lui, raconte la caisse. Lis les deux séparément.
:::

:::estompe ref=K29 kp=PRO-101.C2:flux montrer=1 parties=b,c titre="Du profit à l'argent"
La page est réparée. Descends-la jusqu'à l'argent que l'activité a vraiment laissé.
--- etape but="Rajouter l'usure" ---
$3{,}6 + 2{,}8 = 6{,}4$ M£.
--- etape but="Les quatre lignes du bilan" ---
$-1{,}0 - 0{,}8 + 0{,}5 + 0{,}6 = -0{,}7$ M£.
--- etape but="L'argent de l'activité" ---
$6{,}4 - 0{,}7 = 5{,}7$ M£.
:::

:::pont ref=K30 kp=PRO-101.C2:flux domaine=finance titre="Et la caisse baisse quand même"
L'activité a rapporté de l'argent. Reste à voir qui s'est servi ensuite. ***Free cash flow*** (flux de trésorerie disponible) : l'argent de l'activité, moins les achats d'équipement.
--- apres ---
Un profit de $3{,}6$, une caisse en baisse : les deux nombres disent vrai. Entre les deux, Jigmoor a stocké, acheté une machine, remboursé sa banque et payé ses actionnaires. Un prêteur lit cette page pour savoir avec quoi on le remboursera.
:::

:::recap refs=K31,K32,E07 kp=PRO-101.C2:flux titre="Trois pages, trois questions"
:::

## Deux pays, deux présentations {#S5}

:::predire ref=K34 kp=PRO-101.C2:accrual titre="Un procès avec le fisc ?"
Isla veut comparer Jigmoor à sa rivale américaine, *Oddfold*. Nouveau document, nouveaux mots. Un collègue s'arrête sur une ligne : « Ils ont un procès avec le fisc. »
--- apres ---
Même mot, autre pays. Chez Jigmoor, *provision* annonce une dette incertaine. En bas d'un compte de résultat américain, *provision for income taxes* est l'impôt de l'année, tout simplement.
:::

:::carte ref=K35 kp=PRO-101.C2:lignes lire=def-us titre="Deux pages côte à côte"
Avant de comparer, pose chaque ligne d'Oddfold en face de celle de Jigmoor. Attention à *income* : dans *operating income* et *net income*, il veut dire **profit**, pas ventes. Et les Américains écrivent souvent leurs charges sans parenthèses.
--- apres ---
Un même mot, deux sens : *income* est un profit dans *net income*, et une vente à venir dans *deferred income*. C'est le mot d'à côté qui tranche.
:::

:::pont ref=K36 kp=PRO-101.C2:lignes domaine=pro titre="Quatre-vingt-six mille quoi ?"
Un vrai compte, cette fois. Ton directeur attend un chiffre d'affaires, à voix haute, en milliards. Le piège n'est pas dans le nombre : il est écrit en petit, au-dessus.
--- apres ---
À dire : *eighty-six point two billion euros*. Lis l'en-tête du tableau avant le premier nombre : une erreur d'un facteur mille ne se voit pas dans les chiffres.
:::

:::travail duree=15 titre="Cinq lignes dans un vrai rapport"
Choisis une société cotée et cherche son *annual report* (rapport annuel) en anglais, souvent à la page *Investors* de son site. Relève cinq lignes : *revenue*, *operating profit*, *net income*, les emprunts, *cash*.
--- grille ---
- Chaque ligne est recopiée avec le nom anglais imprimé dans le rapport.
- Chaque nombre porte sa page, sa date et son unité (*thousands*, *millions*).
- Les emprunts à plus d'un an et à moins d'un an sont relevés tous les deux.
- La dette nette est calculée en une ligne.
--- apres ---
Une ligne semble manquer ? Elle est souvent là, sous un autre nom : *turnover*, *profit for the year*, *statement of financial position*.
:::

## Comme en entretien {#S6}

:::carte ref=K37 kp=PRO-101.C2:flux titre="« How can profit rise while cash falls? »"
Une question classique, sur une société que tu n'as jamais vue. Calcule d'abord. Ensuite seulement, réponds : un nombre vaut mieux qu'une leçon.
:::

:::carte ref=K38 kp=PRO-101.C2:differe titre="« Is deferred revenue good news? »"
Un magazine américain vend ses abonnements d'avance. Le recruteur guette ta première phrase. Trouve d'abord le nombre que ces comptes ne donnent pas : ce que les abonnés ont vraiment payé.
:::

:::piege ref=K39 kp=PRO-101.C2:ebitda confiance=oui titre="« Same margin: 18.3% for both »"
Un collègue compare Oddfold et Jigmoor devant Isla. Ses deux divisions sont justes. Vérifie quand même ce qu'il a divisé.
--- apres ---
Avant de comparer deux pourcentages, demande d'où viennent les deux nombres du haut.
:::

:::carte ref=K40 kp=PRO-101.C2:net-debt titre="La banque d'en face"
Coup de fil de Jigmoor : la banque d'en face annonce un multiple plus généreux que le tien. Callum est prêt à raccrocher. Trouve ce qu'elle prêterait **vraiment**, puis défends ton propre calcul.
--- apres ---
Une règle a deux moitiés : le multiple, que l'on te montre, et la définition de la dette, qu'il faut aller lire.
:::

:::carte ref=K41 kp=PRO-101.C2:net-debt titre="17 h 58"
Tu tiens ton montant, et il ne paie pas toute la machine. S'arrêter là, c'est perdre le client. Prépare une contre-proposition, puis choisis la phrase que tu diras à Callum.
--- apres ---
La machine est payée, la règle est tenue, et tout est parti de quelques mots sur trois pages. Prochaine étape : dix minutes pour trouver ce qu'un rapport entier préfère ne pas dire trop fort.
:::
