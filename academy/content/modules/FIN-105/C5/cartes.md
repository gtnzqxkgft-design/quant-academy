## Le prix de revente, c'est qui ? {#S1}

:::mission ref=K01 kp=FIN-105.C5:implicite retour=S6 titre="Le procès d'un prix"
Te voilà dans un jury. L'accusé n'est pas une personne, c'est un prix : l'action Pétillor, numéro un des sodas. Son avocat, un analyste, plaide en trois mots : « C'est raisonnable. » Il ne dit pas ce que ce prix promet. Réponds au jugé, puis indique ta confiance.
--- apres ---
Un cours cache une hypothèse de croissance. Retourne la formule pour la lire, puis demande si une entreprise peut tenir ce rythme sans fin.
:::

:::predire ref=K02 kp=FIN-105.C5:revente titre="« Moi, je revends dans un an »"
Premier témoin : Gustave, actionnaire de l'eau minérale Sormelle. Il achète aujourd'hui, il revendra l'an prochain. « Les dividendes de dans trente ans ? Ils ne me regardent pas. » La salle approuve.
--- apres ---
Gustave dit vrai : il ne touchera aucun dividende lointain. Mais son acheteuse y pensera, et l'acheteur de son acheteuse aussi. Les dividendes lointains arrivent chez lui déguisés en prix de revente.
:::

:::carte ref=K03 kp=FIN-105.C5:revente titre="À toi : combien Gustave peut-il payer ?"
Gustave n'attend que deux sommes, et elles arrivent le même jour : le dividende, puis l'argent de la revente. Il exige le rendement qu'il trouverait ailleurs pour le même risque. Tu sais ramener une somme d'un an.
:::

:::estompe ref=K04 kp=FIN-105.C5:revente montrer=1 parties=b,c,d titre="Et Irma, qui lui rachète l'action ?"
Dans un an, Gustave vend à Irma. Elle fait le même calcul que lui, un an plus tard, car elle aussi revendra. Suis l'action de main en main. La première étape est faite : elle retombe pile sur le prix que Gustave espérait.
--- etape but="Ce qu'Irma paiera à Gustave, dans un an" ---
$\dfrac{2{,}46 + 63{,}04}{1{,}065} = 61{,}50$ €.
--- etape but="Les deux dividendes, vus d'aujourd'hui" ---
$\dfrac{2{,}40}{1{,}065} + \dfrac{2{,}46}{1{,}065^2} = 2{,}25 + 2{,}17 = 4{,}42$ €.
--- etape but="La revente d'Irma, vue d'aujourd'hui" ---
$\dfrac{63{,}04}{1{,}065^2} = 55{,}58$ €.
--- etape but="Le prix d'aujourd'hui, avec deux propriétaires" ---
$4{,}42 + 55{,}58 = 60{,}00$ € : le même qu'avec Gustave seul.
:::

:::piege ref=K05 kp=FIN-105.C5:revente confiance=oui titre="Un an, ou trente ans"
Gustave garde ses actions un an. Sa tante, elle, les garde trente ans et encaisse trente dividendes. Ils veulent la même action, ont lu les mêmes prévisions et exigent le même taux.
--- apres ---
La tante reçoit beaucoup de dividendes et une petite revente. Gustave, l'inverse. La somme ne change pas : la durée pendant laquelle on garde l'action déplace la valeur d'une poche à l'autre, sans en créer.
:::

:::carte ref=K06 kp=FIN-105.C5:revente lire=def-valeur figure=barres-dividendes titre="De main en main, jusqu'au bout"
Prolonge la chaîne : la part de la revente fond, il ne reste que des dividendes. La **valeur d'une action** est la somme de tous ses dividendes futurs, ramenés à aujourd'hui au taux $k$, exigé par les actionnaires.
:::

## Une file sans fin qui grandit {#S2}

