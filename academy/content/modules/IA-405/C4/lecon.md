## Cent points {#S1}

:::presentation
Un robot choisit entre deux rues, sans connaître leurs gains. Au lieu de noter la valeur de chaque rue, on règle directement sa façon de choisir. Tu apprends à trouver le sens du réglage avec de simples essais, à réduire le bruit de ces essais, et à voir quand la méthode se bloque. Le robot livreur et ses points sont inventés.
:::

:::objectifs
- Calculer le gain moyen d'une conduite et sa pente.
- Estimer cette pente à partir d'un essai.
- Réduire le bruit avec une référence, et voir quand elle l'augmente.
- Reconnaître une conduite bloquée.
:::

## Une conduite, un réglage {#S2}

:::definition id=def-conduite titre="Conduite, ou politique"
Une **politique** est une façon de choisir : elle donne une chance à chaque action. Avec deux actions et un réglage $t$, la chance de A vaut $p = \frac{1}{1 + e^{-t}}$, et celle de B vaut $1 - p$. Si A rapporte $a$ et B rapporte $b$ en moyenne, le gain moyen vaut $J = p\,a + (1 - p)\,b$.
:::

Un réglage nul donne une chance sur deux. Un réglage très grand donne presque sûrement A, un réglage très négatif presque sûrement B. La chance reste entre 0 et 1, quel que soit le réglage.

:::propriete id=prop-pente titre="La pente du gain moyen"
Quand on monte le réglage, la pente de la chance vaut $p' = p(1 - p)$, et celle du gain moyen vaut $J' = p(1 - p)(a - b)$. On l'appelle le **gradient de politique**.
:::

:::demonstration de=prop-pente
On dérive $p = (1 + e^{-t})^{-1}$ : $p' = \frac{e^{-t}}{(1 + e^{-t})^2} = \frac{1}{1 + e^{-t}} \times \frac{e^{-t}}{1 + e^{-t}} = p(1 - p)$. Ensuite, $J = b + p(a - b)$. Les gains $a$ et $b$ ne dépendent pas du réglage, donc $J' = p'(a - b)$.
:::

:::point id=P1 type=nombre reponse="8" unite="points"
A rapporte 10, B rapporte 2. La chance de A vaut 0,75. Quel est le gain moyen ?
:::

## Un essai, une correction {#S3}

La formule de la pente contient $a$ et $b$. Or le robot ne les connaît pas : il voit seulement le gain de la rue qu'il vient de prendre.

:::definition id=def-score titre="Score d'une action"
Le **score** d'une action est la pente du logarithme de sa chance. Pour A, il vaut $1 - p$. Pour B, il vaut $-p$.
:::

:::propriete id=prop-log titre="L'astuce du logarithme"
Si l'on tire une action avec la conduite actuelle, la moyenne de « gain × score » est exactement la pente $J'$.
:::

:::demonstration de=prop-log
La pente de $\ln p$ est $p'/p$, donc $p' = p \times (\ln p)'$. La pente d'une chance s'écrit ainsi : la chance, fois le score. Appliquée à A et à B, cette égalité donne $J' = p \times a(1 - p) + (1 - p) \times b(-p)$. C'est la moyenne de « gain × score », où chaque action compte selon sa chance. On développe : $p(1 - p)a - p(1 - p)b = p(1 - p)(a - b)$. On retrouve la pente calculée directement.
:::

:::methode titre="Un tour d'apprentissage"
- Tirer une action avec la conduite actuelle.
- Noter le gain.
- Multiplier ce gain par le score de l'action tirée.
- Ajouter au réglage un petit pas dans ce sens.
- Recommencer, avec la nouvelle conduite.
:::

Souvent, plusieurs décisions se suivent. On appelle **histoire** la suite complète : une situation, une action, un gain, puis la situation suivante, et ainsi de suite. Le même réglage sert à toutes les décisions, mais la chance de chaque action peut dépendre de la situation.

:::propriete id=prop-suite titre="Plusieurs décisions de suite"
Une histoire compte $n$ décisions. La décision numéro $k$ a pour score $s_k$ et rapporte $g_k$. On note $G_k = g_k + g_{k+1} + \dots + g_n$ les gains reçus à partir d'elle. La pente du gain total moyen est la moyenne, sur les histoires, de $s_1 G_1 + s_2 G_2 + \dots + s_n G_n$.
:::

