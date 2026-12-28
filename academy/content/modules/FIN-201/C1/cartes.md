## Une offre sur la table {#S1}

:::mission ref=K01 kp=FIN-201.C1:prix-valeur retour=S5 titre="Studio B, un piano, trois tasses"
Onze heures du soir. Mado a chanté *Citron pressé*, le tube d'un été vieux de vingt ans. En face d'elle, Aristide, du fonds Ritournelle, veut racheter ses droits. Il a posé une feuille sur le piano. Mado t'a demandé de t'asseoir à côté d'elle. Réponds au jugé.
--- apres ---
Le total des versements impressionne, mais il mélange des dates. Une société, comme des chansons, vaut ses flux futurs ramenés à ce soir, au taux que leur risque exige.
:::

:::predire ref=K02 kp=FIN-201.C1:prix-valeur titre="Huit fois, c'est le tarif"
Aristide ouvre le bal. « Le catalogue d'un voisin vient de partir à huit fois ses droits de l'année. Huit fois, c'est le tarif. » Un **catalogue**, ici : des chansons, et le droit de toucher ce qu'elles rapportent.
--- apres ---
Pour Mado, cela ferait $9{,}6$ M€. Tiens, un peu plus que l'offre. Mais ses chansons vieillissent-elles comme celles du voisin ? Aristide n'en a rien dit.
:::

:::classer ref=K03 kp=FIN-201.C1:prix-valeur titre="D'où sort ce nombre ?"
Une heure plus tard, tout le monde a lancé un chiffre. Aucun n'est faux. Ils ne répondent simplement pas à la même question.
--- apres ---
Un prix est une réponse. Encore faut-il savoir à quelle question.
:::

:::carte ref=K04 kp=FIN-201.C1:prix-valeur lire=def-valeurs figure=quatre-nombres titre="Trois valeurs et un prix"
**Intrinsèque** : des flux et ton taux. **Relative** : ce qu'on paie pour des biens semblables. **De transaction** : ce qu'un acheteur précis met sur la table. **Prix coté** : la dernière séance de bourse. Quatre questions, souvent quatre nombres.
:::

:::piege ref=K05 kp=FIN-201.C1:prix-valeur confiance=oui titre="Une caméra grosse comme un pot de confiture"
On quitte le studio une minute, pour une entreprise que tu suivras pendant tout le module. Deux nombres traînent à son sujet, et ils se contredisent.
--- apres ---
Douze euros racontent le passé, trente racontent une attente. **Une valorisation est une suite d'hypothèses, sourcées ou annoncées.** Le module te les fera regarder une par une.
:::

:::piege ref=K06 kp=FIN-201.C1:prix-valeur confiance=oui titre="Quelqu'un se fait avoir, forcément ?"
Retour au piano. Mado te souffle : « S'il m'en propose plus que ça ne vaut, c'est qu'il cache quelque chose. » Essaie avec un seul papier et deux personnes.
--- apres ---
Une valeur a un propriétaire : elle contient **son** taux. Reste à trouver le nombre de Mado. Il faut ramener trente versements à ce soir, et elle n'a qu'un carnet.
:::

## De l'argent qui fond ou qui grandit {#S2}

:::predire ref=K07 kp=FIN-201.C1:rente-croissante titre="D'une année à la suivante"
Mado ouvre le carnet, compte trente lignes, le referme. « Hors de question. » Tant mieux : regarde seulement comment on passe d'un versement au suivant.
--- apres ---
Deux fontes en une : la chanson s'use, l'attente coûte. On note $k$ le taux exigé et $g$ la croissance. Ici, $g = -5$ % : une croissance peut être négative. Et tout tient dans $q = \dfrac{1 + g}{1 + k}$.
:::

:::manipuler modele=fonction famille=exponentielle u0=1.2631579 taux=-0.1363636 x=1 x_min=1 x_max=30 x_pas=1 niveau=0.1 compare=exponentielle compare_u0=1.2631579 compare_taux=-0.05 nom_a="vus de ce soir" nom_b="reçus" nom_x="année" nom_y="M€" sans=formule masquer=antecedent ref=K08 kp=FIN-201.C1:rente-croissante titre="La courbe qui s'écrase"
En haut, ce que Mado reçoit. En bas, ce que chaque versement pèse ce soir. Fais glisser l'année et regarde les deux s'éloigner.
--- apres ---
Cette année-là, elle touche encore un demi-million. Vu de ce soir, il pèse moins de cent mille euros. Mado comptait sur $18{,}8$ M€ : elle avait additionné la courbe du haut.
:::

