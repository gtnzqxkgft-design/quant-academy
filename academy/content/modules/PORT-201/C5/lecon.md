## Quatre fiches sur un bureau {#S1}

:::presentation
Un titre très agité devrait-il rapporter beaucoup ? Pas forcément. Tu vas mesurer ce qu'un titre apporte vraiment au risque d'un gros portefeuille, en tirer le rendement que l'on peut exiger de lui, puis t'en servir pour juger un gérant. Tu termineras en estimant un bêta toi-même, sur soixante mois, avec sa marge d'erreur.
:::

:::objectifs
- Calculer un bêta de deux façons, et dire ce qu'il mesure.
- Calculer le rendement requis par le MEDAF, et expliquer pourquoi seul le bêta est payé.
- Calculer un alpha de Jensen, les bonnes années comme les mauvaises.
- Estimer un bêta et un alpha par une droite, et dire à combien près ils sont connus.
:::

Les sociétés et les fonds de ce chapitre sont des exemples fictifs. Un seul nombre vient du monde réel : la baisse du S&P 500 en 2022. Les rendements sont annuels, sauf mention contraire. Impôts et frais sont laissés de côté.

Une caisse de retraite détient déjà deux cents titres. Quatre fiches arrivent sur le bureau. Le marché est attendu à $8$ %, avec une volatilité de $15$ % ; un placement sans risque donne $3$ %.

| Société | Activité | Volatilité | Corrélation avec le marché |
|---|---|---|---|
| Fontelle | service des eaux | $25$ % | $0{,}3$ |
| Toile | cinémas | $24$ % | $0{,}5$ |
| Silcane | puces | $40$ % | $0{,}6$ |
| Ombrel | mine d'or | $30$ % | $-0{,}1$ |

Faut-il se méfier de la plus agitée ? Prends un fonds qui copie le marché et remplace un dixième de ses titres par du Fontelle, bien plus agitée que lui. La volatilité du fonds passe de $15$ % à environ $14{,}4$ % : elle **baisse**. La volatilité d'un titre ne dit donc pas ce qu'il apporte.

Sépare-la en deux. Une part suit le marché : corrélation × volatilité, c'est l'**ombre** du titre sur le marché. Le reste, la part propre, se compense avec celle des autres titres. Pour un gros portefeuille, seule l'ombre compte.

:::definition id=def-beta titre="Le bêta"
Soit $R_i$ le rendement d'un titre, $R_m$ celui du marché, de volatilité $\sigma_m > 0$, et $\rho_i$ leur corrélation. Le **bêta** (*beta*) du titre est
$$\beta_i = \frac{\mathrm{Cov}(R_i, R_m)}{\sigma_m^2} = \frac{\rho_i\,\sigma_i}{\sigma_m}.$$

Le bêta du marché vaut $1$, celui d'un placement sans risque $0$. Le bêta d'un portefeuille est la moyenne des bêtas de ses titres, pondérée par leurs poids.
:::

C'est aussi la sensibilité au marché. Si $R_i = a_i + \beta_i R_m + e_i$, avec une part propre $e_i$ sans lien avec $R_m$, alors $\mathrm{Cov}(R_i, R_m) = \beta_i\,\sigma_m^2$ : la constante et la part propre disparaissent.

:::exemple titre="Les quatre bêtas"
Range les quatre sociétés par bêta croissant.

--- solution ---
1. Ombrel : $-0{,}1 \times 30 = -3$ points, donc $-3 / 15 = -0{,}2$.
2. Fontelle : $0{,}3 \times 25 = 7{,}5$ points, donc $7{,}5 / 15 = 0{,}5$.
3. Toile : $0{,}5 \times 24 = 12$ points, donc $12 / 15 = 0{,}8$.
4. Silcane : $0{,}6 \times 40 = 24$ points, donc $24 / 15 = 1{,}6$.

Ombrel était deuxième par volatilité ; elle est dernière par bêta.
:::

:::attention
Un bêta parle d'une moyenne. Si le marché rapporte dix points de moins que prévu, un titre de bêta $0{,}8$ en rapporte huit de moins **en moyenne**. Une année donnée, sa part propre peut tout recouvrir.
:::

