## Signer un prix {#S1}

:::mission ref=K01 kp=FIN-205.C2:portage retour=S7 titre="Lundi, le téléphone sonne"
Tu tiens le carnet de comptes d'un atelier de bijouterie. Au bout du fil, un négociant en or, pressé. Il te laisse choisir ton côté du contrat. Réponds au jugé, indique ta confiance : la même question t'attend à la fin.
--- apres ---
Emprunter, acheter, vendre à terme : trois signatures le même jour, et le cours de l'or ne compte plus.
:::

:::predire ref=K02 kp=FIN-205.C2:gain-terme titre="Combien sort de la caisse ?"
La patronne de l'atelier prépare les alliances de l'an prochain. Elle signe. Tu ouvres le carnet à la page du jour, colonne « sorties ».
--- apres ---
La page reste blanche. C'est justement ce qui rend ce contrat dangereux : on y entre sans rien payer, on peut en sortir avec une dette. Reste à savoir de combien.
:::

:::carte ref=K03 kp=FIN-205.C2:gain-terme lire=def-gain titre="Le compte, à l'échéance"
$F_0$ est le prix signé, $S_T$ le cours le jour prévu, l'**échéance**. Celui qui a acheté à terme gagne $S_T - F_0$ par gramme. Celui qui a vendu gagne $F_0 - S_T$. Un résultat négatif est une perte, et il se note avec son signe. Dernier piège : un kilo, c'est $1\,000$ grammes.
:::

:::piege ref=K04 kp=FIN-205.C2:gain-terme confiance=oui titre="Qui devrait mal dormir ?"
La patronne et le négociant se serrent la main. À un même cours, ce que l'un gagne, l'autre le perd. Imagine maintenant l'année la plus noire possible pour chacun.
--- apres ---
Le négociant a pourtant signé en souriant. Il connaît un moyen de ne plus craindre aucune hausse. Ce moyen va nous livrer mieux qu'une protection : il va nous donner le **prix**.
:::

## Un prix à terme se fabrique {#S2}

:::predire ref=K05 kp=FIN-205.C2:prix-terme confiance=oui titre="Fixer un prix sans boule de cristal"
Un client veut payer son or dans un an, au prix fixé ce matin. La patronne refuse tout pari : ni gain, ni perte, quoi que fasse l'or. Elle te tend la calculatrice.
--- apres ---
Deux nombres ont suffi : le cours d'aujourd'hui et le taux de la banque. Personne n'a eu besoin de deviner l'avenir.
:::

:::carte ref=K06 kp=FIN-205.C2:prix-terme lire=prop-prix-terme figure=deux-chemins titre="La copie"
Signer un contrat à terme, ou acheter aujourd'hui à crédit et attendre : à l'échéance, on a le même or. Les deux doivent coûter autant. Le **prix à terme** (*forward price*) est donc $F_0 = S_0(1+r)^T$. $S_0$ est le **cours au comptant** (*spot*), $r$ le taux annuel pour prêter comme pour emprunter, $T$ la durée en années. Frais et coffre ignorés.
:::

:::exemple ref=K07 kp=FIN-205.C2:prix-terme pourquoi_apres=2 titre="Livré dans six mois"
Exemple fictif. L'or est à $80$ € le gramme, le taux à $2{,}5$ % par an. Un client veut être livré, et payer, dans six mois. Quel prix lui annoncer ?
--- etape but="La durée, en années" ---
Six mois : $T = 0{,}5$.
--- etape but="Ce que devient un euro emprunté" ---
$1{,}025^{0{,}5} \approx 1{,}012423$.
--- etape but="Le prix à terme" ---
$F_0 = 80 \times 1{,}012423 \approx 80{,}99$ €.
:::

