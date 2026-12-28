## Deux stagiaires, deux pentes {#S1}

:::mission ref=K01 kp=PROB-204.C2:intervalle retour=S6 titre="« Preuve faite. » Tu signes ?"
Une enseigne de $1\,200$ jardineries essaie des ateliers de jardinage gratuits. Nora, stagiaire, a relevé cinq magasins. Le directeur a déjà écrit la conclusion ; il ne manque que ta signature.
--- apres ---
Cinq magasins laissaient tout ouvert : de $-0{,}30$ à $1{,}50$. Trois cents ont tranché : de $0{,}32$ à $0{,}52$. L'effet est sûr, et chaque euro dépensé en perd environ $58$ centimes. « Est-ce sûr ? » et « est-ce rentable ? » sont deux questions, avec deux seuils : $0$ et $1$.
:::

:::carte ref=K02/1 kp=PROB-204.C2:echantillon titre="À toi : le relevé de Karim"
Karim, second stagiaire, refait le test la même semaine, avec les mêmes budgets. Il tire simplement cinq autres magasins de l'enseigne. Trouve sa pente.
:::

:::predire ref=K03 kp=PROB-204.C2:echantillon confiance=oui titre="Nora dit oui, Karim dit non"
Les deux feuilles de calcul ont été vérifiées : aucune erreur.
--- apres ---
Les magasins tirés ont changé, la pente aussi. Une pente seule ne suffit donc pas : il faut savoir de combien elle aurait pu bouger.
:::

:::carte ref=K04 kp=PROB-204.C2:echantillon lire=def-estimation figure=deux-droites titre="La pente qu'on calcule, la pente qu'on ignore"
La **vraie pente** $\beta_1$ est celle qu'on trouverait avec toute l'enseigne. Elle ne bouge pas, et personne ne la connaît. Chaque tirage en donne une **estimation** $\hat\beta_1$ (« bêta un chapeau »), qui change avec les magasins tirés.
:::

:::classer ref=K05 kp=PROB-204.C2:echantillon titre="Calculé, ou hors d'atteinte ?"
Nora n'a que ses cinq magasins et un tableur. Que peut-elle vraiment calculer ?
--- apres ---
L'**erreur** se mesure à partir de la vraie droite : on ne la voit jamais. Le **résidu** se mesure à partir de la droite calculée : on le voit toujours. Les résidus sont le seul indice qu'on ait sur les erreurs.
:::

## Mesurer le tremblement {#S2}

:::classer ref=K06 kp=PROB-204.C2:erreur-type titre="Trois changements, trois effets"
Tu ne peux pas envoyer cent stagiaires pour voir les pentes bouger. Mais tu peux deviner ce qui les calmerait. Compare chaque test à celui de Nora.
--- apres ---
Plus de magasins, moins de bruit, des budgets plus écartés : trois leviers. Reste à les réunir dans une formule.
:::

:::carte ref=K07 kp=PROB-204.C2:erreur-type lire=def-erreur-type figure=regle titre="L'erreur type : le tremblement, en chiffres"
L'**erreur type** (*standard error*) estime l'écart-type de la pente d'un tirage à l'autre :
$$\mathrm{ES} = \dfrac{s}{\sqrt{S_{xx}}} \quad \text{avec} \quad s = \sqrt{\dfrac{\mathrm{SCR}}{n-2}}.$$
$s$ est l'écart-type des résidus, $\mathrm{SCR}$ la somme de leurs carrés, $S_{xx} = \sum (x_i - \bar x)^2$ l'étalement des budgets.
:::

:::exemple ref=K08 kp=PROB-204.C2:erreur-type pourquoi_apres=1 titre="Un seul relevé suffit à Nora"
Sa droite est $2{,}2 + 0{,}6x$. Ses résidus : $-0{,}8$ ; $0{,}6$ ; $1$ ; $-0{,}6$ ; $-0{,}2$. Ses budgets vont de $1$ à $5$ k€.
--- etape but="Mesurer le bruit" ---
$\mathrm{SCR} = 0{,}64 + 0{,}36 + 1 + 0{,}36 + 0{,}04 = 2{,}4$, puis $s = \sqrt{\dfrac{2{,}4}{3}} \approx 0{,}894$ k€.
--- etape but="Mesurer l'étalement" ---
$S_{xx} = 4 + 1 + 0 + 1 + 4 = 10$.
--- etape but="Diviser" ---
$\mathrm{ES} = \dfrac{0{,}894}{\sqrt{10}} \approx 0{,}283$ : la pente de $0{,}6$ tremble d'environ $0{,}28$.
:::

