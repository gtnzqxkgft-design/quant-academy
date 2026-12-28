## Rendement simple et rendement total {#S1}

:::presentation
Un cours de bourse ne dit presque rien à lui seul : savoir combien vaut une action aujourd'hui ne t'apprend pas si elle a été un bon placement. Ce qui compte pour un investisseur, c'est ce que le placement a rapporté par euro investi, sur une période donnée : son rendement. Ce chapitre construit les outils de mesure de la performance que tu utiliseras dans tout le cursus, du mini-projet de ce mois aux tests historiques de stratégies quantitatives : le rendement simple et le rendement total, la composition de rendements successifs, l'annualisation, la base 100, l'effet de la devise pour un investisseur en euros, puis la moyenne et l'écart-type d'une série de rendements, première mesure du risque. Chaque formule est démontrée ou, quand la preuve demande des probabilités, annoncée comme admise, et chaque calcul sur des données réelles peut être refait à partir des fichiers de l'académie. C'est le vocabulaire de la rubrique Quantitative Methods du niveau I du programme CFA ; les termes anglais sont donnés entre parenthèses.
:::

:::objectifs
- Calculer un rendement simple et un rendement total (dividende compris), et l'exprimer en %.
- Démontrer et utiliser la règle de composition $(1 + r_1)(1 + r_2) - 1 = r_1 + r_2 + r_1 r_2$, et calculer la hausse qui efface une baisse.
- Annualiser un rendement et passer d'un rendement mensuel à un rendement annuel.
- Construire une série en base 100 et lire un graphique en base 100.
- Calculer le rendement en euros d'un actif coté en dollars à partir de son rendement en dollars et de la variation du cours EUR/USD.
- Calculer la moyenne et l'écart-type empirique d'une série de rendements, en divisant par $n - 1$, et interpréter une volatilité annualisée.
:::

Pourquoi ne pas comparer directement des prix ? Une action qui passe de 10 à 12 euros et une autre qui passe de 500 à 510 euros ont gagné respectivement 2 et 10 euros par action, mais la première a bien mieux récompensé son acheteur : chaque euro investi y est devenu 1,20 euro, contre 1,02 euro pour la seconde (exemple fictif). Le rendement mesure le gain **par euro investi** : c'est un nombre sans unité, qui permet de comparer des placements de prix et de tailles très différents. Quand les devises diffèrent aussi, il faut d'abord tout ramener dans la même : c'est l'objet de la section *L'effet de la devise*.

Dans tout le chapitre, on note $P_0$ le prix d'un actif à la date de départ d'une période et $P_1$ son prix à la date d'arrivée. Une période peut être une séance de bourse, un mois, une année ; un rendement n'a de sens qu'accompagné de sa période.

:::definition id=def-rendement-simple titre="Rendement simple"
Le **rendement simple** (simple return), aussi appelé rendement sur la période de détention (holding period return), d'un actif entre deux dates est
$$r = \dfrac{P_1 - P_0}{P_0} = \dfrac{P_1}{P_0} - 1,$$
où $P_0$ est le prix de l'actif à la date de départ et $P_1$ son prix à la date d'arrivée, exprimés dans la même devise. On écrit $r$ en décimal dans les calculs ($r = 0{,}05$) et en pourcentage pour le lire ($5\,\%$). Un rendement positif est un gain, un rendement négatif une perte.
:::

Les deux écritures sont égales : $\dfrac{P_1 - P_0}{P_0} = \dfrac{P_1}{P_0} - \dfrac{P_0}{P_0} = \dfrac{P_1}{P_0} - 1$. La première se lit « gain divisé par la mise », la seconde « rapport des prix, moins 1 ». Le prix d'une action ne peut pas devenir négatif ($P_1 \geq 0$), donc $r \geq -1$ : on ne peut pas perdre plus de $100\,\%$ de sa mise en achetant une action avec son propre argent, sans emprunter. C'est ce que traduit la responsabilité limitée de l'actionnaire.

Un actif peut aussi verser de l'argent pendant la période : un dividende pour une action, un coupon pour une obligation. Ce revenu fait partie de ce que le placement a rapporté.

:::definition id=def-rendement-total titre="Rendement total"
Si l'actif verse pendant la période un revenu $D$ (dividende ou coupon, par titre), son **rendement total** (total return) est
$$r = \dfrac{P_1 + D - P_0}{P_0} = \underbrace{\dfrac{P_1 - P_0}{P_0}}_{\text{rendement de prix}} + \underbrace{\dfrac{D}{P_0}}_{\text{rendement du revenu}}.$$
Le premier terme est le **rendement de prix** (price return), la plus-value ou moins-value rapportée au prix d'achat ; le second est le revenu rapporté au prix d'achat, appelé **rendement du dividende** pour une action (dividend yield).
:::

La décomposition n'est qu'un découpage de la fraction : $\dfrac{P_1 + D - P_0}{P_0} = \dfrac{P_1 - P_0}{P_0} + \dfrac{D}{P_0}$. Retiens les conventions de ce calcul : le revenu est compté une fois, sans être replacé pendant la période ; les frais et les impôts sont ignorés. Sur une longue durée, un investisseur réinvestit ses dividendes, et l'on mesure alors sa performance en composant les rendements de chaque période (section suivante).

Le chapitre sur les actions, les obligations et les indices a présenté deux façons de suivre un même panier d'actions. Un **indice de prix**, comme le S&P 500 ou le CAC 40 publiés chaque jour, ne mesure que le rendement de prix. Un **cours ajusté** des dividendes, comme celui de SPY dans les fichiers de l'académie, est recalculé comme si chaque dividende avait été réinvesti : le rendement simple calculé sur des cours ajustés est donc un rendement total.

:::exemple titre="Rendement total d'une action"
Exemple fictif. Tu achètes une action 40 EUR le 2 janvier. Elle verse un dividende de 1,20 EUR en mai, et tu la revends 43 EUR le 31 décembre. Calcule son rendement de prix, son rendement du dividende et son rendement total sur l'année, en %.

--- solution ---

1. Rendement de prix : $\dfrac{P_1 - P_0}{P_0} = \dfrac{43 - 40}{40} = \dfrac{3}{40} = 0{,}075$, soit $7{,}5\,\%$.
2. Rendement du dividende : $\dfrac{D}{P_0} = \dfrac{1{,}20}{40} = 0{,}03$, soit $3\,\%$.
3. Rendement total : $\dfrac{P_1 + D - P_0}{P_0} = \dfrac{43 + 1{,}20 - 40}{40} = \dfrac{4{,}20}{40} = 0{,}105$, soit $10{,}5\,\%$, c'est-à-dire $7{,}5\,\% + 3\,\%$.

Contrôle : pour 40 EUR investis, tu disposes à la fin de l'année de $43 + 1{,}20 = 44{,}20$ EUR, et $40 \times 1{,}105 = 44{,}20$.
:::

:::attention
Trois erreurs reviennent sans cesse. Diviser le gain par le prix de revente au lieu du prix d'achat : un rendement mesure le gain par euro investi au départ. Oublier le dividende : tu mesures alors le rendement de prix, pas ce que t'a rapporté le placement. Donner un rendement sans sa période : $5\,\%$ en un mois et $5\,\%$ en un an ne décrivent pas du tout la même performance.
:::

:::point id=P1 type=nombre reponse="6" unite="%"
Exemple fictif : une action achetée 50 EUR verse un dividende de 2 EUR pendant l'année et se revend 51 EUR un an après l'achat. Quel est son rendement total sur l'année, en % ?
:::

## Composer des rendements successifs {#S2}

Un actif gagne $r_1$ sur une première période, puis $r_2$ sur la suivante. Quel est son rendement sur les deux périodes réunies ? L'intuition « on additionne » est fausse, et ce chapitre t'apprend pourquoi. L'outil est le coefficient multiplicateur du cours d'algèbre : augmenter une valeur de $r$ revient à la multiplier par $1 + r$.

