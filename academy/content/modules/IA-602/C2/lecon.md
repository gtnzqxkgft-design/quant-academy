## Zéro résultat {#S1}

:::presentation
Avant de mesurer, il faut savoir ce que d'autres ont déjà mesuré. Tu apprends à écrire une recherche d'articles qu'un camarade peut relancer, à estimer ce qu'elle a manqué, à suivre les citations sans prendre la popularité pour une preuve, et à choisir une lacune qui vaut un mois de travail.
:::

:::objectifs
- Écrire une requête, ses critères de tri et son journal.
- Estimer le nombre d'articles manqués, et dire quand l'estimation trompe.
- Remonter une citation jusqu'à une mesure.
- Dessiner la carte des réponses, et justifier le choix d'une lacune.
:::

## Une recherche que l'on peut refaire {#S2}

:::definition id=def-requete titre="Requête et journal"
Une **requête** est le texte exact tapé dans une base d'articles. Les synonymes d'une même idée sont reliés par OU, les idées différentes par ET. Le **journal** de recherche note la base et sa plateforme, la requête, les filtres, la date, le nombre de résultats, les critères de tri et le motif de chaque exclusion.
:::

Pour la question « un petit modèle résiste-t-il au bruit ? », l'idée de la requête est :

```text
(petit OU compact OU léger)
ET (bruit OU erreur)
```

La plupart des articles d'intelligence artificielle sont écrits en anglais, et beaucoup de bases attendent `OR` pour OU et `AND` pour ET. On tape donc plutôt :

```text
(small OR compact
 OR lightweight)
AND (noise OR error)
```

Chaque base a sa syntaxe : guillemets, parenthèses, champs de recherche. Lis sa page d'aide, et recopie dans le journal ce que tu as vraiment tapé.

:::definition id=def-criteres titre="Critères de tri"
Un **critère d'inclusion** dit ce qu'un article doit avoir pour être gardé. Un **critère d'exclusion** dit ce qui le fait écarter. Dans ce chapitre, un article **utile** est un article qui passe ces critères.
:::

:::exemple titre="Trier avec des critères écrits"
Inclusion : l'article mesure lui-même un gain, sur un petit modèle. Exclusion : les essais portent sur moins de 30 phrases. Que fais-tu d'un article qui mesure un gain négatif sur un petit modèle, avec 200 phrases ? Et d'un article favorable, avec 12 phrases ?

--- solution ---

Le premier est gardé : il passe les critères, et son résultat n'en fait pas partie. Le second est écarté, avec son motif dans le journal : « 12 phrases, moins de 30 ». Le seuil de 30 est un choix, que l'on peut discuter. Comme il est écrit, un camarade qui en préfère un autre sait quels articles reprendre.
:::

Une équipe a relancé les 453 recherches de 100 revues systématiques, des articles qui rassemblent les travaux sur une question. Une seule revue a pu être refaite en entier, à 10 % près sur le nombre de résultats. Avec une tolérance de 5 %, il n'en reste aucune. Cela ne prouve pas que les autres concluent faux : cela empêche de vérifier leur recherche.

:::methode titre="Écrire un journal utile"
1. Écris les critères de tri avant de voir la liste.
2. Recopie la requête, sans la résumer.
3. Note la base, la plateforme, les filtres, la date et le total.
4. Garde la liste elle-même, avec le motif de chaque exclusion.
5. Écris la tolérance que tu acceptes, avant de relancer.
6. Demande à un camarade de refaire la recherche et le tri avec ton seul journal.
:::

:::point id=P1 type=nombre reponse="5" unite="%"
Ton journal annonce 240 résultats. Un camarade relance la requête et en trouve 252. De combien s'écarte-t-il de ton nombre, en % ?
:::

## Combien d'articles manquent ? {#S3}

Le **rappel** est la part des articles utiles que la recherche a trouvés. La **précision** est la part des articles trouvés qui sont utiles. La précision se calcule en triant la liste. Le rappel demande de connaître ce que l'on n'a pas vu : on l'estime avec des articles témoins, ou avec une seconde recherche.

Les **articles témoins** sont des articles utiles, choisis sans la requête que l'on veut juger. Ils doivent ressembler à l'ensemble des articles utiles, y compris les peu cités. Une liste faite seulement d'articles connus se retrouve facilement : elle donne un rappel trop haut.

:::propriete id=prop-total titre="Estimer le total avec deux recherches"
La recherche A trouve $a$ articles utiles, la recherche B en trouve $b$, et $c$ sont communs, avec $c > 0$. Si être dans B ne change pas la chance d'être dans A, le nombre total d'articles utiles vaut à peu près $\frac{a \times b}{c}$.
:::

:::exemple titre="D'où vient cette règle"
A trouve 45 articles, B en trouve 40, et 30 sont communs. Combien en existe-t-il ?

