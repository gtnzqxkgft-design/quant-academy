## La pente, un prix par unité {#S1}

:::mission ref=K01 kp=MATH-102.C2:interpolation retour=S5 titre="Le taux à 18 mois n'est affiché nulle part"
Les marchés ne cotent que quelques durées. Le reste, il faut le construire. Réponds et indique ta confiance : la correction vient à la fin.
--- apres ---
$2{,}4$ % plus une demi-année à $0{,}4$ point par an. Un quant fait ce calcul plusieurs fois par jour : entre deux prix connus, il tend une droite. Tu sais maintenant aussi quand il ne faut **pas** le faire.
:::

:::predire ref=K02 kp=MATH-102.C2:pente confiance=oui titre="Le plus nerveux des deux"
Deux gains, deux mouvements d'indice différents.
--- apres ---
Un gain seul ne dit rien : il faut le rapporter à ce qui a bougé. Ce quotient s'appelle une pente.
:::

:::carte ref=K03 kp=MATH-102.C2:pente lire=def-pente figure=pente-triangle titre="La pente, en une division"
$$m = \dfrac{y_2 - y_1}{x_2 - x_1}$$
Variation de $y$ divisée par variation de $x$ : de combien $y$ change quand $x$ avance de $1$. Son unité est celle de $y$ **par** unité de $x$ : euros par heure, euros par point.
:::

:::exemple kp=MATH-102.C2:pente ref=K04 pourquoi_apres=2 titre="Le réservoir d'un avion, résolu"
Exemple fictif. $18$ tonnes de carburant après $1$ h de vol, $11$ tonnes après $3$ h. À quel rythme le réservoir change-t-il ?
--- etape but="Variation de la quantité" ---
$11 - 18 = -7$ tonnes.
--- etape but="Variation du temps" ---
$3 - 1 = 2$ heures.
--- etape but="Diviser" ---
$\dfrac{-7}{2} = -3{,}5$ tonnes par heure.
:::

:::estompe ref=K05 kp=MATH-102.C2:pente montrer=1 parties=b,c titre="La pente d'une option, avec de l'aide"
Sur un petit intervalle, on remplace la courbe du prix d'une option par une droite. Sa pente a un nom de métier : le **delta**.
--- etape but="Variation de l'option" ---
$7{,}30 - 6{,}20 = 1{,}10$ €.
--- etape but="Diviser par celle de l'action" ---
$\dfrac{1{,}10}{2} = 0{,}55$ € par euro.
--- etape but="Utiliser la pente" ---
$0{,}55 \times 0{,}60 = 0{,}33$ €.
:::

:::carte ref=K07 kp=MATH-102.C2:affine-ou-non lire=prop-affine titre="Affine, ou presque ?"
Une fonction **affine** s'écrit $f(x) = mx + p$. Entre deux points quelconques, sa pente est toujours $m$. Un tableau où la pente change ne vient donc pas d'une fonction affine. Vérifie aussi les pas de $x$.
:::

:::piege ref=K06 kp=MATH-102.C2:affine-ou-non confiance=oui titre="La facture qui ne double pas"
--- apres ---
Une partie fixe ne se multiplie pas. « Affine » contient « proportionnel », mais l'inverse est faux : la proportion demande une droite qui passe par l'origine.
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## Une droite par deux points {#S2}

:::manipuler modele=fonction famille=affine ref=K08 kp=MATH-102.C2:equation titre="Attrape les deux points" m=0.5 m_min=-3 m_max=3 m_pas=0.5 p=0 p_min=-6 p_max=6 p_pas=1 x=2 x_min=0 x_max=8 x_pas=1 y_min=-10 y_max=10 sans=racines
Règle $m$ et $p$ pour que la droite passe par les deux points de la question. Contrôle chacun en déplaçant $x$.
--- apres ---
$m$ fait pivoter la droite, $p$ la fait glisser. Deux points, deux réglages : une seule droite convient.
:::

