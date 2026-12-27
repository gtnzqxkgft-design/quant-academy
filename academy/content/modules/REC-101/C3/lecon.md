## Quatre-vingt-trois secondes {#S1}

:::presentation
Trois des douze offres d'alternance en finance que nous avons lues en décembre 2026 annoncent un test en ligne. Ce chapitre prépare à ce genre d'épreuve : des tableaux, des pourcentages, des moyennes, des devises, et un chronomètre. Les calculs sont ceux du lycée. Ce qui départage, c'est le temps : savoir lire vite, éliminer sans calculer, et surtout passer une question au bon moment. Ce chapitre t'entraîne à ces trois gestes, avec des nombres qui changent à chaque fois. Il te dit aussi quand deviner est une bonne idée, et quand c'est la pire.
:::

:::objectifs
- Calculer le temps par question, au départ et en cours de test, et décider de passer.
- Calculer une évolution, retrouver une valeur de départ, séparer points et pour cent.
- Lire l'unité et la base d'un tableau, et calculer une moyenne pondérée.
- Convertir un montant dans une autre monnaie sans se tromper de sens.
- Éliminer des réponses par un ordre de grandeur, et décider s'il faut cocher au hasard.
:::

:::finance faits="test_numerique_nb_questions,test_numerique_duree_min"
Un guide en ligne décrit, pour une campagne d'alternance d'une grande banque, un test numérique de 18 questions en 25 minutes (page lue le 23 décembre 2026). Ce guide est écrit par un site qui vend des entraînements, et la banque ne publie pas le format : prends ces nombres comme un ordre de grandeur. Le jour venu, seule compte la consigne affichée.
:::

:::definition id=def-rythme-test titre="Rythme d'un test"
Le **rythme de départ** est le temps total divisé par le nombre de questions. Le **rythme restant** est le temps qui reste divisé par les questions qui restent. Le second change à chaque question ; c'est lui qui décide.
:::

:::exemple titre="Dix-huit questions, vingt-cinq minutes"
Tu as répondu à 9 questions en 14 minutes. Combien de temps te reste-t-il pour chacune des autres ?

--- solution ---

1. Au départ : $\dfrac{25 \times 60}{18} \approx 83$ secondes par question.
2. Il reste $25 - 14 = 11$ minutes, soit $660$ secondes, pour $18 - 9 = 9$ questions.
3. Rythme restant : $\dfrac{660}{9} \approx 73$ secondes. Dix secondes de moins qu'au départ : une question qui en demande encore $120$ attendra la fin.
:::

La règle de tri tient en trois cases. Chemin connu et court : maintenant. Chemin connu mais long : à la fin. Aucun chemin en vue : en dernier, selon la consigne. Le temps déjà passé sur une question ne compte pas dans la décision : il est dépensé, que tu restes ou que tu partes.

:::point id=P1 type=nombre reponse="75" unite="secondes"
Un test compte 20 questions en 30 minutes. Après 15 minutes, tu en as fait 8. Combien de secondes te reste-t-il par question ?
:::

## De combien, et de combien pour cent {#S2}

:::definition id=def-evolution titre="Évolution en pour cent"
$$\text{évolution} = \dfrac{\text{arrivée} - \text{départ}}{\text{départ}}.$$ On divise toujours par la valeur de **départ**. Une hausse de $15$ % revient à multiplier par $1{,}15$ ; une baisse de $15$ %, à multiplier par $0{,}85$. Pour remonter à la valeur de départ, on **divise** par ce nombre.
:::

:::definition id=def-point titre="Point"
Un **point** (ou point de pourcentage) mesure l'écart entre deux pourcentages. De $18$ % à $21$ %, l'écart est de $3$ points ; en pour cent, la hausse est de $\dfrac{3}{18} \approx 16{,}7$ %.
:::

:::exemple titre="Ventes et marge"
Des ventes passent de $480$ à $540$, une marge de $18$ % à $21$ % (exemple fictif). Que dire ?

--- solution ---

1. Ventes : $\dfrac{540 - 480}{480} = \dfrac{60}{480} = 0{,}125$, soit $+12{,}5$ %.
2. Marge, en points : $21 - 18 = +3$ points.
3. Marge, en pour cent : $\dfrac{3}{18} \approx +16{,}7$ %. L'énoncé dit laquelle des deux il attend : lis l'unité.
:::

:::attention
Une hausse de $15$ % suivie d'une baisse de $15$ % ne ramène pas au départ : $1{,}15 \times 0{,}85 = 0{,}9775$. La baisse porte sur un montant plus grand.
:::

:::point id=P2 type=nombre reponse="85" unite="€"
Un vêtement coûte 68 € après une baisse de 20 %. Combien coûtait-il avant ?
:::

## La question, puis le tableau {#S3}

:::methode titre="Lire un tableau en dix secondes"
1. Lis la question et souligne ce qu'elle demande : une valeur, une part, une évolution.
2. Lis le titre et l'unité : euros, milliers, millions, pour cent.
3. Trouve la ligne et la colonne.
4. Choisis la base : le total que la question vise.
5. Calcule, puis arrondis comme demandé.
:::

:::definition id=def-base titre="Base"
La **base** d'une part est le total auquel on compare. « La part des femmes **parmi** les cadres » a pour base les cadres. « La part du Nord **en 2025** » a pour base le total de 2025.
:::

:::point id=P3 type=nombre reponse="40" unite="%"
Ventes d'une société fictive, en milliers d'euros :

| | 2024 | 2025 |
|---|---|---|
| Nord | 90 | 84 |
| Sud | 110 | 126 |

Quelle part des ventes de 2025 le Nord fait-il ?
:::

