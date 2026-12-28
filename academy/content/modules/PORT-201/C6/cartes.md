## Un point six par an {#S1}

:::mission ref=K01 kp=PORT-201.C6:frais retour=S5 titre="« Un point six, ce n'est rien »"
Une amie, monitrice de plongée, a reçu $30\,000$ €. Deux plaquettes sont posées sur la table : Vedette et Reflet. « Entre les deux, il y a un point six de frais. Autant dire rien, non ? » Réponds au jugé, puis dis à quel point tu es sûr.
--- apres ---
Pour faire jeu égal avec Reflet, Vedette doit gagner $7{,}73$ % par an avant frais, soit $1{,}73$ point de plus que le marché, en moyenne, pendant vingt ans. La question n'est donc pas « gestion active ou passive ? », mais : « qu'est-ce qui me fait croire à ce $1{,}73$ point ? »
:::

:::predire ref=K02 kp=PORT-201.C6:frais titre="L'année où tout baisse"
Mauvaise année : le marché recule, et Vedette avec lui. Ton amie se console. « Au moins, eux non plus n'ont rien gagné. »
--- apres ---
Les frais se prennent sur l'**encours**, tout l'argent confié, année bonne ou mauvaise. Aucune facture n'arrive : la somme sort du fonds avant qu'on t'affiche un résultat. Voilà pourquoi personne ne la remarque.
:::

:::exemple ref=K03 kp=PORT-201.C6:frais pourquoi_apres=2 titre="Reflet, première année"
Exemple fictif. Reflet est un **fonds indiciel** (*index fund*) : il copie un indice, sans rien choisir. Il reçoit $30\,000$ €, gagne $6$ %, puis prélève $0{,}2$ % en fin d'année.
--- etape but="Faire grandir l'argent" ---
$30\,000 \times 1{,}06 = 31\,800$ €.
--- etape but="Retirer les frais" ---
$31\,800 \times 0{,}002 = 63{,}60$ €. Il reste $31\,736{,}40$ €.
--- etape but="Réunir les deux gestes" ---
$1{,}06 \times 0{,}998 = 1{,}05788$ : en un an, l'argent a été multiplié par ce nombre. Le rendement **net** est de $5{,}79$ %.
:::

:::carte ref=K04 kp=PORT-201.C6:frais lire=prop-net titre="Un an, un seul facteur"
$r$ : le rendement avant frais. $f$ : les frais. Un an multiplie l'argent par $(1 + r)(1 - f)$, et $n$ années répètent ce geste : $$C_n = C_0\,\big[(1 + r)(1 - f)\big]^n$$ Essaie avec Vedette.
:::

:::manipuler modele=fonction famille=exponentielle u0=30000 taux=0.0409 x=0 x_min=0 x_max=30 x_pas=1 compare=exponentielle compare_u0=30000 compare_taux=0.0579 nom_a=Vedette nom_b=Reflet nom_y=capital unite_x=ans unite_y=€ sans=formule lettre=n ref=K05 kp=PORT-201.C6:frais titre="Quand l'écart dépasse la mise"
Fais avancer les années et surveille l'espace entre les deux courbes. En passant à vingt ans, arrête-toi : c'était la question de ton amie.
--- apres ---
À dix ans, l'écart n'atteignait pas le tiers de celui de la vingtième année. Un petit écart de taux se voit à peine au début. Puis il prend toute la place.
:::

:::piege ref=K06 kp=PORT-201.C6:frais confiance=oui titre="« Si le marché monte, tu ne sentiras rien »"
Le vendeur de Vedette a une réponse toute prête : avec un marché à $9$ % au lieu de $6$ %, les frais deviendraient un détail.
--- apres ---
Divise un capital par l'autre : $\left(\dfrac{0{,}982}{0{,}998}\right)^{20} \approx 0{,}724$. Le marché a disparu du calcul. Mêmes placements, mêmes frais : Vedette finit $27{,}6$ % sous Reflet, que l'époque soit belle ou triste.
:::

