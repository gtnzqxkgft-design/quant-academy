## L'annonce sous la droite {#S1}

:::presentation
Une fleuriste cherche une camionnette d'occasion. Pour chaque annonce, elle veut savoir si le prix est bas **compte tenu des kilomètres**. Il lui faut une règle, et la meilleure possible. Ce chapitre t'apprend à la calculer à la main, à lire ce qu'elle dit, et à reconnaître les questions auxquelles elle ne doit pas répondre.
:::

:::objectifs
- Calculer un résidu et dire quelle observation est la plus en dessous de ce qu'on attendait.
- Dire quelle somme la droite des moindres carrés rend la plus petite, et pourquoi des carrés.
- Trouver la pente et l'ordonnée à l'origine à la main, puis au tableur.
- Lire une pente avec ses unités, et un $R^2$ sans lui faire dire ce qu'il ne dit pas.
- Reconnaître une question à laquelle la droite n'a pas de quoi répondre.
:::

Les annonces, règles et mesures de ce chapitre sont fictives. Cinq camionnettes du même modèle vont nous suivre : $x$ est le kilométrage en **dizaines de milliers** de km, $y$ le prix en **k€** ($1$ k€ $= 1\,000$ €).

| $x$ | $1$ | $3$ | $4$ | $5$ | $7$ |
|---|---|---|---|---|---|
| $y$ | $23$ | $19$ | $16$ | $19$ | $13$ |

Une règle droite s'écrit $\hat y = a + bx$. Le chapeau se lit « prévu » : $\hat y$ est la **valeur prévue** (on dit aussi **ajustée**), $y$ la valeur observée.

:::definition id=def-residu titre="Résidu"
Le **résidu** d'une observation est l'écart entre ce qu'on observe et ce que la droite prévoit :
$$e_i = y_i - \hat y_i.$$

Il est positif au-dessus de la droite, négatif en dessous. Il a l'unité de $y$.
:::

:::exemple titre="Deux annonces, une règle"
Un garagiste propose $\hat y = 24 - 1{,}5x$. Que penser de l'annonce à $40\,000$ km et $16$ k€, et de celle à $70\,000$ km et $13$ k€ ?

--- solution ---
1. Pour $x = 4$ : $\hat y = 24 - 6 = 18$, donc $e = 16 - 18 = -2$ k€.
2. Pour $x = 7$ : $\hat y = 24 - 10{,}5 = 13{,}5$, donc $e = 13 - 13{,}5 = -0{,}5$ k€.
3. La seconde est moins chère. La première est moins chère **pour ses kilomètres**.
:::

:::attention
Un résidu contient tout ce que $x$ ne dit pas : l'état des freins, l'âge, la hâte de vendre, la chance. Il indique où regarder, pas ce qu'on va trouver.
:::

:::point id=P1 type=nombre reponse="-3" unite="min"
La durée d'une livraison, en minutes, est prévue par $\hat y = 6 + 2{,}5x$, avec $x$ la distance en km. Une livraison à $8$ km a duré $23$ min. Quel est son résidu, avec son signe ?
:::

## Laquelle des droites ? {#S2}

Par les cinq annonces passent des dizaines de droites plausibles. Additionner les résidus ne les départage pas : les plus et les moins s'effacent. On met donc chaque résidu au carré.

:::definition id=def-scr titre="Somme des carrés des résidus"
$$\mathrm{SCR} = \sum e_i^2 = \sum (y_i - \hat y_i)^2.$$

Elle n'est nulle que si tous les points sont sur la droite. Un résidu deux fois plus grand compte quatre fois plus.
:::

Pour la règle $26 - 2x$, les résidus sont $-1, -1, -2, 3, 1$ et la SCR vaut $16$. Pour la règle plate « $18$ k€ pour toutes », ils sont $5, 1, -2, 1, -5$ et la SCR vaut $56$.

:::definition id=def-moindres-carres titre="Droite des moindres carrés"
La **droite des moindres carrés** (*least squares*) de $y$ sur $x$ est celle qui rend la SCR la plus petite. On la note
$$\hat y = \hat\beta_0 + \hat\beta_1 x,$$
où $\hat\beta_1$ est la **pente** et $\hat\beta_0$ l'**ordonnée à l'origine** (*intercept*). Elle existe et elle est unique dès que les $x_i$ ne sont pas tous égaux.

$y$ est la variable **expliquée**, $x$ la variable **explicative**. Calculer cette droite, c'est faire une **régression** de $y$ sur $x$.
:::

Dans tes cours de lycée, la pente s'appelait $m$ et l'ordonnée à l'origine $p$. Ce sont les mêmes nombres sous un autre nom.