:::carte ref=K09 kp=MATH-102.C2:equation lire=prop-equation titre="Trouver p sans tâtonner"
$p$ est l'**ordonnée à l'origine** : la hauteur en $x = 0$. Quand on connaît la pente, un point suffit. Il est sur la droite, donc $y_1 = m x_1 + p$. Une seule inconnue reste.
:::

:::exemple kp=MATH-102.C2:equation ref=K10 pourquoi_apres=3 titre="De deux points à l'équation, résolu"
La droite passe par $(-2 ; 9)$ et $(4 ; -3)$.
--- etape but="La pente" ---
$\dfrac{-3 - 9}{4 - (-2)} = \dfrac{-12}{6} = -2$.
--- etape but="L'ordonnée à l'origine, avec le premier point" ---
$9 = -2 \times (-2) + p$, donc $p = 5$.
--- etape but="L'équation" ---
$y = -2x + 5$.
:::

:::estompe ref=K11 kp=MATH-102.C2:equation montrer=1 parties=b,c titre="Étalonner un capteur, avec de l'aide"
En physique, deux mesures connues suffisent à étalonner un capteur. La pente est faite.
--- etape but="La pente" ---
$\dfrac{1{,}7 - 0{,}7}{60 - 10} = 0{,}02$ V par degré.
--- etape but="La tension à 0 °C" ---
$0{,}7 - 0{,}02 \times 10 = 0{,}5$ V.
--- etape but="Remonter à la température" ---
$\dfrac{1{,}1 - 0{,}5}{0{,}02} = 30$ °C.
:::

:::piege ref=K12 kp=MATH-102.C2:equation confiance=oui titre="Un point à gauche de zéro"
--- apres ---
La hauteur donnée n'est presque jamais $p$. Contrôle toujours en remplaçant $x$ par l'abscisse du point.
:::

:::pont ref=K13 kp=MATH-102.C2:equation domaine=finance titre="Le taux monte, l'obligation baisse"
Une obligation verse des sommes fixées d'avance. Si les nouveaux prêts rapportent plus, l'ancienne vaut moins : la pente est négative.
--- apres ---
La vraie courbe est un peu creusée, mais une droite suffit pour un petit mouvement. Cette pente, divisée par $100$, donne la perte pour $0{,}01$ point : c'est la première mesure de risque d'un portefeuille d'obligations.
:::

:::pont ref=K14 kp=MATH-102.C2:equation domaine=ia titre="Ce qu'une droite n'explique pas"
Une régression linéaire choisit $m$ et $p$ pour passer au plus près d'un nuage de points. L'écart entre le réel et le prévu s'appelle un **résidu**.
--- apres ---
Un résidu positif : plus cher que prévu. Le chapitre suivant montre comment choisir $m$ et $p$ : en rendant la somme des carrés des résidus la plus petite possible.
:::

:::recap refs=K09/2,P2 titre="Sans regarder"
:::

## Entre deux points {#S3}

:::predire ref=K15 kp=MATH-102.C2:interpolation confiance=oui titre="Le cours de mardi"
Deux cours connus, des cours perdus entre les deux.
--- apres ---
On compte des **pas**, pas des jours cités : de lundi à vendredi, quatre pas. Et une valeur interpolée n'est pas une donnée : ne l'enregistre jamais comme une vraie clôture.
:::

:::carte ref=K16 kp=MATH-102.C2:interpolation lire=prop-interpolation figure=courbe-taux titre="Interpoler"
La courbe des taux donne quelques points. Entre deux points connus, on suppose que la valeur suit une droite : pars du premier et avance.
$$y = y_1 + (x - x_1) \times m$$
:::

:::exemple kp=MATH-102.C2:interpolation ref=K17 pourquoi_apres=1 titre="La même chose, avec des poids"
Exemple fictif. $2{,}6$ % à $3$ ans, $3{,}4$ % à $7$ ans. Quel taux à $4$ ans ?
--- etape but="Part du chemin parcourue" ---
$\dfrac{4 - 3}{7 - 3} = 0{,}25$.
--- etape but="Pondérer" ---
$0{,}75 \times 2{,}6 + 0{,}25 \times 3{,}4$.
--- etape but="Calculer" ---
$1{,}95 + 0{,}85 = 2{,}8$ %.
:::

