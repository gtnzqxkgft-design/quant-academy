## Peser une poussière {#S1}

:::mission ref=K01 kp=MATH-401.C2:tribu retour=S2 titre="Le droit de demander"
Trente chances sur cent de pluie. Tu ranges ton téléphone. Une autre question te vient, presque la même.
--- apres ---
**Une mesure ne répond pas à toutes les questions, seulement aux questions permises.** La liste de ces questions s'appelle une tribu. Trois règles la définissent. Avec elles, tu sauras peser les fractions, un nuage de points, et même comprendre pourquoi un certain ensemble ne pèse rien, ni zéro ni plus.
:::

:::predire ref=K02 kp=MATH-401.C2:mesure titre="Zéro, plus zéro, plus zéro"
Une règle graduée, un trait d'un mètre. Tu l'imagines fait de points, tous sans épaisseur.
--- apres ---
**On additionne une liste, pas une foule.** Une infinité de zéros en liste donne zéro. Les points d'un segment ne tiennent pas dans une liste. Toute la théorie repose sur cette différence.
:::

## Les questions permises {#S2}

:::estompe ref=K03 kp=MATH-401.C2:tribu montrer=0 titre="Deux questions sur un dé"
**L'idée** : combiner deux réponses, et voir ce que l'on sait vraiment séparer.
--- etape but="Croiser" ---
Cherche le nombre présent dans les deux listes.
--- etape but="Les morceaux" ---
Oui ou non, deux fois.
--- etape but="Toutes les questions" ---
Chaque morceau est dedans, ou dehors.
:::

:::piege ref=K04 kp=MATH-401.C2:tribu confiance=oui titre="Rien que A"
Il veut faire simple. Un seul ensemble l'intéresse, il n'en écrit qu'un.
--- apres ---
**Savoir répondre « oui », c'est savoir répondre « non ».** Une tribu ne contient jamais une question sans son contraire. C'est la première règle, et la plus souvent oubliée.
:::

:::exemple ref=K05/3 kp=MATH-401.C2:tribu pourquoi_apres=1 titre="Six morceaux"
Un dé que l'on voit entièrement : 6 morceaux.
--- etape but="Un choix par morceau" ---
Dedans, ou dehors : 2 possibilités pour chacun.
--- etape but="Multiplier" ---
$2^6 = 64$. Le nombre de questions grandit très vite. Avec 20 morceaux, il dépasse déjà un million. On ne les écrit donc jamais toutes : on décrit les morceaux.
:::

:::carte ref=K06 kp=MATH-401.C2:tribu lire=def-tribu titre="Laquelle est complète ?"
Trois familles sur la table. Deux ont un trou. Cherche ce qui manque.
:::

:::predire ref=K07 kp=MATH-401.C2:tribu titre="Un capteur qui parle peu"
Le dé roule dans une boîte fermée. Une lampe s'allume : verte pour pair, rouge pour impair.
--- apres ---
**Une tribu mesure ce que l'on sait.** En finance, celle de demain contient celle d'aujourd'hui, plus un peu. C'est ainsi que l'on écrit, en mathématiques, que l'on ne connaît pas l'avenir.
:::

:::carte ref=K08 kp=MATH-401.C2:tribu titre="S'approcher sans toucher"
Un demi, deux tiers, trois quarts. Le bord avance, avance encore. Où finit-il ?
:::

:::recap refs=P1,K05/1 kp=MATH-401.C2:tribu titre="Compter les questions"
:::

## Additionner sans se tromper {#S3}

:::carte ref=K09 kp=MATH-401.C2:mesure lire=def-mesure titre="Le cahier des charges"
Longueur, aire, nombre de clients, probabilité. Qu'ont-ils tous en commun ?
:::

:::estompe ref=K10 kp=MATH-401.C2:mesure montrer=0 titre="Deux ronds qui se croisent"
**L'idée** : des morceaux séparés, puis une addition.
--- etape but="Ensemble" ---
La partie commune ne doit compter qu'une fois.
--- etape but="A, sans B" ---
Enlève ce qui est partagé.
--- etape but="Dehors" ---
Tout, moins la réunion.
:::