:::definition id=def-ponderee titre="Moyenne pondérée"
Quand des groupes n'ont pas la même taille, on multiplie la valeur de chaque groupe par sa taille, on additionne, et l'on divise par la taille totale. Le résultat est toujours entre la plus petite et la plus grande valeur, plus près du groupe le plus lourd.
:::

:::exemple titre="Trois notes, trois poids"
Écrit : $12$, pour $50$ %. Dossier : $15$, pour $30$ %. Oral : $9$, pour $20$ %. Quelle moyenne ?

--- solution ---

1. $12 \times 0{,}5 = 6$ ; $15 \times 0{,}3 = 4{,}5$ ; $9 \times 0{,}2 = 1{,}8$.
2. $6 + 4{,}5 + 1{,}8 = 12{,}3$.
3. La moyenne simple, $\dfrac{12 + 15 + 9}{3} = 12$, oublie que l'oral pèse peu.
:::

:::point id=P4 type=nombre reponse="27" unite="jours"
300 factures sont payées en 20 jours en moyenne, 100 autres en 48 jours. Quel est le délai moyen d'une facture ?
:::

## Éliminer avant de calculer {#S4}

:::definition id=def-eliminer titre="Éliminer une réponse"
**Éliminer**, c'est montrer qu'une réponse est impossible sans calculer la bonne. Deux outils : l'**ordre de grandeur** ($19{,}7$ % est presque un cinquième) et le **dernier chiffre** ($346 \times 27$ finit par $2$, puisque $6 \times 7 = 42$).
:::

:::definition id=def-taux titre="Taux de change"
Le **taux de change** dit combien d'une monnaie on obtient avec une unité de l'autre. Si $1$ € vaut $1{,}08$ dollar, on multiplie par $1{,}08$ pour passer des euros aux dollars, et l'on divise par $1{,}08$ pour revenir. Avant de calculer, demande-toi si le résultat doit être plus grand ou plus petit.
:::

:::exemple titre="Une chambre en livres"
$1$ € vaut $0{,}84$ livre (exemple fictif). Une chambre coûte $126$ livres. Combien d'euros ?

--- solution ---

1. Un euro ne vaut pas une livre entière : il faudra **plus** de $126$ euros.
2. $\dfrac{126}{0{,}84} = 150$ €.
3. Contrôle : $150 \times 0{,}84 = 126$.
:::

:::definition id=def-penalite titre="Pénalité"
Une **pénalité** est un nombre de points retirés pour une réponse fausse. Avec $k$ choix restants et une pénalité $p$, cocher au hasard rapporte en moyenne $\dfrac{1 - (k-1)p}{k}$ point. Sans pénalité, c'est toujours positif ; avec, il faut parfois éliminer d'abord.
:::

:::exemple titre="Cinq choix, un quart de point retiré"
Une bonne réponse vaut $1$ point, une mauvaise en retire $\dfrac14$. Que rapporte une réponse au hasard ?

--- solution ---

1. Sur cinq questions identiques : une juste, quatre fausses.
2. $1 - 4 \times \dfrac14 = 0$ : le hasard ne rapporte rien, et ne coûte rien.
3. En éliminant ne serait-ce qu'un choix, le bilan devient positif : $1 - 3 \times \dfrac14 = \dfrac14$ point pour quatre questions.
:::

:::point id=P5 type=nombre reponse="650" unite="€"
1 € vaut 1,08 dollar (exemple fictif). Un vol coûte 702 dollars. Combien d'euros ?
:::

## Comme au test {#S5}

Chaque question tient en moins de deux minutes. La solution montre le chemin le plus court, et comment vérifier en cinq secondes.

:::exemple titre="Un prix après deux hausses"
Un prix augmente de $10$ %, puis de $20$ %. De combien a-t-il augmenté en tout ?

--- solution ---

1. **Comment y penser.** Deux hausses successives se multiplient, elles ne s'additionnent pas.
2. **Le plus court.** $1{,}1 \times 1{,}2 = 1{,}32$ : $+32$ %.
3. **À voix haute.** « Un peu plus que la somme, puisque la seconde hausse porte aussi sur la première. »
:::

:::exemple titre="Quelle note au second examen ?"
Le premier examen compte pour $75$ % : $13$. Le second, pour $25$ %. Il faut $12$ de moyenne. Quelle note suffit ?

--- solution ---

1. **Comment y penser.** Le premier examen est $1$ point au-dessus, avec un poids trois fois plus grand.
2. **Le plus court.** Le second peut être $3$ points au-dessous : $12 - 3 = 9$.
3. Contrôle : $13 \times 0{,}75 + 9 \times 0{,}25 = 9{,}75 + 2{,}25 = 12$.
:::

:::resume
- Rythme restant : temps qui reste divisé par questions qui restent. Une question plus longue que sa part attend la fin.
- Évolution : écart divisé par le départ. Pour remonter, on divise par $1 +$ taux.
- Deux taux se comparent en points ; une évolution se dit en pour cent. Lis l'unité demandée.
- Tableau : la question, le titre et l'unité, la case, la base, le calcul. « Parmi » annonce la base.
- Moyenne pondérée : le total d'abord, la division ensuite. Elle penche vers le groupe le plus lourd.
- Devise : décide si le résultat doit être plus grand ou plus petit, puis calcule.
- Élimine par l'ordre de grandeur et le dernier chiffre. Coche au hasard seulement si la consigne le rend rentable.
:::

:::references
- [test-banque-bnp] couvre : l'existence d'un test numérique avant l'entretien et son format annoncé, 18 questions en 25 minutes ; site qui vend des entraînements, à prendre comme un ordre de grandeur.
- [zetamac] couvre : l'entraînement libre au calcul mental, deux minutes chronométrées, opérations réglables (en anglais).
:::