:::definition id=def-rendement-brut titre="Rendement brut"
Le **rendement brut** (gross return) d'une période est le coefficient multiplicateur $1 + r = \dfrac{P_1}{P_0}$, où $r$ est le rendement simple de la période. Il dit par quel nombre la valeur du placement a été multipliée : $P_1 = P_0 (1 + r)$. Un rendement brut de $1{,}05$ correspond à un gain de $5\,\%$ ; un rendement brut de $0{,}80$ à une perte de $20\,\%$.
:::

:::propriete id=prop-composition titre="Composition de deux rendements"
Si un actif a le rendement $r_1$ sur une première période, puis le rendement $r_2$ sur la période qui la suit immédiatement, son rendement $R$ sur l'ensemble des deux périodes vérifie
$$1 + R = (1 + r_1)(1 + r_2), \quad \text{donc} \quad R = (1 + r_1)(1 + r_2) - 1 = r_1 + r_2 + r_1 r_2.$$
On suppose que le placement est conservé entre les deux périodes et que tout revenu éventuel est réinvesti.
:::

:::demonstration de=prop-composition
**Idée.** Un rendement dit par quel nombre la valeur est multipliée. Deux périodes successives multiplient la valeur deux fois de suite : les rendements bruts se multiplient. Il reste à développer le produit.

Note $P_0$, $P_1$ et $P_2$ la valeur du placement au début, à la fin de la première période et à la fin de la seconde, avec $P_0 \neq 0$.

1. Par définition du rendement de la première période, $r_1 = \dfrac{P_1}{P_0} - 1$, donc $P_1 = P_0 (1 + r_1)$.
2. De même, pour la seconde période, $P_2 = P_1 (1 + r_2)$.
3. On remplace $P_1$ par son expression : $P_2 = P_0 (1 + r_1)(1 + r_2)$.
4. Par définition, le rendement sur les deux périodes est $R = \dfrac{P_2}{P_0} - 1$. Avec l'étape 3, et en simplifiant par $P_0 \neq 0$ : $R = (1 + r_1)(1 + r_2) - 1$, ce qui est la première égalité.
5. On développe par double distributivité : $(1 + r_1)(1 + r_2) = 1 + r_2 + r_1 + r_1 r_2$.
6. On retranche $1$ : $R = r_1 + r_2 + r_1 r_2$, ce qui est la seconde égalité.
:::

Lis bien le terme $r_1 r_2$ : c'est le rendement du rendement. Le gain de la première période, $P_0 r_1$, reste placé et rapporte à son tour $r_2$ pendant la seconde. Ce terme est positif quand $r_1$ et $r_2$ ont le même signe, négatif quand l'un est un gain et l'autre une perte. Quand les rendements sont petits, il est négligeable : pour deux séances à $1\,\%$, $r_1 r_2 = 0{,}01 \times 0{,}01 = 0{,}0001$, soit un centième de point. Pour des rendements annuels de plusieurs dizaines de %, il ne l'est plus.

:::propriete id=prop-composition-n titre="Composition de n rendements"
Si un actif a les rendements $r_1, r_2, \dots, r_n$ sur $n$ périodes successives, son rendement $R$ sur l'ensemble des $n$ périodes vérifie
$$1 + R = (1 + r_1)(1 + r_2) \cdots (1 + r_n).$$
:::

:::demonstration de=prop-composition-n
**Idée.** On applique la règle des deux périodes autant de fois qu'il le faut, en regroupant à chaque étape les périodes déjà traitées en une seule.

1. Pour $n = 2$, c'est la propriété précédente.
2. Suppose la formule vraie pour les $k$ premières périodes : le rendement $R_k$ sur ces $k$ périodes vérifie $1 + R_k = (1 + r_1) \cdots (1 + r_k)$.
3. Les $k$ premières périodes forment une seule période, de rendement $R_k$, suivie de la période numéro $k + 1$, de rendement $r_{k+1}$. La règle des deux périodes donne $1 + R_{k+1} = (1 + R_k)(1 + r_{k+1}) = (1 + r_1) \cdots (1 + r_k)(1 + r_{k+1})$ : la formule est vraie pour $k + 1$ périodes.
4. Vraie pour $2$ périodes, elle l'est donc pour $3$, puis pour $4$, et de proche en proche pour tout $n \geq 2$. Ce raisonnement s'appelle une récurrence ; tu le formaliseras en mathématiques.
:::

Une conséquence frappe tous les débutants : une baisse et une hausse de même pourcentage ne se compensent pas. Après une baisse de $20\,\%$ puis une hausse de $20\,\%$, le rendement brut est $0{,}80 \times 1{,}20 = 0{,}96$ : la perte est de $4\,\%$. La propriété suivante dit exactement quelle hausse efface une baisse.

:::propriete id=prop-effacer titre="La hausse qui efface une baisse"
Après une baisse de $d$, écrite en décimal avec $0 < d < 1$, la valeur revient exactement à son niveau de départ si et seulement si la hausse suivante vaut
$$h = \dfrac{1}{1 - d} - 1 = \dfrac{d}{1 - d},$$
et cette hausse est strictement plus grande que la baisse : $h > d$.
:::

:::demonstration de=prop-effacer
**Idée.** « Revenir au départ » signifie un rendement total nul sur les deux périodes. On écrit la composition, puis on résout l'équation obtenue, dont l'inconnue est $h$.

1. La baisse est un rendement $r_1 = -d$ et la hausse un rendement $r_2 = h$. Par composition, le rendement $R$ sur les deux périodes vérifie $1 + R = (1 - d)(1 + h)$.
2. La valeur revient à son niveau de départ si et seulement si $R = 0$, c'est-à-dire $(1 - d)(1 + h) = 1$.
3. Comme $d < 1$, le nombre $1 - d$ n'est pas nul : on peut diviser par lui. L'équation équivaut à $1 + h = \dfrac{1}{1 - d}$, soit $h = \dfrac{1}{1 - d} - 1 = \dfrac{1 - (1 - d)}{1 - d} = \dfrac{d}{1 - d}$.
4. Comme $0 < 1 - d < 1$, diviser le nombre positif $d$ par $1 - d$ donne un nombre plus grand que $d$ : $h = \dfrac{d}{1 - d} > d$.
:::

:::exemple titre="Trois années d'un fonds"
Exemple fictif. Un fonds perd $20\,\%$ la première année, gagne $20\,\%$ la deuxième, puis gagne $10\,\%$ la troisième. Calcule son rendement sur les trois ans, en %. Quelle hausse aurait-il fallu la deuxième année pour revenir exactement, à la fin de cette année-là, à la valeur de départ ?

--- solution ---

1. Rendements bruts : $0{,}80$, $1{,}20$ et $1{,}10$.
2. Composition sur trois ans : $1 + R = 0{,}80 \times 1{,}20 \times 1{,}10 = 0{,}96 \times 1{,}10 = 1{,}056$, donc $R = 0{,}056$, soit $5{,}6\,\%$.
3. L'addition des trois rendements aurait donné $-20 + 20 + 10 = 10$ : elle est fausse, car elle ignore que la hausse de la deuxième année s'applique à une valeur déjà réduite.
4. Hausse qui efface une baisse de $d = 0{,}20$ : $h = \dfrac{0{,}20}{1 - 0{,}20} = \dfrac{0{,}20}{0{,}80} = 0{,}25$, soit $25\,\%$. Contrôle : $0{,}80 \times 1{,}25 = 1$.
:::

:::attention
Des rendements successifs ne s'additionnent pas : ils se composent. L'addition n'est une approximation acceptable que pour de petits rendements, par exemple quelques séances de bourse ordinaires. Et une perte demande toujours une hausse plus forte pour être effacée : $-50\,\%$ demande $+100\,\%$.
:::

:::point id=P2 type=nombre reponse="-1" unite="%"
Exemple fictif : un placement gagne 10 % la première année, puis perd 10 % la deuxième. Quel est son rendement sur les deux ans, en % ? (Écris un nombre négatif pour une perte.)
:::

