## Une nuit de grêle {#S1}

:::mission ref=K01 kp=FIN-111.C2:taux-juste retour=S7 titre="Quarante crédits, un champ détruit"
Il y a encore des grêlons entre les rangs de houblon. Le directeur commercial, lui, appelle déjà le client suivant. Réponds au jugé, puis indique ta confiance.
--- apres ---
Un seul impayé efface le gain de quarante et un bons crédits, parce qu'un bon crédit ne laisse presque rien. C'est pour cela que le taux demandé à tous contient la part de ceux qui ne rendront pas.
:::

:::predire ref=K02 kp=FIN-111.C2:ressource confiance=oui titre="Un dossier que l'on signe debout"
Oublie la grêle un instant. Une coopérative qui paie à coup sûr, et des dépôts presque gratuits dans la caisse. Le directeur a déjà sorti son stylo.
--- apres ---
Signer un bon client peut donc coûter de l'argent. Le prix de ce que tu prêtes n'est pas ce que tu l'as payé hier : c'est ce que tu aurais pu en faire **aujourd'hui**.
:::

:::carte ref=K03 kp=FIN-111.C2:ressource lire=def-ressource figure=deux-colonnes titre="« Je signe » ou « je ne fais rien »"
La coopérative, en deux colonnes. Les déposants touchent la même chose des deux côtés : on barre. Le **coût de la ressource** (*cost of funds*) est ce que le même argent rapporterait **aujourd'hui** sans ce crédit, ou ce qu'il faudrait payer pour l'emprunter. En pratique, on part d'un taux publié, comme l'**Euribor**, taux de référence en euros.
:::

:::piege ref=K04 kp=FIN-111.C2:ressource confiance=oui titre="La promesse de l'an dernier"
Une autre banque, une autre année. Les taux ont baissé, et l'argent promis hier semble soudain trop cher pour être prêté.
--- apres ---
Le prix d'hier trompe dans les deux sens. Il fait signer un mauvais crédit, ou refuser un bon.
:::

## Qui a apporté les 100 000 € {#S2}

:::predire ref=K05 kp=FIN-111.C2:part-des-proprietaires confiance=oui titre="La page que personne ne lit"
Retour au houblon. Ouvre le dossier à la fin, là où il est écrit d'où vient l'argent. Deux groupes ont payé, et ils n'attendent pas la même chose.
--- apres ---
Ces $10$ k€ sont des **fonds propres** : l'argent des propriétaires, apporté ou laissé dans la Caisse. Elle a choisi de financer ainsi $10$ % de chaque crédit. Un dixième de l'argent, et déjà $1{,}2$ des $3$ k€ à payer.
:::

:::exemple ref=K06 kp=FIN-111.C2:part-des-proprietaires pourquoi_apres=2 titre="Où partent les 104"
Exemple fictif. Le houblon : $100$ k€ pour un an, $105$ à la récolte. « Cinq mille euros de gagnés », dit le directeur. Suis l'argent, si tout se passe bien.
--- etape but="Rendre la somme prêtée" ---
$90$ k€ venaient des déposants, $10$ des propriétaires : $100$ k€.
--- etape but="Payer ceux qui l'ont apportée" ---
$90 \times 2$ % $= 1{,}8$ et $10 \times 12$ % $= 1{,}2$ : $3$ k€.
--- etape but="Payer le travail" ---
La visite du champ, le dossier, le suivi : $1$ k€.
--- etape but="Additionner" ---
$100 + 3 + 1 = 104$ k€ : le coût du crédit, avant la moindre grêle. Ce qui reste une fois tout le monde payé, **propriétaires compris**, on l'appellera ici le **résultat**. Au chapitre précédent, les propriétaires attendaient encore leur part.
:::

:::carte ref=K07 kp=FIN-111.C2:part-des-proprietaires lire=def-cout-moyen titre="À toi : une autre banque"
Chaque taux compte pour la part qu'il finance : c'est une **moyenne pondérée**. Avant de calculer, dis de quel côté elle va tomber : près du taux des dépôts, ou près de celui des propriétaires ?
:::

