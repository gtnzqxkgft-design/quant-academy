## Un point six par an {#S1}

:::presentation
Une monitrice de plongée a reçu $30\,000$ € et n'y touchera pas pendant vingt ans. Deux fonds investissent dans les mêmes marchés : Vedette choisit ses titres et prend $1{,}8$ % de frais par an ; Reflet copie un indice et prend $0{,}2$ %. Ce chapitre monte son dossier, pièce par pièce : ce que coûtent les frais, ce que les prix savent déjà, ce que prouve un beau palmarès, et une politique d'investissement qui tient en une page. Les sociétés, les fonds et leurs nombres sont fictifs, sauf mention contraire.
:::

:::objectifs
- Chiffrer l'effet des frais sur un placement de long terme, et le rendement qu'un fonds cher doit atteindre pour les rattraper.
- Énoncer les trois formes de l'efficience et dire ce que chacune interdit d'espérer.
- Démontrer ce que gagnent, en moyenne, les gérants actifs pris ensemble.
- Séparer le talent, la chance et les fonds disparus dans un palmarès.
- Rédiger une politique d'investissement simple et rééquilibrer un portefeuille.
:::

La **gestion passive** (*passive management*) copie un indice : elle détient les titres qui le composent, avec leurs poids, sans donner d'avis. Le produit s'appelle un **fonds indiciel** (*index fund*) ; coté en bourse, c'est le plus souvent un ETF. La **gestion active** (*active management*) choisit : elle achète ce qu'elle croit sous-évalué, évite le reste, et se fait payer pour ce travail.

:::definition id=def-frais titre="Frais annuels et encours"
L'**encours** (*assets under management*) est la valeur de tout l'argent confié à un fonds. Les **frais annuels** sont un pourcentage $f$ de cet encours, prélevé que le fonds gagne ou perde. Dans ce chapitre, ils sont pris une fois par an, en fin d'année. Le rendement **brut** $r$ est calculé avant ces frais ; le rendement **net** est ce que le client gagne vraiment.
:::

En pratique, les frais sortent du fonds petit à petit, et la valeur affichée d'une part en tient déjà compte. Le client ne reçoit donc aucune facture. Certains fonds ajoutent des droits d'entrée, ou une commission sur les gains : leur documentation le dit, et il faut les compter à part.

:::propriete id=prop-net titre="Le facteur net"
Un placement $C_0$ gagne $r$ par an avant frais, avec des frais annuels $f$ prélevés en fin d'année. Il vaut après $n$ années :
$$C_n = C_0\,\big[(1 + r)(1 - f)\big]^n.$$
:::

:::demonstration de=prop-net
**Idée.** Une année multiplie l'argent par un nombre qui ne dépend pas de la somme placée.

1. L'année fait grandir $C$ : il devient $C(1 + r)$.
2. Les frais portent sur cette somme, gain compris : ils valent $C(1 + r)f$.
3. Il reste $C(1 + r) - C(1 + r)f = C(1 + r)(1 - f)$.
4. Chaque année répète la même multiplication : après $n$ années, le facteur est élevé à la puissance $n$.
:::

:::exemple titre="Dix ans de Vedette"
Exemple fictif. $30\,000$ €, $6$ % par an avant frais, $1{,}8$ % de frais. Combien reste-t-il au bout de dix ans ?

--- solution ---
1. Facteur d'une année : $1{,}06 \times 0{,}982 = 1{,}04092$.
2. Dix années : $1{,}04092^{10} \approx 1{,}49339$.
3. Capital : $30\,000 \times 1{,}49339 \approx 44\,802$ €.
4. Sans frais, on aurait $30\,000 \times 1{,}06^{10} \approx 53\,725$ €. Les frais ont pris $8\,924$ €, soit $38$ % du gain.
:::

