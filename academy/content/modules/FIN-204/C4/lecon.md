## Quatre pour cent de déficit {#S1}

:::presentation
Un pays annonce un déficit et tout le monde a un avis. Ce chapitre te donne mieux : un calcul en trois lignes, qui dit si la dette d'un État s'alourdit ou s'allège, et ce qui pourrait renverser la réponse. C'est la question que se pose chaque matin celle ou celui qui prête à des pays.
:::

:::objectifs
- Passer du solde primaire au solde public, et savoir ce qu'aucun des deux ne compte.
- Prévoir le ratio de dette d'un pays à partir du taux, de la croissance et du budget.
- Démontrer l'effet boule de neige et calculer l'effort qui l'arrête.
- Distinguer le taux du marché et le taux que l'État paie vraiment.
- Expliquer les règles européennes, et ce qu'elles ne disent pas.
:::

Valserre est un pays fictif. Tous ses chiffres sont inventés. « Md€ » veut dire milliards d'euros.

:::definition id=def-soldes titre="Solde primaire, solde public"
**Solde primaire** : recettes moins dépenses, **sans** les intérêts de la dette. **Solde public** : solde primaire moins les intérêts. Un solde négatif est un **déficit**, que l'on annonce comme un nombre positif : un solde de $-4$ % se dit « un déficit de $4$ % ». « Public » réunit l'État, les collectivités locales et la sécurité sociale.
:::

Pourquoi deux soldes ? Le gouvernement de cette année choisit ses impôts et ses dépenses. Les intérêts viennent des emprunts passés. Le premier solde juge le budget du moment, le second dit de combien la dette va grossir.

:::exemple titre="D'où viennent les 4 % de Valserre ?"
Exemple fictif, en Md€. Recettes $236$, dépenses hors intérêts $247$, intérêts $10$, PIB de l'année $525$. Quel est le déficit public, en % du PIB ?

--- solution ---

1. Solde primaire : $236 - 247 = -11$.
2. Solde public : $-11 - 10 = -21$.
3. $21 / 525 = 0{,}04$ : un déficit public de $4$ %.
:::

:::attention
Emprunter n'est pas une recette. Rembourser une obligation n'est pas une dépense. Ce sont des opérations de **financement** : la dette change, pas le solde. Dans l'année, un État emprunte donc son déficit **plus** ce qu'il doit rembourser.
:::

Le déficit est un **flux** : il se mesure sur une année. La dette est un **stock** : elle se mesure à une date. Un déficit qui diminue reste un déficit, et la dette continue de monter.

:::definition id=def-ratio titre="Ratio de dette"
Le **ratio de dette**, noté $b$, est la dette publique divisée par le PIB de l'année, en %. Le PIB est compté en euros du moment (PIB nominal), car la dette l'est aussi.
:::

:::exemple titre="La dette monte, le ratio baisse"
Exemple fictif. Dette et PIB valent $500$ Md€. Dans l'année, le déficit est de $21$ Md€ et le PIB passe à $525$ Md€. Que fait le ratio ?

--- solution ---

1. Dette : $500 + 21 = 521$ Md€.
2. Ratio : $521 / 525 \approx 99{,}2$ %. Il a baissé.
3. Si le PIB n'avait grandi que de $3$ %, un déficit de $4$ % aurait donné $520{,}6 / 515 \approx 101{,}1$ %. Il aurait monté.
:::

On appelle ici **marge gratuite** ce dont la dette peut grossir sans que le ratio monte : la dette multipliée par la croissance du PIB en euros. L'expression est propre à ce cours.

:::point id=P1 type=nombre reponse="2.5" tolerance="0.05" unite="%"
Exemple fictif, en Md€. Recettes $148$, dépenses hors intérêts $151$, intérêts $9$. La dette vaut $360$ et le PIB $480$. Quel est le déficit public, en % du PIB ?
:::

## La boule de neige {#S2}

Notations de la section. $B_t$ : dette en euros à la fin de l'année $t$. $b_t$ : ratio de dette à la même date. $i$ : taux d'intérêt payé sur la dette. $\gamma$ : croissance du PIB en euros. $s_t$ : solde primaire de l'année $t+1$, en part du PIB de cette année-là, **positif pour un excédent**. La lettre $s$ a déjà désigné un écart-type ou un écart de taux : ici, c'est un solde.

:::propriete id=prop-dynamique titre="La dynamique de la dette"
$$b_{t+1} = \frac{1+i}{1+\gamma}\,b_t - s_t$$
Hypothèses : l'État ne vend ni n'achète d'actifs, et sa dette est dans sa propre monnaie.
:::

