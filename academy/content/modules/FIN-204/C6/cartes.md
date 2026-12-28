## Grand soleil, baromètre en chute {#S1}

:::mission ref=K01 kp=FIN-204.C6:diversification retour=S7 titre="À main levée"
Mardi, $9$ h, port de Lysmark. Sept personnes gèrent la retraite des marins, autour d'une table. « Tout va bien, prenons plus d'actions », dit le trésorier. Dehors, grand soleil. La doyenne regarde le baromètre au mur : il dégringole. La présidente se tourne vers toi. « Ton vote ? » Réponds au jugé, indique ta confiance.
--- apres ---
Tous les chiffres d'un même matin ne parlent pas du même moment. Trie-les d'abord : ceux qui annoncent, ceux qui constatent. Puis compare ce que coûterait l'erreur de chaque côté.
:::

:::predire ref=K02 kp=FIN-204.C6:indicateurs confiance=oui titre="Trois dates dans le registre"
La doyenne ouvre le vieux registre du port. Il y a des années, la même table avait fêté un chômage au plus bas. Regarde ce que l'on produisait ce jour-là.
--- apres ---
On débouchait les bouteilles, et la baisse avait déjà commencé. Les commandes, elles, avaient prévenu dès mars. Un chiffre a une **date**, même quand il sort ce matin.
:::

:::carte ref=K03 kp=FIN-204.C6:indicateurs lire=def-indicateurs figure=trois-temps titre="Demain, aujourd'hui, hier"
Un indicateur **avancé** se retourne avant la production. Un indicateur **coïncident** bouge avec elle. Un indicateur **retardé** se retourne après. Derrière chacun, il y a une décision : commander, produire, licencier. Le coup de froid passe de l'une à l'autre. Remets-le dans l'ordre.
:::

:::classer ref=K04 kp=FIN-204.C6:indicateurs titre="Cinq chiffres sur la table"
La secrétaire distribue cinq feuilles. Aucune ne dit si elle parle d'hier ou de demain. À toi.
--- apres ---
Le classement vaut « d'ordinaire ». Un permis accordé peut rester dans un tiroir, et la bourse a déjà annoncé des tempêtes qui ne sont pas venues. **Avancé** ne veut pas dire **sûr**.
:::

:::pont ref=K05 kp=FIN-204.C6:indicateurs domaine=physique titre="Les vagues après le vent"
La doyenne montre la jetée. « Le vent est tombé cette nuit. Regarde la mer. » L'eau a stocké l'énergie du vent ; elle la rend lentement, longtemps après.
--- apres ---
Un marin ne juge pas le vent d'aujourd'hui à la hauteur des vagues. Avec un baromètre en chute et une mer encore plate, il rentre les voiles. Le comité, lui, regarde la mer plate.
:::

:::carte ref=K06 kp=FIN-204.C6:indicateurs lire=def-enquete titre="Demander à ceux qui achètent"
Dans une usine, une personne sait tout avant les autres : celle qui commande les matières. Chaque mois, on demande à des centaines de **directeurs d'achat** si cela va mieux, pareil ou moins bien. Leurs réponses font un indice, le ***PMI*** (*purchasing managers' index*). Il sort bien avant le PIB. Calcules-en un.
:::

:::piege ref=K07 kp=FIN-204.C6:indicateurs confiance=oui titre="Six points de moins"
Le trésorier blêmit devant son écran : « $58$, puis $52$ ! L'industrie s'effondre. » Il passe d'un excès à l'autre.
--- apres ---
Deux questions, et il les faut toutes les deux. De quel côté de $50$ ? Cela dit si l'on avance. Dans quel sens depuis un mois ? Cela dit si l'on ralentit. Une voiture qui freine roule encore.
:::

## Le sommet ne se voit que de dos {#S2}

:::predire ref=K08 kp=FIN-204.C6:phases confiance=oui titre="Le trésorier entoure un chiffre"
Puisqu'il existe un avant et un après, il doit exister un **sommet**. Le trésorier croit l'avoir trouvé.
--- apres ---
En montagne avec du brouillard, on ne sait qu'on a passé le sommet qu'après avoir descendu un moment. Aux États-Unis, un comité d'économistes nomme les sommets et les creux. Il le fait des mois après, exprès.
:::

