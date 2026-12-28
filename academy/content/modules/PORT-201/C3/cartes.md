## Le prudent se trompe {#S1}

:::mission ref=K01 kp=PORT-201.C3:frontiere-n retour=S5 titre="Pas un centième de risque en plus"
Une fondation entretient neuf refuges de montagne. Ambroise, le trésorier, a tout mis en obligations il y a vingt ans et n'y a plus touché. « Le reste bouge trop. » Judith garde l'un des refuges. Elle voudrait un toit neuf, et elle a une question. Réponds au jugé : elle reviendra à la fin.
--- apres ---
On espère maintenant $520\,000$ € par an au lieu de $300\,000$ €, avec un peu moins de risque qu'au départ. C'est vrai tant que les estimations le sont : si la corrélation entre Socle et Cimes monte à $+0{,}5$, ce même mélange passe à $9{,}0$ % de volatilité.
:::

:::predire ref=K02 kp=PORT-201.C3:courbe confiance=oui titre="Un tout petit peu de Cimes"
« Juste dix pour cent », dit Judith. Ambroise sort son crayon. Il a placé la réserve dans Socle, un fonds d'obligations. Cimes, un fonds d'actions, est deux fois plus agité. Il annonce qu'il va calculer les dégâts.
--- apres ---
Moins de $8$ %. On ajoute du fonds le plus agité des deux, et l'ensemble se **calme**. Ambroise refait le calcul. Judith pousse déjà : « Et vingt ? Et trente ? »
:::

:::manipuler ref=K03 kp=PORT-201.C3:courbe modele=fonction famille=trinome a=0.0384 b=-0.0192 c=0.0064 x=0 x_min=0 x_max=1 x_pas=0.05 niveau=0.0064 y_min=0 y_max=0.028 sans=racines,delta,formule,sommet masquer=antecedent nom_x="part de Cimes" nom_y=variance titre="Jusqu'où peut-elle pousser ?"
La courbe donne la variance du mélange, selon la part de Cimes. Pars de zéro et pousse. Le risque descend, puis il remonte. Arrête-toi quand il est **exactement** revenu à celui du départ.
--- apres ---
La moitié de la réserve dans un fonds deux fois plus agité, et pas un centième de risque en plus. Ambroise pose son crayon. « Bon. Et ça rapporte quoi ? »
:::

:::carte ref=K04 kp=PORT-201.C3:courbe lire=def-carte figure=carte-vide titre="Judith déplie une carte"
Judith ne lit pas les bilans, elle lit les cartes. Elle punaise une feuille au mur du refuge. Vers la droite, la **volatilité** : ça bouge plus. Vers le haut, le **rendement espéré** : ça rapporte plus. « Voilà tes deux fonds. À toi : plante la punaise du mélange. »
--- apres ---
Compare avec Socle : même distance vers la droite, deux points plus haut. « En montagne », dit Judith, « on appelle ça camper juste sous un meilleur emplacement. »
:::

:::estompe ref=K05 kp=PORT-201.C3:courbe montrer=1 parties=b,c titre="La punaise des quarante pour cent"
Trois punaises, ce n'est pas encore un chemin. Judith en veut une autre, juste avant le milieu : $60$ % de Socle, $40$ % de Cimes.
--- etape but="La hauteur : une moyenne" ---
$0{,}6 \times 3 + 0{,}4 \times 7 = 4{,}6$ %.
--- etape but="La variance, avec son terme commun" ---
$0{,}36 \times 0{,}0064 + 0{,}16 \times 0{,}0256 - 0{,}48 \times 0{,}0032 = 0{,}004864$.
--- etape but="La volatilité : la racine" ---
$\sqrt{0{,}004864} \approx 7{,}0$ %.
--- apres ---
Tu as déjà lu ce nombre : c'était celui de $10$ % de Cimes. Deux mélanges, le même risque. L'un rapporte $3{,}4$ %, l'autre $4{,}6$ %. Garde-les en tête : l'un des deux est de trop.
:::

:::piege ref=K06 kp=PORT-201.C3:courbe confiance=oui titre="Le conseiller a une règle"
Le conseiller de la banque passe au refuge. Il relie Socle et Cimes d'un trait bien droit et lit $12$ % pour le moitié-moitié. Ta punaise, elle, est à $8$ %. L'un des deux se trompe de quatre points.
--- apres ---
Le trait suppose deux fonds qui bougent exactement ensemble. C'est le **pire** des cas. Dès que la corrélation descend sous $1$, le mélange passe à gauche du trait. Mais de combien ?
:::