:::carte ref=K09 kp=FIN-201.C1:rente-croissante titre="Du café sur la preuve"
Lucien, l'ingénieur du son, a fait un peu de maths. Il écrit cinq lignes, puis renverse sa tasse dessus. Tu connais l'idée depuis les dividendes. Sauve la page.
--- apres ---
Relis la dernière ligne. Trente versements ont disparu ; il reste quatre nombres à taper.
:::

:::carte ref=K10 kp=FIN-201.C1:rente-croissante lire=prop-rente figure=frise-rente titre="Trente lignes en une"
$V = \dfrac{F_1}{k - g}\left(1 - q^n\right)$. $F_1$ est le **premier** versement, dans un an ; $n$, leur nombre. La valeur se lit un an **avant** ce premier versement. Un détail fait tomber tout le monde une fois : le signe de $g$.
:::

:::exemple ref=K11 kp=FIN-201.C1:rente-croissante pourquoi_apres=2 titre="Le nombre de Mado"
Aristide regarde ailleurs, trop poli pour demander. Quatre gestes, et elle saura.
--- etape but="Poser les nombres" ---
$F_1 = 1{,}2$ M€, $g = -0{,}05$, $k = 0{,}10$, $n = 30$.
--- etape but="Diviser par k − g" ---
$\dfrac{1{,}2}{0{,}10 + 0{,}05} = \dfrac{1{,}2}{0{,}15} = 8$ M€.
--- etape but="Mesurer ce qui vient trop tard" ---
$q^{30} = \left(\dfrac{0{,}95}{1{,}10}\right)^{30} \approx 0{,}012$.
--- etape but="Le retirer" ---
$8 \times (1 - 0{,}012) \approx 7{,}9$ M€.
:::

:::estompe ref=K12 kp=FIN-201.C1:rente-croissante montrer=1 parties=b,c,d titre="Et le voisin, à huit fois ?"
$7{,}9$ d'un côté, « huit fois, c'est le tarif » de l'autre. Aristide a-t-il menti ? Refais le calcul pour le voisin.
--- etape but="k − g" ---
$0{,}10 + 0{,}02 = 0{,}12$.
--- etape but="Sans fin" ---
$\dfrac{1}{0{,}12} \approx 8{,}33$ M€.
--- etape but="Sur trente ans" ---
$8{,}33 \times (1 - 0{,}031) \approx 8{,}1$ M€.
--- etape but="Comparer" ---
$-5$ % par an contre $-2$ % : ses droits fondent plus vite.
:::

:::carte ref=K13 kp=FIN-201.C1:rente-croissante titre="À toi, sans aide"
Ulysse, stagiaire chez Ritournelle, vient du Jura et ne jure que par sa rivière. Cette fois, rien ne fond. Même formule, autre signe.
:::

:::piege ref=K14 kp=FIN-201.C1:rente-croissante confiance=oui titre="Une publicité pour des yaourts"
Le téléphone de Mado vibre : une marque de yaourts veut une vieille chanson. Zoé, l'autre stagiaire, ouvre son tableur et cherche $g$. Elle cherche longtemps.
--- apres ---
Il n'y a pas de $g$ : aucune règle ne relie ces montants. On revient au geste de base, un par un. On appelle ces montants des **flux**. Ceux d'une entreprise sont souvent de cette famille.
:::

:::piege ref=K15 kp=FIN-201.C1:rente-croissante confiance=oui titre="L'album du tiroir"
Mado avoue : il y a un album que personne n'a entendu. Il ne sortira pas demain. Zoé tape la formule, annonce un résultat et tend déjà la main à Mado. Faut-il la serrer ?
--- apres ---
La formule vise juste, **un an avant le premier flux**. À toi de finir le trajet.
:::

:::predire ref=K16 kp=FIN-201.C1:milieu-annee titre="Et les loyers de janvier ?"
Lucien lève la tête de sa console. « Vos droits tombent tous les mois, pas le 31 décembre à minuit. Ça change quoi ? » Silence. Personne n'y avait pensé.
--- apres ---
En moyenne, l'argent arrive au milieu de l'année. Six mois de moins à attendre, pour tout le monde.
:::

:::carte ref=K17 kp=FIN-201.C1:milieu-annee lire=def-milieu figure=milieu-annee titre="Tout avance de six mois"
Chaque flux avance d'une demi-année, donc la valeur entière aussi : on la multiplie par $(1 + k)^{0{,}5}$. Pour Mado, $7{,}9 \times \sqrt{1{,}10} \approx 8{,}3$ M€. L'offre reste au-dessus.
:::

:::recap refs=P2,K17 kp=FIN-201.C1:rente-croissante titre="Avant de tourner la page"
:::

## Et si cela ne s'arrête jamais ? {#S3}

