## Un virgule deux point d'écart {#S1}

:::presentation
Tu refais une figure, et ton chiffre n'est pas le leur. Avant de parler d'erreur, il faut savoir ce que l'article n'a pas dit, de combien un essai varie, et quelle affirmation est en jeu. Tu apprends à le faire dans cet ordre, puis à l'écrire sans dire plus que tes essais.
:::

:::objectifs
- Lister ce qui manque pour refaire une figure.
- Calculer une tolérance à partir du bruit, avant l'essai, pour un score et pour un gain.
- Chercher la cause d'un écart sans tout tester.
- Décider quand un écart est un échec, et le dire avec son critère.
:::

## Ce qui manque à la figure {#S2}

:::definition id=def-manque titre="Un détail absent"
Un détail est absent si deux personnes soigneuses, avec le même article, peuvent taper deux valeurs différentes. Il compte si ce choix déplace le résultat de plus que le bruit.
:::

:::methode titre="La liste à remplir pour une figure"
1. Les données : quelle version, quelle découpe, quels exemples retirés ?
2. L'entraînement : taux d'apprentissage, taille des lots, nombre de passages, règle d'arrêt.
3. Le hasard : combien d'essais, avec quelles graines ?
4. La mesure : quel score, au dernier passage ou au meilleur, choisi sur quelles données ?
5. Le dessin : courbe lissée ou non, bande en écart-type ou en erreur type ?
6. Les outils : quelles versions, quelle commande ?
:::

:::exemple titre="Relever les trous d'un extrait"
Extrait inventé : « Nous entraînons le modèle sur la base D pendant 20 passages, avec un taux d'apprentissage de 0,1. » Légende : « Figure 4. Score sur le test après chaque passage. Courbe lissée. » Que manque-t-il ?

--- solution ---

1. Données : la base est nommée. Sa version et sa découpe manquent.
2. Entraînement : les passages et le taux sont donnés. La taille des lots manque.
3. Hasard : rien n'est dit, ni le nombre d'essais, ni les graines. La courbe vient peut-être d'un seul essai.
4. Mesure : on sait où et quand. On ne sait pas quel score.
5. Dessin : la courbe est lissée, sans dire quelle part de l'ancienne valeur est gardée.
6. Outils : rien, ni les versions, ni la commande.

On cherche ensuite chaque absent en annexe et dans le code. Pour ce qui reste, on écrit à côté du trou la valeur choisie, et pourquoi.
:::

Reproduire, c'est relancer le même programme sur les mêmes données. Répliquer, c'est poser la même question avec un nouveau programme ou de nouvelles données. Ces mots changent selon les domaines : dis plutôt ce que tu as gardé.

:::point id=P1 type=nombre reponse="30"
Trois détails manquent. Ils ont 5, 3 et 2 valeurs plausibles. Combien de versions de l'expérience sont possibles ?
:::

## Une tolérance fixée avant {#S3}

:::propriete id=prop-tol titre="Le bruit d'une comparaison"
Un essai varie avec un écart-type $\sigma$. Les auteurs donnent la moyenne de $n$ essais, toi celle de $m$ essais, tous indépendants. L'écart-type de la différence des deux moyennes vaut $\sigma \sqrt{\frac{1}{n} + \frac{1}{m}}$. On prend ici comme tolérance le double de ce nombre.
:::

:::demonstration de=prop-tol
La somme de $n$ essais indépendants a pour variance $n\sigma^2$. Diviser une variable par $n$ divise sa variance par $n^2$ : la moyenne des auteurs a donc pour variance $\sigma^2 / n$. De même, la tienne a pour variance $\sigma^2 / m$. Les deux moyennes sont indépendantes. La variance de leur différence est la somme des variances, car le signe moins disparaît au carré : $\sigma^2 / n + \sigma^2 / m$. On prend la racine.
:::

Pourquoi le double ? Si le bruit suit à peu près une courbe en cloche, et si les deux programmes font la même chose, environ 19 écarts sur 20 restent sous cette limite. Un écart sur vingt la dépasse donc par hasard. Et quand $\sigma$ est estimé sur très peu d'essais, la limite elle-même est incertaine.

