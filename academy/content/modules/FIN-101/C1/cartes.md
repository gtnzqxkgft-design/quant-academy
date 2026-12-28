## Les marchés financiers et leurs titres {#S1}

:::mission ref=K01 kp=FIN-101.C1:taux retour=S6 titre="Quatre cousins, mille euros chacun"
Chacun a choisi son enveloppe. Tu vas les ouvrir une par une et compter ce qu'il reste dedans. Pour l'instant, parie : la question reviendra à la fin.
--- apres ---
La promesse la plus généreuse, $8$ % de dividende, finit dernière. L'obligation, réputée sage, passe derrière un simple livret. Ce n'est qu'une année inventée : une autre année donnerait un autre ordre. Ce qui reste, c'est ta façon de compter.
:::

:::predire ref=K02 kp=FIN-101.C1:droits confiance=oui titre="Il te manque soixante millions"
Tout commence par quelqu'un qui a un projet et pas assez d'argent. Aujourd'hui, c'est toi.
--- apres ---
Vendre un morceau de la société, c'est partager tout l'avenir, bon ou mauvais. Emprunter, c'est promettre une somme fixe, même si l'usine échoue.
:::

:::carte ref=K03 kp=FIN-101.C1:droits lire=def-titre-financier figure=deux-papiers titre="Soixante millions, en petits papiers"
On découpe la somme en milliers de papiers revendables : des **titres financiers**. Une **action** est un morceau de la société. Une **obligation** est un morceau d'un prêt. La société qui les crée est l'**émetteur** ; celui qui les achète, l'**investisseur**.
:::

:::classer ref=K04 kp=FIN-101.C1:droits titre="Qui parle ?"
Un **actionnaire** possède une action, un **obligataire** une obligation. Cinq phrases entendues dans un ascenseur : à toi de deviner qui parle.
--- apres ---
Le propriétaire vote, et prend ce qui reste. Le prêteur a un contrat qui dit combien, et quand.
:::

## L'action : un titre de propriété {#S2}

:::predire ref=K05 kp=FIN-101.C1:action confiance=oui figure=quatre-annonces titre="Tu veux une action, tout de suite"
La bourse est ouverte. Quatre personnes ont annoncé leur prix et attendent. Toi, tu es pressé. Joue les trois échanges, dans l'ordre.
--- apres ---
Trois échanges, trois **cours** : le cours est le dernier prix auquel une action a changé de main. Aucune nouvelle n'est tombée. Le prix a bougé parce que des gens pressés sont arrivés dans cet ordre.
:::

:::carte ref=K06 kp=FIN-101.C1:action lire=def-capitalisation titre="Une seule action, et tout bouge"
La **capitalisation boursière** est la valeur de toute la société en bourse : nombre d'actions × cours. On compte **toutes** les actions, même celles que personne ne vend aujourd'hui.
--- apres ---
Une action échangée, et toute la société change de prix sur le papier. Une capitalisation n'est donc pas une somme rangée dans un coffre.
:::

:::exemple ref=K07 kp=FIN-101.C1:action pourquoi_apres=3 titre="D'où viennent les 8 % d'Ana ?"
Exemple fictif. Ana a acheté quelques actions de Corvane. La société en compte $200$ millions, à $50$ € chacune. L'assemblée des actionnaires vote $800$ M€ de dividende.
--- etape but="Que vaut toute la société ?" ---
$200 \times 50 = 10\,000$ M€, soit $10$ milliards.
--- etape but="Que reçoit une seule action ?" ---
On partage également : $800 / 200 = 4$ €. C'est le **dividende par action**.
--- etape but="Est-ce beaucoup ?" ---
Quatre euros, pour un titre qui en coûte $50$ : $4 / 50 = 8$ %. C'est le **rendement du dividende**.
:::

:::predire ref=K08 kp=FIN-101.C1:action confiance=oui titre="Le matin du dividende"
Pour chacune de ses actions, quatre euros tombent sur le compte d'Ana. Elle n'a rien fait. Un cadeau ?
--- apres ---
L'argent change de poche : il quitte la société, qui vaut donc moins. Ce jour s'appelle le **détachement** du dividende. Dans la vraie vie, d'autres nouvelles tombent le même matin, et la baisse n'est qu'approchée.
:::

:::manipuler modele=fonction famille=option ref=K09 kp=FIN-101.C1:droits titre="La société ferme : que reste-t-il ?" k=100 prime=0 x=200 x_min=0 x_max=200 x_pas=10 nom_x="vente de tout" nom_y="part des actionnaires" unite_x=M€ unite_y=M€ sans=formule masquer=image,seuil
La société doit $100$ M€ à ses prêteurs : c'est le repère K. Ils passent d'abord. Baisse ce que rapporte la vente et surveille la part des actionnaires.
--- apres ---
Sous $100$ M€, la part est nulle dans une infinité de cas, mais elle ne passe pas sous zéro. C'est la **responsabilité limitée** : l'actionnaire peut perdre toute sa mise, pas davantage. Au-dessus de la dette, tout est pour lui, sans plafond.
:::

