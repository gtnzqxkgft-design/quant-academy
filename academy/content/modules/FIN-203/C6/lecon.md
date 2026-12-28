## Compter en repas {#S1}

:::presentation
Un titre d'État rapporte $3{,}2$ % par an, écrit noir sur blanc. Un autre rapporte $1{,}1$ % de plus que l'inflation. Le premier est-il « sûr » ? Il l'est en euros. Ce chapitre apprend à compter dans une autre unité, celle de ce que l'on achète, puis à lire deux titres faits pour ne pas rester bloqué dans un taux : l'obligation indexée sur les prix, et l'obligation à taux variable.
:::

:::objectifs
- Passer d'un taux nominal à un taux réel avec la relation de Fisher.
- Calculer le point mort d'inflation et s'en servir pour comparer deux titres, sans y lire une prévision.
- Écrire l'échéancier d'une obligation indexée sur l'inflation.
- Expliquer pourquoi un titre à taux variable revient à $100$ un jour de fixation, et quand il n'y revient pas.
:::

Dans tout le chapitre, les taux sont annuels et composés, les versements tombent en fin de période, et l'on ignore impôts et frais sauf mention contraire. Associations, titres et prix sont des exemples fictifs, sauf les hausses de prix signalées comme réelles.

:::definition id=def-reel titre="Taux nominal, inflation, taux réel"
Le **taux nominal** $i$ mesure la hausse d'une somme en euros. L'**inflation** $\pi$ mesure la hausse moyenne des prix sur la même durée. Le **taux réel** $r_{\text{réel}}$ mesure la hausse de ce que la somme permet d'acheter :
$$1 + r_{\text{réel}} = \frac{1+i}{1+\pi}$$

C'est la **relation de Fisher**. De tête, $r_{\text{réel}} \approx i - \pi$ quand les taux sont petits.
:::

:::propriete id=prop-fisher titre="L'écart avec la soustraction"
La relation de Fisher s'écrit aussi
$$r_{\text{réel}} = \frac{i - \pi}{1 + \pi}$$

La soustraction seule est donc une bonne approximation quand $\pi$ est petit, et une mauvaise quand $\pi$ est grand.
:::

:::demonstration de=prop-fisher
Un article coûte $p$ au départ et $p(1+\pi)$ un an plus tard. Une somme $S$ devient $S(1+i)$. Le nombre d'articles passe de $\dfrac{S}{p}$ à $\dfrac{S(1+i)}{p(1+\pi)}$ : il est multiplié par $\dfrac{1+i}{1+\pi}$. On retire $1$ :
$$\frac{1+i}{1+\pi} - 1 = \frac{(1+i) - (1+\pi)}{1+\pi} = \frac{i-\pi}{1+\pi}$$
:::

:::exemple titre="Des euros, puis des repas"
Exemple fictif. $100$ € placés à $5$ % pendant un an. Le repas passe de $8$ € à $8{,}32$ €, soit $4$ % de plus. De combien le nombre de repas augmente-t-il ?

--- solution ---

1. Au départ : $100/8 = 12{,}5$ repas.
2. À la fin : $105/8{,}32 \approx 12{,}62$ repas.
3. Taux réel : $1{,}05/1{,}04 - 1 \approx 0{,}96$ %.
:::

:::finance faits="inflation_france_2022_pct,inflation_france_2025_pct"
En France, les prix à la consommation ont monté de 5,2 % en 2022 et de 0,9 % en 2025, en moyenne annuelle, selon l'Insee. Un placement fictif à $4$ % en 2022 aurait donc fait perdre environ $1{,}1$ % de pouvoir d'achat. Un placement fictif à $1$ % en 2025 en aurait fait gagner environ $0{,}1$ %. Le plus gros taux affiché n'est pas le plus gros gain.
:::

:::point id=P1 type=nombre reponse="4.39" unite="%" tolerance="0.02"
Exemple fictif. Un compte rapporte $7$ % sur un an. Pendant cette année, les prix montent de $2{,}5$ %. Quel est le taux réel, en % ? Arrondis au centième.
:::