:::carte ref=K07 kp=PORT-201.C6:frais titre="À toi : le nombre à battre"
Vedette est un fonds **actif** : un gérant choisit les titres. S'il choisit mieux que l'indice, il peut encore gagner. Cherche le rendement avant frais qui lui donnerait le même facteur que Reflet.
--- apres ---
$7{,}73$ % quand le marché fait $6$ % : **$1{,}73$ point de mieux par an**, et pas $1{,}6$. Première pièce du dossier. Reste la vraie question : d'où viendraient-ils ?
:::

:::recap refs=P1,K04 titre="Sans regarder"
:::

## Ce que le prix sait déjà {#S2}

:::predire ref=K08 kp=PORT-201.C6:formes confiance=oui titre="Le journal du matin"
« Notre gérant réagit à l'information », promet Vedette. Faisons pareil. Il est tôt, le journal est sur le comptoir, et la nouvelle est bonne.
--- apres ---
Les $3$ € sont allés à celui qui possédait l'action **hier soir**. Toi, tu as payé la nouvelle à son prix. Pour en vivre, il aurait fallu la connaître avant les autres.
:::

:::carte ref=K09 kp=PORT-201.C6:formes lire=def-efficience titre="Seule la surprise fait bouger"
Un marché est **efficient** (*efficient market*) pour une information quand le prix la contient déjà : la connaître ne fait pas gagner plus que ce que le risque mérite. Le prix ne bouge alors que pour une **surprise**.
--- apres ---
Une bonne nouvelle, et l'action baisse. Le prix ne demande pas « est-ce bien ? ». Il demande « est-ce mieux que prévu ? ».
:::

:::estompe ref=K10 kp=PORT-201.C6:formes montrer=1 parties=b,c,d titre="Un contrat à trois chances sur quatre"
Demain matin, la réponse tombe. Le prix de ce soir contient déjà une partie de l'histoire.
--- etape but="Ce que le prix contient déjà" ---
$0{,}75 \times 8 = 6$ €. Sans cet espoir, l'action vaudrait $46 - 6 = 40$ €.
--- etape but="Si c'est signé" ---
$40 + 8 = 48$ € : l'action gagne $2$ €.
--- etape but="Si c'est refusé" ---
Elle retombe à $40$ € : elle perd $6$ €.
--- etape but="En moyenne" ---
$0{,}75 \times 2 - 0{,}25 \times 6 = 0$ : attendre la nouvelle ne rapporte rien.
:::

:::classer ref=K11 kp=PORT-201.C6:formes titre="Qui peut le savoir ce soir ?"
« Le prix sait déjà. » D'accord, mais il sait **quoi** ? Range ces cinq informations dans la plus petite boîte qui les contient.
--- apres ---
Trois boîtes, l'une dans l'autre. Tout cours passé est public, et l'ensemble de ce qui existe contient aussi les secrets. Il suffit maintenant de leur donner un nom.
:::

:::carte ref=K12 kp=PORT-201.C6:formes lire=def-formes figure=trois-boites titre="Trois boîtes, trois formes"
Le prix contient déjà les cours passés : **forme faible**. Tout ce qui est public : **semi-forte**. Même les secrets : **forte**. Chaque forme promet plus que la précédente. Maintenant, casse-en une.
--- apres ---
La forme forte est la moins crédible : un dirigeant en sait plus que le prix. Mais acheter avec un secret d'entreprise est interdit sur les grands marchés.
:::

:::predire ref=K13 kp=PORT-201.C6:preuves titre="La règle de ton cousin"
S&P 500, de 2007 à 2013. L'indice a monté $57{,}21$ % des lendemains de séance sans hausse, contre $54{,}74$ % toutes séances confondues. Ton cousin y voit une machine à billets : acheter ces lendemains-là. Mettons-y un prix.
--- apres ---
Un petit penchant, trouvé après coup, sur une seule période, puis mangé par les frais. La forme faible ne dit pas « aucun motif ». Elle dit : « rien qui paie, une fois tout compté ».
:::

:::piege ref=K14 kp=PORT-201.C6:preuves confiance=oui titre="Agité aujourd'hui, agité demain"
Deux autres fréquences, sur le même indice et les mêmes années. Cette fois, l'écart est énorme.
--- apres ---
Savoir que la mer sera forte ne dit pas de quel côté le bateau penchera. L'agitation prévue aide à mesurer le risque de demain, pas à choisir entre acheter et vendre.
:::