:::carte ref=K10 kp=FIN-101.C1:action titre="À toi : l'enveloppe d'Ana"
On ouvre la première enveloppe. Ana avait choisi Corvane pour ses $8$ %. Compte deux choses : l'argent déjà reçu, et ce que valent ses actions maintenant.
--- apres ---
Huit pour cent de dividende, et une perte quand même. Un rendement du dividende ne dit rien du cours de demain. Bilal, lui, a choisi la prudence. A-t-il fait mieux ?
:::

## L'obligation : un titre de créance {#S3}

:::predire ref=K11 kp=FIN-101.C1:taux confiance=oui titre="Le vieux papier de Bilal"
Bilal a besoin de son argent aujourd'hui. Il te propose son titre. Au guichet d'à côté, on vend des titres tout neufs.
--- apres ---
Personne n'a changé le papier de Bilal. C'est le reste du monde qui a changé, et son prix doit suivre.
:::

:::carte ref=K12 kp=FIN-101.C1:obligation lire=def-obligation figure=echeancier titre="Tout est écrit le premier jour"
Une **obligation** est un prêt en morceaux. Le **nominal** est la somme prêtée, rendue à la fin. Le **coupon** est l'intérêt de l'année, un pourcentage du nominal. L'**échéance** est la date où l'on rend.
:::

:::manipuler modele=fonction famille=affine ref=K13 kp=FIN-101.C1:taux titre="Cherche le prix juste" m=-1 p=1014 x=1000 x_min=950 x_max=1050 x_pas=5 compare=affine compare_m=0.04 compare_p=0 nom_a="ce titre" nom_b="ailleurs, à 4 %" nom_x="prix payé" nom_y="gain en un an" unite_x=€ unite_y=€ sans=formule,racines masquer=m
Ce titre rendra $1\,014$ € dans un an. Payé $1\,000$ €, il fait gagner $14$ €. Ailleurs, la même somme en rapporte $40$. Baisse le prix jusqu'à ce que les deux gains soient égaux.
--- apres ---
Quand on gagnait $1{,}4$ % partout, il valait $1\,000$ €. À $4$ %, moins. Taux en hausse, prix en baisse : c'est le **risque de taux**.
:::

:::estompe ref=K14 kp=FIN-101.C1:taux montrer=1 parties=b,c figure=balancoire titre="Quand l'émetteur fait peur"
Le taux exigé et le prix sont sur la même balançoire. Ici, c'est l'émetteur qui inquiète : les acheteurs exigent plus. À un an de la fin : prix × (1 + taux exigé) = somme versée.
--- etape but="Compter ce qui sera versé" ---
Le coupon et le nominal : $45 + 1\,000 = 1\,045$ €.
--- etape but="Trouver le prix qui rapporte 10 %" ---
$P \times 1{,}10 = 1\,045$, donc $P = 1\,045 / 1{,}10 = 950$ €.
--- etape but="Mesurer la chute" ---
$50$ € de moins que $1\,000$ € : le prix est $5$ % sous le nominal.
:::

:::piege ref=K15 kp=FIN-101.C1:taux confiance=oui titre="Et si on ne vend pas ?"
Samia possède un titre du même genre. Ce matin, son application l'affiche en rouge.
--- apres ---
La baisse ne coûte qu'à celui qui vend avant la fin. Garder n'est pourtant pas gratuit : pendant ce temps, les autres gagnent $5$ %.
:::

:::carte ref=K16 kp=FIN-101.C1:obligation lire=def-rendement-courant titre="Payer moins, toucher autant"
Une obligation se cote en **pourcentage du nominal** : cotée $80$, un titre de $1\,000$ € se paie $800$ €. Le coupon, lui, ne bouge pas. Le **rendement courant** divise le coupon annuel par le prix payé. Il oublie ce que tu gagnes ou perds au remboursement.
:::

:::classer ref=K17 kp=FIN-101.C1:obligation titre="Quatre façons de perdre avec un prêt"
« Une obligation, c'est sans risque. » Voici quatre mauvaises journées. Trouve chaque fois le coupable.
--- apres ---
Un seul de ces risques vient de l'émetteur lui-même. Les trois autres frappent aussi le prêt fait au plus sérieux des emprunteurs.
:::

:::carte ref=K18 kp=FIN-101.C1:taux titre="À toi : l'enveloppe de Bilal"
Deuxième enveloppe. Le coupon est déjà sur son compte. Cherche ensuite ce qu'un acheteur paierait aujourd'hui pour le dernier versement.
--- apres ---
Bilal a gagné moins que son coupon : la baisse du prix en a mangé une partie. Le livret de Driss lui a donné $20$ €. Le prêteur prudent a fait moins bien, cette année-là.
:::