:::manipuler ref=K08 kp=FIN-205.C2:prix-terme modele=fonction famille=exponentielle u0=80 taux=0.02 taux_min=0.01 taux_max=0.05 taux_pas=0.005 x=1 x_min=0 x_max=2 niveau=83.2 y_min=78 y_max=90 nom_x=échéance nom_y="prix à terme" unite_x=ans unite_y=€ titre="Le prix qui parle trop"
Un concurrent demande $83{,}20$ € et jure qu'il n'y gagne rien. La patronne crie à l'arnaque. Toi, tu soupçonnes sa banque : règle le taux jusqu'à ce que la courbe atteigne son prix à un an.
--- apres ---
Un prix à terme trahit le taux de celui qui le propose. Ce taux caché dans un prix s'appelle le **taux implicite**. Un prix à terme se lit donc aussi à l'envers.
:::

:::estompe ref=K09 kp=FIN-205.C2:prix-terme montrer=1 parties=b,c titre="Dans deux ans, deux kilos"
Le client est ravi. Il revient avec une commande plus grosse, et plus lointaine.
--- etape but="Acheter l'or aujourd'hui" ---
$2\,000 \times 80 = 160\,000$ € empruntés.
--- etape but="Attendre deux ans" ---
$160\,000 \times 1{,}025^2 = 168\,100$ € à rendre.
--- etape but="Revenir au gramme" ---
$168\,100 / 2\,000 = 84{,}05$ €.
:::

:::piege ref=K10 kp=FIN-205.C2:prix-terme confiance=oui titre="« L'or va flamber, ton prix est trop bas »"
Le neveu de la patronne débarque, un journal à la main. Il veut que tu changes tes prix à terme avant midi.
--- apres ---
L'opinion a une porte d'entrée, mais c'est une autre : ceux qui y croient achètent de l'or **aujourd'hui**, $S_0$ monte, et $F_0$ suit. Un prix à terme n'est pas une prévision, c'est une facture.
:::

## Quand le prix affiché se trompe {#S3}

:::predire ref=K11 kp=FIN-205.C2:portage titre="Mardi, le concurrent se trompe"
Il a changé son affiche dans la nuit. La patronne hausse les épaules : « Un prix comme un autre. » Toi, tu sais ce que coûte la fabrication.
--- apres ---
Un détail gêne encore. Acheter à terme et s'arrêter là, c'est parier sur l'or. Pour ne plus craindre le cours, il faut tenir la position contraire en même temps : **vendre aujourd'hui** un or que l'on n'a pas.
:::

:::carte ref=K12 kp=FIN-205.C2:portage lire=def-arbitrage figure=deux-sens titre="Une erreur, deux montages"
Prix à terme (on dit aussi « le terme ») trop cher : emprunte l'argent, achète le métal, vends à terme. Trop bon marché : emprunte le **métal**, vends-le (**vente à découvert**, *short selling*), place l'argent, achète à terme pour pouvoir le rendre. Gagner ainsi sans aucun risque s'appelle un **arbitrage**. Avant tout : calcule le prix fabriqué.
:::

:::exemple ref=K13 kp=FIN-205.C2:portage pourquoi_apres=3 titre="Gagner avec l'or d'un autre"
Exemple fictif. Or à $80$ €, taux $2{,}5$ %, terme à un an à $81{,}20$ €. Un ami te prête $1$ kg d'or sans rien demander, à rendre dans un an.
--- etape but="Aujourd'hui" ---
Vente de l'or : $+80\,000$ €. Placement : $-80\,000$ €. Achat à terme signé : $0$ €. Tu n'as rien sorti de ta poche.
--- etape but="Dans un an" ---
Le placement rend $82\,000$ €. Le contrat te livre $1$ kg contre $81\,200$ €.
--- etape but="La dette" ---
Tu rends le kilo à ton ami. Il reste $800$ €.
:::

:::estompe ref=K14 kp=FIN-205.C2:portage montrer=1 parties=b,c,d titre="Le client trop pressé"
Dans l'autre sens, maintenant. Un bijoutier de la rue veut cinq kilos et ne discute pas les prix. À toi de tenir les comptes.
--- etape but="Aujourd'hui" ---
$5\,000 \times 80 = 400\,000$ € empruntés, et cinq kilos au coffre.
--- etape but="La dette, dans un an" ---
$400\,000 \times 1{,}025 = 410\,000$ €.
--- etape but="La livraison" ---
$5\,000 \times 83{,}10 = 415\,500$ €.
--- etape but="Ce qui reste" ---
$415\,500 - 410\,000 = 5\,500$ €.
:::

