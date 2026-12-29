## Trente-sept jours, pas un de plus {#S1}

:::presentation
Un résultat robuste ne dépend pas d'un détail. Ce chapitre fait passer quatre épreuves à une stratégie : bouger ses réglages, découper le temps, la comparer à des signaux tirés au hasard, puis secouer les hypothèses de frais et de délai. Beaucoup de belles courbes n'y survivent pas, et c'est une bonne nouvelle : mieux vaut le découvrir ici.
:::

:::objectifs
- Distinguer un plateau d'un pic dans le choix d'un réglage.
- Repérer un gain concentré sur quelques jours ou une année.
- Calculer une p-valeur avec des signaux tirés au hasard.
- Refaire un résultat avec des frais doublés et un jour de retard.
:::

## Bouger les réglages {#S2}

:::definition id=def-plateau titre="Plateau et pic"
Un **plateau** est une zone de réglages voisins aux gains proches. Un **pic** est un réglage isolé, bien au-dessus de ses voisins. On juge un réglage par la moyenne de son voisinage :
$$\frac{g_{i-1} + g_i + g_{i+1}}{3}.$$
:::

:::exemple titre="20 jours ou 40 jours"
Gains pour 10, 20, 30, 40 et 50 jours : 1, 14, 3, 9 et 9 %. Quel réglage garder ?

--- solution ---

Autour de 20 jours : $(1 + 14 + 3) \div 3 = 6$ %. Autour de 40 jours : $(3 + 9 + 9) \div 3 = 7$ %. On garde 40 jours.
:::

:::attention
Un plateau écarte la chance d'un réglage, pas une erreur du moteur. Une fuite du futur donne un plateau magnifique.
:::

:::point id=P1 type=nombre reponse="6" unite=%
Un réglage gagne 10 %. Ses deux voisins gagnent 4 % chacun. Quel est le gain moyen des trois, en % ?
:::

## Découper le temps {#S3}

:::definition id=def-periodes titre="Concentration du gain"
La part de la meilleure année est $\dfrac{\max g}{\sum g}$. On calcule aussi le gain **sans** les cinq ou dix meilleurs jours. Une part très élevée signale une stratégie qui a eu lieu une fois.
:::

:::exemple titre="Une moyenne qui cache un arrêt"
9 % par an pendant onze ans, puis 0 % pendant dix ans. Que faut-il annoncer ?

--- solution ---

Pas la moyenne. On montre les deux périodes : la stratégie a peut-être cessé de marcher, parce que d'autres l'utilisent.
:::

Ne retire jamais une période parce qu'elle te dérange. Montre le résultat avec elle, puis sans elle.

:::point id=P2 type=nombre reponse="25" unite=%
En dix ans, une stratégie gagne 40 points, dont 10 la meilleure année. Quelle part du total vient de cette année, en % ?
:::

## Le hasard comme adversaire {#S4}

:::methode titre="Un contrôle au hasard"
1. Mesurer le temps investi et le nombre d'ordres de la stratégie.
2. Tirer $N$ signaux au hasard qui ont les mêmes.
3. Calculer leur gain sur les mêmes cours, avec les mêmes frais.
4. Compter les $k$ tirages au moins aussi bons.
:::

:::definition id=met-hasard titre="Un adversaire juste"
Un signal de contrôle partage tout avec la stratégie, sauf l'idée : même durée investie, même rythme d'ordres, mêmes frais. Décaler le vrai signal dans le temps est une façon simple d'en fabriquer.
:::

:::propriete id=prop-pvaleur titre="p-valeur du contrôle"
$$p = \frac{1 + k}{1 + N}.$$
Si la stratégie n'a pas d'avantage, elle est un tirage parmi $N + 1$, et cette valeur est rarement petite.
:::

Si tu as choisi ton réglage parmi $n$, multiplie cette p-valeur par $n$, ou refais le choix du réglage à l'intérieur de chaque tirage.

:::point id=P3 type=nombre reponse="5" unite=%
Sur 199 signaux tirés au hasard, 9 font au moins aussi bien que ta stratégie. Quelle est la p-valeur, en % ?
:::

## Secouer les hypothèses {#S5}

:::definition id=met-secouer titre="Les secousses habituelles"
- **Frais doublés** : le gain net baisse du montant des frais actuels.
- **Un jour de retard** sur tous les ordres.
- **Un autre univers** : autre pays, autres tailles d'entreprises.
- **Un prix moins bon** : acheter au plus haut du jour, vendre au plus bas.
:::

:::exemple titre="Deux secousses à la suite"
15 % brut, 4 % de frais. Un jour de retard coûte 5 points. Que reste-t-il avec des frais doublés et un jour de retard ?

--- solution ---

$15 - 8 - 5 = 2$ %. On compare ce nombre à un placement sans risque avant de décider.
:::

Pour choisir la somme à placer, beaucoup prévoient une baisse deux fois plus forte que celle du test, puis partent de la perte qu'ils peuvent accepter. Ensuite, on commence avec très peu.

:::point id=P4 type=nombre reponse="5" unite=%
Une stratégie gagne 9 % net, après 4 % de frais. Quel est le gain net si les frais doublent, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="Le tableau d'une page"
Que contient le résumé honnête d'un backtest ?

--- solution ---

1. L'idée, en une phrase, et pourquoi elle marcherait.
2. Le nombre d'essais effectués.
3. Le Sharpe, sa durée, son erreur type.
4. Le gain par année, et sans les meilleurs jours.
5. La p-valeur face au hasard.
6. Le gain avec des frais doublés et un jour de retard.
7. Les contrôles ratés.
:::

## Récapitulatif {#S7}

:::resume
- Un plateau vaut mieux qu'un pic.
- Le gain vient-il de partout, ou d'un seul moment ?
- Le hasard joue avec les mêmes règles que toi.
- Frais doublés, un jour de retard : que reste-t-il ?
- Commence petit, compare au test.
:::

:::references
- [mit-18-05] couvre : les tests d'hypothèse, la p-valeur et la probabilité d'événements répétés.
- [bailey-2014] couvre : le risque de garder le meilleur de nombreux essais ; notice et résumé lus, article non ouvert.
- [python-tutoriel-fr] couvre : les tranches, le tri et les boucles des programmes.
:::
