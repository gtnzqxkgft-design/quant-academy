## Quarante minutes, deux vies {#S1}

:::mission ref=K01 kp=PRO-203.C1:centile retour=S5 titre="Même moyenne, moins cher : tu signes ?"
Une tour de bureaux cherche son dépanneur d'ascenseurs. La gestionnaire a deux devis sur la table et une phrase toute prête : « C'est quarante minutes chacun, prenons le moins cher. » Réponds au jugé et indique ta confiance. Tu reviendras à cette table à la fin.
--- apres ---
$10\,000$ € à verser pour $2\,000$ € d'économie. La moyenne ne mentait pas : elle répondait à une autre question. Garde celle du module : **et si je me trompais, de combien ?** Pour le monte-charge, les mêmes relevés donnaient l'autre signature.
:::

:::predire ref=K02 kp=PRO-203.C1:moyenne-total confiance=oui titre="Qui paie l'escalier ?"
Pendant chaque panne, quelqu'un doit guider les visiteurs dans l'escalier. C'est la première dépense à prévoir, et tu n'as que les moyennes.
--- apres ---
$200 \times 40 = 8\,000$ minutes d'escalier, chez l'un comme chez l'autre. Les attentes courtes de Tilleul compensent exactement ses longues. Pour cette dépense, la moyenne suffit.
:::

:::carte ref=K03 kp=PRO-203.C1:moyenne-total lire=def-moyenne titre="Un total, partagé en parts égales"
La **moyenne**, notée $\bar x$, partage le total en parts égales. À l'envers :
$$\text{total} = \text{nombre de cas} \times \text{moyenne}.$$
Elle oublie **qui** a attendu. Elle n'oublie jamais **combien** on a attendu en tout.
:::

:::carte ref=K04 kp=PRO-203.C1:moyenne-total titre="À toi : la tache de café"
Une tache cache un relevé du carnet. La moyenne, en bas de page, est restée lisible.
:::

:::piege ref=K05 kp=PRO-203.C1:moyenne-total confiance=oui titre="Combien sous la moyenne ?"
Fabrique dans ta tête la série la plus déséquilibrée possible.
--- apres ---
La moyenne ne coupe pas les cas en deux moitiés. Chez Tilleul, $18$ attentes sur $20$ sont plus courtes que la moyenne. Pour dire ce que vit quelqu'un d'ordinaire, il faut un autre nombre.
:::

:::recap refs=K03,K04 kp=PRO-203.C1:moyenne-total titre="Sans regarder"
:::

## Qui est au milieu ? {#S2}

:::predire ref=K06 kp=PRO-203.C1:mediane figure=deux-rangees confiance=oui titre="« Et d'habitude, j'attends combien ? »"
Chaque point est une attente. En pointillés, la moyenne, la même pour les deux. Regarde où sont les points de Tilleul.
--- apres ---
Dix attentes durent $21$ minutes ou moins, dix durent $22$ minutes ou plus. Et personne, dans ces relevés, n'a attendu quarante minutes chez Tilleul.
:::

:::carte ref=K07 kp=PRO-203.C1:mediane lire=def-mediane titre="Range, puis regarde au centre"
La **médiane** est la valeur du milieu d'une liste **rangée** : autant de cas avant qu'après. Dans la liste ci-dessous, celle qui finira au centre est la médiane.
:::

:::exemple ref=K08 kp=PRO-203.C1:mediane pourquoi_apres=2 titre="Vingt valeurs, et pas de milieu"
Les attentes de Tilleul, rangées : $14$, $15$, $16$, $17$, $18$, $18$, $19$, $20$, $20$, $21$, puis $22$, $22$, $23$, $24$, $25$, $26$, $28$, $30$, $182$, $240$.
--- etape but="Compter" ---
Vingt valeurs : dix dans la moitié basse, dix dans la moitié haute.
--- etape but="Trouver la coupure" ---
Elle passe entre la dixième, $21$, et la onzième, $22$.
--- etape but="Prendre le milieu des deux" ---
$\dfrac{21 + 22}{2} = 21{,}5$ minutes.
:::

:::carte ref=K09 kp=PRO-203.C1:mediane titre="À toi : six attentes en vrac"
Le carnet n'est jamais rangé. Toi, si.
:::

