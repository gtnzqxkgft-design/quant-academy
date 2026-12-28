## Quatre patients, un seul bulletin {#S1}

:::presentation
Un tableau de régression peut être beau et la conclusion fausse. Ce chapitre est un cabinet : des régressions y arrivent avec le même bulletin, pente, erreur type, $R^2$, et des maladies différentes. Tu apprends à les ausculter. Tu sauras lire un nuage de résidus, reconnaître un bruit qui grandit ou qui dure, mesurer ce qu'un seul point fait à la pente, et démonter le plus beau piège des séries dans le temps : deux courbes qui montent ensemble sans rien se devoir.
:::

:::objectifs
- Lire un nuage de résidus et nommer son défaut : courbe, éventail, point isolé, bruit qui dure.
- Dire ce que chaque défaut fausse : la pente, ou seulement l'erreur type.
- Calculer l'effet d'une seule observation sur la pente.
- Calculer la pente que le temps fabrique entre deux séries sans lien.
- Comparer les variations au lieu des niveaux, et savoir ce que cela ne prouve pas.
:::

Les réseaux de bornes, émissions, essais et capteurs de ce chapitre sont des exemples fictifs. Les nombres sur les prix en France, le S&P 500 et SPY, un fonds qui suit cet indice, sont réels.

Le modèle est celui du module : $y = \beta_0 + \beta_1 x + \varepsilon$. L'erreur type du tableau suppose des erreurs $\varepsilon$ de moyenne nulle quel que soit $x$, de même dispersion partout, et sans lien entre elles. Tout le chapitre consiste à vérifier ces trois hypothèses, au lieu de les croire.

Quatre régions ont neuf stations de recharge chacune, devant lesquelles passent de $1\,000$ à $9\,000$ voitures par jour. Dans les quatre, la droite est $\hat y = 10 + 2x$ (recettes du mois, en k€), l'erreur type $0{,}41$ et $R^2 = 77$ %. Voici leurs résidus, par trafic croissant.

| Région | Résidus, en k€ |
|---|---|
| A | $1$ ; $-4$ ; $3$ ; $3$ ; $-2$ ; $-4$ ; $2$ ; $3$ ; $-2$ |
| B | $4$ ; $2$ ; $-2$ ; $-2$ ; $-4$ ; $-2$ ; $-2$ ; $2$ ; $4$ |
| C | $0$ ; $1$ ; $-1$ ; $1$ ; $-1$ ; $3$ ; $-3$ ; $-5$ ; $5$ |
| D | $-1$ ; $-1$ ; $-1$ ; $-1$ ; $8$ ; $-1$ ; $-1$ ; $-1$ ; $-1$ |

Pour chacune, la somme des carrés des résidus vaut $72$ : c'est pourquoi le tableau ne voit aucune différence. Seule la région A va bien. En B, la relation est courbe. En C, le bruit grandit avec le trafic. En D, huit stations sont alignées et une seule est très au-dessus.

:::definition id=def-nuage-residus titre="Nuage des résidus"
Le **résidu** d'une observation est la valeur observée moins la valeur prévue : $e = y - \hat y$.

Le **nuage des résidus** place chaque résidu en fonction de $x$, ou de sa position dans le temps. Si le modèle convient, on n'y devine rien : ni forme, ni taille qui change, ni suite de mêmes signes.
:::

:::exemple titre="Le U de la région B"
Que penser de la prévision de la droite pour une station à $12\,000$ voitures par jour ?

--- solution ---

1. Droite : $10 + 2 \times 12 = 34$ k€.
2. Les résidus dessinent un U et remontent au bout : $-2$, puis $2$, puis $4$. La droite passe déjà sous les plus grandes stations.
3. Avec un terme en $x^2$ de plus dans le modèle, la courbe des moindres carrés annonce environ $54$ k€.
4. Aucun des deux nombres n'est sûr : $12\,000$ est hors des données. Mais on sait dans quel sens la droite se trompe, si la courbe continue.
:::

