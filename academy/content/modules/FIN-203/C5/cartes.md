## Cent prêts, cinq absents {#S1}

:::mission ref=K01 kp=FIN-203.C5:spread-implicite retour=S6 titre="« Sept pour cent. On y va ? »"
Premier jour dans un petit fonds, qui prête à des lieux de loisirs. La gérante pose un dossier devant toi. Le taux est écrit en gros. Le nombre qu'elle te demande n'est écrit nulle part. Réponds au jugé.
--- apres ---
À la fin, tu sauras sortir ce nombre d'un taux, sur un coin de feuille.
:::

:::predire ref=K02 kp=FIN-203.C5:perte-attendue titre="Le tiroir de l'an dernier"
Un prêt, on ne sait pas s'il sera remboursé. Cent prêts, ça se compte. La gérante ouvre le tiroir de l'an dernier.
--- apres ---
Huit pour cent promis, à peine plus de quatre reçus. Et seuls cinq clients sur cent ont manqué. Par où sont partis les euros ?
:::

:::carte ref=K03/1 kp=FIN-203.C5:perte-attendue lire=def-recouvrement figure=cent-dossiers titre="Ce que laisse un défaut"
Ne pas payer ce que l'on doit, à la date prévue, c'est faire **défaut**. La part du montant promis que l'on récupère quand même est le **taux de recouvrement** (*recovery rate*), noté $R$. Dans ce chapitre, elle arrive à l'échéance.
--- apres ---
Voilà la fuite. Un défaut n'emporte pas un petit point de taux : il emporte des dizaines d'euros.
:::

:::exemple ref=K04 kp=FIN-203.C5:perte-attendue pourquoi_apres=2 titre="Deux façons de compter le même tiroir"
Exemple fictif. $100$ prêts de $100$ €, à $9$ % sur un an. Quatre défauts, recouvrement $50$ %.
--- etape but="Compter ceux qui paient" ---
$96 \times 109 = 10\,464$ €.
--- etape but="Ajouter ce que rendent les autres" ---
$4 \times 0{,}5 \times 109 = 218$ €.
--- etape but="Comparer à l'argent prêté" ---
$10\,464 + 218 = 10\,682$ € pour $10\,000$ € : le tiroir a rapporté $6{,}82$ %.
:::

:::manipuler ref=K05 kp=FIN-203.C5:perte-attendue modele=fonction famille=affine m=-53 p=600 x=0 x_min=0 x_max=11 x_pas=1 niveau=300 nom_x="défauts" nom_y="gain en tout" unite_y=€ sans=racines,formule masquer=antecedent titre="Jusqu'où peux-tu tomber ?"
Chaque cran ajoute une patinoire qui ne paie pas. La ligne pointillée, c'est ton gain si tu avais tout prêté à l'État, sans une seule nuit blanche.
--- apres ---
Tu viens de lire un **seuil** : le nombre de défauts qu'un taux encaisse avant que l'État fasse mieux. C'est ce que la gérante cherche pour Escalune. Il reste à se passer du curseur.
:::

:::piege ref=K06 kp=FIN-203.C5:perte-attendue confiance=oui titre="Quatorze pour cent, sur papier glacé"
Un catalogue arrive au courrier. Le taux occupe la moitié de la page. Les défauts de l'an dernier sont en bas, en tout petit.
--- apres ---
$14$ % était le gain **promis**. Le gain **moyen** était de $2{,}6$ %. Un gros taux annonce d'abord qu'il y aura des absents.
:::

:::recap refs=K07/1,P1 kp=FIN-203.C5:perte-attendue titre="Sans regarder"
Deux tiroirs à refermer. Ensuite, une question plus tordue : une promesse qui peut casser, tu l'achèterais combien ?
:::

## Combien vaut une promesse qui peut casser ? {#S2}

:::predire ref=K08 kp=FIN-203.C5:prix-risque titre="La patinoire vend sa promesse"
Givrelle ne demande pas un prêt. Elle vend un titre, que l'on achète et revend chaque jour. Aucun taux n'est écrit dessus : il y a une promesse, et un prix à trouver.
--- apres ---
Aucune patinoire n'a encore manqué un paiement, et le prix perd déjà deux euros. Il fait payer d'avance les absents de demain.
:::

:::carte ref=K09/1 kp=FIN-203.C5:prix-risque lire=def-prix-risque titre="Un euro, moins ce qui casse"
La part des emprunteurs semblables qui font défaut dans l'année est la **probabilité de défaut**, notée $p$. Trois sur cent : $p = 0{,}03$. Pour $1$ € promis, on reçoit en moyenne
$$(1-p) + pR$$
L'euro de ceux qui paient, plus la part que laissent les autres.
:::