:::predire ref=K18 kp=FIN-201.C1:rente-sans-fin titre="L'éternité, en promotion"
Minuit et demi. La maison de disques appelle : elle veut bien rallonger le contrat. Jusqu'à quand ? Jusqu'à la fin des temps. Mado a déjà le stylo en main.
--- apres ---
L'éternité ne coûte pas cher, quand les flux fondent. Le lointain est immense, et il ne pèse presque rien.
:::

:::pont ref=K19 kp=FIN-201.C1:rente-sans-fin domaine=physique titre="La balle de Lucien"
Pour se détendre, Lucien fait rebondir une balle contre le parquet. Une infinité de rebonds, chacun plus petit que le précédent. Va-t-elle parcourir une distance infinie ?
--- apres ---
Une infinité d'étapes, une longueur finie. Chaque rebond est multiplié par $0{,}6$ ; chaque versement, par $q$. Entre $-1$ et $1$, la somme finit par ne plus bouger.
:::

:::estompe ref=K20 kp=FIN-201.C1:rente-sans-fin montrer=1 parties=b,c,d titre="Dix ans, vingt ans, quarante ans"
Aristide sort un second dossier : un groupe de rock dont les droits **grandissent**. Il hésite sur la durée. Avant de calculer, parie : quarante ans valent-ils quatre fois dix ans ?
--- etape but="Sans fin" ---
$\dfrac{6}{0{,}08 - 0{,}02} = 100$ M€.
--- etape but="Dix ans" ---
$100 \times (1 - 0{,}565) \approx 43{,}5$ M€.
--- etape but="Vingt ans" ---
$100 \times (1 - 0{,}319) \approx 68{,}1$ M€.
--- etape but="Quarante ans" ---
$100 \times (1 - 0{,}102) \approx 89{,}8$ M€.
:::

:::carte ref=K21 kp=FIN-201.C1:rente-sans-fin lire=prop-sans-fin figure=horizon titre="Ce que pèse le futur lointain"
Si $-1 < g < k$, alors $q^n$ glisse vers $0$ et la somme sans fin vaut $\dfrac{F_1}{k - g}$. De cette valeur, la part qui vient **après** $n$ années est $q^n$. Un seul nombre pour savoir combien tu paies de brouillard.
:::

:::piege ref=K22 kp=FIN-201.C1:rente-sans-fin confiance=oui titre="Division par zéro"
Ulysse montre son écran : une erreur rouge dans la cellule. « Ce contrat n'a pas de valeur. » Pourtant, il paie.
--- apres ---
La formule s'évanouit : elle divise par $k - g = 0$. Le contrat, lui, se porte bien. Chaque flux grandit juste assez pour payer son attente.
:::

:::piege ref=K23 kp=FIN-201.C1:rente-sans-fin confiance=oui titre="Plus vite que le taux"
Ulysse insiste. « Celui-là, c'est pire : $g$ est plus **grand** que $k$. Interdit. » Il l'a lu dans un manuel. As-tu besoin de sa permission ?
--- apres ---
La condition $g < k$ ne sert qu'à partir **sans fin**. Sur cinq ans, on additionne. Pour l'éternité, chaque flux pèserait plus que le précédent, et la somme n'aurait plus de bout.
:::

:::recap refs=P4,P3,P1 kp=FIN-201.C1:rente-sans-fin titre="Trois d'un coup"
:::

## Des euros d'aujourd'hui {#S4}

:::predire ref=K24 kp=FIN-201.C1:reel-nominal titre="Lucien a été augmenté"
Une heure du matin, on ouvre des biscuits. « Moi, en 2022, j'ai eu une augmentation. J'ai fêté ça. Après, j'ai fait les courses. »
--- apres ---
Plus d'euros, moins de paniers. L'année 2022 est réelle. Trente ans de droits aussi seront payés en euros : que pourront-ils acheter ?
:::

:::estompe ref=K25 kp=FIN-201.C1:reel-nominal montrer=1 parties=b,c,d titre="Compter en paniers"
Un euro change de taille chaque année. Un panier de courses, non : même pain, même beurre. Alors comptons en paniers.
--- etape but="Les euros" ---
$100 \times 1{,}071 = 107{,}10$ €.
--- etape but="Le prix du panier" ---
$100 \times 1{,}02 = 102$ €.
--- etape but="Les paniers" ---
$\dfrac{107{,}10}{102} = 1{,}05$ panier.
--- etape but="Le vrai gain" ---
$1{,}05$ au lieu de $1$ : $+5$ %.
:::

:::carte ref=K26 kp=FIN-201.C1:reel-nominal lire=def-fisher figure=paniers titre="Diviser, pas retrancher"
Le taux **nominal** compte des euros, le taux **réel** des paniers. L'**inflation** est la hausse des prix. La relation de Fisher les relie :