:::exemple titre="La notice de freinage"
Dix essais, de $10$ à $100$ km/h. La distance de freinage, en mètres, vaut $x^2$, avec $x$ en dizaines de km/h. La droite des moindres carrés est $\hat y = 11x - 22$, avec $R^2 = 95$ %. Peut-on l'imprimer ?

--- solution ---

1. Résidus : $12$ ; $4$ ; $-2$ ; $-6$ ; $-8$ ; $-8$ ; $-6$ ; $-2$ ; $4$ ; $12$. Un U très net.
2. À $10$ km/h, la droite annonce $11 - 22 = -11$ m : une distance négative.
3. À $130$ km/h, elle annonce $121$ m au lieu de $169$ : $48$ m trop court.
4. L'énergie cinétique $\frac12 mv^2$ est absorbée par la force de freinage sur la distance $d$ : à force constante, $d$ est proportionnelle à $v^2$. C'est $v^2$ qu'il faut mettre dans la régression.
:::

:::attention
Un $R^2$ de $95$ % dit que la droite reproduit bien l'essentiel des écarts **observés**. Il ne dit ni que la relation est droite, ni que la prévision tient hors des données.
:::

:::point id=P1 type=ensemble reponse="{2 ; 3}"
Quatre listes de résidus, par $x$ croissant. Liste $1$ : $2$ ; $-1$ ; $-2$ ; $3$ ; $-1$ ; $1$ ; $-2$. Liste $2$ : $-4$ ; $-1$ ; $2$ ; $4$ ; $3$ ; $0$ ; $-4$. Liste $3$ : $1$ ; $-1$ ; $2$ ; $-3$ ; $4$ ; $-8$ ; $5$. Liste $4$ : $-2$ ; $2$ ; $1$ ; $-3$ ; $3$ ; $-2$ ; $1$. Dans lesquelles vois-tu un motif ? Donne leurs numéros, par exemple {1 ; 4}.
:::

## Un bruit qui grandit, un bruit qui dure {#S2}

:::definition id=def-heteroscedasticite titre="Hétéroscédasticité"
On parle d'**hétéroscédasticité** quand la dispersion des erreurs change avec $x$. Le nuage des résidus s'ouvre ou se ferme comme un éventail.
:::

Dans la région C, on coupe les neuf stations en trois tranches. L'étendue des résidus passe de $2$ à $4$, puis à $10$ k€. L'écart-type unique du tableau, $3{,}2$ k€, est trop grand pour les petites stations et trop petit pour les grandes.

:::propriete id=prop-dispersion titre="Ce qu'un éventail fausse"
Si les erreurs restent de moyenne nulle quel que soit $x$, et sans lien entre elles, une dispersion qui change ne biaise pas la pente : elle reste juste en moyenne. En revanche, l'erreur type usuelle n'est plus la bonne. Le rapport $t$, l'intervalle et la p-valeur qui en dépendent ne le sont pas non plus.
:::

:::demonstration de=prop-dispersion
**Idée.** La pente estimée est la vraie pente, plus une somme d'erreurs pondérées. On regarde sa moyenne, puis sa variance.

1. On a vu que $\hat\beta_1 = \sum_i w_i\,y_i$ avec $w_i = \dfrac{x_i - \bar x}{S_{xx}}$. En remplaçant $y_i$ par $\beta_0 + \beta_1 x_i + \varepsilon_i$, on trouve $\hat\beta_1 = \beta_1 + \sum_i w_i\,\varepsilon_i$.
2. Chaque $\varepsilon_i$ est de moyenne nulle, donc la moyenne de $\hat\beta_1$ est $\beta_1$. La dispersion n'est pas intervenue : pas de biais.
3. Les erreurs sont sans lien, donc $V(\hat\beta_1) = \sum_i w_i^2\,V(\varepsilon_i)$. Cette somme ne vaut $\dfrac{\sigma^2}{S_{xx}}$ que si toutes les variances sont égales à $\sigma^2$.
4. Exemple : $x = 1, 2, 3$, variances $4$, $1$, $4$. Alors $w = -\frac12, 0, \frac12$ et $V = \frac14 \times 4 + \frac14 \times 4 = 2$. En prenant partout la variance moyenne, $3$, on aurait annoncé $\dfrac{3}{2} = 1{,}5$ : trop peu.
:::