:::predire ref=K07 kp=FIN-105.C5:gordon titre="Une infinité de dividendes"
Sormelle ne compte pas fermer. Chaque année, elle relève son dividende de $2{,}5$ %, et la chaîne des acheteurs n'a pas de dernier maillon. Le président du tribunal te demande la somme de **tous** ces dividendes. Tous.
--- apres ---
Chaque année, le dividende gagne $2{,}5$ %, et l'attente en coûte $6{,}5$. Vu d'aujourd'hui, il rapetisse donc : on le multiplie par $\dfrac{1{,}025}{1{,}065}$, soit $0{,}962$. Des morceaux de plus en plus petits peuvent tenir, tous, dans un nombre fini.
:::

:::manipuler modele=limite u="60*(1-(1.025/1.065)^n)" limite=60 epsilon=30 epsilon_crans=6,15,30 rang=1 rang_min=1 rang_max=80 rang_pas=1 n_max=100 y_min=0 y_max=70 unite_y=€ sans=formule ref=K08 kp=FIN-105.C5:gordon titre="Quatre-vingt-dix pour cent, en combien d'années ?"
Toute la file vaut $60$ €. Ici, le terme de rang $N$ est la somme des $N$ premiers dividendes, vus d'aujourd'hui. Règle l'écart permis $\varepsilon$ sur $6$ €, puis monte $N$ jusqu'à ce que la somme entre dans la bande et n'en sorte plus.
--- apres ---
Plus d'une vie de travail. Les dix prochaines années n'apportent que $19$ € sur $60$. Acheter une action, c'est surtout acheter un avenir lointain : donc des hypothèses.
:::

:::estompe ref=K09 kp=FIN-105.C5:gordon montrer=1 parties=b,c titre="D'une infinité de termes à une seule division"
Personne n'additionne une infinité de nombres. On en additionne $n$, exactement, puis on regarde ce qui s'efface quand $n$ grandit. Le premier geste est la somme géométrique que tu connais.
--- etape but="Additionner n dividendes" ---
$V_n = \dfrac{D_1}{1 + k} \times (1 + q + \dots + q^{n-1}) = \dfrac{D_1}{1 + k} \times \dfrac{1 - q^n}{1 - q}$, car $q \neq 1$.
--- etape but="Simplifier le bas" ---
$(1 + k)(1 - q) = (1 + k) - (1 + g) = k - g$. Donc $V_n = \dfrac{D_1}{k - g} \times (1 - q^n)$.
--- etape but="Laisser n grandir" ---
Comme $g < k$, on a $0 < q < 1$, et $q^n$ s'efface. Il reste $\dfrac{D_1}{k - g}$.
:::

:::carte ref=K10 kp=FIN-105.C5:gordon lire=prop-gordon titre="Toute la file, en une division"
**Gordon-Shapiro** : $P_0 = \dfrac{D_1}{k - g}$, à condition que $g < k$. $P_0$ est la valeur d'aujourd'hui, $D_1$ le dividende versé **dans un an**, $k$ le taux exigé, $g$ la croissance du dividende, la même chaque année, sans fin. Les taux s'écrivent en décimal.
:::

:::exemple ref=K11 kp=FIN-105.C5:gordon pourquoi_apres=3 titre="D'où sortait le prix de Gustave ?"
Gustave comptait revendre à $61{,}50$ €. Ce nombre n'était pas un vœu. Applique la formule deux fois : aujourd'hui, puis **un an plus tard** (exemple fictif : $D_1 = 2{,}40$ €, $k = 6{,}5$ %, $g = 2{,}5$ %).
--- etape but="Le cours d'aujourd'hui" ---
$\dfrac{2{,}40}{0{,}065 - 0{,}025} = \dfrac{2{,}40}{0{,}04} = 60$ €.
--- etape but="Le dividende suivant" ---
$2{,}40 \times 1{,}025 = 2{,}46$ €.
--- etape but="Le cours dans un an" ---
$\dfrac{2{,}46}{0{,}04} = 61{,}50$ €.
--- etape but="Ce que gagne Gustave" ---
Dividende : $\dfrac{2{,}40}{60} = 4$ %. Hausse du cours : $2{,}5$ %. En tout, $6{,}5$ % : exactement ce qu'il exigeait.
:::