:::piege ref=K11 kp=MATH-401.C2:mesure confiance=oui titre="Café ou thé"
Deux pourcentages, une addition. La diapositive est déjà prête.
--- apres ---
**Avant d'additionner, vérifie que les morceaux sont séparés.** S'ils ne le sont pas, l'addition donne quand même quelque chose de vrai : un maximum. Beaucoup de démonstrations se contentent de ce maximum.
:::

:::exemple ref=K12/3 kp=MATH-401.C2:mesure pourquoi_apres=1 titre="Vingt, quinze et sept"
$A$ mesure 20, $B$ mesure 15, leur partie commune mesure 7.
--- etape but="Additionner" ---
$20 + 15 = 35$. Le morceau commun est compté deux fois.
--- etape but="Corriger" ---
$35 - 7 = 28$. Vérifie avec les trois zones : 13, 7 et 8, qui font bien 28. Quand tu doutes d'une formule, reviens aux morceaux séparés. Ils ne trompent pas.
:::

:::carte ref=K13 kp=MATH-401.C2:mesure titre="Mesurer des morceaux en désordre"
Des intervalles donnés dans n'importe quel ordre, certains l'un sur l'autre. La machine doit trouver leur longueur.
:::

:::predire ref=K14 kp=MATH-401.C2:mesure titre="Tous partis"
Chaque ensemble est infini. On en prend un plus petit, encore infini. Et l'on continue.
--- apres ---
**Même les mesures peuvent trahir une limite.** Il faut une condition : que l'un des ensembles ait une mesure finie. Pour une probabilité, c'est automatique. Le chapitre 4 reprendra cette histoire avec des fonctions.
:::

:::recap refs=P2,K12/1 kp=MATH-401.C2:mesure titre="Réunir sans compter double"
:::

## La longueur nulle {#S4}

:::predire ref=K15 kp=MATH-401.C2:nulle titre="Un parapluie par fraction"
Il va pleuvoir. Chaque fraction doit rester au sec. Tu as une infinité de parapluies, et un seul rouleau de tissu.
--- apres ---
**Une infinité de morceaux peut avoir un total minuscule.** Il suffit qu'ils rétrécissent assez vite. C'est le geste le plus utile du chapitre : pour montrer qu'un ensemble ne pèse rien, on le recouvre avec presque rien.
:::

:::estompe ref=K16 kp=MATH-401.C2:nulle montrer=0 titre="Un dixième de tissu"
**L'idée** : chaque parapluie fait la moitié du précédent.
--- etape but="Les trois premiers" ---
Divise par deux, puis encore par deux.
--- etape but="Tous" ---
Chaque nouveau comble la moitié de ce qui manque.
--- etape but="À l'envers" ---
Pars du total que tu t'autorises.
:::

:::exemple ref=K17/3 kp=MATH-401.C2:nulle pourquoi_apres=1 titre="Trois coupes de dix pour cent"
On retire 10 % de ce qui reste, trois fois.
--- etape but="Ce que l'on garde" ---
90 % à chaque étape, donc un facteur de 0,9.
--- etape but="Trois fois" ---
$0{,}9^3 = 0{,}729$. Avec cent étapes, il resterait moins de trois cent-millièmes. Peu importe la part que l'on retire : si elle est la même à chaque étape, la longueur finit par s'éteindre.
:::

:::manipuler ref=K18 kp=MATH-401.C2:nulle modele=fonction famille=exponentielle u0=1 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=1 niveau=0.125 nom_x="étapes" nom_y="longueur restante" sans=formule masquer=antecedent titre="Couper, encore et encore"
Avance d'étape en étape, et regarde la longueur fondre.
:::

:::carte ref=K19 kp=MATH-401.C2:nulle lire=prop-denombrable titre="Une preuve en cinq gestes"
Les fractions sont partout. Tu vas montrer qu'elles ne pèsent rien.
:::