Deux remèdes. Compter en proportion, ou en logarithmes, quand le bruit grandit avec la taille : une petite station prévue à $20$ k€ se trompe de $1$ k€, une grande prévue à $80$ k€ se trompe de $4$ k€, soit $5$ % dans les deux cas. Ou garder la droite et calculer une erreur type adaptée, dite **robuste** ; ce calcul viendra dans un prochain module.

:::finance faits="spy_2025_ecart_type_pct,spy_2025_s2_ecart_type_pct"
En 2025, l'écart-type des rendements d'une séance de SPY valait 1,2275 % sur l'année entière, mais 0,6812 % au second semestre : 1,8 fois moins. L'écart-type des rendements s'appelle la **volatilité**. Elle change avec le temps, par périodes : un seul nombre pour l'année décrit mal le premier semestre, et mal le second.
:::

:::definition id=def-autocorrelation titre="Autocorrélation"
On parle d'**autocorrélation** quand chaque erreur ressemble à la précédente, ou au contraire s'y oppose. Le bruit garde une mémoire.
:::

:::exemple titre="Compter les changements de signe"
Douze résidus mensuels : $3$ ; $4$ ; $2$ ; $1$ ; $-2$ ; $-4$ ; $-3$ ; $-2$ ; $-3$ ; $1$ ; $2$ ; $1$. Est-ce du hasard ?

--- solution ---

1. Le signe change $2$ fois sur $11$ passages.
2. Repère : si chaque changement se jouait à pile ou face, leur nombre suivrait une loi binomiale, $n = 11$ et $p = 0{,}5$.
3. $P(X \leq 2) = \dfrac{1 + 11 + 55}{2\,048} \approx 3{,}3$ %.
4. C'est rare : ce bruit a sans doute une mémoire. Ce n'est qu'un repère, car des résidus ne sont pas tout à fait des pièces de monnaie : leur somme est nulle.
:::

Pourquoi est-ce grave ? Parce que des observations qui se ressemblent n'apportent pas chacune une information neuve. Le cas extrême est le copier-coller.

:::exemple titre="Six stations, collées quatre fois"
Six stations donnent une pente de $1$, $\mathrm{SCR} = 10$ et $S_{xx} = 10$, donc $\mathrm{ES} = 0{,}50$ et $t = 2$. On colle quatre fois les six lignes. Que dit le tableur ?

--- solution ---

1. La pente ne change pas. $\mathrm{SCR}$ et $S_{xx}$ sont multipliés par $4$ : $40$ et $40$.
2. $n - 2$ passe de $4$ à $22$.
3. $\mathrm{ES} = \sqrt{\dfrac{40}{22}} \times \dfrac{1}{\sqrt{40}} \approx 0{,}21$ et $t \approx 4{,}7$.
4. L'intervalle, qui contenait zéro, va maintenant de $0{,}56$ à $1{,}44$. Aucune station n'a été ajoutée.
:::

:::attention
Un bruit qui dure, sans lien avec $x$, ne biaise pas la pente, mais fausse l'erreur type. Quand $x$ dure lui aussi, comme un prix ou une température, l'erreur type affichée est en général **trop petite**.
:::

:::point id=P2 type=nombre reponse="0.31" tolerance="0.005"
Huit stations donnent une erreur type de $0{,}60$. Par erreur, chaque ligne figure **trois fois** dans le fichier. Quelle erreur type le tableur affiche-t-il ? Arrondis au centième.
:::

## Le point qui tient la droite {#S3}

:::definition id=def-influence titre="Aberrant, influent"
Le **poids** d'un point dans la pente est $w_i = \dfrac{x_i - \bar x}{S_{xx}}$ : si $y_i$ augmente de $1$, la pente augmente de $w_i$.