:::demonstration de=prop-suite
**Le score d'une histoire.** La chance d'une histoire est un produit : les chances des actions choisies, fois les chances des réponses du monde (gains et situations suivantes). Son logarithme est donc une somme. Les réponses du monde, une fois l'action choisie, ne dépendent pas du réglage : leur pente est nulle. Le score de l'histoire entière vaut donc $s_1 + s_2 + \dots + s_n$.

**La pente, avec tous les gains.** On applique l'astuce du logarithme à l'histoire entière. La pente est la moyenne de $(g_1 + \dots + g_n)(s_1 + \dots + s_n)$. En développant, on trouve tous les produits $g_j\,s_k$.

**Le passé ne compte pas en moyenne.** Prenons un gain $g_j$ reçu avant la décision $k$, donc $j < k$. Fixons tout ce qui s'est passé avant cette décision, y compris la situation où elle se prend. Alors $g_j$ est un nombre connu. Le score $s_k$, lui, a une moyenne nulle : chaque action y compte pour sa chance fois son score, c'est-à-dire pour la pente de sa chance. Or les chances des actions ont pour somme 1, et la pente de 1 est 0. Avec deux actions : $p(1 - p) + (1 - p)(-p) = 0$.

La moyenne de $g_j\,s_k$ est donc nulle pour chaque passé possible, et aussi sur l'ensemble des histoires. Il ne reste que les produits où $j \geq k$ : chaque score $s_k$ est multiplié par $G_k$.
:::

Compter les gains passés ne fausserait donc pas la moyenne, mais ajouterait en général du bruit.

:::exemple titre="Trois décisions"
Trois décisions rapportent 3, puis 8, puis 2 points. À la deuxième, le robot a pris A, dont la chance était 0,6. Quelle est la part de cette décision dans l'estimation ?

--- solution ---

Les gains à partir de la deuxième décision font $8 + 2 = 10$. Le score de A vaut $1 - 0{,}6 = 0{,}4$. La part de cette décision est $10 \times 0{,}4 = 4$. Les 3 premiers points étaient acquis avant elle : on ne les compte pas.
:::

:::point id=P2 type=nombre reponse="14"
La chance de A vaut 0,3. Le robot tire A et gagne 20. Que vaut l'estimation de la pente, sans référence ?
:::

## Comparer à une référence {#S4}

:::exemple titre="104 contre 100"
A rapporte 104, B rapporte 100, et la chance de A vaut 0,5. Quelles estimations obtient-on sans référence, puis avec une référence de 102 ?

--- solution ---

Sans référence : $104 \times 0{,}5 = 52$ si A sort, $100 \times (-0{,}5) = -50$ si B sort. La moyenne vaut 1, mais chaque essai en est à 51.

Avec la référence : $2 \times 0{,}5 = 1$ si A sort, $(-2) \times (-0{,}5) = 1$ si B sort. La moyenne vaut encore 1, et le bruit a disparu.
:::

:::propriete id=prop-reference titre="Ce que change une référence"
On remplace le gain par « gain moins $c$ », où $c$ est fixée avant de tirer l'action. La moyenne de l'estimation ne change pas. Si A et B rapportent chacune un gain fixe, sa variance vaut $p(1 - p)\,\big(a(1 - p) + b\,p - c\big)^2$.
:::

:::demonstration de=prop-reference
**La moyenne.** On retire en moyenne $c$ fois le score moyen. Or le score moyen vaut $p(1 - p) + (1 - p)(-p) = 0$.

**La variance.** L'estimation prend deux valeurs : $x = (a - c)(1 - p)$ avec la chance $p$, et $y = -(b - c)p$ avec la chance $1 - p$. La variance d'une grandeur à deux valeurs est $p(1 - p)(x - y)^2$. Et $x - y = a(1 - p) + b\,p - c(1 - p) - c\,p = a(1 - p) + b\,p - c$.
:::

La meilleure référence est donc ici $c = a(1 - p) + b\,p$. Ce n'est pas le gain moyen, $p\,a + (1 - p)\,b$ : les chances sont échangées. Les deux se confondent quand $p = 0{,}5$.

:::exemple titre="Quand le gain moyen aggrave le bruit"
A rapporte 10, B ne rapporte rien, et la chance de A vaut 0,9. On prend le gain moyen, 9, comme référence. Que devient la variance ?

--- solution ---

Sans référence, la variance vaut $0{,}09 \times (1 - 0)^2 = 0{,}09$. Avec 9, elle vaut $0{,}09 \times (1 - 9)^2 = 5{,}76$. Elle est 64 fois plus grande. Avec la meilleure référence, qui vaut 1, elle serait nulle.
:::

