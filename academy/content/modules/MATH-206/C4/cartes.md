## La voile trop grande {#S1}

:::mission ref=K01 kp=MATH-206.C4:produit retour=S7 titre="La voile de la sonde"
Une petite sonde va avancer sans moteur, poussée par la lumière, grâce à une immense voile. Pour l'instant, tu commandes un modèle réduit. Le contrat est sur la table, le fabricant tend son stylo.
--- apres ---
Une exigence sur le résultat se traduit en exigences sur chaque mesure. L'erreur d'un côté est grossie par l'autre : la marge se partage donc en tenant compte de ce facteur.
:::

:::predire ref=K02 kp=MATH-206.C4:produit titre="Un centimètre de trop"
« Un centimètre, dit le fabricant, c'est un centimètre. Peu importe le côté. » Dessine le rectangle avant de le croire.
--- apres ---
Le même centimètre coûte plus du double sur le **petit** côté : la bande ajoutée a pour longueur l'autre côté. Voilà pourquoi « la même marge des deux côtés » est un mauvais réflexe. Et si les deux côtés sont faux en même temps ?
:::

:::carte ref=K03 kp=MATH-206.C4:produit lire=prop-bandes figure=deux-bandes titre="Ce qui dépasse"
Les deux côtés sont maintenant trop longs : $h$ mètres de trop à droite, $k$ mètres de trop en bas. Tout ce qui est coloré est en trop. Compte les morceaux.
:::

:::manipuler modele=fonction famille=trinome a=1 b=17 c=0 niveau=0.5 x=0 x_min=0 x_max=0.05 x_pas=0.005 sans=racines,delta,sommet,formule nom_x="marge par côté" nom_y="surface en trop" unite_x=m unite_y=m² masquer=antecedent ref=K04 kp=MATH-206.C4:produit titre="Jusqu'où, avec la même marge ?"
Le fabricant insiste : une seule marge, la même partout, c'est plus simple à régler. Augmente-la, et surveille la surface en trop.
--- apres ---
Dix fois moins que ses $0{,}25$ m. Et c'est du gâchis : on impose au grand côté la sévérité dont seul le petit a besoin. On peut faire mieux : partager des **mètres carrés**, pas des mètres.
:::

:::estompe ref=K05 kp=MATH-206.C4:produit montrer=1 titre="Partager des mètres carrés"
**L'idée** : le client compte en m². On lui répond en m², puis on traduit pour chaque côté.
--- etape but="Partager la surface permise" ---
$0{,}5$ m² pour deux bandes : $0{,}25$ m² chacune.
--- etape but="Traduire en longueurs" ---
Une bande de $5$ m de long et de largeur $h$ fait $5h$ m². Une bande de $12$ m de long et de largeur $k$ fait $12k$ m².
--- etape but="Garder une place pour le coin" ---
On arrondit vers le bas : la petite réserve paiera le coin $hk$.
:::

## Partager une marge {#S2}

:::predire ref=K07 kp=MATH-206.C4:somme titre="Sept longueurs moins trois largeurs"
La longueur d'un câble se calcule avec les deux côtés de la voile. « Il y a un **moins**, dit le fabricant. Les erreurs vont se compenser. »
--- apres ---
Elles le feront parfois. Mais une promesse doit tenir au pire, et au pire, elles s'ajoutent : le signe moins ne protège de rien. Chaque suite paie son erreur, multipliée par son coefficient. Avec ça, on peut démontrer la règle de la somme.
:::

:::carte ref=K08 kp=MATH-206.C4:somme lire=prop-somme titre="La copie du stagiaire"
Limite d'une somme : si $x_n \to a$ et $y_n \to b$, alors $\alpha x_n + \beta y_n \to \alpha a + \beta b$, pour des nombres $\alpha$ et $\beta$ (« alpha », « bêta ») fixés. La méthode : une demi-marge pour chaque suite, **divisée par son coefficient**, sans le signe. Un stagiaire l'a rédigée pour $3x_n - 2y_n$.
:::

