## 300 000 € font la sieste {#S1}

:::mission ref=K01 kp=FIN-108.C2:choisir retour=S7 titre="Sept mille deux cents euros sans rien faire"
La neige fond et le compte de Valnive est plein. Le directeur a déjà le stylo en main. Réponds au jugé, et dis à quel point tu en es sûr. Tu referas le calcul à la fin.
:::

:::predire ref=K02 kp=FIN-108.C2:interets titre="Le directeur sait compter"
Son calcul est juste, au centime près. Il a pourtant sauté une question.
--- apres ---
Un taux est un prix **par an**. Devant une affiche, demande d'abord : pendant combien de temps ?
:::

:::predire ref=K03 kp=FIN-108.C2:interets titre="Et une seule nuit ?"
Oublie les mois. Descends à la plus petite durée que la banque facture.
--- apres ---
**$20$ € par jour** : c'est le loyer de ces $300\,000$ €. Garde ce nombre. Avec lui, tu réponds au directeur sans formule : il ne reste qu'à compter les jours.
:::

:::carte ref=K04 kp=FIN-108.C2:interets lire=def-interets figure=ruban-jours titre="Le loyer de l'argent"
Un **intérêt** est un loyer : tant par jour. $$I = C \times r \times \frac{\text{jours}}{360}$$
$C$ est la somme, $r$ le taux d'une année. Quand tu places, tu touches ce loyer. Quand tu empruntes, tu le paies.
:::

:::piege ref=K05 kp=FIN-108.C2:interets confiance=oui titre="3 mois, 2,4 %"
L'affiche tient toute la vitrine. Le chiffre est énorme, le reste est en petit.
--- apres ---
« $3$ mois » dit **combien de temps**. « $2{,}4$ % » dit **à quel prix par an**. Une durée écrite à côté d'un taux ne change pas son unité.
:::

:::pont ref=K06 kp=FIN-108.C2:interets domaine=physique titre="Vingt kilowatts"
Derrière la station, les canons à neige ronflent. Une étiquette, un nombre : $20$ kW. Combien cela coûte-t-il ? L'étiquette ne le sait pas.
--- apres ---
Une puissance attend une durée pour devenir une consommation. Un taux attend une durée pour devenir des euros. Même geste, même oubli.
:::

:::manipuler ref=K07 kp=FIN-108.C2:interets modele=fonction famille=affine m=20 p=-300 x=0 x_min=0 x_max=90 x_pas=5 niveau=600 nom_x="jours de placement" nom_y="gain net" unite_x=jours unite_y=€ sans=racines,formule masquer=antecedent titre="La banque prend son ticket"
Le même placement, avec un droit d'entrée. Fais passer les jours : la droite part sous zéro. Arrête-toi quand il reste ce que veut le directeur.
--- apres ---
Pendant les premiers jours, ce placement appauvrit la station. Des frais fixes punissent les séjours courts.
:::

## Une année de 360 jours {#S2}

:::predire ref=K08 kp=FIN-108.C2:base titre="Combien de nuits ?"
Réception de l'hôtel, onze heures du matin. Le client veut sa facture, et il compte lui aussi.
--- apres ---
Une banque compte comme un hôtelier : elle facture des **nuits**. Le premier jour ne compte pas, le dernier compte.
:::

:::carte ref=K09 kp=FIN-108.C2:base lire=def-jours titre="Compter comme l'hôtelier"
Trois morceaux à additionner : la fin du mois de départ, les mois entiers, le début du mois d'arrivée. On prend les **jours réels** du calendrier. Un mois n'a pas toujours $30$ jours.
:::

:::predire ref=K10 kp=FIN-108.C2:base confiance=oui titre="Deux affiches face à face"
Deux banques, de part et d'autre de la rue. Celle de droite a écrit un taux plus haut, en rouge.
--- apres ---
Avant de comparer deux taux, demande en combien de jours chacun découpe l'année. C'est écrit dans le contrat, en petit.
:::