Un point **aberrant** est loin de la droite. Un point **influent** change nettement la droite quand on le retire. Un point éloigné des autres en $x$ a le plus de poids.
:::

:::exemple titre="Un zéro de trop"
Cinq stations, $x = 1, 2, 3, 4, 5$ ; recettes $2$, $4$, $5$, $7$ et $7$ k€ ; pente $1{,}3$. Que devient la pente si l'on tape $70$ au lieu du dernier $7$ ? Et $50$ au lieu du $5$ du milieu ?

--- solution ---

1. $\bar x = 3$ et $S_{xx} = 4 + 1 + 0 + 1 + 4 = 10$. Poids, de gauche à droite : $-0{,}2$ ; $-0{,}1$ ; $0$ ; $0{,}1$ ; $0{,}2$.
2. Dernière station : $63$ k€ de trop, donc $+63 \times 0{,}2 = 12{,}6$. La pente passe à $13{,}9$.
3. Station du milieu : $45$ k€ de trop, donc $45 \times 0 = 0$. La pente reste à $1{,}3$ ; la droite monte de $9$ k€ sans pencher, et le $R^2$ tombe à $1$ %.
4. Même faute, deux effets : au milieu, elle se voit dans les résidus ; au bout, elle se voit dans la pente.
:::

:::attention
Le plus gros résidu ne désigne pas le point qui commande. Quatre stations à $x = 2$ et une seule à $x = 10$ : la droite passe exactement par la station isolée, quelle que soit sa recette. Son résidu est nul, et elle décide pourtant seule de la pente.
:::

Que faire d'un point suspect ? D'abord, remonter à la source : une facture, un relevé. Si c'est une faute de saisie, on la corrige. Si la valeur est vraie, on la garde, on calcule la droite avec et sans ce point, et l'on écrit les deux résultats. Effacer les points qui gênent fait monter le $R^2$, et lui retire tout son sens : avec deux points, il vaut $100$ %.

:::point id=P3 type=nombre reponse="1.2"
Cinq stations sont en $x = 2$, $3$, $4$, $5$ et $11$ milliers de voitures par jour. La recette de la dernière a été saisie avec $10$ k€ de trop. De combien la pente affichée est-elle trop grande ?
:::

## Deux séries qui montent {#S4}

Une émission propose à Solène un contrat de $3$ M€ par an, contre $3$ millions d'écoutes de plus.

| Année | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|
| Écoutes, en millions | $2$ | $4$ | $7$ | $9$ | $12$ | $14$ |
| Recettes, en M€ | $10$ | $16$ | $20$ | $25$ | $30$ | $35$ |

La régression des recettes sur les écoutes donne une pente de $2{,}0$, $R^2 = 99$ % et $t = 22$. Mais en remplaçant les écoutes par l'âge de Solène, $41$ à $46$ ans, on obtient $R^2 = 99{,}8$ %. Une tendance commune n'est pas un lien.

:::definition id=def-fausse-liaison titre="Fausse liaison"
On parle de **fausse liaison** (en anglais *spurious regression*) quand deux séries paraissent liées parce que toutes deux évoluent avec le temps, et non parce que l'une agit sur l'autre.
:::

:::propriete id=prop-pente-du-temps titre="La pente que le temps fabrique"
Si $x$ monte régulièrement de $a$ par an, $y$ de $b$ par an, et si $x$ n'a aucun effet sur $y$, la régression de $y$ sur $x$ seul affiche une pente proche de $\dfrac{b}{a}$.
:::

:::demonstration de=prop-pente-du-temps
**Idée.** Le temps est une variable oubliée.

1. Le vrai modèle est $y = \beta_0 + \beta_1 x + \beta_2 t + \varepsilon$, avec $\beta_1 = 0$ et $\beta_2 = b$.
2. Le chapitre sur la variable oubliée donne la pente de la régression courte : $\beta_1 + \beta_2\,\delta$, où $\delta$ est la pente du temps sur $x$.
3. $x$ gagne $a$ par an : une unité de $x$ prend $\dfrac{1}{a}$ d'année, donc $\delta = \dfrac{1}{a}$.
4. La pente affichée vise $0 + b \times \dfrac{1}{a} = \dfrac{b}{a}$.
:::

