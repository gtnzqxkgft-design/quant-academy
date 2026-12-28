## Ce que la ville a promis {#S1}

:::mission ref=K01 kp=FIN-105.C2:prix retour=S5 titre="Un seul des trois est en solde"
La caisse de retraite des marins vient de t'embaucher. **Josée**, la trésorière, doit chaque pension à une date précise. Le téléphone sonne : c'est **Baptistin**, courtier. « J'ai trois affaires. Choisis vite. » Réponds au jugé et note ta confiance.
--- apres ---
Ni le prix le plus bas ni le plus gros coupon ne disent si une obligation est chère. On ramène tous ses versements à aujourd'hui, au taux du marché, puis on regarde la cote.
:::

:::predire ref=K02 kp=FIN-105.C2:flux titre="Une ville signe un papier"
Pour payer son tramway, Montfaune a emprunté aux habitants. En échange de leur argent, elle leur a donné ce papier. C'est une **obligation** : une promesse de versements, avec les dates.
--- apres ---
C'est plus que les $1\,000$ € prêtés : voilà pourquoi on prête. Mais ces euros tombent à des dates différentes. Josée ne s'intéresse d'ailleurs pas au total. Elle regarde **quand**.
:::

:::carte ref=K03 kp=FIN-105.C2:flux lire=def-echeancier figure=titre-417 titre="Six coupons à découper"
Autrefois, on venait au guichet avec des ciseaux : un **coupon** découpé, un paiement. La liste datée des versements s'appelle l'**échéancier**. Sa dernière ligne est la plus lourde : c'est aussi celle que l'on recopie de travers.
:::

:::classer ref=K04 kp=FIN-105.C2:flux titre="Quatre contrats sans étiquette"
Josée a renversé son tiroir. Les noms se sont décollés, il ne reste que les versements. Une file suffit pour reconnaître un contrat.
--- apres ---
Un contrat financier, c'est d'abord ça : des sommes et des dates. Quand un nom t'intimide, demande la file.
:::

:::piege ref=K05 kp=FIN-105.C2:prix confiance=oui titre="Celui qui ne verse rien"
« Celui-là, pas un centime d'intérêt pendant des années », prévient Baptistin. « C'est un prêt gratuit ! » Josée hausse les épaules : personne ne prête gratuitement. L'intérêt est caché quelque part.
--- apres ---
Il est caché dans le **prix**. On paie peu, on reçoit le nominal entier. Une seule somme, une seule date, un seul voyage. Une obligation à coupons demande seulement de le faire plusieurs fois.
:::

## Ce que valent ces promesses {#S2}

:::predire ref=K06 kp=FIN-105.C2:prix confiance=oui titre="« $286$ € de cadeau »"
Baptistin a retrouvé un n° $417$ à vendre. Sa voix monte d'un ton : « Tu paies, tu attends, tu touches bien plus. Où est le problème ? »
--- apres ---
$5$ %, c'est le **taux exigé** : ce que le marché réclame aujourd'hui pour prêter à cette ville, pour cette durée. Il n'est écrit nulle part sur le papier. Reste à vérifier ce $924$ : tu ne vas pas croire Baptistin sur parole.
:::

:::estompe ref=K07 kp=FIN-105.C2:prix montrer=1 parties=b,c,d titre="Six promesses ramenées à ce matin"
Une ligne par date. Pour chaque somme, une question : combien placer ce matin, à $5$ %, pour l'avoir ce jour-là ?
--- etape but="Année 1" ---
$35 / 1{,}05 = 33{,}33$ €.
--- etape but="Année 2" ---
$35 / 1{,}05^2 = 31{,}75$ €.
--- etape but="Année 6" ---
$1\,035 / 1{,}05^6 = 772{,}33$ €.
--- etape but="Le titre entier" ---
La somme des six lignes : $923{,}86$ €.
:::

:::carte ref=K08 kp=FIN-105.C2:prix lire=def-prix figure=echeancier-actualise titre="Une rente et un bloc"
Six divisions, c'est long. Or les coupons sont tous égaux : tu as déjà un facteur pour ça. Le **prix** d'une obligation, c'est une rente plus un bloc :
$$P = C \times A_T + \frac{N}{(1+r)^T}.$$
$C$ est le coupon, $N$ le nominal, $r$ le taux exigé.
:::

:::predire ref=K10 kp=FIN-105.C2:cote titre="Baptistin parle en code"
« J'ai du cent un trente et du quatre-vingt-dix-huit soixante. Tu prends quoi ? » Tu notes les deux nombres. Josée te regarde sortir le carnet de chèques, et sourit.
--- apres ---
Un marché réunit des titres de $500$ €, de $1\,000$ €, de $100\,000$ €. Pour les comparer, on les ramène tous à $100$ € de nominal. Ce nombre a un nom.
:::