$$1 + k_{\text{nominal}} = (1 + k_{\text{réel}})(1 + \text{inflation})$$

Pour trouver le réel, on divise.
:::

:::manipuler modele=fonction famille=exponentielle u0=100 taux=0.05 x=0 x_min=0 x_max=25 x_pas=1 niveau=200 compare=exponentielle compare_u0=100 compare_taux=0.071 nom_a="en paniers" nom_b="sur le relevé" nom_x="années" nom_y="pour 100 au départ" unite_x=ans sans=formule masquer=antecedent ref=K27 kp=FIN-201.C1:reel-nominal titre="Deux fois plus riche, mais de quoi ?"
Le relevé de banque adore cette courbe-ci. Ton chariot préfère l'autre. Fais glisser les années.
--- apres ---
Quatre ans d'écart entre les deux fêtes. La première se voit sur l'écran, la seconde dans le frigo.
:::

:::piege ref=K28 kp=FIN-201.C1:reel-nominal confiance=oui titre="Quarante pour cent d'intérêts !"
Zoé a trouvé un placement incroyable dans un pays lointain. Elle a déjà déduit la hausse des prix, de tête.
--- apres ---
Avec de petits taux, retrancher donne presque le bon nombre. Avec de grands taux, l'habitude se paie.
:::

:::recap refs=K26,P5 kp=FIN-201.C1:reel-nominal titre="Dans les deux sens"
:::

:::predire ref=K29 kp=FIN-201.C1:coherence titre="Cinquante-neuf millions d'écart"
Zoé et Ulysse reviennent du couloir avec deux feuilles. Même contrat, même soir, même exigence. Aristide compare les deux résultats et s'assied.
--- apres ---
Ulysse a mis des paniers en haut et des euros en bas. C'est rouler en kilomètres et lire la carte en milles : chaque nombre est juste, la division est fausse.
:::

:::estompe ref=K30 kp=FIN-201.C1:coherence montrer=1 parties=b,c,d titre="Et en euros, ça marche ?"
Ulysse proteste : « Mon taux est le bon ! » Oui, à condition de changer aussi le flux. Aide-le à retomber sur le nombre de Zoé.
--- etape but="Tout en paniers" ---
$\dfrac{10}{0{,}05} = 200$ M€.
--- etape but="Le vrai versement de l'an prochain" ---
$10 \times 1{,}02 = 10{,}2$ M€.
--- etape but="Le dénominateur, en euros" ---
$0{,}071 - 0{,}02 = 0{,}051$.
--- etape but="Tout en euros" ---
$\dfrac{10{,}2}{0{,}051} = 200$ M€.
:::

:::carte ref=K31 kp=FIN-201.C1:coherence lire=regle-coherence figure=couples titre="À chaque flux son taux"
Flux réel, taux réel. Flux nominal, taux nominal. Flux après impôt, taux après impôt. Et pour une entreprise, chaque groupe de financeurs a son flux **et** son taux. Un couple séparé, et le calcul ment sans prévenir.
:::

:::carte ref=K32 kp=FIN-201.C1:coherence titre="À toi, sans aide"
Avant de rendre les feuilles, Aristide glisse un dernier contrat sur le piano. Personne ne te dit dans quelle langue il est écrit. Enfin, si : relis bien.
:::

## Comme en entretien {#S5}

:::carte ref=K33 kp=FIN-201.C1:rente-sans-fin titre="Quarante secondes, montre en main"
Une autre pièce, un jury, une feuille blanche. La première question a l'air d'une formalité. C'est la seconde moitié qui trie les candidats.
:::

:::carte ref=K34 kp=FIN-201.C1:rente-croissante titre="Rangez-moi ça"
Le jury pose cinq cartons sur la table et garde la calculatrice. Deux se placent en trois secondes. Un seul mérite qu'on s'arrête.
:::

:::carte ref=K35 kp=FIN-201.C1:rente-sans-fin titre="Vous pouvez calculer ?"
Le jury sourit en posant celle-ci. Il veut voir si tu récites une condition, ou si tu sais à quoi elle sert.
:::

:::carte ref=K36 kp=FIN-201.C1:coherence titre="Une mauvaise nouvelle au petit déjeuner"
La plus difficile. Avant de sortir un nombre, dis dans quelle langue chaque contrat te paie.
:::

:::carte ref=K37 kp=FIN-201.C1:prix-valeur titre="Qui s'est trompé ?"
Quatre heures du matin, les tasses sont froides. Mado a son nombre. Il en manque un : celui d'Aristide.
--- apres ---
Un prix unique, deux valeurs. Il te reste à relire la première feuille de la nuit, celle qui attend sur le piano.
:::
