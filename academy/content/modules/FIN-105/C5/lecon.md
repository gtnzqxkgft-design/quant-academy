## Le prix de revente, c'est qui ? {#S1}

:::presentation
Un cours de bourse ne dit pas s'il est cher. Il dit un chiffre, et derrière ce chiffre se cachent des suppositions sur les dividendes des trente, des soixante prochaines années. Ce chapitre t'apprend à les faire sortir : tu sauras donner une valeur à une action, puis faire le chemin inverse et lire, dans un cours, l'avenir auquel ses acheteurs doivent croire.
:::

:::objectifs
- Expliquer pourquoi une action vaut ses dividendes futurs, même quand on compte la revendre vite.
- Calculer une valeur avec la formule de Gordon-Shapiro, et dire quand elle n'a pas le droit de servir.
- Trouver la croissance que suppose un cours, puis juger si elle est tenable.
- Relier la croissance aux bénéfices gardés, et valoriser une croissance rapide puis lente.
:::

Dans tout le chapitre, les impôts et les frais sont ignorés. Les dividendes tombent en fin d'année, le premier dans un an. Sauf mention contraire, les sociétés sont fictives. Un point veut dire un point de pourcentage : passer de $6$ % à $7$ %, c'est monter d'un point.

Une action ne rembourse rien et ne promet rien. Son propriétaire reçoit des dividendes, puis le prix de revente. Le rendement qu'il exige pour accepter ce risque se note $k$. Ici, il est donné.

:::propriete id=prop-un-an titre="Garder l'action un an"
Si l'action verse $D_1$ dans un an et se revend alors $P_1$, on peut la payer aujourd'hui $P_0 = \dfrac{D_1 + P_1}{1 + k}$. À ce prix, on gagne exactement le taux $k$.
:::

Mais d'où sort $P_1$ ? De l'acheteur suivant, qui fait le même calcul un an plus tard. En remplaçant $P_1$, puis $P_2$, et ainsi de suite, le prix de revente recule de plus en plus loin, et sa part fond.

:::definition id=def-valeur titre="Valeur d'une action"
La **valeur d'une action** est la somme de tous ses dividendes futurs, chacun ramené à aujourd'hui au taux $k$ : $P_0 = \dfrac{D_1}{1 + k} + \dfrac{D_2}{(1 + k)^2} + \dfrac{D_3}{(1 + k)^3} + \dots$
:::

Prends une action qui vaut $60$ €, comme celle de l'exemple qui suit. Gardée un an, elle apporte $2$ € de dividendes et $58$ € de revente, vus d'aujourd'hui. Gardée trente ans : $41$ € et $19$ €. Gardée soixante ans : $54$ € et $6$ €. Le total ne bouge pas.

:::exemple titre="Deux propriétaires, un seul prix"
Sormelle versera $2{,}40$ € dans un an, puis $2{,}46$ €. On exige $6{,}5$ % par an. L'action se revendra $61{,}50$ € dans un an, ou $63{,}04$ € dans deux ans. Que vaut-elle aujourd'hui, selon qu'on la garde un an ou deux ?

--- solution ---

1. Un an : $\dfrac{2{,}40 + 61{,}50}{1{,}065} = 60{,}00$ €.
2. Deux ans : $\dfrac{2{,}40}{1{,}065} + \dfrac{2{,}46 + 63{,}04}{1{,}065^2} = 60{,}00$ €.
3. La durée déplace la valeur du prix de revente vers les dividendes. Elle ne l'augmente pas.
:::

:::point id=P1 type=nombre reponse="35" unite="€" tolerance="0.01"
Exemple fictif. Une action versera $1{,}50$ € dans un an, et se revendra aussitôt $36{,}30$ €. On exige $8$ % par an. Combien peut-on la payer aujourd'hui, au plus, en € ? Arrondis au centime.
:::

## Une file sans fin qui grandit {#S2}

Additionner des dividendes sans fin paraît impossible. Une hypothèse débloque tout : le dividende grandit au même rythme $g$ chaque année. Tu connais déjà cette file sur une durée finie, c'est la rente croissante. Il reste à la laisser courir.

:::propriete id=prop-gordon titre="Formule de Gordon-Shapiro"
Si le premier dividende $D_1$ tombe dans un an, puis grandit de $g$ par an sans fin, et si $g < k$ : $P_0 = \dfrac{D_1}{k - g}$. Les taux sont en décimal. Le dernier dividende versé, $D_0$, donne $D_1 = D_0 \times (1 + g)$.
:::

