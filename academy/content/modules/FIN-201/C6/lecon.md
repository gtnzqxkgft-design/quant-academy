## Un petit coup de pouce {#S1}

:::presentation
Un DCF donne un nombre : $25{,}15$ € pour l'action Astrévane. La bourse en donne un autre : $30$ €. Il suffirait de baisser le CMPC de trois quarts de point pour les réconcilier, et personne ne s'en apercevrait. Ce chapitre apprend à faire mieux : mesurer ce qui fait bouger une valeur, la présenter en fourchette, raconter des histoires cohérentes, puis demander au cours ce qu'il suppose.
:::

:::objectifs
- Mesurer l'effet d'un point de taux ou de croissance sur une valeur.
- Construire une table de sensibilité : CMPC en lignes, croissance sans fin en colonnes.
- Bâtir des scénarios où toutes les hypothèses suivent une même cause, et les pondérer.
- Retrouver la croissance qu'un cours suppose, par un DCF inversé.
- Juger si cette hypothèse tient debout, et l'écrire sans donner de conseil.
:::

Conventions du chapitre. $F$ est le flux disponible **pour l'entreprise**, $k$ le CMPC, $g$ la croissance sans fin, $VT$ la valeur terminale, datée de la fin de la dernière année prévue. Les montants sont en millions d'euros, au dixième, les valeurs par action en euros, au centime. **Astrévane**, exemple fictif, fabrique des viseurs d'étoiles pour satellites : trois flux prévus ($33{,}0$ ; $43{,}8$ ; $50{,}49$), un flux normal de $54{,}47$ pour $g = 2$ %, un CMPC de $8$ %, $200$ M€ de dettes à retirer, $25$ millions d'actions.

:::definition id=def-sensibilite titre="La sensibilité"
La **sensibilité** (*sensitivity*) d'une valeur à une hypothèse, c'est ce que devient cette valeur quand on change l'hypothèse, toutes les autres restant fixées.
:::

Une suite de flux sans fin vaut $\dfrac{F}{k - g}$. Ce n'est pas le taux seul qui la commande : c'est l'**écart** $k - g$.