:::propriete id=prop-point-moyen titre="Le point moyen"
La droite des moindres carrés passe par le point moyen $(\bar x ; \bar y)$. Donc la somme de ses résidus est nulle.
:::

:::demonstration de=prop-point-moyen
**Idée.** On bloque la pente et l'on cherche la meilleure hauteur.

1. Pour une pente $b$ fixée, le résidu vaut $(y_i - bx_i) - a$ : c'est l'écart entre un nombre connu et $a$.
2. La somme des carrés des écarts à $a$ est la plus petite quand $a$ est la **moyenne** de ces nombres : $a = \bar y - b\bar x$.
3. En $x = \bar x$, la droite vaut alors $a + b\bar x = \bar y$ : elle passe par le point moyen.
4. La somme des résidus vaut $n(\bar y - a - b\bar x) = 0$.
:::

:::attention
Une somme de résidus nulle ne prouve pas qu'on tient la bonne droite. **Toutes** les droites qui passent par le point moyen ont cette propriété, même celles qui montent quand le nuage descend.
:::

**Erreur et résidu.** On imagine souvent une vraie droite, valable pour toutes les camionnettes du modèle : $y = \beta_0 + \beta_1 x + \varepsilon$. L'**erreur** $\varepsilon$ est l'écart à cette droite inconnue ; on ne la voit pas. Le **résidu** $e$ est l'écart à la droite calculée ; on le voit. Pour parler de la vraie droite à partir de la nôtre, il faudra des hypothèses : des observations tirées au hasard dans la même population, des erreurs de moyenne nulle quel que soit $x$, aussi dispersées partout, et sans lien entre elles. La suite du module les met à l'épreuve une par une.

:::point id=P2 type=nombre reponse="2.5"
Une droite pivote autour du point moyen d'un nuage. Avec la pente $b$, la somme des carrés de ses résidus vaut $8b^2 - 40b + 70$. Quelle pente la rend la plus petite ?
:::

## Trois divisions, et c'est tracé {#S3}

On compte les écarts à partir du point moyen et l'on additionne :
$$S_{xx} = \sum (x_i - \bar x)^2, \qquad S_{yy} = \sum (y_i - \bar y)^2,$$
$$S_{xy} = \sum (x_i - \bar x)(y_i - \bar y).$$

:::propriete id=prop-pente titre="Pente et ordonnée à l'origine"
Si $S_{xx} > 0$, la droite des moindres carrés de $y$ sur $x$ a pour coefficients
$$\hat\beta_1 = \frac{S_{xy}}{S_{xx}}, \qquad \hat\beta_0 = \bar y - \hat\beta_1\,\bar x.$$
:::

:::demonstration de=prop-pente
**Idée.** La SCR est un trinôme en $b$ ; on prend le creux de la parabole.

1. La droite passe par le point moyen. Avec $X_i = x_i - \bar x$ et $Y_i = y_i - \bar y$, elle s'écrit $Y = bX$, et chaque résidu vaut $Y_i - bX_i$.
2. $(Y_i - bX_i)^2 = Y_i^2 - 2bX_iY_i + b^2X_i^2$. On additionne : $\mathrm{SCR}(b) = S_{yy} - 2b\,S_{xy} + b^2S_{xx}$.
3. Le coefficient de $b^2$ est $S_{xx} > 0$ : la parabole est ouverte vers le haut.
4. Son creux est en $-\dfrac{-2S_{xy}}{2S_{xx}} = \dfrac{S_{xy}}{S_{xx}}$.
:::

Si $S_{xx} = 0$, tous les $x$ sont égaux et la formule divise par zéro. C'est normal : des camionnettes au même kilométrage n'apprennent rien sur les kilomètres.

:::exemple titre="Les cinq annonces, à la main"
Trouver la droite des moindres carrés du prix sur les kilomètres.

--- solution ---
1. Moyennes : $\bar x = 4$, $\bar y = 18$.
2. Écarts de $x$ : $-3, -1, 0, 1, 3$. Écarts de $y$ : $5, 1, -2, 1, -5$.
3. $S_{xy} = -15 - 1 + 0 + 1 - 15 = -30$ et $S_{xx} = 9 + 1 + 0 + 1 + 9 = 20$.
4. $\hat\beta_1 = \dfrac{-30}{20} = -1{,}5$, puis $\hat\beta_0 = 18 - (-1{,}5) \times 4 = 24$.
5. $\hat y = 24 - 1{,}5x$, avec une SCR de $11$. Aucune autre droite ne descend sous $11$.
:::