:::carte ref=K15 kp=PORT-201.C6:preuves titre="À toi : quatre points de trop ?"
Un gérant fait quatre points de mieux que le marché, chaque année. Les prix se trompent donc ? Avant de conclure, demande-lui son **bêta**, et refais le calcul du chapitre précédent.
--- apres ---
Quand un gain paraît trop beau, il y a deux suspects : le prix, qui ignorait quelque chose, ou le modèle, qui mesure mal le risque. Aucun test ne juge l'un sans supposer l'autre.
:::

:::recap refs=K09,P2 titre="Sans regarder"
:::

## Qui paie les gagnants ? {#S3}

:::predire ref=K16 kp=PORT-201.C6:somme-nulle confiance=oui titre="Tous les gérants dans une seule équipe"
Un gérant peut battre le marché. Et tous ensemble ? Réunis les meilleurs analystes du monde, donne-leur des ordinateurs, et réfléchis à une chose : à qui achètent-ils ?
--- apres ---
Quand l'un d'eux achète un titre qui va monter, le vendeur est de la même équipe. Vérifions-le avec cent euros.
:::

:::estompe ref=K17 kp=PORT-201.C6:somme-nulle montrer=1 parties=b,c,d titre="Cent euros de marché"
Deux groupes se partagent tout le marché. L'un ne choisit rien, l'autre choisit tout. Le premier calcul est fait.
--- etape but="Le gain de tout le monde" ---
$100 \times 0{,}07 = 7$ €.
--- etape but="La part des fonds indiciels" ---
$40 \times 0{,}07 = 2{,}80$ € : ils détiennent une copie exacte du marché.
--- etape but="Ce qui reste aux gérants actifs" ---
$7 - 2{,}80 = 4{,}20$ €, soit $\dfrac{4{,}20}{60} = 7$ %.
--- etape but="Après leurs frais" ---
$7 - 1{,}5 = 5{,}5$ %.
:::

:::carte ref=K18 kp=PORT-201.C6:somme-nulle lire=prop-arithmetique figure=cent-euros titre="Une moyenne, pas une condamnation"
Avant frais, les gérants actifs **pris ensemble** font exactement le marché. Après frais, ils font moins, de ce qu'ils coûtent. Aucune opinion là-dedans : une soustraction. Mais elle parle du groupe. Et d'un seul gérant ?
:::

:::pont ref=K19 kp=PORT-201.C6:somme-nulle domaine=physique titre="Le marché est un pivot"
Sur les $60$ € actifs, $25$ battent le marché de deux points. Les $35$ autres paient. De combien ? Tu l'as déjà calculé en physique, avec des poids sur une balance.
--- apres ---
$1{,}43$ mètre, ou $1{,}43$ point : quand $25$ € font $9$ %, les $35$ autres font en moyenne $5{,}57$ %. Les écarts à une moyenne se compensent toujours, comme les moments autour d'un pivot.
:::

:::manipuler modele=loi famille=binomiale n=10 p=0.5 seuil=5 seuil_min=0 seuil_max=10 seuil_pas=1 nom_x="années gagnantes" sans=esperance,ecart_type ref=K20 kp=PORT-201.C6:selection titre="Huit années sur dix"
La plaquette l'imprime en grand : « notre gérant a battu le marché huit années sur dix ». Voici ce que fait le **hasard seul**. Amène le seuil sur $8$, lis la probabilité, puis pense à une foule de $200$ gérants.
--- apres ---
Onze plaquettes en or, onze gérants qui ne savent rien. Chacune dit la vérité. Aucune ne dit combien de gérants on avait regardés.
:::

:::estompe ref=K21 kp=PORT-201.C6:selection montrer=1 parties=b,c titre="Dans la foule, combien savent vraiment ?"
Supposons que le talent existe, mais qu'il soit rare. On garde ceux qui ont réussi au moins huit années sur dix. Qui sont-ils ?
--- etape but="Les doués qui passent" ---
$50 \times 0{,}383 \approx 19$ gérants.
--- etape but="Les chanceux qui passent" ---
$950 \times 0{,}055 \approx 52$ gérants.
--- etape but="La part des doués" ---
$\dfrac{19}{19 + 52} \approx 27$ %. On était parti de $5$ % : le palmarès compte, mais il ne prouve pas.
:::