:::point id=P1 type=nombre reponse="0.9"
Exemple fictif. Une action a une volatilité de $36$ % et une corrélation de $0{,}5$ avec le marché, dont la volatilité est de $20$ %. Quel est son bêta ?
:::

## Le prix du risque {#S2}

Combien Toile doit-elle rapporter ? Fabrique son **jumeau** : un mélange de marché et de sans-risque qui a le même bêta. Pour $0{,}8$, il faut $80$ % de marché et $20$ % sans risque. Il rapporte $0{,}8 \times 8 + 0{,}2 \times 3 = 7$ % en moyenne. Si Toile promet moins, son jumeau fait mieux pour le même risque de marché.

:::definition id=def-requis titre="Rendement requis selon le MEDAF"
Le **MEDAF**, modèle d'évaluation des actifs financiers (*CAPM*), exige d'un titre le rendement
$$E(R_i) = r_f + \beta_i\,\left(E(R_m) - r_f\right).$$

- $r_f$ est le taux sans risque ;
- $E(R_m) - r_f$ est la **prime de marché** (*market premium*) : ce que le marché rapporte en plus, en moyenne.

La droite qui donne le rendement requis selon le bêta s'appelle la droite de marché des titres (*security market line*).
:::

:::exemple titre="Silcane passe à la barre"
Silcane est attendue à $10{,}5$ %. Est-ce assez pour un bêta de $1{,}6$ ?

--- solution ---
1. Prime de marché : $8 - 3 = 5$ points.
2. Supplément : $1{,}6 \times 5 = 8$ points.
3. Requis : $3 + 8 = 11$ %.
4. Écart : $10{,}5 - 11 = -0{,}5$ point. Silcane promet beaucoup, et pas assez.
:::

Un bêta négatif donne un rendement requis **inférieur** au taux sans risque : pour Ombrel, $3 - 0{,}2 \times 5 = 2$ %. Ce titre soutient le portefeuille quand le reste tombe. Comme une assurance, il a le droit de coûter en moyenne.

Si le taux sans risque passe à $4$ % et que le marché reste attendu à $8$ %, la prime tombe à $4$ points. Le requis de Fontelle monte de $5{,}5$ à $6$ % ; celui de Silcane baisse de $11$ à $10{,}4$ %. Le jumeau de la première prête de l'argent, celui de la seconde en emprunte.

:::finance sans_donnees="exemple fictif : douze salles de cinéma"
Toile étudie un projet qui rapporterait $6{,}5$ % par an, avec le même risque que le reste de la société. Les actionnaires peuvent obtenir $7$ % ailleurs, au même bêta. Le projet gagne de l'argent, et pourtant il ne vaut pas la peine. Dans une entreprise, ce rendement requis s'appelle le **coût des capitaux propres** (*cost of equity*).
:::

:::point id=P2 type=nombre reponse="8.6" unite="%"
Exemple fictif. Le taux sans risque est de $2$ %, le marché est attendu à $8$ %. Quel rendement le MEDAF exige-t-il d'une action de bêta $1{,}1$, en % ?
:::

## Pourquoi seul le bêta est payé {#S3}

Toile s'agite deux fois plus que son jumeau. Pourquoi ne pas payer la différence ? Parce qu'un acheteur qui a déjà deux cents titres ne la ressent pas : la part propre de Toile se noie parmi les autres. Il se contente donc d'un rendement plus bas, et accepte de payer plus cher que celui qui n'aurait que Toile. C'est lui qui fixe le cours.

:::propriete id=prop-medaf titre="Le MEDAF, avec ses hypothèses"
On suppose que tous les investisseurs :

- jugent un portefeuille sur sa moyenne et sa variance, au même horizon ;
- font les mêmes prévisions ;
- peuvent acheter tous les titres, prêter et emprunter au taux $r_f$, sans impôts ni frais.

Alors, à l'équilibre, chaque titre vérifie $E(R_i) - r_f = \beta_i\,\left(E(R_m) - r_f\right)$.
:::

