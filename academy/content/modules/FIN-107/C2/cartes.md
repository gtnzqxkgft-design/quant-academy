## Deux fiches, le même chiffre {#S1}

:::mission ref=K01 kp=FIN-107.C2:meme-definition retour=S6 titre="Une enveloppe, deux verreries"
Ta banque ne prêtera qu'à une seule. Tu n'as que dix secondes et deux fiches presque jumelles. Réponds au jugé : à la fin du chapitre, tu referas les calculs.
:::

:::predire ref=K02 kp=FIN-107.C2:brut-net confiance=oui titre="Deux collègues, deux chiffres"
Placenor exploite des parkings dans vingt villes. Elle demande un prêt. Deux collègues lisent les mêmes comptes, le même matin. Rappel : l'EBITDA est le résultat avant intérêts, impôt et amortissements.
--- apres ---
Aucun des deux ne ment. Le danger commence quand la fiche dit « $4{,}5$ fois » sans dire **de quoi**.
:::

:::manipuler modele=fonction famille=affine ref=K03 kp=FIN-107.C2:brut-net titre="Un emprunt qui dort" m=0.01 p=4.5 x=0 x_min=0 x_max=200 x_pas=10 niveau=6 compare=affine compare_m=0 compare_p=4 nom_x="somme empruntée" nom_y="dette / EBITDA" nom_a=brute nom_b=nette unite_x=M€ unite_y=fois sans=racines,formule masquer=antecedent
Placenor emprunte et ne dépense rien. Fais monter la somme jusqu'à ce que la dette brute touche $6$. Surveille l'autre ligne.
--- apres ---
La brute a grimpé de $4{,}5$ à $6$. La nette n'a pas quitté $4{,}0$ : chaque euro emprunté attend sur le compte. Le même geste déclenche une alarme sur une fiche, et rien sur l'autre.
:::

:::carte ref=K04 kp=FIN-107.C2:brut-net lire=def-leviers figure=deux-leviers titre="Levier brut, levier net"
Mesurer la dette en EBITDA, c'est calculer un **levier**. **Brut** (*gross leverage*) : toute la dette. **Net** (*net leverage*) : la dette moins la trésorerie libre. Il se lit en « fois ».
:::

## Brute ou nette ? {#S2}

:::piege ref=K05 kp=FIN-107.C2:brut-net confiance=oui titre="Trente millions derrière une frontière"
Placenor gère aussi des parkings à l'étranger. En bas d'une page, une note de deux lignes parle de sa trésorerie.
--- apres ---
« Trésorerie » est un total. Avant de la retirer, demande où elle dort et qui a le droit d'y toucher.
:::

:::classer ref=K06 kp=FIN-107.C2:brut-net titre="Quel argent paierait la banque demain ?"
Cinq sommes, toutes trouvées dans les comptes de Placenor. Certaines ont l'air d'être à elle.
--- apres ---
Deux tests suffisent : est-ce à elle, et est-ce disponible tout de suite ? Une fiche qui retire tout ce qui ressemble à de l'argent affiche un net trop beau.
:::

:::predire ref=K07 kp=FIN-107.C2:brut-net confiance=oui titre="Trois jours plus tard"
Sur la fiche du $31$ décembre, le levier net est de $4{,}0$. Tu la lis le $4$ janvier. Entre les deux, un virement est parti.
--- apres ---
Une seule signature, et le net a pris $0{,}4$. Le brut n'a pas bougé. La caisse peut partir en une matinée ; la dette, elle, reste à payer. Demande toujours les deux, avec la date.
:::

:::recap refs=K04,K07 kp=FIN-107.C2:brut-net titre="La caisse et le levier, sans regarder"
:::

## Deux façons de couvrir les intérêts {#S3}

:::predire ref=K08 kp=FIN-107.C2:deux-couvertures titre="Retrouve la recette"
Nouvelle question sur Placenor : son activité paie-t-elle ses intérêts ? Deux fiches, encore deux chiffres. La recette du second n'est écrite nulle part.
--- apres ---
La première demande : l'activité dégage-t-elle assez ? La seconde ajoute : et une fois le matériel usé remplacé ? L'amortissement sert ici d'estimation de ce remplacement.
:::