Pour Solène, $\dfrac{5}{2{,}4} \approx 2{,}1$ : à peu près la pente du tableau. Un effet nul suffit à l'expliquer.

:::definition id=def-variations titre="Variation"
La **variation** d'une série est sa valeur moins la précédente : $\Delta y_t = y_t - y_{t-1}$. Pour un cours de bourse, on regarde plutôt le rendement, la variation en pour cent.
:::

Si $y_t = \beta_0 + \beta_1 x_t + \beta_2 t + \varepsilon_t$, on soustrait l'année d'avant : $\Delta y_t = \beta_1\,\Delta x_t + \beta_2 + \Delta\varepsilon_t$. La tendance est devenue une constante. La pente de $\Delta y$ sur $\Delta x$ ne lui doit plus rien.

:::exemple titre="Le contrôle du dossier de Solène"
Les recettes ont-elles accéléré quand les écoutes ont accéléré ?

--- solution ---

1. Hausses des écoutes : $2$ ; $3$ ; $2$ ; $3$ ; $2$. Hausses des recettes : $6$ ; $4$ ; $5$ ; $5$ ; $5$.
2. Années à $+3$ millions d'écoutes : $\dfrac{4 + 5}{2} = 4{,}5$ M€ en moyenne.
3. Années à $+2$ millions : $\dfrac{6 + 5 + 5}{3} \approx 5{,}3$ M€.
4. Aucune trace d'un effet. Cinq hausses ne prouvent pas qu'il est nul ; elles montrent que le $R^2$ de $99$ % n'était pas une preuve.
:::

:::attention
Les variations ne sont pas une baguette magique. Elles retirent une tendance, pas une autre variable oubliée ; et elles laissent peu de choses à voir quand l'effet met plusieurs mois à venir. Avant de croire à une cause, on veut les variations **et** un mécanisme.
:::

:::finance faits="inflation_france_2022_pct,inflation_france_2023_pct,inflation_france_2024_pct,inflation_france_2025_pct,sp500_fin_2021,sp500_fin_2022,sp500_fin_2023,sp500_fin_2024,sp500_fin_2025,sp500_var_2022_pct,sp500_var_2023_pct,sp500_var_2024_pct,sp500_var_2025_pct"
En France, les prix ont augmenté de 5,2 % en 2022, 4,9 % en 2023, 2,0 % en 2024 et 0,9 % en 2025. Sur ces mêmes années, le S&P 500 a varié de −19,44 %, 24,23 %, 23,31 % et 16,39 %, en dollars. Fins d'année de l'indice, de 2021 à 2025 : 4 766,18 ; 3 839,50 ; 4 769,83 ; 5 881,63 ; 6 845,50 points. De 2021 à 2025, le niveau des prix et celui de l'indice ont une corrélation de +0,70 ; les quatre variations, de −0,50. L'un ne prouve pas que l'inflation fait monter la bourse, l'autre ne prouve pas qu'elle la fait baisser : quatre années ne suffisent pas, et la seule année 2022 pèse très lourd.
:::

Le programme suivant tire mille couples de séries sans aucun lien, et compte celles qui dépassent un $R^2$ de $50$ %.

:::python
```python
import random
random.seed(7)

def r2(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    ab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    aa = sum((x - ma) ** 2 for x in a)
    bb = sum((y - mb) ** 2 for y in b)
    return ab ** 2 / (aa * bb)

def pas():
    return [1 if random.random() < 0.5 else -1 for i in range(60)]

def chemin(p):
    return [sum(p[:i + 1]) for i in range(60)]

niveaux = variations = 0
for couple in range(1000):
    a, b = pas(), pas()
    niveaux += r2(chemin(a), chemin(b)) > 0.5
    variations += r2(a, b) > 0.5
print(f'niveaux : {niveaux} sur 1000')
print(f'variations : {variations} sur 1000')
```

