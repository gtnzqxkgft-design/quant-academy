## 1,1130 au lieu de 1,10 {#S1}

:::mission ref=K01 kp=FIN-108.C4:marge retour=S7 titre="« Ils nous volent »"
Un studio, deux millions de dollars à recevoir, une proposition de banque sur la table et un associé en colère. Réponds au jugé et indique ta confiance.
--- apres ---
L'associé comparait le cours du jour et celui du contrat. Le bon repère est un troisième cours : celui que l'on fabrique soi-même avec le change d'aujourd'hui et les deux taux d'intérêt. C'est l'écart avec ce repère qui dit ce que la banque prend.
:::

:::predire ref=K02 kp=FIN-108.C4:marge titre="Vérifie d'abord sa calculette"
Avant de discuter d'un reproche, on refait le compte. De combien parle-t-on ?
--- apres ---
$0{,}0130$ dollar d'écart entre l'écran et la banque, et plus de vingt mille euros au bout. Son calcul est juste. Reste à savoir **où** part cet argent.
:::

:::predire ref=K03 kp=FIN-108.C4:terme confiance=oui titre="Six mois plus tard, l'écran fait envie"
Le contrat est signé, les dollars arrivent. Et ce matin, l'écran offre bien mieux.
--- apres ---
C'est le prix à payer pour dormir : le studio a cédé les bonnes surprises en même temps que les mauvaises.
:::

:::carte ref=K04 kp=FIN-108.C4:terme lire=def-terme titre="Le cours écrit gagne"
Fixer aujourd'hui le cours d'un échange qui aura lieu plus tard s'appelle un **contrat à terme** (*forward*). Le **cours à terme**, noté $F$, est écrit dedans. Le cours de l'écran, pour un échange immédiat, s'appelle le **comptant** (*spot*), noté $S$.
:::

:::classer ref=K05 kp=FIN-108.C4:terme titre="Cinq phrases au café"
Tout le monde a un avis sur ce contrat. Prends le papier signé et relis-le : que dit-il, que défend-il, que laisse-t-il ouvert ?
--- apres ---
Deux signatures, une date, un montant, un cours. Rien de plus. Ce que vaudra l'euro ce jour-là n'y est écrit **nulle part**.
:::

## Fabrique ton propre terme {#S2}

:::predire ref=K06 kp=FIN-108.C4:fabriquer confiance=oui titre="Et si la banque dit non ?"
Pas de contrat à terme. Tu as seulement un guichet qui prête, un guichet qui place, et l'écran de ce matin.
--- apres ---
Toute l'idée tient ici : **on n'a pas besoin de connaître l'avenir pour fixer un cours futur**. On fait le change ce matin, avec de l'argent emprunté.
:::

:::carte ref=K07 kp=FIN-108.C4:fabriquer titre="Cinq gestes dans l'ordre"
Le premier jour, tout se joue en une matinée. Ensuite, on attend six mois sans regarder l'écran. Remets le film dans l'ordre.
--- apres ---
On emprunte un peu **moins** de dollars que l'on n'en recevra : la différence paiera les intérêts de l'emprunt.
:::

:::predire ref=K08 kp=FIN-108.C4:fabriquer confiance=oui titre="Ton cours sera-t-il celui de l'écran ?"
Le change s'est fait à $1{,}10$. Mais une dette a grossi pendant six mois, et un placement aussi.
--- apres ---
Une première piste pour l'écart qui fâche l'associé : deux sommes qui ne grossissent pas à la même vitesse. Reste à savoir combien elle pèse.
:::

:::exemple ref=K09 kp=FIN-108.C4:fabriquer pourquoi_apres=2 titre="Le terme fait maison"
Exemple fictif. Un studio emprunte $1\,100\,000$ dollars. Comptant : $1{,}10$. Taux annuels : $4$ % en dollar, $2$ % en euro. Durée : $180$ jours sur une année de $360$, soit $0{,}5$.
--- etape but="Changer ce matin" ---
$1\,100\,000 / 1{,}10 = 1\,000\,000$ €.
--- etape but="La dette en dollars, six mois après" ---
$1\,100\,000 \times 1{,}02 = 1\,122\,000$ dollars.
--- etape but="Le placement en euros, six mois après" ---
$1\,000\,000 \times 1{,}01 = 1\,010\,000$ €.
--- etape but="Le cours obtenu" ---
$1\,122\,000 / 1\,010\,000 \approx 1{,}1109$ dollar pour un euro.
:::