:::piege ref=K08 kp=FIN-111.C2:part-des-proprietaires confiance=oui titre="Trois, ou trois virgule deux ?"
Deux calculs du même crédit. L'écart paraît minuscule. Sur un devis, il suffit parfois à envoyer le client dans la banque d'en face.
--- apres ---
Garde l'écriture $2 + 1$. Ce $1$ % est le **supplément des propriétaires** : ce qu'ils demandent en plus d'un déposant. Tu le retrouveras dans le devis.
:::

:::recap refs=K03,K07 kp=FIN-111.C2:ressource titre="Le prix de l'argent, deux fois"
:::

## Trois nombres pour une perte {#S3}

:::predire ref=K09 kp=FIN-111.C2:perte-attendue confiance=oui titre="Elle a droit à 300, elle doit 120"
L'argent est payé, le travail aussi. Reste la grêle. Avant de multiplier quoi que ce soit, il faut un montant. Dans un crédit simple, il est au contrat. Ici, il bouge.
--- apres ---
Un client qui ne rembourse plus comme promis est en **défaut**. Le montant qui compte est celui de **ce jour-là**, pas celui d'aujourd'hui.
:::

:::carte ref=K10 kp=FIN-111.C2:perte-attendue lire=def-perte-attendue figure=ligne-de-credit titre="Trois questions, trois nombres"
Tombe-t-il dans l'année ? **Probabilité de défaut** (*probability of default*, PD). Que doit-il ce jour-là ? **Montant exposé** (*exposure at default*, EAD). Quelle part de ce dû ne revient pas ? **Part perdue** (*loss given default*, LGD). Leur produit, la **perte attendue** (*expected loss*), est ce que les défauts coûtent **en moyenne**.
:::

:::estompe ref=K11 kp=FIN-111.C2:perte-attendue montrer=1 titre="Ce que racontent les archives"
Un client qui va tomber puise dans sa ligne. La Caisse a compté combien, sur ses anciens dossiers. La première étape est faite ; il te reste les deux autres.
--- etape but="Ce qui reste ouvert" ---
$300 - 120 = 180$ k€.
--- etape but="Le montant exposé" ---
$120 + 60$ % $\times\ 180 = 228$ k€.
--- etape but="La perte attendue" ---
$228 \times 3$ % $\times\ 50$ % $= 3{,}42$ k€.
:::

:::classer ref=K12 kp=FIN-111.C2:perte-attendue titre="Cinq précautions, trois nombres"
Le directeur les propose toutes à la fois. Demande à chacune ce qu'elle fait baisser, et à quel moment.
--- apres ---
Un tracteur en garantie ne rend personne plus solide. Des filets, si. Quand on te vend une précaution, demande lequel des trois nombres elle touche.
:::

:::piege ref=K13 kp=FIN-111.C2:perte-attendue confiance=oui titre="Le champ de lavande"
Le dossier est clos : il reste à ranger la perte dans les archives. Trois sommes sur la feuille, une seule division.
--- apres ---
Entre la somme prêtée et la somme due, l'écart paraît négligeable. Garde-le en tête : dans deux sections, c'est par là que l'argent s'échappe.
:::

## Neuf bonnes années et une mauvaise {#S4}

:::manipuler modele=fonction famille=affine ref=K14 kp=FIN-111.C2:mauvaise-annee titre="Combien de bons pour un mauvais ?" m=1 p=-41 x=0 x_min=0 x_max=60 x_pas=1 nom_x="crédits remboursés" nom_y="résultat" unite_y=k€ sans=formule masquer=racines,image nom_zero="perte payée à"
Le lendemain de la grêle : un crédit manqué, aucun remboursé. Fais arriver les bons jusqu'à payer la perte, puis calcule leur nombre exact.
--- apres ---
Voilà le métier de prêteur : gagner peu, souvent, et perdre beaucoup, rarement. Le directeur n'avait que trente-neuf bons crédits à opposer à un mauvais.
:::