:::carte ref=K09 kp=FIN-204.C6:phases lire=def-phases figure=cycle titre="Quatre mots pour une vague"
L'activité monte : **expansion**. Elle atteint un **sommet**, puis recule nettement, dans beaucoup de secteurs et pendant des mois : c'est une **récession**. Elle touche un **creux**, et repart. Le tout est un **cycle**. Aucun cycle n'a la durée du précédent. Voici une suite plus longue : mesure la descente.
:::

:::piege ref=K10 kp=FIN-204.C6:phases confiance=oui titre="La règle du journal"
Deux pays, et une règle que tu liras partout : « deux trimestres de recul de suite, c'est une récession ». Applique-la à la lettre.
--- apres ---
La règle condamne le pays qui trébuche et acquitte celui qui tombe. Elle est commode, rapide, et ce n'est qu'un **usage**. En entretien, cite-la, puis demande : quelle profondeur, quelle durée, combien de secteurs ?
:::

:::python kp=FIN-204.C6:phases titre="Reparti, mais pas revenu"
```python
# PIB réel, un trimestre par tour
sommet = 100
for pib in [102.2, 101.7, 100.6, 101.1, 102.4]:
    sommet = max(sommet, pib)
    print(pib, pib < sommet)
```
```sortie
102.2 False
101.7 True
100.6 True
101.1 True
102.4 False
```
--- apres ---
`max` garde le plus grand des deux. À $101{,}1$, la production **repart** : l'expansion a commencé. Pourtant elle est encore sous l'ancien sommet. « Ça repart » et « on a tout rattrapé » sont deux dates différentes, et les journaux les confondent.
:::

:::recap refs=K06,K09 kp=FIN-204.C6:phases titre="Sans regarder"
:::

## La courbe à l'envers {#S3}

:::predire ref=K11 kp=FIN-204.C6:pente-courbe confiance=oui titre="Le prêteur qui accepte moins"
Reste la ligne étrange du matin : prêter **dix** ans à l'État rapporte moins que prêter **deux** ans. Les assureurs font pourtant la queue pour les dix ans. Pourquoi ?
--- apres ---
Il renonce à $0{,}4$ point tout de suite pour ne pas se retrouver, dans deux ans, avec des taux au plancher. Des milliers de prêteurs parient donc que la banque centrale va **baisser** ses taux. Et quand les baisse-t-elle ? Le plus souvent, quand l'activité faiblit.
:::

:::estompe ref=K12 kp=FIN-204.C6:pente-courbe montrer=1 parties=b,c titre="Refais le calcul du marché"
Tu l'as vu avec les banques centrales : un taux long ressemble à la moyenne des taux courts attendus. Le marché attend ici cinq années de baisse. La somme est faite, termine.
--- etape but="Additionner les cinq années" ---
$3{,}4 + 2{,}8 + 2{,}4 + 2{,}2 + 2{,}2 = 13$ %.
--- etape but="Diviser par le nombre d'années" ---
$13 / 5 = 2{,}6$ %.
--- etape but="Comparer au taux à un an" ---
$2{,}6 - 3{,}4 = -0{,}8$ point.
:::

:::carte ref=K13 kp=FIN-204.C6:pente-courbe lire=def-pente titre="Un seul nombre pour toute la courbe"
La **pente** est le taux à dix ans moins le taux à deux ans, en points. D'habitude elle est positive : on se fait payer l'attente. Quand elle devient négative, la courbe est **inversée** : le marché attend des baisses de taux. À toi d'en mesurer une.
:::

:::piege ref=K14 kp=FIN-204.C6:pente-courbe confiance=oui titre="Sept fois sur dix"
« La courbe est inversée, donc récession. Quand, exactement ? » demande la présidente, le stylo levé.
--- apres ---
Un bon signal n'est pas une horloge. Au-delà des trois fausses alertes, attendre $22$ mois au lieu de $6$ change tout pour celui qui a déjà vendu. Et ces dix cas viennent d'un seul pays.
:::