## L'inflation qui met tout le monde d'accord {#S2}

Un titre à taux fixe promet un nombre d'euros. Un titre indexé promet un taux réel, et ajoute l'inflation quelle qu'elle soit. Lequel laisse le plus d'euros ? Tout dépend d'un seuil.

:::definition id=def-point-mort titre="Point mort d'inflation"
Pour deux titres du même emprunteur et de même durée, l'un au taux nominal $i$, l'autre au taux réel $r_{\text{réel}}$, le **point mort d'inflation** est l'inflation annuelle moyenne $\pi$ qui leur fait rapporter autant d'euros :
$$1 + \pi = \frac{1+i}{1+r_{\text{réel}}}$$

Au-dessus du point mort, le titre indexé laisse plus d'euros. En dessous, c'est le titre fixe.
:::

:::exemple titre="De quel côté tombe-t-on ?"
Exemple fictif. Titre fixe à $3{,}6$ % ; titre indexé à $1{,}4$ % en plus de l'inflation ; $1\,000$ € pendant cinq ans ; les prix montent de $3$ % par an.

--- solution ---

1. Point mort : $1{,}036/1{,}014 - 1 \approx 2{,}17$ %. L'inflation supposée est au-dessus.
2. Indexé : $1{,}014 \times 1{,}03 - 1 \approx 4{,}44$ % par an, donc $1\,243$ € au bout de cinq ans.
3. Fixe : $1\,000 \times 1{,}036^5 \approx 1\,193$ €. L'écart est de $49$ €.
:::

:::attention
Le point mort n'est pas la prévision du marché. Il contient l'inflation attendue, mais aussi une prime demandée par ceux qui prêtent à taux fixe et craignent une surprise. En sens inverse, un titre indexé plus difficile à revendre doit rapporter un peu plus, ce qui abaisse le point mort. On n'observe que le mélange.
:::

Une inflation attendue est déjà comptée dans les taux. Une inflation **surprise**, elle, déplace du pouvoir d'achat : le prêteur à taux fixe perd, l'emprunteur à taux fixe gagne, le détenteur d'un titre indexé n'est presque pas touché.

:::point id=P2 type=nombre reponse="3.15" unite="%" tolerance="0.02"
Exemple fictif. Deux titres d'un même État, de même durée. L'un rapporte $4{,}8$ % par an, l'autre $1{,}6$ % par an en plus de l'inflation. Quel est le point mort d'inflation, en % ? Arrondis au centième.
:::

## Une dette qui suit les prix {#S3}

:::definition id=def-indexee titre="Obligation indexée sur l'inflation"
Le **coefficient d'indexation** $k_t$ est le rapport entre l'indice des prix à la date $t$ et l'indice du jour de l'émission. Une **obligation indexée**, de nominal $N$ et de taux de coupon réel $c$, verse à la date $t$ :
$$\text{coupon}_t = N \times k_t \times c$$

À l'échéance $T$, elle rend aussi le capital indexé $N \times k_T$. Le taux $c$ ne change pas ; c'est la base qui suit les prix.
:::

:::exemple titre="Trois ans d'échéancier"
Exemple fictif. $N = 1\,000$ €, $c = 1$ %, coefficients $1{,}020$ ; $1{,}045$ ; $1{,}060$.

--- solution ---

1. Année 1 : capital de $1\,020$ €, coupon de $10{,}20$ €.
2. Année 2 : capital de $1\,045$ €, coupon de $10{,}45$ €.
3. Année 3 : capital de $1\,060$ €, coupon de $10{,}60$ €. Versement final : $1\,070{,}60$ €.

Le coefficient compare toujours au jour de l'émission : on ne multiplie pas $1{,}020$ par $1{,}045$.
:::

:::definition id=def-oati titre="OATi et OAT€i"
En France, l'État émet des **OATi**, indexées sur les prix à la consommation en France hors tabac, et des **OAT€i**, indexées sur ceux de la zone euro hors tabac. Leur capital est remboursé **au moins au pair** : si les prix ont baissé depuis l'émission, l'État rend quand même le nominal. Les coupons n'ont pas ce plancher.
:::