:::carte ref=K09 kp=FIN-107.C2:deux-couvertures lire=def-couvertures titre="Deux couvertures des intérêts"
**Couverture des intérêts** (*interest cover*) : combien de fois l'activité paie les intérêts de l'année. Par l'**EBITDA**, avant l'usure. Par le **résultat d'exploitation**, après : ici, EBITDA moins amortissements. La seconde est la plus sévère. Écris toujours laquelle.
:::

:::exemple ref=K10 kp=FIN-107.C2:deux-couvertures pourquoi_apres=4 titre="La fiche complète de Placenor"
Exemple fictif, en M€ : dette $450$, trésorerie libre $50$, EBITDA $100$, amortissements $16$, intérêts $36$.
--- etape but="Levier brut : tout ce qu'elle doit" ---
$450/100 = 4{,}50$ fois.
--- etape but="Levier net : ce qui resterait, caisse vidée" ---
$(450 - 50)/100 = 4{,}00$ fois.
--- etape but="EBITDA sur intérêts : avant l'usure" ---
$100/36 = 2{,}78$ fois.
--- etape but="Résultat d'exploitation sur intérêts : après l'usure" ---
$(100 - 16)/36 = 84/36 = 2{,}33$ fois.
:::

:::estompe ref=K11 kp=FIN-107.C2:deux-couvertures montrer=1 parties=b,c,d titre="Hautmât, la fiche à finir"
Hautmât loue des pylônes aux opérateurs de téléphone. Le stagiaire est parti déjeuner après la première ligne.
--- etape but="Levier brut" ---
$280/80 = 3{,}50$ fois.
--- etape but="Levier net" ---
$(280 - 40)/80 = 3{,}00$ fois.
--- etape but="EBITDA sur intérêts" ---
$80/16 = 5{,}00$ fois.
--- etape but="Résultat d'exploitation sur intérêts" ---
$(80 - 20)/16 = 3{,}75$ fois.
:::

:::predire ref=K12 kp=FIN-107.C2:deux-couvertures confiance=oui titre="Des pylônes et des trottinettes"
D'un côté, des pylônes qui tiendront trente ans. De l'autre, des trottinettes en libre-service, bonnes pour la casse au bout de deux. Les deux fiches annoncent pourtant le même chiffre.
--- apres ---
L'EBITDA flatte ceux qui usent vite leur matériel. Pour eux, commence par le résultat d'exploitation.
:::

:::classer ref=K13 kp=FIN-107.C2:deux-couvertures titre="À chaque question son ratio"
Le comité ne dit jamais « donne-moi le levier net ». Il pose une question. À toi d'entendre quel ratio y répond.
:::

:::carte ref=K14 kp=FIN-107.C2:deux-couvertures titre="Filambre, sans aide"
Filambre tire de la fibre jusque dans les villages. Une fiche vide, quatre lignes à remplir. Garde tes réponses sous la main : elles vont resservir très vite.
:::

:::recap refs=K09,P3 kp=FIN-107.C2:deux-couvertures titre="Après l'usure, sans regarder"
:::

## Comparer sans se faire avoir {#S4}

:::predire ref=K15 kp=FIN-107.C2:meme-definition confiance=oui titre="Trois fois, et trois fois"
Hautmât et Filambre envoient chacune leur fiche. Une ligne chacune, le même chiffre. Tu connais déjà leurs comptes.
--- apres ---
Un seul chiffre, deux recettes, et l'égalité était fausse. Repense à la mission : tu as déjà vu cela quelque part.
:::

:::piege ref=K16 kp=FIN-107.C2:meme-definition confiance=oui titre="Le chiffre a maigri, pas la dette"
Deux mois passent. Placenor renvoie une fiche bien plus flatteuse, avec le mot « brute » écrit en gras.
--- apres ---
On appelle cela un **EBITDA ajusté** (*adjusted*). Un ajustement peut être honnête. Il reste une hypothèse de l'emprunteur, écrite par celui qui veut le prêt.
:::

