## Dix laboratoires, puis mille {#S1}

:::mission ref=K01 kp=PORT-201.C2:plancher retour=S5 titre="Faut-il suivre mille laboratoires ?"
« Plus vous en avez, moins vous risquez », promet un vendeur. La gérante hésite : suivre un laboratoire coûte cher, et elle n'a que deux analystes. Réponds au jugé, et dis à quel point tu es sûr.
--- apres ---
De un à dix laboratoires, la volatilité a perdu vingt-cinq points sur les trente qu'on pouvait retirer. Les $990$ suivants s'attaquent à un risque que tous partagent : en acheter plus ne l'efface pas.
:::

:::predire ref=K02 kp=PORT-201.C2:equipondere titre="Un vaccin, une insuline"
Commence petit. Un laboratoire teste un vaccin, l'autre une insuline. Chacun attend son résultat. Tous deux subissent l'humeur des marchés.
--- apres ---
Douze points de volatilité en moins, avec le même argent placé. Un essai raté chez l'un tombe rarement le même jour que chez l'autre. Et si l'on continuait ?
:::

:::piege ref=K03 kp=PORT-201.C2:equipondere confiance=oui titre="Un analyste pressé"
Tu connais sa règle : la moyenne de $n$ tirages indépendants a un écart-type $\sqrt n$ fois plus petit. Son calcul est exact. Et pourtant.
--- apres ---
La règle du $\sqrt n$ est vraie pour des tirages sans lien. Une panique, elle, touche les dix laboratoires le même jour.
:::

:::manipuler modele=limite u="100*racine(0.04 + 0.21/n)" limite=20 epsilon=5 epsilon_crans=1,3,5 rang=1 rang_min=1 rang_max=60 rang_pas=1 n_max=80 y_min=15 y_max=55 nom_y="volatilité en %" sans=formule ref=K04 kp=PORT-201.C2:plancher titre="Jusqu'où descend la courbe ?"
Chaque point est un fonds de $n$ laboratoires. Règle $\varepsilon$, l'écart permis avec $20$ %, sur $1$. Puis augmente $N$, le nombre de laboratoires, jusqu'à ce que plus aucun point suivant ne sorte de la bande.
--- apres ---
Les dix premiers font presque tout le travail, les suivants presque rien. Mais ce $20$ ne figure dans aucune donnée sur les laboratoires. D'où sort-il ? Pour le savoir, il faut compter des cases.
:::

## Compter les cases {#S2}

:::predire ref=K05 kp=PORT-201.C2:cases titre="Deux mille cinq cents cases"
Au chapitre précédent, le tableau $\Sigma$ de trois titres avait neuf cases. Celui d'un fonds de $50$ laboratoires en a $2\,500$. Avant de compter, réponds au jugé.
--- apres ---
Toutes les autres cases parlent de **deux** laboratoires à la fois. Dans un grand fonds, ce sont elles qui décident.
:::

:::carte ref=K06 kp=PORT-201.C2:cases lire=def-cases figure=neuf-cases titre="Un titre face à lui-même"
Dans $\Sigma$, la case de la ligne $i$ et de la colonne $j$ contient la covariance des titres $i$ et $j$. Quand la ligne et la colonne portent le même nom, le titre est face à lui-même : c'est sa **variance**.
--- apres ---
Avec $n$ titres : $n$ variances, sur la diagonale, et $n^2 - n = n(n - 1)$ covariances. Chaque paire de titres occupe deux cases.
:::

:::exemple ref=K07 kp=PORT-201.C2:equipondere pourquoi_apres=2 titre="Deux laboratoires, quatre cases"
Le vaccin et l'insuline, encore : une moitié de l'argent sur chacun, variances $0{,}25$, covariance $0{,}04$.
--- etape but="Ranger" ---
Deux cases à variance, deux cases à covariance.
--- etape but="Peser" ---
Une case est multipliée par la part de sa ligne et par celle de sa colonne : ici $\dfrac12 \times \dfrac12 = \dfrac14$.
--- etape but="Additionner" ---
$\dfrac{2 \times 0{,}25 + 2 \times 0{,}04}{4} = 0{,}145$, soit $38{,}1$ %.
:::