:::piege ref=K20 kp=MATH-401.C2:nulle confiance=oui titre="Un raccourci trop beau"
Il a bien compris la démonstration. Il l'a même résumée en une phrase. Un mot de trop.
--- apres ---
**« Peu de longueur » et « peu de points » sont deux idées différentes.** L'ensemble de Cantor a autant de points que tout le segment, et ne pèse rien. Le nombre de points ne dit pas la longueur.
:::

:::recap refs=P3,K17/1 kp=MATH-401.C2:nulle titre="Ce qui reste, ce qui fond"
:::

## Un ensemble sans longueur {#S5}

:::predire ref=K21 kp=MATH-401.C2:sans titre="Mesurer tout, vraiment tout ?"
La règle graduée mesure les segments. Les parapluies mesurent les poussières. On voudrait un outil pour le reste.
--- apres ---
**Deux règles raisonnables suffisent à rendre la tâche impossible.** Additionner les morceaux, et ne rien changer en déplaçant : personne ne veut renoncer à cela. On renonce donc à mesurer toutes les parties.
:::

:::estompe ref=K22 kp=MATH-401.C2:sans montrer=0 titre="Des copies à l'infini"
**L'idée** : essayer une longueur, puis une autre, et compter.
--- etape but="Une longueur positive" ---
Combien de copies entrent dans la place disponible ?
--- etape but="Trop de copies" ---
On en a une infinité. Prends-en mille.
--- etape but="La longueur nulle" ---
Une liste de zéros.
:::

:::carte ref=K23 kp=MATH-401.C2:sans lire=prop-vitali titre="Trop, ou rien"
Trop grand pour tout nombre positif. Trop petit pour zéro. Il faut bien conclure.
:::

:::exemple ref=K24/3 kp=MATH-401.C2:sans pourquoi_apres=1 titre="Quatre cents copies"
400 copies égales, dans une longueur de 2.
--- etape but="Partager" ---
$2 \div 400 = 0{,}005$.
--- etape but="Recommencer avec plus" ---
Avec 400 000 copies, on trouve 0,000005. Comme on dispose d'une infinité de copies, la longueur est plus petite que tout nombre positif. Elle ne peut être que nulle. Et c'est là que l'autre moitié de l'argument la rattrape.
:::

:::piege ref=K25 kp=MATH-401.C2:sans confiance=oui titre="Une peur inutile"
Il vient de découvrir qu'un ensemble peut ne pas avoir de longueur. Il regarde ses vieux exercices avec méfiance.
--- apres ---
**Un contre-exemple délimite le terrain, il ne le rend pas dangereux.** Tant que tu pars d'intervalles et que tu n'utilises que les opérations permises, tu restes dans la tribu.
:::

:::carte ref=K26 kp=MATH-401.C2:sans titre="Les fractions ont-elles leur place ?"
On part des intervalles. On autorise le contraire, et les réunions en liste. Jusqu'où va-t-on ?
:::

:::recap refs=P4,K24/1 kp=MATH-401.C2:sans titre="Partager une longueur"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-401.C2:tribu titre="« Une tribu, pour quoi faire ? »"
Le mot intimide. L'idée tient dans une phrase de tous les jours.
--- apres ---
**Traduis avant de définir.** « Ce que l'on sait » dit l'essentiel. Ensuite seulement, donne les trois règles : l'ensemble entier, le contraire, les réunions en liste.
:::

:::carte ref=K28 kp=MATH-401.C2:mesure titre="« Mesure ou probabilité ? »"
Deux mots, deux cours, deux professeurs. On te demande ce qui les sépare.
:::

:::piege ref=K29 kp=MATH-401.C2:nulle confiance=oui titre="« Presque partout »"
Le mot « presque » a l'air vague. En mathématiques, il est précis.
--- apres ---
**Presque partout ne laisse échapper aucune longueur.** Ni 1 %, ni un milliardième. Mais il peut laisser échapper une infinité de points, comme toutes les fractions.
:::

:::carte ref=K30 kp=MATH-401.C2:sans titre="« Pourquoi pas toutes ? »"
La dernière question est la plus naturelle. Elle a occupé les mathématiciens au début du vingtième siècle.
:::

:::recap refs=K24/2 kp=MATH-401.C2:sans titre="Encore des copies"
:::