:::carte ref=K11 kp=FIN-108.C2:base lire=def-base titre="La base, écrite en petit"
La **base** est le nombre de jours que la banque met dans une année. Pour l'euro et le dollar à court terme, c'est en général $360$. Pour la livre sterling, $365$. Moins de parts dans l'année, donc une part plus grosse.
:::

:::estompe ref=K12 kp=FIN-108.C2:base montrer=1 parties=b,c titre="Cette fois, tu empruntes"
Décembre : beaucoup de neige, plus un sou. Deux banques répondent dans l'heure. La première offre est déjà chiffrée.
--- etape but="Offre A, en euros" ---
$800\,000 \times 0{,}05 \times \frac{45}{360} = 5\,000$ €.
--- etape but="Offre B, en euros" ---
$800\,000 \times 0{,}0505 \times \frac{45}{365} \approx 4\,981$ €.
--- etape but="Signer" ---
Tu paies ces intérêts : tu prends la plus petite somme, celle de B.
:::

:::recap refs=K04,K09,K11 kp=FIN-108.C2:base titre="Loyer, nuits, base : sans regarder"
:::

## Combien coûte un point ? {#S3}

:::predire ref=K13 kp=FIN-108.C2:point confiance=oui titre="Un demi-point, trois fois rien"
La télécabine a été achetée à crédit. Le conseiller appelle : « Votre taux prend un demi-point. Trois fois rien. »
--- apres ---
« Un demi-point » fait hausser les épaules. « Cinquante mille euros » fait ouvrir un tableur. Quand on te parle en pour cent, réponds en euros.
:::

:::carte ref=K14 kp=FIN-108.C2:point lire=def-point figure=un-point titre="Un point, cent points de base"
De $3$ % à $4$ %, un taux prend **un point**. Un **point de base** (*basis point*) en est le centième : $0{,}01$ %, soit $0{,}0001$. En euros : somme due $\times$ hausse $\times$ part d'année.
:::

:::serie ref=K15 kp=FIN-108.C2:point titre="Traduis, sans calculatrice"
Le journal parle en points de base, le prêteur en points, le directeur en euros. Toi, tu fais l'interprète. Chaque réponse aide la suivante.
:::

:::piege ref=K16 kp=FIN-108.C2:point confiance=oui titre="De 2 % à 3 %"
Sur le papier, le nombre a peu bougé. Regarde la facture.
--- apres ---
« Le taux a pris **un point** » et « les intérêts ont pris **$50$ %** » : deux phrases justes. « Le taux a augmenté de $1$ % » décrirait un passage de $2$ % à $2{,}02$ %.
:::

:::estompe ref=K17 kp=FIN-108.C2:point montrer=1 parties=b,c titre="La lettre de la vallée d'à côté"
Une commune a emprunté pour sa piscine. Une lettre arrive : « hausse de $35$ points de base ». Le maire te demande si c'est grave.
--- etape but="Traduire la hausse" ---
$35 \times 0{,}0001 = 0{,}0035$.
--- etape but="Sur une année" ---
$4\,000\,000 \times 0{,}0035 = 14\,000$ €.
--- etape but="Sur le semestre" ---
$14\,000 \times \frac{180}{360} = 7\,000$ €.
:::

## Deux thermomètres officiels {#S4}

:::predire ref=K18 kp=FIN-108.C2:references titre="Une ligne du contrat"
Prêt de la télécabine, page $12$. Tu cherches un taux. Tu tombes sur une addition.
--- apres ---
Un taux **variable** est une somme : une **référence** publiée ailleurs, qui bouge, et une **marge** négociée une fois, qui reste.
:::

:::carte ref=K19 kp=FIN-108.C2:references lire=def-references figure=deux-thermometres titre="€STR et Euribor"
Deux prix de l'argent en euros, publiés chaque jour ouvré. L'**€STR** (*euro short-term rate*) : pour une nuit. L'**Euribor** : pour une semaine, et jusqu'à douze mois. Tous deux s'écrivent **par an**. Un prêt variable paie référence $+$ marge.
:::