:::estompe ref=K08 kp=PORT-201.C2:equipondere montrer=1 parties=b,c titre="Cinq laboratoires, vingt-cinq cases"
Même méthode. Le rangement est fait : à toi d'additionner, puis de peser.
--- etape but="Ranger" ---
$5$ cases à variance, $25 - 5 = 20$ cases à covariance.
--- etape but="Additionner" ---
$5 \times 0{,}25 + 20 \times 0{,}04 = 2{,}05$.
--- etape but="Peser, puis prendre la racine" ---
$\dfrac{2{,}05}{25} = 0{,}082$, et $\sqrt{0{,}082} \approx 28{,}6$ %.
:::

:::carte ref=K09 kp=PORT-201.C2:equipondere lire=prop-equipondere figure=deux-paquets titre="La moyenne de toutes les cases"
À parts égales, la variance du fonds est la moyenne de toutes les cases. $\bar v$ : moyenne des variances. $\bar c$ : moyenne des covariances. $$\sigma_p^2 = \dfrac1n\,\bar v + \left(1 - \dfrac1n\right)\bar c$$ À toi, sans tableau.
:::

:::estompe ref=K10 kp=PORT-201.C2:equipondere montrer=1 parties=b,c titre="Deux paquets, une preuve"
L'idée : on additionne chaque paquet de cases, puis on le multiplie par le poids d'une case. À toi de finir.
--- etape but="Le poids d'une case" ---
$\dfrac1n \times \dfrac1n = \dfrac{1}{n^2}$.
--- etape but="Le paquet des variances" ---
$\dfrac{1}{n^2} \times n\bar v = \dfrac1n\,\bar v$.
--- etape but="Le paquet des covariances" ---
$\dfrac{1}{n^2} \times n(n - 1)\bar c = \left(1 - \dfrac1n\right)\bar c$. On additionne : c'est la formule.
:::

:::piege ref=K11 kp=PORT-201.C2:equipondere confiance=oui titre="Mille six cents cases à remplir ?"
Un stagiaire proteste : « Dans mon fonds, les corrélations vont de $-0{,}2$ à $0{,}7$. Votre formule ne marche que si elles sont toutes égales. »
--- apres ---
La preuve additionne les cases, elle ne les suppose jamais égales : leur moyenne suffit. Ce qu'elle suppose, ce sont des **parts** égales.
:::

:::python kp=PORT-201.C2:equipondere titre="Quel paquet pèse le plus ?"
```python
n = 50
seuls = 0
liens = 0
for i in range(n):
    for j in range(n):
        if i == j:
            seuls += 0.25
        else:
            liens += 0.04
print(round(seuls / n**2, 4))
print(round(liens / n**2, 4))
```
```sortie
0.005
0.0392
```
--- apres ---
Avec deux laboratoires, les variances pesaient $0{,}125$ et les covariances $0{,}02$. À cinquante, tout s'est retourné : ce qui lie les laboratoires compte presque huit fois plus que leur agitation.
:::

:::recap refs=P1,K09 titre="Sans regarder"
:::

## Le plancher {#S3}

:::predire ref=K12 kp=PORT-201.C2:plancher titre="Un client exige quinze"
« Je n'entre qu'à $15$ % de volatilité. Achetez ce qu'il faut de laboratoires », dit un gros client. La gérante fait le calcul avant de répondre.
--- apres ---
Écris la formule autrement : $0{,}04 + \dfrac{0{,}21}{n}$. Le second morceau fond. Le premier ne contient pas $n$ : il ne bougera pas.
:::

:::carte ref=K13 kp=PORT-201.C2:plancher lire=prop-plancher figure=ce-qui-fond titre="Ce qui fond, ce qui reste"
Regroupe tout ce qui contient $n$ : $$\sigma_p^2 = \bar c + \dfrac{\bar v - \bar c}{n}$$ Ajoute des titres semblables aux premiers. Le second morceau devient aussi petit qu'on veut, il ne reste que $\bar c$. Le **plancher** de la volatilité est $\sqrt{\bar c}$.
--- apres ---
Le $20$ % de la courbe, c'était donc $\sqrt{0{,}04}$ : la covariance de deux laboratoires, et rien d'autre.
:::

:::pont ref=K14 kp=PORT-201.C2:plancher domaine=physique titre="Cent élèves, un chronomètre faux"
Tu as déjà rencontré ce plancher en travaux pratiques. Répéter une mesure améliore la moyenne. Mais pas toujours autant qu'on l'espère.
--- apres ---
Les physiciens séparent l'erreur **aléatoire**, que la moyenne réduit, et l'erreur **systématique**, qu'elle garde entière. Retiens ce second mot : la finance l'emploie aussi.
:::