:::attention
Trois limites. L'indice n'est pas ton panier : si tes dépenses montent plus vite que lui, tu perds du pouvoir d'achat. L'indice utilisé a deux à trois mois de retard. Enfin, le **prix** du titre baisse si le marché exige un taux réel plus élevé, même quand l'inflation est forte.
:::

:::exemple titre="Dix ans plus tard, en repas"
Exemple fictif. Une somme paie $100$ repas. On la place dix ans, à $2{,}6$ % par an ou à $0{,}7$ % par an en plus de l'inflation. Le repas et l'indice montent de $4$ % par an.

--- solution ---

1. Titre fixe : $100 \times (1{,}026/1{,}04)^{10} \approx 87$ repas. Avec des prix immobiles, on en aurait eu $129$.
2. Titre indexé : $100 \times 1{,}007^{10} \approx 107$ repas, quelle que soit l'inflation, tant que le repas suit l'indice.
3. Le premier est sûr en euros, le second en pouvoir d'achat.
:::

:::point id=P3 type=nombre reponse="4698" unite="€" tolerance="0.5"
Exemple fictif. Une obligation indexée a un nominal de $4\,000$ € et un coupon de $1{,}25$ %. Le jour de l'échéance, son coefficient d'indexation est de $1{,}16$. Combien l'acheteur reçoit-il en tout ce jour-là, en € ?
:::

## Un coupon qui change d'avis {#S4}

:::definition id=def-variable titre="Obligation à taux variable"
Une **obligation à taux variable** verse à chaque période un coupon égal à une **référence** plus une **marge** fixe. La référence est un taux de marché à court terme, comme l'**Euribor**, le taux de prêts courts, d'un an au plus, entre banques de la zone euro. Elle est **lue au début** de la période et **payée à la fin** : seul le prochain coupon est connu.
:::

Certains titres récents utilisent un taux au jour le jour, composé, que l'on ne connaît qu'en fin de période. Ici, on garde la lecture au début.

:::propriete id=prop-cent titre="Le retour à cent"
Un titre à taux variable sans marge, dont l'emprunteur ne présente aucun risque, vaut $100$ % de son nominal à chaque jour de fixation, quels que soient les taux futurs.
:::

:::demonstration de=prop-cent
Au début de la dernière période, le coupon est fixé au taux du marché $r$ pour cette période. Le titre versera $100(1+r)$, qui vaut aujourd'hui $\dfrac{100(1+r)}{1+r} = 100$.