:::estompe ref=K09 kp=PROB-204.C2:erreur-type montrer=1 parties=b,c titre="Et la pente de Karim ?"
Mêmes budgets, donc $S_{xx} = 10$. Ses résidus sont plus grands : devine d'abord dans quel sens ira l'erreur type.
--- etape but="Additionner les carrés" ---
$0{,}04 + 0{,}49 + 1{,}96 + 2{,}25 + 0{,}36 = 5{,}1$.
--- etape but="En tirer le bruit" ---
$s = \sqrt{\dfrac{5{,}1}{3}} \approx 1{,}30$ k€.
--- etape but="Diviser par l'étalement" ---
$\mathrm{ES} = \dfrac{1{,}304}{\sqrt{10}} \approx 0{,}41$.
:::

:::carte ref=K10 kp=PROB-204.C2:erreur-type titre="À toi, sans aide"
Deux racines, dans le bon ordre : d'abord le bruit, ensuite l'étalement.
:::

:::pont ref=K11 kp=PROB-204.C2:erreur-type domaine=physique titre="Six masses et un ressort"
Le même problème que les jardineries, en salle de travaux pratiques. Tu as droit à six mesures. Où les placer ?
--- apres ---
Pas une mesure de plus, et la pente tremble une fois et demie moins. Le prix à payer : avec deux masses seulement, tu ne verrais pas un ressort qui se durcit en route. On garde souvent un point au milieu.
:::

:::piege ref=K12 kp=PROB-204.C2:erreur-type confiance=oui titre="Quatre fois plus de magasins"
--- apres ---
$s$ décrit les magasins : en visiter plus ne les rend pas plus semblables. L'erreur type décrit ce que tu ignores de la pente : elle fond, mais lentement.
:::

:::recap refs=K02,K10 titre="Sans regarder"
:::

## Cinq points ne sont pas cinq cents {#S3}

:::predire ref=K13 kp=PROB-204.C2:petit-echantillon titre="Le directeur sort le champagne"
Pour un sondage, tu connais la règle : l'estimation, plus ou moins deux écarts-types. Le directeur l'applique aux cinq magasins de Nora.
--- apres ---
Zéro est dehors, de trois centimes. Avant de trinquer, une vérification : cette règle marche-t-elle encore avec cinq points ?
:::

:::manipuler modele=frequence famille=piece ref=K14 kp=PROB-204.C2:petit-echantillon confiance=oui p=0.861 nom_a=contient nom_b=manque experience="cinq points, plus ou moins 2" graine=3 n=0 n_min=0 n_max=1000 n_pas=20 masquer=probabilite titre="La règle des deux erreurs types, à l'épreuve"
Chaque tirage refait tout : cinq nouveaux points, une nouvelle droite, un nouvel intervalle. Va jusqu'à $1\,000$ et lis la part de ceux qui contiennent la vraie pente.
--- apres ---
La règle se trompe une fois sur sept, au lieu d'une sur vingt. Avec cinq points, l'erreur type est elle-même une estimation fragile, parfois bien trop petite. Il faut élargir.
:::

:::carte ref=K15 kp=PROB-204.C2:petit-echantillon lire=prop-intervalle titre="Le bon multiplicateur"
L'**intervalle de confiance à $95$ %** va de $\hat\beta_1 - m \times \mathrm{ES}$ à $\hat\beta_1 + m \times \mathrm{ES}$. Le multiplicateur $m$ se lit sous $n - 2$, car deux nombres, la pente et l'ordonnée à l'origine, ont été choisis sur les données. Il descend vers $2$ quand $n$ grandit.
:::

:::exemple ref=K16 kp=PROB-204.C2:intervalle pourquoi_apres=3 titre="On rebouche la bouteille"
Nora : pente $0{,}6$, erreur type $0{,}283$, cinq magasins.
--- etape but="Choisir le multiplicateur" ---
$n - 2 = 3$ : on prend $3{,}18$, pas $2$.
--- etape but="Calculer la marge" ---
$3{,}18 \times 0{,}283 \approx 0{,}90$.
--- etape but="Poser les deux bornes" ---
$0{,}6 - 0{,}9 = -0{,}30$ et $0{,}6 + 0{,}9 = 1{,}50$.
:::