:::carte ref=K17 kp=FIN-107.C2:meme-definition lire=def-meme figure=quatre-chiffres titre="Une société, quatre chiffres"
Avant de comparer, quatre questions. Quelle **dette** : brute, nette, loyers longs compris ? Quel **EBITDA** : publié ou ajusté ? Quelle **date** ? La même chose **en face** ? Une seule différence, et on recalcule.
:::

:::carte ref=K18 kp=FIN-107.C2:meme-definition titre="À toi : la note de bas de page"
Un EBITDA ajusté s'explique quelque part, en petits caractères. Voici la note de Placenor. Cherche l'argent qui n'existe pas encore.
--- apres ---
Une dépense passée se prouve avec une facture ; une économie future, non. Et une dépense « exceptionnelle » qui revient trois ans de suite n'a plus rien d'exceptionnel.
:::

:::estompe ref=K34 kp=FIN-107.C2:meme-definition montrer=1 parties=b,c,d titre="Remonter du chiffre annoncé"
La fiche ne donne qu'un quotient flatteur. On le démonte, morceau par morceau, dans l'autre sens.
--- etape but="Retrouver la dette nette" ---
$2{,}4 \times 150 = 360$ M€.
--- etape but="Remettre la caisse" ---
$360 + 60 = 420$ M€ de dette brute.
--- etape but="Retirer les promesses" ---
$150 - 30 = 120$ M€ d'EBITDA publié.
--- etape but="Diviser" ---
$420/120 = 3{,}5$ fois.
:::

:::classer ref=K19 kp=FIN-107.C2:meme-definition titre="Comparables, ou pas ?"
Quatre paires de fiches sur ton bureau, et une réunion dans dix minutes. Lesquelles peuvent partir telles quelles ?
--- apres ---
Pour des loyers longs, regarde le haut **et** le bas. Un EBITDA mesuré avant loyers va avec une dette qui les contient. Sinon, ils ne sont comptés nulle part.
:::

:::pont ref=K20 kp=FIN-107.C2:meme-definition domaine=physique titre="Vingt-six, ou soixante-dix-sept ?"
Aucune dette ici. Deux villes, deux thermomètres, et un voyageur qui choisit sa veste en regardant le plus grand nombre.
--- apres ---
Le plus grand nombre désignait la ville la plus froide. Personne ne compare deux températures sans regarder l'échelle. Un levier sans définition est un thermomètre sans unité.
:::

:::recap refs=K17,P4 kp=FIN-107.C2:meme-definition titre="Une seule définition, sans regarder"
:::

## Où est la limite ? {#S5}

:::predire ref=K21 kp=FIN-107.C2:seuil confiance=oui titre="« Sous 6, c'est bon »"
Ton collègue a retenu un nombre d'un texte officiel. Il l'a collé sur son écran : « sous $6$, c'est bon ». Lis la phrase entière avant de le croire.
--- apres ---
Un seuil d'alerte ne se retourne pas. « Au-dessus, il faut s'expliquer » ne veut pas dire « en dessous, tout va bien ».
:::

:::carte ref=K22 kp=FIN-107.C2:seuil lire=def-seuil titre="Ce que compte le 6"
Le $6$ de la Banque centrale européenne porte sur la dette **totale**, **sans retirer la trésorerie**, **quand le prêt est accordé**. Un seuil n'a de sens qu'avec sa définition. Ici, c'est un signal : au-dessus, le dossier doit rester une exception.
:::

:::predire ref=K24 kp=FIN-107.C2:stabilite figure=cinq-annees titre="Le même 4,5, deux fois"
Orpixel crée des jeux vidéo. Même dette que Placenor, mêmes intérêts, et fin 2025 le même levier. Regarde les cinq dernières années avant de choisir.
--- apres ---
Un levier est une photo. Il divise la dette d'aujourd'hui par l'EBITDA d'**une** année, souvent la dernière. Reste à savoir si cette année reviendra.
:::

:::carte ref=K25 kp=FIN-107.C2:stabilite lire=def-stabilite titre="La pire des cinq années"
Refais les comptes avec la plus mauvaise année de chacune. Avant de calculer, parie : le levier d'Orpixel dépassera-t-il $10$ fois ?
--- apres ---
Placenor bouge à peine. Orpixel dépasse $11$ fois sans avoir emprunté un euro. Le $4{,}5$ valait ce que valait l'EBITDA du dessous.
:::