:::classer ref=K20 kp=FIN-108.C2:references titre="À chaque contrat son thermomètre"
Quatre contrats sur ton bureau, trois thermomètres dans le tiroir. Celui qui se trompe de thermomètre paie le prix d'un autre argent que le sien.
--- apres ---
La durée totale du prêt ne compte pas ici. Un prêt de vingt ans dont le taux est refait chaque trimestre suit un taux de trois mois.
:::

:::piege ref=K21 kp=FIN-108.C2:references confiance=oui titre="La hausse du 2 avril"
Huit heures, la radio annonce la hausse. Le directeur repose sa tasse et sort sa calculatrice.
--- apres ---
Un prêt à Euribor ne change pas de taux chaque matin. Il en change aux **dates de fixation**, écrites dans le contrat. Souvent, le taux est fixé au début de la période et les intérêts sont payés à la fin.
:::

:::travail duree=15 titre="Lis les deux thermomètres"
Ouvre les deux pages officielles : l'€STR chez la Banque centrale européenne, l'Euribor chez l'institut qui le publie. Leurs liens sont au bas de la leçon à lire, sous l'icône du livre. Note les valeurs du jour, puis calcule ce que rapporterait une nuit de $300\,000$ € à l'€STR.
--- grille ---
- J'ai noté la valeur de l'€STR **et** la date à laquelle elle se rapporte.
- J'ai noté un Euribor en disant sa durée : une semaine, un, trois, six ou douze mois.
- J'ai copié les deux liens.
- Mon calcul divise par $360$, et le résultat tient en quelques dizaines d'euros au plus.
--- apres ---
Quand on te demandera où sont les taux, réponds par un nombre, une durée et une date. « Ils ont pas mal monté » n'est pas une réponse.
:::

:::recap refs=K14,K19 kp=FIN-108.C2:references titre="Un point, une référence : sans regarder"
:::

## Le taux qui bouge {#S5}

:::predire ref=K22 kp=FIN-108.C2:variable confiance=oui titre="Signez, c'est moins cher"
Le prêt de la télécabine est à renégocier. Deux offres, et un directeur qui n'aime pas les longues réunions.
--- apres ---
Comparer le premier jour revient à choisir un appartement en ne visitant que l'entrée. Il faut savoir où cela commence à coûter plus.
:::

:::manipuler ref=K23 kp=FIN-108.C2:variable modele=fonction famille=affine m=100 p=120 niveau=390 x=1.5 x_min=0 x_max=5 x_pas=0.1 nom_x="Euribor" nom_y="intérêts d'un an" unite_x=% unite_y=k€ sans=racines,formule masquer=antecedent titre="Le point où l'on regrette"
La hauteur montre les intérêts d'un an avec le variable. Le fixe, lui, coûte $390$ k€ quoi qu'il arrive. Fais monter l'Euribor jusqu'à l'égalité.
--- apres ---
À gauche de ce point, le variable coûte moins. À droite, il coûte plus. La question change : non plus « où ira l'Euribor ? », mais « à droite, est-ce que je tiens ? ».
:::

:::carte ref=K24 kp=FIN-108.C2:variable lire=def-variable titre="Fixe ou variable"
**Fixe** : le coût est connu jusqu'au bout. **Variable** : il suit la référence, à la hausse comme à la baisse. Ils se valent quand Euribor $+$ marge $=$ taux fixe. Au-dessus, chaque point de plus coûte $1$ % de la dette par an.
:::

:::classer ref=K25 kp=FIN-108.C2:variable titre="Les taux montent. Qui sourit ?"
Même nouvelle à la radio, quatre auditeurs. Qui soupire, qui sourit, qui finit son café sans lever la tête ?
--- apres ---
On peut aussi échanger son taux variable contre un taux fixe, sans toucher à son prêt. Le produit s'appelle un **swap de taux** : il t'attend plus loin dans ce module.
:::

:::fichier nom=ligne-de-credit.csv ref=K26 kp=FIN-108.C2:variable corrige=ligne-de-credit-corrige.xlsx titre="Quatre-vingt-dix soirs"
À faire sur ordinateur, en 20 à 30 minutes. La somme due change sans arrêt : une formule unique ne suffit plus, il faut une ligne par soir.