:::exemple ref=K15 kp=PORT-201.C2:plancher pourquoi_apres=2 titre="Passer sous 22 %"
Exemple fictif. Titres à $40$ % de volatilité, corrélation $0{,}25$ : variance $0{,}16$, covariance $0{,}04$. Combien en faut-il pour $22$ % ou moins ?
--- etape but="Écrire la cible en variance" ---
$0{,}22^2 = 0{,}0484$.
--- etape but="Retirer ce qui reste toujours" ---
$0{,}0484 - 0{,}04 = 0{,}0084$ : la place laissée au morceau qui fond.
--- etape but="Chercher n" ---
$\dfrac{0{,}16 - 0{,}04}{n} \leq 0{,}0084$ donne $n \geq 14{,}3$ : quinze titres.
:::

:::carte ref=K16 kp=PORT-201.C2:plancher titre="À toi : le nombre minimal"
Trois gestes : la cible en variance, le morceau qui reste, une division. À la fin, demande-toi dans quel sens arrondir.
:::

:::piege ref=K17 kp=PORT-201.C2:plancher confiance=oui titre="Douze lignes contre trois cents"
Tu n'as pas besoin de calculatrice pour trancher. Cherche le nombre qui rend le reste inutile.
--- apres ---
Compare d'abord les planchers. « Beaucoup de lignes » et « diversifié » sont deux choses : ce qui compte, c'est ce que les lignes ont en commun.
:::

:::predire ref=K18 kp=PORT-201.C2:crise confiance=oui titre="Le lundi où tout se vend"
Une mauvaise nouvelle, et les investisseurs vendent sans trier. Vaccins ou insulines, tout part ensemble.
--- apres ---
La protection fond le jour où l'on en a besoin. Rien n'a changé **dans** les laboratoires. Ce sont leurs liens qui ont grossi, et ils occupent quatre-vingt-dix cases sur cent.
:::

:::carte ref=K19 kp=PORT-201.C2:crise figure=deux-planchers titre="Deux planchers"
En temps calme, le plancher est à $20$ %. Dans la panique, il saute à $38{,}7$ % : dix laboratoires ou mille, on n'en est plus très loin. Un risque mesuré un jour calme **sous-estime** donc celui des mauvais jours.
:::

:::recap refs=P4,K13 titre="Sans regarder"
:::

## Ce qui est à tous, ce qui est à toi {#S4}

:::predire ref=K20 kp=PORT-201.C2:crise titre="Cinq cents sociétés, une seule chute"
Quittons la fiction. Banques, logiciels, supermarchés, hôpitaux : difficile de réunir plus de métiers dans un seul panier.
--- apres ---
Cinq cents lignes, et plus de la moitié de la valeur partie en dix-sept mois. Il existe donc deux sortes de risques : ceux que le nombre efface, et celui-là.
:::

:::classer ref=K21 kp=PORT-201.C2:commun-propre titre="Qui d'autre est touché ?"
Cinq nouvelles tombent la même semaine sur un fonds de mille laboratoires. Certaines se noieront dans la masse, d'autres non.
--- apres ---
Mille laboratoires noient un essai raté. Ils ne noient pas une hausse des taux. Dans un seul titre, les deux se mélangent : comment les séparer ?
:::

:::manipuler modele=fonction famille=affine m=1.2 p=0 p_min=-20 p_max=20 p_pas=2 x=0 x_min=-10 x_max=10 x_pas=1 nom_x="marché en %" nom_y="laboratoire en %" sans=racines,formule trace=complet ref=K22 kp=PORT-201.C2:commun-propre titre="Le marché monte, le laboratoire baisse"
La droite montre ce que le marché explique : $1{,}2$ point pour un point. Amène le marché à $+5$. Puis règle la hauteur $p$ de la droite pour que le laboratoire soit à $-2$.
--- apres ---
Porté par le marché, il aurait dû faire $+6$. Un essai décevant lui a coûté le reste. Un seul rendement, deux histoires.
:::

:::carte ref=K23 kp=PORT-201.C2:commun-propre lire=def-commun-propre titre="Deux morceaux dans chaque rendement"
$$R_i = a_i + \beta_i R_m + e_i$$ Le **risque systématique** (*systematic risk*) vient de $\beta_i R_m$ : le marché est commun à tous. Le **risque spécifique** (*idiosyncratic risk*) vient de $e_i$, propre au titre : nul en moyenne, sans lien avec le marché ni avec les autres titres. Le nombre $a_i$ est fixe, sans risque.
--- apres ---
Voilà ce qu'était le plancher. Les laboratoires de la gérante ont tous une sensibilité de $1{,}25$, sur un marché à $16$ % : $20$ % chacun. Aucun nombre de laboratoires ne diversifie le marché.
:::

