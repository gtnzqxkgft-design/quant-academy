## Quatre numéros de série {#S1}

:::presentation
On observe un échantillon, et l'on veut deviner un nombre inconnu : une moyenne, une variance, une taille. Plusieurs recettes sont possibles. Ce chapitre donne de quoi les juger : visent-elles juste, tremblent-elles beaucoup, et finissent-elles par trouver quand les données s'accumulent ?
:::

:::objectifs
- Calculer le biais d'un estimateur simple.
- Comparer deux estimateurs avec l'erreur quadratique moyenne.
- Expliquer la division par $n - 1$ dans la variance.
- Rétrécir une estimation faite sur peu de données.
:::

L'histoire des drones est fictive ; la méthode a vraiment servi pendant la Seconde Guerre mondiale.

## Viser juste {#S2}

:::definition id=def-biais titre="Estimateur et biais"
Un estimateur $T$ d'un nombre inconnu $\theta$ est une statistique, calculée sur l'échantillon. Son biais est $b(T) = E(T) - \theta$. On dit que $T$ est sans biais quand $E(T) = \theta$.
:::

:::exemple titre="Trois drones, deux trouvés"
On tire deux numéros différents parmi $1$, $2$ et $3$, et l'on note $m$ le plus grand.

--- solution ---
$m$ vaut $2$ une fois sur trois, et $3$ deux fois sur trois : $E(m) = \frac{2 + 3 + 3}{3} = \frac83$. Le biais vaut $\frac83 - 3 = -\frac13$. La recette $\frac32 m - 1$ a pour espérance $\frac32 \times \frac83 - 1 = 3$ : elle est sans biais.
:::

De façon générale, avec $k$ numéros tirés sans remise parmi $1, \dots, N$, l'estimateur $m \times \frac{k+1}{k} - 1$ est sans biais ; ce résultat est admis ici.

:::point id=P1 type=nombre reponse="-3"
La vraie valeur est $50$. Un estimateur donne $47$ en moyenne. Quel est son biais ?
:::

## Viser serré {#S3}

:::propriete id=prop-eqm titre="Erreur quadratique moyenne"
$$E\left((T - \theta)^2\right) = b(T)^2 + V(T).$$
:::

:::demonstration de=prop-eqm
On écrit $T - \theta = (T - E(T)) + b(T)$. On développe : $E\left((T - E(T))^2\right) + 2b(T)\,E(T - E(T)) + b(T)^2$. Le premier terme est la variance, et le deuxième est nul car $E(T - E(T)) = 0$.
:::

:::point id=P2 type=nombre reponse="9"
Un estimateur a un biais de $2$ et une variance de $5$. Quelle est son erreur quadratique moyenne ?
:::

## Pourquoi n moins un ? {#S4}

:::propriete id=prop-corrigee titre="Variance empirique corrigée"
Pour un échantillon indépendant de variance $\sigma^2$, avec $n \geq 2$, $S^2 = \frac{1}{n-1}\sum (X_i - \bar{X})^2$ est un estimateur sans biais de $\sigma^2$.
:::

:::demonstration de=prop-corrigee
En développant autour de $\mu$, on obtient $\sum (X_i - \bar{X})^2 = \sum (X_i - \mu)^2 - n(\bar{X} - \mu)^2$. En espérance, le premier terme vaut $n\sigma^2$, et le second $n \times \frac{\sigma^2}{n} = \sigma^2$. Il reste $(n - 1)\sigma^2$ : on divise donc par $n - 1$. En divisant par $n$, on trouverait $\frac{n-1}{n}\sigma^2$, trop petit.
:::

:::point id=P3 type=nombre reponse="4"
Sur $10$ mesures, la somme des écarts au carré à leur moyenne vaut $36$. Quelle est la variance corrigée ?
:::

## Se tromper exprès {#S5}

:::definition id=def-retrecir titre="Rétrécir une estimation"
On remplace une mesure bruyante $x$ par $w x + (1 - w) m$, où $m$ est une valeur de référence, par exemple la moyenne d'un groupe, et $w$ un poids entre $0$ et $1$. Moins on a de données, plus $w$ est petit. On ajoute un peu de biais, on retire beaucoup de variance.
:::

:::point id=P4 type=nombre reponse="4.4"
Une mesure bruyante vaut $10$, et la moyenne du groupe $2$. On donne un poids de $0{,}3$ à la mesure. Quelle est l'estimation rétrécie ?
:::

## Avec beaucoup de données {#S6}

:::definition id=def-convergent titre="Estimateur convergent"
Un estimateur est convergent si, pour toute marge fixée, la probabilité qu'il s'éloigne de $\theta$ de plus que cette marge tend vers $0$ quand $n$ grandit. Il suffit pour cela que son biais et sa variance tendent tous les deux vers $0$.
:::

:::attention
Si toutes les mesures portent la même erreur, en avoir davantage ne change rien : on devient plus précis autour d'une valeur fausse.
:::

## Comme un quant {#S7}

:::finance sans_donnees="nombres fictifs, pour montrer le geste"
Estimer le rendement moyen d'une action est très bruyant. Beaucoup de gérants rétrécissent donc ces moyennes vers une valeur commune avant de construire un portefeuille : sans cela, le calcul mise surtout sur les actions qui ont eu de la chance.
:::

:::resume
- Biais : ce que la recette donne en moyenne, moins la vérité.
- Erreur quadratique moyenne : biais au carré, plus variance.
- Un petit biais peut valoir mieux qu'un grand tremblement.
- On divise par $n - 1$, car la moyenne vient des mêmes données.
- Des données de plus réduisent la variance, pas un instrument faux.
:::

:::references
- [mit-18-05] couvre : l'estimation et ses erreurs ; cours gratuit, en anglais.
- [bertsekas-tsitsiklis] couvre : les estimateurs, leur biais et leur variance ; en anglais.
:::