Souvent, l'article n'affirme pas un score mais un gain : « A bat B de 4 points ». Il faut alors comparer deux gains, et le bruit est plus grand.

:::propriete id=prop-gain titre="La tolérance d'un gain"
Les auteurs font $n$ essais par méthode, toi $m$ essais par méthode, tous indépendants, avec le même écart-type $\sigma$. La tolérance sur l'écart entre les deux gains vaut $2\sigma \sqrt{\frac{2}{n} + \frac{2}{m}}$, soit $\sqrt{2}$ fois celle d'un score.
:::

:::demonstration de=prop-gain
Leur gain est la différence de deux moyennes de $n$ essais : sa variance vaut $\sigma^2 / n + \sigma^2 / n = 2\sigma^2 / n$. Le tien a pour variance $2\sigma^2 / m$. L'écart entre les deux gains mêle donc quatre moyennes, et sa variance vaut $2\sigma^2 / n + 2\sigma^2 / m$. C'est deux fois celle d'un écart entre deux scores. On prend la racine, puis le double : la tolérance est multipliée par $\sqrt{2}$.
:::

Si A et B sont lancées avec les mêmes graines, leurs scores peuvent être liés, et cette formule ne convient plus. On calcule alors le gain graine par graine, et l'on mesure l'écart-type de ces gains.

:::attention
Un écart sous la tolérance ne prouve pas l'égalité. Avec un seul essai par méthode de chaque côté et un écart-type de 3 points, la tolérance sur le gain vaut 12 points : un gain annoncé de 2 points pourrait être nul sans que ce contrôle le voie. Avant de lancer, compare au gain annoncé la tolérance du gain, pas celle d'un score.
:::

:::exemple titre="Deux scores passent, l'affirmation tombe"
Article inventé : A 82, B 78. Ta copie : A 80,5, B 79,5. La tolérance est de 2 points par score. Les quatre moyennes sont indépendantes, avec le même bruit. Que conclure ?

--- solution ---

Chaque score est à 1,5 point du sien : les deux passent. Mais l'article affirme un gain de 4 points, et tu en trouves 1. L'écart entre les gains vaut 3 points. Sa tolérance vaut $2 \times \sqrt{2}$, environ 2,8 points. L'écart la dépasse : le gain annoncé n'est pas retrouvé, selon cette règle. Comme c'est de peu, d'autres essais rendraient le verdict plus net. Un contrôle sur les scores seuls aurait laissé passer ce cas.
:::

:::point id=P2 type=nombre reponse="5"
L'écart-type de la moyenne des auteurs vaut 3 points, celui de ta moyenne 4 points. Les essais sont indépendants. Quel est l'écart-type de la différence, en points ?
:::

## D'où vient l'écart {#S4}

:::methode titre="Chercher sans se perdre"
1. Retrouve d'abord la méthode simple du même tableau. Si elle est fausse aussi, cherche dans les données et la mesure.
2. Compte les exemples, et cherche ceux qui sont à la fois dans le test et dans l'entraînement.
3. Vérifie que vous lisez la courbe de la même façon : dernier passage ou meilleur.
4. Si tu as leur programme, remplace la moitié du tien par le leur, et regarde de quel côté l'écart reste.
5. Note chaque correction et les points qu'elle rend.
:::

Couper en deux va vite : 80 suspects demandent au pire 7 étapes pour n'en garder qu'un. La règle suppose deux choses.

- **Un seul coupable.** Avec deux erreurs qui se compensent, l'écart est nul au départ, et l'on ne cherche même pas : d'où l'intérêt de comparer plusieurs nombres.
- **Un verdict sûr à chaque étape.** Si l'écart n'est pas bien plus grand que le bruit, un essai unique peut faire écarter la mauvaise moitié. Toutes les étapes suivantes cherchent alors au mauvais endroit.

Sept est donc un nombre d'étapes, pas toujours un nombre d'essais. Si chaque étape demande 8 graines pour la version testée, il faut $7 \times 8 = 56$ essais.

:::point id=P3 type=nombre reponse="60" unite="%"
Ton score est 5 points trop bas. La découpe corrigée en rend 2, la mesure corrigée 1. Quelle part de l'écart est expliquée, en % ?
:::