## Quatre météos {#S4}

:::predire ref=K15 kp=FIN-204.C6:quatre-regimes confiance=oui titre="Le bon élève et le cancre"
Le comité tient sa prévision : l'activité va ralentir. Mais qu'est-ce que cela fait à une bourse ? Avant de répondre, compare un pays qui grandit et un pays qui recule.
--- apres ---
Tu connais ce réflexe depuis les annonces de PIB : le marché avait déjà payé l'attendu. Il ne réagit qu'à l'**écart**. Un pays en recul peut offrir une bonne surprise, et un champion une mauvaise.
:::

:::carte ref=K16 kp=FIN-204.C6:quatre-regimes lire=def-regimes figure=quatre-regimes titre="Deux questions, quatre cases"
Croissance : plus haut ou plus bas que l'attendu ? Inflation : pareil. Quatre combinaisons, quatre **régimes**. Le pire a un nom fabriqué avec deux mots : **stagflation**, stagnation et inflation. Faute d'attendu, on compare à l'année d'avant. Range un premier pays.
:::

:::classer ref=K17 kp=FIN-204.C6:quatre-regimes titre="Quatre bulletins météo"
Quatre pays, quatre dépêches. Lysmark est la dernière.
--- apres ---
Voilà la case du jour : à Lysmark, on attend un **ralentissement sans inflation**. C'est un temps précis, et il ne traite pas tous les placements de la même façon.
:::

:::piege ref=K18 kp=FIN-204.C6:quatre-regimes confiance=oui titre="Six pour cent d'inflation"
Dans ce pays, le pain augmente encore tous les mois. Range-le quand même.
--- apres ---
Aux caisses des magasins, personne ne se sent « sans inflation ». Un prêteur qui craignait encore $9$ %, lui, respire. La case dit **où l'on va**, pas où l'on est.
:::

## Que met-on dans la cale ? {#S5}

:::predire ref=K19 kp=FIN-204.C6:actifs-regimes confiance=oui titre="Le temps où tout prend l'eau"
« Nos obligations nous protègent toujours », affirme le trésorier. La doyenne secoue la tête : elle a connu un hiver où tout coulait à la fois. Lequel ?
--- apres ---
Une obligation d'État protège contre un temps précis, celui où les taux **baissent**. Reste à mesurer combien elle rapporte ce jour-là. C'est la première force du tableau.
:::

:::carte ref=K35 kp=FIN-204.C6:actifs-regimes lire=def-deux-forces titre="Deux forces à suivre"
Une obligation d'État n'écoute que les **taux** : ils baissent, son prix monte d'environ la duration multipliée par la baisse. Une action écoute deux forces : ses **bénéfices**, qui suivent la croissance, et les taux qui les actualisent. Commence par la plus simple.
:::

:::estompe ref=K20 kp=FIN-204.C6:actifs-regimes montrer=1 parties=b,c titre="Une action sous trois ciels"
L'action, maintenant. Les deux forces tirent parfois dans des sens opposés. La surchauffe est faite : la croissance y gagne. Trouve les deux mauvais temps.
--- etape but="Surchauffe" ---
$6 / (0{,}10 - 0{,}055) \approx 133$ € : plus que les $120$ € de départ.
--- etape but="Stagflation" ---
$6 / (0{,}10 - 0{,}025) = 80$ € : les deux forces frappent ensemble.
--- etape but="Ralentissement" ---
$6 / (0{,}085 - 0{,}025) = 100$ € : les taux amortissent un peu.
:::

:::carte ref=K21 kp=FIN-204.C6:actifs-regimes lire=prop-tableau figure=tableau-regimes titre="Le tableau de la présidente"
La secrétaire punaise ce tableau au mur. Ces nombres sont **inventés** pour le comité : c'est un scénario par temps, pas une prévision. Ce qui se retient, ce sont les **sens**. Regarde de quel côté part chaque barre.
:::