:::predire ref=K22 kp=PORT-201.C6:selection figure=dix-fonds titre="Les sept qui restent"
La maison de Vedette est fière de ses fonds : « $7$ % par an en moyenne ». Le calcul est exact. Trois barres pâles manquent pourtant dans sa brochure.
--- apres ---
Personne n'a menti. Les fonds fermés n'ont simplement plus de ligne dans le tableau. Et les fonds que l'on ferme sont rarement les meilleurs.
:::

:::carte ref=K23 kp=PORT-201.C6:selection lire=def-survivant titre="Le cimetière des fonds"
Juger un groupe sur ceux qui restent, c'est le **biais du survivant** (*survivorship bias*). Avant de lire une moyenne, demande combien ont disparu en route. À toi de les remettre dans le calcul.
:::

:::piege ref=K24 kp=PORT-201.C6:selection confiance=oui titre="La plaquette, ligne par ligne"
Tu as maintenant de quoi lire un vendeur. Prends un crayon : certaines lignes sont vraies, et pourtant il leur manque quelque chose.
--- apres ---
Ligne $3$ : $16{,}39$ %, c'est l'indice **sans** ses dividendes. Un ETF du même indice, dividendes réinvestis, a fait $17{,}72$ % en 2025. Le fonds était derrière, pas devant.
:::

:::recap refs=P3,K15,K23 titre="Sans regarder"
:::

## Une politique écrite {#S4}

:::predire ref=K25 kp=PORT-201.C6:politique titre="Le printemps où tout s'effondre"
Vedette ou Reflet, il reste une question qu'aucune des deux plaquettes ne pose : que fera ton amie le jour où ça baisse vraiment ?
--- apres ---
« Moins $30$ % » se lit calmement. Neuf mille euros, non. C'est ce matin-là que l'on vend au plus bas, sauf si l'on avait décidé avant. D'où la dernière pièce du dossier.
:::

:::carte ref=K26 kp=PORT-201.C6:politique lire=def-profil titre="Quatre lignes sur elle"
**Horizon** : quand l'argent servira. **Besoins** d'ici là. **Capacité** : la perte qui ne change rien à sa vie. **Tolérance** : la perte qu'elle supporte sans tout vendre. La plus petite des deux commande. Voyons combien d'actions elle permet.
--- apres ---
Le scénario est un choix, pas une limite : une baisse peut être plus forte, et les obligations peuvent baisser aussi. On l'écrit donc à côté du nombre.
:::

:::exemple ref=K27 kp=PORT-201.C6:politique pourquoi_apres=3 titre="Une bonne année dérègle tout"
Exemple fictif. $18\,000$ € d'actions, $12\,000$ € d'obligations : la cible est $60$ / $40$. En un an, les actions gagnent $25$ %, les obligations $2$ %.
--- etape but="Peser à nouveau" ---
$22\,500$ € et $12\,240$ € : total $34\,740$ €.
--- etape but="Lire le nouveau poids" ---
$\dfrac{22\,500}{34\,740} \approx 64{,}8$ % d'actions. Elle risque plus qu'elle ne l'avait décidé, sans avoir rien fait.
--- etape but="Calculer la cible" ---
$0{,}6 \times 34\,740 = 20\,844$ €.
--- etape but="Passer l'ordre" ---
Vendre $22\,500 - 20\,844 = 1\,656$ € d'actions, et acheter autant d'obligations.
:::

:::estompe ref=K28 kp=PORT-201.C6:politique montrer=1 parties=b,c titre="Et après une mauvaise année ?"
Même départ, même cible, mais les actions perdent $30$ %. Le premier calcul est fait. Avant de finir, demande-toi si tu aurais envie de passer cet ordre.
--- etape but="Peser à nouveau" ---
$18\,000 \times 0{,}7 = 12\,600$ € et $12\,000 \times 1{,}05 = 12\,600$ €.
--- etape but="Lire le nouveau poids" ---
Deux moitiés égales : $50$ % d'actions.
--- etape but="Passer l'ordre" ---
$0{,}6 \times 25\,200 = 15\,120$ € : il faut acheter $2\,520$ € d'actions.
:::

