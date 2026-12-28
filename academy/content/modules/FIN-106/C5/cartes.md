## Une phrase trop belle {#S1}

:::mission ref=K01 kp=FIN-106.C5:mm-valeur retour=S6 titre="Cinquante pour cent en une signature"
Conseil d'administration de Valbrune, des parkings souterrains. Octave, le président, projette une seule phrase : « Empruntons, rachetons la moitié de nos actions, et le bénéfice par action gagne $50\ \%$. » On vote à 18 h. Sidonie, la directrice financière, se penche vers toi : « Alors ? » Réponds au jugé, puis indique ta confiance.
--- apres ---
Racheter des actions avec de la dette fait monter le bénéfice par action, et le risque avec lui. Sans impôt ni faillite, le prix de l'action ne bouge pas.
:::

:::predire ref=K02 kp=FIN-106.C5:levier-roe titre="Refais d'abord son calcul"
« Il s'est sûrement trompé quelque part », souffle ton voisin. Vérifie avant de l'accuser. Nous sommes dans le **monde 1** : pas d'impôt, et personne ne fait faillite.
--- apres ---
De $2$ à $3$ €, cela fait bien $+50\ \%$ : Octave sait compter. S'il y a une erreur, elle vient donc **après** ce calcul. C'est plus gênant : toute la salle hoche déjà la tête.
:::

:::carte ref=K03 kp=FIN-106.C5:levier-roe lire=def-levier-roe titre="Moins de bénéfice, encore moins de mise"
Deuxième diapositive : le **ROE**, bénéfice divisé par capitaux propres. Avant : $10 / 100 = 10\ \%$. Après : $7{,}5 / 50 = 15\ \%$. Le haut de la fraction baisse un peu, le bas fond de moitié. Refais ce tour avec une autre société.
:::

:::manipuler modele=fonction famille=affine m=2 p=-5 compare=affine compare_m=1 compare_p=0 x=0 x_min=0 x_max=16 x_pas=1 nom_x="résultat (REX)" nom_y=ROE unite_x=M€ unite_y=% nom_a="avec dette" nom_b="sans dette" sans=racines,formule ref=K04 kp=FIN-106.C5:levier-roe titre="Et si l'année est mauvaise ?"
Les $10$ M€ d'Octave sont une moyenne. Pars d'une année où le résultat d'exploitation (REX) est nul, puis fais-le monter. Quand les deux droites se croisent-elles ?
--- apres ---
En dessous, la dette fait **baisser** le ROE. Et $5$ M€ pour $100$ M€ investis, c'est $5\ \%$ : le taux de la banque. Emprunter n'aide que si l'activité rapporte plus que l'argent ne coûte.
:::

:::predire ref=K05 kp=FIN-106.C5:risque titre="Grève, travaux, concert"
Un parking de gare vit au rythme de la ville. Une grève le vide, un concert le remplit. Ses années ne se ressemblent pas. Sans calculer : que fait l'opération d'Octave à cet écart ?
--- apres ---
Les intérêts ne baissent pas les mauvaises années. Tout le choc retombe sur les actionnaires, et il ne reste que la moitié de leur mise pour l'encaisser.
:::

:::estompe ref=K06 kp=FIN-106.C5:risque montrer=1 parties=b,c,d titre="Trois années, deux Valbrune"
Mesure-le. D'abord la société d'hier, puis celle d'Octave. Les voitures sont les mêmes, à la place près.
--- etape but="Sans dette" ---
ROE de $4\ \%$, $10\ \%$ ou $16\ \%$ : $16 - 4 = 12$ points d'écart.
--- etape but="Avec dette, la mauvaise année" ---
$\dfrac{4 - 2{,}5}{50} = 3\ \%$.
--- etape but="Avec dette, la bonne année" ---
$\dfrac{16 - 2{,}5}{50} = 27\ \%$.
--- etape but="Le nouvel écart" ---
$27 - 3 = 24$ points : le double.
:::

:::carte ref=K07 kp=FIN-106.C5:risque lire=prop-risque figure=amplitude titre="Mêmes voitures, deux fois plus de secousses"
$D$ est la dette (ici, ni un dividende, ni la duration) ; $E$ est la valeur des actions. Quand une dette à taux fixe remplace des actions, l'écart-type du ROE est multiplié par $1 + \dfrac{D}{E}$. Chez Valbrune, $\dfrac{D}{E} = 1$ : fois deux.
:::