:::carte ref=K11 kp=FIN-105.C2:cote lire=def-cote titre="La cote"
Une **cote** de $92{,}386$ veut dire : $92{,}386$ € pour $100$ € de nominal. C'est un pourcentage, même si personne ne prononce « pour cent ». Il faut donc connaître le nominal acheté avant de sortir le moindre euro.
:::

:::exemple ref=K09 kp=FIN-105.C2:prix pourquoi_apres=2 titre="La gare routière, en trois lignes"
Exemple fictif, pour $100$ de nominal. Coupon de $5$ %, encore sept ans, taux exigé $3$ %.
--- etape but="Les coupons : une rente" ---
$A_7 = \frac{1 - 1{,}03^{-7}}{0{,}03} = 6{,}2303$. Les coupons valent $5 \times 6{,}2303 = 31{,}15$.
--- etape but="Le remboursement : un bloc" ---
$100 / 1{,}03^7 = 81{,}31$.
--- etape but="Le prix" ---
$31{,}15 + 81{,}31 = 112{,}46$. Oui, plus de $100$ : garde ta surprise pour plus tard.
:::

:::estompe ref=K12 kp=FIN-105.C2:prix montrer=1 parties=b,c,d titre="Les abribus de Montfaune"
Même méthode, autre emprunt. La première ligne est faite. Le reste est pour toi, calculatrice en main.
--- etape but="Les coupons" ---
$3 \times 7{,}9127 = 23{,}74$.
--- etape but="Le remboursement" ---
$100 / 1{,}045^{10} = 64{,}39$.
--- etape but="Le prix pour 100" ---
$23{,}74 + 64{,}39 = 88{,}13$.
--- etape but="Le titre de 1 000 €" ---
$881{,}30$ €.
:::

:::carte ref=K13 kp=FIN-105.C2:prix titre="À toi : le prix du matin"
Baptistin dicte un titre et raccroche. Pas de facteur donné, pas de ligne préparée. Avant de calculer, parie : au-dessus ou en dessous de $100$ ?
--- apres ---
Compare ton pari au résultat. Si tu commences à voir **d'avance** de quel côté tombe le prix, tu tiens déjà l'idée de la section suivante.
:::

:::piege ref=K14 kp=FIN-105.C2:prix confiance=oui titre="La feuille du stagiaire"
Le stagiaire d'avant a laissé ce calcul dans un classeur. Josée a refusé de signer. « Une seule ligne est fausse. Les autres suivent. » Trouve la première.
--- apres ---
C'est l'oubli le plus courant du métier. Il coûte ici $3{,}36$ pour $100$ : sur un million d'euros de nominal, plus de $33\,000$ €. La dernière année est une année comme les autres, **plus** le nominal.
:::

:::recap refs=K03,K11,P2 titre="Sans regarder"
:::

## Au pair, au-dessus, en dessous {#S3}

:::manipuler ref=K15 kp=FIN-105.C2:pair modele=secante lettre=r f="35/(1+r/100)+35/(1+r/100)^2+35/(1+r/100)^3+35/(1+r/100)^4+35/(1+r/100)^5+1035/(1+r/100)^6" a=1 a_min=0 a_max=8 a_pas=0.5 h=1 h_crans=0.5,1 x_min=0 x_max=9 y_min=700 y_max=1250 sans=derivee,formule masquer=taux nom_x="taux exigé en %" nom_y="prix en €" titre="Le bouton du marché"
Le papier n° $417$ ne change plus. Le taux exigé, si. Fais glisser $a$ : c'est ce taux. Le prix s'affiche sous $f(a)$. ($h$ montre seulement un second taux à côté.) Trouve l'endroit où le titre vaut son nominal.
--- apres ---
Ce taux ne te dit rien ? Relis le papier. Le jour de l'émission, la ville a justement choisi un coupon égal à ce que le marché exigeait. Elle a reçu $1\,000$ € par titre, ni plus ni moins.
:::

:::carte ref=K16 kp=FIN-105.C2:pair lire=def-pair titre="Un coup d'œil suffit"
Une obligation qui cote $100$ est **au pair**. Plus haut, elle est **au-dessus du pair** ; plus bas, **en dessous du pair**. Deux nombres décident : le coupon, écrit dans le contrat, et le taux exigé, qui change tous les jours. Range la pile sans calculatrice.
:::

:::predire ref=K17 kp=FIN-105.C2:pair titre="Josée ouvre un livret"
Pourquoi le coupon égal au taux exigé donne-t-il pile $100$ ? Josée ne sort pas de formule. Elle sort un livret bancaire.
--- apres ---
Deux files identiques valent la même chose. Le livret vaut $1\,000$ € aujourd'hui : c'est ce qu'elle y a mis. Donc, à $3{,}5$ %, le titre aussi. Tu tiens l'idée de la preuve ; écrivons-la.
:::