:::classer ref=K22 kp=FIN-204.C6:actifs-regimes titre="Quatre écrans, un seul matin"
Le téléphone sonne : les chiffres de Lysmark viennent de tomber. Suis le canal que donne chaque ligne, et lui seul.
--- apres ---
Un même matin, une ligne monte, deux baissent, et la dernière reste ouverte. « On ne peut pas savoir » est une réponse de professionnel, à condition de dire **ce qui manque**.
:::

:::piege ref=K23 kp=FIN-204.C6:actifs-regimes confiance=oui titre="Une règle née un 31 décembre"
Cette fois, les nombres sont réels. Ton collègue a trouvé une loi, et il a même un exemple.
--- apres ---
Un seul épisode raconte une histoire. Pour une règle, il faut un **mécanisme**, puis beaucoup de cas, puis un cas qui aurait pu la démolir. Le tableau du comité a un mécanisme. Il n'a pas de garantie.
:::

:::recap refs=K13,P4,K35 kp=FIN-204.C6:quatre-regimes titre="Sans regarder"
:::

## Combien peut-on perdre ? {#S6}

:::predire ref=K24 kp=FIN-204.C6:diversification confiance=oui titre="La prudence a un angle mort"
Tout est sur la table : le temps, et ce qu'il fait à chaque actif. Il manque le mélange. Une caisse voisine a déjà choisi : moins d'actions. Est-elle à l'abri partout ?
--- apres ---
Réduire les actions protège de la baisse **des actions**. Quand l'autre actif tombe en même temps, on change de chaise sur le même bateau.
:::

:::exemple ref=K25 kp=FIN-204.C6:diversification pourquoi_apres=3 titre="La caisse d'aujourd'hui, ligne par ligne"
Exemple fictif. $60$ % d'actions, $40$ % d'obligations d'État. Vient un ralentissement : actions $-15$ %, obligations $+10$ %. Que devient la caisse ?
--- etape but="Peser les actions" ---
$0{,}60 \times (-15) = -9$ points.
--- etape but="Peser les obligations" ---
$0{,}40 \times 10 = 4$ points.
--- etape but="Additionner" ---
$-9 + 4 = -5$ %.
:::

:::estompe ref=K26 kp=FIN-204.C6:diversification montrer=1 parties=b,c,d titre="La proposition du trésorier, chiffrée"
Voici le calcul qui manquait ce matin. Même temps, mais avec les poids du trésorier : $80$ et $20$. La première ligne est faite. Finis, et traduis en millions d'euros (M€).
--- etape but="Les actions" ---
$0{,}80 \times (-15) = -12$ points.
--- etape but="Les obligations" ---
$0{,}20 \times 10 = 2$ points.
--- etape but="La caisse" ---
$-12 + 2 = -10$ %.
--- etape but="L'écart, en euros" ---
$(10 - 5)$ % de $500$ M€, soit $25$ M€.
:::

:::manipuler ref=K27 kp=FIN-204.C6:diversification modele=fonction famille=affine m=-0.25 p=10 x=0 x_min=0 x_max=100 x_pas=5 niveau=-2.5 compare=affine compare_m=-0.04 compare_p=-8 nom_a=ralentissement nom_b=stagflation nom_x="part des actions" nom_y="résultat de l'année" unite_x=% unite_y=% sans=racines,formule masquer=antecedent,compare titre="Le curseur du comité"
Un armateur se lève : « Moi, je veux un plafond, pas un avis. » Augmente la part d'actions : la courbe trace le résultat par temps de ralentissement. Où coupe-t-elle la ligne pointillée, la perte admise ? La stagflation, elle, attend cachée.
--- apres ---
La droite en tirets vient d'apparaître : presque plate, et sous zéro d'un bout à l'autre. En stagflation, même **sans une seule action**, cette caisse perd $8$ %. Aucun réglage du curseur ne la sauve. Il lui faut un troisième actif.
:::

:::piege ref=K28 kp=FIN-204.C6:diversification confiance=oui titre="Trois cents lignes"
Un vendeur de fonds attend dans le couloir. Sa plaquette est superbe.
--- apres ---
Trois cents bateaux dans le même port ne protègent pas de la tempête. Compte les **raisons** de perdre, pas les lignes.
:::