:::demonstration de=prop-gordon
**Idée.** Additionner $n$ dividendes, puis laisser $n$ grandir.

1. Vu d'aujourd'hui, le premier dividende vaut $\dfrac{D_1}{1 + k}$. Chaque suivant vaut le précédent multiplié par $q = \dfrac{1 + g}{1 + k}$.
2. La somme géométrique donne $V_n = \dfrac{D_1}{1 + k} \times \dfrac{1 - q^n}{1 - q}$, car $q \neq 1$.
3. Or $(1 + k)(1 - q) = (1 + k) - (1 + g) = k - g$. Donc $V_n = \dfrac{D_1}{k - g} \times (1 - q^n)$.
4. Si $g < k$, et avec $g > -1$, on a $0 < q < 1$ : $q^n$ tend vers $0$. Il reste $\dfrac{D_1}{k - g}$.
:::

La formule date son résultat : elle donne la valeur **un an avant** le premier dividende compté. Si ce dividende tombe dans un an, c'est la valeur d'aujourd'hui.

:::exemple titre="La valeur, et sa suite dans un an"
$D_1 = 2{,}40$ €, $k = 6{,}5$ %, $g = 2{,}5$ %. Que vaut l'action aujourd'hui, et dans un an ?

--- solution ---

1. Aujourd'hui : $\dfrac{2{,}40}{0{,}065 - 0{,}025} = \dfrac{2{,}40}{0{,}04} = 60$ €.
2. Dans un an, le premier dividende compté est $2{,}40 \times 1{,}025 = 2{,}46$ € : $\dfrac{2{,}46}{0{,}04} = 61{,}50$ €.
3. L'actionnaire gagne $\dfrac{2{,}40}{60} = 4$ % de dividende et $2{,}5$ % de hausse : $6{,}5$ % en tout.
:::

Cette lecture sert beaucoup : $k = \dfrac{D_1}{P_0} + g$. Le rendement exigé vient de deux poches, le dividende et la croissance.

:::attention
Le dividende du haut est celui qui **n'est pas encore versé**. Une action qui vient de verser $2{,}00$ €, avec $g = 4$ % et $k = 9$ %, vaut $\dfrac{2{,}08}{0{,}05} = 41{,}60$ €, et non $40$ €.
:::

:::attention
Si $g \geq k$, les dividendes vus d'aujourd'hui ne diminuent plus : leur somme dépasse tous les nombres. La formule affiche alors un prix négatif ou divise par zéro. Ce nombre ne veut rien dire sur l'action. C'est l'hypothèse « pour toujours » qui est fausse.
:::

Même quand tout va bien, la valeur vient de loin. Avec ces chiffres, dix ans de dividendes n'apportent que $19$ € sur $60$, et il faut $61$ ans pour en réunir $90$ %.

:::point id=P2 type=nombre reponse="51" unite="€" tolerance="0.01"
Exemple fictif. Une action vient de verser $2{,}50$ €. Son dividende grandira de $2$ % par an, sans fin. On exige $7$ % par an. Que vaut-elle ce soir, en € ? Arrondis au centime.
:::

## Les hypothèses à la barre {#S3}

:::propriete id=prop-ecart titre="L'écart commande"
À dividende $D_1$ fixé, la valeur dépend seulement de l'**écart** $k - g$. Diviser l'écart par deux double la valeur. Plus l'écart est étroit, plus une petite erreur sur $k$ ou $g$ change le résultat.
:::

Pour $1$ € de dividende attendu, un écart de $5$ points donne $20$ €, un écart de $4$ points $25$ €. De $2$ points à $1$, on passe de $50$ à $100$ €.

:::exemple titre="Un point de plus"
$D_1 = 2{,}40$ €, $k = 6{,}5$ %, $g = 2{,}5$ % : $60$ €. Que devient cette valeur si $g$ monte d'un point ? Si $k$ monte d'un point ?

--- solution ---

1. $g = 3{,}5$ % : $\dfrac{2{,}40}{0{,}03} = 80$ €, soit un tiers de plus.
2. $k = 7{,}5$ % : $\dfrac{2{,}40}{0{,}05} = 48$ €, soit un cinquième de moins.
3. Un point ne fait pas un pour cent : il change le bas de la fraction.
:::