:::estompe ref=K18 kp=FIN-105.C2:pair montrer=1 parties=b,c,d titre="La preuve, en deux morceaux"
D'un côté la rente des coupons, de l'autre le nominal ramené. Regarde ce que devient le terme $(1+r)^{-T}$ : c'est lui qui contient la durée.
--- etape but="Les coupons" ---
$rN \times \frac{1-(1+r)^{-T}}{r}$.
--- etape but="On simplifie par r" ---
$N - N(1+r)^{-T}$.
--- etape but="On ajoute le nominal" ---
$N - N(1+r)^{-T} + N(1+r)^{-T} = N$.
--- etape but="Vérification" ---
$186{,}50 + 813{,}50 = 1\,000$ €.
:::

:::piege ref=K19 kp=FIN-105.C2:pair confiance=oui titre="Payer $118$ pour revoir $100$"
Le comptable de la caisse déboule, un relevé à la main. « Ce titre va nous faire perdre de l'argent, c'est écrit noir sur blanc ! » Josée te laisse répondre.
--- apres ---
La prime payée au départ revient en petits morceaux, dans chaque coupon. Regarder seulement le premier et le dernier jour, c'est juger un film sur son affiche et son générique.
:::

:::carte ref=K21 kp=FIN-105.C2:pair lire=prop-raccourci figure=vers-le-pair titre="Le raccourci de Josée"
Elle ne calcule jamais le bloc final. Elle part de $100$, puis ajoute ou retire ce que valent les coupons **en trop** ou **en moins** :
$$P = 100 + (c - r) \times A_T.$$
$c$ est le taux nominal, $r$ le taux exigé, tous deux en %.
:::

:::manipuler ref=K20 kp=FIN-105.C2:pair modele=secante lettre=x f="2*(1-1.035^(-x))/0.035+100*1.035^(-x)" a=10 a_min=1 a_max=10 a_pas=1 h=-1 h_crans=-1,-0.5 x_min=0 x_max=11 y_min=84 y_max=102 sans=derivee,formule masquer=taux nom_x="années restantes" nom_y="prix pour 100" titre="Le temps répare les prix"
Ce titre est en dessous du pair, et le marché ne change pas d'avis. Fais passer les années : $a$ compte celles qui restent, donc le temps va vers la gauche. Le prix s'affiche sous $f(a)$ ; $f(a+h)$ est celui de l'an suivant.
--- apres ---
Le rabais fond tout seul, et de plus en plus vite : il reste de moins en moins de coupons trop petits. Au-dessus du pair, c'est l'inverse, le prix descend. Le dernier jour, tout le monde rend $100$.
:::

:::recap refs=K05,K13,P4 titre="Sans regarder"
:::

## Acheter entre deux coupons {#S4}

:::predire ref=K22 kp=FIN-105.C2:couru confiance=oui titre="La veille du coupon"
Un marin prend sa retraite plus tôt que prévu : il faut de l'argent aujourd'hui. Josée vend le n° $417$… la veille du versement. Tu trouves la date bien mal choisie.
--- apres ---
La ville ne partage rien. Elle paie celui qui a le papier le jour dit. Le partage se fait **entre l'acheteur et le vendeur**, dans le prix. Reste à compter les jours.
:::

:::carte ref=K23 kp=FIN-105.C2:couru lire=def-couru figure=partage-coupon titre="Payé à la journée"
La part du coupon déjà gagnée par le vendeur s'appelle le **coupon couru**. On la compte au jour près :
$$\text{couru} = C \times \frac{j}{365},$$
où $j$ est le nombre de jours écoulés depuis le dernier coupon. L'acheteur la verse au vendeur, en plus du prix.
:::

:::piege ref=K24 kp=FIN-105.C2:couru confiance=oui titre="Un beau coupon, à peine arrivé"
La caisse d'à côté exulte : « Acheté il y a quelques mois, et déjà un coupon entier ! » Josée demande à voir le relevé du jour de l'achat.
--- apres ---
Le coupon entier arrive sur le compte, mais une partie ne fait que revenir. On ne gagne que les jours où l'on a soi-même attendu. Acheter juste avant un coupon ne rapporte donc rien de spécial.
:::

:::predire ref=K25 kp=FIN-105.C2:plein-coupon titre="Soixante centimes de trop ?"
L'écran affichait un prix, la banque en a débité un autre. Le comptable veut porter plainte. Toi, tu regardes la date.
--- apres ---
Deux prix pour le même titre, le même jour, et personne n'a triché. L'un sert à **comparer**, l'autre à **payer**. Il est temps de leur donner un nom.
:::