:::piege ref=K12 kp=FIN-105.C5:gordon confiance=oui titre="Le dividende de ce matin"
Les thés Ambrelle ont versé leur dividende ce matin. Un stagiaire rend sa copie en dix secondes : une soustraction, une division, terminé. Refais son calcul avant de le croire.
--- apres ---
Qui achète ce soir ne touchera pas le dividende de ce matin. La file commence avec le suivant : dans un an, et déjà un peu plus gros.
:::

:::piege ref=K13 kp=FIN-105.C5:gordon confiance=oui titre="Un prix négatif"
Une marque de sirops promet : « Notre dividende grandira de $12$ % par an, pour toujours. » Un juré tape la formule et lit le résultat à voix haute. Silence dans la salle.
--- apres ---
Ici, chaque dividende vu d'aujourd'hui est plus gros que le précédent : la somme dépasse tous les nombres. Aucune société ne tient cette promesse. Ce qui est absurde, ce n'est pas l'action, c'est « pour toujours ».
:::

:::recap refs=P1,P2 kp=FIN-105.C5:gordon titre="Sans regarder"
:::

## Les hypothèses à la barre {#S3}

:::predire ref=K14 kp=FIN-105.C5:hypotheses titre="Un petit point de plus"
À la barre : la **croissance**. Un second expert étudie Sormelle et relève sa prévision d'un seul point. « Un détail », dit-il en rangeant ses lunettes. Réponds sans calculer.
--- apres ---
Un point, c'était le quart de l'écart entre $k$ et $g$. Le bas de la fraction perd un quart, le prix gagne un tiers. Ce « détail » vaut vingt euros par action.
:::

:::manipuler modele=secante lettre=g f="240/(6.5-g)" a=0 a_min=0 a_max=4.75 a_pas=0.25 h=1 h_crans=0.5,1 x_min=0 x_max=6.4 y_min=0 y_max=340 sans=derivee,formule masquer=taux nom_x="croissance en %" nom_y="cours en €" ref=K15 kp=FIN-105.C5:hypotheses titre="Le point qui double tout"
$a$ est la croissance de départ, $h$ ce qu'on y ajoute. $f(a)$ est le premier cours, $f(a + h)$ le second. Garde $h = 1$ point, monte $a$, et arrête-toi quand le second vaut exactement le **double** du premier.
--- apres ---
Plus la croissance supposée s'approche du taux exigé, plus le cours s'emballe. La figure écrit maintenant le « taux d'accroissement » : ce que le cours gagne, en euros, par point ajouté.
:::

:::carte ref=K16 kp=FIN-105.C5:hypotheses lire=prop-ecart figure=ecart-prix titre="C'est l'écart qui commande"
En bas de la fraction, seul compte l'**écart** $k - g$. Large, il encaisse les erreurs de prévision. Étroit, il les fait exploser. Il bouge aussi par $k$ : quand les taux montent, ou quand la société inquiète, on exige davantage.
:::

:::classer ref=K17 kp=FIN-105.C5:hypotheses titre="Cinq dossiers pour une formule"
Le greffier pose cinq sociétés sur ta table. Avant tout calcul, dis si la formule peut leur donner un prix, telle quelle. Sinon, dis ce qui coince.
--- apres ---
Deux conditions, donc : un dividende à compter, et une croissance qui reste sous $k$. Une croissance nulle ou négative ne gêne personne : la formule donne juste un prix plus bas.
:::

:::carte ref=K18 kp=FIN-105.C5:revente lire=prop-limites titre="Les petits caractères"
La formule suppose **une seule** croissance, sans fin, et un taux $k$ connu qui ne bouge pas. Elle ignore l'argent rendu par des rachats d'actions, et le surprix payé pour prendre le contrôle. L'avocat de la défense ajoute un reproche. Est-il fondé ?
:::

