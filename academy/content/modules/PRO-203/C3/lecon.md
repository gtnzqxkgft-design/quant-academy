## Cent contrôles du même lot {#S1}

:::presentation
Tu tires quatre cents colis au hasard et vingt sont faux : 5 %. Mais un autre tirage, dans le même lot, aurait donné un autre nombre. Ce chapitre mesure cet écart possible. Tu sauras écrire « 5 %, à 2,2 points près », dire si une limite de contrat est vraiment dépassée, calculer combien de colis contrôler et à quel prix, et reconnaître un contrôle que même mille colis de plus ne sauveraient pas.
:::

:::objectifs
- Calculer une part observée, sa marge d'erreur et son intervalle.
- Dire si une limite est dépassée, respectée, ou si le contrôle ne tranche pas.
- Choisir le nombre de cas à contrôler, et son coût, avant de commencer.
- Reconnaître un tirage biaisé, et lire correctement un contrôle qui n'a rien trouvé.
:::

Tous les colis, lots, contrats et entreprises de ce chapitre sont des exemples fictifs. Le fil est une dispute. Une marque de lampes a confié $50\,000$ colis à un logisticien. Le contrat admet au plus $4$ % de colis faux sur l'ensemble du lot ; au-delà, une pénalité de $30\,000$ € est due.

:::definition id=def-echantillon titre="Échantillon et part observée"
Un **échantillon** est une partie d'un ensemble, choisie pour juger le tout. Il est tiré **au hasard** quand chaque élément avait la même chance d'être choisi.

La **part observée** dans l'échantillon se note $\hat p$ (« p chapeau »). La vraie part, dans tout l'ensemble, se note $p$ : on ne la connaît pas.
:::

Prenons un lot qui contient exactement $5$ % de colis faux, et cent contrôleurs qui y tirent chacun $400$ colis. Ils attendent $20$ faux en moyenne. Dans notre simulation, ils en trouvent de $8$ à $32$. Personne ne s'est trompé : c'est le hasard du tirage.

Pour un tirage de quelques centaines de colis dans un très grand lot, le nombre de faux suit une loi binomiale. Son écart-type vaut $\sqrt{np(1-p)}$. Ici, $\sqrt{400 \times 0{,}05 \times 0{,}95} \approx 4{,}4$ colis.

:::propriete id=prop-ecart-type titre="Écart-type d'une part"
Pour $n$ cas tirés au hasard, sans lien entre eux, dans un ensemble de part $p$ :
$$\text{écart-type de } \hat p = \sqrt{\frac{p(1-p)}{n}}.$$
:::

:::demonstration de=prop-ecart-type
**Idée.** Une part est un nombre de cas divisé par $n$.

1. Le nombre de cas a pour écart-type $\sqrt{np(1-p)}$ (loi binomiale).
2. Diviser tous les résultats possibles par $n$ divise leur écart-type par $n$.
3. On obtient $\dfrac{\sqrt{np(1-p)}}{n} = \sqrt{\dfrac{np(1-p)}{n^2}} = \sqrt{\dfrac{p(1-p)}{n}}$.
:::

:::attention
La taille du lot ne figure pas dans la formule. Contrôler $400$ colis renseigne presque aussi bien sur $5\,000$ colis que sur $500\,000$. Si l'on tire une grande part de l'ensemble, la moitié par exemple, la vraie marge est plus petite que celle de la formule : on reste donc du côté prudent.
:::

:::point id=P1 type=nombre reponse="2" unite="points"
Un lot contient $10$ % de colis faux. On en tire $225$ au hasard. Quel est l'écart-type de la **part** observée, en points ?
:::

## Cinq pour cent, à combien près {#S2}

Le hasard reste à moins de deux écarts-types de la vraie valeur environ $95$ fois sur $100$. C'est ce que montre la courbe en cloche dès que les cas sont assez nombreux. On ne connaît pas $p$, donc on calcule l'écart-type avec $\hat p$.

:::definition id=def-marge titre="Marge d'erreur et intervalle"
La **marge d'erreur** d'une part observée $\hat p$ sur $n$ cas tirés au hasard est :
$$\text{marge} = 2\sqrt{\frac{\hat p(1-\hat p)}{n}}.$$

L'**intervalle** va de $\hat p - \text{marge}$ à $\hat p + \text{marge}$. Son nom complet est « intervalle de confiance à $95$ % ». La marge se compte en **points** de pourcentage.
:::

Les tableurs utilisent $1{,}96$ au lieu de $2$. L'écart est invisible à l'échelle d'une décision ; nous gardons $2$ partout.