:::exemple ref=K10 kp=FIN-203.C5:prix-risque pourquoi_apres=1 titre="Le karting à 250 €"
Exemple fictif. Rondelac promet $250$ € dans un an. $p = 4$ %, $R = 50$ %. L'État emprunte à $2{,}5$ %.
--- etape but="Corriger la promesse" ---
$250 \times (0{,}96 + 0{,}04 \times 0{,}5) = 245$ €.
--- etape but="Ramener à aujourd'hui" ---
$\dfrac{245}{1{,}025} \approx 239{,}02$ €.
:::

:::carte ref=K11/1 kp=FIN-203.C5:prix-risque lire=def-spread titre="« Tant de plus que l'État »"
Au téléphone, un vendeur annonce rarement un prix. Il compare deux rendements : celui du titre **si tout est payé**, et celui de l'État à la même échéance. L'écart est le **spread de crédit**, noté $s$. On le compte en **points de base** (pb) : cent font un point.
:::

:::estompe ref=K12 kp=FIN-203.C5:prix-risque montrer=1 parties=b,c,d titre="Un bowling, de la piste au spread"
Quatre étapes, et tu parles comme le vendeur. La première est faite.
--- etape but="Corriger la promesse" ---
$94 + 6 \times 0{,}5 = 97$ €.
--- etape but="Ramener à aujourd'hui, au taux de l'État" ---
$\dfrac{97}{1{,}03} \approx 94{,}17$ €.
--- etape but="Lire le rendement promis" ---
$\dfrac{100}{94{,}17} - 1 \approx 6{,}19$ %.
--- etape but="Retirer le taux de l'État" ---
$6{,}19 - 3{,}00 = 3{,}19$ points, soit $319$ pb.
--- apres ---
Six défauts, à moitié perdus : trois points de spread, et des miettes. Garde ce $3$ en tête, il va resservir.
:::

:::piege ref=K13 kp=FIN-203.C5:prix-risque confiance=oui titre="Plus risqué, donc un taux plus fort ?"
Ton collègue a tout bon, sauf sa dernière ligne. Il est sûr de lui, et son argument sonne bien.
--- apres ---
Un risque, une seule place : dans le flux **ou** dans le taux. Deux chemins, le même prix. Quand deux calculs donnent le même nombre, on peut écrire une égalité. Et une égalité, ça se retourne.
:::

:::recap refs=K14/1,P2,K07/2 kp=FIN-203.C5:prix-risque titre="Sans regarder"
Tu pars des défauts et tu trouves un prix. Après ça, on fait le chemin à l'envers : le prix est affiché, les défauts sont cachés.
:::

## Les défauts cachés dans un taux {#S3}

:::predire ref=K15 kp=FIN-203.C5:spread-implicite confiance=oui titre="Six pour cent, deux fois"
Sur l'écran, deux emprunteurs, un seul et même taux. Rien ne dit ce qui se passe après un défaut. La gérante, elle, le sait.
--- apres ---
Un spread ne compte pas des défauts. Il compte des euros perdus. Pour passer de l'un à l'autre, il faut savoir ce que coûte **un** défaut.
:::

:::manipuler ref=K16 kp=FIN-203.C5:spread-implicite modele=fonction famille=affine m=0.6 p=0 x=0 x_min=0 x_max=10 x_pas=0.1 niveau=2.1 nom_x="défauts sur 100" nom_y="rabais sur le prix" unite_y=€ sans=racines,formule masquer=antecedent titre="Fais avouer le prix"
Faite par l'État, la même promesse coûterait $100$ €. Celle-ci en coûte $97{,}90$ : un rabais de $2{,}10$ €, sans explication. Ajoute des défauts jusqu'à l'expliquer.
--- apres ---
Personne n'avait écrit ce nombre. Il était dans le prix. Il manque une formule, pour le trouver sans curseur.
:::

:::estompe ref=K17 kp=FIN-203.C5:spread-implicite montrer=1 parties=b,c titre="Deux prix, une égalité"
Les deux chemins de tout à l'heure mènent au même prix. Écris-les pour $1$ € promis, puis laisse l'algèbre travailler.
--- etape but="Corriger le flux, garder le taux de l'État" ---
Le flux moyen, $(1-p)+pR$, s'écrit aussi $1 - p(1-R)$. Le prix :
$$\frac{1 - p(1-R)}{1+r}$$
--- etape but="Garder l'euro promis, corriger le taux" ---
Le rendement promis vaut $r+s$. Le prix :
$$\frac{1}{1+r+s}$$
--- etape but="Égaler, puis isoler la perte" ---
$$1 - p(1-R) = \frac{1+r}{1+r+s}$$
On retire chaque membre de $1$ :
$$p(1-R) = \frac{s}{1+r+s}$$
--- apres ---
À gauche, ce que l'on perd en moyenne. À droite, ce que l'on te paie pour cela. Toute la suite tient dans cette ligne.
:::

