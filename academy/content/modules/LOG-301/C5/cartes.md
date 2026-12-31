## 0,4 dépôt {#S1}

:::mission ref=K01 kp=LOG-301.C5:oui retour=S2 titre="Un demi-entrepôt, ou presque"
Tu relis la ligne deux fois. La virgule est bien là. Le calcul est juste, et la phrase n'a aucun sens.
--- apres ---
**Ouvrir, signer, embaucher : les grandes décisions ne se coupent pas en morceaux.** On sait les écrire avec des 0 et des 1. On ne sait pas les résoudre d'un coup : il y a trop de cas. On apprend donc à en éliminer des millions sans les regarder.
:::

:::predire ref=K02 kp=LOG-301.C5:borne titre="Vingt interrupteurs"
Une carte de France, vingt points. Chacun s'allume ou s'éteint. Rien de très grand, à première vue.
--- apres ---
**Doubler, encore et encore, dépasse toutes les machines.** À soixante points, un milliard d'essais par seconde demanderait plus de trente ans. L'astuce ne sera pas d'aller plus vite, mais d'essayer moins.
:::

## Oui ou non, en nombres {#S2}

:::estompe ref=K03 kp=LOG-301.C5:oui montrer=0 titre="Ce que coûte ce plan"
**L'idée** : le transport dépend des palettes, le loyer dépend de la décision.
--- etape but="La route" ---
Quatre livraisons à additionner.
--- etape but="Les murs" ---
Deux dépôts ouverts, un fermé.
--- etape but="Tout ensemble" ---
Une journée entière.
:::

:::piege ref=K04 kp=LOG-301.C5:oui confiance=oui titre="Deux euros par palette"
Sa division est juste. Son tableau est propre. Les jours de grand départ, il tombe même au centime près.
--- apres ---
**Un coût fixe étalé ment dès que le volume change.** C'est vrai d'un loyer, d'un abonnement ou du réglage d'une machine. Demande toujours : « et avec dix fois moins ? ».
:::

:::exemple ref=K05/3 kp=LOG-301.C5:oui pourquoi_apres=1 titre="Le point où tout bascule"
A : 150 € puis 1 € par palette. B : 90 € puis 5 €.
--- etape but="Le retard de A" ---
$150 - 90 = 60$ €.
--- etape but="Ce qu'il rattrape" ---
4 € par palette, donc $60 \div 4 = 15$ palettes. En dessous, B gagne. Au-dessus, c'est A. À cinq palettes par jour ou à cinquante, la bonne réponse n'est pas la même : demande le volume avant de donner un avis.
:::

:::carte ref=K06 kp=LOG-301.C5:oui lire=def-binaire titre="Si Sud, alors Nord"
Une phrase de réunion, à faire tenir en six caractères.
:::

:::predire ref=K07 kp=LOG-301.C5:oui titre="Un transporteur difficile"
Il ne se déplace pas pour trois palettes. Il a été clair, et il a raccroché.
--- apres ---
**Zéro, un trou, puis dix et plus.** On l'écrit $q \ge 10\,y$ et $q \le 60\,y$. Si $y = 0$, les deux lignes imposent zéro. Si $y = 1$, on est entre dix et soixante.
:::

:::carte ref=K08 kp=LOG-301.C5:oui titre="La ligne qui relie"
D'un côté des palettes, de l'autre une clé dans une serrure. Une limite tient les deux ensemble.
:::

:::recap refs=P1,K05/1 kp=LOG-301.C5:oui titre="Loyer, puis palettes"
:::

## Relâcher pour borner {#S3}

:::carte ref=K09 kp=LOG-301.C5:borne lire=def-relachement titre="Des projets en morceaux"
On sait bien que c'est impossible. On fait le calcul quand même, et il est très utile.
:::