:::predire ref=K15 kp=FIN-111.C2:mauvaise-annee confiance=oui titre="Neuf ans de belles récoltes"
Sur dix ans, un crédit sur quarante tombe : le même risque que dans le dossier du houblon. Sauf qu'ici, ils ne tombent pas un par un.
--- apres ---
Un rapport écrit la neuvième année aurait conclu : « zéro défaut, taux confortable ». Les chiffres étaient exacts, pas la conclusion : il manquait une année.
:::

:::estompe ref=K16 kp=FIN-111.C2:mauvaise-annee montrer=1 titre="L'année qui manquait au rapport"
Pose les dix années sur une ligne. La première est faite, et les huit suivantes lui ressemblent.
--- etape but="Une année calme" ---
$400 \times 1 = 400$ k€.
--- etape but="L'année de grêle" ---
$300 \times 1 - 100 \times 41 = -3\,800$ k€.
--- etape but="La moyenne des dix années" ---
$(9 \times 400 - 3\,800) / 10 = -20$ k€ par an.
--- etape but="Qui passe en dernier" ---
Il rentre $300 \times 105 + 100 \times 63 = 37\,800$ k€. Les déposants et les frais prennent $37\,120$. Sur leurs $4\,000$ k€, les propriétaires en retrouvent $680$.
:::

:::carte ref=K17 kp=FIN-111.C2:mauvaise-annee lire=def-mauvaise-annee figure=dix-annees titre="La même grêle, dix vallées"
La perte attendue est une moyenne : elle se met dans le taux. Une **mauvaise année** peut la dépasser de très loin, et ce sont les fonds propres qui encaissent. À gauche, tes dix années dans une seule vallée. À toi de deviner le dessin de droite.
--- apres ---
Dans les comptes d'une année, les crédits perdus forment le **coût du risque**, tu l'as vu au chapitre précédent. Avec une seule vallée, il est nul neuf ans de suite, puis énorme. La perte attendue, elle, reste la même chaque année.
:::

:::pont ref=K18 kp=FIN-111.C2:mauvaise-annee domaine=physique titre="Quatre pompes contre une crue"
Quatre protections valent mieux qu'une. À une condition, que le village a oublié d'écrire.
--- apres ---
Un ingénieur cherche la **cause commune**. Un banquier dit que ses crédits sont **corrélés** : quand l'un tombe, les autres risquent de tomber avec lui. Le nombre de clients ne protège pas à lui seul. Il faut des raisons différentes de tomber.
:::

:::recap refs=K10,K14 kp=FIN-111.C2:perte-attendue titre="Du cidre, puis une perte à rattraper"
:::

## Le taux juste {#S5}

:::predire ref=K19 kp=FIN-111.C2:taux-juste confiance=oui titre="Un trou de cinquante euros"
Argent, propriétaires, frais, perte attendue : tout y est. Le stagiaire fait l'addition, et elle tombe sur un nombre rond.
--- apres ---
Cinquante euros par crédit, quatre cents crédits : $20$ k€ par an. C'est exactement la moyenne que tu as trouvée dans la vallée. Il faut un taux qui bouche ce trou.
:::

:::exemple ref=K21 kp=FIN-111.C2:taux-juste pourquoi_apres=1 titre="Le taux du houblon"
Exemple fictif. Quel taux fallait-il écrire sur les quarante contrats ? Argent et frais : $4$ %. Probabilité de défaut : $2{,}5$ %. Part perdue : $40$ % de la somme due.
--- etape but="Ce qui revient, en moyenne, sur 1 € dû" ---
$1 - 0{,}025 \times 0{,}40 = 0{,}99$ €.
--- etape but="Le taux qui couvre le coût" ---
$1{,}04 / 0{,}99 \approx 1{,}0505$ : le taux est $5{,}05$ %.
--- etape but="Vérifier sur 100 k€" ---
La cliente doit $105{,}05$. Il en revient $105{,}05 \times 0{,}99 \approx 104$ k€ : le coût, tout juste.
:::