1. Ajoute une colonne « dû le soir ».
2. Ajoute une colonne « intérêts du jour ».
3. Additionne, puis recommence avec un point de plus.
--- apres ---
Dans le corrigé, la base et la hausse ont chacune leur case. Change la hausse en $0{,}5$ : tout se recalcule. Tu tiens l'outil qui répond « combien coûte un point ? » pour n'importe quel crédit.
:::

## Placer ou rembourser {#S6}

:::predire ref=K27 kp=FIN-108.C2:choisir titre="Deux lignes sur le même relevé"
Le loueur de skis garde ses économies d'un côté, son crédit de l'autre. Il trouve cela prudent.
--- apres ---
Garder de quoi payer une urgence peut se défendre. C'est alors une assurance, et il doit en connaître le prix : onze euros par jour.
:::

:::carte ref=K28 kp=FIN-108.C2:choisir lire=def-choisir titre="Rembourser, c'est placer"
Un euro remboursé à $6$ % t'économise $6$ % par an : c'est un loyer que tu ne paies plus. Mais il quitte son placement. Compte donc l'**écart** des deux taux, sur la somme que tu peux vraiment rembourser.
:::

:::exemple ref=K29 kp=FIN-108.C2:choisir pourquoi_apres=3 titre="La buvette d'altitude"
Exemple fictif : $120\,000$ € inutiles pendant $60$ jours, $60\,000$ € dus à $6$ %, placement à $2$ %, base $360$.
--- etape but="Rembourser d'abord" ---
$60\,000 \times 0{,}06 \times \frac{60}{360} = 600$ € économisés.
--- etape but="Placer le reste" ---
$60\,000 \times 0{,}02 \times \frac{60}{360} = 200$ € reçus.
--- etape but="Comparer avec « tout placer »" ---
$600 + 200 = 800$ €, contre $120\,000 \times 0{,}02 \times \frac{60}{360} = 400$ €.
:::

:::piege ref=K30 kp=FIN-108.C2:choisir confiance=oui titre="Une pénalité d'un pour cent"
Le trésorier du club a retenu la leçon : une dette chère se rembourse. Il a déjà rempli l'ordre de virement.
--- apres ---
Avec $240$ jours devant lui au lieu de $60$, le club aurait intérêt à rembourser. Une pénalité tombe d'un coup ; des intérêts s'accumulent. La durée décide.
:::

:::carte ref=K31 kp=FIN-108.C2:choisir titre="Six contrats, six phrases"
Le calcul dit « rembourse ». Reste à lire le contrat : une seule ligne peut tout renverser, et elle n'est pas écrite en rouge.
--- apres ---
Trois questions avant de rembourser : est-ce permis tout de suite, combien cela coûte, et pourrai-je reprendre l'argent ?
:::

:::recap refs=K28,K24 kp=FIN-108.C2:choisir titre="Fixe, variable, rembourser : sans regarder"
:::

## Comme en entretien {#S7}

:::carte ref=K32 kp=FIN-108.C2:choisir titre="Deux lignes, vingt jours"
« Voici le relevé d'un client. Qu'est-ce qui vous gêne ? » Tu as une minute, une feuille, et quelqu'un qui te regarde écrire.
:::

:::carte ref=K33 kp=FIN-108.C2:interets titre="Le taux a disparu"
Cette fois, on te donne les euros et l'on cache le taux. Remonte le calcul dans l'autre sens.
:::

:::carte ref=K34 kp=FIN-108.C2:variable titre="Dix millions d'un côté, quatre de l'autre"
« Les taux prennent un demi-point. C'est grave pour lui ? » On attend un nombre, et un signe.
:::

:::carte ref=K35 kp=FIN-108.C2:variable titre="Jusqu'où peut-il monter ?"
Un budget est voté, un taux bouge. Trouve l'endroit où les deux se touchent.
:::

:::carte ref=K36 kp=FIN-108.C2:variable titre="Le directeur a encore son stylo"
Tu as déjà entendu cette phrase aujourd'hui. À toi de parler, et il n'écoutera qu'une réponse.
:::