:::demonstration de=prop-medaf
**Idée.** Ajouter une petite dose d'un titre au meilleur panier, et constater qu'elle ne peut rien améliorer. C'est une esquisse.

1. Avec les mêmes prévisions, tous veulent le même panier risqué, celui qui paie le mieux chaque point de volatilité. Toute action a un propriétaire : ce panier commun est donc le marché.
2. À ce panier, ajoute une dose $d$ du titre $i$, achetée à crédit. L'excédent attendu augmente de $d\,(E(R_i) - r_f)$.
3. La variance devient $\sigma_m^2 + 2d\,\rho_i\sigma_i\sigma_m + d^2\sigma_i^2$. Compare à $(\sigma_m + d\,\rho_i\sigma_i)^2$ : seul le terme en $d^2$ diffère, et il est négligeable pour une dose minuscule. La volatilité augmente donc de $d\,\rho_i\sigma_i$ : la dose multipliée par l'**ombre**.
4. Si la dose payait mieux son risque que le marché, on en achèterait ; si elle le payait moins bien, on en vendrait. Le marché ne serait pas le meilleur panier. Il faut donc
$$E(R_i) - r_f = \rho_i\sigma_i \times \frac{E(R_m) - r_f}{\sigma_m}.$$
5. Comme $\dfrac{\rho_i\sigma_i}{\sigma_m} = \beta_i$, c'est la formule.
:::

:::exemple titre="Une dose de Silcane à 12 %"
Le marché paie $5$ points d'excédent pour $15$ points de volatilité. Suppose que Silcane promette $12$ %. Son ombre vaut $24$ points. Une dose de $1$ % améliore-t-elle le portefeuille ?

--- solution ---
1. Excédent gagné : $0{,}01 \times (12 - 3) = 0{,}09$ point. Volatilité ajoutée : environ $0{,}24$ point.
2. Par point de volatilité : $0{,}09 / 0{,}24 = 0{,}375$, contre $5 / 15 \approx 0{,}333$ pour le marché. Oui.
3. Tous en achètent, le cours monte, le rendement attendu descend. Cela s'arrête quand la dose paie comme le marché : $3 + 24 \times 5 / 15 = 11$ %.
:::

Ce modèle est un raisonnement, pas une loi de la nature. Dans les données, les titres à bêta élevé ont souvent rapporté moins que la droite ne l'annonce : la droite observée est plus plate. Et le bêta d'une société bouge quand elle change de métier ou s'endette. Il reste un réflexe solide : **un risque que l'on peut effacer gratuitement ne se fait pas payer**.

:::point id=P3 type=nombre reponse="6.6" unite="%"
Exemple fictif. Deux actions ont le même bêta, $0{,}9$. La première a une volatilité de $22$ %, la seconde de $45$ %. Le modèle exige $6{,}6$ % de la première. Le taux sans risque est de $3$ % et la prime de marché de $4$ points. Qu'exige-t-il de la seconde, en % ?
:::

## Juger un gérant {#S4}

Un fonds de bêta $1{,}4$ fait $9$ % quand le marché fait $8$ % et le sans-risque $3$ %. A-t-il bien travaillé ? Son jumeau, un peu de marché acheté à crédit, faisait $3 + 1{,}4 \times 5 = 10$ %. Le fonds a battu le marché, et il a fait moins bien que son jumeau.

:::definition id=def-alpha titre="L'alpha de Jensen"
Sur une période donnée, l'**alpha** (*Jensen's alpha*) d'un portefeuille de rendement $R$ et de bêta $\beta$ est
$$\alpha = R - \left(r_f + \beta\,(R_m - r_f)\right).$$

Ici, $R$ et $R_m$ sont les rendements **réalisés**, pas les rendements attendus. L'alpha se compte en points.
:::

:::exemple titre="Une bonne année, à −3,5 %"
Le marché perd $12$ %, le sans-risque donne $2$ %. Un fonds de bêta $0{,}5$ perd $3{,}5$ %. Quel est son alpha ?

