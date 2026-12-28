## Quatre-vingt-dix millions en caisse {#S1}

:::mission ref=K01 kp=FIN-111.C4:ratio retour=S7 titre="« On a 90 en caisse. Signons. »"
Vendredi, 17 h. L'exploitant solaire attend ta signature, et le directeur des crédits a déjà préparé le virement. Lundi, une contrôleuse de l'autorité qui surveille les banques s'installe chez vous. Réponds au jugé et indique ta confiance.
--- apres ---
Une banque a deux limites : l'argent qu'elle peut envoyer aujourd'hui, et les pertes qu'elle peut encaisser demain. Un crédit use les deux. Ici, c'est la seconde qui dit non.
:::

:::predire ref=K02 kp=FIN-111.C4:ratio confiance=oui titre="« On les met où ? »"
Samedi, message du directeur des crédits : « Elle va vouloir voir les fonds propres exigés. Sur quel compte on les met, avant lundi ? »
--- apres ---
Ce malentendu traîne jusque dans les journaux. « Exiger des fonds propres » ne vide aucune caisse. La contrôleuse ne cherchera pas un compte : elle fera une division.
:::

:::carte ref=K03 kp=FIN-111.C4:ratio lire=def-fonds-propres figure=bilan-tournesol titre="Un crédit part. Qu'est-ce qui bouge ?"
Les **fonds propres** (*own funds*) sont du même côté que les dettes : ils disent **d'où vient** l'argent. En face, cet argent est devenu des réserves, des titres, des crédits, sans étiquette. La vraie règle ne les compte pas tout à fait comme le bilan ; ici, on prend le même nombre.
:::

:::classer ref=K04 kp=FIN-111.C4:levier titre="Trois craintes, trois cadrans"
Une contrôleuse n'a pas le temps de lire dix mille dossiers. Elle a trois craintes, et pour chacune une division qui tient sur un cadran. Devine laquelle.
--- apres ---
Voilà ses trois cadrans : le **ratio de fonds propres**, le **ratio de levier**, le **ratio de liquidité à trente jours**. Les deux premiers demandent si les propriétaires peuvent encaisser les pertes. Le troisième demande si l'on peut payer ce mois-ci.
:::

## Tous les euros prêtés ne pèsent pas pareil {#S2}

:::predire ref=K05 kp=FIN-111.C4:poids confiance=oui titre="Laquelle visites-tu d'abord ?"
Mets-toi à la place de la contrôleuse. Deux banques de même taille, avec les mêmes fonds propres. Avant de calculer, choisis celle où tu irais en premier.
--- apres ---
Le total de l'actif les disait jumelles. Il faut donc un autre total, où ce qui peut mal tourner compte davantage. Comment le fabriquerais-tu ?
:::

:::carte ref=K06 kp=FIN-111.C4:poids lire=def-ponderes figure=largeurs titre="Un total où certains euros comptent moins"
Chaque actif reçoit un **poids**. On multiplie, puis on additionne : ce sont les **actifs pondérés** (*risk-weighted assets*, RWA). C'est une moyenne pondérée dont on ne ferait pas la division. Les poids de ce chapitre sont inventés ; les vrais sont bien plus nombreux.
:::

:::exemple ref=K07 kp=FIN-111.C4:poids pourquoi_apres=3 titre="La banque Tournesol sur la balance"
Exemple fictif. Fonds propres : $70$ M€. Poids inventés : réserves et État $0$ %, logement $40$ %, entreprises $100$ %.
--- etape but="Le plus lourd d'abord : les entreprises" ---
$500 \times 100$ % $= 500$ M€.
--- etape but="Le logement, plus léger" ---
$400 \times 40$ % $= 160$ M€.
--- etape but="Ce que la règle ne fait pas peser" ---
Réserves $90$ et État $110$ : $200 \times 0$ % $= 0$.
--- etape but="Additionner, puis comparer aux fonds propres" ---
Actifs pondérés : $660$ M€. Et $70 / 660$, c'est $10{,}61$ %.
:::