:::manipuler modele=fonction famille=affine ref=K10 kp=PRO-203.C1:mediane titre="La dernière attente s'allonge" m=0.05 p=28 x=40 x_min=40 x_max=480 x_pas=20 niveau=45 compare=affine compare_m=0 compare_p=21.5 nom_a=moyenne nom_b=médiane nom_x="dernière attente" nom_y="minutes" unite_x=min unite_y=min sans=racines,formule masquer=antecedent
Une seule attente de Tilleul change, les dix-neuf autres restent là. Allonge-la jusqu'à ce que la moyenne atteigne $45$ minutes. Surveille l'autre ligne.
--- apres ---
De $40$ à $340$ minutes : trois cents minutes de plus, partagées en vingt, donc $15$ de plus en moyenne. La médiane n'a pas bougé : elle regarde les rangs, pas les durées.
:::

:::estompe ref=K11 kp=PRO-203.C1:mediane montrer=1 parties=b,c,d titre="Un zéro de trop"
On vérifie le carnet de Tilleul : $240$ était un $24$ mal tapé. Refais les deux résumés, sans tout recalculer.
--- etape but="Retrouver le total" ---
$20 \times 40 = 800$ minutes.
--- etape but="Corriger le total" ---
$800 - 240 + 24 = 584$ minutes.
--- etape but="Partager de nouveau" ---
$\dfrac{584}{20} = 29{,}2$ minutes.
--- etape but="Et la médiane ?" ---
$24$ reste dans la moitié haute : la coupure ne bouge pas, $21{,}5$.
:::

:::piege ref=K12 kp=PRO-203.C1:mediane confiance=oui titre="La médiane partout ?"
La gestionnaire est conquise : « Une faute de frappe ne la trompe pas ! » Elle refait son budget avec la médiane.
--- apres ---
La médiane raconte une attente ordinaire. La moyenne paie la facture : les attentes de trois heures sont rares, mais l'agent les fait aussi.
:::

:::recap refs=K09,P2 kp=PRO-203.C1:mediane titre="Sans regarder"
:::

## De combien ça bouge {#S3}

:::predire ref=K13 kp=PRO-203.C1:ecart-type confiance=oui titre="Additionne les écarts"
Deux séries, même moyenne, même médiane : $40$. L'une est réglée comme une horloge, l'autre non. Tu cherches **un** nombre qui le dise.
--- apres ---
Ce qui dépasse compense exactement ce qui manque : la moyenne est faite pour cela. L'idée était bonne, les signes la ruinent. Il faut s'en débarrasser.
:::

:::carte ref=K14 kp=PRO-203.C1:ecart-type lire=def-ecart-type figure=carres titre="Des carrés, puis une racine"
L'**écart-type** $s$ dit de combien les valeurs s'éloignent d'habitude de la moyenne. Mets chaque écart au **carré** : plus de signe. Divise la somme par $n - 1$. Prends la **racine** : tu retrouves des minutes.
$$s = \sqrt{\dfrac{\text{somme des carrés}}{n - 1}}$$
--- apres ---
Pourquoi $n - 1$ et pas $n$ ? La moyenne vient de ces mêmes valeurs, elle s'est placée au plus près d'elles : les écarts sont un peu trop petits. Diviser par un nombre plus petit corrige cela.
:::

:::exemple ref=K15 kp=PRO-203.C1:ecart-type pourquoi_apres=2 titre="Cinq attentes, à la main"
Un nouveau dépanneur, cinq attentes en minutes : $48$, $35$, $37$, $41$, $39$.
--- etape but="La moyenne" ---
$\dfrac{200}{5} = 40$ minutes.
--- etape but="Les écarts, puis leurs carrés" ---
$8$, $-5$, $-3$, $1$, $-1$ donnent $64$, $25$, $9$, $1$, $1$.
--- etape but="La somme, divisée par n − 1" ---
$\dfrac{100}{4} = 25$.
--- etape but="La racine" ---
$\sqrt{25} = 5$ minutes.
:::