:::propriete id=prop-limites titre="Ce que la formule suppose, et ce qu'elle ne voit pas"
Elle suppose un dividende dès l'an prochain, **une seule** croissance sans fin, inférieure à $k$, et un taux $k$ connu et constant. Elle ne voit ni l'argent rendu par des rachats d'actions, ni le surprix payé pour prendre le contrôle d'une société. Elle ne suppose **pas** que l'on garde l'action : le prix de revente contient les dividendes suivants.
:::

On connaît rarement $g$. Le cours, lui, est affiché. On peut donc retourner la formule.

:::definition id=def-implicite titre="Croissance implicite"
La **croissance implicite** d'un cours $P_0$ est la croissance sans fin qu'il faut supposer pour que ce cours soit juste : $g = k - \dfrac{D_1}{P_0}$. Le rapport $\dfrac{D_1}{P_0}$ est le **rendement du dividende**.
:::

Avec $8$ % exigés, une action qui verse $5$ % de son cours doit grandir de $3$ %. Une action qui n'en verse que $1$ % doit grandir de $7$ %.

Un petit rendement du dividende n'annonce donc pas une société avare. Il annonce des acheteurs qui comptent sur une forte croissance.

:::exemple titre="Six pour cent, pour toujours ?"
Une action cote $64$ €, versera $1{,}60$ €, et l'on exige $8{,}5$ %. L'économie grandit de $3$ % par an. Le bénéfice de la société en pèse un millième. Que penser de ce cours ?

--- solution ---

1. $\dfrac{1{,}60}{64} = 2{,}5$ %, donc $g = 8{,}5 - 2{,}5 = 6$ % par an.
2. Chaque année, le poids de la société dans l'économie est multiplié par $\dfrac{1{,}06}{1{,}03} = 1{,}0291$.
3. Il atteindrait $100$ % après $\dfrac{\ln 1\,000}{\ln 1{,}0291} = 241$ ans. C'est impossible : la croissance ralentira avant. Il faut dire quand, et refaire le calcul.
:::

:::attention
Pour un même cours de $40$ € et un dividende de $1{,}20$ €, on lit $5$ % si l'on exige $8$ %, et $4$ % si l'on exige $7$ %. Le cours ne fixe que l'écart, $3$ points. Donne toujours $k$ avec ta réponse.
:::

:::point id=P3 type=nombre reponse="3.5" unite="%" tolerance="0.01"
Exemple fictif. Une action cote $80$ € et versera $3{,}60$ € dans un an. On exige $8$ % par an. Quelle croissance sans fin ce cours suppose-t-il, en % par an ?
:::

## D'où vient la croissance ? {#S4}

Une société qui ne s'endette pas et n'émet pas d'action nouvelle grandit avec l'argent qu'elle garde. On note $d$ la part du bénéfice distribuée. Le **ROE** (return on equity, rentabilité des capitaux propres) est ici le bénéfice de l'année divisé par les capitaux propres du **début** de l'année.

:::propriete id=prop-soutenable titre="Croissance soutenable"
Si le ROE et la part distribuée $d$ restent constants, sans dette nouvelle ni action nouvelle, le bénéfice et le dividende grandissent de $g = ROE \times (1 - d)$ par an.
:::

:::demonstration de=prop-soutenable
**Idée.** Suivre les capitaux propres pendant un an.

1. Au début de l'année, ils valent $E$. Le bénéfice est $ROE \times E$.
2. La société garde $(1 - d) \times ROE \times E$. Ses capitaux propres deviennent $E \times (1 + ROE \times (1 - d))$.
3. Le bénéfice suivant est $ROE$ fois ce montant : il a grandi de $ROE \times (1 - d)$. Le dividende, part fixe du bénéfice, grandit autant.
:::

:::exemple titre="L'argent gardé"
Capitaux propres : $300$ €. ROE : $10$ %. Part distribuée : $60$ %. De combien le bénéfice grandit-il ?

--- solution ---

1. Bénéfice : $30$ €. Gardé : $30 \times 0{,}4 = 12$ €.
2. L'année suivante : $312 \times 0{,}10 = 31{,}20$ €.
3. Hausse : $\dfrac{31{,}20}{30} - 1 = 4$ %, soit $10 \times 0{,}4$.
:::

Garder davantage baisse le dividende de l'an prochain et augmente la croissance. L'effet sur la valeur dépend d'une seule comparaison.

:::exemple titre="Deux cidreries"
Chacune attend $5$ € de bénéfice par action, et en distribue $40$ %. On exige $10$ %. La première a un ROE de $12$ %, la seconde de $8$ %. Que valent-elles ?