## Compter et dire {#S5}

:::propriete id=prop-seuil titre="Un seuil plus dur ne fait pas monter le taux"
Sur les mêmes essais, si le seuil de réussite augmente, le taux de réussite baisse ou reste égal.
:::

:::demonstration de=prop-seuil
Prends deux seuils, $s$ et $t$, avec $s$ plus petit que $t$. Un article qui atteint $t$ atteint aussi $s$. Les réussites au seuil $t$ font donc partie des réussites au seuil $s$ : elles ne peuvent pas être plus nombreuses. Le total d'articles est le même, donc le taux non plus ne peut pas monter.
:::

Edward Raff a essayé de recoder 255 articles d'apprentissage automatique sans regarder le code des auteurs. Son seuil : au moins 75 % des affirmations confirmées. Résultat : 162 réussites, soit 63,5 %, et 93 échecs. Les articles qui précisent plus de paramètres se refont plus souvent. C'est un lien statistique, pas une preuve de cause.

En psychologie, le bilan de cent études refaites, publié en 2015, donne de 36 à 47 % de réussites selon le critère, d'après ses critiques. La réponse à ces critiques parle d'environ 40 sur 100. Un taux sans son critère est donc une phrase incomplète.

:::attention
« Non refait » ne veut pas dire « faux ». La cause peut être un détail absent, une erreur de ta part, le hasard, ou une erreur des auteurs. Écris celles que tu as écartées, et comment.
:::

:::point id=P4 type=nombre reponse="18"
Un article contient 24 affirmations. Il est refait si au moins 75 % sont confirmées. Combien faut-il en confirmer, au minimum ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Peut-on se fier à cet article ? »"
Article inventé : un gain de 3 points sur la méthode simple, avec huit essais par méthode. Ta copie, avec huit essais par méthode aussi, donne un gain de 1 point. Tous les essais sont indépendants, avec le même bruit. Ta tolérance sur l'écart entre les gains, écrite avant, était de 1,5 point. Que dis-tu ?

--- solution ---

Le raisonnement pose deux questions différentes.

Mon gain est-il compatible avec le leur ? L'écart vaut 2 points, plus que la tolérance de 1,5. C'est un échec selon ma règle.

Mon gain est-il différent de zéro ? La tolérance de 1,5 mêle quatre moyennes. Mon gain seul n'en mêle que deux : sa limite est $\sqrt{2}$ fois plus petite, soit $1{,}5 / \sqrt{2}$, environ 1,06 point. Mon gain de 1 point est juste en dessous : je ne peux pas le distinguer de zéro.

Avant de l'annoncer, je vérifie que je retrouve la méthode simple, puis je liste les détails que l'article ne donne pas.

Comment le dire : « Je mesure un gain de 1 point, que je ne peux pas encore distinguer de zéro, et qui est trop loin des 3 points annoncés selon la tolérance que j'avais fixée. Je demande aux auteurs les réglages absents, je relance avec plus de graines, et je ne compterais pas sur 3 points d'ici là. »
:::

## Récapitulatif {#S7}

:::resume
- Un détail absent est un choix : note-le.
- Six points à vérifier : données, entraînement, hasard, mesure, dessin, outils.
- Les versions possibles se multiplient.
- La tolérance vient du bruit des deux camps, et s'écrit avant.
- Contrôle l'affirmation : la tolérance d'un gain vaut $\sqrt{2}$ fois celle d'un score, à essais indépendants et bruit égal.
- Retrouve d'abord la méthode simple.
- Couper en deux suppose un seul coupable et des verdicts sûrs.
- Un taux se donne avec son critère.
- « Non refait » ne veut pas dire « faux ».
:::

:::references
- [raff-2019] couvre : le bilan de 255 essais de reproduction, le seuil de 75 % et les traits liés à la réussite. En anglais.
- [gilbert-2016] couvre : le taux de 36 à 47 % selon le critère, et la critique du bilan de 2015. En anglais.
- [osc-reponse-2016] couvre : la réponse à cette critique, avec environ 40 réussites sur 100. En anglais.
:::
