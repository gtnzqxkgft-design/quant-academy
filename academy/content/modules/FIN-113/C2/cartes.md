## Une tonne a un prix {#S1}

:::mission ref=K01 kp=FIN-113.C2:repercussion retour=S5 titre="« Notre marge restera à quinze pour cent »"
Neuf heures. Le directeur commercial veut promettre un chiffre au conseil, et ta signature sera en bas de la page. Réponds au jugé : à midi, tu corrigeras ce chiffre au dixième près.

Ici, **résultat** veut dire résultat d'exploitation, et **marge**, ce résultat divisé par les ventes.
--- apres ---
Faire payer tout le coût aux clients garde les euros, pas le pourcentage : les ventes gonflent, le résultat non. Quand on te promet une marge, demande si l'on parle d'euros ou de pour cent.
:::

:::predire ref=K02 kp=FIN-113.C2:cout confiance=oui titre="« Trois cent mille tonnes, on est morts »"
Le directeur de la papeterie a posé une multiplication sur un coin de table. La directrice financière sort la lettre de l'État et lui demande de recommencer.
--- apres ---
Seules les tonnes **sans** quota gratuit se paient. Le directeur multipliait sa facture par cinq. Et les $240\,000$ autres : valent-elles quelque chose ? Garde la question, elle revient dans trois cartes.
:::

:::carte ref=K03 kp=FIN-113.C2:cout lire=def-payantes titre="Les tonnes payantes"
**Tonnes payantes** : tonnes émises, moins quotas reçus gratuitement. **Coût du carbone** : tonnes payantes × prix $c$ de la tonne. En général, on ne compte ici que le **périmètre 1** : ce qui brûle ou s'échappe chez l'entreprise. La règle exacte dépend du pays.
:::

:::classer ref=K04 kp=FIN-113.C2:cout titre="Qu'est-ce qui est décidé d'avance ?"
Pour faire payer une tonne, un État fixe en principe **une** chose : son prix, ou le nombre de tonnes. L'autre bouge toute seule. Cinq phrases entendues à la radio (exemples fictifs).
--- apres ---
Prix fixé d'avance : c'est une **taxe**, et le nombre de tonnes s'ajuste. Nombre fixé d'avance : c'est un **marché de quotas**, et le prix bouge. L'Union européenne a un marché de quotas ; un pays peut avoir les deux systèmes côte à côte.
:::

:::piege ref=K05 kp=FIN-113.C2:cout confiance=oui titre="Tout est couvert"
Cette année, la papeterie a exactement autant de quotas gratuits que de tonnes. Un technicien propose quand même un filtre.
--- apres ---
Un quota reçu gratuitement vaut son prix dès qu'on peut le revendre. L'utiliser, c'est renoncer à $70$ €. Les économistes appellent cela un **coût d'opportunité** : ce que rapporterait la meilleure autre façon de s'en servir.
:::

:::estompe ref=K06 kp=FIN-113.C2:cout montrer=1 parties=b,c titre="Un four mieux réglé"
Feuillane, l'an prochain. La première ligne est faite. À la fin, tu sauras si le réglage vaut son prix.
--- etape but="Compter les tonnes payantes" ---
$290\,000 - 240\,000 = 50\,000$ t.
--- etape but="La facture si rien ne change" ---
$50\,000 \times 65 = 3\,250\,000$ €, soit $3{,}25$ M€.
--- etape but="Ce que le réglage fait gagner" ---
Chaque tonne évitée coûte $48$ € et économise $65$ € : $20\,000 \times (65 - 48) = 340\,000$ €.
:::

:::recap refs=K03,P1 kp=FIN-113.C2:cout titre="Sans regarder"
:::

## Qui encaisse le choc ? {#S2}

:::predire ref=K07 kp=FIN-113.C2:poids confiance=oui titre="« Nous gagnons presque trois fois plus qu'eux »"
Deux directeurs à la même table. Celui de la tuilerie regarde la marge de son voisin, et sourit : « Nous, on tiendra. »
--- apres ---
La marge dit ce qu'il y a à perdre. Elle ne dit pas à quelle vitesse on le perd. Va chercher le nombre qui manque.
:::