:::estompe ref=K08 kp=FIN-111.C4:poids montrer=1 parties=b,c titre="À toi de peser"
Une banque plus petite. Le logement est déjà sur la balance ; fais le reste.
--- etape but="Peser le logement" ---
$125 \times 40$ % $= 50$ M€.
--- etape but="Additionner les lignes pesées" ---
$50 + 150 + 0 = 200$ M€.
--- etape but="Diviser les fonds propres par ce total" ---
$24 / 200 = 12$ %.
:::

:::piege ref=K09 kp=FIN-111.C4:poids confiance=oui titre="Deux clients, une seule balance"
Lundi, 9 h. La contrôleuse ouvre le registre. « Votre client le plus solide vous a remboursés ce matin. Et vous avez prêté la somme à… celui-ci ? »
--- apres ---
Un poids est une **règle**, la même pour tous. Les vraies règles ont plus de catégories et distinguent mieux les clients, mais aucune balance ne voit tout. Voilà pourquoi la contrôleuse ouvre aussi quelques dossiers.
:::

:::carte ref=K10 kp=FIN-111.C4:ratio lire=def-ratio titre="La place qui reste"
Fonds propres ÷ actifs pondérés : c'est le **ratio de fonds propres** (*capital ratio*). Le surveillant en fixe le minimum. Lis-le à l'envers, et il répond à une question de banquier : combien d'actifs pondérés ces fonds propres peuvent-ils **porter** ? Ce qui n'est pas encore occupé, c'est la place pour prêter.
--- apres ---
Au premier chapitre, quatre murs arrêtaient une banque. En voici un que tu sais mesurer : ses fonds propres.
:::

:::manipuler ref=K11 kp=FIN-111.C4:ratio modele=fonction famille=affine m=-0.04 p=4 x=0 x_min=0 x_max=120 x_pas=5 compare=affine compare_m=-0.1 compare_p=4 nom_a="logements" nom_b="entreprises" nom_x="crédit ajouté" nom_y="fonds propres libres" unite_x=M€ unite_y=M€ sans=formule masquer=racines nom_zero="plus rien à" titre="La coopérative d'habitants"
Elle veut bâtir des logements. Fais grossir son crédit : les $4$ M€ de fonds propres encore libres fondent.
--- apres ---
Pour la même somme, un logement prend deux fois et demie moins de place qu'une entreprise. Une règle de prudence choisit donc un peu, elle aussi, ce qui se construit.
:::

:::recap refs=P1,K06 kp=FIN-111.C4:poids titre="Deux bilans, sans tes notes"
:::

## Le cadran qui ne croit pas aux poids {#S3}

:::predire ref=K12 kp=FIN-111.C4:levier confiance=oui titre="Quarante pour cent"
Sur le bureau de la contrôleuse, une autre banque affiche $40$ %. La tienne est autour de $10$. C'est pourtant ce dossier-là qu'elle a posé au-dessus de la pile.
--- apres ---
Poids zéro ne voulait pas dire perte zéro : une hausse des taux suffit, tu l'as vu au chapitre précédent. Il faut un second cadran, qui ne croie pas aux poids.
:::

:::carte ref=K13 kp=FIN-111.C4:levier lire=def-levier titre="Tout compter, sans trier"
Le **ratio de levier** (*leverage ratio*) divise les fonds propres par **tout** l'actif. Un titre d'État y compte autant qu'un crédit fragile. Il est grossier, et c'est sa force : il marche encore quand le tri s'est trompé. La banque à $40$ % ? $20 / 1\,000 = 2$ %.
:::

:::classer ref=K14 kp=FIN-111.C4:levier titre="Quel cadran sonne ?"
Quatre dossiers, deux minimums. Pas besoin de calculer un seul ratio : demande-toi combien de fonds propres chaque règle exige, puis compare.
--- apres ---
Chaque cadran attrape ce que l'autre laisse passer : trop d'actifs fragiles pour le premier, trop d'actifs réputés sûrs pour le second. Il faut réussir les deux.
:::