:::carte ref=K18/1 kp=FIN-203.C5:spread-implicite lire=def-implicite titre="De tête, au téléphone"
Pour de petits taux, $1+r+s$ est presque $1$. Il reste $s \approx p(1-R)$, donc
$$p \approx \frac{s}{1-R}$$
C'est la **probabilité de défaut implicite** : celle que suppose un prix, s'il couvre juste la perte moyenne.
:::

:::exemple ref=K19 kp=FIN-203.C5:spread-implicite pourquoi_apres=3 titre="L'école de voile, au centième"
Exemple fictif. $5{,}5$ % promis, $2$ % pour l'État, $R = 30$ %.
--- etape but="Lire le spread" ---
$5{,}5 - 2 = 3{,}5$ points : $s = 0{,}035$.
--- etape but="Compter ce qu'emporte un défaut" ---
Pour $1$ € prêté, $1{,}055 \times 0{,}7 = 0{,}7385$ €.
--- etape but="Diviser" ---
$p = \dfrac{0{,}035}{0{,}7385} \approx 4{,}74$ %.
:::

:::piege ref=K21 kp=FIN-203.C5:spread-implicite confiance=oui titre="Au bord du gouffre"
De tête, tout va vite. Trop vite, parfois. Voici un emprunteur chez qui rien n'est petit.
--- apres ---
Le raccourci est fait pour de petits taux. Quand les défauts s'empilent, reviens aux euros.
:::

:::recap refs=K20/1,P3,K09/2 kp=FIN-203.C5:spread-implicite titre="Sans regarder"
Tu sais faire parler un taux. Reste à savoir s'il dit la vérité.
:::

## Le prix et les archives se disputent {#S4}

:::pont ref=K22/1 kp=FIN-203.C5:prime domaine=finance titre="Le vendeur ne le dira pas"
À la caisse, on te propose d'assurer ton téléphone neuf. Combien de clients cassent le leur ? Le vendeur ne répond pas. Son prix, lui, parle.
--- apres ---
Et si les archives de l'assureur comptaient deux fois moins de casses ? Le prix n'aurait pas menti. Il paierait aussi des bureaux, un bénéfice, et quelqu'un qui accepte les mauvaises années à ta place.
:::

:::predire ref=K23 kp=FIN-203.C5:prime titre="Qui a raison ?"
Retour à l'école de voile. Tu as lu $4{,}7$ défauts sur cent dans son taux. La gérante sort un classeur poussiéreux, et fronce les sourcils.
--- apres ---
Ce supplément a un nom. Et il se calcule.
:::

:::carte ref=K24/1 kp=FIN-203.C5:prime lire=def-prime titre="Les deux étages d'un spread"
En bas, la **perte moyenne** : $p(1-R)$, avec le $p$ que l'on attend vraiment. Au-dessus, la **prime de risque** : ce que demande un prêteur pour accepter de ne pas savoir. La probabilité implicite mélange les deux étages. Ce n'est donc pas une prévision.
:::

:::classer ref=K25 kp=FIN-203.C5:prime titre="Chacun défend son supplément"
La salle de sport trouve ton taux trop cher. Autour de la table, on cherche des arguments. Tous ne se valent pas.
--- apres ---
La prime paie ce que la moyenne ne montre pas. Ce qui est déjà dans la moyenne ne se paie pas deux fois.
:::

:::recap refs=P4,K24/2,K14/2 kp=FIN-203.C5:prime titre="Sans regarder"
Ensuite, changement de langue. Beaucoup d'investisseurs ne calculent pas $p$ : ils lisent trois lettres.
:::

## Trois lettres et une file d'attente {#S5}

:::predire ref=K26 kp=FIN-203.C5:notation titre="Des notes, comme à l'école"
Des agences lisent les comptes des emprunteurs et leur donnent une note, en lettres. Devine leur échelle.
--- apres ---
Sur cette échelle, une marche compte plus que les autres. Ce n'est pas la dernière.
:::

:::carte ref=K27 kp=FIN-203.C5:notation lire=def-notation figure=echelle-notes titre="Une frontière au milieu"
Une **note de crédit** est un avis sur la capacité à payer. Jusqu'à BBB− : **catégorie investissement** (*investment grade*). En dessous : **haut rendement** (*high yield*). Un $+$ ou un $-$ situe dans la famille ; chez Moody's, c'est 1, 2 ou 3, et 3 est le plus fragile.
:::