:::manipuler modele=fonction famille=affine ref=K08 kp=FIN-113.C2:poids titre="Deux marges, deux pentes" m=-0.16 p=14 x=0 x_min=0 x_max=90 x_pas=5 compare=affine compare_m=-0.01 compare_p=5 nom_a=tuilerie nom_b=pâtes nom_x="prix de la tonne" nom_y=marge unite_x=€ unite_y=% sans=racines,formule
Fais monter le prix de la tonne, de cinq en cinq. La tuilerie part de plus haut. Jusqu'où reste-t-elle devant ?
--- apres ---
Au-delà, la tuilerie gagne moins par euro vendu que son voisin si maigre au départ. La hauteur ne suffit pas : il faut aussi la **pente**. Et cette pente vient du nombre de tonnes payantes derrière chaque euro vendu.
:::

:::carte ref=K09 kp=FIN-113.C2:poids lire=def-poids titre="Le poids du carbone"
$i$ : les tonnes payantes par euro de ventes. C'est une **intensité**, écrite en **kg par euro**. $c$ : le prix de la tonne. Leur produit $ic$ est le **poids du carbone** : la part des ventes que le carbone mange. Un kilo par euro, à $1$ € la tonne, en mange $0{,}1$ %.
:::

:::exemple ref=K10 kp=FIN-113.C2:poids pourquoi_apres=3 titre="Grésane, à cinquante euros la tonne"
Exemple fictif. Grésane vend pour $250$ M€ et gagne $35$ M€ avant carbone (marge de $14$ %). Elle doit payer $400\,000$ t, à $50$ € l'une. Elle ne touche pas à ses tarifs.
--- etape but="Le coût, en millions" ---
$400\,000 \times 50 = 20$ M€.
--- etape but="Son poids dans les ventes" ---
$20 / 250 = 8$ %.
--- etape but="La marge qui reste" ---
$14 - 8 = 6$ %.
--- etape but="Le prix qui effacerait tout" ---
$35$ M€ de résultat pour $400\,000$ t : $c^* = 87{,}5$ € par tonne. Avec les taux : $c^* = m / i$, la marge divisée par les tonnes par euro.
:::

:::estompe ref=K11 kp=FIN-113.C2:poids montrer=1 parties=b,c titre="Épivent, à toi"
Le fabricant de pâtes maintenant, avec un prix plus élevé. Le premier nombre est donné.
--- etape but="Les kilos par euro" ---
$30\,000$ t font $30$ millions de kg, pour $300$ millions d'euros : $0{,}1$ kg par euro.
--- etape but="La marge à 80 €" ---
Coût : $30\,000 \times 80 = 2{,}4$ M€, soit $0{,}8$ % des ventes. Il reste $5 - 0{,}8 = 4{,}2$ %.
--- etape but="Le prix qui effacerait tout" ---
$15$ M€ de résultat pour $30\,000$ t : $500$ € par tonne.
:::

:::carte ref=K12 kp=FIN-113.C2:poids titre="À toi : laquelle tombe la première ?"
Une banque a prêté à quatre sociétés. Elle veut savoir laquelle appeler en premier, et te tend quatre fiches : deux nombres sur chacune.
--- apres ---
Une grosse marge ne protège pas à elle seule. Ce qui protège, c'est une grosse marge **par tonne payante**. L'imprimerie, la plus maigre des quatre, est la dernière debout.
:::

:::pont ref=K13 kp=FIN-113.C2:poids domaine=finance titre="Pour de vrai : la question retournée"
Une société cotée, Thermador Groupe. Ses émissions ne sont pas dans les documents de ce cours. On peut quand même poser une question utile : combien faudrait-il de tonnes pour lui faire mal ?
--- apres ---
Est-elle loin de ce $1{,}18$ kg par euro ? Seul son rapport le dit, et tu sais maintenant quel nombre y chercher. Ce calcul ne dit pas s'il faut acheter l'action.
:::