:::carte ref=K15 kp=FIN-205.C2:prix-terme lire=prop-prix-terme titre="La même chose, debout au tableau"
Tu l'as fait avec des euros. Avec des lettres, c'est une démonstration, de celles que l'on peut te demander debout, sans feuille. Elle tient en cinq lignes, à condition de les dire dans le bon ordre.
--- apres ---
L'autre sens se prouve en miroir : si $F_0$ est trop bas, on emprunte l'or au lieu de l'argent. Entre les deux, il ne reste qu'une valeur possible.
:::

:::piege ref=K16 kp=FIN-205.C2:portage confiance=oui titre="Ta banque, la vraie"
Jusqu'ici, la banque prêtait et plaçait au même taux. Va lui demander : elle sera la première surprise. Voici des taux plus crédibles.
--- apres ---
Avec deux taux, le prix juste n'est plus un point, c'est une **zone**. À l'intérieur, personne ne gagne à coup sûr. Plus on emprunte cher, plus cette zone est large, et moins on trouve d'occasions.
:::

:::recap refs=K03,P2,P3 titre="Sans regarder"
:::

## Chaque soir, le carnet {#S4}

:::predire ref=K17 kp=FIN-205.C2:compte-marge titre="« On m'a réclamé plus que ma perte »"
Mercredi. Le neveu revient, sans journal cette fois. Il a ouvert un compte en cachette et te montre son relevé. Il jure que son courtier s'est trompé.
--- apres ---
Un contrat de gré à gré (*forward*) attend le dernier jour pour faire les comptes. Un contrat de marché (*future*) ne fait crédit à personne plus d'une journée.
:::

:::carte ref=K18 kp=FIN-205.C2:compte-marge lire=def-compte figure=carnet titre="Le règlement du soir"
À l'ouverture, un **dépôt de garantie** (*initial margin*) est bloqué. Chaque soir, le gain ou la perte du jour entre ou sort du compte. Si le solde tombe **sous** le **seuil d'appel** (*maintenance margin*), un **appel de marge** (*margin call*) oblige à revenir au dépôt de départ. Règle fréquente, à vérifier dans chaque contrat.
:::

:::exemple ref=K19 kp=FIN-205.C2:compte-marge pourquoi_apres=3 titre="Le voisin a vendu"
Exemple fictif. Un voisin a **vendu** un contrat : $1$ kg d'or à $82$ € le gramme. Dépôt $8\,200$ €, seuil $6\,000$ €. L'or cote $83{,}50$ € le premier soir, $84{,}60$ € le deuxième.
--- etape but="Premier soir" ---
Hausse de $1{,}50$ € : il perd $1\,500$ €. Solde : $6\,700$ €. Au-dessus du seuil, rien à verser.
--- etape but="Deuxième soir" ---
Encore $1{,}10$ € de hausse : $6\,700 - 1\,100 = 5\,600$ €. Sous le seuil.
--- etape but="L'appel" ---
$8\,200 - 5\,600 = 2\,600$ € à verser.
:::

:::estompe ref=K20 kp=FIN-205.C2:compte-marge montrer=1 parties=b,c,d titre="Le relevé du neveu"
Voici ses trois soirs. Le courtier s'est-il trompé ? Refais le relevé, une ligne par soir.
--- etape but="Lundi" ---
$81{,}10 - 82 = -0{,}90$ €, soit $-900$ €. Solde : $7\,300$ €.
--- etape but="Mardi, avant versement" ---
$7\,300 - 1\,600 = 5\,700$ €.
--- etape but="L'appel" ---
$8\,200 - 5\,700 = 2\,500$ €.
--- etape but="Mercredi" ---
$8\,200 + 800 = 9\,000$ €. Le courtier avait raison.
:::