--- solution ---

Dans la liste B, A a retrouvé $30 / 40 = 0{,}75$. La liste B sert d'échantillon : on suppose que A attrape aussi 75 % de tous les articles utiles. Donc $45 = 0{,}75 \times N$, et $N = 60$. On en a vu $45 + 40 - 30 = 55$. Il en manquerait 5.
:::

:::attention
Quand $c$ est petit, l'estimation est très instable. Deux listes de 20 articles avec 2 communs donnent 200. Avec 1 commun, on obtient 400 ; avec 3, environ 133. Un seul article change tout : donne alors un ordre de grandeur, avec ces valeurs voisines, et pas un nombre isolé.
:::

La règle suppose qu'être dans B ne change pas la chance d'être dans A. Cette condition peut manquer dans les deux sens.

- **Être dans B augmente la chance d'être dans A.** Des articles sont faciles à trouver pour les deux recherches à la fois. Les communs sont trop nombreux, et le total estimé est trop bas.
- **Être dans B diminue la chance d'être dans A.** Les deux recherches visent des articles différents, par exemple les textes courts et les textes longs. Les communs sont trop rares, et le total estimé est trop haut.

Voici un cas inventé du premier type, où l'on connaît la vérité : 100 articles utiles, 40 célèbres et 60 obscurs. Chaque recherche trouve 90 % des célèbres et 10 % des obscurs.

```python
a = 40 * 0.9 + 60 * 0.1
c = 40 * 0.81 + 60 * 0.01
print(round(a * a / c))
```

Le programme affiche :

```text
53
```

On a vu 51 articles, on en estime 53, et il en existe 100. L'estimation dit que le travail est presque fini, alors que la moitié manque. Dans ce premier cas seulement, le résultat se lit comme un minimum probable.

:::methode titre="Choisir la seconde recherche"
1. Garde la même question et les mêmes critères de tri.
2. Change la façon de trouver : autres synonymes, autre base, autre point de départ.
3. Demande-toi si un article trouvé par B avait plus de chances, ou moins de chances, d'être trouvé par A.
4. Écris dans quel sens l'estimation peut se tromper.
5. Ne t'arrête pas après une seule requête pauvre : attends que plusieurs recherches différentes n'apportent presque plus rien.
:::

:::point id=P2 type=nombre reponse="54"
La recherche A trouve 36 articles utiles, la recherche B en trouve 30, et 20 sont communs. Les deux sont indépendantes. Combien d'articles utiles existe-t-il, à peu près ?
:::

## Suivre les citations {#S4}

:::definition id=def-boule titre="Boule de neige"
Suivre les citations **en arrière**, c'est lire ce qu'un article cite. Les suivre **en avant**, c'est chercher les articles qui le citent. On recommence avec chaque article trouvé.
:::

La boule de neige trouve des articles que tes mots n'auraient pas ramenés. Elle a aussi un défaut : elle passe par les articles que l'on cite, et l'on ne cite pas tout le monde de la même façon. Steven Greenberg a étudié les citations autour d'une croyance sur une maladie musculaire. Dans un groupe d'articles suivi de près, 94 % des 214 citations allaient aux travaux favorables, alors que d'autres trouvaient peu ou pas de la protéine en cause.

:::methode titre="Voir l'autre partie de la carte"
1. Cherche par mots, sans partir d'un article connu.
2. Ajoute des mots de l'échec : « absence », « sans effet », « non reproduit », et leurs équivalents anglais.
3. Lis quelques articles peu cités, tirés au hasard dans ta liste.
4. Pour chaque affirmation importante, remonte jusqu'à la mesure.
:::

:::attention
Un article très cité n'est ni prouvé ni suspect. Le nombre de citations mesure l'attention. La preuve est dans la mesure, et chez ceux qui l'ont refaite.
:::

:::point id=P3 type=nombre reponse="30"
Dans un domaine inventé, 60 % des articles sont favorables à une idée. Sur 50 citations, 45 vont à ces articles. Combien en recevraient-ils si chaque article était cité autant que les autres ?
:::

## La carte et la lacune {#S5}

:::definition id=def-carte titre="Carte des réponses"
Une **carte des réponses** est un tableau. Chaque ligne est une méthode ou une hypothèse, chaque colonne une condition d'essai. Chaque case contient les mesures trouvées, avec leur marge d'erreur et leur nombre d'essais. Une **lacune** est une case où la réponse manque, ou reste disputée.
:::

On commence par une fiche par article. Voici six fiches inventées, sur deux méthodes contre le bruit, un filtre et un vote :