:::estompe ref=K16 kp=PRO-203.C1:ecart-type montrer=1 parties=b,c titre="La même route, à trous"
Cinq attentes, en minutes : $37$, $28$, $27$, $29$, $29$. Le premier pas est fait.
--- etape but="Moyenne et écarts" ---
Moyenne $30$. Écarts : $7$, $-2$, $-3$, $-1$, $-1$.
--- etape but="Somme des carrés" ---
$49 + 4 + 9 + 1 + 1 = 64$.
--- etape but="Diviser, puis la racine" ---
$\dfrac{64}{4} = 16$ et $\sqrt{16} = 4$ minutes.
:::

:::carte ref=K17 kp=PRO-203.C1:ecart-type titre="À toi : tout le chemin"
Moyenne, écarts, carrés, division, racine. Contrôle en route : la somme des écarts doit valoir zéro.
:::

:::fichier nom=attentes-ascenseurs.csv ref=K18 kp=PRO-203.C1:ecart-type titre="Deux cent quarante attentes"
Données simulées, une ligne par panne. Trie par société. Pour chacune, calcule `MOYENNE`, `MEDIANE` et `ECARTYPE.STANDARD`. Selon la version du tableur, le nom peut changer un peu.
--- apres ---
Moyennes : $40$ et $40$. Écarts-types : $6{,}50$ pour Orme, $54{,}69$ pour Tilleul. Compte aussi les attentes de plus d'une heure : $12$ sur $120$ chez Tilleul, encore une sur dix.
:::

:::piege ref=K19 kp=PRO-203.C1:ecart-type confiance=oui titre="Cinquante-neuf minutes de quoi ?"
Tilleul a un écart-type de $59{,}4$ minutes, Orme de $5{,}2$. « Chez Tilleul, c'est n'importe quoi, chaque fois », dit la gestionnaire. Va voir dans la liste.
--- apres ---
Sans ces deux attentes, Tilleul aurait $21$ minutes de moyenne et $4{,}4$ d'écart-type : plus régulier qu'Orme. Un grand écart-type peut venir de tout le monde, ou de deux cas.
:::

:::pont ref=K20 kp=PRO-203.C1:ecart-type domaine=finance titre="Même moyenne, moins d'argent"
Deux placements fictifs, sans frais ni impôt. Chacun rapporte $10$ % par an **en moyenne** sur deux ans. Tu mets $100$ € dans chacun.
--- apres ---
A finit à $121$ €, B à $105$. Une moyenne garde un total quand les nombres **s'additionnent** ; les rendements successifs se **multiplient**. En finance, l'écart-type des rendements a un nom : la **volatilité**.
:::

:::recap refs=K17,K04,P3 titre="Sans regarder"
:::

## Ce que l'on peut promettre {#S4}

:::predire ref=K21 kp=PRO-203.C1:centile confiance=oui titre="Remplis le blanc du bail"
La gestionnaire veut une phrase solide : « Dans dix-neuf cas sur vingt, le dépanneur sera là en … minutes au plus. » Quel nombre écrire, avec Orme ?
--- apres ---
Dix-neuf sur vingt, c'est $95$ %. Tu viens de lire un **centile**, sans aucune formule : ranger, puis compter les rangs.
:::

:::carte ref=K22 kp=PRO-203.C1:centile lire=def-centile figure=centile titre="Un rang, pas une durée"
Le **centile 95** (*95th percentile*) est la plus petite valeur que $95$ % des cas au moins ne dépassent pas. Range les $n$ valeurs, calcule le rang $0{,}95 \times n$, arrondi à l'entier **supérieur**, puis lis la valeur à ce rang.
:::

:::manipuler modele=loi famille=finie ref=K23 kp=PRO-203.C1:centile titre="Monte la promesse" valeurs=10,20,30,40,50,60,70,80,90 probas=0.10,0.35,0.25,0.15,0.07,0.04,0.02,0.01,0.01 seuil=10 seuil_min=10 seuil_max=90 seuil_pas=10 cote=gauche nom_x="attente" unite_x=min sans=esperance,ecart_type
Un troisième dépanneur publie ses attentes. Allonge le délai promis jusqu'à ce qu'il soit tenu au moins $95$ fois sur $100$.
--- apres ---
À $50$ minutes, la promesse tient $92$ fois sur $100$. À $60$, $96$ fois. Pour ne jamais la manquer, il faudrait écrire $90$. Chaque point de certitude se paie en minutes.
:::