--- solution ---

1. Tout distribuer, sans grandir, vaudrait $\dfrac{5}{0{,}10} = 50$ €.
2. ROE de $12$ % : $g = 7{,}2$ %, valeur $\dfrac{2}{0{,}10 - 0{,}072} = 71{,}43$ €.
3. ROE de $8$ % : $g = 4{,}8$ %, valeur $\dfrac{2}{0{,}10 - 0{,}048} = 38{,}46$ €.
4. La seconde grandit chaque année, et vaut pourtant moins. L'argent gardé y rapporte $8$ % à des actionnaires qui en exigent $10$.
:::

:::attention
La croissance n'enrichit l'actionnaire que si l'argent gardé rapporte **plus** que $k$. S'il rapporte exactement $k$, garder ou distribuer donne la même valeur.
:::

:::finance sans_donnees="comptes publiés de L'Oréal, recopiés et contrôlés par un test"
En 2025, L'Oréal a publié un bénéfice, part du groupe, de $6\,127{,}2$ M€, et a versé $3\,781{,}6$ M€ de dividendes dans l'année. Ses capitaux propres valaient $33\,133{,}3$ M€ au début de l'année. L'argent gardé représente $\dfrac{6\,127{,}2 - 3\,781{,}6}{33\,133{,}3} = 7{,}1$ % de ces capitaux. C'est le rythme de croissance que donnerait la même année répétée à l'identique, sans autre mouvement. Ce n'est ni une prévision, ni un conseil.
:::

:::point id=P4 type=nombre reponse="4" unite="%" tolerance="0.01"
Exemple fictif. Une société gagne chaque année $16$ € pour $100$ € de capitaux propres, et distribue $75$ % de son bénéfice. Ni dette nouvelle, ni action nouvelle. À quel rythme son bénéfice peut-il grandir, en % par an ?
:::

## Vite, puis lentement {#S5}

Une jeune société peut grandir plus vite que $k$, mais pas pour toujours. On coupe donc sa file de dividendes en deux : une phase rapide, comptée dividende par dividende, et une phase lente, confiée à la formule.

:::propriete id=prop-deux-phases titre="Deux phases"
Si le dividende grandit de $g$ par an, sans fin, **après** l'année $N$, avec $g < k$ : $P_0 = \dfrac{D_1}{1 + k} + \dots + \dfrac{D_N}{(1 + k)^N} + \dfrac{P_N}{(1 + k)^N}$, avec $P_N = \dfrac{D_N \times (1 + g)}{k - g}$.
:::

Avec trois années rapides, on compte donc trois dividendes un par un. La formule remplace tous les suivants par un prix, daté de l'année $3$.

:::exemple titre="Trois années rapides"
Dividendes de $1{,}00$ €, $1{,}20$ € et $1{,}44$ €, puis $+4$ % par an sans fin. On exige $9$ %. Que vaut l'action ?

--- solution ---

1. Dividendes rapides, vus d'aujourd'hui : $\dfrac{1{,}00}{1{,}09} + \dfrac{1{,}20}{1{,}09^2} + \dfrac{1{,}44}{1{,}09^3} = 3{,}04$ €.
2. Prix dans trois ans : $\dfrac{1{,}44 \times 1{,}04}{0{,}09 - 0{,}04} = 29{,}95$ €.
3. Vu d'aujourd'hui : $\dfrac{29{,}95}{1{,}09^3} = 23{,}13$ €.
4. Valeur : $3{,}04 + 23{,}13 = 26{,}17$ €. Près de $90$ % viennent de la phase lente.
:::

:::python
```python
k, g = 0.09, 0.04
dividendes = [1.00, 1.20, 1.44]
valeur = 0
for annee in range(1, 4):                                  # la phase rapide
    valeur = valeur + dividendes[annee - 1] / (1 + k) ** annee
prix_futur = dividendes[-1] * (1 + g) / (k - g)            # le prix à l'année 3
valeur = valeur + prix_futur / (1 + k) ** 3
print(round(prix_futur, 2), round(valeur, 2))
```

```sortie
29.95 26.17
```
:::

:::attention
Le dividende du haut est celui de l'année $4$, mais le prix obtenu est celui de l'année $3$ : on recule de **trois** ans. Reculer de quatre coûterait près de deux euros par action.
:::

La même idée donne un prix à une société qui ne verse rien pour l'instant. Si le premier dividende tombe dans six ans, la formule pose un prix à l'année $5$, et il reste cinq ans à reculer.

