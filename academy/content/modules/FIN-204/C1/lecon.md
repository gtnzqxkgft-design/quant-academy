## Un record suspect {#S1}

:::presentation
« PIB record, $+6$ %. » Le titre est exact, et il peut raconter une économie qui ralentit. Ce chapitre t'apprend à démonter une telle annonce en quelques minutes : ce qui vient des prix, ce qui vient de la production, à quelle vitesse, et contre quel attendu. C'est la lecture que l'on attend d'un analyste avant l'ouverture de la bourse.
:::

:::objectifs
- Séparer la hausse des prix et la croissance réelle dans une annonce de PIB.
- Calculer une valeur ajoutée, puis un PIB par la demande, sans rien compter deux fois.
- Calculer un déflateur et une croissance réelle à partir de quantités et de prix.
- Passer d'un trimestre à un rythme annualisé, et comparer un pays à son potentiel.
- Dire ce qui surprend le marché, en nommant le canal.
:::

L'Orvanie est un pays fictif : une côte, des hôtels, une aciérie, de la laine. Tous ses chiffres sont inventés.

:::definition id=def-nominal-reel titre="PIB nominal, PIB réel"
Le **PIB** (produit intérieur brut) est la valeur de ce qui est produit en un an sur le territoire d'un pays, quel que soit le propriétaire des usines. **Nominal**, ou « en valeur » : compté aux prix du moment. **Réel**, ou « en volume » : compté à prix fixes. Il ne bouge que si les quantités bougent.
:::

Quand un communiqué dit « la croissance » sans préciser, il parle en général du PIB réel. Vérifie quand même : c'est là que se glissent les faux records.

:::propriete id=prop-composition titre="Nominal, réel, prix"
On note $\gamma$ la croissance du PIB nominal, $g$ la croissance réelle et $\pi$ la hausse des prix, en décimal. Alors $1 + \gamma = (1 + g)(1 + \pi)$.
:::

:::demonstration de=prop-composition
**Idée.** Un montant est une quantité multipliée par un prix.

1. Première année : une quantité $Q$ au prix $P$, donc un montant $Q \times P$.
2. Deuxième année : la quantité vaut $Q(1 + g)$ et le prix $P(1 + \pi)$.
3. Le nouveau montant vaut $QP(1 + g)(1 + \pi)$. Rapporté à l'ancien, il donne $(1 + g)(1 + \pi)$.
4. Ce rapport est aussi $1 + \gamma$, par définition. D'où l'égalité.

Avec plusieurs produits, l'égalité tient encore : le déflateur, plus bas, est construit pour cela.
:::

:::attention
Soustraire, $g \approx \gamma - \pi$, est un raccourci pour les petits taux. En développant, $\gamma - \pi = g + g\pi$ : l'erreur vaut $g\pi$. Elle est presque invisible à $2$ %, énorme à $40$ %.
:::

Le logarithme rend la soustraction exacte : $\ln(1 + g) = \ln(1 + \gamma) - \ln(1 + \pi)$.

:::point id=P1 type=nombre reponse="-1.4" tolerance="0.05" unite="%"
Exemple fictif. Le PIB nominal d'un pays monte de $3{,}1$ % et ses prix de $4{,}6$ %. Quelle est sa croissance réelle, en %, au dixième et avec son signe ?
:::

## Qui a produit quoi {#S2}

:::definition id=def-valeur-ajoutee titre="Valeur ajoutée"
Pour une entreprise : ce qu'elle a produit, moins ce qu'elle a acheté à d'**autres entreprises** pour le produire. Les salaires n'en sont pas retirés : ils sont payés avec elle.
:::

Le PIB est la somme des valeurs ajoutées. Les comptables nationaux y ajoutent les impôts sur les produits, comme la TVA, et retirent les subventions sur les produits. On les néglige ici.

:::exemple titre="De la laine au pull"
Exemple fictif, en M€ : laine $12$, fil $30$, pulls $75$. Pourquoi ne pas additionner les trois ventes ?

--- solution ---

1. $12 + 30 + 75 = 117$ compte la laine trois fois et le fil deux fois.
2. Apports : $12$, puis $30 - 12 = 18$, puis $75 - 30 = 45$.
3. $12 + 18 + 45 = 75$ M€, le prix des pulls achetés par les ménages.
:::

Un produit fabriqué et non vendu compte l'année de sa fabrication. Il est rangé dans les **stocks**, qui font partie de l'investissement.

:::definition id=def-demande titre="Le PIB par la demande"
PIB $= C + I + G + X - M$ : consommation des ménages ($C$), investissement et stocks en plus ($I$), dépenses publiques ($G$), exportations ($X$), moins importations ($M$). Un logement neuf est un investissement.
:::

Une retraite ou une allocation n'entre pas dans $G$ : c'est un **transfert**, rien n'est produit en échange. Elle comptera quand elle sera dépensée. Une route construite par l'État est rangée dans $G$ aux États-Unis, dans l'investissement en Europe : le total ne change pas.