:::estompe ref=K24 kp=PRO-203.C1:centile montrer=1 parties=b,c titre="Tilleul, un rang plus loin"
Les vingt attentes de Tilleul, rangées : $14$, $15$, $16$, $17$, $18$, $18$, $19$, $20$, $20$, $21$, $22$, $22$, $23$, $24$, $25$, $26$, $28$, $30$, $182$, $240$.
--- etape but="Le rang du centile 90" ---
$0{,}90 \times 20 = 18$ : la dix-huitième.
--- etape but="Lire à ce rang" ---
La dix-huitième attente dure $30$ minutes.
--- etape but="Le centile 95" ---
$0{,}95 \times 20 = 19$ : la dix-neuvième dure $182$ minutes.
--- apres ---
Au tableur, `CENTILE.INCLURE` donne $184{,}9$ : il se glisse entre deux valeurs voisines. L'idée reste la même.
:::

:::piege ref=K25 kp=PRO-203.C1:centile confiance=oui titre="Le commercial choisit son centile"
Le commercial de Tilleul pose une feuille sur la table : « Centile 90 : trente minutes chez nous, quarante-six chez Orme. »
--- apres ---
Au centile 90, Tilleul gagne ; au centile 95, il perd, $182$ contre $48$. Aucun des deux ne ment. Choisis ton centile d'après ce que tu ne peux pas accepter, et choisis-le **avant** de voir les résultats.
:::

:::classer ref=K26 kp=PRO-203.C1:centile titre="Quatre questions, quatre nombres"
Quatre personnes entrent dans le bureau, l'une après l'autre. Une seule réponse chacune.
--- apres ---
On ne demande pas « quel est le bon nombre ? », mais « pour décider quoi ? ».
:::

:::predire ref=K27 kp=PRO-203.C1:forme confiance=oui titre="Deux équipes, laquelle bouge le plus ?"
Estime d'abord. Vérifie ensuite : les carrés se font de tête.
--- apres ---
Même moyenne, même écart-type : $10{,}5$ minutes environ. Pourtant, ce n'est pas le même travail. Il manque quelque chose que ces deux nombres ne disent pas.
:::

:::carte ref=K28 kp=PRO-203.C1:forme lire=def-forme figure=trois-formes titre="Regarde avant de résumer"
Trois séries de dix durées, même moyenne ($40$), même écart-type ($10{,}5$). La **forme** les sépare : un tas **symétrique**, **deux bosses**, ou une file **étirée vers le haut**. Relie chaque dessin à sa phrase.
:::

:::recap refs=K22,K09,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K29 kp=PRO-203.C1:forme titre="Dix, quinze, et rien sous zéro"
On te donne deux nombres, pas la liste. Tu as trente secondes.
:::

:::pont ref=K30 kp=PRO-203.C1:mediane domaine=finance titre="« Cinquante mille euros en moyenne »"
L'annonce d'une petite agence met ce salaire en gros caractères. Tu as le droit de poser une question.
:::

:::carte ref=K31 kp=PRO-203.C1:centile titre="Cinq minutes pour tous, ou un plafond ?"
Deux améliorations au même prix, un seul budget. Chiffre les deux avant de parler.
:::

:::carte ref=K32 kp=PRO-203.C1:mediane confiance=oui titre="Où garer la camionnette ?"
Une question classique : elle semble demander une moyenne. Dessine l'avenue, puis déplace la camionnette d'un kilomètre.
--- apres ---
Déplacer d'un pas et compter qui gagne, qui perd : le réflexe sert partout où l'on cherche le plus petit total.
:::

:::carte ref=K33 kp=PRO-203.C1:forme titre="« Douze contre quatorze, on prend X »"
Ton responsable a déjà le stylo en main. Une phrase, pas un cours.
:::

:::carte ref=K34 kp=PRO-203.C1:moyenne-total titre="Le monte-charge du sous-sol"
Mêmes sociétés, mêmes relevés, autre porte. Ici, personne n'attend dans une cabine et le bail ne promet rien.
--- apres ---
Les données n'ont pas changé, la question oui. Ta signature aussi. Retourne maintenant à la table de la gestionnaire.
:::