:::carte ref=K07 kp=PORT-201.C3:courbe lire=prop-courbe figure=trois-chemins titre="Trois chemins entre deux punaises"
Mêmes fonds, mêmes parts : seule la corrélation change. Plus elle descend, plus le chemin se creuse vers la gauche :
$$\begin{aligned} V = {} & (1-x)^2\sigma_1^2 + x^2\sigma_2^2 \\ & + 2x(1-x)\rho\,\sigma_1\sigma_2 \end{aligned}$$
$x$ est la part du second fonds. Les hauteurs, elles, ne bougent pas. Lis le milieu du chemin central, puis vérifie-le.
:::

:::recap refs=K04,P1 titre="Sans regarder"
:::

## Le creux de la courbe {#S2}

:::predire ref=K08 kp=PORT-201.C3:variance-minimale titre="Là où l'on dort le mieux"
En poussant la part de Cimes, tu es passé par un creux sans t'arrêter. Judith veut son adresse exacte. Pas besoin de calculatrice : tu connais deux points à la même hauteur, et la courbe est une parabole.
--- apres ---
Le mélange le plus calme contient un quart du fonds le plus agité : $6{,}3$ % de volatilité, contre $8$ % pour Socle seul. Mais on ne t'offrira pas souvent deux points à la même hauteur.
:::

:::exemple ref=K09 kp=PORT-201.C3:variance-minimale pourquoi_apres=2 titre="Sans l'aide de la symétrie"
Même mélange, sans indice cette fois. Une inconnue, un trinôme, un sommet.
--- etape but="N'avoir qu'une seule inconnue" ---
Part de Cimes : $x$. Part de Socle : $1 - x$.
--- etape but="Développer la variance" ---
$0{,}0064(1-x)^2 + 0{,}0256x^2 - 0{,}0064x(1-x)$ $= 0{,}0384x^2 - 0{,}0192x + 0{,}0064$.
--- etape but="Aller au sommet" ---
$-\dfrac{b}{2a} = \dfrac{0{,}0192}{2 \times 0{,}0384} = 0{,}25$.
--- etape but="Lire le risque à cet endroit" ---
$V(0{,}25) = 0{,}004$, soit $6{,}3$ % de volatilité.
:::

:::carte ref=K10 kp=PORT-201.C3:variance-minimale titre="À toi : la preuve en désordre"
Judith te tend un feutre. « Refais-le avec des lettres, que je puisse m'en servir sans toi. » Tu avais tout noté sur cinq papiers. Un courant d'air les a mélangés.
--- apres ---
Si tu connais la dérivée, la dernière étape s'écrit aussi $V'(w_1) = 0$ : même équation, même réponse. Reste à voir à quoi ressemble la formule.
:::

:::carte ref=K11 kp=PORT-201.C3:variance-minimale lire=prop-minimum titre="La formule qui regarde l'autre"
Le mélange le moins risqué porte un nom : **portefeuille de variance minimale**. La part du titre $1$ y vaut
$$w_1^* = \frac{\sigma_2^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}}$$
En haut, la variance de **l'autre**. Essaie avec Socle et un troisième fonds, **Vallée** : de l'immobilier, sans lien avec Socle.
:::

:::estompe ref=K12 kp=PORT-201.C3:variance-minimale montrer=1 parties=b,c titre="Au dos de la feuille"
Judith retourne la carte. Au dos, deux anciens fonds de la fondation, A et B, presque jumeaux. « Ceux-là se ressemblent trop, les mélanger ne servait à rien », grogne Ambroise. Vérifie.
--- etape but="La covariance" ---
$0{,}65 \times 0{,}10 \times 0{,}12 = 0{,}0078$.
--- etape but="La part de B" ---
$\dfrac{0{,}01 - 0{,}0078}{0{,}01 + 0{,}0144 - 0{,}0156} = 0{,}25$.
--- etape but="La volatilité de l'ensemble" ---
$0{,}5625 \times 0{,}01 + 0{,}0625 \times 0{,}0144 + 0{,}375 \times 0{,}0078 = 0{,}00945$ ; racine : $9{,}7$ %.
--- apres ---
$9{,}7$ %, contre $10$ % pour A tout seul. Le gain est maigre, mais il existe, même entre fonds qui se ressemblent. Ambroise n'écoute plus : il a recopié la formule et calcule dans son coin. C'est rarement bon signe.
:::