:::piege ref=K06 kp=MATH-206.C4:somme confiance=oui titre="Découper toujours plus fin"
« Chaque erreur tend vers $0$, dit le fabricant. Une somme de choses qui tendent vers $0$ tend vers $0$. C'est votre règle, non ? » Il a coupé la voile en bandes, de plus en plus nombreuses.
--- apres ---
Dans la preuve, on attend le plus grand de **deux** rangs. Si le nombre de termes grandit avec $n$, il y a toujours un rang de plus à attendre. Avant d'utiliser la règle, compte les termes : leur nombre dépend-il de $n$ ?
:::

:::pont ref=K09 kp=MATH-206.C4:somme domaine=pro titre="Le budget d'erreur"
Un ingénieur ne coupe pas toujours en parts égales. Il dresse un **budget d'erreur** : une ligne par pièce, et un total à ne pas dépasser. La pièce difficile reçoit davantage, les autres se serrent.
--- apres ---
C'est la même preuve, avec d'autres parts. $\dfrac{\varepsilon}{2} + \dfrac{\varepsilon}{2}$ est un choix, pas une loi : $\dfrac{\varepsilon}{10}$ et $\dfrac{9\varepsilon}{10}$ marchent aussi. Seul le total compte.
:::

## Un petit fois un borné {#S3}

:::predire ref=K10 kp=MATH-206.C4:produit titre="Un plafond contre un presque rien"
Le côté $x_n$ d'une pièce saute sans arrêt, sans jamais se fixer. Mais il ne dépasse pas $4$. L'autre côté, $y_n$, fond vers $0$. Que devient la surface ?
--- apres ---
« Bornée fois *tend vers 0* » donne $0$, même si la première suite n'a pas de limite. Retiens ce que tu viens de faire : diviser la marge par un **plafond**. C'est la moitié de la preuve du produit.
:::

:::carte ref=K11 kp=MATH-206.C4:produit figure=coin-disparu titre="Le coin a disparu"
Le coin gêne la preuve : un morceau de plus à surveiller. Découpe autrement. La première bande prend toute la longueur **réelle** $x_n$, coin compris. La seconde s'arrête à la hauteur $b$ :
$$x_n y_n - ab = x_n(y_n - b) + b(x_n - a)$$
Vérifie sur une voile vraiment ratée.
:::

:::piege ref=K12 kp=MATH-206.C4:produit confiance=oui titre="Une marge qui bouge"
Première bande : $x_n(y_n - b)$. « Facile, dit le stagiaire, je divise la demi-marge par $\lvert x_n \rvert$. »
--- apres ---
Ordre du jeu : l'adversaire donne une marge, **puis** tu réponds par un rang. S'il change la marge à chaque $n$, ton rang ne sert plus à rien. Il faut remplacer $\lvert x_n \rvert$ par un nombre qui ne bouge pas.
:::

:::estompe ref=K13 kp=MATH-206.C4:produit montrer=1 titre="La preuve du produit"
**L'idée** : une demi-marge par bande, et un plafond à la place de $\lvert x_n \rvert$.
--- etape but="Trouver un plafond" ---
$x_n$ converge, donc elle est bornée, comme on l'a vu au chapitre *Aussi près qu'on veut, à partir d'un rang* : il existe $P > 0$ avec $\lvert x_n \rvert \leq P$ pour tout $n$.
--- etape but="Majorer l'erreur" ---
$\lvert x_n y_n - ab \rvert \leq P\,\lvert y_n - b \rvert + \lvert b \rvert \lvert x_n - a \rvert$
--- etape but="Répondre à la marge" ---
Un rang $N_1$ pour la première bande, un rang $N_2$ pour la seconde. On attend le plus grand des deux.
:::

:::estompe ref=K14 kp=MATH-206.C4:produit montrer=0 titre="À toi : la preuve sert de réglage"
Une preuve paraît abstraite. Celle-ci est un mode d'emploi : donne-lui l'exigence du client, elle rend les deux marges à commander.
--- etape but="Première bande" ---
$\lvert x_n(y_n - 5) \rvert \leq 12{,}5\,\lvert y_n - 5 \rvert$, à garder sous la demi-marge.
--- etape but="Seconde bande" ---
$5\,\lvert x_n - 12 \rvert$, à garder sous l'autre demi-marge.
:::

:::recap refs=P1,P2,K06/2 titre="Trois rappels, sans regarder"
:::

## Diviser sans s'approcher de zéro {#S4}