:::pont ref=K08 kp=FIN-106.C5:risque domaine=finance titre="Dix mille à toi, dix mille empruntés"
Valbrune est inventée. Cette chute-là ne l'est pas : la bourse américaine, d'octobre 2007 à mars 2009. Avant de calculer, parie : te reste-t-il quelque chose ?
--- apres ---
L'indice a perdu $56{,}78\ \%$. Toi, le double : plus que ta mise. Dans la réalité, le prêteur aurait exigé de l'argent bien avant la fin. Il manquait donc un mot à la phrase d'Octave : **risque**. Reste à savoir ce qu'il coûte.
:::

## Monde 1 : les voitures ne savent pas {#S2}

:::predire ref=K09 kp=FIN-106.C5:mm-valeur titre="Deux parkings jumeaux"
Sidonie pose deux fiches devant toi. U et L : même rue, mêmes places, mêmes recettes. Une seule différence, la dette de L. Et une anomalie : en comptant sa dette, la bourse paie L plus cher. Toi, tu possèdes un morceau de L.
--- apres ---
Avec ton propre emprunt, tu as fabriqué chez toi la dette de L. Si chacun peut le faire, pourquoi payer plus cher une société qui le fait à sa place ?
:::

:::estompe ref=K10 kp=FIN-106.C5:mm-valeur montrer=1 parties=b,c,d titre="Suis l'argent, ordre par ordre"
Passe les ordres. Puis teste une **mauvaise** année : si le nouveau placement ne rapporte pas la même chose que l'ancien, tu n'as pas fait une copie, tu as pris un pari.
--- etape but="Vendre L et emprunter" ---
$5{,}5 + 5 = 10{,}5$ M€ en main.
--- etape but="Acheter 10 % de U" ---
$10{,}5 - 10 = 0{,}5$ M€ dans ta poche, tout de suite.
--- etape but="La mauvaise année, avec U et ton emprunt" ---
$0{,}10 \times 4 - 0{,}25 = 0{,}15$ M€.
--- etape but="La même année, avec tes anciennes actions L" ---
$0{,}10 \times (4 - 2{,}5) = 0{,}15$ M€ : la copie est exacte.
:::

:::carte ref=K11 kp=FIN-106.C5:mm-valeur titre="La même preuve, sans un seul nombre"
Ce gain gratuit ne dure pas. Tout le monde vend L et achète U, jusqu'à ce que les prix se rejoignent. Prouve-le avec des lettres. L'idée tient en un mot : **copier** les actions de L.
--- apres ---
C'est un raisonnement d'**arbitrage** : deux placements qui rapportent la même chose, quoi qu'il arrive, ne peuvent pas garder deux prix. Tu le retrouveras pour les options.
:::

:::carte ref=K12 kp=FIN-106.C5:mm-valeur lire=prop-mm1 figure=meme-recette titre="Les voitures ne savent pas qui a prêté"
$V_U$ : la valeur sans dette. $V_L = E + D$ : la valeur avec dette, part des actionnaires et part des prêteurs. Première proposition de **Modigliani et Miller** : dans le monde 1, $V_L = V_U$. La recette ne dépend pas de qui a payé les murs.
:::

:::piege ref=K13 kp=FIN-106.C5:mm-valeur confiance=oui titre="Ta banque n'est pas la leur"
Tu refais l'échange des jumelles. À l'agence, la conseillère lit ton dossier, puis annonce un taux. Il n'est pas de $5\ \%$. Vas-tu encore copier les $0{,}75$ M€ par an de tes actions L ?
--- apres ---
La copie est ratée : elle rapporte moins que l'original. Dans ce sens, l'échange ne force plus les deux prix à se rejoindre. D'où la condition : tout le monde emprunte **au même taux**.
:::

:::classer ref=K14 kp=FIN-106.C5:mm-valeur titre="Quelle condition casse ?"
Un théorème se lit avec ses petites lignes. Cinq nouvelles tombent pendant la réunion. Pour chacune, cherche la condition qui saute, s'il y en a une.
--- apres ---
Ces conditions sont une carte. Si la dette change la valeur d'une entreprise, on sait où chercher : l'impôt, les accidents, l'accès au crédit. Le bénéfice par action n'est pas dans la liste.
:::

:::recap refs=K12,K03 kp=FIN-106.C5:mm-valeur titre="Sans regarder"
:::