:::estompe ref=K10 kp=LOG-301.C5:borne montrer=0 titre="Trois projets, dix euros"
**L'idée** : assez petit pour tout essayer, assez grand pour se tromper.
--- etape but="Les cas" ---
Oui ou non, trois fois.
--- etape but="Le meilleur" ---
Élimine d'abord ceux qui coûtent trop cher.
--- etape but="Le plafond" ---
Cinq sixièmes d'un projet : absurde, et précieux.
:::

:::piege ref=K11 kp=LOG-301.C5:borne confiance=oui titre="Presque un"
0,83. Il ne manque pas grand-chose. Il a déjà la main sur la touche « arrondir ».
--- apres ---
**Arrondir, c'est décider sans vérifier.** Pour de grandes quantités, l'erreur est petite. Pour des décisions, elle peut rendre le plan impossible, ou te faire manquer un choix qui ne ressemble en rien au plan relâché.
:::

:::exemple ref=K12/3 kp=LOG-301.C5:borne pourquoi_apres=1 titre="Un plafond en une ligne"
Le premier projet rapporte 90. Il reste 1. Le suivant coûte 4 et rapporte 50.
--- etape but="La part payée" ---
$1 \div 4 = 0{,}25$ du projet.
--- etape but="Le plafond" ---
$90 + 0{,}25 \times 50 = 102{,}5$. Si tous les gains sont des nombres entiers, le vrai maximum ne dépasse même pas 102. Une petite remarque comme celle-là coupe parfois une branche de plus.
:::

:::carte ref=K13 kp=LOG-301.C5:borne titre="Tout essayer, en neuf lignes"
Une liste avec un seul cas : ne rien faire. Puis elle double, à chaque projet.
:::

:::manipuler ref=K14 kp=LOG-301.C5:borne modele=fonction famille=exponentielle u0=1 taux=1 x=2 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=600 niveau=256 nom_x="dépôts possibles" nom_y="nombre de plans" sans=formule masquer=antecedent titre="La courbe qui se redresse"
Ajoute un dépôt à la fois. Regarde ce que fait le nombre de plans, au début, puis à la fin.
:::

:::recap refs=P2,K12/1 kp=LOG-301.C5:borne titre="Des cas, et un plafond"
:::

## Couper des branches {#S4}

:::predire ref=K15 kp=LOG-301.C5:branche titre="Cinq cent mille plans"
Il faudrait la nuit pour les passer en revue. Tu as une information sur eux, une seule.
--- apres ---
**Savoir qu'on ne peut pas mieux faire suffit pour ne pas chercher.** Tu fais déjà cela dans la vie : si aucun appartement de la rue n'est sous ton budget, tu ne visites pas.
:::

:::estompe ref=K16 kp=LOG-301.C5:branche montrer=0 titre="Un arbre à cinq nœuds"
**L'idée** : une question à la fois, et un plafond dans chaque branche.
--- etape but="On interdit A" ---
Deux projets restent.
--- etape but="On impose A" ---
On prend ensuite le plus rentable, en partie.
--- etape but="On impose A, on interdit B" ---
Compare ce plafond au meilleur choix déjà trouvé.
:::

:::exemple ref=K17/3 kp=LOG-301.C5:branche pourquoi_apres=1 titre="Deux pour cent d'ignorance"
Plan : 250 €. Borne : 245 €.
--- etape but="La différence" ---
$250 - 245 = 5$ €.
--- etape but="Comparée au plan" ---
$5 \div 250 = 2\ \%$. Si le plan sert une seule fois, ces 5 € ne valent pas une heure d'attente. S'il sert chaque jour pendant dix ans, refais le compte.
:::

:::carte ref=K18 kp=LOG-301.C5:branche titre="Un bon départ"
Tu as déjà un plan, celui de tous les jours. Tu hésites à le montrer au programme.
:::

:::carte ref=K19 kp=LOG-301.C5:branche lire=prop-coupe titre="La méthode de 1960"
Deux mots pour toute la recette : couper, comparer. Il reste à les mettre en ordre.
:::