:::pont ref=K27 kp=FIN-107.C2:stabilite domaine=physique titre="La passerelle et la foule"
Une ingénieure doit dire si une passerelle tiendra. On lui donne la charge d'un jour ordinaire. Elle demande autre chose.
--- apres ---
On calcule une passerelle pour la pire heure, puis on ajoute une marge. Un prêteur raisonne ainsi : l'échéance tombe aussi la mauvaise année.
:::

:::piege ref=K23 kp=FIN-107.C2:seuil confiance=oui titre="Le trait sur le mur"
Dans la salle du comité, quelqu'un a tracé un trait à $5$ fois. Deux dossiers arrivent, un de chaque côté.
--- apres ---
Le trait range les dossiers en deux piles : ceux qu'il faut justifier par écrit, et ceux qu'on oublie de questionner. La seconde peut être la plus dangereuse.
:::

:::pont ref=K28 kp=FIN-107.C2:deux-couvertures domaine=finance titre="Une table qui change un ratio en note"
Un professeur de l'université de New York publie chaque année une table, sur des sociétés américaines. On y entre une couverture des intérêts, on lit une note de crédit. Encore faut-il entrer la bonne.
--- apres ---
Avec le chiffre de la fiche, tu aurais lu une note trop flatteuse. La table est citée dans la lecture du chapitre. Quand tu l'ouvriras, cherche d'abord quel résultat elle divise par les intérêts.
:::

:::travail duree=30 titre="Deux leviers, une vraie société"
Ouvre la lettre aux actionnaires de Thermador Groupe sur ses comptes de 2025 (lien dans la lecture du chapitre). Relève la dette bancaire, la trésorerie et le résultat opérationnel. Divise la dette, brute puis nette, par ce résultat. Ce n'est pas un levier en EBITDA : trouve à ton ratio un nom qui le dise.
--- grille ---
- J'ai noté les deux montants, leur unité et leur date.
- Chaque ratio porte son nom complet : brut ou net, et par quoi je divise.
- J'ai écrit si la trésorerie dépasse la dette, ou non.
- Une phrase dit ce qu'il me manque pour comparer avec une autre société.
--- apres ---
Une dette nette négative existe : la société a plus d'argent que de dettes. On dit alors « trésorerie nette ». Ce travail apprend à lire des comptes, pas à choisir une action.
:::

:::recap refs=K26,K22,P5 kp=FIN-107.C2:stabilite titre="La pire année et le 6, sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K32 kp=FIN-107.C2:stabilite titre="À toi : la question du titre"
Elle peut tomber telle quelle, sans contexte. Réponds d'abord à voix haute, en deux phrases. Puis lis quatre candidats : lequel rappellerais-tu ?
:::

:::carte ref=K29 kp=FIN-107.C2:meme-definition titre="À toi : 3,2 contre 4,0"
Le recruteur pose deux fiches sur la table. « Laquelle est la plus endettée ? Vous avez une minute. »
:::

:::carte ref=K30 kp=FIN-107.C2:deux-couvertures titre="À toi : les taux montent de deux points"
« Placenor a tout emprunté à taux variable. Que devient sa couverture ? » Attention au mot : couverture de quoi, et par quoi ?
:::

:::carte ref=K31 kp=FIN-107.C2:brut-net titre="À toi : racheter un concurrent à crédit"
« Une société achète un concurrent entièrement à crédit. Son levier peut-il baisser ? » Réponds d'instinct, puis vérifie avec deux prix.
--- apres ---
Le ratio s'allège, mais la dette a grossi de $80$ M€. Tout repose sur les $20$ d'EBITDA achetés : s'ils n'arrivent pas, le levier est à $5{,}3$.
:::

:::carte ref=K33 kp=FIN-107.C2:meme-definition titre="À toi : les deux fiches, ouvertes"
Les comptes des deux verreries reviennent, avec deux lignes de plus. Démonte le $0{,}8$ de Flacorel, puis écris ta ligne dans la note de crédit.
:::