:::pont ref=K15 kp=MATH-206.C4:quotient domaine=physique titre="Un petit défaut, un gros courant"
Sous une tension de $1$ volt, une résistance de $y$ ohms laisse passer $\dfrac{1}{y}$ ampères. Celle de la sonde est minuscule, et connue à $0{,}01$ ohm près. « Un centième, ça ne se verra pas », dit le fabricant.
--- apres ---
Un centième d'erreur en bas, plus d'un ampère d'erreur sur le résultat. Diviser par un petit nombre **grossit** les erreurs, et surtout du côté de $0$. La règle du quotient devra donc commencer par s'éloigner de $0$.
:::

:::manipuler modele=limite f="1/x" en=0.5 limite=2 epsilon=0.6 delta=0.3 delta_min=0.05 delta_max=0.3 delta_pas=0.05 x_min=0.1 x_max=1 ref=K16 kp=MATH-206.C4:quotient titre="Le côté dangereux"
La bande horizontale est la tolérance sur $\dfrac{1}{x}$. Resserre la bande verticale jusqu'à ce que la courbe n'en sorte plus. Regarde par quel côté elle s'échappe.
--- apres ---
À droite, il restait de la place. À gauche, vers $0$, la courbe s'envole. Le côté le plus exigeant décide pour les deux.
:::

:::carte ref=K17 kp=MATH-206.C4:quotient lire=prop-loin titre="D'abord, prendre ses distances"
$y_n$ tend vers $b$, avec $b \neq 0$. Cette fois, c'est **toi** qui choisis une marge : $\dfrac{\lvert b \rvert}{2}$, la moitié du chemin entre $b$ et $0$. À partir d'un certain rang, $y_n$ est dans ce couloir. Où, exactement ?
:::

:::estompe ref=K18 kp=MATH-206.C4:quotient montrer=1 figure=loin-de-zero titre="La preuve du quotient"
**L'idée** : deux rangs. Le premier pour s'éloigner de $0$, le second pour s'approcher de $b$. On prend $b > 0$.
--- etape but="Il suffit de traiter l'inverse" ---
$\dfrac{x_n}{y_n} = x_n \times \dfrac{1}{y_n}$ : la règle du produit fera le reste.
--- etape but="Majorer l'écart" ---
On met les deux fractions sur le même dénominateur, puis on remplace $y_n$ par sa plus petite valeur possible.
--- etape but="Répondre à la marge" ---
On demande à $y_n$ une marge assez fine pour que le résultat tienne dans $m$.
:::

:::piege ref=K19 kp=MATH-206.C4:quotient confiance=oui titre="Jamais nul : est-ce assez ?"
Le stagiaire simplifie : « Pour diviser, il suffit que $y_n$ ne soit jamais nulle. Si elle n'est jamais nulle, elle reste à distance de $0$. »
--- apres ---
Ne jamais **toucher** $0$ n'empêche pas de s'en **approcher**. La règle du quotient demande que la limite soit non nulle, et pas seulement les termes.
:::

:::pont ref=K20 kp=MATH-206.C4:quotient domaine=finance titre="Une valeur qui tremble"
Combien vaut une société ? Une formule classique divise l'argent attendu l'an prochain par $r - g$ : rendement exigé moins croissance supposée. Deux nombres voisins, donc une différence minuscule en bas de la fraction.
--- apres ---
Un petit changement d'hypothèse, et la valeur bouge d'un tiers ou de moitié. Ce n'est pas une erreur de calcul : c'est ta preuve en action, avec un $b$ tout proche de $0$. Devant une telle estimation, demande d'abord : « Combien vaut $r - g$ ? »
:::

:::recap refs=P3,K14/2,K15/2 titre="Produit ou quotient ?"
:::

## Coincer, puis pousser {#S5}

:::predire ref=K22 kp=MATH-206.C4:encadrement titre="Trois rangs à respecter"
La tension du mât, $u_n$, est trop compliquée pour être calculée. Mais deux bancs d'essai la coincent, l'un par en dessous, l'autre par au-dessus. La garantie ne commence qu'à un certain rang.
--- apres ---
Trois conditions à remplir **en même temps** : attends la plus lente, pas la somme des trois. Tu n'as jamais calculé $u_n$, et tu sais pourtant où elle va. Reste à l'écrire proprement.
:::