:::piege ref=K15 kp=FIN-111.C4:levier confiance=oui titre="Dans le journal de midi"
À la pause, une phrase te gêne. « Levier » : le mot sert pour les banques et pour les entreprises. Encore faut-il savoir ce qu'il compte.
--- apres ---
Pour une entreprise, le levier compte souvent les dettes : c'est **haut** qu'il inquiète. Pour une banque, il compte les fonds propres : c'est **bas** qu'il inquiète. Même mot, sens opposés. Avant de commenter un ratio, demande ce qu'il y a en haut.
:::

:::recap refs=P2,K10 kp=FIN-111.C4:levier titre="Un cadran, puis une place"
:::

## Tenir trente jours {#S4}

:::predire ref=K16 kp=FIN-111.C4:trente-jours confiance=oui titre="« Et si vos clients partent ? »"
Mardi. La contrôleuse referme les dossiers de crédit et regarde la caisse. Tu as deux nombres sous les yeux. Que lui réponds-tu ?
--- apres ---
La bonne comparaison n'est pas avec tous les dépôts, mais avec ce qui part dans un mauvais mois. Reste à le prévoir, ligne par ligne.
:::

:::carte ref=K17 kp=FIN-111.C4:trente-jours lire=def-lcr titre="Trente jours, pas un de plus"
**Ratio de liquidité à trente jours** (*liquidity coverage ratio*, LCR). En haut, les **actifs liquides** : ce que la banque peut utiliser ou vendre tout de suite. En bas, les **sorties nettes** : ce qui part en trente jours dans un mois difficile, moins ce qui rentre. Minimum choisi pour ce chapitre : $100$ %.
:::

:::estompe ref=K18 kp=FIN-111.C4:trente-jours montrer=1 parties=b,c,d titre="Le mauvais mois de Tournesol"
La règle, inventée ici, fixe la part de chacun : les particuliers bougent peu, les sociétés davantage. La première ligne est faite.
--- etape but="Les particuliers" ---
$580 \times 5$ % $= 29$ M€.
--- etape but="Tout ce qui part" ---
$29 + 60 + 16 = 105$ M€.
--- etape but="Retirer ce qui rentre, puis diviser" ---
$105 - 25 = 80$, et $200 / 80 = 250$ %.
--- etape but="Le parc solaire payé" ---
$200 - 60 = 140$, et $140 / 80 = 175$ %.
:::

:::manipuler ref=K19 kp=FIN-111.C4:trente-jours modele=fonction famille=affine m=4 p=20 niveau=200 x=15 x_min=0 x_max=60 x_pas=5 nom_x="sociétés qui partent" nom_y="sorties nettes" unite_x=% unite_y=M€ sans=formule,racines masquer=antecedent titre="Les sociétés s'affolent"
Pousse la part de leurs dépôts qui s'en va, jusqu'à ce que les sorties nettes mangent les $200$ M€ d'actifs liquides.
--- apres ---
Le curseur partait de $15$ %, et tout semblait large. Trois fois plus de départs, et il n'y a plus rien d'avance. Un ratio de liquidité vaut ce que vaut son scénario.
:::

:::piege ref=K20 kp=FIN-111.C4:trente-jours confiance=oui titre="« Intouchables »"
« Deux fois et demie ce qu'il faut : nous sommes intouchables », écrit le directeur des crédits dans son compte rendu. La contrôleuse raye la phrase.
--- apres ---
La banque du chapitre précédent est tombée en deux jours. Ce ratio décrit un mois difficile **prévu**. Il achète du temps pour chercher une solution ; il ne tient pas contre une panique.
:::

:::recap refs=P3,K13 kp=FIN-111.C4:trente-jours titre="Un mois, puis tout l'actif"
:::

## Remonter une aiguille {#S5}