:::piege ref=K13 kp=PORT-201.C3:variance-minimale confiance=oui titre="Ambroise calcule tout seul"
Il relève la tête, bouleversé. « Soixante-quinze pour cent de Cimes. C'est toi qui avais raison, Judith. » Elle regarde son résultat. Elle n'a pas besoin de regarder son calcul.
--- apres ---
Il avait mis en haut la variance de Socle pour trouver la part de Socle. C'est celle de l'autre qu'il faut. Garde ce contrôle, il prend deux secondes : au creux, le plus calme des deux pèse le plus.
:::

:::predire ref=K14 kp=PORT-201.C3:poids-hors-bornes confiance=oui titre="La recette de Judith"
Une crise passe. Socle et Cimes, qui se compensaient, se mettent à bouger dans le même sens. Judith ressort sa recette : « Dix pour cent de Cimes, ça calme. »
--- apres ---
La même pincée, qui calmait l'ensemble, l'agite. Entre une corrélation de $-0{,}25$ et une de $+0{,}6$, il y a donc un endroit précis où Cimes cesse d'aider. Où ?
:::

:::manipuler ref=K15 kp=PORT-201.C3:poids-hors-bornes modele=fonction famille=affine m=0.0256 p=-0.0128 x=-0.25 x_min=-1 x_max=1 x_pas=0.05 nom_x="corrélation" nom_y="pente du 1er pas" nom_zero="sans effet à" masquer=racines sans=formule titre="Tout se joue au premier pas"
Tu détiens Socle, et tu ajoutes un soupçon de Cimes. Cette droite dit comment part la variance. **Sous zéro, le premier pas calme. Au-dessus, il ajoute du risque.** Déplace la corrélation et trouve la frontière.
--- apres ---
$0{,}5$. Or $8/16$ font aussi $0{,}5$, et ce sont les deux volatilités. Hasard ? Deux autres fonds vont te le dire.
:::

:::carte ref=K16 kp=PORT-201.C3:poids-hors-bornes lire=prop-seuil titre="Le seuil"
Ce n'est pas un hasard. Un second titre, plus agité, réduit le risque du premier tant que
$$\rho < \frac{\sigma_1}{\sigma_2}$$
Regarde le haut de la formule, pour le titre $2$ : $\sigma_1^2 - \rho\,\sigma_1\sigma_2$. Au seuil, il s'annule : la meilleure dose est zéro.
:::

:::piege ref=K17 kp=PORT-201.C3:poids-hors-bornes confiance=oui titre="Moins vingt-cinq pour cent"
La corrélation grimpe encore : $0{,}75$. Ambroise tape la formule, la bonne cette fois. Il lit le résultat à voix haute : « Moins vingt-cinq pour cent de Cimes. » Puis il secoue la calculatrice.
--- apres ---
Un poids négatif a un sens : **vendre à découvert**, vendre un titre qu'on a emprunté. Si c'est interdit, on s'arrête au bord. Ambroise jubile : voilà enfin un cas où « tout en Socle » est le choix le moins risqué.
:::

:::recap refs=K11,K16,P2,P3 titre="Sans regarder"
:::

## Au-dessus, en dessous {#S3}

:::predire ref=K18 kp=PORT-201.C3:efficient figure=six-punaises titre="Le feutre rouge"
Le conseiller revient avec six propositions. Judith les punaise toutes, puis débouche un feutre rouge. « En haut à gauche, c'est mieux. Si quelqu'un fait mieux que toi, je te barre. »
--- apres ---
Il en reste trois. Entre elles, la carte se tait : la plus calme est aussi celle qui rapporte le moins. Ce tri au feutre a un nom, et il va coûter cher à Ambroise.
:::

:::carte ref=K19 kp=PORT-201.C3:efficient lire=def-efficient titre="Dominé, efficient"
Un portefeuille est **dominé** si un autre fait au moins aussi bien pour le risque et pour le rendement espéré, et mieux pour l'un des deux. Il est **efficient** si personne ne le domine. Tous les efficients ensemble forment la **frontière efficiente** (*efficient frontier*).
:::

:::carte ref=K20 kp=PORT-201.C3:efficient titre="À toi : passe le feutre sur la courbe"
Retour à Socle et Cimes, avec leur corrélation de $-0{,}25$. Chaque mélange est un point de la courbe. Barre tous ceux qui sont dominés. Judith veut savoir lesquels survivent.
--- apres ---
Tout le bas de la courbe est rouge. Et tout en bas, il y a la punaise d'Ambroise. « Vingt ans de prudence », dit-il, « et j'étais **dominé**. »
:::