:::python kp=FIN-205.C2:compte-marge titre="Le même carnet, trois soirs plus rudes"
```python
# 1 000 g achetés à 82 €
solde = verse = 8200
hier = 82
for cours in [79, 76, 86]:
    solde += 1000 * (cours - hier)
    if solde < 6000:
        verse += 8200 - solde
        solde = 8200
    hier = cours
print(verse, solde - verse)
```
```sortie
14200 4000
```
--- apres ---
Le second nombre est le gain final : $4\,000$ €. Le premier est l'argent qu'il a fallu sortir en route : $14\,200$ €. Garde-le en tête, la carte suivante s'en sert.
:::

:::piege ref=K21 kp=FIN-205.C2:compte-marge confiance=oui titre="Avoir raison trop tard"
L'ami du neveu a suivi exactement ce chemin, avec le même contrat. Il avait tout prévu : la baisse, puis la remontée. Il avait seulement compté ses économies un peu vite.
--- apres ---
Prévoir l'arrivée ne suffit pas, il faut survivre au trajet. Devant une position à terme, demande d'abord : combien puis-je verser, au pire soir ?
:::

## Dix fois plus vite {#S5}

:::predire ref=K22 kp=FIN-205.C2:levier confiance=oui titre="Une mauvaise séance"
Le neveu hausse les épaules : « L'or ne bouge que de quelques pour cent. » Prends une vraie mauvaise journée de Bourse et pose-la sur son contrat.
--- apres ---
Même journée, dix fois plus fort. Ce **dix** porte un nom, et il se lit avant de signer.
:::

:::carte ref=K23 kp=FIN-205.C2:levier lire=def-levier figure=levier-barres titre="Le levier"
Le **levier** (*leverage*) est la valeur du contrat divisée par l'argent déposé. Pour l'acheteur, résultat en % du dépôt $=$ levier $\times$ variation du cours en %. Pour le vendeur, le signe s'inverse. Le levier ne rend pas une position meilleure : il la rend plus rapide, dans les deux sens.
:::

:::manipuler ref=K24 kp=FIN-205.C2:levier modele=fonction famille=affine m=2 m_min=1 m_max=20 m_pas=1 p=0 x=-5.85 x_min=-10 x_max=10 niveau=-100 y_min=-150 y_max=150 sans=racines nom_x="variation du cours" nom_y="résultat / dépôt" unite_x=% unite_y=% titre="Jusqu'où tient la mise ?"
Ici, $m$ est le levier et $x$ la variation du cours. Le point est posé sur la mauvaise séance. Monte le levier, cran par cran, et surveille la ligne des $-100$ % : là, le dépôt n'existe plus.
--- apres ---
Pousse maintenant $x$ vers la droite avec ce levier. Les gains sont tout aussi démesurés, et c'est bien ce qui attire. La droite ne dit pas de quel côté tombera la prochaine séance.
:::

:::piege ref=K25 kp=FIN-205.C2:levier titre="Le compte est vide. Et ensuite ?"
Cinq jours plus tard, le même fonds connaît sa meilleure séance de l'année. Tout le monde sourit, sauf ceux qui avaient vendu.
--- apres ---
Un dépôt est une **avance**, pas un plafond. Avec un contrat à terme, on peut perdre plus que tout ce que l'on a déposé, et devoir le reste.
:::

:::carte ref=K26 kp=FIN-205.C2:levier titre="Il n'a touché à rien"
Le neveu n'a rien acheté, rien vendu, rien versé. « Mon levier est de dix, je l'ai calculé lundi. » Vérifie, avec le solde de ce soir.
--- apres ---
Quand on perd, le levier grimpe : la baisse suivante fera plus mal que la première. Quand on gagne, il descend. Un levier se recalcule chaque soir, comme le solde.
:::

:::recap refs=K18,P4,P5 titre="Sans regarder"
:::

## Couvert, à la base près {#S6}

:::predire ref=K27 kp=FIN-205.C2:base titre="« Alors, zéro ? »"
Jeudi. Au printemps, la patronne avait de l'or au coffre et peur d'une baisse. Elle a vendu à terme la même quantité. La baisse est venue. Elle te tend le carnet, sûre d'elle.
--- apres ---
Le métal a perdu $4$ € par gramme, le contrat en a gagné $4{,}50$. Ils ne marchent pas tout à fait au même pas. Il reste ce petit décalage, et on peut le suivre sans regarder le cours.
:::