--- solution ---
1. Excédent du marché : $-12 - 2 = -14$ points.
2. Requis : $2 + 0{,}5 \times (-14) = -5$ %.
3. Alpha : $-3{,}5 - (-5) = 1{,}5$ point. Le fonds a perdu de l'argent, et moins que son risque ne l'annonçait.
:::

:::finance faits="sp500_var_2022_pct"
En 2022, le S&P 500 a varié de $-19{,}44$ %, hors dividendes. Prends un taux sans risque supposé de $2$ %. Un fonds fictif de bêta $1{,}25$ devait faire $2 + 1{,}25 \times (-21{,}44) = -24{,}8$ %. S'il a perdu $22$ %, son alpha vaut $2{,}8$ points. La prime de marché attendue est positive ; celle d'une année donnée peut être très négative.
:::

Le même raisonnement sert ailleurs. En France, on publie pour chaque lycée une « valeur ajoutée » : ses résultats, comparés à ceux que l'on attendait de ses élèves. Le niveau d'entrée joue le rôle du bêta.

:::point id=P4 type=nombre reponse="1.4" unite="points"
Exemple fictif. Une année, le taux sans risque est de $1$ % et le marché rapporte $5$ %. Un fonds de bêta $1{,}5$ rapporte $8{,}4$ %. Quel est son alpha, en points ?
:::

## Un bêta se mesure {#S5}

Dans la vie, personne ne te donne un bêta. On te donne des mois : pour chacun, l'excédent du marché et celui du titre. Le bêta est la pente de la droite qui suit au mieux ce nuage de points. Reste à dire « au mieux ».

Additionner les écarts ne marche pas : pour toute droite qui passe par le point moyen, la somme est nulle. On additionne donc leurs **carrés**. Pour cinq mois d'un exemple fictif, une pente $t$ donne $40t^2 - 120t + 100$ : une parabole, dont le creux est en $\dfrac{120}{80} = 1{,}5$.

:::definition id=def-regression titre="La droite des moindres carrés"
On a $n$ mois. Le mois $k$ donne l'excédent du marché $x_k$ et celui du titre $y_k$ ; leurs moyennes sont $\bar x$ et $\bar y$. La droite qui rend la plus petite la somme des carrés des écarts verticaux a pour pente et pour ordonnée à l'origine
$$\hat\beta = \frac{\sum (x_k - \bar x)(y_k - \bar y)}{\sum (x_k - \bar x)^2}, \qquad \hat\alpha = \bar y - \hat\beta\,\bar x.$$

$\hat\beta$ est le bêta **estimé**, $\hat\alpha$ l'alpha estimé, par mois. Il faut que les $x_k$ ne soient pas tous égaux.
:::

:::methode titre="Dans un tableur"
1. Retire le taux sans risque du mois de chaque rendement : deux colonnes d'excédents.
2. `=PENTE(excédents du titre ; excédents du marché)` : la colonne expliquée d'abord.
3. `=ORDONNEE.ORIGINE(…)` avec les mêmes colonnes, dans le même ordre.
4. `=INDEX(DROITEREG(…;…;VRAI;VRAI);2;1)` : l'erreur type de la pente. Avec `2;2`, celle de l'ordonnée.
:::

:::attention
Échanger les deux colonnes ne donne pas l'inverse du bêta. Avec des produits de somme $60$, des carrés de somme $40$ pour le marché et $100$ pour le titre, la bonne pente vaut $60 / 40 = 1{,}5$ ; l'autre vaut $60 / 100 = 0{,}6$, et non $0{,}67$.
:::

:::point id=P5 type=nombre reponse="0.8"
Exemple fictif, quatre mois, en points, moyennes nulles. Excédents du marché : $-6$ ; $-2$ ; $2$ ; $6$. Excédents d'une action : $-5$ ; $-1$ ; $1$ ; $5$. Quel est le bêta estimé ?
:::

Soixante autres mois auraient donné une autre pente. De combien ?

:::definition id=def-erreur-type titre="L'erreur type, et la règle des deux"
L'**erreur type** (*standard error*) d'une estimation dit de combien elle varierait, en gros, d'un lot de données à l'autre.