:::piege ref=K21 kp=PORT-201.C3:efficient confiance=oui titre="Judith va trop vite"
Judith veut planter son piolet dans le creux, à $25$ % de Cimes. « Le moins risqué, donc le meilleur. On signe. » Pour la première fois, c'est Ambroise qui hésite.
--- apres ---
La carte élimine, elle ne choisit pas. $4$ % espérés pour $6{,}3$ % de volatilité, ou $5$ % pour $8$ % ? Les deux se défendent. Cela dépend de ce que la fondation peut supporter.
:::

:::pont ref=K22 kp=PORT-201.C3:efficient domaine=pro titre="Le même feutre, au rayon des tentes"
Judith doit aussi commander des tentes. Elle retourne le catalogue et dessine une autre carte : à gauche, léger ; en haut, solide au vent. Elle rebouche son café, débouche son feutre.
--- apres ---
En conception, ce qui reste s'appelle un **front de Pareto** : poids contre solidité, prix contre autonomie. On barre d'abord, sans discuter. On débat ensuite, sur ce qui reste.
:::

:::recap refs=K20,P4 titre="Sans regarder"
:::

## Trois fonds et un nuage {#S4}

:::predire ref=K23 kp=PORT-201.C3:frontiere-n confiance=oui figure=frontiere titre="Judith lève son feutre sur Vallée"
Il reste une punaise à part : Vallée, l'immobilier. Le moitié-moitié est à la même hauteur, deux points plus à gauche. Judith lève le feutre. Ambroise lui attrape le poignet : « Attends. »
--- apres ---
Le feutre barre un placement **tout seul**. Il ne dit rien de ce que Vallée apporte à côté des autres. Encore faut-il le prouver, et ta formule ne connaît que deux titres.
:::

:::estompe ref=K24 kp=PORT-201.C3:frontiere-n montrer=1 parties=b,c titre="Deux fonds dans une boîte"
Trois fonds, c'est un de trop. Alors triche : mets Socle et Cimes dans une boîte, à parts égales, et ferme le couvercle. Il ne reste que deux objets.
--- etape but="La covariance entre la boîte et Vallée" ---
$0{,}5 \times 0 + 0{,}5 \times 0{,}004 = 0{,}002$.
--- etape but="La part de Vallée" ---
$\dfrac{0{,}0064 - 0{,}002}{0{,}0064 + 0{,}01 - 0{,}004} \approx 35{,}5$ %.
--- etape but="Le risque, à 40 % de Vallée" ---
$0{,}36 \times 0{,}0064 + 0{,}16 \times 0{,}01 + 0{,}48 \times 0{,}002 = 0{,}004864$ ; racine : $7{,}0$ %.
--- apres ---
Ouvre la boîte : $30$ % de Socle, $30$ % de Cimes, $40$ % de Vallée. Toujours $5$ %, et le risque est tombé de $8$ à $7{,}0$ %. Vallée, dominée toute seule, améliore celui qui la dominait.
:::

:::python kp=PORT-201.C3:frontiere-n titre="Tout essayer"
```python
melanges = []
for socle in range(0, 101, 10):
    for cimes in range(0, 101 - socle, 10):
        vallee = 100 - socle - cimes
        melanges.append((socle, cimes, vallee))

print(melanges[1])
print(len(melanges))
```
```sortie
(0, 10, 90)
66
```
--- apres ---
$11 + 10 + 9 + \dots + 1 = 66$. À chaque mélange, son rendement espéré et sa volatilité : soixante-six punaises. Judith va manquer de mur.
:::

:::carte ref=K25 kp=PORT-201.C3:frontiere-n figure=nuage titre="Soixante-six punaises"
Chaque point est un mélange. À chaque hauteur, le plus à gauche est noirci : personne ne fait plus calme pour ce rendement. Regarde où est Vallée, toute seule. Puis remets dans l'ordre la recette de ce dessin.
--- apres ---
Un logiciel d'allocation suit la même idée, avec plus de fonds et des méthodes plus rapides. Il reste pourtant, parmi les points noirs du dessin, des punaises à barrer.
:::

:::piege ref=K26 kp=PORT-201.C3:frontiere-n confiance=oui titre="Le meilleur de son étage"
Le conseiller pointe un mélange à $4$ % de rendement espéré. « À cette hauteur, impossible de faire plus calme. » Il a raison. Judith ne rebouche pas son feutre pour autant.
--- apres ---
Être le plus calme **de son étage** ne suffit pas. La frontière efficiente commence au portefeuille de variance minimale et ne garde que ce qui est au-dessus. Tu as tout pour répondre à la toute première question.
:::