:::carte ref=K20 kp=FIN-111.C2:taux-juste titre="La preuve en morceaux"
Tu viens de le faire avec les nombres du houblon. Avec quatre lettres, la même preuve servira pour tous les clients suivants. Il n'y a rien à calculer : seul l'ordre compte.
--- apres ---
Développe la dernière ligne : $r = f + p\,\ell + r\,p\,\ell$. L'addition du stagiaire oublie le dernier morceau, la perte sur les intérêts.
:::

:::carte ref=K22 kp=FIN-111.C2:taux-juste lire=prop-taux figure=devis titre="À toi : un autre client"
Voici le devis du houblon, ligne par ligne. Le **taux juste**, ou taux d'équilibre, paie tout le monde en moyenne, propriétaires compris, et rien de plus. Pour le trouver : le coût de $1$ € prêté, divisé par ce qui revient sur $1$ € dû.
:::

:::piege ref=K23 kp=FIN-111.C2:taux-juste confiance=oui titre="« À cinq centièmes près, c'est bon »"
Le stagiaire a retenu que l'addition se trompe, mais de si peu. Nouveau dossier, nouveau calcul de tête.
--- apres ---
Pour un petit risque, l'addition donne un bon ordre de grandeur. Pour un gros, le client doit aussi de gros intérêts, et tu les perds avec le reste : divise.
:::

:::pont ref=K24 kp=FIN-111.C2:taux-juste domaine=finance titre="Euribor plus trois"
Beaucoup de contrats n'écrivent pas « $5$ % ». Ils citent un taux publié, puis un supplément. Cherche ce que chacun des deux paie dans ton devis.
--- apres ---
Ne confonds pas : cette marge est un **taux**, pour un seul crédit. La marge d'intérêt du chapitre précédent est un **montant**, pour toute la banque.

Quand un client négocie « la marge », il négocie trois lignes à la fois. Demande-toi laquelle peut vraiment baisser. Son risque ? Avec une garantie, oui.
:::

## Monter le prix, perdre les bons {#S6}

:::predire ref=K25 kp=FIN-111.C2:les-bons-partent confiance=oui titre="Un point de plus, par sécurité"
Le taux juste est $5{,}05$ %. Le directeur préfère un nombre rond, avec de la marge, et le même pour tout le monde.
--- apres ---
Dans un magasin, celui qui accepte un prix trop haut est un bon client. Ici, demande-toi pourquoi il n'est pas allé en face.
:::

:::estompe ref=K26 kp=FIN-111.C2:les-bons-partent montrer=1 titre="Ceux qui sont restés"
Le directeur attendait $94$ k€. Fais les vrais comptes, avec les clients qui restent. La première étape est donnée.
--- etape but="Ce qui revient sur 1 € dû" ---
$1 - 0{,}085 \times 0{,}40 = 0{,}966$ €.
--- etape but="Reçu en moyenne, à 6 %" ---
$106 \times 0{,}966 \approx 102{,}40$ k€.
--- etape but="Les vingt crédits" ---
$20 \times (102{,}40 - 104) = -32$ k€.
--- etape but="Le taux qu'il aurait fallu" ---
$1{,}04 / 0{,}966 \approx 1{,}0766$ : $7{,}66$ %.
:::

:::manipuler modele=fonction famille=affine ref=K27 kp=FIN-111.C2:les-bons-partent titre="Combien de prudents peux-tu perdre ?" m=-0.03 p=7.4 niveau=5.9 x=80 x_min=0 x_max=100 x_pas=5 nom_x="part des prudents" nom_y="taux nécessaire" unite_x=% unite_y=% sans=formule,racines masquer=antecedent
Le directeur recule à $5{,}9$ % : la ligne horizontale. L'oblique donne le taux nécessaire, par simple addition. Fais partir les prudents, et arrête-toi juste avant de perdre de l'argent.
--- apres ---
Sous $50$ % de prudents, le taux affiché ne suffit plus. Le monter encore risque de faire partir d'autres prudents : la réponse évidente nourrit le problème.
:::