:::exemple ref=K26 kp=FIN-105.C2:plein-coupon pourquoi_apres=3 titre="Le 417, cent quarante-six jours plus tard"
Exemple fictif. Juste après son dernier coupon, à six ans de la fin, le n° $417$ valait $923{,}86$ €. Le marché exige toujours $5$ %. On l'achète $146$ jours après.
--- etape but="Faire avancer la valeur" ---
$146/365 = 0{,}4$ an : $923{,}86 \times 1{,}05^{0{,}4} = 942{,}07$ €. C'est ce que l'on paie.
--- etape but="Compter le couru" ---
$35 \times 0{,}4 = 14$ €.
--- etape but="Retrouver l'écran" ---
$942{,}07 - 14 = 928{,}07$ €, soit $92{,}807$ pour $100$.
:::

:::carte ref=K27 kp=FIN-105.C2:plein-coupon lire=def-pied-plein figure=dents-de-scie titre="Pied et plein"
Ce que l'on verse est le prix **plein coupon** (*dirty price*). Ce que l'écran affiche est le prix **pied de coupon** (*clean price*) :
$$\text{plein} = \text{pied} + \text{couru}.$$
Le premier dessine des dents de scie. Le second glisse sans à-coup.
:::

:::estompe ref=K28 kp=FIN-105.C2:plein-coupon montrer=1 parties=b,c,d titre="Les passerelles, un cinquième d'année après"
Même chemin que pour le n° $417$ : on avance la valeur, on compte le couru, on revient à l'écran. $73$ jours, c'est pile un cinquième d'année.
--- etape but="Au dernier coupon" ---
$5 \times 2{,}7751 + 100/1{,}04^3 = 102{,}78$.
--- etape but="Le prix payé" ---
$102{,}78 \times 1{,}04^{0{,}2} = 103{,}58$.
--- etape but="Le couru" ---
$5 \times 0{,}2 = 1$.
--- etape but="Le prix affiché" ---
$103{,}58 - 1 = 102{,}58$.
:::

:::carte ref=K29 kp=FIN-105.C2:plein-coupon titre="À toi : le montant du virement"
Josée signe, mais c'est toi qui remplis la case « montant ». Une erreur, et le virement est rejeté. Trois choses à réunir : l'écran, le calendrier, le nombre de titres.
--- apres ---
C'est exactement ce que fait un **middle office**, l'équipe qui vérifie chaque opération avant qu'elle soit payée. Un couru oublié se voit tout de suite : les deux banques n'ont pas le même montant.
:::

:::travail duree=20 titre="Ta calculette à obligations"
Ouvre un tableur. Quatre cases à remplir : taux nominal, taux exigé, années restantes, jours depuis le dernier coupon. Construis dessous les trois résultats : prix pied de coupon, couru, prix plein coupon, pour $100$ de nominal. Puis essaie de la mettre en défaut.
--- grille ---
- Avec un coupon de 3,5 %, un taux exigé de 5 %, 6 ans et 0 jour, elle affiche 92,39.
- Avec les mêmes nombres et 146 jours, elle affiche 94,21 en plein coupon et 92,81 en pied de coupon.
- Coupon et taux exigé égaux, 0 jour : elle affiche 100, pour 2 ans comme pour 30 ans.
- Aucun nombre n'est écrit dans une formule : changer une case suffit pour changer de titre.
:::

:::recap refs=K21,K23,P6 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K30 kp=FIN-105.C2:prix titre="À toi : le troisième prix se lit"
Baptistin rappelle demain. Josée te fait répéter, comme un recruteur : trois titres, un tableau blanc. Il donne $1{,}04^8 = 1{,}36857$ et le facteur $A_8 = 6{,}7327$. Il précise : « Le dernier, sans calcul. Regarde les deux autres. »
:::

:::carte ref=K31 kp=FIN-105.C2:pair titre="À toi : un an plus tard, qui a gagné ?"
« Vous avez acheté le gros coupon, bien au-dessus de cent. Un an passe, rien ne bouge. Votre titre a baissé. Vous êtes viré ? » Le recruteur attend un nombre, puis une phrase.
:::

:::piege ref=K32 kp=FIN-105.C2:prix confiance=oui titre="Le taux exigé a disparu"
Le recruteur efface une ligne du tableau. « Plus de taux. Le mien est peut-être faux, d'ailleurs. Lequel de ces trois prix ne tient pas debout ? » Josée appelle ça **la photocopie**.
:::

:::piege ref=K33 kp=FIN-105.C2:prix confiance=oui titre="Le maire de Montfaune jubile"
Changement de place : tu conseilles maintenant celui qui **doit** l'argent. Le maire a trouvé une astuce, et il a déjà prévenu la presse. Tu as trois minutes avant la conférence.
:::

:::carte ref=K34 kp=FIN-105.C2:plein-coupon titre="À toi : la question de la poignée de porte"
Dernière question, posée debout, la main sur la porte. « Coupon égal au taux exigé, donc cent. Toujours ? » Beaucoup de candidats répondent oui.
:::