:::finance faits="sp500_var_2022_pct,sp500_var_2023_pct,sp500_var_2022_2023_pct,sp500_pic_2007_10_09,sp500_creux_2009_03_09,sp500_baisse_2007_2009_pct"
Le S&P 500 est un indice de prix calculé en dollars : ses variations ne comptent pas les dividendes. En 2022, de sa clôture du 2021-12-31 à celle du 2022-12-30, il a varié de -19,44 % ; en 2023, de sa clôture du 2022-12-30 à celle du 2023-12-29, de +24,23 %. Sur les deux années réunies, la composition donne $(1 - 0{,}1944)(1 + 0{,}2423) - 1 \approx 0{,}0008$, soit une variation de 0,08 % seulement : une hausse de près d'un quart a tout juste effacé une baisse de moins d'un cinquième, comme le prévoit la propriété de la hausse qui efface une baisse.

La crise financière de 2007-2009 donne un exemple plus brutal. Le S&P 500 a atteint un plus haut de clôture de 1 565,15 points le 2007-10-09, puis un plus bas de clôture de 676,53 points le 2009-03-09. Sa baisse vaut $\dfrac{676{,}53}{1\,565{,}15} - 1 \approx -0{,}5678$, soit -56,78 %. Le point de contrôle ci-dessous te demande quelle hausse il fallait ensuite pour revenir au plus haut.

Ces chiffres décrivent le passé d'un indice ; ils ne disent rien des années à venir.
:::

:::point id=P3 type=nombre reponse="131.35" tolerance="0.005" unite="%"
Données réelles ci-dessus : de combien, en %, le S&P 500 devait-il monter depuis sa clôture du 2009-03-09 pour retrouver sa clôture du 2007-10-09 ? Calcule à partir des deux niveaux de l'indice, puis arrondis au centième.
:::

Sur des rendements journaliers, la différence entre addition et composition est faible, mais elle ne disparaît pas. Le programme suivant lit les 251 cours de clôture ajustés de SPY du fichier `spy_2025.csv`, calcule le rendement de chaque séance, puis compare la somme des rendements à leur composition. C'est un aperçu de ce que tu apprendras dans le cours de Python : lis-le ligne par ligne sans chercher à l'écrire seul. La ligne `cours = [float(ligne['SPY']) for ligne in lignes]` construit la liste des cours en convertissant chaque texte du fichier en nombre. Les éléments d'une liste sont numérotés à partir de $0$ : `cours[0]` est le premier cours, `cours[i - 1]` le cours qui précède `cours[i]`, et `len(cours)` le nombre de cours. La boucle `for i in range(1, len(cours))` donne à `i` les valeurs $1, 2, \dots, 250$ : chaque séance sauf la première, qui n'a pas de veille. `rendements.append(...)` ajoute un élément à la fin de la liste ; `sum` additionne les éléments d'une liste. Le dernier calcul compare directement le dernier cours au premier : la propriété de composition prévoit qu'il donne le même résultat que le produit des rendements bruts.

:::python
```python
import csv

# Cours de clôture ajustés de SPY, du 2024-12-31 au 2025-12-31 (fichier gelé)
with open('spy_2025.csv', encoding='utf-8', newline='') as fichier:
    lignes = list(csv.DictReader(fichier))
cours = [float(ligne['SPY']) for ligne in lignes]

# Rendement simple de chaque séance : cours du jour / cours de la veille - 1
rendements = []
for i in range(1, len(cours)):
    rendements.append(cours[i] / cours[i - 1] - 1)

# Composition : on multiplie les coefficients (1 + r) de toutes les séances
produit = 1
for r in rendements:
    produit = produit * (1 + r)

print(f"Nombre de rendements : {len(rendements)}")
print(f"Somme des rendements : {sum(rendements) * 100:.2f} %")
print(f"Rendements composés : {(produit - 1) * 100:.2f} %")
print(f"Premier et dernier cours : {(cours[-1] / cours[0] - 1) * 100:.2f} %")
```
```sortie
Nombre de rendements : 250
Somme des rendements : 18.17 %
Rendements composés : 17.72 %
Premier et dernier cours : 17.72 %
```
:::

:::finance faits="spy_2025_nb_rendements,spy_2025_somme_rendements_pct,spy_var_2025_pct"
En 2025, les 250 rendements journaliers de SPY, calculés sur les cours ajustés du 2024-12-31 au 2025-12-31, ont une somme de 18,17 %, alors que la variation réelle sur l'année, obtenue en les composant, est de 17,72 %. Pour l'investisseur, seul le second chiffre compte : c'est la variation de la valeur de son placement, en dollars. L'écart, près d'un demi-point, vient des termes croisés, les produits de rendements comme $r_1 r_2$, que l'addition oublie ; il grandit quand les rendements sont dispersés, comme le montre la section suivante.
:::

## Annualiser un rendement {#S3}

Un fonds annonce $12\,\%$ en trois ans, un autre $5\,\%$ en un an (exemple fictif) : lequel a le mieux fait ? Pour comparer des performances obtenues sur des durées différentes, on les ramène à une durée commune, l'année. On cherche le taux annuel constant qui, composé sur toute la durée, aurait produit le même rendement total.

:::definition id=def-taux-annuel titre="Taux annuel moyen (rendement annualisé)"
Si un placement a le rendement total $R$ sur une durée de $T$ années ($T > 0$, pas forcément entier), son **taux annuel moyen** (annualized return, ou compound annual growth rate, CAGR) est le taux $r_a$ tel que $(1 + r_a)^T = 1 + R$, c'est-à-dire
$$r_a = (1 + R)^{1/T} - 1.$$
:::

La formule vient de la composition : $T$ années au même taux $r_a$ donnent le rendement brut $(1 + r_a)^T$, que l'on égale au rendement brut réel $1 + R$, puis on prend la racine $T$-ième, ce qui est possible car $1 + R > 0$. Quand $T$ n'est pas entier, par exemple $T = 1{,}5$ pour dix-huit mois, la puissance $(1 + R)^{1/T}$ se calcule de la même façon à la calculatrice ; sa définition rigoureuse viendra avec l'exponentielle et le logarithme.

Le même raisonnement convertit des rendements entre périodes de longueurs différentes, à condition de composer et non de multiplier par le nombre de périodes :

- un rendement mensuel $r_m$ répété douze mois donne le rendement annuel $(1 + r_m)^{12} - 1$ ;
- un taux annuel $r_a$ correspond au rendement mensuel constant $(1 + r_a)^{1/12} - 1$.

Retour à la question du début. Le premier fonds a le rendement $R = 0{,}12$ sur $T = 3$ ans, donc $r_a = 1{,}12^{1/3} - 1 \approx 0{,}0385$, soit environ $3{,}85\,\%$ par an : moins que les $5\,\%$ du second fonds. Diviser $12\,\%$ par $3$ aurait donné $4\,\%$ par an : la conclusion ne change pas ici, mais ce taux est faux, car il ignore la composition.

:::propriete id=prop-moyennes titre="Le taux annuel moyen ne dépasse pas la moyenne des rendements"
Soit deux rendements annuels successifs $r_1 > -1$ et $r_2 > -1$, et $r_a$ le taux annuel moyen sur ces deux ans. Alors
$$r_a \leq \dfrac{r_1 + r_2}{2},$$
avec égalité seulement si $r_1 = r_2$.
:::

:::demonstration de=prop-moyennes
**Idée.** On compare les carrés des deux nombres positifs $1 + r_a$ et $1 + \dfrac{r_1 + r_2}{2}$ : leur différence est un carré divisé par $4$, donc elle est positive ou nulle.