:::propriete id=prop-ecart titre="Tout se joue dans l'écart"
Si le flux $F$ ne change pas et si l'écart $k - g$ passe de $e$ à $e'$ (deux nombres positifs), la valeur de la suite est multipliée par $\dfrac{e}{e'}$.
:::

:::demonstration de=prop-ecart
Avant, la suite vaut $\dfrac{F}{e}$ ; après, $\dfrac{F}{e'}$. Le rapport des deux vaut

$$\frac{F/e'}{F/e} = \frac{e}{e'}$$

Le flux disparaît : seul compte le rapport des écarts.
:::

:::exemple titre="L'eau et les robots"
Exemple fictif. Deux sociétés verseront $6$ M€ l'an prochain. Taux exigé : $8$ %. Croissance sans fin : $2$ % pour l'eau, $5$ % pour les robots. Le taux passe à $7$ %.

--- solution ---

1. L'eau : l'écart passe de $6$ à $5$ points. La valeur passe de $100$ à $120$ M€, soit $+20$ %.
2. Les robots : l'écart passe de $3$ à $2$ points. La valeur passe de $200$ à $300$ M€, soit $+50$ %.
:::

La même erreur n'a donc pas le même effet dans les deux sens. Pour Astrévane, un point de CMPC en moins ajoute $6{,}83$ € à l'action ; un point en plus en retire $4{,}87$. Et trois points en moins n'ajoutent pas trois fois $6{,}83$ € : à $5$ %, l'action vaudrait $59{,}33$ €, et non $45{,}64$.

:::attention
Une sensibilité se mesure tout près d'un calcul. On ne la prolonge pas comme une droite : plus l'écart $k - g$ est mince, plus le point suivant pèse.
:::

:::point id=P1 type=nombre reponse="12.5" tolerance="0.05" unite="%"
Exemple fictif. Une suite de flux grandit de $3$ % par an, sans fin. Le taux exigé passe de $7{,}5$ à $7$ %. Le flux de l'an prochain ne change pas. De quel pourcentage la valeur de cette suite augmente-t-elle ?
:::

## Vingt-cinq témoins {#S2}

Deux hypothèses qui bougent ensemble n'ajoutent pas leurs effets. Chez Astrévane, un demi-point de CMPC en moins vaut $+3{,}10$ €, un demi-point de croissance en plus vaut $+2{,}48$ €. Les deux à la fois : $+6{,}14$ €. Il faut donc les croiser.

:::definition id=def-table titre="La table de sensibilité"
Une **table de sensibilité** (*sensitivity table*) donne la valeur pour chaque couple d'hypothèses : ici, un CMPC par ligne et une croissance sans fin par colonne. Chaque case est un DCF entier, refait avec son couple.
:::

:::exemple titre="Une case : CMPC de 7,5 %, croissance de 2,5 %"
Exemple fictif. Astrévane, tout le reste inchangé. Que vaut une action dans cette case ?

--- solution ---

1. Les trois flux prévus, au nouveau taux : $109{,}2$ M€.
2. Le flux normal change aussi : plus de croissance demande plus de BFR. Il passe de $54{,}470$ à $54{,}227$ M€.
3. La suite : $\dfrac{54{,}227}{0{,}05} = 1\,084{,}5$ M€, soit $\dfrac{1\,084{,}5}{1{,}075^3} = 873{,}0$ M€ aujourd'hui.
4. L'action : $\dfrac{109{,}2 + 873{,}0 - 200}{25} = 31{,}29$ €.
:::

La table complète, en euros par action, arrondis à l'euro. En lignes, le CMPC ; en colonnes, la croissance sans fin, tous deux en %.

| CMPC | $1$ | $1{,}5$ | $2$ | $2{,}5$ | $3$ |
|---|---|---|---|---|---|
| $7$ | $26$ | $29$ | $32$ | $36$ | $40$ |
| $7{,}5$ | $24$ | $26$ | $28$ | $31$ | $35$ |
| $8$ | $21$ | $23$ | $25$ | $28$ | $31$ |
| $8{,}5$ | $19$ | $21$ | $23$ | $25$ | $27$ |
| $9$ | $17$ | $19$ | $20$ | $22$ | $24$ |

On la lit en trois temps. Au centre, le calcul : $25{,}15$ €. Autour, à un demi-point près, une fourchette que l'on peut défendre : de $20{,}76$ à $31{,}29$ €. Et la place du cours, $30$ € : six cases sur vingt-cinq y arrivent, toutes du côté des taux bas et des croissances fortes.

:::attention
Six cases sur vingt-cinq ne font pas $24$ % de chances. Les lignes et les colonnes ont été choisies par celui qui fait la table : en les décalant, on change le compte. La table montre ce qui pèse, pas ce qui est probable. Et une table dont les pas sont minuscules donne une fourchette étroite, sans rien prouver.
:::

:::point id=P2 type=nombre reponse="12.5" tolerance="0.02" unite="€"
Exemple fictif. Une société versera $9$ M€ l'an prochain, puis une croissance sans fin. Dette nette : $60$ M€. Actions : $6$ millions. Combien d'euros par action séparent la case « CMPC de $8$ %, croissance de $2$ % » de la case « $7$ %, $3$ % » ?
:::

## Des histoires qui se tiennent {#S3}

:::definition id=def-scenario titre="Le scénario"
Un **scénario** (*scenario*) part d'une cause, et change ensemble toutes les hypothèses que cette cause touche : ventes, marge, investissements, BFR, croissance sans fin.
:::

La table et le scénario ne répondent pas à la même question. La table dit quelles hypothèses pèsent. Le scénario dit ce qui pourrait arriver. Il oblige aussi à la cohérence : des prix qui tombent, des coûts inchangés et une marge qui monte ne vont pas ensemble. Des ventes qui doublent sans investissement non plus, si les machines tournent déjà à plein.

:::exemple titre="Astrévane, le mauvais jour"
Exemple fictif. Un concurrent casse les prix. La marge de REX tombe de $12$ à $10$ %, la croissance sans fin de $2$ à $1{,}5$ %. CMPC : $8$ %.

--- solution ---

1. Les flux refaits : $24{,}0$ ; $33{,}9$ ; $40{,}1$ M€, soit $83{,}1$ M€ aujourd'hui. Flux normal : $44{,}16$ M€.
2. La suite : $\dfrac{44{,}16}{0{,}065} = 679{,}4$ M€, soit $539{,}3$ M€ aujourd'hui.
3. L'action : $\dfrac{83{,}1 + 539{,}3 - 200}{25} = 16{,}90$ €.
:::

L'histoire inverse, avec $14$ % de marge et $2{,}5$ % de croissance, donne $34{,}79$ €.

Quand on sait donner une chance à chaque scénario, on calcule une valeur **moyenne** : chaque valeur, multipliée par sa chance. C'est une **espérance**. Elle ne se confond pas avec la valeur la plus probable. Exemple fictif : l'action Murmurelle vaudrait $10$ € si son nouvel appareil auditif est refusé ($30$ % de chances), $20$ € s'il est autorisé et se vend calmement ($45$ %), $60$ € en cas de grand succès ($25$ %).

$$0{,}30 \times 10 + 0{,}45 \times 20 + 0{,}25 \times 60 = 27$$

$27$ € en moyenne ; la valeur la plus probable est $20$ €. À un cours de $24$ €, l'action vaut moins que son prix trois fois sur quatre, et pourtant plus en moyenne. Mais avec $17{,}5$ % de chances de grand succès au lieu de $25$, et le reste en ventes calmes, la moyenne retombe à $24$ € : c'est cette chance-là qu'il faut défendre.

:::point id=P3 type=nombre reponse="31.5" tolerance="0.02" unite="€"
Exemple fictif. Une action vaudrait $12$ € ($25$ % de chances), $30$ € ($60$ %) ou $70$ € ($15$ %). Quelle est sa valeur moyenne, chaque cas compté selon sa chance, en € ?
:::

## 30 € passe aux aveux {#S4}

Jusqu'ici, on cherchait une valeur pour la comparer au prix. On peut faire l'inverse : partir du prix, et chercher ce qu'il faut croire pour le payer.

:::definition id=def-inverse titre="Le DCF inversé"
Le **DCF inversé** (*reverse DCF*) part du cours et remonte jusqu'à une seule hypothèse, le plus souvent la croissance sans fin, toutes les autres étant fixées.
:::

Avec $n$ années prévues, les marches sont : le cours, fois le nombre d'actions ; plus la dette nette et les autres dettes, ce qui donne la valeur d'entreprise ; moins les flux prévus, vus d'aujourd'hui ; fois $(1 + k)^n$, ce qui donne $VT$. Enfin, comme $VT = \dfrac{F_{n+1}}{k - g}$ :

$$g = k - \frac{F_{n+1}}{VT}$$

:::exemple titre="Ce que supposent 30 € chez Astrévane"
Exemple fictif. Cours de $30$ €. Les trois flux prévus valent $108{,}2$ M€ aujourd'hui.

--- solution ---

1. L'entreprise : $30 \times 25 + 200 = 950$ M€.
2. La suite, aujourd'hui : $950 - 108{,}2 = 841{,}8$ M€.
3. La suite, fin de l'année 3 : $841{,}8 \times 1{,}08^3 = 1\,060{,}4$ M€.
4. $k - g = \dfrac{54{,}47}{1\,060{,}4} = 5{,}1$ %, donc $g = 2{,}9$ %.
:::

Le flux normal dépend un peu de $g$. En le refaisant pour chaque essai, au tableur, on trouve encore $2{,}9$ %. On coupe l'intervalle en deux à chaque essai : $2$ % donne $25{,}15$ € ; $3$ %, $30{,}61$ ; $2{,}5$ %, $27{,}63$ ; $2{,}75$ %, $29{,}05$. C'est la **dichotomie** ; les tableurs la remplacent par un bouton, la **valeur cible** (*goal seek*).

:::propriete id=prop-aveux titre="Un seul prix, plusieurs aveux"
Un cours ne fixe qu'une hypothèse à la fois. Chez Astrévane, $30$ € s'obtiennent avec $2{,}9$ % de croissance sans fin, **ou** un CMPC de $7{,}25$ %, **ou** une marge de REX de $13{,}5$ %, **ou** une revente à $9{,}0$ fois l'EBITDA à la fin de l'année 3 au lieu de $7{,}7$.
:::

:::demonstration de=prop-aveux
Le cours donne une seule équation : « valeur calculée $= 30$ ». Avec plusieurs inconnues, elle a en général plusieurs solutions. On n'en obtient une que si l'on fixe toutes les autres hypothèses. Dans le cas le plus simple, $VE = \dfrac{F}{k - g}$ : le prix fixe l'écart $k - g = \dfrac{F}{VE}$, et ni $k$ ni $g$ séparément.
:::

:::attention
On écrit « à ce cours, il faut supposer par exemple… », et non « le marché prévoit… ». Le prix ne dit pas quelle hypothèse l'a fait.
:::

:::point id=P4 type=nombre reponse="4" tolerance="0.05" unite="%"
Exemple fictif. Une action cote $35$ € ; il y en a $8$ millions. Dette nette : $40$ M€. Flux pour l'entreprise l'an prochain : $14{,}4$ M€, puis une croissance constante, sans fin. CMPC : $8{,}5$ %. Quelle croissance ce cours suppose-t-il, en % ?
:::

## Lundi, huit heures {#S5}

Une hypothèse retrouvée n'est ni vraie ni fausse. Il reste à voir si elle tient debout.

:::definition id=def-vraisemblance titre="La vraisemblance d'une hypothèse"
Juger une hypothèse, c'est la comparer à un repère extérieur au modèle :

- une croissance sans fin, à celle de l'économie, qu'elle ne peut pas dépasser pour toujours ;
- cette même croissance, à la hausse des prix : ce qui reste est la croissance de l'activité ;
- une marge, au passé de la société et à celle de ses concurrents ;
- un CMPC, au risque de la société, et non au résultat voulu.
:::

Un pourcentage se juge mieux traduit en années : des ventes qui triplent en quarante ans grandissent de $2{,}8$ % par an ; qui doublent en vingt ans, de $3{,}5$ % ; qui doublent tous les dix ans, de $7{,}2$ %. À $2{,}9$ %, avec des prix qui montent de $2$ %, l'activité elle-même grandit de $\dfrac{1{,}029}{1{,}02} - 1$, soit $0{,}9$ % par an. L'hypothèse n'a rien d'absurde. Elle demande plus que la nôtre.

:::finance faits="inflation_france_2022_2025_pct,inflation_france_2025_pct"
Le repère compte autant que le calcul. En France, les prix à la consommation ont monté de $13{,}6$ % entre la moyenne de 2021 et celle de 2025, soit $3{,}2$ % par an en moyenne ; en 2025 seule, de $0{,}9$ %. Pour juger une croissance sans fin, on regarde plusieurs périodes, et l'on dit laquelle on retient.
:::

Trois erreurs reviennent souvent.

- **Un nombre sans fourchette.** $25{,}15$ € au centime, comme si le CMPC était connu au centième.
- **Une hypothèse réglée sur le résultat.** Un CMPC de $7{,}7$ % au lieu de $8$, une croissance de $2{,}3$ au lieu de $2$, une marge de $12{,}4$ au lieu de $12$ : trois retouches discrètes, toutes du même côté, et l'action vaut $30{,}03$ €.
- **L'hypothèse du cours prise pour une prévision.** Le prix suppose ; il n'annonce rien.

Une note honnête donne la valeur, la fourchette avec ses causes, et ce que suppose le cours : « $25{,}15$ €, de $21$ à $31$ selon le taux et la croissance. À $30$, il faut croire par exemple à $2{,}9$ % sans fin. »

:::point id=P5 type=nombre reponse="2.4" tolerance="0.05" unite="%"
Exemple fictif. Un cours suppose $3{,}8$ % de croissance par an, sans fin, hausse des prix comprise. Les prix montent de $1{,}4$ % par an. De combien l'activité elle-même grandit-elle, en % par an, au dixième ?
:::

## Comme en entretien {#S6}

Deux réflexes : dire dans quel sens une erreur coûte, et à qui ; puis nommer l'hypothèse qui décide.

:::exemple titre="« Votre CMPC est faux d'un point »"
Exemple fictif. Un flux de $10$ M€ l'an prochain, $2$ % de croissance sans fin, un CMPC de $7$ % : $200$ M€. Dans quel sens l'erreur est-elle la plus grave ?

--- solution ---

1. **Comment y penser.** À $6$ %, $250$ M€ ; à $8$ %, $166{,}7$ M€. L'erreur vers le bas déplace le plus la valeur. Mais un acheteur qui a payé $200$ perd de l'argent si le vrai taux était $8$ %.
2. **À voix haute.** « L'effet est plus fort quand le vrai taux est plus bas. Mais si j'achète, c'est l'autre erreur qui me coûte : j'ai payé deux cents ce qui en vaut cent soixante-sept. »
:::

:::exemple titre="« C'est solide, non ? »"
Exemple fictif. Une table va de $7{,}9$ à $8{,}1$ % de CMPC et de $1{,}9$ à $2{,}1$ % de croissance. Toutes ses cases tiennent entre $19{,}35$ et $20{,}69$ €.

--- solution ---

1. **Comment y penser.** Personne ne connaît un CMPC au dixième de point. Avec un demi-point de chaque côté, la même société va de $17{,}14$ à $24{,}00$ €.
2. **À voix haute.** « La fourchette est étroite parce que les pas le sont. Je la referais avec un demi-point. »
:::

:::resume
- La valeur d'une suite sans fin suit l'écart $k - g$ : quand il passe de $e$ à $e'$, elle est multipliée par $e / e'$.
- L'effet d'un point n'est pas le même dans les deux sens, et ne se prolonge pas en ligne droite.
- Une table croise deux hypothèses ; chaque case est un DCF entier. Elle montre ce qui pèse, pas des chances.
- Un scénario part d'une cause et change ensemble tout ce qu'elle touche.
- Moyenne et valeur la plus probable sont deux nombres différents.
- DCF inversé : cours, actions, entreprise, suite, date, puis $g = k - F_{n+1} / VT$.
- Un cours suppose ; il ne prévoit pas. On compare ce qu'il suppose à l'économie, aux prix, au passé.
:::

:::references
- [vernimmen] couvre : l'évaluation par les flux, l'analyse de sensibilité et les hypothèses implicites d'un cours, présentation française.
- [cfa-programme] couvre : les thèmes de l'analyse de sensibilité, des scénarios et des valeurs implicites en valorisation des actions, en anglais.
- [insee-prix-consommation-2025] couvre : la hausse des prix à la consommation en France en 2025.
- [insee-prix-consommation-2023] couvre : la hausse des prix à la consommation en France les années précédentes.
:::