```sortie
niveaux : 165 sur 1000
variations : 0 sur 1000
```
:::

:::point id=P4 type=nombre reponse="0.35"
Une série $x$ monte de $20$ par an, une série $y$ de $7$ par an, régulièrement et sans lien. On régresse $y$ sur $x$, sans le temps. Quelle pente attends-tu ?
:::

Reste à ranger les maladies en deux familles.

| Défaut | Ce qu'il fausse |
|---|---|
| Variable oubliée, liée à $x$ | la pente |
| Relation courbe, ajustée par une droite | la pente |
| Faute de saisie sur un point au bout du nuage | la pente |
| Bruit qui grandit, sans lien avec $x$ en moyenne | l'erreur type seulement |
| Bruit qui dure, sans lien avec $x$ | l'erreur type seulement |

Quand c'est la pente, ajouter des données du même genre n'aide pas : on obtient une réponse fausse, avec plus d'assurance. Quand c'est l'erreur type, on corrige le doute, pas l'effet.

:::point id=P5 type=nombre reponse="1.5"
Un tableau affiche une pente de $1{,}8$ et une erreur type de $0{,}6$. Comme les erreurs se suivent d'un mois à l'autre, la bonne erreur type est **deux fois plus grande**. Quel est le rapport $t$ corrigé ?
:::

## Comme en entretien {#S5}

Ces questions reviennent souvent sous d'autres habits. Le réflexe à avoir : combien d'observations sont vraiment neuves, et que resterait-il en variations ?

:::exemple titre="Neuf copies"
Six stations donnent $t = 2$. On colle le fichier en neuf exemplaires. Que devient $t$ ?

--- solution ---

1. **Comment y penser.** $\mathrm{ES} = \sqrt{\dfrac{\mathrm{SCR}}{(n - 2)\,S_{xx}}}$ : $\mathrm{SCR}$ et $S_{xx}$ sont multipliés par $9$ et se compensent. Seul $n - 2$ change, de $4$ à $52$.
2. L'erreur type est divisée par $\sqrt{13} \approx 3{,}6$ : $t \approx 7{,}2$.
3. **À dire.** « Aucune information n'a été ajoutée : ce $t$ est faux. »
:::

:::exemple titre="Une prévision à 99,8 %"
« Mon modèle prévoit le cours de demain à partir de celui d'aujourd'hui, avec $R^2 = 99{,}8$ %. » Qu'en penses-tu ?

--- solution ---

1. **Comment y penser.** Un cours bouge peu d'un jour à l'autre, par rapport à tout le chemin qu'il a fait en plusieurs années. Annoncer « comme aujourd'hui » donne déjà un $R^2$ énorme.
2. On demande le $R^2$ sur les **rendements**. Là, $1$ % serait déjà remarquable.
3. **À dire.** « Ce $R^2$ mesure la ressemblance d'un cours avec celui de la veille. Montrez-moi les rendements, et une prévision toute bête pour comparer. »
:::

:::resume
- Regarde le nuage des résidus avant le tableau : quatre nuages différents peuvent donner les mêmes nombres.
- Un motif dans les résidus est une piste : courbe, éventail, point isolé, suite de mêmes signes.
- Bruit qui grandit ou qui dure, sans lien avec $x$ : la pente reste juste en moyenne, l'erreur type ne vaut plus rien.
- Coller $k$ fois les mêmes lignes ne change pas la pente et divise l'erreur type par $\sqrt{\dfrac{kn - 2}{n - 2}}$.
- Poids d'un point dans la pente : $\dfrac{x_i - \bar x}{S_{xx}}$. Loin en $x$, il commande ; son résidu peut être nul.
- Deux séries qui montent, sans lien : la pente affichée est proche du rapport de leurs vitesses de hausse.
- Contrôle : comparer les variations, puis chercher un mécanisme. Peu de variations ne prouvent rien, ni dans un sens ni dans l'autre.
:::

:::references
- [hyndman-prevision] couvre : la lecture des résidus, l'autocorrélation et les fausses liaisons entre séries ; en anglais.
:::