:::demonstration de=prop-dynamique
**Idée.** Écrire une phrase vraie en euros, puis tout diviser par le PIB.

1. En un an, la dette grossit des intérêts et le solde primaire la réduit : $B_{t+1} = (1+i)\,B_t - S$, où $S$ est le solde primaire en euros.
2. On divise par le PIB de l'année $t+1$, noté $Y_{t+1}$ : $\dfrac{B_{t+1}}{Y_{t+1}} = (1+i)\,\dfrac{B_t}{Y_{t+1}} - \dfrac{S}{Y_{t+1}}$.
3. Sous $B_t$, on remplace $Y_{t+1}$ par $(1+\gamma)\,Y_t$.
4. Les ratios apparaissent : $b_{t+1} = \dfrac{1+i}{1+\gamma}\,b_t - s_t$.
5. On retire $b_t$ des deux côtés : $b_{t+1} - b_t = \dfrac{i - \gamma}{1+\gamma}\,b_t - s_t$.
:::

:::propriete id=prop-ecart titre="L'inflation se simplifie"
Avec $r$ le taux réel et $g$ la croissance réelle, la variation du ratio est
$$b_{t+1} - b_t = \frac{r - g}{1+g}\,b_t - s_t \approx (r - g)\,b_t - s_t.$$
:::

:::demonstration de=prop-ecart
On note $\pi$ l'inflation. On sait que $1 + i = (1+r)(1+\pi)$ et $1 + \gamma = (1+g)(1+\pi)$. Dans le quotient $\dfrac{1+i}{1+\gamma}$, le facteur $1+\pi$ se simplifie : il reste $\dfrac{1+r}{1+g}$. On retire $1$ : $\dfrac{1+r}{1+g} - 1 = \dfrac{r-g}{1+g}$. Pour une petite croissance, $1+g$ est proche de $1$, d'où l'approximation.
:::

Quand le taux dépasse la croissance, la dette grossit même avec un budget primaire à l'équilibre : c'est l'**effet boule de neige**. Quand la croissance l'emporte, la boule fond.

:::attention
Compare un taux nominal à une croissance nominale, ou un taux réel à une croissance réelle. Un mélange, comme $i - g$, fait croire à une boule de neige qui n'existe pas.
:::

:::exemple titre="Même budget, deux destins"
Exemple fictif. Deux pays doivent $100$ % de leur PIB et gardent un déficit primaire de $2$ %. Le premier paie $2$ % et son PIB en euros grandit de $5$ % ; le second paie $4$ % et grandit de $2$ %. Où sont-ils au bout de cinq ans ?

--- solution ---

1. Multiplicateurs : $1{,}02 / 1{,}05 \approx 0{,}9714$ et $1{,}04 / 1{,}02 \approx 1{,}0196$. Chaque année, on multiplie, puis on ajoute $2$.
2. Premier pays : $99{,}1$ ; $98{,}3$ ; $97{,}5$ ; $96{,}7$ ; $96{,}0$.
3. Second pays : $104{,}0$ ; $108{,}0$ ; $112{,}1$ ; $116{,}3$ ; $120{,}6$.
4. Près de $25$ points d'écart, avec le même effort budgétaire.
:::

:::point id=P2 type=nombre reponse="82.6" tolerance="0.05" unite="%"
Exemple fictif. La dette d'un pays vaut $80$ % du PIB. Il paie $3$ % d'intérêt, son PIB en euros grandit de $1$ % et son déficit primaire est de $1$ % du PIB. Quel est son ratio de dette un an plus tard, en %, au dixième ?
:::

## L'effort qui arrête la montée {#S3}

:::definition id=def-stabilisant titre="Solde stabilisant"
Le **solde stabilisant** $s^*$ est le solde primaire qui garde le ratio immobile :
$$s^* = \frac{r-g}{1+g}\,b \approx (r - g)\,b.$$
Positif, c'est un excédent à dégager. Négatif, c'est un déficit primaire que la croissance absorbe.
:::

Avec les taux nominaux, la formule est la même : $s^* = \dfrac{i-\gamma}{1+\gamma}\,b$.

:::exemple titre="Un effort réel, et trop petit"
Exemple fictif. Dette $100$ % du PIB, taux $4$ %, PIB en euros $+2$ %. Le pays dégage un excédent primaire de $1$ %. Est-ce assez ?

--- solution ---