:::carte ref=K17 kp=PROB-204.C2:intervalle figure=vingt-intervalles titre="Vingt équipes, une seule vérité"
Simulation : ici, on connaît la vraie pente, c'est le trait vertical. Vingt équipes tirent chacune cinq magasins et calculent leur intervalle à $95$ %. Compte ceux qui ne touchent pas le trait.
--- apres ---
Les équipes $4$ et $15$ manquent la vraie pente. En moyenne, une sur vingt ; ici, deux. Aucune des deux ne s'en doute.
:::

:::piege ref=K18 kp=PROB-204.C2:intervalle confiance=oui titre="La phrase que tout le monde écrit"
--- apres ---
Le $95$ % note la **méthode**, pas ton intervalle. Une fois calculé, il contient la vraie pente ou il ne la contient pas. Tu ne sais pas lequel des deux.
:::

:::estompe ref=K19 kp=PROB-204.C2:intervalle montrer=1 titre="Nora et Karim se contredisent-ils ?"
Karim : pente $-0{,}1$, erreur type $0{,}412$, cinq magasins. Nora avait de $-0{,}30$ à $1{,}50$.
--- etape but="Calculer la marge" ---
$n - 2 = 3$, donc $3{,}18 \times 0{,}412 \approx 1{,}31$.
--- etape but="Poser les deux bornes" ---
$-0{,}1 - 1{,}31 = -1{,}41$ et $-0{,}1 + 1{,}31 = 1{,}21$.
--- etape but="Comparer" ---
Toutes les pentes de $-0{,}30$ à $1{,}21$ sont dans les deux intervalles : aucune contradiction.
:::

:::carte ref=K20 kp=PROB-204.C2:intervalle titre="À toi : les deux bornes"
Le tableau ne se lit pas au nombre de magasins : cherche d'abord la bonne colonne.
:::

:::fichier nom=jardineries.csv ref=K21 kp=PROB-204.C2:intervalle titre="On rouvre le dossier : quarante magasins"
Exemple fictif. Dans ton tableur, `DROITEREG(y ; x ; VRAI ; VRAI)` donne la pente et, juste dessous, son erreur type. Autre chemin : `ERREUR.TYPE.XY(y ; x)` donne $s$, `SOMME.CARRES.ECARTS(x)` donne $S_{xx}$.
--- apres ---
De $0{,}26$ à $0{,}84$ : zéro est enfin dehors, et de loin. Les ateliers font bien monter la marge.
:::

:::manipuler modele=fonction famille=trinome ref=K22 kp=PROB-204.C2:erreur-type a=40 b=0 c=0 x=1 x_min=1 x_max=3 x_pas=0.1 niveau=300 nom_x="fois plus précis" nom_y=magasins sans=racines,delta,sommet,formule masquer=antecedent titre="Le prix de la précision"
Le directeur veut une pente « nettement plus précise ». En abscisse, par combien tu divises l'erreur type ; en hauteur, les magasins qu'il faut. Avance jusqu'à la limite de $300$.
--- apres ---
Deux fois plus précis, $160$ magasins. Trois fois, $360$. La précision se paie au carré : demande toujours si la décision en a besoin.
:::

:::recap refs=K15,K20 titre="Sans regarder"
:::

## Et si les ateliers ne faisaient rien ? {#S4}

:::predire ref=K23 kp=PROB-204.C2:p-valeur confiance=oui titre="L'avocat du diable"
« Vos ateliers ne servent à rien, dit la comptable. Ces cinq marges, les magasins les auraient faites de toute façon. Votre pente vient du tirage des budgets. »
--- apres ---
Son objection se vérifie sans loi ni formule : on redistribue les budgets de toutes les façons possibles, et on compte.
:::

:::carte ref=K24/1 kp=PROB-204.C2:p-valeur titre="À toi : rebattre les budgets"
Si la comptable a raison, le tirage au sort aurait pu placer les cinq marges de Nora dans n'importe quel ordre. Attention : deux magasins ont gagné $4$, deux ont gagné $5$.
:::

