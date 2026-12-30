## La flaque revient {#S1}

:::presentation
Réparer remet en marche. Corriger empêche de recommencer. Ce chapitre va du plus gros problème à sa cause : trier, remonter, écarter les fausses pistes, puis vérifier par un essai. Une règle le traverse : on cherche ce qui a rendu l'erreur possible, pas qui punir. Les ateliers et les nombres sont des exemples fictifs.
:::

:::objectifs
- Trier des défauts par nombre, puis par coût, et choisir par quoi commencer.
- Remonter d'un défaut à une cause sur laquelle on peut agir.
- Comparer des taux, et séparer deux causes qui arrivent ensemble.
- Vérifier une cause par un essai, en comptant ce qu'on attendait sans elle.
:::

## Par quoi commencer {#S2}

:::definition id=def-pareto titre="Diagramme de Pareto"
Des barres rangées de la plus haute à la plus basse, une par sorte de défaut. On en fait deux : un en nombre, un en euros. La part des premières barres dit si quelques sortes pèsent plus que toutes les autres.
:::

:::attention
« 80 % des problèmes viennent de 20 % des causes » est une image utile. Ce n'est pas une loi. On compte dans son propre atelier avant de s'en servir.
:::

:::point id=P1 type=nombre reponse="75" unite="%"
200 défauts, dont 90 rayures et 60 étiquettes de travers. Quelle part font ces deux sortes ensemble, en % ?
:::

## Remonter la chaîne {#S3}

:::methode titre="Les « pourquoi »"
1. Écris le défaut avec un fait : quoi, où, quand, combien.
2. Demande ce qui s'est passé juste avant. Réponds avec un fait, pas avec une opinion.
3. Recommence sur la réponse. S'il y a plusieurs réponses, ouvre plusieurs branches.
4. Arrête-toi quand tu tiens une cause où tu peux agir.

Le nombre cinq, dans « cinq pourquoi », est une habitude. Il en faut parfois trois, parfois sept.
:::

:::attention
« Erreur humaine » n'est pas une fin. Tout le monde se trompe. La question utile est : qu'est-ce qui rendait cette erreur facile, et comment la rendre difficile ?
:::

:::point id=P2 type=nombre reponse="1110" unite="€"
Une pompe à 90 € évite 3 pannes par an, à 400 € l'une. Combien gagnes-tu la première année ?
:::

## Écarter les fausses causes {#S4}

:::propriete id=prop-melange titre="Un taux moyen peut bouger tout seul"
Une machine A rate une part $a$ de ses pièces, une machine B une part $b$. Si B reçoit une part $p$ du travail, le taux de l'atelier vaut

$$a (1 - p) + b p$$

Il change quand $p$ change, même si $a$ et $b$ restent les mêmes.
:::

:::demonstration de=prop-melange
Sur $N$ pièces, B en fait $N p$ et en rate $N p b$. A en fait $N (1 - p)$ et en rate $N (1 - p) a$. On additionne, puis on divise par $N$.
:::

:::methode titre="Séparer deux suspects"
1. Cherche ce qui a changé au même moment. Il y a rarement une seule chose.
2. Compare des pièces qui se ressemblent en tout, sauf sur un point.
3. Regarde un endroit où ce changement n'a pas eu lieu.
:::

:::point id=P3 type=nombre reponse="4" unite="points"
Machine A : 5 défauts pour 250 pièces. Machine B : 6 défauts pour 100 pièces. Quel est l'écart entre les deux taux, en points de % ?
:::

## Vérifier par un essai {#S5}

:::definition id=def-attendus titre="Défauts attendus sans effet"
Si le taux habituel est $t$ et que l'essai porte sur $n$ pièces, on attend environ $n t$ défauts quand l'idée ne change rien. On compare le compte réel à ce nombre.
:::

:::propriete id=prop-zero titre="Aucun défaut, par chance"
Si chaque pièce a la même probabilité $t$ d'être mauvaise, indépendamment des autres, la probabilité de ne voir aucun défaut sur $n$ pièces vaut

$$(1 - t)^n$$

Avec $t = 2$ % et $n = 20$, elle vaut environ 67 % : zéro défaut ne prouve rien.
:::

:::methode titre="Un essai honnête"
1. Écris avant ce que tu attends, avec et sans effet.
2. Change une seule chose.
3. Prends assez de pièces pour voir la différence.
4. Si c'est sans danger, remets l'ancien réglage et regarde si le défaut revient.
:::

:::point id=P4 type=nombre reponse="10" unite="défauts"
D'habitude, 4 % de défauts. Tu essaies ton idée sur 250 pièces. Combien de défauts attends-tu si elle ne change rien ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Un défaut revient chaque semaine. Que faites-vous ? »"
On montre un ordre, et une preuve.

--- solution ---

« D'abord, je protège le client : je trie. Ensuite, je compte combien de fois il arrive, combien il coûte, sur quelle machine et à quelle heure. Je remonte la chaîne avec l'équipe du poste. Quand j'ai une cause probable, j'annonce un nombre : si j'ai raison, on passera de 20 défauts à moins de 5 sur 500 pièces. Je change une seule chose, et je compte. Ma limite : un essai court peut tromper. Je continue donc à compter plusieurs semaines après. »
:::

## Récapitulatif {#S7}

:::resume
- On classe les défauts en nombre, puis en euros.
- On remonte de fait en fait, jusqu'à une cause où l'on peut agir.
- « Erreur humaine » ouvre une question. Elle ne ferme pas le dossier.
- On compare des taux, sur des pièces qui se ressemblent.
- On prédit un nombre, on change une seule chose, on compte.
:::

:::references
- [openclassrooms-amelioration] couvre : les méthodes d'amélioration continue. En français.
- [mit-16-660j] couvre : l'amélioration d'un système de production ou de service. En anglais.
- [toyota-systeme-production] couvre : remonter à la cause d'un arrêt. En anglais.
:::
