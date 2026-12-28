## Un chiffre que l'on peut prévoir {#S1}

:::mission ref=K01 kp=FIN-204.C2:glissement retour=S6 titre="Avant l'institut"
Mardi, $8$ h. L'inflation de Brumel vient de sortir. La gérante de la réserve d'une mutuelle repose le journal. « Celui-là, tout le monde l'a lu. Donne-moi plutôt **celui du mois prochain**. » Elle est sérieuse. Réponds au jugé et indique ta confiance.
--- apres ---
Le chiffre va perdre presque deux points, et les prix n'auront pas cessé de monter. Ne compte pas t'enrichir avec : tous les professionnels font ce calcul. Ce qui les surprendrait, c'est que l'institut publie autre chose.
:::

:::predire ref=K02 kp=FIN-204.C2:glissement confiance=oui titre="Un mois de plus"
Une fois par mois, un chiffre tombe : l'inflation « sur un an ». Le voici en janvier. Que devient-il quand on tourne la page du calendrier ?
--- apres ---
Quand le mois change, il change **des deux côtés**. On surveille l'indice d'aujourd'hui, et l'on oublie que celui d'il y a un an vient de bouger aussi.
:::

:::carte ref=K03 kp=FIN-204.C2:glissement lire=def-glissement figure=marche-energie titre="Deux bouts qui avancent ensemble"
L'inflation sur un an compare un mois au **même mois** de l'année passée : c'est le **glissement annuel**. Le mois suivant, les deux bouts avancent d'un cran. Si le bout ancien saute une marche, le chiffre tombe, même quand les prix montent. On dit : **effet de base**.
:::

:::manipuler ref=K04 kp=FIN-204.C2:glissement modele=fonction famille=affine m=1.05 p=5 x=0 x_min=0 x_max=4 x_pas=0.5 niveau=7.1 nom_x="hausse du mois" nom_y="inflation sur un an" unite_x=% unite_y=% sans=racines,formule masquer=antecedent trace=complet titre="Combien pour rester à 7,1 % ?"
L'an dernier, l'énergie a fait bondir l'indice d'un coup. Choisis une hausse des prix pour le mois qui vient, et lis l'inflation sur un an qui sera publiée.
--- apres ---
Pour garder le même chiffre, il faudrait **refaire** le bond de l'an dernier. Une hausse ordinaire, et l'inflation recule déjà.
:::

:::exemple ref=K05 kp=FIN-204.C2:glissement pourquoi_apres=3 titre="Prévoir en trois gestes"
Exemple fictif. L'indice vaut $131{,}0$, soit $6{,}0$ % de plus qu'un an plus tôt ($123{,}6$). Les prix montent de $0{,}4$ % par mois. L'an dernier, l'indice du mois suivant valait déjà $126{,}0$.
--- etape but="Avancer le bout neuf" ---
$131{,}0 \times 1{,}004 \approx 131{,}5$.
--- etape but="Avancer le bout ancien" ---
On quitte $123{,}6$ pour $126{,}0$.
--- etape but="Diviser" ---
$131{,}5 / 126{,}0 \approx 1{,}044$ : l'inflation sur un an sera de $4{,}4$ %.
:::

:::piege ref=K06 kp=FIN-204.C2:glissement confiance=oui titre="Deux journaux, un pays"
Même pays, même année. Un journal annonce presque le double de l'autre, et tous deux citent l'institut.
--- apres ---
L'un regarde la dernière marche, l'autre la hauteur moyenne de l'escalier. En France, les $5{,}2$ % de 2022 et les $0{,}9$ % de 2025 sont des **moyennes d'année**. Avant de comparer deux inflations, demande laquelle des deux on te donne.
:::

## Ce que cache la moyenne {#S2}

:::predire ref=K08 kp=FIN-204.C2:indice-prix confiance=oui titre="La moyenne qui ne tombe pas juste"
Quatre rayons, quatre hausses, et un chiffre officiel qui ne ressemble pas à leur moyenne.
--- apres ---
Personne ne remplit son panier avec un quart de chaque rayon. L'institut ne compte pas les prix, il les **pèse**.
:::

:::carte ref=K09 kp=FIN-204.C2:indice-prix lire=def-indice figure=panier-pese titre="Un panier qui a des poids"
Le **poids** d'un rayon est sa part dans les dépenses des ménages. Poids multiplié par hausse : c'est sa **contribution**, en points. Les contributions s'ajoutent et donnent l'inflation. En France, l'indice de l'Insee est l'**IPC** ; la Banque centrale européenne suit un cousin, l'**IPCH**, au panier un peu différent.
:::