:::manipuler modele=loi famille=finie ref=K25 kp=PROB-204.C2:p-valeur valeurs=0,0.1,0.2,0.3,0.4,0.5,0.6,0.7 probas=4/30,4/30,2/30,6/30,4/30,6/30,2/30,2/30 seuil=0 seuil_min=0 seuil_max=0.7 seuil_pas=0.1 cote=droite sans=esperance,ecart_type masquer=cumul nom_x="pente, sans son signe" titre="Les trente pentes du hasard"
Voici les trente pentes possibles si les ateliers ne changent rien. Monte le seuil jusqu'à la pente de Nora : les bâtons colorés sont les répartitions qui font au moins aussi fort.
--- apres ---
Quatre sur trente, soit $13$ %. Le hasard fait aussi bien que Nora une fois sur sept ou huit. Même la plus belle pente possible, $0{,}7$, sortirait encore $2$ fois sur $30$.
:::

:::carte ref=K26 kp=PROB-204.C2:p-valeur lire=def-p-valeur titre="Ce nombre s'appelle une p-valeur"
La **p-valeur** est la probabilité, si le vrai coefficient était nul et si les hypothèses du modèle tiennent, d'obtenir une estimation au moins aussi éloignée de zéro. Le tableur la calcule autrement, à partir du rapport $t = \hat\beta_1 / \mathrm{ES}$. Pour Nora, il donne $12{,}4$ % : même idée, presque le même nombre.
:::

:::python kp=PROB-204.C2:p-valeur titre="Facultatif : la machine rebat les budgets"
```python
from itertools import permutations
marges = [2, 4, 5, 4, 5]
total = 0
loin = 0
for m in permutations(marges):
    s = 0  # dix fois la pente
    for i in range(5):
        s = s + (i - 2) * m[i]
    total = total + 1
    if abs(s) >= 6:
        loin = loin + 1
print(loin, total)
```
```sortie
16 120
```
--- apres ---
`permutations` échange aussi les marges égales : $120$ ordres au lieu de $30$, mais la même part. Avec douze magasins, il y aurait plus de $400$ millions d'ordres : on laisserait la machine en tirer quelques milliers au hasard.
:::

:::estompe ref=K27 kp=PROB-204.C2:p-valeur montrer=1 titre="Le dossier de quarante magasins"
Pente $0{,}549$, erreur type $0{,}142$. La comptable garde son hypothèse : vraie pente nulle.
--- etape but="Poser la question" ---
Si la vraie pente était nulle, à combien d'erreurs types de zéro serions-nous tombés ?
--- etape but="Mesurer l'éloignement" ---
$t = \dfrac{0{,}549}{0{,}142} \approx 3{,}9$ erreurs types.
--- etape but="Lire la p-valeur du tableur" ---
`LOI.STUDENT.BILATERALE(3,9 ; 38)` donne environ $0{,}0004$ : $4$ fois sur $10\,000$. L'objection ne tient plus.
:::

:::piege ref=K28 kp=PROB-204.C2:p-valeur confiance=oui titre="Le contresens le plus répandu"
--- apres ---
Un détecteur sonne chez $5$ % des gens honnêtes. S'il sonne pour toi, tu n'as pas pour autant $5$ % de chances d'être honnête. Même piège ici : « les données, si rien ne se passe » n'est pas « rien ne se passe, vu les données ».
:::

:::classer ref=K29 kp=PROB-204.C2:p-valeur titre="Significatif, le mot qui trompe"
Un résultat est dit **significatif** au seuil de $5$ % quand sa p-valeur est sous $0{,}05$. Autrement dit, quand zéro est hors de l'intervalle à $95$ %. Trie ces quatre résultats.
--- apres ---
$0{,}01$ peut être significatif et $6$ ne pas l'être. « Significatif » compare la pente à son propre tremblement : ce n'est pas une taille.
:::

:::recap refs=K24,K10 titre="Sans regarder"
:::

## Sûr n'est pas utile {#S5}

:::predire ref=K30 kp=PROB-204.C2:significatif-utile confiance=oui titre="Où va le prochain budget ?"
Troisième ouverture du dossier : cette fois, $300$ magasins. En parallèle, l'équipe a essayé la livraison à vélo dans douze autres. Tu ne peux continuer qu'une des deux actions.
--- apres ---
Les ateliers : un effet sûr et trop petit. La livraison : peut-être rien, peut-être trois fois la mise. « Non significatif » ne veut pas dire « sans effet » : cela veut dire qu'on ne sait pas encore.
:::

:::classer ref=K31 kp=PROB-204.C2:significatif-utile figure=cinq-actions titre="Le deuxième trait"
Pour un euro dépensé, la question du directeur n'est pas « plus que zéro ? », mais « plus d'un euro ? ». Juge chaque action avec son intervalle entier.
--- apres ---
La carte de fidélité est significative, et on ne sait pas si elle paie. La musique ne l'est pas, et on sait qu'elle ne paie pas. Le mot « significatif » n'a tranché aucune des deux.
:::