1. Pose $a = 1 + r_1$ et $b = 1 + r_2$ : ce sont deux nombres strictement positifs. Par composition et par définition du taux annuel moyen, $(1 + r_a)^2 = ab$, avec $1 + r_a > 0$.
2. La moyenne des rendements s'écrit $1 + \dfrac{r_1 + r_2}{2} = \dfrac{2 + r_1 + r_2}{2} = \dfrac{a + b}{2}$.
3. On calcule la différence des carrés avec l'identité remarquable $(a + b)^2 = a^2 + 2ab + b^2$ :
$$\left(\dfrac{a + b}{2}\right)^2 - ab = \dfrac{a^2 + 2ab + b^2 - 4ab}{4} = \dfrac{a^2 - 2ab + b^2}{4} = \dfrac{(a - b)^2}{4} \geq 0.$$
4. Donc $(1 + r_a)^2 \leq \left(\dfrac{a + b}{2}\right)^2$. Les deux nombres $1 + r_a$ et $\dfrac{a + b}{2}$ sont positifs, et pour des nombres positifs les carrés sont rangés dans le même ordre que les nombres : $1 + r_a \leq \dfrac{a + b}{2} = 1 + \dfrac{r_1 + r_2}{2}$. On retranche $1$.
5. Il y a égalité si et seulement si $(a - b)^2 = 0$, c'est-à-dire $a = b$, soit $r_1 = r_2$.
:::

Ce résultat se généralise à $n$ années, ce que l'on admet ici : le taux annuel moyen est toujours inférieur ou égal à la moyenne arithmétique des rendements annuels, avec égalité seulement si tous les rendements sont égaux, et l'écart est en général d'autant plus grand que les rendements sont dispersés. Une moyenne de rendements annoncée sans précision surestime donc la croissance réelle d'un placement dont les rendements varient beaucoup. Exemple fictif : $+50\,\%$ puis $-50\,\%$ font une moyenne arithmétique de $0\,\%$, mais le rendement brut vaut $1{,}5 \times 0{,}5 = 0{,}75$ : le placement a perdu un quart de sa valeur.

:::exemple titre="Annualiser trois performances"
Exemple fictif. (1) Un fonds a gagné $12{,}36\,\%$ en deux ans : quel est son taux annuel moyen ? (2) Un placement a gagné $3\,\%$ en six mois : quel serait son rendement sur un an au même rythme ? (3) Un placement rapporte $0{,}8\,\%$ par mois : quel est son rendement sur un an ? Arrondis au centième de %.

--- solution ---

1. $R = 0{,}1236$ et $T = 2$ : $r_a = (1{,}1236)^{1/2} - 1 = \sqrt{1{,}1236} - 1 = 1{,}06 - 1 = 0{,}06$, soit $6\,\%$ par an. Contrôle : $1{,}06^2 = 1{,}1236$. Diviser $12{,}36$ par $2$ aurait donné $6{,}18\,\%$, trop élevé.
2. $T = 0{,}5$ année, donc $\dfrac{1}{T} = 2$ : $r_a = 1{,}03^{2} - 1 = 1{,}0609 - 1 = 0{,}0609$, soit $6{,}09\,\%$ par an, et non $6\,\%$, car le gain du premier semestre rapporterait à son tour pendant le second.
3. Douze mois à $0{,}8\,\%$ : $1{,}008^{12} - 1 \approx 1{,}1003 - 1 = 0{,}1003$, soit environ $10{,}03\,\%$, plus que $12 \times 0{,}8 = 9{,}6\,\%$.
:::

:::attention
Annualiser une performance obtenue sur une courte période produit des chiffres spectaculaires et trompeurs : un gain de $10\,\%$ en un mois exceptionnel devient plus de $200\,\%$ « par an », ce que rien ne garantit. Annualise pour comparer des durées différentes, jamais pour prédire.
:::

:::point id=P4 type=nombre reponse="12.62" tolerance="0.005" unite="%"
Exemple fictif : un placement gagne 2 % par mois pendant six mois. Quel est son rendement sur les six mois, en %, arrondi au centième ?
:::

:::finance faits="spy_cours_2015_12_31,spy_cours_2025_12_31,spy_cagr_2015_2025_pct"
Le cours ajusté de SPY, qui suppose les dividendes réinvestis, valait 172,32 USD le 2015-12-31 et 680,06 USD le 2025-12-31. Le rendement brut sur ces $T = 10$ ans est $\dfrac{680{,}06}{172{,}32}$, et le taux annuel moyen vaut
$$r_a = \left(\dfrac{680{,}06}{172{,}32}\right)^{1/10} - 1 \approx 0{,}1472,$$
soit 14,72 % par an, en dollars et dividendes réinvestis. Ce taux ne dit pas que chaque année a rapporté 14,72 % : il résume dix années très différentes, dont certaines en perte. D'après la propriété précédente, généralisée à dix ans comme indiqué plus haut, la moyenne arithmétique des dix rendements annuels est plus élevée que ce taux, puisque ces rendements ne sont pas tous égaux. Il décrit le passé et ne prédit rien.
:::

## La base 100 et la lecture d'un graphique {#S4}

Pour comparer l'évolution de plusieurs actifs, tracer leurs prix sur un même graphique ne sert à rien : un indice qui vaut plusieurs milliers de points écraserait un fonds dont la part vaut quelques centaines d'euros. On ramène donc toutes les séries au même point de départ, $100$.

:::definition id=def-base-100 titre="Série en base 100"
Pour une série de valeurs $V_0, V_1, \dots, V_n$ relevées à des dates successives (cours, niveaux d'indice, valeurs d'un portefeuille), la série **en base 100** à la date $0$ est
$$B_t = 100 \times \dfrac{V_t}{V_0}, \quad t = 0, 1, \dots, n.$$
La date $0$ est la date de base, où la série vaut $100$. Comme $\dfrac{B_t}{100} = \dfrac{V_t}{V_0}$ est le rendement brut depuis la date de base, $B_t - 100$ est le rendement cumulé depuis cette date, en %.
:::

Si la série $V$ est faite de cours ajustés, la base 100 suit le rendement total ; si c'est un indice de prix, elle ne suit que le rendement de prix. Un graphique en base 100 ne vaut que par ce que mesurent les séries qu'il compare.

:::propriete id=prop-base-100 titre="Rendement entre deux dates d'une série en base 100"
Pour deux dates $u$ et $t$ d'une série en base 100, le rendement de l'actif entre $u$ et $t$ vaut
$$\dfrac{B_t}{B_u} - 1.$$
Il ne dépend pas de la date choisie comme base.
:::

:::demonstration de=prop-base-100
**Idée.** Toutes les valeurs de la base 100 sont multipliées par le même nombre $\dfrac{100}{V_0}$ ; ce facteur commun disparaît dans un rapport.

1. Par définition, $B_t = \dfrac{100}{V_0} \times V_t$ et $B_u = \dfrac{100}{V_0} \times V_u$.
2. Dans le rapport, on simplifie par $\dfrac{100}{V_0} \neq 0$ : $\dfrac{B_t}{B_u} = \dfrac{V_t}{V_u}$.
3. Donc $\dfrac{B_t}{B_u} - 1 = \dfrac{V_t}{V_u} - 1$, qui est par définition le rendement simple entre $u$ et $t$.
4. Changer de date de base revient à multiplier toutes les valeurs par un autre nombre non nul, qui disparaît de la même façon : le rendement entre $u$ et $t$ ne change pas.
:::

:::methode titre="Lire un graphique en base 100"
1. Repère la date de base : c'est la date où toutes les courbes valent $100$.
2. Le rendement cumulé depuis la date de base se lit directement : une courbe à $130$ a gagné $30\,\%$, une courbe à $85$ a perdu $15\,\%$.
3. Entre deux dates quelconques, calcule le rapport $\dfrac{B_t}{B_u} - 1$, jamais la différence $B_t - B_u$.
4. À une même date, la courbe la plus haute est celle de l'actif qui a le plus progressé depuis la date de base, et seulement depuis cette date.
5. Vérifie ce que mesure chaque série : prix seuls ou dividendes réinvestis, et dans quelle devise.
:::

:::exemple titre="Construire et lire une base 100"
Exemple fictif. Le tableau donne, en fin d'année, la valeur d'une part d'un fonds A, en euros, et le niveau d'un indice B, en points.