:::carte ref=K29 kp=PORT-201.C6:politique lire=def-reequilibrage figure=derive-poids titre="La règle décide avant toi"
**Rééquilibrer** (*rebalancing*), c'est ramener chaque part à son poids cible. La règle s'écrit d'avance : à une **date** fixe, ou dès qu'une part s'écarte de plus de tant de **points**. Elle fait acheter ce qui a baissé, quand personne n'en a envie.
--- apres ---
$64$ % au lieu de $60$ % : l'écart reste dans la marge, donc on ne touche à rien. Une bonne règle dit aussi quand **ne pas** agir.
:::

:::piege ref=K30 kp=PORT-201.C6:politique confiance=oui titre="« On vend haut, on achète bas »"
« Rééquilibrer fait donc gagner plus », conclut ton amie. Essaie sur deux années de hausse d'affilée.
--- apres ---
Ici, la règle a coûté presque un euro sur cent. Quand les prix montent puis reviennent, elle en rapporte un peu. Ce qu'elle tient, c'est le **risque** choisi, pas un gain.
:::

:::travail duree=25 titre="La politique de ton amie, en une page"
Ses réponses : $28$ ans, $30\,000$ €, rien à retirer avant vingt ans, un loyer payé par son salaire. « Si je perdais plus de $9\,000$ €, je vendrais tout. » Écris sa politique d'investissement. Les parts, c'est toi qui les choisis et qui les expliques.
--- grille ---
- L'horizon est écrit en années.
- La perte supportable est écrite en euros, à côté du scénario qui sert à la calculer.
- Les poids cibles totalisent $100$ %.
- La règle de rééquilibrage donne une date ou un écart en points.
- Les frais annuels sont écrits, et une phrase dit pourquoi on accepte de les payer.
- Une phrase dit ce qui ne fera **pas** changer la politique.
--- apres ---
Aucune répartition n'est « la bonne » : elle découle de ses réponses. Les impôts et les types de comptes changent selon le pays ; ils viendraient sur une autre page.
:::

:::recap refs=K29,K07,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K31 kp=PORT-201.C6:formes titre="À toi : ce que cote une rumeur"
« Cette action est à $52$ €. Que croit le marché ? » Le recruteur n'ajoute que deux nombres et regarde sa montre.
--- apres ---
À voix haute : « Le marché donne environ six chances sur dix à l'offre. Pour acheter, je devrais croire à plus, et dire ce que je sais de plus que lui. »
:::

:::carte ref=K32 kp=PORT-201.C6:somme-nulle titre="À toi : un quart de héros"
« Un quart des gérants brille. Et les autres ? » Un des nombres de l'énoncé ne sert à rien. À toi de dire lequel, avant de calculer.
--- apres ---
À voix haute : « Ensemble, ils font le marché. Je pose la moyenne, j'isole les autres. La part des fonds indiciels ne change rien, puisqu'ils sont déjà au marché. »
:::

:::carte ref=K33 kp=PORT-201.C6:selection titre="À toi : combien de doués pour y croire ?"
On te rappelle le palmarès « huit années sur dix ». Puis on retourne la question : que faudrait-il **supposer** pour que le talent devienne l'explication la plus probable ?
--- apres ---
À voix haute : « Il faudrait au moins un gérant doué sur huit. Si je pense qu'ils sont plus rares, ce palmarès me parle d'abord de chance. »
:::

:::carte ref=K34 kp=PORT-201.C6:selection titre="À toi : dix fonds dans une cave"
Une maison lance des petits fonds en secret, attend, puis n'ouvre au public que les gagnants. « Quelle chance a-t-elle d'avoir un beau palmarès à vendre, si personne n'a de talent ? »
--- apres ---
À voix haute : « Un fonds sans talent a une chance sur huit de réussir trois ans de suite. Avec dix essais, la maison a presque trois chances sur quatre d'en avoir un à vendre. »
:::

:::carte ref=K35 kp=PORT-201.C6:somme-nulle titre="À toi : si plus personne ne choisissait"
« Si les gérants perdent en moyenne, tout le monde devrait acheter l'indice. » Le recruteur veut te voir pousser le raisonnement jusqu'au bout.
--- apres ---
À voix haute : « Si personne n'analyse, analyser devient très payant, donc des gérants reviennent. Il faut des deux, et ce raisonnement ne dit pas en quelle proportion. »
:::