:::recap refs=P1,P2,K06 kp=FIN-101.C1:action titre="Sans regarder"
:::

## Les indices boursiers : mesurer un marché {#S4}

:::predire ref=K19 kp=FIN-101.C1:indice confiance=oui titre="Trois sociétés, un seul nombre"
Voici ce que contient l'enveloppe de Chloé : un fonds qui copie ce petit marché. La plus grosse société baisse, les deux autres montent. Et l'ensemble ?
--- apres ---
Tu viens de calculer un indice. La grande perd peu en pourcentage, mais son pourcentage porte sur beaucoup d'argent.
:::

:::carte ref=K20 kp=FIN-101.C1:indice lire=def-indice figure=trois-poids titre="De l'argent aux points"
Un **indice boursier** suit la valeur d'un panier d'actions. On lui donne une valeur ronde au départ, puis il bouge comme le panier. Quand chaque société compte selon sa taille, c'est une **pondération par la capitalisation**.
:::

:::manipuler modele=fonction famille=affine ref=K21 kp=FIN-101.C1:indice titre="Une géante contre toutes les autres" m=0.4 p=2.4 x=-20 x_min=-20 x_max=10 x_pas=1 nom_x="cours de la géante" nom_y="indice" unite_x=% unite_y=% nom_zero="indice inchangé à" sans=formule masquer=racines
Une société pèse $40$ % de l'indice. Toutes les autres montent de $4$ %. Fais remonter la géante et cherche où l'indice revient à zéro.
--- apres ---
Une seule baisse a effacé la hausse de toutes les autres. Un indice de quarante noms peut dépendre de deux ou trois. Regarde les poids avant de parler du « marché ».
:::

:::estompe ref=K22 kp=FIN-101.C1:indice montrer=1 parties=b,c titre="Peser, mesurer, mélanger"
Exemple fictif, deux sociétés. La première étape est faite : le poids vient de la valeur totale du départ, pas du prix d'une action.
--- etape but="Peser chaque société" ---
A : $40 \times 25 = 1\,000$ M€. B : $30 \times 100 = 3\,000$ M€. Poids : $25$ % et $75$ %.
--- etape but="Mesurer chaque mouvement" ---
A : $30 / 25 - 1 = +20$ %. B : $96 / 100 - 1 = -4$ %.
--- etape but="Mélanger selon les poids" ---
$0{,}25 \times 20 - 0{,}75 \times 4 = 5 - 3 = +2$ %.
--- etape but="Contrôler par le total" ---
$40 \times 30 + 30 \times 96 = 4\,080$ M€, contre $4\,000$ au départ : $+2$ %.
:::

:::piege ref=K23 kp=FIN-101.C1:indice confiance=oui titre="Deux journaux, deux chiffres"
Même marché, même jour, mêmes cours. Pourtant les deux titres du matin ne disent pas la même chose.
--- apres ---
Compter chaque société autant, c'est l'**équipondération**. Il existe une troisième recette : le Dow Jones additionne les prix des actions, sans regarder la taille. Un indice est une recette : lis-la avant de citer le résultat.
:::

:::predire ref=K24 kp=FIN-101.C1:dividendes confiance=oui titre="Ce que l'indice ne voit pas"
Souviens-toi du matin du dividende : l'argent sort de la société, le cours baisse, et l'indice avec lui.
--- apres ---
Voilà d'où viennent les $6$ % de Chloé. Le journal annonce la hausse des cours. Le propriétaire, lui, a aussi encaissé les dividendes.
:::

:::carte ref=P4 kp=FIN-101.C1:dividendes titre="Pour de vrai : le même panier, deux mesures"
Un **indice de prix** ne suit que les cours : c'est le S&P 500 des journaux, ou le CAC 40. L'autre version, **dividendes réinvestis**, rachète des actions avec chaque dividende. SPY est un fonds qui copie le S&P 500. Entre deux pourcentages, l'écart se compte en **points**.
--- apres ---
Ce fonds n'a pas battu son indice. L'écart vient surtout des dividendes, moins les frais. C'est le passé d'une seule année : il ne dit rien de la suivante.
:::

:::recap refs=P3,K08,K24 kp=FIN-101.C1:dividendes titre="Sans regarder"
:::

## Les ETF : répliquer un indice {#S5}

:::predire ref=K25 kp=FIN-101.C1:etf confiance=oui titre="La même faillite, deux voisines"
Une société ferme ses portes. Inès et Jade apprennent la nouvelle au même moment.
--- apres ---
C'est la **diversification** : ne pas laisser une seule nouvelle décider de tout. Acheter soi-même des centaines d'actions coûterait cher. Un fonds le fait pour des milliers de gens à la fois.
:::