| Fin d'année | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Fonds A (EUR) | 250 | 275 | 220 | 264 | 297 |
| Indice B (points) | 4 000 | 4 600 | 4 140 | 4 554 | 5 200 |

1. Exprime les deux séries en base 100 à la fin de l'année 0.
2. Lequel a le plus progressé sur les quatre ans ?
3. Calcule le rendement de A entre la fin de l'année 2 et la fin de l'année 4, puis le rendement de B pendant l'année 2.

--- solution ---

1. On divise chaque valeur par la valeur de l'année 0, puis on multiplie par $100$. Pour A : $100 \times \dfrac{275}{250} = 110$, puis $88$ ; $105{,}6$ ; $118{,}8$. Pour B : $100 \times \dfrac{4\,600}{4\,000} = 115$, puis $103{,}5$ ; $113{,}85$ ; $130$.

| Fin d'année | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| A en base 100 | 100 | 110 | 88 | 105,6 | 118,8 |
| B en base 100 | 100 | 115 | 103,5 | 113,85 | 130 |

2. À la fin de l'année 4, B vaut $130$ et A $118{,}8$ : B a gagné $30\,\%$ et A $18{,}8\,\%$ depuis la date de base. B a le plus progressé, alors qu'on ne pouvait pas comparer directement 297 EUR et 5 200 points.
3. Rendement de A entre les années 2 et 4 : $\dfrac{118{,}8}{88} - 1 = 1{,}35 - 1 = 0{,}35$, soit $35\,\%$. La différence $118{,}8 - 88 = 30{,}8$ n'est pas un rendement. Rendement de B pendant l'année 2 : $\dfrac{103{,}5}{115} - 1 = 0{,}9 - 1 = -0{,}10$, soit $-10\,\%$, et non $-11{,}5\,\%$. Contrôle sur les valeurs d'origine : $\dfrac{297}{220} = 1{,}35$ et $\dfrac{4\,140}{4\,600} = 0{,}9$.
:::

Voici le graphique des deux séries en base 100 de l'exemple. L'axe vertical est gradué en points de base 100, de 5 en 5 ; chaque lettre est placée sur la graduation la plus proche de sa valeur ; l'astérisque marque le point de départ commun.

```text
 130 |                                B
 125 |
 120 |                                A
 115 |           B             B
 110 |           A
 105 |                  B      A
 100 |    *
  95 |
  90 |                  A
  85 |
     +----+------+------+------+------+---
        an 0   an 1   an 2   an 3   an 4
```

Sur un tel graphique, à axe vertical régulier, une même hausse en % paraît plus haute quand elle part d'un niveau élevé : passer de $100$ à $110$ et de $200$ à $220$ sont deux hausses de $10\,\%$, mais la seconde occupe deux fois plus de hauteur. Sur de longues périodes, les graphiques professionnels utilisent souvent une échelle logarithmique, où des variations égales en % ont la même hauteur ; tu la comprendras après le chapitre sur les logarithmes.

:::point id=P5 type=nombre reponse="-10" unite="%"
Exemple fictif : sur un graphique en base 100, un fonds vaut 140 au 30 juin et 126 au 31 décembre. Quel est son rendement sur le second semestre, en % ?
:::

Le programme suivant refait l'exemple : il construit les deux séries en base 100, puis compare le rendement de A entre les années 2 et 4 à la différence des deux valeurs. Dans `f"{base_a[annee]:6.2f}"`, le format `6.2f` affiche le nombre avec deux décimales sur six caractères, ce qui aligne les colonnes.

:::python
```python
# Exemple fictif : fonds A (EUR par part) et indice B (points), en fin d'année
fonds_a = [250, 275, 220, 264, 297]
indice_b = [4000, 4600, 4140, 4554, 5200]

base_a = [100 * valeur / fonds_a[0] for valeur in fonds_a]
base_b = [100 * valeur / indice_b[0] for valeur in indice_b]

for annee in range(len(fonds_a)):
    print(f"Année {annee} : A = {base_a[annee]:6.2f}   B = {base_b[annee]:6.2f}")

rendement = base_a[4] / base_a[2] - 1
print(f"Rendement de A de l'année 2 à l'année 4 : {rendement * 100:.2f} %")
print(f"Écart en points de base 100 (ce n'est pas un rendement) : {base_a[4] - base_a[2]:.2f}")
```
```sortie
Année 0 : A = 100.00   B = 100.00
Année 1 : A = 110.00   B = 115.00
Année 2 : A =  88.00   B = 103.50
Année 3 : A = 105.60   B = 113.85
Année 4 : A = 118.80   B = 130.00
Rendement de A de l'année 2 à l'année 4 : 35.00 %
Écart en points de base 100 (ce n'est pas un rendement) : 30.80
```
:::

## L'effet de la devise {#S5}

Un investisseur dont la monnaie est l'euro qui achète un ETF coté en dollars, comme SPY, fait en réalité deux placements : il achète des dollars avec ses euros, puis l'ETF avec ses dollars. À la revente, il reconvertit ses dollars en euros. Son rendement dépend donc du rendement de l'ETF en dollars et de l'évolution du dollar face à l'euro.

Rappel : le cours EUR/USD, noté $S$, est le nombre de dollars pour un euro. Un montant de $V$ dollars vaut donc $\dfrac{V}{S}$ euros : si $S = 1{,}25$, alors $100$ dollars valent $\dfrac{100}{1{,}25} = 80$ euros (exemple fictif). Quand $S$ monte, l'euro s'apprécie et chaque dollar vaut moins d'euros.

:::propriete id=prop-devise titre="Rendement en euros d'un actif coté en dollars"
Note $r_{\text{USD}}$ le rendement d'un actif en dollars sur une période, $S_0$ et $S_1$ le cours EUR/USD au début et à la fin de la période, et $s = \dfrac{S_1}{S_0} - 1$ la variation de ce cours. Le rendement $r_{\text{EUR}}$ du même placement pour un investisseur en euros vérifie
$$1 + r_{\text{EUR}} = \dfrac{1 + r_{\text{USD}}}{1 + s}, \quad \text{donc} \quad r_{\text{EUR}} = \dfrac{1 + r_{\text{USD}}}{1 + s} - 1.$$
:::

:::demonstration de=prop-devise
**Idée.** On exprime la valeur du placement en euros au début et à la fin, puis on applique la définition du rendement : le rapport des valeurs en euros se sépare en un rapport des valeurs en dollars et un rapport des cours de change.

1. Note $V_0$ et $V_1$ la valeur du placement en dollars au début et à la fin, revenus réinvestis compris : $V_1 = V_0 (1 + r_{\text{USD}})$.
2. En euros, le placement vaut $\dfrac{V_0}{S_0}$ au début et $\dfrac{V_1}{S_1}$ à la fin.
3. Par définition du rendement brut en euros : $1 + r_{\text{EUR}} = \dfrac{V_1 / S_1}{V_0 / S_0} = \dfrac{V_1}{V_0} \times \dfrac{S_0}{S_1}$.
4. Or $\dfrac{V_1}{V_0} = 1 + r_{\text{USD}}$ et $\dfrac{S_1}{S_0} = 1 + s$, donc $\dfrac{S_0}{S_1} = \dfrac{1}{1 + s}$. On obtient $1 + r_{\text{EUR}} = \dfrac{1 + r_{\text{USD}}}{1 + s}$.
:::

Interprétation. Si l'euro monte face au dollar ($s > 0$), le rendement en euros est inférieur au rendement en dollars : les dollars rapatriés valent moins d'euros. Si l'euro baisse ($s < 0$), la devise ajoute un gain. Le nombre $\dfrac{S_0}{S_1} - 1$ est la variation du dollar mesurée en euros, et la formule s'écrit aussi $1 + r_{\text{EUR}} = (1 + r_{\text{USD}}) \times \dfrac{S_0}{S_1}$ : c'est une nouvelle composition, celle du rendement de l'actif en dollars et du rendement du dollar en euros. On lit souvent l'approximation $r_{\text{EUR}} \approx r_{\text{USD}} - s$ ; elle n'est acceptable que si les deux variations sont petites. Dès que l'une d'elles dépasse quelques %, utilise la formule exacte.