:::estompe ref=K10 kp=FIN-204.C2:indice-prix montrer=1 parties=b,c,d titre="Le ticket de caisse d'un pays"
Les quatre hausses de tout à l'heure, cette fois avec leurs poids. La première ligne est faite. Termine le ticket.
--- etape but="L'alimentation" ---
$0{,}20 \times 6 = 1{,}2$ point.
--- etape but="L'énergie" ---
$0{,}10 \times 15 = 1{,}5$ point, pour un dixième du panier.
--- etape but="Services et biens manufacturés" ---
$0{,}45 \times 3 + 0{,}25 \times 1 = 1{,}6$ point, pour les sept dixièmes.
--- etape but="Le total" ---
$1{,}2 + 1{,}5 + 1{,}6 = 4{,}3$ %.
:::

:::piege ref=K11 kp=FIN-204.C2:indice-prix confiance=oui titre="« Votre chiffre est faux »"
Une étudiante paie les mêmes prix que tout le monde. Elle jure pourtant que l'inflation officielle n'a rien à voir avec sa vie.
--- apres ---
Elle a raison pour elle, l'institut a raison pour le pays : ils ne pèsent pas le même panier. Entre $4{,}3$ et $6{,}65$ %, pas un prix ne diffère. Seuls les poids changent.
:::

:::predire ref=K12 kp=FIN-204.C2:sous-jacente confiance=oui titre="Même chiffre, même avenir ?"
Deux pays, le même gros titre. Tu dois pourtant parier sur l'un des deux.
--- apres ---
Un chiffre ne dit pas d'où il vient. Il manque un second thermomètre, qui ne s'affole pas quand l'énergie saute. Les professionnels en ont un, et ils l'attendent souvent davantage que le premier.
:::

:::carte ref=K13 kp=FIN-204.C2:sous-jacente lire=def-sous-jacente titre="Le second thermomètre"
L'**inflation sous-jacente** (*core inflation*) retire du panier ce qui saute : en général l'énergie et l'alimentation. La liste exacte varie d'un institut à l'autre. On prend la hausse moyenne de ce qui **reste**. Elle aide à deviner la suite, quand les à-coups seront passés.
:::

:::piege ref=K14 kp=FIN-204.C2:sous-jacente confiance=oui titre="Une lettre à un retraité"
Le collègue vient de découvrir la sous-jacente. Il en est si content qu'il la met dans son courrier.
--- apres ---
Deux chiffres, deux questions. Combien cela a-t-il coûté ? Le premier. Est-ce parti pour durer ? Le second.
:::

:::recap refs=K07,K09 kp=FIN-204.C2:indice-prix titre="Un loyer et une facture"
:::

## Ce que gagne vraiment l'épargnant {#S3}

:::predire ref=K15 kp=FIN-204.C2:taux-reel confiance=oui titre="Compter en paniers"
« La réserve est placée à $3$ %, elle travaille », se félicite le trésorier. La gérante de Brumel, elle, ne compte pas en euros.
--- apres ---
Trois euros de plus, et moins de paniers. Un placement se juge à ce qu'il permet d'**acheter**. Ce gain, ou cette perte, en paniers porte un nom : le **taux réel**.
:::

:::carte ref=K16 kp=FIN-204.C2:taux-reel lire=prop-fisher titre="La formule, avec des paniers"
Avec les obligations, on t'avait donné la formule du taux réel. Voici de quoi la **démontrer**, avec des paniers et une seule division. Les cinq étapes sont là, dans le désordre.
:::

:::carte ref=K17 kp=FIN-204.C2:taux-reel lire=def-taux-reel titre="Nominal et réel"
Le taux du contrat, $i$, est **nominal**. Le taux **réel** $r$ compte en paniers : $1+r = \frac{1+i}{1+\pi}$, où $\pi$ est l'inflation. Dans l'introduction aux marchés, $r$ était un rendement quelconque ; ici, c'est ce taux. De tête, $i - \pi$ donne une idée quand les deux sont petits.
:::

:::piege ref=K18 kp=FIN-204.C2:taux-reel confiance=oui titre="Le compte à 40 %"
Un ami revient d'un pays où les prix s'emballent. « Mon compte là-bas rapportait $40$ %. J'aurais dû y laisser tout mon argent. »
--- apres ---
La soustraction oublie le petit produit $r\pi$. À $2$ ou $3$ %, personne ne le voit. À $60$ %, il pèse plus de sept points.
:::