:::fichier nom=soixante-six-melanges.csv ref=K27 kp=PORT-201.C3:frontiere-n titre="La consigne d'Ambroise" corrige=soixante-six-melanges-corrige.xlsx
Pas plus de $8$ %. Le fichier donne les $66$ mélanges et leur rendement espéré. Ajoute une colonne : la volatilité, en %. C'est la racine de
$$64s^2 + 256c^2 + 100v^2 - 64sc + 80cv$$
où $s$, $c$ et $v$ sont les trois parts, en décimal.
Dix minutes, dans ton tableur.
--- apres ---
$30$ % de Socle, $40$ % de Cimes, $30$ % de Vallée : le conseil vote à l'unanimité. Ambroise plante la dernière punaise lui-même. Fin de l'histoire ? Un an passe.
:::

:::predire ref=K28 kp=PORT-201.C3:limites titre="Personne n'a rien touché"
Un an plus tard, les trois parts sont exactement les mêmes. Mais Socle et Cimes, qui se compensaient, bougent maintenant dans le même sens. Ambroise rouvre son cahier à la page « pas plus de $8$ % ».
--- apres ---
$9{,}0$ %. La consigne est dépassée, et personne n'a passé un seul ordre. Le calcul était juste. C'est la corrélation qui a changé. D'ailleurs, d'où la sortait-on ?
:::

:::estompe ref=K29 kp=PORT-201.C3:limites montrer=1 parties=b,c titre="Deux analystes honnêtes"
D'une estimation. Judith demande donc celle de deux autres fonds à deux analystes. L'un regarde ces dernières années, l'autre les précédentes. Ils trouvent $0{,}7$ et $0{,}9$. À peine deux dixièmes d'écart.
--- etape but="Première covariance" ---
$0{,}7 \times 0{,}20 \times 0{,}25 = 0{,}035$.
--- etape but="La part de B, pour le premier" ---
$\dfrac{0{,}04 - 0{,}035}{0{,}04 + 0{,}0625 - 0{,}07} \approx 0{,}15$.
--- etape but="La part de B, pour le second" ---
$\dfrac{0{,}04 - 0{,}045}{0{,}04 + 0{,}0625 - 0{,}09} = -0{,}4$.
--- apres ---
L'un achète B, l'autre le vend à découvert. Personne n'a triché. Quand deux fonds se ressemblent, la formule amplifie la moindre erreur d'estimation. Deux décimales à l'écran ne font pas deux décimales de vérité.
:::

:::classer ref=K30 kp=PORT-201.C3:limites titre="Quatre mains levées"
Retour au conseil. Judith a accroché la carte. Quatre mains se lèvent, quatre objections. Aucune n'est bête : chacune vise une hypothèse que le calcul n'avait pas dite tout haut.
--- apres ---
Ambroise recopie les quatre remarques au bas de la feuille. C'est la légende. Une carte sans légende, on s'y perd avec beaucoup d'assurance.
:::

:::recap refs=K28,P5 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K31 kp=PORT-201.C3:poids-hors-bornes titre="À toi : la pincée qui calme"
Une table, deux chaises, aucune calculatrice. On te donne deux nombres et on attend de voir si tu en demandes un troisième. Pense au premier pas.
:::

:::carte ref=K32 kp=PORT-201.C3:limites titre="À toi : trop beau"
« Prenons un cas simple. » Il sourit. Méfie-toi de ce sourire : le calcul prend trente secondes, et la vraie question vient après.
:::

:::carte ref=K33 kp=PORT-201.C3:frontiere-n titre="À toi : trois titres, une formule pour deux"
On te tend la craie. Trois titres au tableau, et tu n'as de formule que pour deux. Tu as déjà vu quelqu'un s'en sortir en trichant un peu.
:::

:::carte ref=K34 kp=PORT-201.C3:variance-minimale titre="À toi : un seul nombre"
« Je ne vous donne ni les volatilités, ni la corrélation. » Il écrit un pourcentage et repose son stylo. Tu as déjà croisé cette question, un curseur à la main.
:::

:::carte ref=K35 kp=PORT-201.C3:limites titre="À toi : le client mécontent"
Dernière question. Aucun calcul. Un client accuse ton outil, et l'on veut entendre comment tu lui réponds sans te cacher derrière la machine.
--- apres ---
Un dernier regard sur la carte. Tous ses points bougent. Et si la fondation pouvait aussi **prêter** une part de sa réserve à un taux connu d'avance ? Cette punaise-là irait tout contre le bord gauche. De là, on tirerait une ligne droite. C'est le chapitre suivant.
:::