:::exemple titre="Un ETF en dollars pour un investisseur en euros"
Exemple fictif. Tu places 10 000 EUR dans un ETF coté en dollars quand le cours EUR/USD vaut 1,25. Un an plus tard, l'ETF a gagné $10\,\%$ en dollars et le cours EUR/USD vaut 1,10. Calcule ton rendement en euros, en %, de deux façons.

--- solution ---

**Par les montants.**

1. Conversion au départ, au cours de 1,25 dollar pour un euro : $10\,000 \times 1{,}25 = 12\,500$ USD.
2. Après un an, l'ETF a gagné $10\,\%$, donc on multiplie par le rendement brut $1{,}10$ : $12\,500 \times 1{,}10 = 13\,750$ USD.
3. Conversion à l'arrivée, au nouveau cours de 1,10 dollar pour un euro : $\dfrac{13\,750}{1{,}10} = 12\,500$ EUR. Les deux nombres $1{,}10$ des étapes 2 et 3 sont égaux par hasard : le premier est un rendement brut, le second un cours de change.
4. Rendement en euros : $\dfrac{12\,500}{10\,000} - 1 = 0{,}25$, soit $25\,\%$.

**Par la formule.** $s = \dfrac{1{,}10}{1{,}25} - 1 = 0{,}88 - 1 = -0{,}12$ : l'euro a perdu $12\,\%$ face au dollar. Donc $r_{\text{EUR}} = \dfrac{1{,}10}{0{,}88} - 1 = 1{,}25 - 1 = 0{,}25$, soit $25\,\%$.

La baisse de l'euro a ajouté un gain : chaque dollar rapatrié vaut plus d'euros. L'approximation $r_{\text{USD}} - s = 10\,\% + 12\,\% = 22\,\%$ sous-estime nettement le résultat.
:::

:::point id=P6 type=nombre reponse="1.76" tolerance="0.005" unite="%"
Exemple fictif : un fonds coté en dollars gagne $6$ % dans cette monnaie sur un an, pendant que le cours EUR/USD passe de $1{,}20$ à $1{,}25$. Quel est son rendement pour toi, qui comptes en euros ? Réponds en %, arrondi au centième.
:::

:::finance faits="spy_cours_2024_12_31,spy_cours_2025_12_31,spy_var_2025_pct,eurusd_fin_2024,eurusd_fin_2025,eurusd_var_2025_pct,spy_var_2025_eur_pct"
En 2025, le cours ajusté de SPY est passé de 577,70 USD le 2024-12-31 à 680,06 USD le 2025-12-31 : un rendement total de 17,72 % en dollars. Sur la même période, le cours EUR/USD est passé de 1,0406 à 1,1747, une hausse de l'euro de 12,89 %. Pour un investisseur en euros, la formule donne
$$r_{\text{EUR}} = \dfrac{1 + 0{,}1772}{1 + 0{,}1289} - 1 \approx 0{,}0428,$$
soit 4,28 % seulement. La hausse de l'euro a absorbé l'essentiel du gain. Un investisseur peut neutraliser une grande partie de ce risque par une couverture de change (currency hedging), qui a un coût ; c'est un sujet des modules de gestion de portefeuille. Ces chiffres décrivent l'année 2025 et ne prédisent rien.
:::

Le programme suivant refait le calcul à partir des fichiers gelés `spy_fin_annee.csv` et `eurusd_fin_annee.csv`, qui contiennent une ligne par fin d'année ; `spy[-2]` et `spy[-1]` désignent les deux dernières lignes, et l'écriture `p0, p1 = a, b` donne leurs valeurs à deux variables en une seule ligne. La dernière ligne vérifie le résultat par une autre voie : elle convertit en euros la valeur d'une part au début et à la fin, puis calcule directement le rendement.

:::python
```python
import csv

with open('spy_fin_annee.csv', encoding='utf-8', newline='') as fichier:
    spy = list(csv.DictReader(fichier))
with open('eurusd_fin_annee.csv', encoding='utf-8', newline='') as fichier:
    eurusd = list(csv.DictReader(fichier))

# Les deux dernières lignes de chaque fichier : fins d'année 2024 et 2025
print(f"Dates : {spy[-2]['date']} et {spy[-1]['date']}")
p0, p1 = float(spy[-2]['SPY']), float(spy[-1]['SPY'])
s0, s1 = float(eurusd[-2]['EURUSD']), float(eurusd[-1]['EURUSD'])

r_usd = p1 / p0 - 1
s = s1 / s0 - 1
r_eur = (1 + r_usd) / (1 + s) - 1
print(f"Rendement en dollars : {r_usd * 100:.2f} %")
print(f"Variation du cours EUR/USD : {s * 100:.2f} %")
print(f"Rendement en euros : {r_eur * 100:.2f} %")

# Contrôle : valeur d'une part en euros = cours en dollars / cours EUR/USD
print(f"Contrôle : {((p1 / s1) / (p0 / s0) - 1) * 100:.2f} %")
```
```sortie
Dates : 2024-12-31 et 2025-12-31
Rendement en dollars : 17.72 %
Variation du cours EUR/USD : 12.89 %
Rendement en euros : 4.28 %
Contrôle : 4.28 %
```
:::

## Moyenne et écart-type d'une série de rendements {#S6}

Une série de rendements, par exemple les rendements journaliers d'une action sur un an, pose deux questions : quel est le rendement typique, et de combien les rendements s'en écartent-ils ? La première question mène à la moyenne, la seconde à l'écart-type, la mesure de risque la plus utilisée en finance.

**Notation** (le symbole $\sum$ a déjà servi pour le prix moyen d'exécution d'un ordre). Pour une série $r_1, r_2, \dots, r_n$, on écrit $\displaystyle\sum_{i=1}^{n} r_i$ (lire « somme des $r_i$ pour $i$ allant de $1$ à $n$ ») à la place de $r_1 + r_2 + \dots + r_n$. La lettre $i$ est un compteur : elle prend successivement les valeurs $1, 2, \dots, n$. Par exemple, $\displaystyle\sum_{i=1}^{3} i^2 = 1 + 4 + 9 = 14$.

:::definition id=def-moyenne titre="Moyenne d'une série de rendements"
La **moyenne** (arithmétique) de $n$ rendements $r_1, \dots, r_n$ est
$$\bar r = \dfrac{1}{n} \sum_{i=1}^{n} r_i = \dfrac{r_1 + r_2 + \dots + r_n}{n}.$$
Le nombre $r_i - \bar r$ s'appelle l'**écart à la moyenne** du rendement numéro $i$.
:::

:::propriete id=prop-somme-ecarts titre="Les écarts à la moyenne se compensent"
Pour toute série de $n$ rendements de moyenne $\bar r$ :
$$\sum_{i=1}^{n} (r_i - \bar r) = 0.$$
:::

:::demonstration de=prop-somme-ecarts
**Idée.** On sépare la somme en deux : la somme des rendements, puis $n$ fois la moyenne. Par définition de la moyenne, ces deux quantités sont égales.

1. $\displaystyle\sum_{i=1}^{n} (r_i - \bar r) = (r_1 - \bar r) + (r_2 - \bar r) + \dots + (r_n - \bar r)$.
2. On regroupe les rendements d'un côté et les $n$ termes $-\bar r$ de l'autre : la somme vaut $(r_1 + r_2 + \dots + r_n) - n \bar r$.
3. Par définition de la moyenne, $r_1 + r_2 + \dots + r_n = n \bar r$ (on multiplie les deux membres de la définition par $n$).
4. La somme vaut donc $n \bar r - n \bar r = 0$.
:::

Conséquence : la moyenne des écarts est toujours nulle et ne peut pas mesurer la dispersion, puisque les écarts positifs et négatifs se compensent. On élève donc les écarts au carré, ce qui les rend tous positifs ou nuls.