Règle d'usage : les valeurs plausibles du vrai bêta vont de $\hat\beta - 2$ erreurs types à $\hat\beta + 2$ erreurs types. Sur beaucoup d'études, cette fourchette contient le vrai bêta environ $95$ fois sur $100$, si les parts propres des mois sont sans lien entre elles et de même ampleur, et si les mois sont assez nombreux.
:::

:::exemple titre="Peut-on écrire « elle amplifie le marché » ?"
Exemple fictif : bêta estimé $1{,}3$, erreur type $0{,}2$.

--- solution ---
1. Fourchette : de $1{,}3 - 0{,}4 = 0{,}9$ à $1{,}3 + 0{,}4 = 1{,}7$.
2. Un bêta de $1$ est dedans. On peut écrire « probablement », pas « elle amplifie ».
3. Le contraire n'est pas prouvé non plus : $1{,}6$ est tout aussi plausible.
:::

L'erreur type fond comme $\dfrac{1}{\sqrt n}$ : pour la diviser par deux, il faut quatre fois plus de mois. C'est long pour un bêta, et bien plus long pour un alpha.

:::point id=P6 type=nombre reponse="1.14"
Exemple fictif. Une droite tracée sur soixante mois donne un bêta estimé de $0{,}9$, avec une erreur type de $0{,}12$. Selon la règle des deux erreurs types, quelle est la plus grande valeur plausible du vrai bêta ?
:::

## Comme en entretien {#S6}

Devant un beau rendement, pose trois questions dans cet ordre : avec quel bêta ? combien le jumeau a-t-il fait ? et à combien près le sait-on ?

:::exemple titre="La fiche de Fontelle, face à celle de Silcane"
Silcane est attendue à $10{,}5$ %, Fontelle à $6{,}5$ %. Laquelle est assez payée ?

--- solution ---
1. **Comment y penser.** Le rendement seul ne départage rien. Bêtas : $1{,}6$ et $0{,}5$.
2. Requis : $3 + 1{,}6 \times 5 = 11$ % et $3 + 0{,}5 \times 5 = 5{,}5$ %.
3. Écarts : $-0{,}5$ et $+1$ point.
4. **À voix haute.** « Fontelle paie un point de plus que son risque ne l'exige, Silcane un demi-point de moins. Je dirais tout de suite que cela dépend du bêta : à $1{,}4$ au lieu de $1{,}6$, Silcane passe du bon côté. »
:::

:::exemple titre="Cinq ans d'alpha"
Un gérant affiche $1{,}5$ point d'alpha par an sur cinq ans. Sa part propre est de $6$ points par an. L'erreur type d'un alpha sur $T$ années vaut environ $\dfrac{6}{\sqrt T}$. Est-ce convaincant ?

--- solution ---
1. **Comment y penser.** Compare le signal au bruit : $6 / \sqrt 5 \approx 2{,}7$ points d'erreur type, plus que l'alpha.
2. Pour atteindre deux erreurs types : $\sqrt T = 12 / 1{,}5 = 8$, donc $T = 64$ ans.
3. **À voix haute.** « Ce chiffre ne montre pas son talent, et il ne montre pas l'inverse. Cinq ans, c'est trop court pour un alpha de cette taille. »
:::

:::resume
- Ce qu'un titre apporte à un gros portefeuille : son **ombre**, corrélation × volatilité. Divisée par la volatilité du marché, c'est le bêta.
- Rendement requis : taux sans risque + bêta × prime de marché. La prime est déjà une différence.
- La part propre ne se fait pas payer, parce qu'on peut l'effacer en détenant beaucoup de titres.
- Alpha : rendement réalisé moins ce que le même bêta donnait sans gérant.
- Bêta estimé : pente des excédents du titre selon ceux du marché, à deux erreurs types près.
:::

:::references
- [bkm-investments] couvre : le MEDAF, le bêta, l'alpha de Jensen et la régression sur les excédents, en anglais.
- [mit-15-401] couvre : le modèle, son raisonnement par le portefeuille de marché et ses limites, en anglais.
- [openstax-finance] couvre : le bêta, le rendement requis et la pente au tableur, en anglais.
:::