:::recap refs=K09,P2 kp=FIN-113.C2:poids titre="Sans regarder"
:::

## Qui paie à la fin ? {#S3}

:::predire ref=K14 kp=FIN-113.C2:repercussion confiance=oui titre="« On passe la moitié, on garde la moitié »"
Le directeur commercial d'un fabricant de béton projette sa note au mur. Trois lignes de calcul. La directrice financière lève la main.
--- apres ---
Faire payer les clients change **deux** nombres : le résultat, et les ventes qui le divisent. Qui n'en corrige qu'un trouve une marge trop belle.
:::

:::carte ref=K15 kp=FIN-113.C2:repercussion lire=def-repercuter figure=cascade-carbone titre="Répercuter, en trois gestes"
**Répercuter** un coût, c'est le mettre dans ses prix (*pass-through*). La part répercutée s'écrit $\theta$ (« thêta »). À volumes égaux : augmente les **ventes** de cette part, retire du **résultat** le reste du coût, puis divise.
:::

:::estompe ref=K16 kp=FIN-113.C2:repercussion montrer=1 parties=b,c,d titre="La formule, sur un seul euro vendu"
Au lieu de millions, prends $1$ € de ventes. Il laisse $m$ de résultat, et le carbone lui coûte $ic$. Avance ligne par ligne.
--- etape but="Le nouveau résultat" ---
Il perd ce que les clients ne paient pas : $m - (1 - \theta)\,ic$.
--- etape but="Les nouvelles ventes" ---
Les clients paient leur part en plus : $1 + \theta\,ic$.
--- etape but="La marge" ---
$\dfrac{m - (1 - \theta)\,ic}{1 + \theta\,ic}$.
--- etape but="Un essai" ---
En haut : $0{,}2 - 0{,}4 \times 0{,}25 = 0{,}1$. En bas : $1 + 0{,}6 \times 0{,}25 = 1{,}15$. Marge : $0{,}1 / 1{,}15 \approx 8{,}7$ %.
:::

:::piege ref=K17 kp=FIN-113.C2:repercussion confiance=oui titre="Deux phrases, une dispute"
Nouvelle réunion chez le fabricant de béton. Les clients ont tout accepté. Le ton monte quand même.
--- apres ---
Le résultat se compte en euros, la marge en %. On paie un dividende avec des euros. On compare deux sociétés avec des taux. Quand quelqu'un dit « on n'a rien perdu », demande : **en quoi ?** Et ne juge pas trop vite : répercuter n'est pas tricher, payer seul n'est pas une vertu. C'est un partage de facture.
:::

:::manipuler modele=fonction famille=affine ref=K18 kp=FIN-113.C2:repercussion titre="La cible qui recule" m=1 p=50 x=0 x_min=0 x_max=80 x_pas=2.5 compare=affine compare_m=0.2 compare_p=100 nom_a=obtenu nom_b="pour garder 20 %" nom_x="hausse des ventes" nom_y=résultat unite_x=M€ unite_y=M€ sans=racines,formule
Trait plein : le résultat obtenu. Tirets : celui qu'il **faudrait** pour garder $20$ %. Augmente la facture des clients jusqu'à ce qu'ils se touchent.
--- apres ---
À $50$, tout le coût est passé, et il manque encore $10$. En montant tes prix, tu fais monter tes ventes, donc le résultat qu'il te faut : la cible recule pendant que tu avances. Ici, il faut faire payer $125$ % du coût.
:::

:::pont ref=K19 kp=FIN-113.C2:repercussion domaine=maths titre="Vendre une affiche en ligne"
Rien à voir avec le béton, en apparence. Tu dessines des affiches. La plateforme garde un pourcentage du prix affiché, pas du prix que tu espérais.
--- apres ---
Sur chaque euro affiché, il te reste $1 - p$ : on **divise** par $1 - p$. Le fabricant fait le même calcul. Sur chaque euro de hausse, il doit garder sa marge ; seul le reste paie le carbone.
:::