:::predire ref=K19 kp=FIN-105.C5:implicite titre="L'action radine"
À la barre : deux actions, le même risque. Pour cent euros de cours, l'une verse cinq euros, l'autre un seul. Un témoin s'indigne : « La seconde est radine ! » La salle opine.
--- apres ---
Les $8$ % exigés viennent de deux poches : le dividende et la hausse du cours. Quand la première est presque vide, il faut que la seconde soit pleine. Un petit dividende n'est pas une avarice, c'est un pari.
:::

:::carte ref=K20 kp=FIN-105.C5:implicite lire=def-implicite figure=deux-poches titre="Faire avouer le cours"
Personne ne connaît $g$. Mais le cours, tu le vois. Retourne la formule : $g = k - \dfrac{D_1}{P_0}$. C'est la **croissance implicite**, celle qu'il faut supposer pour que ce cours soit juste. $\dfrac{D_1}{P_0}$ est le rendement du dividende.
:::

:::estompe ref=K21 kp=FIN-105.C5:implicite montrer=1 parties=b,c titre="« Pour toujours », vraiment ?"
Un cours suppose $6$ % par an, sans fin. Est-ce vraisemblable ? Fais courir la société contre l'économie entière, comme deux voitures. Au départ, elle est mille fois plus petite.
--- etape but="Ce que l'écart gagne en un an" ---
$\dfrac{1{,}06}{1{,}03} = 1{,}0291$ : chaque année, le poids de la société grossit de $2{,}91$ %.
--- etape but="Le jour du rattrapage" ---
$1{,}0291^n = 1\,000$, donc $n = \dfrac{\ln 1\,000}{\ln 1{,}0291} = 241$ ans.
--- etape but="Ce que l'on en conclut" ---
Un bénéfice plus gros que l'économie entière n'existe pas. La croissance ralentira donc avant. Reste à dire quand.
:::

:::piege ref=K22 kp=FIN-105.C5:implicite confiance=oui titre="Deux experts, un seul cours"
Deux experts défendent le même cours. Le premier jure qu'il suppose $5$ % de croissance, le second $4$ %. Le ton monte. Le président te demande lequel des deux se trompe.
--- apres ---
$\dfrac{1{,}20}{40} = 3$ % : le cours n'avoue rien d'autre. Le partage entre $k$ et $g$ vient de l'expert. Devant une croissance implicite, pose donc la question : avec quel $k$ ?
:::

:::recap refs=K16,P3 kp=FIN-105.C5:implicite titre="Sans regarder"
:::

## D'où vient la croissance ? {#S4}

:::predire ref=K23 kp=FIN-105.C5:soutenable titre="Gardons tout, nous grandirons"
À la barre : les dirigeants des Cidres du Ponant. « Ne distribuons presque rien. Avec cet argent, nous grandirons, et notre action vaudra plus. » Personne ne trouve rien à redire. Et toi ?
--- apres ---
Garder un euro fait deux choses à la fois : le dividende du haut baisse, la croissance du bas monte. Qui gagne ? Il faut suivre l'euro gardé, et voir ce qu'il rapporte.
:::

:::estompe ref=K24 kp=FIN-105.C5:soutenable montrer=1 parties=b,c titre="Suis l'euro que l'on garde"
Les **capitaux propres** sont l'argent des actionnaires resté dans la société. Regarde-les grossir. Rien d'autre n'entre : ni emprunt, ni action nouvelle. La première année est faite.
--- etape but="Gagner, puis garder" ---
Bénéfice : $10$ % de $300$, soit $30$ €. Part gardée : $30 \times 0{,}4 = 12$ €.
--- etape but="Gagner sur une base plus large" ---
Capitaux propres : $312$ €. Bénéfice : $312 \times 0{,}10 = 31{,}20$ €.
--- etape but="Mesurer la hausse" ---
$\dfrac{31{,}20}{30} - 1 = 4$ %, soit $10 \times 0{,}4$.
:::