1. $s^* = 100 \times \dfrac{0{,}02}{1{,}02} \approx 1{,}96$ % du PIB.
2. L'effort vaut $1$ %. Il manque près d'un point, et le ratio monte à $101{,}0$ %.
:::

Et si un pays reste toujours en déficit primaire ? Tout dépend du signe de $r - g$.

:::propriete id=prop-arrivee titre="Le ratio d'arrivée"
Si $r < g$ et si le déficit primaire reste égal à $d$ (en part du PIB), le ratio tend vers $b^* = \dfrac{d\,(1+g)}{g - r}$, quel que soit son départ. En gros, $\dfrac{d}{g-r}$.
:::

:::demonstration de=prop-arrivee
1. On pose $q = \dfrac{1+r}{1+g}$. Ici $0 < q < 1$, et $b_{t+1} = q\,b_t + d$.
2. Un ratio qui se répète vérifie $b^* = q\,b^* + d$, donc $b^* = \dfrac{d}{1-q} = \dfrac{d\,(1+g)}{g-r}$.
3. On soustrait les deux égalités : $b_{t+1} - b^* = q\,(b_t - b^*)$.
4. La distance à $b^*$ est une suite géométrique de raison $q$. Comme $0 < q < 1$, elle tend vers $0$.
:::

Avec $i = 2$ %, $\gamma = 5$ % et $2$ % de déficit primaire, $b^* = 2 \times 1{,}05 / 0{,}03 = 70$ % : c'est là que vont les pays partis de $40$ et de $100$ %.

:::attention
Si $r > g$, $q$ dépasse $1$ : un déficit primaire répété fait monter la dette de plus en plus vite, et il n'y a plus de point d'arrivée. L'avantage $r < g$ n'est pas acquis. Quand les prêteurs s'inquiètent, $r$ monte, et l'effort à fournir peut changer de plusieurs points de PIB en peu de temps.
:::

:::point id=P3 type=nombre reponse="2.2" tolerance="0.05" unite="%"
Exemple fictif. La dette d'un pays vaut $110$ % du PIB. Il paie $3{,}5$ % d'intérêt et son PIB en euros grandit de $1{,}5$ %. Quel solde primaire garde ce ratio immobile, en % du PIB, au dixième ?
:::

## Le taux que l'État paie vraiment {#S4}

:::definition id=def-apparent titre="Taux apparent"
Le **taux apparent** est le total des intérêts de l'année divisé par la dette du début d'année. C'est la moyenne des taux de toutes les obligations encore en circulation, chacune pesant ce qui reste dû.
:::

C'est ce taux qui joue le rôle de $i$ dans la boule de neige. Le **taux du marché** ne s'applique qu'à la dette neuve : celle du déficit, et celle qui remplace les obligations échues.

:::exemple titre="Le marché double, pas la facture"
Exemple fictif. Un État doit $500$ Md€ à $2$ %. Le marché demande maintenant $4$ %. Un huitième de la dette est remplacé chaque année. Quel est le taux apparent après un an, puis après quatre ?

--- solution ---

1. Après un an : $62{,}5 \times 0{,}04 + 437{,}5 \times 0{,}02 = 2{,}5 + 8{,}75 = 11{,}25$ Md€. $11{,}25 / 500 = 2{,}25$ %.
2. Après quatre ans, la moitié est remplacée : $5 + 10 = 15$ Md€, soit $3$ %.
3. Il faut huit ans pour arriver à $4$ %.
:::

La vitesse dépend de l'**échéance moyenne** de la dette. Des bons à quelques mois, une obligation à taux variable ou indexée sur l'inflation réagissent dans l'année. Une obligation à taux fixe attend son échéance.

:::attention
La protection de l'État a une contrepartie. Celui qui détient une vieille obligation à $2$ % quand le marché demande $4$ % voit son prix baisser. En gros, avec la duration modifiée $D_{mod}$ : $\dfrac{\Delta P}{P} \approx -D_{mod}\,\Delta y$.
:::

Une banque centrale peut elle aussi détenir une partie de cette dette. Le chapitre sur la politique monétaire dit pourquoi.

:::point id=P4 type=nombre reponse="3.4" tolerance="0.05" unite="%"
Exemple fictif. Un État doit $300$ Md€ à $3$ % en moyenne. Dans l'année, un cinquième de cette dette est remplacé à $5$ %. Quel est alors son taux apparent, en % ?
:::

## Les règles du club {#S5}