:::carte ref=K23 kp=MATH-206.C4:encadrement lire=prop-encadrement figure=gendarmes titre="Les gendarmes"
Théorème des **gendarmes** : si $v_n \leq u_n \leq w_n$ à partir d'un certain rang, et si $v_n$ et $w_n$ tendent vers le **même** nombre $\ell$, alors $u_n$ tend vers $\ell$. Les lignes de la preuve sont tombées par terre.
:::

:::exemple ref=K24 kp=MATH-206.C4:encadrement pourquoi_apres=1 titre="Des crans et des virgules"
Le moteur qui déroule la voile avance par crans entiers. On lui demande $0{,}7n$ crans ; il en fait $E(0{,}7n)$, le plus grand entier au plus égal. Que devient $\dfrac{E(0{,}7n)}{n}$ quand $n$ grandit ?
--- etape but="Encadrer la partie entière" ---
$0{,}7n - 1 < E(0{,}7n) \leq 0{,}7n$
--- etape but="Diviser par n, strictement positif" ---
$0{,}7 - \dfrac{1}{n} < \dfrac{E(0{,}7n)}{n} \leq 0{,}7$
--- etape but="Conclure" ---
Les deux bouts tendent vers $0{,}7$. Les gendarmes emmènent la suite avec eux : sa limite est $0{,}7$.
:::

:::estompe ref=K25 kp=MATH-206.C4:encadrement montrer=1 titre="À toi : un cran sous la racine"
**L'idée** : la partie entière est incalculable en général, mais facile à coincer.
--- etape but="Isoler le morceau gênant" ---
On sépare la fraction en deux : un nombre fixe, plus $\dfrac{E(\sqrt{n})}{n}$.
--- etape but="Coincer ce morceau" ---
En bas, il est positif ou nul. En haut, on remplace $E(\sqrt{n})$ par un nombre au moins aussi grand, sans partie entière.
--- etape but="Conclure" ---
Si les deux bouts se rejoignent, c'est gagné.
:::

:::predire ref=K27 kp=MATH-206.C4:comparaison titre="Elle avance, elle recule"
Le câble se déroule par à-coups : un tour il file, le suivant il se rembobine, et les à-coups grandissent. Finira-t-il par dépasser n'importe quelle longueur, pour de bon ?
--- apres ---
Les reculs grandissent, mais moins vite que l'avance. Il reste à le prouver **sans** suivre chaque saut : on glisse sous la courbe un plancher bien lisse, qui monte tout seul.
:::

:::estompe ref=K28 kp=MATH-206.C4:comparaison montrer=1 titre="Un plancher sous les sauts"
**L'idée** : supposer que chaque saut est mauvais. Si même comme ça on monte, c'est gagné.
--- etape but="Prendre le pire des cas" ---
$(-1)^n$ vaut $1$ ou $-1$. On garde la valeur qui fait baisser $u_n$.
--- etape but="Simplifier le plancher" ---
La racine est petite devant $n$ : à partir d'un certain rang, elle en mange au plus la moitié.
--- etape but="Battre l'adversaire" ---
Il place un plancher aussi haut qu'il veut. On répond par un rang.
:::

:::classer ref=K29 kp=MATH-206.C4:comparaison titre="Qui pousse, qui ne pousse pas ?"
**Comparaison** : une suite placée **au-dessus** d'une autre qui part vers $+\infty$ y part aussi. Placée **au-dessous** d'une autre qui part vers $-\infty$, elle y part aussi. Dans les autres cas, cherche une suite constante qui respecte l'inégalité.
:::

:::recap refs=P4,P5,K22/2 titre="Coincer ou pousser ?"
:::

## Passer à la limite {#S6}

:::predire ref=K30 kp=MATH-206.C4:passage confiance=oui titre="Toujours moins de soixante"
Le contrat interdit d'atteindre $60$ m² : chaque voile livrée fait **strictement** moins. Le stagiaire en déduit : « Donc la limite aussi fait strictement moins de $60$. »
--- apres ---
On peut s'approcher d'un bord sans le toucher, et la limite est justement ce bord. À la limite, « strictement plus petit » ne garantit plus que « plus petit ou égal ». Jamais pire que cela : voici pourquoi.
:::