:::attention
Il faut retirer les moyennes. Sans cela, $\dfrac{\sum x_iy_i}{\sum x_i^2} = \dfrac{330}{100} = 3{,}3$ : c'est la pente de la meilleure droite **obligée de passer par** $(0 ; 0)$. Elle monte, alors que les prix baissent.
:::

Au tableur : `PENTE(y ; x)` et `ORDONNEE.ORIGINE(y ; x)`. Ce que l'on prévoit s'écrit **en premier**. Selon la version, les noms sont en anglais : `SLOPE`, `INTERCEPT`.

Échanger $x$ et $y$ donne une autre droite. Pour prévoir $x$ à partir de $y$, la pente est $\dfrac{S_{xy}}{S_{yy}}$, ici $\dfrac{-30}{56} \approx -0{,}54$, et non l'inverse de $-1{,}5$, qui vaut $-0{,}67$. La première droite réduit les écarts de prix, la seconde les écarts de kilomètres.

:::finance sans_donnees="variations fictives d'un indice et d'une action"
Quand $x$ est la variation d'un indice et $y$ celle d'une action, la pente $\dfrac{S_{xy}}{S_{xx}}$ est le **bêta** de l'action. Avec $S_{xx} = 250$ et $S_{xy} = 325$, il vaut $1{,}3$ : une baisse de l'indice de $2$ % va, en moyenne, avec une baisse de l'action de $2{,}6$ %. Le résidu d'une séance est la part du mouvement que l'indice n'accompagne pas.
:::

:::point id=P3 type=nombre reponse="1.8"
Quatre ruchers : surface de lavande autour, en hectares, et miel récolté par ruche, en kg. $(2 ; 12)$, $(3 ; 14)$, $(5 ; 20)$, $(6 ; 18)$. Quelle est la pente de la droite des moindres carrés du miel sur la surface, en kg par hectare ?
:::

## Quatre-vingts pour cent de quoi ? {#S4}

**La pente a deux unités** : celle de $y$ par celle de $x$. $-1{,}5$ k€ par dizaine de milliers de km et $-0{,}15$ € par km décrivent la même droite. Si l'on multiplie les $y$ par $k$, la pente, l'ordonnée à l'origine et les résidus sont multipliés par $k$. Si l'on divise les $x$ par $k$, la pente est multipliée par $k$ et l'ordonnée à l'origine ne bouge pas.

:::definition id=def-r2 titre="Part de variance expliquée"
Sans utiliser $x$, la meilleure prévision est la moyenne $\bar y$ ; elle laisse $S_{yy}$. La droite laisse la SCR. La **part de variance expliquée** est
$$R^2 = 1 - \frac{\mathrm{SCR}}{S_{yy}}.$$

Pour la droite des moindres carrés, elle est comprise entre $0$ et $1$ et n'a pas d'unité.
:::

Pour les cinq annonces : $R^2 = 1 - \dfrac{11}{56} \approx 0{,}80$. Au tableur : `COEFFICIENT.DETERMINATION(y ; x)`.

:::propriete id=prop-r2-r titre="Le carré de la corrélation"
Pour une droite des moindres carrés à une variable explicative,
$$R^2 = \frac{S_{xy}^2}{S_{xx}\,S_{yy}} = r^2,$$
où $r$ est la corrélation entre $x$ et $y$. Le signe de $r$ est celui de la pente.
:::

:::demonstration de=prop-r2-r
**Idée.** On calcule la SCR au creux de la parabole.

1. On remplace $b$ par $\dfrac{S_{xy}}{S_{xx}}$ dans $S_{yy} - 2b\,S_{xy} + b^2S_{xx}$.
2. $\mathrm{SCR} = S_{yy} - \dfrac{2S_{xy}^2}{S_{xx}} + \dfrac{S_{xy}^2}{S_{xx}} = S_{yy} - \dfrac{S_{xy}^2}{S_{xx}}$.
3. Donc $1 - \dfrac{\mathrm{SCR}}{S_{yy}} = \dfrac{S_{xy}^2}{S_{xx}\,S_{yy}}$, qui est le carré de $r = \dfrac{S_{xy}}{\sqrt{S_{xx}\,S_{yy}}}$.
:::

:::attention
$R^2 = 0{,}80$ ne dit pas que $80$ % des prix sont justes : aucun des cinq résidus n'est nul. Il ne donne pas de marge en euros. Et « expliquée » parle du calcul, pas d'une cause.
:::