:::carte ref=K28 kp=FIN-111.C2:les-bons-partent lire=def-selection figure=qui-reste titre="Le prix choisit les clients"
La Caisse ne sait pas distinguer ses clients : elle leur demande le même prix. Trop cher pour les prudents, il les fait partir ; les risqués restent. C'est l'**antisélection** (*adverse selection*). Le taux a monté, les clients ont changé, et rien ne le signale. Dans ce nouveau calcul, une partie seulement des prudents s'en va.
:::

:::carte ref=K29 kp=FIN-111.C2:les-bons-partent titre="À toi : quand le prix ne suffit plus"
Un taux plus haut ne rend personne plus solide. Il reste quatre réponses : prendre une garantie, prêter moins, exiger une assurance, ou refuser. Chiffre la première.
:::

:::travail duree=15 titre="Deux nombres à dater"
Quitte les exemples fictifs. Relève l'Euribor à douze mois : sur le site de l'EMMI, l'institut qui l'administre, ou dans la page financière d'un journal. Ouvre ensuite la table d'Aswath Damodaran (en anglais) qui associe à chaque note de crédit un écart de taux, et choisis une ligne.
--- grille ---
- L'Euribor est noté avec sa durée, sa date et l'endroit où tu l'as lu.
- L'écart de taux est noté avec la note de crédit choisie et la date de la table.
- Il est écrit que cette table porte sur des sociétés américaines.
- Une phrase dit quelles lignes du devis cet écart aide à payer.
--- apres ---
Un taux sans date ne vaut rien : celui d'il y a six mois peut être faux aujourd'hui. Prends l'habitude d'écrire les deux ensemble.
:::

:::recap refs=K22,K28 kp=FIN-111.C2:taux-juste titre="Un taux, puis ceux qui restent"
:::

## Comme en entretien {#S7}

:::carte ref=K30 kp=FIN-111.C2:part-des-proprietaires titre="À toi : relis avant que ça parte"
Le client attend dans l'entrée. On te tend un devis de cinq lignes et une minute. Trouve ce qui cloche, puis dis-le sans humilier celui qui l'a écrit.
:::

:::carte ref=K31 kp=FIN-111.C2:taux-juste titre="À toi : jusqu'où signes-tu ?"
La question arrive à l'envers : on te donne le taux, on te demande le risque. Commence par dire à voix haute ce qui se passe à la limite.
:::

:::carte ref=K33 kp=FIN-111.C2:taux-juste titre="Trente secondes, sans aide"
Six nombres d'un coup, comme un recruteur les donne. Range-les d'abord. Le calcul vient après, et il est court.
:::

:::carte ref=K32 kp=FIN-111.C2:perte-attendue titre="À toi : l'assurance vaut-elle son prix ?"
Une assurance alourdit la facture : tout le monde le sait. Vérifie quand même.
:::

:::piege ref=K34 kp=FIN-111.C2:part-des-proprietaires confiance=oui titre="Dans le couloir"
Il est pressé, il est ton supérieur, et sa phrase a l'air de bon sens. Tu as deux phrases, pas une de plus.
--- apres ---
« On l'a payé moins cher hier », « il est déjà là » : deux façons de croire qu'un argent ne coûte rien.
:::

:::carte ref=K35 kp=FIN-111.C2:mauvaise-annee titre="À toi : « Je ne monte pas le taux »"
Dernier passage dans le bureau du directeur commercial. Il a compris le problème, mais il craint pour ses clients : pas question d'afficher $5{,}05$ %. Donne-lui un nombre qu'il puisse exiger à la place.
--- apres ---
Un taux, ou une garantie : tu as de quoi répondre à sa phrase de la nuit de grêle.

Reste un danger qu'aucun devis ne prévoit : que les **déposants** s'en aillent, tous ensemble. C'est le prochain chapitre.
:::