:::predire ref=K24 kp=PORT-201.C2:commun-propre confiance=oui titre="Trente, dont dix-huit"
Un titre tremble pour deux raisons : le marché, et lui-même. Tu connais le total et la première. Cherche la seconde.
--- apres ---
$18$, $24$ et $30$ sont les côtés d'un triangle rectangle. Ce n'est pas un hasard : quand deux parts sont sans lien, ce sont les **carrés** qui s'ajoutent.
:::

:::carte ref=K25 kp=PORT-201.C2:commun-propre lire=prop-decomposition figure=angle-droit titre="Un angle droit entre deux risques"
$$\sigma_i^2 = \beta_i^2\sigma_m^2 + \sigma_e^2$$ Part commune et part propre forment l'angle droit. La volatilité totale est le plus long côté. À toi de retrouver la part propre.
:::

:::piege ref=K26 kp=PORT-201.C2:commun-propre confiance=oui titre="Soixante plus quatre-vingts"
Relis le triangle de la carte précédente : $18$, $24$, $30$. Un journaliste en a tiré deux pourcentages, et son total déborde.
--- apres ---
« Le marché explique tant » parle toujours de la **variance**. Les parts de variance font $100$ % ensemble, les parts de volatilité non.
:::

:::carte ref=K27 kp=PORT-201.C2:commun-propre lire=prop-foule titre="La foule n'efface qu'une part"
Un fonds à parts égales de $n$ titres semblables garde la part commune entière. Les $e_i$, sans lien, se compensent : $$\sigma_p^2 = \beta^2\sigma_m^2 + \dfrac{\sigma_e^2}{n}$$
--- apres ---
C'est la formule du plancher, lue autrement : ce qui reste est le marché, ce qui fond est propre à chacun.
:::

:::piege ref=K28 kp=PORT-201.C2:equipondere confiance=oui titre="Vingt-six lignes, vraiment ?"
Sur le papier, un fonds bien garni. Demande-toi ce que deviendrait l'argent si la plus grosse ligne ratait son essai.
--- apres ---
Dans la part propre, chaque titre pèse le **carré** de sa part : la grosse ligne écrase tout. Compter les lignes suppose des parts égales.
:::

:::piege ref=K29 kp=PORT-201.C2:commun-propre confiance=oui titre="Trente essais, une molécule"
Cette fois les parts sont égales, et il y a quarante lignes. Une hypothèse du modèle est pourtant fausse.
--- apres ---
Avant de compter les lignes, demande ce qui peut les faire tomber **ensemble**. Aucune formule ne pose cette question à ta place.
:::

:::recap refs=K25,K09 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K30 kp=PORT-201.C2:plancher titre="Ce que seize titres avouent"
« Voici un fonds, sans ses corrélations. Faut-il l'agrandir ? » Tu as une feuille et trois nombres.
:::

:::carte ref=K31 kp=PORT-201.C2:commun-propre titre="Deux titres, un même vent"
Ces deux sociétés ne se connaissent pas. On te demande pourtant leur corrélation, sans aucune série de cours.
--- apres ---
Reviens aux laboratoires : le marché fait $0{,}04$ de leur variance de $0{,}25$, soit $0{,}16$. C'était leur corrélation depuis le début.
:::

:::carte ref=K32 kp=PORT-201.C2:commun-propre titre="Vendre le marché, garder les essais"
La gérante croit à ses laboratoires, pas à la bourse. Elle veut garder ses essais et se débarrasser du reste.
--- apres ---
Vendre un indice pour effacer la part commune s'appelle une **couverture** (*hedge*). Il faut connaître la sensibilité, et elle change avec le temps.
:::

:::carte ref=K33 kp=PORT-201.C2:plancher titre="Tous opposés, deux à deux"
Une question courte, sans aucun nombre de titres. Quelle grandeur ne peut pas être négative ?
:::

:::carte ref=K34 kp=PORT-201.C2:plancher titre="L'inondation et le pare-brise"
Un assureur vit de la diversification. Voici ce qui le ruine : une corrélation si petite qu'on l'arrondirait à zéro.
--- apres ---
Il reste une question pour un prochain chapitre. Si n'importe qui peut effacer la part propre en achetant trente titres, quelqu'un est-il payé pour la porter ?
:::