Une période plus tôt, le coupon est fixé à $100r'$. À la fin de la période, on tiendra ce coupon et un titre qui vaudra $100$. La valeur est donc $\dfrac{100r' + 100}{1+r'} = 100$. Le raisonnement recule ainsi jusqu'à la première période.
:::

Entre deux fixations, seul le coupon en cours peut être en retard sur le marché. Si le coupon annuel vient d'être fixé à $3$ % et que les taux passent à $4$ %, le titre vaut $103/1{,}04 \approx 99{,}04$, même s'il lui reste cinq ans. Une obligation fixe à cinq ans de coupon $3$ % tomberait à $95{,}55$.

:::definition id=def-marge titre="Marge exigée"
La **marge** paie le risque de n'être pas remboursé : c'est une prime de crédit. Elle est écrite dans le contrat pour toute la durée. La **marge exigée** est celle que le marché demanderait aujourd'hui au même emprunteur. Si $A$ est la valeur actuelle de $1$ € par an jusqu'à l'échéance, un jour de fixation, pour un coupon annuel :
$$P = 100 - (\text{marge exigée} - \text{marge du contrat}) \times A$$

Les marges sont en % du nominal, donc en euros pour $100$ € de nominal.
:::

:::exemple titre="Relu chaque année, et pourtant en baisse"
Exemple fictif. Il reste quatre ans. Marge du contrat : $0{,}5$ %. Marge exigée : $1{,}7$ %. Référence : $2{,}3$ %, supposée constante.

--- solution ---

1. Il manque $1{,}20$ € par an.
2. On actualise au taux exigé, $2{,}3 + 1{,}7 = 4$ % : $A = \dfrac{1}{1{,}04} + \dfrac{1}{1{,}04^2} + \dfrac{1}{1{,}04^3} + \dfrac{1}{1{,}04^4} \approx 3{,}63$.
3. $P \approx 100 - 1{,}20 \times 3{,}63 \approx 95{,}64$ €.
:::

:::attention
Un titre à taux variable n'est pas protégé de l'inflation par contrat. Il suit un taux. Si les prix s'envolent et que la référence reste basse, son coupon reste bas.
:::

:::point id=P4 type=nombre reponse="99.22" unite="€" tolerance="0.02"
Exemple fictif, sans risque de défaut ni marge. Un titre à taux variable de $100$ € vient de fixer son prochain coupon, versé dans six mois : $2{,}20$ €. Juste après, le marché demande $3$ % **pour six mois**. Combien vaut le titre, en € ? Arrondis au centième.
:::

:::point id=P5 type=nombre reponse="97.78" unite="€" tolerance="0.02"
Exemple fictif. Un titre à taux variable verse un coupon par an, avec une marge de $0{,}6$ %. Il lui reste trois ans. Un jour de fixation, le marché exige $1{,}4$ % de marge. La référence est de $2{,}6$ %, supposée constante. Combien vaut le titre pour $100$ € de nominal, en € ? Arrondis au centième.
:::

## Comme en entretien {#S5}

Quatre réflexes. Dans quelle unité compte-t-on : en euros, ou en pouvoir d'achat ? Les deux hausses couvrent-elles la même durée ? Quand le titre relit-il son taux ? Qu'est-ce qui, dans le contrat, ne sera pas relu ?

:::finance faits="inflation_france_2022_2025_pct"
Entre la moyenne de 2021 et la moyenne de 2025, les prix à la consommation en France ont monté de 13,6 % en tout. Un placement fictif à $2$ % par an pendant ces quatre années affiche $1{,}02^4 - 1 \approx 8{,}2$ % de plus. En pouvoir d'achat, il a perdu environ $4{,}7$ %, sans une seule baisse sur le relevé.
:::

:::exemple titre="« L'inflation est forte, et mon titre indexé baisse. »"
Exemple fictif. Titre indexé sans coupon, à dix ans. En une journée, le taux réel exigé passe de $0{,}5$ à $1{,}5$ %.

--- solution ---

1. **Comment y penser.** En pouvoir d'achat, c'est une seule somme dans dix ans, actualisée au taux réel : $(1{,}005/1{,}015)^{10} - 1 \approx -9{,}4$ %.
2. **À voix haute.** « Ce titre ne craint pas l'inflation, il craint le taux réel. S'il est gardé jusqu'au bout, le taux réel du jour de l'achat reste acquis. »
:::

:::resume
- $1 + r_{\text{réel}} = (1+i)/(1+\pi)$. De tête : $i - \pi$.
- Point mort d'inflation : $1 + \pi = (1+i)/(1+r_{\text{réel}})$. C'est un seuil, pas une prévision.
- Obligation indexée : capital $= N \times$ coefficient ; coupon $=$ taux réel $\times$ capital indexé. Remboursement au moins au pair pour les OATi et les OAT€i.
- Taux variable : référence lue au début, payée à la fin, plus une marge fixe. Sans marge ni risque : $100$ à chaque fixation.
- La marge n'est pas relue. Si le marché en exige plus, le prix baisse, d'autant plus que l'échéance est loin.
:::

:::references
- [bkm-investments] couvre : taux nominal et taux réel, obligations indexées et obligations à taux variable, en anglais.
- [mit-15-401] couvre : l'actualisation en termes nominaux et réels, le prix des obligations, en anglais.
- [hull-options] couvre : la valeur d'un titre à taux variable un jour de fixation, en anglais.
- [cfa-programme] couvre : la place des titres à revenu fixe dans un programme professionnel, vue d'ensemble.
:::