:::carte ref=K31 kp=MATH-206.C4:passage lire=prop-passage figure=deux-couloirs titre="Au bord, jamais au-delà"
**Les inégalités larges passent à la limite** : si $u_n \leq v_n$, $u_n \to a$ et $v_n \to b$, alors $a \leq b$. Preuve par l'absurde : supposons $a > b$. On enferme chaque suite dans un couloir autour de sa limite, assez fin pour laisser un fossé entre les deux.
:::

:::classer ref=K32 kp=MATH-206.C4:passage titre="Étanche ou percé ?"
Une suite vit tout entière dans un ensemble. Si elle converge, sa limite est-elle encore dedans ? Pour chaque ensemble, cherche une suite qui s'échappe.
:::

:::python kp=MATH-206.C4:encadrement titre="Dans le couloir, ou dehors ?"
```python
# n**(1/n) : racine n-ième,
# qui redonne n une fois
# élevée à la puissance n
for n in [1, 4, 100]:
    print(n, n**(1/n) <= 1.1)
```
```sortie
1 True
4 False
100 True
```
--- apres ---
$1$, puis $4^{1/4} = \sqrt{2} \approx 1{,}41$, puis $100^{1/100} \approx 1{,}05$. $n$ grandit, l'exposant rétrécit : la suite monte, puis redescend. Vers $1$ ? Ou vers un nombre un peu plus grand ? Aucune règle ne répond, car l'exposant bouge avec $n$.
:::

:::manipuler modele=limite u="n^(1/n)" limite=1 epsilon=0.3 epsilon_crans=0.1,0.2,0.3 rang=1 rang_min=1 rang_max=60 rang_pas=1 n_max=100 ref=K21 kp=MATH-206.C4:encadrement titre="Entrer, sortir, revenir"
Voici les cent premiers termes. Choisis la marge $0{,}1$, puis fais avancer le rang jusqu'à ce que plus aucun point ne sorte du couloir.
--- apres ---
Le premier terme est déjà dans le couloir, puis la suite en sort et met longtemps à revenir. Entrer dans le couloir ne suffit pas, il faut y rester. Et après $100$ ? Tu le démontreras à la fin, avec les gendarmes.
:::

:::pont ref=K26 kp=MATH-206.C4:encadrement domaine=finance titre="Le même gain, cent ans plus tard"
$C^{1/n}$ tend aussi vers $1$, pour tout nombre fixé $C > 0$. En finance, c'est banal : un même gain total, étalé sur plus d'années, donne un taux annuel plus faible. Voici le fonds SPY, qui suit cinq cents grandes sociétés américaines : cours réels, dividendes compris.
--- apres ---
$14{,}72$ % en dix ans, ou $1{,}38$ % en cent ans : le même coefficient. Quand on te vante un « multiplié par quatre », demande la durée. C'est un constat sur le passé, pas une prévision.
:::

:::recap refs=K30/2,K17/2,K25/2 titre="Bord, distance, gendarmes"
:::

## Comme un quant {#S7}

:::carte ref=K33 kp=MATH-206.C4:encadrement titre="À toi : une foule de petits termes"
Tu as vu le piège des bandes de plus en plus nombreuses. Le revoici, en plus discret : ici, les termes ne sont même pas égaux.
:::

:::predire ref=K34 kp=MATH-206.C4:encadrement confiance=oui titre="Le géant et le nain"
Deux puissances, puis une racine $n$-ième par-dessus. Donne d'abord ton intuition, puis vérifie-la sur $n = 2$.
:::

:::piege ref=K35 kp=MATH-206.C4:produit titre="Un produit nul, deux innocents"
Une phrase vraie pour des nombres peut mentir pour des suites. À toi de choisir le bon témoin.
:::

:::carte ref=K36 kp=MATH-206.C4:encadrement titre="À toi : un mauvais départ s'efface-t-il ?"
La sonde calcule la moyenne de toutes ses mesures depuis l'allumage. L'équipe demande : « Le capteur est réparé depuis longtemps. Pourquoi la moyenne est-elle encore fausse ? »
:::

:::carte ref=K37 kp=MATH-206.C4:encadrement titre="À toi : la preuve promise"
La suite qui montait, puis redescendait vers… peut-être $1$. Trois valeurs et une figure ne prouvaient rien. Tu as maintenant tout ce qu'il faut : Bernoulli, une racine, deux gendarmes.
:::