:::point id=P5 type=nombre reponse="41.59" unite="€" tolerance="0.02"
Exemple fictif. Une action versera $2{,}00$ € dans un an et $2{,}60$ € dans deux ans. Ensuite, son dividende grandira de $3$ % par an, sans fin. On exige $9$ % par an. Combien vaut-elle aujourd'hui, en € ? Arrondis au centime.
:::

## Comme en entretien {#S6}

Devant un cours, trois questions dans l'ordre : que suppose-t-il ? cette supposition tient-elle ? que vaudrait l'action avec une supposition plus sage ?

:::exemple titre="Ce cours est-il raisonnable ?"
Pétillor cote $84$ €, versera $2{,}10$ € dans un an, et l'on exige $8$ %. L'économie grandit de $3$ % par an.

--- solution ---

1. **Comment y penser.** Je ne juge pas le prix, je lis ce qu'il suppose : $8 - \dfrac{2{,}10}{84} \times 100 = 5{,}5$ % par an, sans fin.
2. Avec $3$ %, l'action vaudrait $\dfrac{2{,}10}{0{,}05} = 42$ €, la moitié.
3. **À voix haute.** « Ce cours demande de croire à cinq et demi pour cent pour toujours. Aucune société ne grandit plus vite que l'économie sans fin. Il peut tenir si la croissance rapide a une durée : je voudrais la connaître. »
:::

:::exemple titre="Vingt-cinq fois les bénéfices"
Le **PER** (price earnings ratio) est le cours divisé par le bénéfice par action, ici celui de l'an prochain. Une société distribue $50$ % de son bénéfice, et l'on exige $9$ %. Que suppose un PER de $25$ ?

--- solution ---

1. **Comment y penser.** Pour $1$ € de bénéfice, le dividende vaut $0{,}50$ € et le cours $25$ € : $2$ % de rendement du dividende.
2. $g = 9 - 2 = 7$ % par an. Un PER de $10$ n'en supposerait que $4$ %.
3. **À voix haute.** « Vingt-cinq fois n'est ni cher ni bon marché en soi. C'est un pari sur sept pour cent de croissance. »
:::

:::exemple titre="La même hausse de taux, deux chutes"
Deux actions suivent la formule. Le dividende attendu vaut $2$ % du cours pour l'une, $5$ % pour l'autre. $k$ monte d'un point, le reste ne bouge pas.

--- solution ---

1. **Comment y penser.** $\dfrac{D_1}{P_0} = k - g$ : l'écart est de $2$ points, ou de $5$.
2. La première est multipliée par $\dfrac{2}{3}$ : $-33{,}33$ %. La seconde par $\dfrac{5}{6}$ : $-16{,}67$ %.
3. **À voix haute.** « Plus l'argent attendu est lointain, plus une hausse du taux fait mal. Une action de croissance réagit comme une obligation longue. »
:::

D'où vient $k$, et comment valoriser une société à partir de sa trésorerie ou de ses concurrentes ? Ces questions ont leurs propres modules, plus loin dans le parcours.

:::resume
- La valeur d'une action est la somme de ses dividendes futurs, ramenés à aujourd'hui au taux exigé $k$. Le prix de revente contient les dividendes suivants.
- Gordon-Shapiro : $P_0 = \dfrac{D_1}{k - g}$, seulement si $g < k$, avec le **prochain** dividende, pas le dernier versé.
- Un point de $g$ ou de $k$ change l'écart, donc beaucoup la valeur.
- Croissance implicite : $g = k - \dfrac{D_1}{P_0}$. Elle dépend du $k$ choisi.
- Croissance soutenable : $g = ROE \times (1 - d)$. Garder l'argent n'enrichit que si le ROE dépasse $k$.
- Deux phases : la formule pose un prix à la fin de la phase rapide, puis on recule d'autant d'années.
- Erreurs fréquentes : compter le dividende déjà versé, reculer d'une année de trop, prendre le bénéfice pour le dividende.
:::

:::references
- [openstax-finance] couvre : la valorisation des actions par les dividendes, en anglais.
- [bkm-investments] couvre : les modèles de dividendes, la croissance soutenable et le PER, en anglais.
- [mit-15-401] couvre : la valorisation des actions et la rente croissante sans fin, en anglais.
- [loreal-urd-2025] couvre : les comptes publiés de L'Oréal pour 2025.
:::