:::carte ref=K25 kp=FIN-105.C5:soutenable lire=prop-soutenable titre="La croissance que l'on peut tenir"
Le **ROE** (return on equity) : le bénéfice de l'année pour $100$ € de capitaux propres du début d'année. $d$ : la part du bénéfice distribuée. Alors $g = ROE \times (1 - d)$. Hypothèses : ROE et $d$ constants, ni dette ni action nouvelle.
:::

:::estompe ref=K26 kp=FIN-105.C5:soutenable montrer=1 parties=b,c titre="Même bénéfice, même choix, deux destins"
Deux cidreries attendent $5$ € de bénéfice par action. Toutes deux en gardent $60$ %. Une seule différence : ce que rapporte l'argent gardé. Repère : en distribuant tout, chacune vaudrait $50$ €.
--- etape but="La première : ROE de 12 %" ---
Dividende : $5 \times 0{,}4 = 2$ €. Croissance : $12 \times 0{,}6 = 7{,}2$ %.
--- etape but="Sa valeur" ---
$\dfrac{2}{0{,}10 - 0{,}072} = 71{,}43$ € : garder l'enrichit.
--- etape but="La seconde : ROE de 8 %" ---
$g = 8 \times 0{,}6 = 4{,}8$ %, donc $\dfrac{2}{0{,}10 - 0{,}048} = 38{,}46$ € : garder l'appauvrit.
:::

:::piege ref=K27 kp=FIN-105.C5:soutenable confiance=oui titre="La courbe qui monte"
Les dirigeants de la seconde cidrerie projettent leurs bénéfices au mur : la courbe grimpe chaque année, sans une seule baisse. « Où est le problème ? » Il y en a un, et il est caché dans ce graphique.
--- apres ---
Chaque euro gardé rapporte $8$ %, quand l'actionnaire en trouverait $10$ ailleurs, à risque égal. Garder davantage creuserait la perte. La croissance n'enrichit que si l'argent gardé rapporte plus que $k$.
:::

:::pont ref=K28 kp=FIN-105.C5:soutenable domaine=finance titre="Pour de vrai : un géant des cosmétiques"
Une minute hors du tribunal, avec des comptes publiés : ceux de L'Oréal en 2025. À quel rythme ce groupe grandirait-il s'il refaisait la même année, encore et encore, sans rien d'autre ?
--- apres ---
Un tel rythme peut durer des années. Pas toujours : tu as vu qui rattrape qui. C'est de l'arithmétique sur des comptes publiés, ni une prévision, ni un conseil.
:::

## Vite, puis lentement {#S5}

:::predire ref=K29 kp=FIN-105.C5:deux-phases titre="La formule refuse, et toi ?"
À la barre : Voltiss, jeune marque de boissons énergisantes. Son dividende bondit de $20$ % par an, alors qu'on exige $9$ %. Cela durera trois ans, puis elle grandira comme tout le monde. La formule refuse. Trouve un chemin.
--- apres ---
Coupe la file en deux. Les dividendes rapides se comptent un par un : il y en a peu. Les lents tiennent tous dans la formule, à condition de la poser trois ans plus loin. Ensuite, tout revient au même jour.
:::

:::exemple ref=K30 kp=FIN-105.C5:deux-phases pourquoi_apres=3 figure=deux-phases titre="Voltiss, en quatre gestes"
Exemple fictif. Dividendes : $1{,}00$ € dans un an, $1{,}20$ €, puis $1{,}44$ €. Ensuite, $+4$ % par an, sans fin. Taux exigé : $9$ %.
--- etape but="Les dividendes rapides, vus d'aujourd'hui" ---
$\dfrac{1{,}00}{1{,}09} + \dfrac{1{,}20}{1{,}09^2} + \dfrac{1{,}44}{1{,}09^3} = 3{,}04$ €.
--- etape but="Le prix dans trois ans" ---
Dividende suivant : $1{,}44 \times 1{,}04 = 1{,}4976$ €. Prix : $\dfrac{1{,}4976}{0{,}09 - 0{,}04} = 29{,}95$ €.
--- etape but="Ce prix, vu d'aujourd'hui" ---
$\dfrac{29{,}95}{1{,}09^3} = 23{,}13$ €.
--- etape but="Réunir" ---
$3{,}04 + 23{,}13 = 26{,}17$ €.
:::