## Monde 1 : être payé pour avoir peur {#S3}

:::predire ref=K15 kp=FIN-106.C5:mm-rendement titre="Un cadeau de cinq points ?"
Octave a trouvé une parade. Les actions qui restent valent $50$ M€ et rapportent $7{,}5$ M€ par an : $15\ \%$, contre $10\ \%$ hier. « Vous voyez bien qu'ils y gagnent ! »
--- apres ---
Avec deux fois plus de secousses et toujours $10\ \%$, ils vendraient. Le rendement que les actionnaires **exigent** s'appelle le **coût des fonds propres**, noté $k_e$.
:::

:::exemple ref=K16 kp=FIN-106.C5:mm-rendement pourquoi_apres=1 titre="D'où sortent exactement ces 15 % ?"
$k_0$ : ce que l'on exige de l'activité sans dette. $k_d$ : le taux de la dette. Chaque année, les parkings rapportent la même somme. On sert la banque, et on regarde ce qui reste.
--- etape but="Ce que l'activité rapporte" ---
$k_0 (E + D) = 0{,}10 \times 100 = 10$ M€.
--- etape but="Ce que prend la banque" ---
$k_d D = 0{,}05 \times 50 = 2{,}5$ M€.
--- etape but="Ce qui reste aux actions" ---
$k_e E = k_0 (E + D) - k_d D = 7{,}5$ M€.
--- etape but="Diviser par E, puis ranger" ---
$k_e = k_0 + (k_0 - k_d) \dfrac{D}{E} = 10 + 5 \times 1 = 15\ \%$.
:::

:::carte ref=K17 kp=FIN-106.C5:mm-rendement lire=prop-mm2 figure=couts titre="Le prix de la peur"
Seconde proposition, toujours dans le monde 1 : $k_e = k_0 + (k_0 - k_d) \times \dfrac{D}{E}$. Plus la dette pèse, plus ceux qui passent en dernier exigent. $D$ et $E$ sont des valeurs de marché, pas des lignes du bilan.
:::

:::piege ref=K18 kp=FIN-106.C5:mm-rendement confiance=oui titre="« La banque coûte deux fois moins cher »"
Octave ne lâche pas : « L'argent de la banque coûte $5\ \%$, celui des actionnaires $10\ \%$. Remplaçons donc l'un par l'autre. » Pousse son idée plus loin que lui.
--- apres ---
On remplace de l'argent cher par de l'argent bon marché, mais l'argent cher qui reste le devient encore plus. Les deux effets s'annulent. C'est la première proposition, vue de l'autre côté.
:::

:::carte ref=K19 kp=FIN-106.C5:mm-rendement titre="Attrape la ligne fausse"
Sidonie a retrouvé le brouillon d'Octave, celui qui mène à son cours. Quatre lignes, une seule erreur. Tu as maintenant tout ce qu'il faut pour la voir.
--- apres ---
Le haut de la fraction gagne $50\ \%$. Le bas aussi. L'action ne bouge pas. Le bénéfice par action ne mentait pas : il ne parlait pas du risque.
:::

:::recap refs=K17,K07 kp=FIN-106.C5:mm-rendement titre="Sans regarder"
:::

## Monde 2 : l'État s'assoit à la table {#S4}

:::predire ref=K20 kp=FIN-106.C5:economie-impot titre="Un convive de plus"
16 h. Une voix, au fond : « Et l'impôt ? » Enfin. Dans le **monde 2**, l'État prend $25\ \%$ du bénéfice, le taux normal en France. Détail qui change tout : les intérêts se retirent **avant**. Reprends les deux jumelles et sers tout le monde.
--- apres ---
$8{,}125$ contre $7{,}5$ : chaque année, $0{,}625$ M€ de plus pour ceux qui financent L. Aucune voiture en plus. C'est l'État qui a reçu moins.
:::

:::estompe ref=K21 kp=FIN-106.C5:economie-impot montrer=1 parties=b,c titre="Un petit chèque, tous les ans"
Combien vaut aujourd'hui une économie qui revient chaque année, sans fin ? Actualise-la au taux de la dette : elle est aussi sûre que les intérêts. Puis change ce taux, et regarde.
--- etape but="L'économie d'une année" ---
$80 \times 0{,}06 \times 0{,}25 = 1{,}2$ M€.
--- etape but="Sa valeur aujourd'hui" ---
$\dfrac{1{,}2}{0{,}06} = 20$ M€.
--- etape but="Et avec un taux de 3 %" ---
$\dfrac{80 \times 0{,}03 \times 0{,}25}{0{,}03} = \dfrac{0{,}6}{0{,}03} = 20$ M€ : rien n'a changé.
:::