:::predire ref=K21 kp=FIN-111.C4:remonter confiance=oui titre="Il a signé"
Mercredi. Pendant ton déjeuner, le directeur des crédits a signé les soixante millions. L'aiguille du premier cadran a plongé sous la ligne. Il a une idée : « Vendons des titres d'État, ça va remonter. »
--- apres ---
Vendre ce qui ne pèse rien n'allège rien. Une fraction n'a que deux endroits où agir. Lesquels, pour une banque ?
:::

:::carte ref=K22 kp=FIN-111.C4:remonter lire=def-deux-gestes figure=deux-gestes titre="En haut, ou en bas"
**En haut** : ajouter des fonds propres, avec du bénéfice gardé ou l'argent de nouveaux actionnaires. **En bas** : retirer des actifs pondérés, en cédant des crédits ou en prêtant moins. Le premier geste coûte aux propriétaires. Le second coûte aux clients qui n'auront pas leur crédit.
:::

:::classer ref=K23 kp=FIN-111.C4:remonter titre="Cinq idées au tableau"
Réunion de crise. Chacun écrit son idée au tableau blanc, et tout le monde te regarde. Pour chacune : le haut bouge-t-il ? Le bas bouge-t-il ?
--- apres ---
Deux remèdes sur cinq. Les nouveaux dépôts, eux, ont rempli la caisse sans déplacer l'aiguille : encore une fois, de l'argent en plus n'est pas des fonds propres en plus.
:::

:::piege ref=K24 kp=FIN-111.C4:remonter confiance=oui figure=trois-cadrans titre="Un remède, trois aiguilles"
Le trésorier lève la main : « Empruntons pour deux ans, et gardons l'argent. Au moins, ça ne fait de mal à personne. » Cette fois, regarde les trois cadrans ensemble.
--- apres ---
Une aiguille monte, une autre descend, la troisième dort. Une banque se règle à trois cadrans : un remède qui en soigne un peut en abîmer un autre.
:::

:::pont ref=K25 kp=FIN-111.C4:remonter domaine=maths titre="La même chose en haut et en bas"
Autre idée du trésorier : rendre tout de suite une dette qui tombait ce mois-ci. L'argent disponible baisse, les sorties prévues aussi, du même montant. Oublie la banque une minute, et regarde la fraction.
--- apres ---
Une banque à l'aise peut donc rendre une dette en avance la veille d'un contrôle, et **embellir** son ratio de liquidité. Une banque juste sous la ligne s'enfonce avec le même geste. Deux essais ne suffisent pas : prouvons-le.
:::

:::carte ref=K26 kp=FIN-111.C4:remonter titre="Le prouver pour toutes les banques"
Pour savoir si un nombre a monté, on regarde le **signe** de la différence. Le reste est du calcul de fractions : quatre étapes, ici mélangées.
--- apres ---
Tout tient dans $L-S$ : au-dessus de $100$ %, il est positif ; en dessous, négatif. Le montant remboursé ne choisit pas le sens, il choisit seulement l'ampleur.
:::

:::recap refs=P4,K11 kp=FIN-111.C4:remonter titre="Ce qui manque, ce qui reste"
:::

## Lire la règle à sa source {#S6}

:::predire ref=K27 kp=FIN-111.C4:source confiance=oui titre="« Ce dix pour cent, il sort d'où ? »"
Jeudi. La contrôleuse pose la question sans lever les yeux. Tu fouilles tes favoris, et tu trouves trois papiers.
--- apres ---
Un chiffre exact en 2019 peut être faux aujourd'hui, et un chiffre voté peut ne pas s'appliquer encore. La date fait partie de la règle.
:::

:::carte ref=K28 kp=FIN-111.C4:source lire=def-qui-ecrit titre="Qui écrit, qui surveille"
Le **Comité de Bâle** réunit banques centrales et surveillants de nombreux pays : ils s'accordent sur des normes. L'Union européenne les reprend dans un **règlement**, qui s'applique directement, et une **directive**, que chaque pays transpose dans son droit. La Banque centrale européenne surveille directement les plus grandes banques de la zone euro ; les autorités nationales suivent les autres.
:::