:::estompe ref=K31 kp=FIN-105.C5:deux-phases montrer=1 parties=b,c,d titre="La limonade Bois-Clair, à toi"
Une limonade artisanale, moins pressée : deux années rapides seulement. Le prix de la phase lente est posé. Continue, et garde un œil sur la dernière question.
--- etape but="Le prix dans deux ans" ---
$\dfrac{2{,}50 \times 1{,}03}{0{,}08 - 0{,}03} = \dfrac{2{,}575}{0{,}05} = 51{,}50$ €.
--- etape but="Ce prix, vu d'aujourd'hui" ---
$\dfrac{51{,}50}{1{,}08^2} = 44{,}15$ €.
--- etape but="La valeur de l'action" ---
$\dfrac{2{,}20}{1{,}08} + \dfrac{2{,}50}{1{,}08^2} + 44{,}15 = 48{,}33$ €.
--- etape but="Le poids de la phase lente" ---
$\dfrac{44{,}15}{48{,}33} = 91$ % de la valeur vient d'après les années rapides.
:::

:::piege ref=K32 kp=FIN-105.C5:deux-phases confiance=oui titre="Une copie à corriger"
Un stagiaire applique la méthode à une marque de kombucha. Quatre lignes, une écriture soignée, et une erreur qui lui coûte près de deux euros par action.
--- apres ---
Le réflexe qui sauve : écrire l'année sous chaque somme. Un prix obtenu avec le dividende de l'année $3$ est un prix de l'année $2$, pas de l'année $3$.
:::

:::recap refs=P4,P5,K20 kp=FIN-105.C5:deux-phases titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K33 kp=FIN-105.C5:implicite titre="Pétillor, levez-vous"
Le dossier est complet, à toi de l'instruire. Fais d'abord avouer le cours. Mets ensuite l'aveu à l'épreuve du temps. Puis chiffre l'autre hypothèse, celle qui serait sage. Le verdict vient en dernier.
:::

:::carte ref=K34 kp=FIN-105.C5:implicite titre="Vingt-cinq fois les bénéfices"
Le **PER** (price earnings ratio) divise le cours par le bénéfice par action, ici celui de l'an prochain. « Vingt-cinq fois, c'est cher ! » lance le recruteur. Dis-lui plutôt ce que ce nombre suppose.
:::

:::carte ref=K35 kp=FIN-105.C5:deux-phases titre="Zéro dividende, zéro valeur ?"
« Votre modèle ne sert à rien : ma société ne verse pas un centime. » Le recruteur sourit. Il a pourtant glissé, dans son énoncé, tout ce qu'il te faut.
:::

:::carte ref=K36 kp=FIN-105.C5:hypotheses titre="Même matinée, deux chutes"
Les taux montent, et partout on exige un point de plus. Deux actions, aucune mauvaise nouvelle. Devine d'abord laquelle tombe le plus, puis calcule. On ne te donne aucun cours : tu n'en as pas besoin.
--- apres ---
Plus l'argent est promis loin, plus un point de taux fait mal. C'est vrai d'une action sans gros dividende comme d'une obligation lointaine. Une question reste ouverte : d'où vient $k$ ? Un prochain module s'en charge.
:::

:::travail duree=20 titre="Ta plaidoirie, à voix haute"
Choisis ton camp : l'accusation ou la défense du cours de Pétillor. Enregistre-toi une fois, sans lire, comme devant un recruteur. Donne tes nombres, puis tes doutes.
--- grille ---
- L'enregistrement dure entre 75 et 105 secondes.
- J'ai dit le dividende attendu, le taux exigé et la croissance que le cours suppose.
- J'ai donné une raison chiffrée de croire, ou non, à cette croissance.
- J'ai nommé au moins deux choses que la formule ne voit pas.
- Ma dernière phrase est un verdict, sans « toujours » ni « jamais ».
:::