:::carte ref=K26 kp=FIN-101.C1:etf lire=def-etf titre="Un panier vendu en parts"
Un **ETF** est un fonds dont les parts s'échangent en bourse. Presque tous copient un indice, sans chercher à le battre. La **valeur liquidative** dit ce que contient une part : tout ce que le fonds possède, moins ce qu'il doit, divisé par le nombre de parts.
:::

:::carte ref=K27 kp=FIN-101.C1:etf titre="Un euro qui traîne par terre"
La part se vend un euro plus cher que ce qu'elle contient. Les professionnels appelés **participants autorisés** vont s'en occuper. Ils ne vendent que ce qu'ils ont en main.
--- apres ---
En vendant, ils font baisser le cours vers $51$ €. S'il passe trop bas, ils font le chemin inverse. Personne ne surveille le prix : l'envie de ramasser cet euro suffit.
:::

:::predire ref=K28 kp=FIN-101.C1:etf confiance=oui titre="1,3 % d'écart, presque rien ?"
Deux fonds copient le même indice. Un seul chiffre les sépare, écrit en petit : les **frais courants**, prélevés chaque année sur tout l'argent du fonds.
--- apres ---
Les frais ne se retirent pas une fois. Ils se multiplient, année après année, sur le capital **et** sur ce qu'il aurait rapporté.
:::

:::manipuler modele=fonction famille=exponentielle ref=K29 kp=FIN-101.C1:etf titre="Quand l'écart avale la mise" u0=10000 taux=0.068 compare=exponentielle compare_u0=10000 compare_taux=0.054 x=0 x_min=0 x_max=40 x_pas=1 lettre=n nom_a="petits frais" nom_b="gros frais" nom_x="années" nom_y="placement" unite_x=ans unite_y=€ sans=formule
Même départ : $10\,000$ €. Une fois les frais payés, l'un gagne $6{,}8$ % par an, l'autre $5{,}4$ %. Fais avancer les années et surveille l'écart entre les deux lignes.
--- apres ---
À dix ans, l'écart n'est que de $2\,400$ €. Douze ans plus tard, il a quadruplé. Et aucune facture n'arrive : les frais sont pris dans le fonds, sans bruit. Un taux constant est une hypothèse de calcul : un vrai marché monte et descend.
:::

:::carte ref=K30 kp=FIN-101.C1:etf titre="À toi : l'enveloppe de Chloé"
Troisième enveloppe. L'indice d'abord, les frais ensuite. Ils portent sur la valeur de **fin d'année**, gain compris.
--- apres ---
Un ETF fait un peu moins bien que son indice, à cause des frais. C'est attendu : il promet une copie, pas un exploit.
:::

:::piege ref=K31 kp=FIN-101.C1:etf confiance=oui titre="Cinq cents sociétés : à l'abri ?"
Pour de vrai, cette fois. La faillite d'une société ne lui ferait presque rien. Et une mauvaise nouvelle pour tout le monde ?
--- apres ---
Diversifier protège du malheur d'une société, pas de la peur de tous : c'est le **risque de marché**. Cinq jours plus tard, le même fonds gagnait $10{,}50$ % en une séance.
:::

:::recap refs=P5,K12,K21 kp=FIN-101.C1:etf titre="Sans regarder"
:::

## Comme en entretien : ce qu'il faut retenir {#S6}

:::piege ref=K32 kp=FIN-101.C1:action confiance=oui titre="« 16 % par an, j'achète ? »"
Un client t'appelle, tout excité par un chiffre lu sur un site. Avant de répondre, retrouve d'où vient ce chiffre.
:::

:::carte ref=K33 kp=FIN-101.C1:taux titre="Un an, ou dix ans ?"
La question préférée des salles de marché. Compte combien d'années chaque prêteur va subir son coupon trop faible.
:::

:::carte ref=K34 kp=FIN-101.C1:indice titre="Sans calculette"
Une très grosse société publie de mauvais résultats. Le recruteur veut un chiffre, et la façon dont tu l'obtiens.
:::

:::carte ref=K36 kp=FIN-101.C1:etf titre="« Où est passé mon argent ? »"
Un épargnant compare son compte avec le journal américain. Il pense à une erreur de la banque.
:::

:::pont ref=K35 kp=FIN-101.C1:droits domaine=maths titre="Pile ou face sur une société"
Reviens à la ligne brisée de la société qui ferme. Deux avenirs possibles, une chance sur deux. Attention à l'ordre des opérations : que calcules-tu d'abord ?
--- apres ---
La moyenne d'une ligne brisée n'est pas la ligne brisée de la moyenne. Cette idée porte tout le calcul des **options**, que tu verras dans un prochain module.
:::