Le rapport entre deux fonds de mêmes placements ne dépend pas du marché. Si l'un prend $f_1$ et l'autre $f_2$, les facteurs $(1 + r)$ se simplifient, même quand le rendement change chaque année : il reste $\left(\dfrac{1 - f_2}{1 - f_1}\right)^n$. Avec $1{,}8$ % contre $0{,}2$ % pendant vingt ans, ce rapport vaut $0{,}724$ : le fonds cher finit $27{,}6$ % plus bas, quel que soit le marché.

:::attention
On n'additionne pas des frais annuels. Vingt fois $1{,}6$ % font $32$ %, mais l'écart relatif est de $27{,}6$ %. Et le compter sur la mise ($9\,600$ €) trompe dans l'autre sens : l'écart réel dépasse $25\,000$ €, parce que les frais portent aussi sur les gains accumulés.
:::

Pour faire **jeu égal** avec un fonds peu cher, un fonds cher doit donc avoir le même facteur net : $(1 + r')(1 - f_2) = (1 + r)(1 - f_1)$. Ici, $1 + r' = \dfrac{1{,}06 \times 0{,}998}{0{,}982} \approx 1{,}0773$. Il lui faut $7{,}73$ % quand le marché fait $6$ %.

:::python
```python
vedette = 30000
reflet = 30000
annees = 0
while reflet - vedette <= 30000:
    vedette = vedette * 1.06 * 0.982
    reflet = reflet * 1.06 * 0.998
    annees = annees + 1
print(annees)
print(round(reflet - vedette))
```
```sortie
22
30954
```
:::

:::point id=P1 type=nombre reponse="4.55" tolerance="0.005" unite="%"
Exemple fictif. Un fonds gagne $5{,}5$ % avant frais, puis prélève $0{,}9$ % de l'encours en fin d'année. Quel est son rendement net sur l'année, en %, arrondi au centième ?
:::

## Ce que le prix sait déjà {#S2}

:::definition id=def-efficience titre="Un marché efficient"
Un marché est **efficient** (*efficient market*) pour une information quand les prix la contiennent déjà. La connaître ne permet alors pas de gagner, frais payés, plus que ce que le risque pris mérite. Seule une **surprise**, la partie que personne n'attendait, fait bouger le prix.
:::

Efficient ne veut dire ni « juste », ni « stable », ni « sans erreur ». Un prix peut se tromper ; l'efficience dit seulement que ses erreurs ne se repèrent pas à l'avance avec l'information considérée.

:::exemple titre="Une bonne nouvelle qui fait baisser"
Exemple fictif. Une action vaut $40$ €. Le marché attend un contrat qui ajouterait $5$ € par action. Le contrat est signé, mais il n'en ajoute que $3$. Que vaut l'action ?

--- solution ---
1. Le prix de $40$ € contient déjà les $5$ € attendus : sans eux, l'action vaudrait $35$ €.
2. Le contrat réel la porte à $35 + 3 = 38$ €.
3. Plus court : le prix bouge de la surprise, $3 - 5 = -2$ €. La nouvelle est bonne, mais moins bonne que prévu.
:::

Quand l'événement est incertain, le prix contient sa valeur **moyenne**. Un contrat de $8$ € auquel le marché donne $75$ % de chances pèse $6$ € dans le prix. Signé, l'action gagne $2$ € ; refusé, elle en perd $6$. En moyenne, $0{,}75 \times 2 - 0{,}25 \times 6 = 0$ : attendre la réponse ne rapporte rien. (On ignore ici les intérêts et la rémunération du risque.)

:::definition id=def-formes titre="Les trois formes de l'efficience"
- **Forme faible** (*weak form*) : les prix contiennent les cours passés. Aucune règle tirée d'un graphique ne rapporte plus que son risque ne mérite, frais payés.
- **Forme semi-forte** (*semi-strong form*) : les prix contiennent toute l'information publique, comptes et annonces compris.
- **Forme forte** (*strong form*) : les prix contiennent même l'information privée.

Chaque forme contient la précédente, puisque les cours passés sont publics. Si la forme faible est fausse, les deux autres le sont aussi.
:::

La forme forte est la moins crédible : le dirigeant qui prépare une fusion en sait plus que le prix. Utiliser une telle information pour acheter ou vendre est interdit sur les grands marchés.

:::finance faits="sp500_2007_2013_hausse_pct,sp500_hausse_sachant_hausse_pct,sp500_hausse_sachant_sans_hausse_pct,sp500_grand_sachant_grand_pct,sp500_grand_sachant_calme_pct"
De 2007 à 2013, le S&P 500 a monté lors de 54,74 % des séances. Après une hausse, la fréquence était de 52,65 % ; après une séance sans hausse, de 57,21 %. L'écart est petit, mesuré après coup, sur une seule période : une règle qui voudrait l'exploiter paierait des frais à chaque aller-retour. L'**ampleur**, elle, se prévoit en partie : une séance à plus de 2 % était suivie d'une autre dans 24,64 % des cas, contre 10,26 % après une séance plus calme. Cela ne contredit pas l'efficience : savoir que demain sera agité ne dit pas si le prix montera.
:::

:::attention
Aucun test ne juge l'efficience toute seule. Pour dire qu'un gain est « trop élevé », il faut un modèle qui dise combien le risque méritait, par exemple le MEDAF. Avec un taux sans risque de $2$ %, un marché à $8$ % et un bêta de $1{,}5$, le rendement requis est de $2 + 1{,}5 \times 6 = 11$ % : un gérant à $12$ % ne dépasse son risque que d'un point, pas de quatre. Et si le modèle mesure mal le risque, même ce point est incertain.
:::

:::point id=P2 type=nombre reponse="72" unite="€"
Exemple fictif. Une action vaut $78$ €. Ce prix compte déjà $60$ % de chances d'obtenir un brevet qui vaut $10$ € par action. Le brevet est refusé. Quel est le nouveau prix, en € ? (Intérêts et prime de risque ignorés.)
:::

## Qui paie les gagnants ? {#S3}

:::propriete id=prop-arithmetique titre="L'arithmétique de la gestion active"
On suppose que chaque investisseur est soit **passif**, avec une copie exacte du marché, soit **actif**. Alors, **avant frais**, le rendement moyen des actifs, pondéré par l'argent qu'ils détiennent, est égal à celui du marché. Après frais, il est inférieur, de leurs frais moyens.
:::

:::demonstration de=prop-arithmetique
**Idée.** Le marché entier est partagé entre deux groupes. Si l'un fait exactement le marché, l'autre aussi.

1. Soit $a$ la part détenue par les actifs, $0 < a \leq 1$, et $R_a$ leur rendement moyen avant frais. Les passifs détiennent $1 - a$ et font $R_m$.
2. Le gain total est celui du marché : $a R_a + (1 - a) R_m = R_m$.
3. Donc $a R_a = a R_m$, et $R_a = R_m$ puisque $a \neq 0$.
4. Les frais se retirent ensuite de cette moyenne.
:::

Aucune hypothèse sur l'intelligence des gérants n'a servi. Mais le résultat parle d'une moyenne : certains battent le marché, et d'autres, dans le même groupe, le paient. Il suppose aussi que le groupe « actif » contient tout le monde : gérants, banques et particuliers. Un indice qui ne couvre qu'une partie du marché, ou des échanges entre l'indice et le reste, desserrent l'égalité.

:::exemple titre="Vingt-cinq gagnants, trente-cinq payeurs"
Exemple fictif. Les actifs détiennent $60$ € d'un marché de $100$ € qui fait $7$ %. Parmi eux, $25$ € font $9$ %. Que font les $35$ autres ?

--- solution ---
1. Les actifs gagnent ensemble $60 \times 0{,}07 = 4{,}20$ €.
2. Les gagnants en prennent $25 \times 0{,}09 = 2{,}25$ €.
3. Il reste $1{,}95$ € pour $35$ € : $\dfrac{1{,}95}{35} \approx 5{,}57$ %.
:::

Alors, comment reconnaître un bon gérant ? Pas à son seul palmarès. Un gérant sans talent, qui bat le marché une année sur deux, y arrive au moins huit années sur dix avec une probabilité de $\dfrac{45 + 10 + 1}{1\,024} \approx 5{,}5$ %. C'est peu pour une personne, et beaucoup dans une foule.

:::exemple titre="Mille gérants, un tri"
Exemple fictif. Sur $1\,000$ gérants, $50$ sont doués : ils battent le marché chaque année avec une probabilité de $0{,}7$. Les autres, $0{,}5$. On ne garde que ceux qui ont réussi au moins huit années sur dix. Quelle part d'entre eux est douée ?

--- solution ---
1. Un doué passe le tri avec une probabilité de $38{,}3$ % : $50 \times 0{,}383 \approx 19$ gérants.
2. Un gérant sans talent, $5{,}5$ % : $950 \times 0{,}055 \approx 52$ gérants.
3. Part des doués : $\dfrac{19}{19 + 52} \approx 27$ %. C'est la formule de Bayes, comptée en têtes.
:::

:::definition id=def-survivant titre="Le biais du survivant"
Le **biais du survivant** (*survivorship bias*) est l'erreur de juger un groupe sur ceux qui restent. Les fonds qui déçoivent sont souvent fermés, ou absorbés par un autre ; leur passé quitte alors les tableaux, et la moyenne des survivants dépasse celle de tous les fonds lancés.
:::

:::attention
Un fonds se compare à une référence qui compte la même chose. En 2025, le S&P 500 a gagné $16{,}39$ % **sans** ses dividendes ; un ETF du même indice, SPY, a gagné $17{,}72$ % dividendes réinvestis. Un fonds américain à $17$ %, dividendes compris, paraît battre le premier nombre. Il est derrière le second.
:::

:::point id=P3 type=nombre reponse="4" unite="%"
Exemple fictif. Les gérants actifs détiennent $50$ € d'un marché de $100$ € ; le reste appartient à des fonds indiciels. Avant frais, le marché fait $6$ %. Parmi les gérants, $20$ € font $9$ %. Quel est le rendement moyen avant frais des $30$ € restants, en % ?
:::

## Une politique écrite {#S4}

:::definition id=def-profil titre="Le profil de l'investisseur"
Quatre réponses, écrites avant de choisir un fonds :
- l'**horizon** : dans combien d'années l'argent servira ;
- les **besoins avant terme** : ce qu'il faudra retirer d'ici là, et quand ;
- la **capacité à perdre** : la perte, en euros, qui ne change rien à la vie de tous les jours ;
- la **tolérance** : la perte que l'on supporte sans tout vendre.

La plus petite des deux dernières fixe la limite.
:::

Une limite en euros se traduit en poids. Il faut un scénario : par exemple, les actions perdent la moitié de leur valeur et le reste ne bouge pas. Si la perte à ne pas dépasser est $L$ sur un placement $C$, la part d'actions $w$ vérifie $w \times C \times 0{,}5 \leq L$. Avec $30\,000$ € et $6\,000$ € : $w \leq 40$ %. Le scénario est un choix : une baisse peut être plus forte, et des obligations peuvent baisser en même temps.

:::definition id=def-reequilibrage titre="Politique d'investissement et rééquilibrage"
Une **politique d'investissement** (*investment policy statement*) est une page écrite d'avance : le profil, les **poids cibles**, les frais acceptés, la règle de rééquilibrage, et ce qui ne fera pas changer d'avis.

**Rééquilibrer** (*rebalancing*), c'est ramener chaque part à son poids cible, à une date fixe ou dès qu'une part s'en écarte de plus d'un nombre de points donné. Les ordres se calculent sur la valeur **du jour** du portefeuille.
:::

:::exemple titre="Après la baisse, acheter"
Exemple fictif. $18\,000$ € d'actions et $12\,000$ € d'obligations, cible $60$ / $40$. Les actions perdent $30$ %, les obligations gagnent $5$ %. Quel ordre la règle donne-t-elle ?

--- solution ---
1. Valeurs : $12\,600$ € chacune, total $25\,200$ €. Les actions ne pèsent plus que $50$ %.
2. Cible : $0{,}6 \times 25\,200 = 15\,120$ €.
3. Il faut acheter $15\,120 - 12\,600 = 2\,520$ € d'actions, en vendant autant d'obligations.
:::

La règle fait acheter ce qui vient de baisser, au moment où l'on en a le moins envie : c'est pour cela qu'on l'écrit avant.

:::attention
Rééquilibrer ne promet pas un gain. Deux années de suite, les actions gagnent $20$ % et les obligations rien : partis de $60$ / $40$, on finit à $125{,}44$ pour $100$ en rééquilibrant, à $126{,}40$ en laissant faire. Si les actions gagnent $25$ % puis reperdent $20$ %, c'est l'inverse : $101{,}20$ contre $100$. La règle tient le risque choisi. Elle coûte aussi des frais d'achat et de vente, ignorés ici.
:::

:::point id=P4 type=nombre reponse="4500" unite="€"
Exemple fictif. La cible est de $50$ % d'actions. Un an plus tard, le portefeuille contient $33\,000$ € d'actions et $24\,000$ € d'obligations. Combien d'euros d'actions faut-il vendre pour revenir à la cible ?
:::

## Comme en entretien {#S5}

Ces questions se posent sans calculatrice, ou presque. Un recruteur écoute surtout l'ordre des idées : ce que le prix contient déjà, qui paie qui, combien de candidats on a regardés.

:::exemple titre="Cinq ans de travail"
« Un point six de frais, dites-le autrement. » Reflet et Vedette, $30\,000$ €, $6$ % avant frais.

--- solution ---
1. En vingt ans, Vedette atteint $66\,907$ €.
2. Reflet vaut $65\,952$ € après quatorze ans et $69\,770$ € après quinze ans : il dépasse Vedette pendant sa quinzième année.
3. « Les frais coûtent ici plus de cinq années de placement sur vingt. À placements égaux, bien sûr : tout dépend de ce que le gérant ajoute. »
:::

Et si tout le monde devenait passif ? Un fonds indiciel achète chaque titre à son prix, sans le juger. Si plus personne n'analysait les sociétés, les prix n'apprendraient plus rien, et celui qui analyserait encore gagnerait facilement : la gestion active redeviendrait payante. L'inverse est vrai aussi. Ce raisonnement montre qu'il faut des deux ; il ne donne pas la bonne proportion.

:::resume
- Un an multiplie l'argent par $(1 + r)(1 - f)$. À placements égaux, l'écart relatif entre deux fonds ne dépend que des frais et de la durée.
- Le prix bouge pour une surprise. Formes faible, semi-forte et forte : cours passés, information publique, toute l'information. Chacune contient la précédente.
- Avant frais, les gérants actifs font en moyenne le marché ; après frais, moins. C'est une moyenne, pas un verdict sur un gérant.
- Un palmarès se lit avec deux questions : combien en a-t-on regardé, combien ont disparu ?
- Une politique écrite fixe l'horizon, la perte supportable, les poids cibles et la règle de rééquilibrage, avant la tempête.
:::

:::references
- [bkm-investments] couvre : l'efficience des marchés et ses trois formes, la gestion active et passive, le profil de l'investisseur ; en anglais.
- [mit-15-401] couvre : l'efficience des marchés, dans un cours de finance en libre accès ; en anglais.
- [openstax-finance] couvre : une première présentation de l'efficience des marchés ; manuel gratuit, en anglais.
:::