:::carte ref=K22 kp=FIN-106.C5:economie-impot lire=prop-impot figure=partage titre="Le taux d'intérêt a disparu"
Il est en haut et en bas : $\dfrac{\tau k_d D}{k_d} = \tau D$, avec $\tau$ (« tau ») le taux d'impôt. C'est la valeur de l'**économie d'impôt** (*tax shield*), et $V_L = V_U + \tau D$. Trois conditions : dette gardée sans fin, taux d'impôt constant, bénéfices toujours suffisants.
:::

:::estompe ref=K23 kp=FIN-106.C5:economie-impot montrer=1 parties=b,c,d titre="Valbrune, deuxième essai"
Même opération, monde 2. Le gâteau de départ est plus petit, puisque l'État se sert. Attention à la fin : on veut le cours **le jour de l'annonce**, avant le premier rachat.
--- etape but="Sans dette" ---
$V_U = \dfrac{10 \times 0{,}75}{0{,}10} = 75$ M€, soit $15$ € par action.
--- etape but="Avec dette" ---
$V_L = 75 + 0{,}25 \times 50 = 87{,}5$ M€.
--- etape but="La part des actionnaires, après le rachat" ---
$E = 87{,}5 - 50 = 37{,}5$ M€.
--- etape but="Le cours, dès l'annonce" ---
$\dfrac{87{,}5}{5} = 17{,}50$ € : personne ne vend $15$ € ce qui va en valoir plus.
:::

:::piege ref=K24 kp=FIN-106.C5:economie-impot confiance=oui titre="Cinq ans, ou l'éternité"
Octave a ressorti sa calculette : « Douze millions et demi, offerts par l'État ! » Sidonie lève un sourcil : « Et le jour où la banque voudra revoir son argent ? »
--- apres ---
$\tau D$ suppose une dette renouvelée sans fin. Devant une économie d'impôt, pose donc d'abord une question : **pendant combien de temps ?**
:::

:::carte ref=K25 kp=FIN-106.C5:mm-rendement lire=prop-mm2-impot titre="La peur, moins la part de l'État"
L'État rend une part des intérêts : la dette ne pèse plus que $(1 - \tau) D$. D'où $k_e = k_0 + (k_0 - k_d)(1 - \tau)\dfrac{D}{E}$. Chez Valbrune, $\dfrac{D}{E}$ se lit au marché : $\dfrac{50}{37{,}5}$, et non $\dfrac{50}{50}$.
:::

:::pont ref=K26 kp=FIN-106.C5:economie-impot domaine=finance titre="Pour de vrai : les intérêts de L'Oréal"
Les comptes de 2025. Une ligne dit ce que la dette du groupe a coûté en intérêts. Estime ce que l'impôt en a rendu.
--- apres ---
C'est un ordre de grandeur : le groupe paie l'impôt dans de nombreux pays, à des taux différents. Et ce n'est pas un avis sur l'action, seulement une ligne que tu sais maintenant lire.
:::

:::recap refs=K22,K12 kp=FIN-106.C5:economie-impot titre="Sans regarder"
:::

## Monde 3 : jusqu'où s'endetter ? {#S5}

:::predire ref=K27 kp=FIN-106.C5:compromis titre="Octave en veut plus"
« Chaque million de dette ajoute $250\,000$ €. Pourquoi s'arrêter à cinquante ? Prenons-en quatre-vingts ! » Au même moment, une mairie choisit qui exploitera son nouveau parking pendant trente ans. Elle ouvre vos comptes.
--- apres ---
Aucun paiement en retard, et peut-être un contrat perdu. Une dette lourde peut coûter cher **avant** la faillite, et même sans faillite du tout.
:::

:::classer ref=K28 kp=FIN-106.C5:compromis titre="Qui envoie la facture ?"
**Détresse financière** (*financial distress*) : une société peine à payer ce qu'elle doit, ou on le craint. Coût **direct** : des factures de tribunal et d'avocats. Coût **indirect** : ce que l'on perd parce que les autres se méfient, ou parce que l'argent manque.
--- apres ---
Les coûts indirects n'arrivent sur aucune facture : voilà pourquoi on les oublie, et pourquoi ils sont difficiles à chiffrer. Les clauses d'un prêt, vues au chapitre précédent, servent aussi à les éviter.
:::