:::attention
On retire les importations parce qu'elles sont **déjà** dans $C$, $I$, $G$ ou $X$. Importer davantage, à production égale, ne change donc pas le PIB.
:::

:::exemple titre="L'Orvanie en deux années"
Exemple fictif, en Md€. L'an dernier : $C = 450$, $I = 160$, $G = 180$, $X = 240$, $M = 230$. Cette année : $480$, $164$, $193$, $255$ et $244$. Quelle est la croissance du PIB nominal ?

--- solution ---

1. L'an dernier : $450 + 160 + 180 + 240 - 230 = 800$ Md€.
2. Cette année : $480 + 164 + 193 + 255 - 244 = 848$ Md€.
3. $848 / 800 = 1{,}06$ : ce sont les $6$ % du titre.
:::

:::point id=P2 type=nombre reponse="30" unite="M€"
Exemple fictif, en M€. Une fonderie vend pour $58$ d'acier et en garde pour $7$ dans sa cour en fin d'année. Elle a acheté $26$ de minerai et $9$ d'électricité, et versé $12$ de salaires. Quelle est sa valeur ajoutée, en M€ ?
:::

## Enlever la hausse des prix {#S3}

:::definition id=def-deflateur titre="Le déflateur du PIB"
Déflateur $= \dfrac{\text{PIB nominal}}{\text{PIB réel}} \times 100$. Il vaut $100$ l'année de base. C'est l'indice de prix de tout ce que le pays **produit**, chaque produit pesant ce qu'il rapporte.
:::

:::exemple titre="La côte nord"
Exemple fictif. L'an dernier : $40$ millions de nuits à $50$ € et $10$ millions de tonnes d'acier à $600$ €. Cette année : $44$ millions à $60$ € et $9{,}5$ millions à $640$ €. Nominal, réel, déflateur ?

--- solution ---

1. L'an dernier : $2\,000 + 6\,000 = 8\,000$ M€.
2. Nominal cette année : $2\,640 + 6\,080 = 8\,720$ M€, soit $+9$ %.
3. Réel, aux prix de l'an dernier : $2\,200 + 5\,700 = 7\,900$ M€, soit $-1{,}25$ %.
4. Déflateur : $8\,720 / 7\,900 \times 100 \approx 110{,}4$. Les prix ont pris $10{,}4$ %.
:::

La moyenne simple des deux hausses, $13{,}3$ %, se trompait : l'acier fait les trois quarts des recettes et a peu augmenté. Avec les poids de l'an dernier, on trouve $10$ % ; avec les quantités de cette année, celles du déflateur, $10{,}4$ %. L'ordre de grandeur est le même.

:::attention
Le déflateur suit ce que le pays fabrique, locomotives comprises. L'indice des courses d'un ménage suit ce qu'il achète, café importé compris. Les deux peuvent diverger ; le chapitre suivant s'occupe du second.
:::

Le choix de l'année de base change le résultat, car il fixe les poids : peu d'une année à l'autre, beaucoup quand un prix s'effondre ou s'envole sur plusieurs années. C'est pourquoi beaucoup d'instituts de statistique renouvellent les poids chaque année et enchaînent les croissances obtenues.

:::point id=P3 type=nombre reponse="700" unite="Md€"
Exemple fictif. Le PIB nominal d'un pays vaut $756$ Md€ et son déflateur $108$. Quel est son PIB réel, aux prix de l'année de base, en Md€ ?
:::

## À quelle vitesse ? {#S4}

:::definition id=def-annualise titre="Rythme annualisé"
Si le PIB réel varie de $t$ en un trimestre (en décimal), son rythme annualisé est $(1 + t)^4 - 1$ : ce que donnerait ce trimestre répété quatre fois. Les États-Unis publient ce rythme ; la zone euro publie $t$.
:::

Ce n'est ni une prévision, ni la croissance de l'année. Un seul trimestre exceptionnel, une grève par exemple, donne un rythme annualisé spectaculaire et sans lendemain.

Mettre quatre trimestres réels bout à bout, $+0{,}8$, $+0{,}4$, $-0{,}2$ puis $+0{,}5$ %, donne la variation entre le départ et l'arrivée : $1{,}008 \times 1{,}004 \times 0{,}998 \times 1{,}005 \approx 1{,}015$. La « croissance de l'année » d'un communiqué compare plutôt la moyenne des quatre trimestres à celle de l'année d'avant : les deux nombres peuvent différer.

:::definition id=def-ecart titre="PIB potentiel et écart de production"
Le **PIB potentiel** est ce que le pays peut produire durablement avec ses travailleurs, ses machines et ses techniques. Son rythme de hausse est la **croissance potentielle**. L'**écart de production** est $z = \dfrac{\text{PIB réel} - \text{PIB potentiel}}{\text{PIB potentiel}}$, en %.
:::