:::carte ref=K29 kp=FIN-111.C4:source titre="Cinq gestes avant d'écrire un chiffre"
Une **version consolidée**, c'est le texte officiel avec toutes ses modifications déjà intégrées, à une date donnée. Elle sert à lire ; ce qui fait foi reste le Journal officiel. Tu en auras besoin au deuxième geste.
--- apres ---
Le chiffre arrive en dernier, quand tout le reste est sûr. Dans l'autre sens, le piège est prêt : on a un chiffre en tête, et l'on cherche un texte qui lui ressemble.
:::

:::piege ref=K30 kp=FIN-111.C4:source confiance=oui titre="La note partira sans toi"
Tu rends ta note vendredi, tu es en congé lundi. La contrôleuse la lira, et elle ne pourra pas t'appeler.
--- apres ---
$10$ % **de quoi**, selon **quel texte**, à **quelle version** : trois précisions, et n'importe qui peut refaire ton chemin. Sans elles, un chiffre est un souvenir.
:::

:::travail duree=20 titre="Ouvrir la vraie règle"
Les $10$ % de ce chapitre sont inventés. Va lire le vrai minimum : ouvre le règlement (UE) n° 575/2013, version consolidée, sur EUR-Lex, le site officiel du droit de l'Union. Trouve l'article sur les exigences de fonds propres. Recopie, date, compare.
--- grille ---
- Le ou les pourcentages sont recopiés avec le numéro de l'article.
- La date de la version consolidée est notée, avec la date de ta lecture.
- Tu as écrit en face de chaque pourcentage par quoi on divise : actifs pondérés, ou autre chose.
- Une ligne compare avec les 10 % inventés du chapitre.
--- apres ---
Tu as sans doute trouvé plusieurs pourcentages : la règle distingue la qualité des fonds propres. D'autres étages s'ajoutent, dont une exigence propre à chaque banque. Une banque qui entame ces étages-là ne ferme pas le lendemain : selon le texte, elle limite ses dividendes et présente un plan.
:::

:::recap refs=P5,K19 kp=FIN-111.C4:source titre="Une date, puis des départs"
:::

## Comme en entretien {#S7}

:::carte ref=K31 kp=FIN-111.C4:ratio titre="Un bilan, une minute"
La contrôleuse est repartie. Autre bureau, autre regard : un recruteur pousse une feuille vers toi. « Dites-moi où en est cette banque. » Commence par le bas de la fraction.
:::

:::carte ref=K32 kp=FIN-111.C4:remonter titre="Vendre à perte pour remonter"
« Elle est à neuf pour cent. Combien de crédits doit-elle céder ? » Une réponse vient tout de suite. Vérifie-la avant de l'annoncer : l'acheteur a demandé un rabais.
:::

:::carte ref=K33 kp=FIN-111.C4:trente-jours titre="Deux trésoriers, une même idée"
Même geste, même montant, le même jour. L'un des deux va regretter. Lequel, et comment l'expliques-tu en une phrase ?
:::

:::piege ref=K34 kp=FIN-111.C4:ratio confiance=oui titre="« Douze pour cent au coffre »"
« Expliquez-moi ça comme à un ami, à table. » Le recruteur ne cherche plus un calcul. Il écoute si tu as compris.
:::

:::carte ref=K35 kp=FIN-111.C4:source titre="« Et en Europe, c'est combien ? »"
Il se lève, te tend la main, puis se ravise. Une dernière, pour la route.
--- apres ---
Dix, cinq, cent, quarante : ces nombres ont été choisis pour les exercices, n'en récite aucun. Ce que tu emportes, c'est la forme des trois fractions, et le chemin jusqu'au texte. La contrôleuse, elle, revient dans un an ; ta première décision t'attend juste après.
:::