:::carte ref=K37 kp=FIN-106.C5:compromis lire=def-detresse titre="L'accident qui n'a pas eu lieu"
Valbrune paie toutes ses factures, et pourtant la crainte a déjà un prix. On raisonne comme un assureur : la **probabilité** de l'accident, multipliée par ce qu'il coûterait. C'est ce montant que l'on pose en face de l'impôt évité.
--- apres ---
Quand la dette grossit, l'impôt évité monte toujours au même rythme. La probabilité de l'accident, elle, accélère. Il doit donc y avoir un endroit où s'arrêter.
:::

:::manipuler modele=fonction famille=trinome a=-0.0025 b=0.25 c=75 x=0 x_min=0 x_max=100 x_pas=5 y_min=72 y_max=84 nom_x=dette nom_y="valeur de la société" unite_x=M€ unite_y=M€ sans=delta,racines,formule masquer=sommet ref=K29 kp=FIN-106.C5:compromis titre="Trouve le sommet"
**Monde 3**, avec un coût de la crainte inventé pour l'exemple. Pousse la dette, et arrête-toi au point le plus haut.
--- apres ---
Avant le sommet, un million de dette de plus rapporte encore. Après, il coûte plus qu'il ne rapporte. À $100$ M€, tout le gain est effacé : la société vaut ce qu'elle valait sans dette.
:::

:::carte ref=K30 kp=FIN-106.C5:compromis lire=def-compromis figure=trois-mondes titre="Trois mondes sur un seul dessin"
**Théorie du compromis** (*trade-off theory*) : $V_L = V_U + \tau D$, moins la valeur actuelle des coûts de détresse. On s'endette tant que l'impôt évité grandit plus vite que ces coûts. Rends ton verdict sur la phrase d'Octave.
--- apres ---
Pas $+50\ \%$ : environ $+8\ \%$. Et ce gain ne doit rien au bénéfice par action. Il vient de l'impôt évité, moins la peur des accidents.
:::

:::piege ref=K31 kp=FIN-106.C5:compromis confiance=oui titre="Et sans impôt du tout ?"
17 h 50. Un message : Valbrune pourrait s'installer dans un pays où les bénéfices ne sont pas imposés. Octave jubile : « Là-bas, on s'endette à fond ! »
--- apres ---
Sans impôt, la dette n'apporte rien, et la crainte des accidents reste. Il ne reste que le mauvais côté de la balance.
:::

## Comme en entretien {#S6}

:::carte ref=K32 kp=FIN-106.C5:levier-roe titre="« Notre ROE est en forte hausse »"
Le recruteur pose un communiqué sur la table : un rachat d'actions payé par la dette, et un ROE qui grimpe. « Bonne nouvelle ? » Fais le calcul, cherche la limite, puis choisis ta phrase.
:::

:::carte ref=K33 kp=FIN-106.C5:mm-rendement titre="Deux réponses à une question"
« Après l'emprunt, combien nos actionnaires vont-ils exiger ? » Un bon candidat demande dans quel monde. Donne les deux chiffres.
:::

:::carte ref=K35 kp=FIN-106.C5:economie-impot titre="« Elle vaut combien, cette économie d'impôt ? »"
La phrase est incomplète, et le recruteur le sait. Commence par sa question à lui, celle qui manque.
:::

:::carte ref=K36 kp=FIN-106.C5:compromis titre="« Pourquoi pas cent pour cent de dette ? »"
« Puisque l'impôt paie, allons jusqu'au bout. » Le recruteur te tend un tableau. Tranche avec des chiffres, puis repère l'argument à ne surtout pas donner.
:::

:::carte ref=K34 kp=FIN-106.C5:mm-valeur titre="Copie-moi cette société"
La plus difficile. Deux jumelles, deux prix, et une feuille blanche. Aucune formule à réciter : fabrique toi-même la dette de l'une avec les actions de l'autre.
--- apres ---
18 h. Sidonie prend la parole avec tes trois mondes, et Octave éteint sa diapositive. Reste la question inverse : que faire quand la caisse déborde ? C'est le prochain chapitre.
:::