:::python kp=FIN-204.C2:taux-reel titre="Un placement, trois inflations"
```python
# un panier au départ, combien à la fin ?
taux = 3
for prix in [5, 2, 3]:
    fin = (100 + taux) / (100 + prix)
    print(prix, fin > 1)
```
```sortie
5 False
2 True
3 False
```
--- apres ---
Le contrat n'a pas changé d'une ligne à l'autre, le gain si. Et à $3$ contre $3$, on retrouve exactement son panier : `1 > 1` est faux.
:::

:::carte ref=K19 kp=FIN-204.C2:taux-reel lire=def-ex-ante titre="Avant et après coup"
À la signature, on ne connaît que l'inflation **attendue** : elle donne le taux réel ***ex ante***, avant coup. À la fin, on connaît l'inflation **constatée** : elle donne le taux réel ***ex post***, après coup. Entre les deux, il y a une surprise. Une surprise fait un gagnant et un perdant.
:::

:::pont ref=K20 kp=FIN-204.C2:sous-jacente domaine=physique titre="Une masse tombe de la règle"
On équilibre une règle sur un doigt. Puis une masse s'en va, et tout bascule. Où remettre le doigt ?
--- apres ---
Retirer l'énergie du panier, c'est retirer une masse de la règle. Dans les deux cas, on divise par ce qui **reste**. Centre de gravité et inflation sous-jacente : la même moyenne pesée, l'une en grammes, l'autre en parts de budget.
:::

## D'où vient la hausse, et qui travaille {#S4}

:::predire ref=K21 kp=FIN-204.C2:causes confiance=oui titre="Le prix des tomates a doublé"
Une nuit de gel, et au marché on ne parle que de cela : « l'inflation repart ! »
--- apres ---
Un prix qui change de niveau, c'est une marche, pas une pente. Pour que l'inflation dure, il faut que les prix **continuent** de monter, et presque tous. Il faut un moteur.
:::

:::classer ref=K22 kp=FIN-204.C2:causes titre="Trois moteurs"
La **demande** : on veut acheter plus que le pays ne peut produire. Les **coûts** : produire devient plus cher. Les **anticipations** : chacun relève ses prix parce qu'il s'attend à la hausse des autres.
--- apres ---
Le troisième moteur tourne sans carburant : il suffit que chacun y croie. Garde-le en tête, c'est lui qui fera bouger la courbe, plus loin.
:::

:::piege ref=K23 kp=FIN-204.C2:causes confiance=oui titre="L'éditorialiste et le verrier"
L'inflation triple en un an. Chacun a son explication, et celle du journal tient en cinq mots.
--- apres ---
Prix en hausse, production en baisse : le pire mélange pour une banque centrale. Freiner les prix, ou soutenir l'activité ? C'est elle qui tranchera, au prochain chapitre.
:::

:::predire ref=K24 kp=FIN-204.C2:chomage confiance=oui titre="Une bonne nouvelle ?"
Cette année-là, rien n'a bougé dans les usines ni dans les bureaux de Brumel. Le moral, si.
--- apres ---
Le taux peut baisser parce que des gens trouvent un emploi, ou parce qu'ils renoncent à en chercher un. Le chiffre, seul, ne dit pas lequel des deux.
:::

:::carte ref=K25 kp=FIN-204.C2:chomage lire=def-chomage figure=population-active titre="Qui compte, et parmi qui"
Un **chômeur**, pour la statistique : sans emploi, disponible, **et** qui en cherche un. Personnes en emploi et chômeurs forment la **population active**. Le taux de chômage est la part des chômeurs dans la population active. Écoliers, retraités, découragés : ils sont **inactifs**, hors du calcul.
:::

:::estompe ref=K26 kp=FIN-204.C2:chomage montrer=1 parties=b,c titre="Le moral baisse, puis remonte"
Deux années à Brumel. Avant de calculer, parie : laquelle est la bonne ?
--- etape but="La population active" ---
$4\,650 + 290 = 4\,940$ milliers : les découragés n'y sont plus.
--- etape but="Le taux, l'année du découragement" ---
$290 / 4\,940 \approx 5{,}9$ %.
--- etape but="Le taux, l'année de l'espoir" ---
$390 / 5\,070 \approx 7{,}7$ %.
--- apres ---
Le taux a baissé l'année où l'on a renoncé, et monté l'année où l'on a embauché. Devant un taux de chômage, demande : et le nombre d'emplois ?
:::

:::recap refs=K17,K03 kp=FIN-204.C2:taux-reel titre="Sans regarder"
:::

## La courbe qui bouge {#S5}