:::python kp=MATH-102.C2:interpolation titre="Une droite, quatre durées"
```python
pente = (3.0 - 1.8) / (5 - 2)
for x in [2, 2.5, 4, 5]:
    t = 1.8 + (x - 2) * pente
    print(x, round(t, 2))
```
```sortie
2 1.8
2.5 2.0
4 2.6
5 3.0
```
--- apres ---
On connaît le taux à $2$ ans, $1{,}8$ %, et à $5$ ans, $3$ %. La boucle remplit les durées qui manquent, et la première et la dernière ligne redonnent les deux taux connus : c'est le contrôle à faire à chaque fois.
:::

:::carte ref=K20 kp=MATH-102.C2:interpolation titre="L'unité des taux"
Sur les taux, un écart de $0{,}01$ point de pourcentage compte déjà : c'est un **point de base**. Un écart entre deux taux se dit en points de base, jamais en pour cent : « le taux monte de 10 % » serait ambigu.
:::

:::estompe ref=K18 kp=MATH-102.C2:interpolation montrer=1 parties=b,c titre="À l'envers : ce que le prix suppose"
Le prix est connu, l'hypothèse est cachée. La trouver s'appelle calculer la **volatilité implicite**.
--- etape but="Le prix d'un point de volatilité" ---
$\dfrac{5{,}30 - 4{,}10}{24 - 20} = 0{,}30$ €.
--- etape but="Le prix qui manque" ---
$5 - 4{,}10 = 0{,}90$ €.
--- etape but="La volatilité" ---
$20 + \dfrac{0{,}90}{0{,}30} = 23$ %.
:::

:::piege ref=K19 kp=MATH-102.C2:interpolation confiance=oui titre="Trente ans plus loin"
--- apres ---
Interpoler reste entre deux points connus. Prolonger, c'est parier que rien ne changera. Une droite ajustée sur trois bonnes années peut promettre n'importe quoi.
:::

:::recap refs=K16/2,P3 titre="Sans regarder"
:::

## Deux droites se croisent, plusieurs positions s'ajoutent {#S4}

:::manipuler modele=fonction famille=affine ref=K21 kp=MATH-102.C2:intersection titre="Deux courtiers" m=0.2 p=1 compare=affine compare_m=0 compare_p=5 x=5 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=10 nom_x="centaines d'euros" nom_y=frais nom_a="courtier B" nom_b="courtier A" unite_y=€ masquer=compare sans=racines
Fais monter le montant de l'ordre et suis les frais du courtier B. Le courtier A, lui, prend toujours la même somme.
--- apres ---
Avant le croisement, B gagne ; après, c'est A. La question « lequel est le moins cher ? » n'a pas de réponse sans le montant.
:::

:::exemple kp=MATH-102.C2:intersection ref=K22 pourquoi_apres=3 titre="Louer ou acheter, résolu"
Exemple fictif. Louer un serveur : $2$ € par heure. L'acheter : $900$ €, puis $0{,}20$ € par heure.
--- etape but="Écrire les deux coûts" ---
Louer : $2x$. Acheter : $900 + 0{,}2x$.
--- etape but="Égaler" ---
$2x = 900 + 0{,}2x$, donc $1{,}8x = 900$.
--- etape but="Conclure" ---
$x = \dfrac{900}{1{,}8} = 500$ heures.
:::

:::piege ref=K28 kp=MATH-102.C2:intersection confiance=oui titre="Deux forfaits"
--- apres ---
L'algèbre donne toujours un nombre ; c'est à toi de dire s'il existe dans la situation. Ici, il répond « jamais ».
:::

:::predire ref=K23 kp=MATH-102.C2:exposition confiance=oui titre="Vendre ce qu'on n'a pas"
Une droite peut descendre : celle d'une position vendue.
--- apres ---
Vendre à découvert, c'est détenir un nombre **négatif** de titres. La formule du gain ne change pas, seul le signe de $n$ change.
:::