:::definition id=def-ecart-type titre="Variance et écart-type empiriques"
Pour une série de $n \geq 2$ rendements de moyenne $\bar r$, la **variance empirique** (sample variance) et l'**écart-type empirique** (sample standard deviation) sont
$$s^2 = \dfrac{1}{n - 1} \sum_{i=1}^{n} (r_i - \bar r)^2, \qquad s = \sqrt{s^2}.$$
On divise par $n - 1$, et non par $n$. L'écart-type s'exprime dans la même unité que les rendements : en % si les rendements sont en %. En finance, l'écart-type des rendements s'appelle la **volatilité** (volatility).
:::

Attention à la notation : à partir d'ici, $s$ désigne l'écart-type empirique, la notation habituelle en statistique. Il n'a rien à voir avec la variation $s$ du cours EUR/USD de la section *L'effet de la devise*, ni avec la fourchette $s = a - b$ d'un carnet d'ordres ; le contexte dit toujours de laquelle il s'agit.

Pourquoi $n - 1$ ? La propriété suivante donne la clé.

:::propriete id=prop-moyenne-minimise titre="La moyenne minimise la somme des carrés des écarts"
Pour tout nombre $a$ :
$$\sum_{i=1}^{n} (r_i - a)^2 = \sum_{i=1}^{n} (r_i - \bar r)^2 + n (\bar r - a)^2.$$
En particulier, la somme des carrés des écarts à $a$ est la plus petite possible quand $a = \bar r$.
:::

:::demonstration de=prop-moyenne-minimise
**Idée.** On fait apparaître $\bar r$ dans chaque écart en écrivant $r_i - a = (r_i - \bar r) + (\bar r - a)$, on développe le carré, et le terme du milieu disparaît grâce à la propriété précédente.

1. Pour chaque $i$, avec l'identité $(x + y)^2 = x^2 + 2xy + y^2$ appliquée à $x = r_i - \bar r$ et $y = \bar r - a$ :
$$(r_i - a)^2 = (r_i - \bar r)^2 + 2 (r_i - \bar r)(\bar r - a) + (\bar r - a)^2.$$
2. On additionne ces $n$ égalités. La somme des derniers termes vaut $n (\bar r - a)^2$, car ce sont $n$ termes égaux.
3. Dans la somme des termes du milieu, le facteur $2(\bar r - a)$ est le même pour tous les $i$ ; on le met en facteur : $2(\bar r - a) \displaystyle\sum_{i=1}^{n} (r_i - \bar r) = 2(\bar r - a) \times 0 = 0$, d'après la propriété des écarts qui se compensent.
4. Il reste $\displaystyle\sum_{i=1}^{n} (r_i - a)^2 = \sum_{i=1}^{n} (r_i - \bar r)^2 + n (\bar r - a)^2$.
5. Comme $n (\bar r - a)^2 \geq 0$, avec égalité seulement si $a = \bar r$, la somme est la plus petite pour $a = \bar r$.
:::

Le rendement moyen « vrai » d'un actif, celui qu'on observerait sur une infinité de périodes, est inconnu ; en probabilités, il s'appelle l'espérance. On ne connaît que $\bar r$, calculée sur les mêmes données que les écarts. D'après la propriété, la somme des carrés des écarts à $\bar r$ est plus petite que la somme des carrés des écarts à la vraie moyenne, sauf si les deux moyennes coïncident : diviser cette somme par $n$ sous-estimerait donc la dispersion. On admet ici, et tu le démontreras en probabilités, que pour des rendements indépendants et de même loi, diviser par $n - 1$ corrige exactement, en moyenne, le biais de la variance. Autre façon de le voir : les $n$ écarts ont une somme nulle, donc seuls $n - 1$ d'entre eux sont libres, le dernier se déduisant des autres. Avec $250$ rendements, la différence entre les deux divisions est minime ; avec $4$ ou $5$ rendements, elle est importante.

:::methode titre="Calculer un écart-type à la main"
1. Calcule la moyenne $\bar r$.
2. Calcule chaque écart $r_i - \bar r$, et vérifie que leur somme est nulle.
3. Élève chaque écart au carré, puis additionne les carrés.
4. Divise cette somme par $n - 1$ : c'est la variance $s^2$.
5. Prends la racine carrée : c'est l'écart-type $s$, dans l'unité des rendements.
:::

:::exemple titre="Moyenne et écart-type de cinq rendements mensuels"
Exemple fictif. Un fonds a eu les rendements mensuels suivants, en % : $3$ ; $-2$ ; $4$ ; $1$ ; $-1$. Calcule leur moyenne et leur écart-type empirique, en %, arrondi au centième.

--- solution ---

1. Moyenne : $\bar r = \dfrac{3 + (-2) + 4 + 1 + (-1)}{5} = \dfrac{5}{5} = 1$, soit $1\,\%$ par mois.
2. Écarts, carrés des écarts :

| $r_i$ (%) | $3$ | $-2$ | $4$ | $1$ | $-1$ |
|---|---|---|---|---|---|
| $r_i - \bar r$ | $2$ | $-3$ | $3$ | $0$ | $-2$ |
| $(r_i - \bar r)^2$ | $4$ | $9$ | $9$ | $0$ | $4$ |

La somme des écarts vaut $2 - 3 + 3 + 0 - 2 = 0$, comme prévu. La somme des carrés vaut $4 + 9 + 9 + 0 + 4 = 26$.

3. Variance : $s^2 = \dfrac{26}{5 - 1} = 6{,}5$, en $\%^2$.
4. Écart-type : $s = \sqrt{6{,}5} \approx 2{,}55$, soit $2{,}55\,\%$ par mois.

Avec une division par $n = 5$, on aurait trouvé $\sqrt{5{,}2} \approx 2{,}28\,\%$ : sur cinq valeurs seulement, l'écart est important. Lecture : un mois typique s'écarte de la moyenne d'environ $2{,}5$ points, soit plus de deux fois le rendement moyen lui-même.
:::

:::point id=P7 type=nombre reponse="4" unite="%"
Exemple fictif : trois rendements mensuels valent $-1$ %, $3$ % et $7$ %. Quel est leur écart-type empirique, avec division par $n - 1$, en % ?
:::

L'écart-type dépend de la période des rendements : celui de rendements journaliers n'est pas comparable à celui de rendements mensuels. Pour comparer, on l'annualise.

:::definition id=def-volatilite titre="Volatilité annualisée"
Si $s$ est l'écart-type empirique de rendements journaliers, la **volatilité annualisée** est $\sigma_a = s \sqrt{252}$, où $252$ est le nombre conventionnel de séances de bourse dans une année. Pour des rendements mensuels, $\sigma_a = s \sqrt{12}$.
:::

Le facteur $\sqrt{252}$, et non $252$, vient d'un modèle. Le rendement annuel se compose à partir des rendements journaliers, mais ceux-ci sont petits, et la section *Composer des rendements successifs* a montré que leur somme donne alors une valeur approchée du résultat composé. Or, si les rendements de séances différentes sont indépendants et de même loi, l'écart-type d'une somme de $T$ rendements est $\sqrt{T}$ fois celui d'un seul rendement. Tu le démontreras en probabilités ; ici, c'est une convention de calcul. Quand les rendements de séances successives ne sont pas indépendants, par exemple pendant une crise, la règle n'est qu'une approximation.

:::finance faits="spy_2025_nb_rendements,spy_2025_moyenne_pct,spy_2025_ecart_type_pct,spy_2025_vol_annualisee_pct,spy_2025_min_pct,spy_2025_max_pct"
Les 251 cours ajustés de SPY du 2024-12-31 au 2025-12-31 donnent 250 rendements journaliers. Leur moyenne vaut 0,0727 % par séance et leur écart-type empirique, avec division par $n - 1$, 1,2275 % par séance. La volatilité annualisée vaut $1{,}2275 \times \sqrt{252} \approx 19{,}49$, soit 19,49 %.