- Article 1 : filtre, textes courts, gain +2 ± 1, 100 essais, mesuré ici.
- Article 2 : filtre, textes courts, gain +4 ± 1, 100 essais, mesuré ici.
- Article 3 : filtre, textes courts, gain +4, cite l'article 2 sans mesurer.
- Article 4 : filtre, textes longs, gain +3 ± 1, 400 essais, mesuré ici.
- Article 5 : filtre, textes longs, gain −1 ± 1, 400 essais, mesuré ici.
- Article 6 : vote, textes courts, gain 0 ± 3, 40 essais, mesuré ici.

On range ensuite chaque mesure dans sa case. `n100` veut dire « 100 essais » :

```text
        courts     longs
filtre  +2±1 n100  +3±1 n400
        +4±1 n100  -1±1 n400
vote     0±3 n40   vide
```

L'article 3 n'apparaît pas : il répète une mesure déjà rangée.

:::exemple titre="Lire la carte et justifier une lacune"
Tu as un mois et un ordinateur portable. Quelle case choisis-tu ?

--- solution ---

« Filtre, courts » : deux gains positifs, dont les marges se touchent. Un essai de plus changerait peu de choses. « Vote, courts » : la marge va de −3 à +3, on ne sait presque rien. « Vote, longs » : rien trouvé, à vérifier par une recherche ciblée. « Filtre, longs » : deux mesures avec beaucoup d'essais se contredisent, de +2 à +4 contre −2 à 0.

Une justification possible : « On sait que le filtre aide sur les textes courts. On ignore s'il aide ou s'il nuit sur les textes longs, car deux mesures sérieuses se contredisent. Selon la réponse, on le garderait ou on le couperait sur ces textes. Je compare d'abord leurs conditions d'essai, puis je refais l'essai dans les deux. » Si cet essai dépassait tes moyens, « vote, courts » deviendrait un bon choix.
:::

On est tenté de compter les votes : tant d'articles pour, tant contre. Ce compte trompe de deux façons.

La première : des essais trop petits disent chacun « pas net », alors que leur réunion est nette. Quatre gains de 2,3, 2,0, 2,2 et 1,9 points, avec chacun une erreur type de 1,2, restent tous sous deux erreurs types. Leur moyenne vaut 2,1, avec une erreur type de $1{,}2 / \sqrt{4} = 0{,}6$ : elle est à 3,5 erreurs types de zéro. Ce calcul suppose des essais indépendants, comparables, et une carte complète.

La seconde : les échecs sont souvent moins publiés. Dans un exemple inventé, une méthode sans effet a 9 succès dus au hasard et 110 échecs, dont 11 publiés. La carte montre alors 45 % d'articles favorables.

:::methode titre="Dessiner la carte, puis choisir"
1. Écris une fiche par article : méthode, condition, gain, marge, nombre d'essais, source de la mesure.
2. Range une ligne par mesure, pas une ligne par article.
3. Vérifie la lacune : relance une recherche ciblée sur cette case.
4. Dis à quoi sert la réponse : quelle décision changerait ?
5. Compare l'essai nécessaire à ton temps et à tes machines.
:::

:::point id=P4 type=nombre reponse="5"
Une carte a 3 méthodes et 4 langues. Tu y ranges 9 articles, chacun dans une seule case. Deux cases contiennent deux articles, les autres un au plus. Combien de cases sont vides ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Résumez l'état de l'art en une minute »"
Tu as trouvé douze articles sur ta question : neuf favorables, trois défavorables. Que dis-tu ?

--- solution ---

Raisonne d'abord. Neuf contre trois est un vote, pas une réponse. Combien de mesures différentes y a-t-il derrière ces douze articles ? Les trois défavorables ont-ils les mêmes conditions d'essai ? Des échecs ont-ils pu rester non publiés ?

Puis dis-le en peu de mots : « Douze articles, mais seulement cinq mesures indépendantes, et elles s'accordent sur les textes courts. Sur les textes longs, deux mesures se contredisent, et c'est cette case que j'étudie. Ma requête, sa date et mes critères de tri sont en annexe. »
:::

## Récapitulatif {#S7}

:::resume
- « Rien trouvé » n'a de sens qu'avec la requête, la base et la date.
- Les critères de tri s'écrivent avant de voir la liste.
- Deux recherches estiment le total : $\frac{a \times b}{c}$.
- Trop bas si elles voient les mêmes articles faciles.
- Une citation répète une mesure, elle ne la refait pas.
- Une bonne lacune est vérifiée, utile et à ta portée.
:::

:::references
- [rethlefsen-2023] couvre : la tentative de relancer les 453 recherches de 100 revues systématiques. En anglais.
- [greenberg-2009-texte] couvre : la part de 94 % des 214 citations qui vont aux articles favorables. En anglais.
- [greenberg-2009] couvre : le résumé de l'étude du réseau de citations. En anglais.
:::