:::carte ref=K24 kp=MATH-102.C2:exposition lire=prop-exposition titre="Les pentes s'ajoutent"
Le gain de $n$ titres est une fonction affine du cours, de pente $n$ : positive si on les détient, négative si on les a vendus à découvert. Pour tout un portefeuille, on additionne les pentes. La somme s'appelle l'**exposition**.
:::

:::manipuler modele=fonction famille=affine ref=K27 kp=MATH-102.C2:exposition titre="Le bon côté de la baisse" m=10 m_min=-30 m_max=30 m_pas=5 p=0 x=-3 x_min=-5 x_max=5 y_min=-150 y_max=150 nom_x="variation du cours" nom_y=gain unite_x=€ unite_y=€ sans=racines
Ici, $m$ est le nombre de titres. Fais-le passer sous zéro et regarde ce que devient le gain quand le cours baisse.
--- apres ---
Une droite qui descend transforme une baisse en gain. Et une hausse en perte, sans limite : c'est ce qui rend la vente à découvert plus dangereuse qu'un achat.
:::

:::estompe ref=K25 kp=MATH-102.C2:exposition montrer=1 parties=b,c titre="Annuler la pente, avec de l'aide"
**Se couvrir** (*hedge*), c'est ramener l'exposition à zéro.
--- etape but="La pente des options" ---
$50 \times 0{,}4 = 20$ € par euro.
--- etape but="La pente totale" ---
$20 - 5 = 15$ € par euro.
--- etape but="Ce qu'il faut encore vendre" ---
$15$ actions.
:::

:::pont ref=K26 kp=MATH-102.C2:exposition domaine=finance titre="Le bêta est une pente"
Le rendement d'un fonds, face à celui de son indice : la pente s'appelle le **bêta**, l'ordonnée à l'origine l'**alpha**.
--- apres ---
Avec un bêta au-dessus de $1$, le fonds amplifie l'indice, à la hausse comme à la baisse. L'alpha est ce que tout le monde cherche. Deux jours ne prouvent rien : il faut des centaines de points et des tests statistiques.
:::

:::recap refs=K24/2,P4 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::piege ref=K29 kp=MATH-102.C2:pente confiance=oui titre="Trois heures et quart"
Réponds de tête, puis vérifie avec un dessin.
--- apres ---
La petite aiguille n'attend pas : elle avance de $0{,}5$° par minute. Deux mouvements réguliers, ce sont deux fonctions affines du temps. On les compare au même instant, depuis la même origine.
:::

:::carte ref=K30 kp=MATH-102.C2:intersection titre="À toi : le prochain rendez-vous"
Même horloge, question plus dure. Tape une fraction, ou un nombre décimal.
--- apres ---
Ne suis pas deux aiguilles, suis leur **écart** : il grandit de $5{,}5$° par minute et doit faire un tour complet. Avec deux prix qui bougent ensemble, un quant fait pareil : il regarde la différence.
:::

:::carte ref=K31 kp=MATH-102.C2:interpolation titre="À toi : la balance des prix"
Il existe une solution en une ligne, sans équation.
--- apres ---
Tes $300$ titres sont à $4$ € au-dessus de la moyenne visée, les nouveaux à $2$ € au-dessous : il en faut deux fois plus. Une moyenne plus basse ne rend pas l'action meilleure pour autant.
:::

:::carte ref=K32 kp=MATH-102.C2:exposition titre="À toi : ne plus dépendre du cours"
Traduis d'abord la phrase en langage de droites.
--- apres ---
« Ne plus dépendre du cours » se traduit par « pente nulle ». On calcule la pente du produit, puis on l'annule avec des actions vendues. Un vendeur d'options refait ce calcul dès que le cours a bougé.
:::

:::piege ref=K33 kp=MATH-102.C2:exposition confiance=oui titre="Le prix sans la probabilité"
Il manque une information, la chance que l'action monte. Demande-toi si elle est nécessaire.
--- apres ---
Un peu d'action et un emprunt donnent la même somme que le billet, dans les deux cas. Même résultat, donc même prix : la chance que l'action monte ne sert à rien. Les modèles d'options partent de cette idée.
:::