:::predire ref=K27 kp=FIN-204.C2:phillips confiance=oui titre="Deux serveurs introuvables"
Dans cette ville, presque tout le monde a un emploi. Un restaurant cherche deux serveurs depuis trois mois. Que lit-on, un peu plus tard, sur la carte ?
--- apres ---
Un économiste, Phillips, a repéré ce lien dans un siècle de salaires britanniques : quand le chômage est bas, les salaires accélèrent. La **relation de Phillips** porte son nom.
:::

:::carte ref=K28 kp=FIN-204.C2:phillips lire=def-phillips titre="La chaîne en une droite"
Pour un pays donné : $\pi = \pi^a - 0{,}5\,(u - 7)$. $\pi^a$ est l'inflation **attendue**, $u$ le taux de chômage. À $7$ % de chômage, on obtient ce que l'on attendait. On attend $2$ % et le chômage est de $9$ % ? $2 - 0{,}5 \times 2 = 1$ %.
:::

:::manipuler ref=K29 kp=FIN-204.C2:phillips modele=fonction famille=affine m=-0.5 p=5.5 p_min=5.5 p_max=8.5 p_pas=0.5 x=5 x_min=3 x_max=15 x_pas=1 niveau=2 compare=affine compare_m=-0.5 compare_p=5.5 nom_a="aujourd'hui" nom_b="avant le choc" nom_x="taux de chômage" nom_y=inflation unite_x=% unite_y=% sans=racines,formule masquer=antecedent lettre=u trace=complet titre="Le prix d'une mauvaise habitude"
Avant le choc, on attendait $2$ % d'inflation : c'est la droite de départ. Depuis, on en attend $5$ : monte la droite de **trois points**, puis cherche le chômage qui ramène l'inflation à $2$ %.
--- apres ---
Six points de chômage en plus, pour le même résultat. Ils ne viennent ni du gaz ni des usines. Ils viennent de ce que les gens **s'attendent** à voir.
:::

:::piege ref=K30 kp=FIN-204.C2:phillips confiance=oui titre="Le marché du ministre"
« Un point et demi d'inflation en plus, trois points de chômage en moins. Je signe. » Le ministre a la droite de Brumel sous les yeux.
--- apres ---
Il a lu un menu, où chaque plat garderait son prix. Mais on s'habitue à l'inflation passée, et la droite monte chaque année. Pour garder ce chômage, il faut **surprendre** les gens tous les ans, un peu plus fort.
:::

:::carte ref=K31 kp=FIN-204.C2:phillips figure=phillips-points titre="La relation est-elle morte ?"
Un commentateur relie deux points et triomphe : « Plus de chômage, plus d'inflation. Votre relation est morte. » La droite de l'année $1$ est tracée. Fais un calcul **avant** de lui répondre.
:::

:::classer ref=K32 kp=FIN-204.C2:sous-jacente titre="Un chiffre, trois écrans"
Obligations, actions, monnaies : trois écrans dans la salle. Le chiffre tombe, plus haut que prévu. À chaque fois, suis le chemin indiqué, et lui seul.
--- apres ---
En entretien, nomme le **chemin** avant le sens : « par les taux, le prix tend à baisser ». Et garde le « tend à » : un marché réagit aussi à tout le reste.
:::

:::recap refs=K25,K33 kp=FIN-204.C2:chomage titre="Un taux et un bocal"
:::

## Comme en entretien {#S6}

:::carte ref=K34 kp=FIN-204.C2:glissement titre="Trois pour cent par mois"
Pas de tableur, et trois secondes avant la relance. Annonce d'abord un ordre de grandeur, puis affine.
:::

:::carte ref=K35 kp=FIN-204.C2:taux-reel titre="Ton augmentation"
Le recruteur sourit : « Négociez avec moi. » Il te donne trois nombres, pose son stylo, et se tait.
:::

:::piege ref=K36 kp=FIN-204.C2:sous-jacente confiance=oui titre="Retour à la normale"
L'inflation est revenue à $2$ %. Un client t'appelle, soulagé. Tu as un second chiffre sous les yeux.
:::

:::carte ref=K37 kp=FIN-204.C2:phillips titre="Bonne nouvelle, mauvaise séance"
La question adore les gens pressés. Construis un chemin en trois pas, puis dis ce qui te ferait **changer d'avis**.
:::

:::carte ref=K38 kp=FIN-204.C2:glissement titre="Dans douze mois"
Dernière question. Elle ressemble à celle de la gérante, au début du chapitre. Méfie-toi de la ressemblance.
:::