$R^2$ dépend aussi de l'étalement des points. Une sixième annonce à $160\,000$ km et $0$ €, posée exactement sur la droite, ne change ni la pente ni les résidus. Mais $S_{yy}$ passe de $56$ à $326$, et $R^2$ de $0{,}80$ à $0{,}97$. Les cinq premiers prix ne sont pas mieux prévus pour autant.

:::point id=P4 type=nombre reponse="0.72"
Autour de la moyenne, la somme des carrés des écarts vaut $125$. Autour de la droite des moindres carrés, il reste $35$. Combien vaut $R^2$, en décimal ?
:::

## Ce que la droite invente {#S5}

Une droite répond à toutes les questions, même à celles qu'on ne devrait pas lui poser. Avant de la croire, trois vérifications.

- **La plage.** Nos annonces vont de $10\,000$ à $70\,000$ km. À $200\,000$ km, la droite annonce $-6$ k€. Le calcul est juste, la question est hors de ce qu'on a observé.
- **La population.** La droite parle de ce modèle de camionnette. Elle ne sait rien d'un camping-car.
- **L'ordonnée à l'origine.** $24$ k€ est la hauteur de la droite à $0$ km. Aucune annonce n'y était : ce n'est pas le prix du neuf. Pour un ressort mesuré à partir de $0$ g, au contraire, l'ordonnée à l'origine est bien sa longueur à vide.

:::attention
La pente compare des camionnettes **différentes**, vues au même moment. Elle ne dit pas ce que perdra **une** camionnette qui roule davantage. Et les plus roulées sont souvent les plus âgées : la pente mélange les deux. Le chapitre *Deux causes à la fois* apprend à les séparer.
:::

:::exemple titre="Dire une pente sans mentir"
Une droite relie le prix aux kilomètres, avec une pente de $-1{,}5$ k€ par dizaine de milliers de km. Quelle phrase écrire dans un rapport ?

--- solution ---
1. On nomme les observations : « Parmi ces annonces… »
2. On donne la pente et ses unités : « …$10\,000$ km de plus vont avec $1\,500$ € de moins… »
3. On ajoute « **en moyenne** », parce que chaque annonce a son résidu.
4. On n'écrit pas « à cause de » : l'âge, au moins, n'a pas été séparé.
:::

:::point id=P5 type=nombre reponse="14.5" unite="m"
Un jardinier mesure un bambou du $5$e au $50$e jour. Sa droite : $\hat y = 4x - 10$, en cm, avec $x$ en jours. Quelle hauteur annonce-t-elle au bout d'un an ($365$ jours), en **mètres**, même si tu n'y crois pas ?
:::

## Comme en entretien {#S6}

On te donnera trois nombres et une phrase trop belle. Commence par l'unité, continue par la plage, termine par ce que la droite ne sait pas.

:::exemple titre="Un point au milieu"
Aux cinq annonces s'ajoute une camionnette à $40\,000$ km, vendue $12$ k€. Que devient la droite ?

--- solution ---
1. $40\,000$ km est exactement le kilométrage moyen : l'écart de $x$ est nul, $S_{xy}$ et $S_{xx}$ ne changent pas.
2. La pente reste donc à $-1{,}5$. Le prix moyen passe de $18$ à $17$ : la droite glisse vers le bas, $\hat y = 23 - 1{,}5x$.
3. $S_{yy}$ passe de $56$ à $86$, et $R^2$ tombe à $\dfrac{900}{20 \times 86} \approx 0{,}52$.
4. Un point au milieu fait glisser la droite. Un point loin du milieu la fait pencher.
:::

Cinq autres annonces auraient donné une autre pente. De combien aurait-elle changé ? C'est la question du chapitre suivant.

:::resume
- Résidu : observé moins prévu. Négatif, on est sous la droite.
- La droite des moindres carrés rend la plus petite possible la somme des **carrés** des résidus. Elle passe par le point moyen.
- $\hat\beta_1 = \dfrac{S_{xy}}{S_{xx}}$, puis $\hat\beta_0 = \bar y - \hat\beta_1\bar x$. Au tableur, $y$ d'abord.
- Une pente se lit avec ses deux unités, « en moyenne », sans « à cause de ».
- $R^2 = 1 - \dfrac{\mathrm{SCR}}{S_{yy}} = r^2$ : la part des carrés que la droite fait disparaître. Ni un taux de réussite, ni une marge.
- Hors de la plage observée, la droite invente.
:::

:::references
- [openstax-business-statistics] couvre : la droite des moindres carrés, les résidus, la part de variance expliquée et la prévision (en anglais).
- [mit-15-060] couvre : la régression utilisée pour décider, la lecture des coefficients et de $R^2$ (en anglais).
:::