:::piege ref=K32 kp=PROB-204.C2:significatif-utile confiance=oui titre="« Grâce aux » ateliers ?"
--- apres ---
Si chaque gérant avait choisi son budget, les meilleurs magasins auraient pu prendre les plus gros : la pente mesurerait leur talent. Le tirage au sort rend les magasins comparables en moyenne. Une petite p-valeur, elle, ne dit rien de la cause.
:::

:::pont ref=K33 kp=PROB-204.C2:intervalle domaine=finance titre="Une très bonne année de bourse"
En 2025, SPY, un fonds qui suit le S&P 500, a gagné 17,72 % en dollars, dividendes compris. Est-ce que cela suffit à montrer que la hausse moyenne d'une séance n'est pas nulle ?
--- apres ---
De $-0{,}08$ à $0{,}23$ % : zéro est dedans. Le bruit d'une séance écrase sa moyenne. Voilà pourquoi une bonne année ne suffit pas à montrer le talent d'un gérant.
:::

:::pont ref=K34 kp=PROB-204.C2:significatif-utile domaine=info titre="Quatre millions de clics"
Les sites comparent deux versions d'une page en tirant au sort la version montrée à chaque visiteur. Ils ont l'échantillon dont tout statisticien rêve. C'est justement le piège.
--- apres ---
Avec assez de données, presque tout écart devient significatif, même celui qui ne vaut pas une heure de travail. Un grand échantillon rend sûr ; il ne rend pas important.
:::

:::carte ref=K35/1 kp=PROB-204.C2:significatif-utile titre="À toi : la facture"
Le directeur a lu « significatif » et veut des ateliers partout. Donne-lui un montant, puis le même dans l'hypothèse qui l'arrange le plus.
--- apres ---
Même la borne la plus favorable perd plus d'un million d'euros par semaine. Une réserve honnête : on n'a mesuré que la marge de la semaine, pas les clients qui reviendront.
:::

:::travail duree=15 titre="Réécris la note du directeur"
Il avait écrit : « Preuve faite : 1 € d'ateliers rapporte 60 centimes. » Remplace sa phrase par une note de cinq lignes au plus, fondée sur les $300$ magasins.
--- grille ---
- La note donne la pente et son intervalle, avec leur unité.
- Elle n'écrit pas « 95 % de chances que ».
- Elle compare l'intervalle à $0$, puis à $1$.
- Elle nomme une chose que le test n'a pas mesurée.
:::

## Comme en entretien {#S6}

:::carte ref=K36 kp=PROB-204.C2:p-valeur confiance=oui titre="À toi : combien de fausses victoires ?"
Une question d'entretien classique, en recherche comme en finance. Le réflexe est de répondre $5$ %.
--- apres ---
**À dire** : « Les $5$ % portent sur les actions sans effet, pas sur les résultats significatifs. Quand les bonnes idées sont rares, une bonne partie des succès annoncés sont faux. »
:::

:::carte ref=K37 kp=PROB-204.C2:erreur-type titre="À toi : le Nord et le Sud"
« Significatif au Nord, pas au Sud : l'effet n'existe qu'au Nord. » On te demande d'approuver.
--- apres ---
**À dire** : « Il faut tester la différence, pas comparer deux verdicts. L'écart vaut $0{,}64$ erreur type : ces données ne distinguent pas les deux régions. »
:::

:::carte ref=K38 kp=PROB-204.C2:erreur-type titre="À toi : « Faites-moi plus précis »"
Avant de promettre, compte. Puis souviens-toi que le nombre de magasins n'est pas le seul levier.
--- apres ---
**À dire** : « Par le nombre seul, il en faudrait plus que l'enseigne n'en possède. J'écarterais plutôt les budgets : on gagne en précision sans ajouter un magasin. »
:::

:::carte ref=K39 kp=PROB-204.C2:intervalle confiance=oui titre="À toi : combien d'années pour y croire ?"
Une très bonne année n'a pas suffi. Si la bourse gardait exactement ce rythme et ce bruit, combien de temps faudrait-il ?
--- apres ---
**À dire** : « Le gain cumulé grandit comme $n$, son bruit comme $\sqrt n$. Il faut donc des années pour séparer une moyenne du hasard, même quand elle est belle. »
:::