:::estompe ref=K10 kp=FIN-108.C4:fabriquer montrer=1 parties=b,c,d titre="À toi, pour trois mois"
Autre société, autre durée, autres taux. Les gestes sont les mêmes. Attention à la durée : elle s'invite dans deux lignes.
--- etape but="Changer ce matin" ---
$1\,500\,000 / 1{,}25 = 1\,200\,000$ €.
--- etape but="La dette en dollars" ---
$1\,500\,000 \times 1{,}015 = 1\,522\,500$ dollars.
--- etape but="Le placement en euros" ---
$1\,200\,000 \times 1{,}01 = 1\,212\,000$ €.
--- etape but="Le cours obtenu" ---
$1\,522\,500 / 1\,212\,000 \approx 1{,}2562$.
:::

:::piege ref=K11 kp=FIN-108.C4:fabriquer confiance=oui titre="La banque la plus gentille du monde"
Elle accepte $1{,}10$, comme l'associé le demandait. Tu n'as aucun dollar à vendre, et pourtant tu cours à son guichet.
--- apres ---
Gagner sans mise et sans risque s'appelle un **arbitrage**. Quand il existe, tout le monde se jette dessus, et il disparaît. C'est cette ruée qui tient le terme à sa place, pas la gentillesse des banques.
:::

:::carte ref=K36 kp=FIN-108.C4:fabriquer titre="Des lettres pour toutes les monnaies"
Ton calcul marche pour un studio. Avec des lettres, il marche pour tout le monde. $S$ : l'écran. $F$ : le terme. $r_d$ et $r_e$ : les taux annuels du dollar et de l'euro. $\tau$ (« tau ») : la durée, en année. Avant de t'en servir, remets des nombres dedans.
:::

:::estompe ref=K12 kp=FIN-108.C4:fabriquer montrer=1 parties=b,c,d figure=deux-chemins titre="La preuve, avec des lettres"
Pars de l'euro, en haut à gauche, et rejoins les dollars, en bas à droite. Deux chemins y mènent. Si l'un donnait plus que l'autre, la banque la plus gentille du monde serait de retour.
--- etape but="Le chemin A" ---
$1$ € devient $S$ dollars, puis $S(1 + r_d\,\tau)$. Pour le studio à $1{,}10$ : $1{,}10 \times 1{,}02$.
--- etape but="Le chemin B" ---
$1$ € devient $1 + r_e\,\tau$ euros, puis $F(1 + r_e\,\tau)$ dollars. Pour le studio à $1{,}10$ : $F \times 1{,}01$.
--- etape but="Si A donnait plus" ---
On emprunte des euros, on suit A, et l'on rachète des euros à terme pour rendre l'emprunt. Le reste est pour nous.
--- etape but="Donc A et B donnent autant" ---
$F(1 + r_e\,\tau) = S(1 + r_d\,\tau)$, d'où $F = S \times \dfrac{1 + r_d\,\tau}{1 + r_e\,\tau}$.
:::

:::recap refs=K04/2,K18/1 titre="Sans regarder"
:::

## Chaque taux de son côté {#S3}

:::predire ref=K13 kp=FIN-108.C4:cote-des-taux confiance=oui titre="On échange les rôles"
Jusqu'ici, le terme dépassait toujours l'écran. Une loi, ou un hasard des deux taux ?
--- apres ---
**La monnaie qui rapporte le plus vaut moins cher à terme qu'à l'écran.** Sinon, tout le monde la garderait, toucherait ses gros intérêts et la revendrait au même prix.
:::

:::manipuler ref=K14 kp=FIN-108.C4:cote-des-taux modele=fonction famille=affine m=0.006 p=1.2 niveau=1.212 x=5 x_min=0 x_max=6 x_pas=0.5 y_min=1.19 y_max=1.24 nom_x="taux du dollar" nom_y="cours à terme" unite_x=% sans=racines,formule masquer=antecedent titre="Le taux que l'on ne te dit pas"
La ligne fixe est le cours de l'écran, $1{,}2120$. Fais glisser le taux du dollar jusqu'à ce que le terme la touche. Que dit cet endroit sur le taux de l'euro ?
--- apres ---
Deux taux égaux, plus aucun écart. Tu viens de lire le taux de l'euro sans que personne te le donne. Un cours à terme parle de taux, pas d'avenir.
:::

:::carte ref=K15 kp=FIN-108.C4:cote-des-taux lire=prop-terme titre="Le dollar en haut, l'euro en bas"
Un cours se lit « des dollars **pour** un euro » : dollars en haut, euro en bas. Les taux se rangent pareil :

$$F = S \times \dfrac{1 + r_d\,\tau}{1 + r_e\,\tau}$$

avec $\tau = \text{jours} / 360$. Puis un contrôle : es-tu du bon côté de l'écran ?
:::

