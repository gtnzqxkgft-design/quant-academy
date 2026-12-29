## Vingt ans de gagnantes {#S1}

:::presentation
Un backtest peut être faux alors que chaque calcul est juste. L'erreur vient de ce que le programme sait, des titres qu'on lui donne, du nombre de fois où l'on a essayé, ou de données corrigées après coup. Ces quatre biais ont un point commun : ils rendent presque toujours le résultat trop beau.
:::

:::objectifs
- Repérer une information du futur dans une règle.
- Mesurer l'effet des entreprises et des fonds disparus.
- Calculer la chance d'un faux succès après plusieurs essais.
- Ajuster des cours et utiliser des données d'époque.
:::

## La fuite du futur {#S2}

:::definition id=def-fuite titre="Biais d'anticipation"
Une règle anticipe quand elle utilise, à une date, une information qui n'était pas encore connue à cette date. Exemples :
- une moyenne ou un record calculé sur toute la période ;
- un signal calculé avec la clôture, exécuté à cette même clôture ;
- des comptes utilisés avant leur publication ;
- un paramètre réglé sur la période que l'on présente.
:::

:::exemple titre="Gagner sur du hasard"
Une action fait $+1$ % ou $-1$ % chaque jour, à pile ou face. Que gagne un test qui achète seulement les jours de hausse ?

--- solution ---

Un jour sur deux, il gagne 1 %. Les autres jours, rien. En moyenne, 0,5 % par jour, soit 125 % de rendements additionnés sur 250 jours. L'action, elle, n'a aucune direction : tout vient de la fuite.
:::

Le contrôle le plus rapide : retarder tous les signaux d'un jour. Un gain qui disparaît venait du futur.

:::point id=P1 type=nombre reponse="6" unite=%
Trois jours : $+2$ %, $-3$ %, $+1$ %. Un programme qui connaît l'avenir achète avant les hausses et vend à découvert avant les baisses. Quelle somme de rendements affiche-t-il, en % ?
:::

## Les disparus {#S3}

:::definition id=def-survivant titre="Biais du survivant et de sélection"
Le biais du survivant vient d'un univers où manquent les titres disparus : faillites, rachats, sorties d'indice, fonds fermés. Le biais de sélection est plus large : l'univers a été choisi en connaissant la suite.
:::

Le remède : à chaque date, utiliser la liste des titres cotés **à cette date**, avec leur cours jusqu'au dernier jour. Une faillite doit rester dans les comptes, avec sa perte.

:::attention
Une base « gratuite » ne contient souvent que les titres encore cotés. Lis sa description avant de lire ses cours.
:::

:::point id=P2 type=nombre reponse="2" unite=%
Quatre fonds : trois rendent 8 % en moyenne, le quatrième a fermé avec $-16$ %. Quel est le rendement moyen des quatre, en % ?
:::

## La fouille {#S4}

:::propriete id=prop-essais titre="Au moins un faux succès"
Si $N$ stratégies sans valeur sont testées de façon indépendante, chacune au seuil $p$, la probabilité qu'au moins une passe le test est
$$1 - (1 - p)^N.$$
:::

:::demonstration de=prop-essais
Une stratégie sans valeur échoue avec la probabilité $1 - p$. Par indépendance, les $N$ échouent toutes avec la probabilité $(1 - p)^N$. L'événement contraire est « au moins une passe ».
:::

Avec $p = 5$ %, on obtient 40 % pour 10 essais, 64 % pour 20, 92 % pour 50. En pratique, les essais se ressemblent : ils ne sont pas indépendants, et la formule n'est qu'un ordre de grandeur. Deux réflexes : écrire le nombre d'essais, et durcir le seuil. La correction de **Bonferroni** divise $p$ par $N$.

:::point id=P3 type=nombre reponse="3"
Tu testes 60 stratégies sans valeur au seuil de 5 %. Combien sembleront bonnes par hasard, en moyenne ?
:::

## Les données de l'époque {#S5}

:::methode titre="Trois dates à vérifier"
1. La période que le chiffre décrit.
2. Le jour de sa première publication : c'est elle qui compte.
3. Les jours de ses corrections : une donnée d'époque garde toutes les versions.
:::

:::definition id=met-ajuster titre="Cours ajusté"
- Division d'un titre par $k$ : on divise par $k$ tous les cours antérieurs.
- Dividende $D$ : le rendement total du jour est $\dfrac{C_t + D}{C_{t-1}} - 1$.
:::

:::exemple titre="Une fausse chute"
Cours bruts : 100, 110, 11, 12 €. Le titre a été divisé par 10 au troisième jour.

--- solution ---

Cours ajustés : 10, 11, 11, 12. Le troisième jour, le rendement est nul, et non $-90$ %.
:::

:::point id=P4 type=nombre reponse="150" unite=€
Un titre valait 600 € avant une division par 4. Quel cours ajusté notes-tu pour cette ancienne date, en euros ?
:::

## Comme un quant {#S6}

:::exemple titre="Relire un protocole"
« Nous avons testé 200 signaux sur les 500 plus grandes entreprises actuelles, de 2005 à 2025. Le meilleur, avec un seuil réglé sur la période, gagne 18 % par an. » Quels biais vois-tu ?

--- solution ---

Survivant : les entreprises sont choisies aujourd'hui. Fouille : 200 essais, un seul montré. Anticipation : le seuil est réglé sur la période présentée. Reste une question : les données sont-elles d'époque ? Rien ne le dit.
:::

## Récapitulatif {#S7}

:::resume
- Anticipation : savais-tu cela, ce jour-là ?
- Survivant : garde les disparus.
- Fouille : $1 - (1-p)^N$, et note chaque essai.
- Données : la date de publication compte.
- Divisions et dividendes : ajuste.
:::

:::references
- [bailey-2014] couvre : l'effet du nombre de variantes essayées sur la performance d'un backtest ; notice et résumé lus, article non ouvert.
- [mit-18-05] couvre : les probabilités d'événements indépendants, le seuil d'un test et les tests multiples.
:::