Compare les deux premiers chiffres : l'écart-type d'une séance est plus de seize fois plus grand que le rendement moyen. Au jour le jour, le bruit domine la tendance ; c'est une des raisons pour lesquelles il est si difficile de prévoir les marchés à court terme, et une leçon centrale pour un futur chercheur quantitatif. L'écart-type décrit des écarts typiques, pas les extrêmes : en 2025, le plus faible rendement journalier a été de -5,85 %, le 2025-04-04, et le plus fort de +10,50 %, le 2025-04-09, des écarts à la moyenne de plusieurs écarts-types. Ces chiffres décrivent une année passée et ne prédisent rien.
:::

Le programme suivant recalcule ces statistiques avec le module `statistics` de la bibliothèque standard. `statistics.mean` calcule la moyenne et `statistics.stdev` l'écart-type empirique avec division par $n - 1$ ; la fonction `statistics.pstdev`, qui divise par $n$, ne convient pas ici. La ligne `[cours[i] / cours[i - 1] - 1 for i in range(1, len(cours))]` est une liste en compréhension : elle construit la même liste que la boucle de la section *Composer des rendements successifs*, en une seule ligne. `rendements.index(min(rendements))` donne la position du plus petit rendement, et la date correspondante est celle de la ligne suivante du fichier, car le premier cours n'a pas de rendement.

:::python
```python
import csv
import statistics

with open('spy_2025.csv', encoding='utf-8', newline='') as fichier:
    lignes = list(csv.DictReader(fichier))
dates = [ligne['date'] for ligne in lignes]
cours = [float(ligne['SPY']) for ligne in lignes]

# rendements[0] est le rendement de la séance dates[1], et ainsi de suite
rendements = [cours[i] / cours[i - 1] - 1 for i in range(1, len(cours))]

moyenne = statistics.mean(rendements)
ecart_type = statistics.stdev(rendements)      # division par n - 1
volatilite = ecart_type * 252 ** 0.5           # convention : 252 séances par an
print(f"Nombre de rendements : {len(rendements)}")
print(f"Moyenne : {moyenne * 100:.4f} % par séance")
print(f"Écart-type (n - 1) : {ecart_type * 100:.4f} % par séance")
print(f"Volatilité annualisée : {volatilite * 100:.2f} %")

i_min = rendements.index(min(rendements))
i_max = rendements.index(max(rendements))
print(f"Plus faible : {rendements[i_min] * 100:.2f} % le {dates[i_min + 1]}")
print(f"Plus fort : {rendements[i_max] * 100:.2f} % le {dates[i_max + 1]}")
```
```sortie
Nombre de rendements : 250
Moyenne : 0.0727 % par séance
Écart-type (n - 1) : 1.2275 % par séance
Volatilité annualisée : 19.49 %
Plus faible : -5.85 % le 2025-04-04
Plus fort : 10.50 % le 2025-04-09
```
:::

Aperçu, à ne pas apprendre maintenant : voici la même analyse avec la bibliothèque pandas, que tu étudieras plus tard. `pd.read_csv` lit le fichier en reconnaissant les dates (`parse_dates`), `pct_change()` calcule le rendement de chaque séance par rapport à la précédente, et `dropna()` retire la première séance, qui n'a pas de veille. Attention : la méthode `std()` de pandas divise par $n - 1$, comme `statistics.stdev`, alors que d'autres bibliothèques divisent par $n$ par défaut. Vérifie toujours la convention d'un outil avant de citer un écart-type.

:::python
```python
import pandas as pd

# Aperçu : la même analyse avec pandas
cours = pd.read_csv('spy_2025.csv', parse_dates=['date'], index_col='date')['SPY']
rendements = cours.pct_change().dropna()   # la première séance n'a pas de veille
print(f"Nombre de rendements : {len(rendements)}")
print(f"Moyenne : {rendements.mean() * 100:.4f} %")
print(f"Écart-type : {rendements.std() * 100:.4f} %")   # std() divise par n - 1
print(f"Variation sur l'année : {(cours.iloc[-1] / cours.iloc[0] - 1) * 100:.2f} %")
```
```sortie
Nombre de rendements : 250
Moyenne : 0.0727 %
Écart-type : 1.2275 %
Variation sur l'année : 17.72 %
```
:::

## Comme en entretien {#S7}

En entretien, le chiffre qu'on te tend est souvent exact. On attend de toi la question qui manque : dividendes compris ? sur quelle durée ? dans quelle monnaie ? depuis quelle date ? avec quelle agitation ?

:::exemple titre="Deux chiffres qui ne se comparent pas"
Exemple fictif. « Le fonds A a gagné $21\,\%$ en deux ans. Le fonds B a gagné $10{,}5\,\%$ par an en moyenne, sur les deux mêmes années. Lequel a fait le mieux ? »

--- solution ---

1. A : $1{,}21^{1/2} - 1 = 1{,}10 - 1 = 0{,}10$, soit un taux annuel moyen de $10\,\%$.
2. B, si ses deux années sont égales : $1{,}105^2 \approx 1{,}221$, soit $22{,}1\,\%$ en deux ans. B est devant.
3. B, si ses années sont $+31\,\%$ puis $-10\,\%$, de même moyenne : $1{,}31 \times 0{,}90 = 1{,}179$, soit $17{,}9\,\%$ en deux ans. B est derrière.
4. À dire : « Je ne peux pas encore trancher. La moyenne de B ne dit pas ce que son client a touché. Je demande ses deux années, puis je compare les deux taux annuels moyens. »
:::

:::resume
- Rendement simple : $r = \dfrac{P_1}{P_0} - 1$ ; rendement total : $r = \dfrac{P_1 + D - P_0}{P_0}$, rendement de prix plus rendement du revenu. Un rendement se donne toujours avec sa période.
- Composition : $1 + R = (1 + r_1)(1 + r_2) \cdots (1 + r_n)$ ; pour deux périodes, $R = r_1 + r_2 + r_1 r_2$. Les rendements ne s'additionnent pas.
- Une baisse $d$ est effacée par une hausse $\dfrac{d}{1 - d}$, toujours plus forte que $d$.
- Taux annuel moyen : $r_a = (1 + R)^{1/T} - 1$ ; il ne dépasse pas la moyenne arithmétique des rendements annuels.
- Base 100 : $B_t = 100 \times \dfrac{V_t}{V_0}$ ; entre deux dates, le rendement est $\dfrac{B_t}{B_u} - 1$, jamais la différence des niveaux.
- Devise : $1 + r_{\text{EUR}} = \dfrac{1 + r_{\text{USD}}}{1 + s}$, où $s$ est la variation du cours EUR/USD ; une hausse de l'euro réduit le rendement d'un investisseur en euros.
- Moyenne $\bar r = \dfrac{1}{n} \displaystyle\sum_{i=1}^{n} r_i$ ; écart-type empirique (une autre grandeur, notée elle aussi $s$) $s = \sqrt{\dfrac{1}{n - 1} \displaystyle\sum_{i=1}^{n} (r_i - \bar r)^2}$, avec division par $n - 1$ ; volatilité annualisée $s \sqrt{252}$ pour des rendements journaliers.
:::

:::references
- [bkm-investments] couvre : le rendement sur la période de détention, les moyennes arithmétique et géométrique des rendements, l'annualisation et l'écart-type des rendements historiques ; en anglais, à un niveau plus avancé que ce chapitre.
- [cfa-programme] couvre : au niveau I, la rubrique Quantitative Methods, qui traite des mesures de rendement (rendement sur la période de détention, moyennes arithmétique et géométrique, rendements annualisés) et des mesures statistiques de la dispersion des rendements ; c'est la référence professionnelle du vocabulaire de ce chapitre, en anglais.
- [openstax-finance] couvre : la mesure du rendement et du risque d'un placement, dont la moyenne et l'écart-type de rendements historiques ; manuel gratuit en anglais, à lire après ce chapitre.
- [mit-18-05] couvre : la moyenne et la variance d'échantillon, avec division par n - 1, et les outils de probabilité et de statistique qui justifient ce choix ; en anglais, à étudier plus tard dans le cursus, après un premier cours de probabilités.
:::