:::definition id=def-regles titre="Les deux valeurs de référence"
Le **pacte de stabilité et de croissance** des pays de l'Union européenne retient deux valeurs de référence : un déficit **public** de $3$ % du PIB et une dette publique **brute** de $60$ % du PIB. « Brute » : on ne retire pas ce que l'État possède. Les règles d'application ont été réformées plusieurs fois et regardent aussi la trajectoire des dépenses.
:::

Les deux nombres se répondent. Si le PIB en euros grandit de $5$ % par an, un déficit public de $3$ % mène le ratio vers $3 / 0{,}05 = 60$ % environ ($63$ % sans approximation). Si la croissance n'est que de $3$ %, le même déficit le mène vers $100$ %.

Pourquoi des règles communes ? Un pays qui partage sa monnaie ne peut pas la laisser baisser pour lui seul. Et ses difficultés touchent ses voisins, dont les banques détiennent sa dette. La règle vaut pour toute l'Union, y compris les pays qui ont gardé leur monnaie.

:::attention
$60$ % n'est pas un seuil de faillite. Aucun ratio universel ne dit quand un pays cessera de payer. Il faut aussi le taux, la croissance, les échéances et la monnaie de la dette.
:::

:::finance sans_donnees="mécanisme qualitatif, sans série chiffrée"
Un pays qui partage sa monnaie annonce un déficit plus gros que prévu. Si rien d'autre ne change :

- **Ses obligations** : leur prix tend à baisser, par le risque que les prêteurs lui voient.
- **L'écart de taux** avec le voisin le plus sûr tend à s'élargir.
- **L'action d'une banque** qui détient cette dette tend à baisser, par la valeur de ce qu'elle possède.
- **La monnaie commune** : on ne peut pas savoir. La crainte la fait baisser, l'attente de taux plus hauts la soutient.
:::

Ce qui compte est la **surprise** : le chiffre publié moins l'attendu. Un gros déficit déjà attendu est déjà dans les prix.

:::point id=P5 type=nombre reponse="0.3" tolerance="0.05"
Exemple fictif. Un pays de l'Union a un excédent primaire de $0{,}6$ % du PIB et paie des intérêts de $3{,}9$ % du PIB. De combien de points son déficit public dépasse-t-il la valeur de référence ?
:::

## Comme en entretien {#S6}

:::exemple titre="Le collègue au téléphone"
Valserre (exemple fictif) : dette $100$ % du PIB, déficit public $4$ %, PIB en euros $+5$ %. Si ces chiffres se répètent, que fait le ratio ?

--- solution ---

1. **Comment y penser.** Deux étages : ce que gagne la dette, ce que gagne le PIB.
2. Première année : $100 / 1{,}05 + 4 \approx 99{,}2$ %.
3. Point d'arrivée : $4 \times 1{,}05 / 0{,}05 = 84$ %.
4. **À voix haute.** « Le ratio baisse, et il continuera tant que le PIB grandira de cinq pour cent. Ma vraie question porte sur cette croissance, pas sur les quatre pour cent. »
:::

:::exemple titre="Quand la croissance s'évanouit"
Même pays, même déficit public de $4$ %. Le PIB en euros ne grandit plus que de $2$ % par an. Où va le ratio ?

--- solution ---

1. **Comment y penser.** Je refais le point d'arrivée, puis je regarde le chemin.
2. Point d'arrivée : $4 \times 1{,}02 / 0{,}02 = 204$ %.
3. Première année : $100 / 1{,}02 + 4 \approx 102{,}0$ %. Il monte de deux points, puis de moins en moins vite.
4. **À voix haute.** « Trois points de croissance en moins, et l'arrivée passe de quatre-vingt-quatre à deux cent quatre. C'est cela que je surveille. »
:::

:::resume
- Solde public $=$ solde primaire $-$ intérêts. Emprunter et rembourser ne comptent dans aucun des deux.
- Ratio de dette : regarde l'étage du bas. Un pays en déficit peut voir son ratio baisser.
- $b_{t+1} = \dfrac{1+i}{1+\gamma}\,b_t - s_t$, et en gros $\Delta b \approx (r-g)\,b - s$.
- Solde stabilisant : $s^* \approx (r-g)\,b$. Taux et croissance tous deux réels, ou tous deux nominaux.
- L'État paie son taux apparent. Le taux du marché n'y entre qu'au rythme des remplacements.
- $3$ % de déficit public et $60$ % de dette : des repères, pas une falaise.
:::

:::references
- [cfa-programme] couvre : la place de la politique budgétaire dans la formation d'un analyste, vue d'ensemble.
- [bkm-investments] couvre : le lien entre la politique budgétaire, les taux et les marchés d'obligations.
:::