:::exemple titre="Vingt colis faux sur quatre cents"
On a tiré $400$ colis au hasard, et $20$ sont faux. Quel intervalle écrire ?

--- solution ---
1. Part observée : $20 \div 400 = 0{,}05$.
2. Produit : $0{,}05 \times 0{,}95 = 0{,}0475$.
3. Division, racine, double : $2\sqrt{0{,}0475 \div 400} \approx 0{,}022$, soit $2{,}2$ points.
4. Intervalle : de $2{,}8$ à $7{,}2$ %.
:::

:::attention
Que veut dire $95$ % ? La vraie part ne bouge pas : elle est dans cet intervalle, ou elle n'y est pas. C'est la **méthode** qui réussit environ $95$ fois sur $100$, quand on la répète. Dans notre fichier de cent contrôles, $96$ intervalles contiennent la vraie part et quatre la manquent, sans que leurs auteurs puissent le savoir.
:::

:::definition id=def-trancher titre="Comparer une limite à un intervalle"
Une limite (« au plus $L$ % ») est :

- **dépassée** si tout l'intervalle est au-dessus de $L$ ;
- **respectée** si tout l'intervalle est en dessous de $L$ ;
- **indécise** si $L$ est dans l'intervalle : le contrôle ne tranche pas.
:::

Avec un intervalle de $2{,}8$ à $7{,}2$ %, une limite de $2$ % est dépassée, une limite de $8$ % est respectée, et une limite de $4$ % est indécise. « Indécise » ne veut dire ni coupable ni innocent.

:::point id=P2 type=nombre reponse="3" unite="points" tolerance="0.1"
On tire $400$ colis au hasard : $40$ ont un carton abîmé. Quelle est la marge d'erreur sur cette part, en points ? Multiplicateur $2$.
:::

## Le prix d'un point {#S3}

:::propriete id=prop-quatre-fois titre="Quatre fois plus de cas, marge deux fois plus petite"
Pour une même part, multiplier $n$ par $4$ divise la marge par $2$. Plus généralement, multiplier $n$ par $k^2$ divise la marge par $k$.
:::

:::demonstration de=prop-quatre-fois
**Idée.** Le nombre de cas est sous une racine.

1. La marge vaut deux écarts-types, donc il suffit de regarder $\sqrt{\dfrac{p(1-p)}{n}}$.
2. On remplace $n$ par $4n$ : $\sqrt{\dfrac{p(1-p)}{4n}} = \dfrac{1}{\sqrt 4}\sqrt{\dfrac{p(1-p)}{n}}$.
3. Comme $\sqrt 4 = 2$, l'écart-type est divisé par $2$, et la marge aussi. Avec $k^2$ à la place de $4$, c'est $k$ qui sort de la racine.
:::

:::propriete id=prop-taille titre="Nombre de cas pour une marge voulue"
$$n = \frac{4\,\hat p(1-\hat p)}{\text{marge}^2},$$
avec la part et la marge en écriture décimale. On arrondit au-dessus.

$\hat p$ vient d'un premier petit contrôle. Sans aucune idée de la part, on prend $0{,}5$ : c'est la valeur qui demande le plus grand échantillon, donc la plus prudente.
:::

:::exemple titre="Combien de colis pour un point ?"
On attend une part proche de $5$ %, et l'on veut une marge d'un point. Contrôler un colis coûte $1{,}50$ €. On en a déjà contrôlé $400$.

--- solution ---
1. $n = \dfrac{4 \times 0{,}05 \times 0{,}95}{0{,}01^2} = 1\,900$ colis.
2. Il en manque $1\,900 - 400 = 1\,500$.
3. Coût : $1\,500 \times 1{,}50 = 2\,250$ €, à comparer aux $30\,000$ € en jeu.
:::

:::attention
La taille se fixe **avant** de contrôler. Regarder le résultat tous les cent colis et s'arrêter dès qu'il convient fausse tout. Dans une simulation où le lot a exactement $4$ % de colis faux, vingt regards successifs font sortir la limite de l'intervalle au moins une fois dans $29$ % des essais, au lieu de $5$ % environ pour un seul regard.
:::

:::point id=P3 type=nombre reponse="3600" unite="colis" tolerance="150"
Environ $10$ % des colis d'un lot ont une étiquette mal collée. Combien faut-il en tirer au hasard pour connaître cette part à $1$ point près ? Multiplicateur $2$.
:::

## Mille colis ne sauvent pas un mauvais tirage {#S4}

:::definition id=def-biais titre="Tirage biaisé"
Un tirage est **biaisé** quand certains cas avaient plus de chances que d'autres d'être regardés, et que cela change la réponse. La marge d'erreur mesure le hasard du tirage ; elle ne dit **rien** du biais.
:::