:::piege ref=K16 kp=FIN-108.C4:cote-des-taux confiance=oui titre="L'associé s'y met"
Il a la bonne formule, et il est fier de ses quatre lignes. Un seul coup d'œil au résultat suffit pour savoir qu'il s'est trompé.
--- apres ---
Échanger les deux taux donne le même symptôme : un terme du mauvais côté. Comparer à l'écran prend deux secondes et attrape ces deux erreurs-là. Pas toutes : une durée oubliée **des deux côtés** reste du bon côté.
:::

:::carte ref=K17 kp=FIN-108.C4:cote-des-taux titre="Trois secondes, sans calculette"
Le conseiller parle, tu n'as pas de téléphone à la main. Raccourci : en % du cours de l'écran, l'écart vaut à peu près **(taux du dollar − taux de l'euro) × durée**. Le haut du quotient grossit avec l'un, le bas avec l'autre : reste la différence. Assez bon pour une durée courte.
:::

:::recap refs=K15/2,K18/2 titre="Sans regarder"
:::

## L'escalier jusqu'à la banque {#S4}

:::predire ref=K19 kp=FIN-108.C4:marge titre="Deux marches, pas une"
L'associé a vu un seul saut, de l'écran à la banque. Avec le cours que tu as fabriqué, tu peux le couper en deux. Mesure chaque marche.
--- apres ---
Première marche : les taux. Aucune banque ne peut te la rendre. Seconde marche : la **marge** de la banque. Celle-là se discute.
:::

:::carte ref=K20 kp=FIN-108.C4:marge lire=def-marge figure=deux-marches titre="Ce que la banque garde"
Tu **vends** des dollars. **Marge = ce que donnerait le terme juste − ce que donne la banque**, en euros, sur toute la somme. L'écran ne sert à rien ici : il parle d'un échange fait aujourd'hui.
:::

:::piege ref=K21 kp=FIN-108.C4:marge confiance=oui titre="La banque qui a l'air douce"
Deux propositions, deux durées. L'associé a déjà choisi, en regardant laquelle est la plus proche de l'écran.
--- apres ---
On ne compare pas deux cours à terme de durées différentes. On compare chacun à **son** terme juste. Deux minutes de calcul, et le choix se retourne.
:::

:::pont ref=K22 kp=FIN-108.C4:marge domaine=pro titre="Trente secondes au téléphone"
Tu as ton terme juste sur un coin de feuille. Le conseiller décroche. Que dis-tu pour gagner quelque chose ?
--- apres ---
La marge paie aussi un vrai service : la banque emprunte et prête un peu moins bien que sur le papier, et prend le risque que tu ne livres pas. On la fait baisser. On ne la fait pas disparaître.
:::

## Tout, moitié, rien {#S5}

:::predire ref=K23 kp=FIN-108.C4:scenarios titre="Couper la poire en deux"
Second jeu, seconde avance : $336\,000$ dollars. La fondatrice hésite, et signe pour la moitié. L'euro monte.
--- apres ---
Avec la moitié signée, on ne perd que la moitié de ce que l'on craignait. Et si l'euro avait baissé, on n'aurait gagné que la moitié de ce que l'on espérait.
:::

:::carte ref=K24 kp=FIN-108.C4:scenarios titre="Le tableau de la fondatrice"
Personne ne sait quel cours sortira. On ne parie pas sur une ligne, on les écrit **toutes**. Remplis les trois cases vides, puis cherche la colonne qui gagne partout.
:::

:::carte ref=K25 kp=FIN-108.C4:scenarios lire=def-couverture figure=eventail titre="Un éventail que l'on referme"
Vendre à terme les dollars que l'on attend, c'est **se couvrir** (*to hedge*). La **part couverte** va de $0$ à $100$ %. Plus elle monte, plus l'éventail se referme : moins de mauvaises surprises, et moins de bonnes.
:::

:::manipuler ref=K26 kp=FIN-108.C4:scenarios modele=fonction famille=affine m=0.2 p=280 niveau=292 x=0 x_min=0 x_max=100 x_pas=5 y_min=270 y_max=330 compare=affine compare_m=-0.2 compare_p=320 nom_a="euro à 1,20" nom_b="euro à 1,05" nom_x="part couverte" nom_y=encaissement unite_x=% unite_y=k€ sans=racines,formule masquer=antecedent titre="Un plancher, et rien de trop"
La ligne à $292$ k€ est l'exigence du prêteur. Fais glisser la part couverte. Combien suffit, si l'euro monte ? Et que fait l'autre droite pendant ce temps ?
--- apres ---
Regarde où les deux droites se rejoignent : à $100$ %. L'euro peut faire ce qu'il veut, l'encaissement ne bouge plus. Voilà ce que veut dire « fixer un cours ».
:::