:::exemple titre="Combien d'années pour rattraper ?"
Exemple fictif, à prix fixes. PIB réel $784$ Md€, qui grandit de $2{,}5$ % par an. Potentiel $800$ Md€, qui grandit de $1{,}5$ %. Quand le premier dépasse-t-il le second ?

--- solution ---

1. Départ : $z = (784 - 800)/800 = -2$ %.
2. On cherche $n$ tel que $784 \times 1{,}025^n > 800 \times 1{,}015^n$, donc $(1{,}025 / 1{,}015)^n > 800 / 784$.
3. $n > \dfrac{\ln(800/784)}{\ln(1{,}025/1{,}015)} \approx 2{,}06$ : trois années entières.
4. À $1{,}5$ % par an, le rapport ne bouge pas : l'écart resterait à $-2$ %.
:::

:::attention
Le potentiel n'est pas observé, il est **estimé**, puis révisé. Un écart annoncé à $-2$ % peut devenir $+1$ % quelques années plus tard, sans que le PIB réel ait changé.
:::

:::point id=P4 type=nombre reponse="-4.3" tolerance="0.05" unite="%"
Exemple fictif. Le PIB réel d'un pays recule de $1{,}1$ % en un trimestre. Quel est son rythme annualisé, en %, au dixième et avec son signe ?
:::

## Ce que le marché savait déjà {#S5}

:::definition id=def-surprise titre="Attendu, publié, surprise"
L'**attendu** (ou consensus) résume les prévisions recueillies avant l'annonce, souvent par leur médiane. **Surprise $=$ publié $-$ attendu**, en points. Un cours contient déjà, en principe, l'attendu : c'est surtout la surprise qui le fait bouger.
:::

On compare des grandeurs de même nature : une croissance réelle publiée avec une croissance réelle attendue.

:::finance sans_donnees="mécanisme qualitatif, sans série chiffrée"
Croissance réelle sous l'attendu, prix conformes. Le marché attend des taux plus bas. Si rien d'autre ne change :

- **Obligations d'État** : leur prix tend à monter, par les taux attendus.
- **Actions** : elles tendent à baisser par les bénéfices attendus, et à monter par le taux d'actualisation. Le résultat dépend du canal qui l'emporte.
- **Monnaie** : elle tend à baisser, car les placements du pays rapporteront moins.
:::

Une surprise ne dicte pas un achat ou une vente. Les cours bougent aussi pour d'autres raisons, parfois au même instant.

:::point id=P5 type=nombre reponse="0.4" tolerance="0.05"
Exemple fictif. PIB nominal $+5{,}0$ %, prix $+2{,}6$ %. Les économistes attendaient une croissance réelle de $1{,}9$ %. Quelle est la surprise, en points, au dixième et avec son signe ?
:::

## Comme en entretien {#S6}

:::exemple titre="Le titre du journal, enfin"
L'Orvanie (exemple fictif) annonce un PIB nominal à $+6$ %, contre $+4$ % l'an dernier. Prix : $+5$ %, contre $+1{,}5$ %. Croissance réelle attendue : $1{,}6$ %. Quelle ligne envoyer au gérant ?

--- solution ---

1. **Comment y penser.** Deux questions : combien sans les prix, et contre quel attendu ?
2. L'an dernier : $1{,}04 / 1{,}015 \approx 1{,}025$. Cette année : $1{,}06 / 1{,}05 \approx 1{,}010$.
3. Surprise : $1{,}0 - 1{,}6 = -0{,}6$ point.
4. **À voix haute.** « Le record vient des prix. La production ralentit, de deux et demi à un pour cent, et fait moins bien que les un virgule six attendus. »
:::

:::exemple titre="Le PIB voit le travail, pas la perte"
Une inondation (exemple fictif) détruit pour $20$ Md€ d'immeubles ; on en reconstruit pour $12$ Md€. Le pays s'est-il enrichi ?

--- solution ---

1. **Comment y penser.** Le PIB est un flux, la richesse est un stock.
2. Le PIB compte la reconstruction, $12$ Md€. La destruction n'y figure pas.
3. En immeubles, le pays a perdu $20 - 12 = 8$ Md€.
4. **À voix haute.** « Il a beaucoup travaillé pour retrouver une partie de ce qu'il avait. »
:::

:::resume
- Croissance réelle : on **divise** le multiplicateur du nominal par celui des prix.
- PIB : somme des valeurs ajoutées, ou $C + I + G + X - M$. Un transfert n'y entre pas.
- Déflateur : nominal sur réel, fois $100$. Il suit ce que le pays produit.
- Annualiser : puissance $4$. Vérifie l'unité avant de comparer deux pays.
- Écart de production : PIB réel contre potentiel, un nombre estimé.
- Surprise : publié moins attendu. Le canal d'abord, le sens ensuite.
:::

:::references
- [cfa-programme] couvre : la place de l'analyse économique dans la formation d'un analyste, vue d'ensemble.
- [bkm-investments] couvre : le lien entre la conjoncture d'un pays et ses marchés d'actions et d'obligations.
:::