:::exemple titre="Les colis de la nuit"
Le jour prépare $70$ % des colis, avec $2$ % d'erreurs. Sur l'ensemble du lot, $5$ % des colis sont faux. Le logisticien n'a contrôlé que des colis du matin. Quel est le taux de la nuit ?

--- solution ---
1. Sur $1\,000$ colis, $50$ sont faux en tout.
2. Le jour prépare $700$ colis, dont $14$ faux.
3. Il reste $36$ faux pour les $300$ colis de la nuit : $36 \div 300 = 12$ %.
4. Avec $1\,900$ colis du matin, le logisticien annonce $2$ %, à $0{,}6$ point près : une réponse précise, et fausse pour le lot entier.
:::

Les réclamations de clients ont le même défaut : elles mesurent qui écrit, pas ce qui a été livré. Un questionnaire ouvert à tous aussi : il ne garde que ceux qui ont voulu répondre.

:::propriete id=prop-trois-sur-n titre="Zéro cas observé : le repère « 3 sur n » (admis)"
Si l'on n'observe aucun cas sur $n$ tirés au hasard, la vraie part peut encore aller jusqu'à $\dfrac{3}{n}$ environ.

La formule de la marge ne convient pas ici : elle demande au moins une dizaine de cas **de chaque sorte**.
:::

D'où vient ce repère ? Si le vrai taux était de $5$ %, la chance de n'en voir aucun sur $60$ serait $0{,}95^{60} \approx 0{,}046$, un peu moins de $5$ %. Un taux plus élevé se serait donc presque sûrement montré. Et $3 \div 60$ vaut justement $5$ %.

:::finance faits="offres_finance_nb_lues,offres_finance_nb_tableur"
Fin décembre 2026, nous avons lu et compté 12 offres d'alternance en finance, surtout de grandes banques : 9 citent un tableur ou une suite bureautique. Même tirées au hasard, douze offres laisseraient une marge de $25$ points. Et elles n'ont pas été tirées au hasard : ce sont celles que nous avons trouvées. La seule phrase honnête décrit ces douze offres, pas toutes les autres.
:::

:::point id=P4 type=nombre reponse="0.3" unite="%" tolerance="0.01"
On tire $1\,000$ colis au hasard : aucun n'est endommagé. Jusqu'à quel vrai taux ce résultat reste-t-il plausible, en % ? Utilise le repère « $3$ sur $n$ ».
:::

## Comme en entretien {#S5}

Dans une conversation, on n'attend pas de toi des décimales, mais des réflexes. Demande d'abord comment les cas ont été choisis. Donne ensuite le résultat **avec** sa marge. Compare enfin la limite à l'intervalle, et dis ce que l'on ignore encore.

:::exemple titre="La fin de la dispute"
On a tiré $1\,900$ colis au hasard, de jour comme de nuit : $104$ sont faux. Le contrat admet au plus $4$ %. Que peut-on écrire ?

--- solution ---
1. Part observée : $104 \div 1\,900 \approx 5{,}5$ %.
2. Marge : environ $1{,}0$ point.
3. Intervalle : de $4{,}4$ à $6{,}5$ %, bornes calculées avant d'arrondir.
4. Tout l'intervalle est au-dessus de $4$ % : la limite est dépassée. La lettre donne la méthode, le résultat, la marge, la comparaison, puis la demande.
:::

:::attention
La formule suppose des cas **sans lien** entre eux. Des prêts frappés par la même récession, des colis préparés par la même machine déréglée tombent ensemble. Le vrai doute est alors bien plus grand que la marge calculée.
:::

:::resume
- Une part observée change d'un tirage à l'autre ; son écart-type est $\sqrt{p(1-p)/n}$.
- Marge : $2\sqrt{\hat p(1-\hat p)/n}$, en points. La méthode attrape la vraie part environ $95$ fois sur $100$.
- Limite sous l'intervalle : dépassée. Au-dessus : respectée. Dedans : on ne sait pas.
- Deux fois plus précis demande quatre fois plus de cas. La taille se fixe avant.
- Un tirage biaisé reste mauvais, quel que soit le nombre de cas.
- Zéro cas sur $n$ : la vraie part peut aller jusqu'à $3$ sur $n$ environ.
:::

:::references
- [openstax-business-statistics] couvre : l'intervalle de confiance pour une part et le choix de la taille d'un échantillon (en anglais).
- [mit-18-05] couvre : le sens exact des $95$ % d'un intervalle de confiance (en anglais).
:::