:::piege ref=K20 kp=LOG-301.C5:branche confiance=oui titre="Deux pour cent à prendre"
Il a déjà noté la somme dans la marge du budget. Il a l'air content.
--- apres ---
**Un écart mesure ce que l'on ne sait pas encore.** Dis-le ainsi : « nous sommes à 2 % du meilleur, au pire ». C'est une garantie, pas une promesse.
:::

:::recap refs=P3,K17/1 kp=LOG-301.C5:branche titre="L'écart, en pour cent"
:::

## Écrire serré {#S5}

:::predire ref=K21 kp=LOG-301.C5:serre titre="Un loyer d'un euro quatre-vingts"
La limite est juste. Le modèle est juste. Le programme a trouvé un passage auquel tu n'avais pas pensé.
--- apres ---
**Le problème relâché profite de chaque largesse.** Plus la limite est lâche, plus il triche, et plus sa borne est loin de la vérité. On ne peut pas l'empêcher de tricher, mais on peut lui laisser moins de place.
:::

:::estompe ref=K22 kp=LOG-301.C5:serre montrer=0 titre="Trois valeurs de M"
**L'idée** : il choisit le plus petit $y$ qui laisse passer 15 palettes.
--- etape but="Une limite large" ---
Quinze sur soixante.
--- etape but="Une limite juste" ---
Quinze sur quinze.
--- etape but="Une limite énorme" ---
Quinze sur mille.
:::

:::carte ref=K23 kp=LOG-301.C5:serre lire=prop-serre titre="Trois lignes, ou douze"
Les deux modèles acceptent exactement les mêmes plans entiers. Un collègue préfère le plus court.
:::

:::exemple ref=K24/3 kp=LOG-301.C5:serre pourquoi_apres=1 titre="Le loyer oublié"
Loyer 300 €, 12 palettes, limite $q \le 80\,y$.
--- etape but="La part ouverte" ---
$12 \div 80 = 0{,}15$.
--- etape but="Le loyer compté" ---
$0{,}15 \times 300 = 45$ €. Le modèle oublie 255 € sur 300. Si ce magasin ne demande que 12 palettes, écris 12 à la place de 80 pour cette route : l'oubli disparaît.
:::

:::piege ref=K25 kp=LOG-301.C5:serre confiance=oui titre="Un million, par prudence"
Il a tapé les six zéros sans hésiter. Il t'explique que c'est une habitude de prudence.
--- apres ---
**La prudence, ici, c'est de connaître ses nombres.** Combien peut-il partir au maximum de ce dépôt ? Pose la question au chef de quai. Sa réponse est ton $M$.
:::

:::carte ref=K26 kp=LOG-301.C5:serre titre="Trop serré"
Quarante, c'est ce qui part d'habitude. Le modèle affiche « optimal » sans protester.
:::

:::recap refs=P4,K24/1 kp=LOG-301.C5:serre titre="Ce que compte le modèle relâché"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-301.C5:oui titre="« Zéro ou un, pour quoi faire ? »"
Une question d'échauffement. Un exemple vaut mieux qu'une définition.
--- apres ---
**Donne une décision, un coût fixe et une règle.** « Ouvrir Lyon, 120 € par jour, et seulement si Paris est ouvert. » Trois idées en une phrase, et tout le monde a compris.
:::

:::carte ref=K28 kp=LOG-301.C5:borne titre="« Arrondissez, non ? »"
La question a l'air innocente. Elle sépare ceux qui ont essayé des autres.
:::

:::piege ref=K29 kp=LOG-301.C5:branche confiance=oui titre="« Toute la nuit ? »"
Le ventilateur souffle. On te demande s'il faut éteindre.
--- apres ---
**Compare toujours l'écart à l'erreur des données.** Chercher le dernier pour cent sur des demandes connues à dix pour cent près, c'est polir une planche que l'on va scier.
:::

:::carte ref=K30 kp=LOG-301.C5:serre titre="« Deux jours, déjà »"
On t'appelle parce que c'est lent. On s'attend à ce que tu demandes une machine.
:::

:::recap refs=K24/2 kp=LOG-301.C5:serre titre="Encore un loyer oublié"
:::