:::carte ref=K29 kp=FIN-204.C6:diversification lire=def-diversification titre="Un troisième actif dans la cale"
**Diversifier**, c'est réunir des actifs qui ne perdent pas pour la même raison. Les matières premières tendent à monter quand l'inflation surprend : elles aident en stagflation. Il y a un prix à payer ailleurs. Calcule ce que ce mélange donne, puis compare aux $-5$ % du $60/40$ au ralentissement.
:::

:::travail duree=15 titre="Cinq lignes avant le vote"
La présidente te donne une feuille. « Convaincs le trésorier sans l'humilier. » Écris cinq lignes : contre le passage à $80/20$, ou pour, si tu sais le défendre.
--- grille ---
- J'ai cité au moins deux indicateurs avancés, avec leur chiffre.
- J'ai dit pourquoi le chômage bas ne prouve rien pour la suite.
- J'ai donné la perte des deux mélanges au ralentissement, en % et en millions d'euros.
- J'ai écrit une phrase sur ce que je ne sais pas : la date, ou l'autre temps possible.
- J'ai indiqué un chiffre qui me ferait changer d'avis.
--- apres ---
« $25$ millions de plus à perdre si ce temps vient, et je ne sais pas quand il viendra. » Une phrase, un nombre, une limite. Le trésorier peut discuter le nombre ; il ne peut plus dire que tout va bien.
:::

:::recap refs=P1,K27,K29 kp=FIN-204.C6:diversification titre="Sans regarder"
:::

## Comme en entretien {#S7}

:::predire ref=K30 kp=FIN-204.C6:phases confiance=oui titre="« Où en est ce pays ? »"
Le recruteur pose quatre chiffres sur la table et se tait. Trie avant de parler.
--- apres ---
Il attend rarement la bonne case. Il écoute si tu sais **quels chiffres regarder d'abord**, et si tu oses dire lequel te ferait changer d'avis.
:::

:::predire ref=K31 kp=FIN-204.C6:actifs-regimes confiance=oui titre="Le film à l'envers"
Voici les prix d'hier. « Racontez-moi la nouvelle que je n'ai pas lue. »
--- apres ---
Remonter des prix à la cause, c'est la question du matin dans une salle de marché. La règle : une histoire doit expliquer **les trois** mouvements, sinon on en cherche une autre.
:::

:::predire ref=K32 kp=FIN-204.C6:indicateurs confiance=oui titre="« Les marchés sont fous »"
Il sourit en le disant. C'est une perche, ou un piège.
--- apres ---
La houle est encore forte, et le baromètre remonte. Tu as déjà vu ces deux instruments dire deux choses vraies le même matin.
:::

:::estompe ref=K33 kp=FIN-204.C6:pente-courbe montrer=1 parties=b,c,d titre="« Alors, on vend tout ? »"
Le recruteur te tend dix cas d'archives. Il ne veut pas d'une opinion sur la courbe inversée, il veut son **prix**. La première ligne est faite.
--- etape but="Les sept cas où la baisse est venue" ---
$1{,}12 \times 0{,}85 = 0{,}952$ : $-4{,}8$ %.
--- etape but="Les trois fausses alertes" ---
$1{,}12 \times 1{,}09 \approx 1{,}221$ : $+22{,}1$ %.
--- etape but="Peser par le nombre de cas" ---
$(7 \times (-4{,}8) + 3 \times 22{,}1) / 10 \approx 3{,}3$ %.
--- etape but="Décider" ---
$3{,}3$ % contre $6{,}1$ % sans risque, avec trois cas sur dix où sortir coûte cher.
:::

:::predire ref=K34 kp=FIN-204.C6:diversification confiance=oui titre="Le client qui a peur du pire"
Dernière question. Le recruteur a gardé le mauvais temps pour la fin. Souviens-toi de la droite presque plate.
--- apres ---
Une réponse qui se retient tient en deux temps : le nombre demandé, puis la limite que personne n'avait demandée. Ce matin, on te demandait un vote. Tu rends un plafond, un plancher, et ce qu'il faudrait pour faire mieux.
:::