:::travail duree=30 titre="Une vraie société, un prix inventé"
Prends la société choisie au premier chapitre, ou une autre. Choisis un prix de la tonne et écris « prix fictif » à côté. Calcule sa marge sans rien répercuter, puis avec la moitié répercutée, à volumes égaux.
--- grille ---
- Les ventes, le résultat d'exploitation et les tonnes portent chacun l'année et la page du rapport.
- Les mots « prix fictif » sont écrits à côté du prix choisi.
- Dans le second calcul, les ventes ont augmenté elles aussi.
- Une phrase dit ce que le calcul ignore : quotas gratuits, clients qui partent, impôt.
--- apres ---
Le rapport ne donne pas les tonnes payantes ? Prends le périmètre 1 entier (les émissions directes), et écris que le coût est sans doute surestimé. Garde cette page : au prochain chapitre, tu chercheras la note de la même société.
:::

:::recap refs=K15,P3 kp=FIN-113.C2:repercussion titre="Sans regarder"
:::

## L'eau, la grêle et la règle {#S4}

:::predire ref=K20 kp=FIN-113.C2:deux-risques confiance=oui titre="« Aucun de nos sites n'est touché »"
Un été sans pluie. Le directeur de l'usine de pâtes rassure le conseil : ses toits sont intacts, ses machines tournent.
--- apres ---
La sécheresse est chez le cultivateur, la hausse chez le meunier, et la perte arrive ici, dans une facture. Pour trouver un risque, on remonte la chaîne des fournisseurs.
:::

:::classer ref=K21 kp=FIN-113.C2:deux-risques titre="Qu'est-ce qui a changé ?"
Cinq nouvelles tombent sur la table du conseil. Ne cherche pas encore si elles sont graves. Demande-toi seulement ce qui a bougé.
--- apres ---
Quand le climat lui-même a frappé, le risque est **physique**. Quand une règle, une technique ou une demande change pour émettre moins, il est **de transition**. Et tout n'est pas un risque climatique.
:::

:::carte ref=K22 kp=FIN-113.C2:deux-risques lire=def-deux-risques titre="Trois questions pour chaque risque"
**Physique** : le climat touche un site, une récolte, une route ; d'un coup (une crue) ou peu à peu (la mer qui monte). **De transition** : pour émettre moins, une règle, une technique ou une demande change. Pour chacun : **quand** ? **quelle ligne** du compte de résultat ? **quelle donnée** pour le chiffrer ?
:::

:::predire ref=K23 kp=FIN-113.C2:poste confiance=oui titre="Un four condamné, qui tourne encore"
Calcastre reçoit le texte d'une nouvelle règle. « Quatre ans, on a le temps d'y penser », dit le directeur de l'usine.
--- apres ---
Le four servira moins longtemps : ce qui reste de son prix doit se répartir sur moins d'années. La règle s'applique dans quatre ans. Le résultat, lui, la sent dès cette année.
:::

:::estompe ref=K24 kp=FIN-113.C2:poste montrer=1 parties=b,c titre="Combien, au juste ?"
Rappel : amortir, c'est répartir le prix d'une machine sur ses années de service. La part de l'année s'appelle la dotation.
--- etape but="Ce qui reste à répartir" ---
Chaque année : $60 / 20 = 3$ M€. Déjà comptés : $8 \times 3 = 24$. Il reste $60 - 24 = 36$ M€.
--- etape but="La nouvelle dotation" ---
$36 / 4 = 9$ M€ par an.
--- etape but="L'effet sur le résultat" ---
$9 - 3 = 6$ M€ de moins chaque année.
:::