:::recap refs=K20/2,K25/2 titre="Sans regarder"
:::

## Ce que la couverture ne fait pas {#S6}

:::predire ref=K27 kp=FIN-108.C4:moyenne confiance=oui titre="Le reproche du lendemain"
L'euro a baissé. L'associé revient, une calculette dans une main et un reproche dans l'autre.
--- apres ---
Tu fermes les fenêtres avant de partir, il ne pleut pas, et il fait trop chaud au retour. Avais-tu tort ? On juge une décision avec les cours **possibles** le jour où on la prend.
:::

:::carte ref=K28 kp=FIN-108.C4:moyenne titre="La même moyenne trois fois"
Reprends le tableau de la fondatrice, case par case. Cette fois, lis-le en **colonnes**. Une colonne finit-elle plus haut que les autres ?
--- apres ---
Ici, la moyenne tombe juste parce que les cas sont posés de part et d'autre du terme. En vrai, rien n'assure qu'une couverture rapporte. Elle réduit l'écart entre les scénarios, et c'est déjà beaucoup.
:::

:::piege ref=K29 kp=FIN-108.C4:moyenne confiance=oui titre="Gratuit, vraiment ?"
« Même moyenne, moins de risque : couvrons tout, c'est cadeau. » Remets la marge de la banque dans le tableau.
--- apres ---
Dans ce tableau, on paie un peu, en moyenne, pour savoir. Une société qui a des salaires à verser paie volontiers. Une autre, qui peut attendre, couvrira moins.
:::

:::piege ref=K30 kp=FIN-108.C4:terme confiance=oui titre="Le client disparaît, pas le contrat"
Un autre studio, une autre plateforme, et une mauvaise nouvelle ce matin. Le patron se console : la couverture tombera avec la vente.
--- apres ---
On vend à terme les dollars dont on est presque sûr. Pour une vente encore incertaine, il existe un autre contrat, qui donne le droit d'échanger **sans** l'obligation. Il se paie d'avance.
:::

:::travail duree=20 titre="Une demi-page à la fondatrice"
Elle attend $336\,000$ dollars dans six mois. Terme proposé : $1{,}12$. Écris une demi-page : couvrir tout, la moitié ou rien ? Sers-toi du tableau à trois cours. Tu recommandes un choix, et tu dis ce que tu refuses de prédire.
--- grille ---
- La première phrase donne un choix clair : tout, moitié ou rien.
- Les encaissements à 1,20, à 1,12 et à 1,05 sont écrits en euros pour ce choix.
- Une phrase dit ce que l'on abandonne en faisant ce choix.
- Aucune phrase ne dit où ira l'euro, et l'une d'elles dit pourquoi.
- Il est écrit que le contrat tient même si le client ne paie pas.
- La marge de la banque est citée, et le mot « gratuit » n'apparaît pas.
--- apres ---
Les trois choix se défendent. Ce qui se juge, c'est la raison : quelle mauvaise surprise le studio ne peut-il pas encaisser ? Avec des salaires à payer au même moment, on couvre plus.
:::

:::recap refs=K29/2,K17/2,K04/3 titre="Sans regarder"
:::

## Comme en entretien {#S7}

:::carte ref=K31 kp=FIN-108.C4:cote-des-taux titre="À toi : dessus ou dessous ?"
« Le dollar rapporte deux, l'euro trois et demi. Où est le terme à trois mois ? » On attend d'abord un côté, puis un nombre.
:::

:::carte ref=K32 kp=FIN-108.C4:cote-des-taux titre="À toi : le taux caché dans deux cours"
Quelqu'un a renversé son café sur la feuille. Il reste deux cours et un taux. Retrouve l'autre.
:::

:::carte ref=K33 kp=FIN-108.C4:fabriquer titre="À toi : l'affiche trop belle"
« Voilà deux millions, et une affiche. Que fais-tu ? » Juge l'affiche avant d'agir. La fin de ta réponse compte autant que le calcul : pourquoi cette affiche ne dure-t-elle pas ?
:::

:::carte ref=K34 kp=FIN-108.C4:terme titre="À toi : le client à moitié là"
On te raconte l'histoire vite, exprès. Deux montants, deux cours : pose-les sur une feuille avant de parler, puis suis les dollars qui manquent.
:::

:::carte ref=K35 kp=FIN-108.C4:cote-des-taux titre="À toi : la question qui fait trébucher"
Elle a l'air évidente, et beaucoup répondent oui sans réfléchir. Choisis ta phrase, puis dis-la à voix haute avec tes mots.
:::