:::carte ref=K28 kp=FIN-205.C2:base lire=def-base figure=base titre="Ce qui reste, une fois couvert"
La **base** (*basis*) est le comptant moins le terme, par gramme. Quand on possède le métal et que l'on a vendu à terme, les grands mouvements s'annulent. Il reste : base de fin $-$ base de départ. On échange un gros risque contre un petit, le **risque de base**.
:::

:::estompe ref=K29 kp=FIN-205.C2:base montrer=1 parties=b,c titre="Et si l'or avait monté ?"
La patronne s'inquiète : « Avec une hausse, j'aurais tout perdu sur mes contrats. » Refais ses comptes, avec un autre printemps.
--- etape but="Le métal" ---
$2\,000 \times (88 - 80) = +16\,000$ €.
--- etape but="Les contrats" ---
$2\,000 \times (82 - 89{,}20) = -14\,400$ €.
--- etape but="L'ensemble" ---
$16\,000 - 14\,400 = 1\,600$ €. La base est passée de $-2$ à $-1{,}20$ €.
:::

:::piege ref=K30 kp=FIN-205.C2:base confiance=oui titre="Attendre le dernier jour"
Elle préfère ne rien racheter et livrer son or à la date prévue. « Mais comment savoir ce que je toucherai ? Personne ne connaît le cours de ce jour-là. »
--- apres ---
$4\,000$ € sur $160\,000$ € d'or, cela fait $2{,}5$ % : le taux de la banque. Acheter de l'or et le vendre à terme, c'est **placer son argent**. La copie du début, lue à l'envers.
:::

:::travail duree=20 titre="Cinq soirs sur papier"
Choisis une action ou un indice dont le cours de clôture est public. Imagine un contrat acheté ce soir : $100$ unités, dépôt de $10$ % de sa valeur, seuil aux trois quarts du dépôt. Tiens le carnet cinq soirs. Aucun ordre, aucun argent.
--- grille ---
- J'ai noté la source, la date et le cours de chaque soir.
- Chaque ligne donne la variation du jour, le solde et la comparaison au seuil.
- J'ai calculé le levier du premier et du dernier soir.
- Solde final moins versements : je retrouve le gain total du contrat.
--- apres ---
Garde la feuille. Elle montre que tu as suivi une position jour après jour, et ce que tu aurais dû verser.
:::

:::recap refs=K28,P6 titre="Sans regarder"
:::

## Comme en entretien {#S7}

:::carte ref=K31 kp=FIN-205.C2:portage titre="À toi : où commence l'arbitrage ?"
Le recruteur dessine une ligne sur sa feuille et te tend le stylo. Il attend deux nombres, et la raison qui les sépare.
:::

:::carte ref=K32 kp=FIN-205.C2:compte-marge titre="À toi : il avait raison, combien pour le prouver ?"
« Un de nos traders, c'est-à-dire quelqu'un qui achète et vend pour nous, était certain de lui. Voici ses trois soirs. » Le recruteur se tait, et attend que tu poses une ligne par soir.
:::

:::carte ref=K33 kp=FIN-205.C2:prix-terme titre="À toi : que vaut un vieux contrat ?"
Un contrat à terme ne coûte rien le jour où on le signe. « Et six mois après ? » demande le recruteur, qui a l'air de trouver la question très simple.
:::

:::carte ref=K34 kp=FIN-205.C2:portage titre="À toi : le cours a disparu"
Le recruteur a caché le cours d'aujourd'hui avec son pouce. Il ne te reste que deux prix à terme et un taux. « C'est assez », dit-il.
:::

:::carte ref=K35 kp=FIN-205.C2:compte-marge titre="À toi : même prix, deux contrats"
Dernière question, la plus courte. Elle semble porter sur le gain. Écoute bien ce que l'on te demande.
:::