:::classer ref=K25 kp=FIN-113.C2:poste figure=lignes-touchees titre="Où tombe le coup ?"
Quatre chocs, un compte de résultat. Relie chaque choc à la ligne qu'il touche en premier. La dernière question est la plus importante.
--- apres ---
Dire « le climat est un risque » n'aide personne. Dire quelle ligne bouge, et quand l'argent sort, permet de calculer.
:::

:::carte ref=K26 kp=FIN-113.C2:cout titre="À toi : la cheminée n'a pas bougé"
Une papeterie émet autant que l'an dernier. Pourtant sa facture monte. Retrouve de combien.
--- apres ---
Rien n'a changé dans l'usine ; une règle a bougé. C'est un risque de transition, et on le chiffre avec l'outil du début : compter les tonnes payantes, avant et après.
:::

:::predire ref=K27 kp=FIN-113.C2:rare confiance=oui titre="L'année moyenne"
« En moyenne, la crue ne nous coûte presque rien », dit le comptable au directeur de la carrière. Imagine les vingt résultats, l'un après l'autre.
--- apres ---
La moyenne est exacte, et elle n'arrive jamais. Dix-neuf années sont meilleures ; une est bien pire, et c'est elle qui décide si l'on peut payer les salaires.
:::

:::carte ref=K28 kp=FIN-113.C2:rare lire=def-rare figure=vingt-ans titre="Deux nombres pour un risque rare"
Le **coût moyen par an** sert à comparer des prix sur une longue durée. Le résultat de **l'année du choc** dit si l'entreprise tient. Donne toujours les deux : l'un sans l'autre rassure trop, ou fait trop peur.
:::

:::piege ref=K29 kp=FIN-113.C2:rare confiance=oui titre="Elle vient de passer"
La carrière est à peine nettoyée. Le directeur voit le bon côté des choses.
--- apres ---
Vingt années de suite sans crue : $0{,}95^{20} \approx 0{,}36$. Il y a donc environ $64$ chances sur $100$ d'en voir au moins une en vingt ans. « Une année sur vingt » décrit un rythme, pas un calendrier. Et si le climat change, ce rythme change aussi.
:::

:::carte ref=K30 kp=FIN-113.C2:rare titre="À toi : payer plus que la moyenne ?"
Un assureur pose un contrat sur la table. Le directeur sort sa calculatrice : « Votre prime dépasse le coût moyen de la crue. C'est une mauvaise affaire. » L'assureur sourit. Que sait-il que le directeur oublie ?
:::

:::recap refs=K36,K20,P4 kp=FIN-113.C2:poste titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K31 kp=FIN-113.C2:repercussion titre="À toi : signes-tu, chez Calcastre ?"
Midi. La page est devant toi, et le directeur commercial te tend un stylo, pour ses $15$ %. Calcule trois nombres, puis réponds-lui en deux phrases, à voix haute.
:::

:::carte ref=K32 kp=FIN-113.C2:repercussion titre="À toi : la tonne va doubler"
« Il faudra refaire tous nos calculs », dit la direction. Le recruteur, lui, te pose deux questions courtes, et regarde si tu sors ta calculatrice à la seconde.
:::

:::carte ref=K33 kp=FIN-113.C2:repercussion titre="À toi : et si les clients partent ?"
Jusqu'ici, on supposait que personne ne s'en allait. Le recruteur retire cette hypothèse. Repars des coûts variables et des coûts fixes.
:::

:::carte ref=K34 kp=FIN-113.C2:cout titre="À toi : le four neuf"
Dépenser aujourd'hui pour payer moins pendant dix ans. On ne tient pas compte du temps : un euro dans dix ans compte ici comme un euro d'aujourd'hui.
:::

:::piege ref=K35 kp=FIN-113.C2:cout confiance=oui titre="Deux usines jumelles"
Même four, même filtre, mêmes tonnes. Une seule différence : la lettre de l'État.
--- apres ---
Un prix du carbone n'agit que si une tonne évitée rapporte quelque chose. Avant de dire « elles vont réduire », lis comment les quotas gratuits sont donnés, et repris.
:::