:::attention
Une référence qui dépend de l'action tirée peut changer la moyenne. Si l'on retire à chaque action son propre gain moyen, la pente moyenne devient nulle, et la conduite n'apprend plus rien. En revanche, la référence peut dépendre de la situation, connue avant le choix.
:::

Quand les gains de chaque rue varient d'un jour à l'autre, il reste du bruit, même avec la meilleure référence.

:::point id=P3 type=nombre reponse="3"
La chance de A vaut 0,5, la référence 40. Le robot tire B et gagne 34. Que vaut l'estimation ?
:::

## Quand la conduite se bloque {#S5}

:::propriete id=prop-plat titre="La pente s'éteint aux deux bouts"
Le facteur $p(1 - p)$ vaut au plus 0,25, quand $p = 0{,}5$. Il approche de 0 quand $p$ approche de 0 ou de 1, que l'action choisie soit la bonne ou la mauvaise.
:::

Une pente presque nulle a donc plusieurs lectures. La conduite peut être bonne. Elle peut aussi être presque sûre d'elle, à tort. Ou bien elle est sur un petit sommet, alors qu'un plus haut existe plus loin.

Un pas trop grand peut provoquer ce blocage. Avec des gains de 104 et 100, sans référence, un premier essai par B et un pas de 0,1 suffisent à faire passer le réglage de 0 à −5. La chance de A tombe à environ 0,7 %. Une référence, un pas plus petit et un peu de hasard conservé dans la conduite réduisent ce risque.

:::exemple titre="Des robots qui apprennent à marcher"
Des chiens robots Aibo ont réglé leur marche par gradient de politique. L'équipe est partie exprès d'une mauvaise marche, à moins de 150 mm/s. La marche apprise atteint 291 ± 3 mm/s, contre 245 mm/s pour une marche réglée à la main. Que peut-on conclure ?

--- solution ---

Le progrès sur ce réglage à la main est d'environ 19 %, bien au-delà de l'incertitude de 3 mm/s. L'équipe craignait qu'en partant de sa meilleure marche, la recherche reste enfermée près d'elle. Le résultat vaut pour ce robot et cette comparaison. Il ne dit pas que l'apprentissage bat tout réglage à la main.

Attention au nom de la méthode. « Gradient de politique » dit que l'on suit la pente du gain, pas comment on l'estime. On peut multiplier des gains par des scores, comme dans ce chapitre. On peut aussi essayer des réglages voisins et comparer leurs résultats, comme avec le bouton du début, sans score ni logarithme. N'en déduis donc pas que ces robots ont utilisé « gain × score » : c'est un point à chercher dans l'article.

Le site de l'équipe parle d'un peu plus de 1 000 traversées en 3 heures, l'article de 350 évaluations. Avant d'y voir une contradiction, il faut chercher ce que chacun compte.
:::

:::point id=P4 type=nombre reponse="2.7"
A rapporte 30 points de plus que B. La chance de A vaut 0,9. Quelle est la pente du gain moyen, quand on monte le réglage ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre agent apprend, mais sa courbe saute dans tous les sens »"
Les gains sont tous compris entre 900 et 1 000. Que proposez-vous ?

--- solution ---

**Raisonner.** Tous les gains sont positifs et grands. Chaque essai pousse donc fort vers l'action tirée, bonne ou mauvaise. L'écart utile, de quelques dizaines de points, est noyé. On retire une référence fixée avant l'action, puis on mesure la variance des estimations avant et après. On vérifie aussi la taille du pas.

**Le dire en deux phrases.** « Je retire aux gains une référence qui ne dépend pas de l'action, ce qui garde la même pente moyenne. Puis je mesure la variance, car une référence mal choisie peut aussi l'augmenter. »
:::

## Récapitulatif {#S7}

:::resume
- Une politique donne une chance à chaque action.
- Avec deux actions, la pente du gain moyen vaut $p(1 - p)(a - b)$.
- En moyenne, « gain × score » donne cette pente.
- Chaque score est multiplié par les gains à venir.
- Une référence fixée avant l'action change le bruit, pas la moyenne.
- Une pente presque nulle ne prouve pas une bonne conduite.
:::

:::references
- [kohl-stone-icra-2004] couvre : la marche apprise par gradient de politique, 291 ± 3 mm/s, et la marche réglée à 245 mm/s. En anglais.
- [austin-villa-marche] couvre : le départ volontairement mauvais, le nombre de traversées et la durée. En anglais.
- [kohl-stone-aaai-2004] couvre : la comparaison de plusieurs méthodes et le compte de 350 évaluations. En anglais.
:::