:::piege ref=K28 kp=FIN-203.C5:notation confiance=oui titre="Un tout petit cran"
Sautrelle a déjà perdu un cran deux fois, sans grand bruit. Ce matin, un troisième. Et le téléphone n'arrête pas.
--- apres ---
Une note ne fixe pas le prix. Mais elle décide parfois qui a le droit d'acheter.
:::

:::predire ref=K29 kp=FIN-203.C5:seniorite titre="La même chaîne, deux taux"
Tu ouvres le dossier Sautrelle. Il y a deux titres dedans. Et quelque chose cloche.
--- apres ---
Un seul défaut, mais une file d'attente. Viens voir la file.
:::

:::estompe ref=K30 kp=FIN-203.C5:seniorite figure=file-attente montrer=1 parties=b,c titre="La caisse est trop petite"
L'ordre de passage s'appelle le **rang**. On sert le premier de la file, puis on regarde ce qui reste.
--- etape but="Servir ceux qui ont un gage" ---
$50$ M€ sur $50$ : $100$ %. Il reste $30$ M€.
--- etape but="Passer aux prêteurs senior" ---
$30$ M€ pour $40$ M€ dus : $75$ %.
--- etape but="Finir par les subordonnés" ---
Il ne reste rien : $0$ %. Les actionnaires, derrière eux, non plus.
--- apres ---
L'ordre exact dépend du pays et du contrat. C'est la première page à lire, avant le taux.
:::

:::carte ref=K31/1 kp=FIN-203.C5:seniorite lire=def-rang titre="Le prix d'une place dans la file"
Une même société : un même $p$. Une place plus loin dans la file : un $R$ plus petit. Avec $s \approx p(1-R)$, tu peux chiffrer ce que vaut la place.
--- apres ---
Un titre subordonné n'est pas « moins bien ». C'est la même société, avec une plus mauvaise place, payée plus cher.
:::

:::travail duree=25 titre="Dix lignes pour la gérante"
Exemple fictif. Le titre subordonné de Sautrelle promet $7{,}5$ % sur un an ; l'État, $3$ %. Recouvrement attendu : $20$ %. Dans les archives, $2$ défauts sur $100$. La gérante lira dix lignes, pas onze. Elle décide ; toi, tu montres ce que le taux contient.
--- grille ---
- Le rendement promis, 7,5 %, est séparé du rendement moyen avec deux défauts sur cent, environ 5,8 %.
- Le seuil est donné : environ 5,2 défauts sur cent, présenté comme un seuil et pas comme une prévision.
- La perte moyenne (environ 160 points de base) est séparée de la prime (environ 290).
- Une phrase dit ce que « subordonné » change le jour d'un défaut.
- Le recouvrement est mis en doute : s'il tombait à zéro, le seuil descendrait vers 4,2.
- La note tient en dix lignes et se comprend sans connaître le mot « spread ».
:::

:::recap refs=P5,K20/2,K11/2 kp=FIN-203.C5:seniorite titre="Sans regarder"
Derniers tiroirs. Après, la gérante revient avec le dossier Escalune, et cette fois elle attend un nombre.
:::

## Comme en entretien {#S6}

:::carte ref=K32/1 kp=FIN-203.C5:notation titre="« Tout le monde a été payé, et vous perdez ? »"
Le recruteur sourit : il croit tenir une contradiction. Cherche ce qui a bougé pendant que rien ne se passait.
:::

:::piege ref=K33 kp=FIN-203.C5:notation confiance=oui titre="« Vous vous moquez de moi ? »"
Tout le monde sait que les prix montent quand les taux baissent. Ce client aussi. Et pourtant.
:::

:::carte ref=K34/1 kp=FIN-203.C5:perte-attendue titre="« Et par an, ça fait combien ? »"
La division te tend les bras. Elle est fausse. Regarde qui est encore debout la dernière année.
:::

:::carte ref=K35 kp=FIN-203.C5:seniorite titre="« Donnez-moi le prix de l'autre dette »"
Un seul spread est donné, et on t'en demande un second. Il y a un pont entre les deux : à toi de le nommer.
:::

:::carte ref=K36 kp=FIN-203.C5:prime titre="« Et vous, vous prêtez ? »"
La dernière question a l'air d'un calcul. La moitié du point est dans la phrase d'après.
--- apres ---
Un taux, un partage, et combien d'absents il supporte : tu sais lire ce que personne n'écrit sur le dossier. Il reste un voleur que ce calcul ignore. Il rembourse tout le monde à l'heure, avec des euros qui n'achètent plus la même chose.
:::
