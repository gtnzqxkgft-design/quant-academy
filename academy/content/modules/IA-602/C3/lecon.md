## Dix essais à dépenser {#S1}

:::presentation
Une expérience peut échouer avant d'avoir commencé : trop peu d'essais, trop de critères, un arrêt choisi au bon moment. Tu apprends à calculer ce qu'elle peut voir, puis à écrire l'analyse avant les données.
:::

:::objectifs
- Calculer la chance de voir un effet qui existe.
- Trouver le nombre d'essais, et dire quand la règle ne suffit pas.
- Rédiger un plan complet, avec sa règle de décision.
- Choisir une règle d'arrêt qui n'aide pas le hasard.
:::

## Voir un effet qui existe {#S2}

:::definition id=def-puissance titre="Fausse alerte et puissance"
La **fausse alerte** est la chance d'annoncer un effet quand il n'y en a pas. La **puissance** est la chance d'annoncer un effet quand il existe, pour une taille d'effet donnée. Ce qui lui manque pour atteindre 1 est la chance d'une occasion manquée.
:::

Prenons des duels : même graine, deux méthodes, un gagnant. Sans effet, B gagne une fois sur deux. Si tu exiges cinq victoires sur cinq, la fausse alerte vaut $0{,}5^5$, environ 3 %. Si B gagne vraiment 8 duels sur 10, la puissance vaut $0{,}8^5$, environ 33 %.

Ce problème touche de vraies expériences. En traduction automatique, un test courant de 2 000 phrases a environ 75 % de chances de détecter un vrai écart de 1 point BLEU, une note de qualité [card-2020].

:::attention
La fausse alerte se compte parmi les idées sans effet. Elle ne dit pas quelle part des gains annoncés est fausse. Pour cette part, il faut aussi la puissance et le nombre d'idées justes au départ.
:::

:::point id=P1 type=nombre reponse="0.729" forme=probabilite
B gagne vraiment 9 duels sur 10. Tu annonces un gain seulement si B gagne les 3 duels prévus. Quelle est la puissance ?
:::

## Combien d'essais {#S3}

:::propriete id=prop-seize titre="La règle de 16"
Soit $\sigma$ l'écart type du score d'un essai, et $d$ le gain cherché. Pour une fausse alerte de 5 % et une puissance de 80 %, il faut environ $16\,\sigma^2 / d^2$ essais indépendants par méthode.
:::

Voici le calcul, étape par étape.

La moyenne de $n$ essais a une variance de $\sigma^2 / n$. L'écart entre deux moyennes indépendantes a donc une variance de $2\sigma^2 / n$. Sa racine s'appelle l'**erreur type**.

Quand il n'y a pas d'effet, l'écart mesuré suit à peu près une courbe en cloche centrée sur zéro. Il s'éloigne de plus de 1,96 erreur type, d'un côté ou de l'autre, 5 % du temps. C'est le seuil.

Quand le vrai gain vaut $d$, la courbe est centrée sur $d$. Pour que 80 % de cette courbe soit au-dessus du seuil, son centre doit le dépasser de 0,84 erreur type. Le gain vaut donc $1{,}96 + 0{,}84 = 2{,}8$ erreurs types.

On écrit $d^2 = 2{,}8^2 \times 2\sigma^2 / n$. D'où $n = 15{,}68\,\sigma^2 / d^2$, que l'on arrondit à 16.

:::exemple titre="Quand la règle échoue"
Une équipe a un écart type de 2 points entre graines, et cherche un gain de 1 point. Elle a 5 graines et 200 questions par graine. A-t-elle 1 000 essais par méthode ?

--- solution ---

La règle demande $16 \times 4 = 64$ essais indépendants. Or les 200 réponses d'une même graine montent et descendent ensemble. Pour le bruit des graines, l'équipe n'a que 5 essais. Il laisse à chaque moyenne une variance de $4/5 = 0{,}8$, quel que soit le nombre de questions. L'erreur type de l'écart vaut au moins $\sqrt{1{,}6}$, environ 1,26 point : plus que le gain cherché.
:::

La règle a une autre limite. Elle suppose que l'écart type est connu. Avec deux ou trois essais, on l'estime mal, et il faut un seuil plus sévère. Un résultat de « 1 essai » veut dire que le gain espéré est très grand, pas qu'un essai suffit.

:::methode titre="Quand le budget ne suffit pas"
1. Calcule le plus petit gain visible : $d = 4\sigma / \sqrt{n}$.
2. S'il dépasse le gain espéré, réduis le bruit : mêmes graines et mêmes questions pour les deux méthodes.
3. Si cela ne suffit pas, pose une question plus modeste, ou ne lance pas.
:::

:::point id=P2 type=nombre reponse="100"
Écart type 1 point, gain cherché 0,4 point. Avec la règle de 16, combien d'essais par méthode ?
:::

## L'analyse avant les données {#S4}

:::definition id=def-plan titre="Plan annoncé"
Un **plan annoncé** est un texte daté, déposé avant les essais. Il contient la question, le critère principal, le plus petit gain utile, le nombre d'essais, l'analyse avec son seuil, les essais à exclure et la règle d'arrêt. On parle aussi de **préenregistrement**.
:::

:::exemple titre="Un plan complet, sur une page"
Le cas est inventé. Une équipe veut savoir si la méthode B répond plus juste que la méthode A à un test de 500 questions. Des essais plus anciens donnent un écart type de 1,5 point entre graines. En dessous de 1 point de gain, changer de méthode ne vaudrait pas l'effort. Rédige son plan sur une feuille, puis compare.

--- solution ---

**Question.** B a-t-elle une meilleure justesse que A sur ces 500 questions ?

**Critère principal.** La justesse moyenne, en points. La durée et le coût seront donnés, sans décider.

**Plus petit gain utile.** 1 point.

**Nombre d'essais.** $16 \times 1{,}5^2 / 1^2 = 36$ par méthode, 72 en tout. Graines 1 à 36 pour A, 37 à 72 pour B.

**Analyse.** On calcule l'écart « moyenne de B moins moyenne de A », puis on le divise par son erreur type, calculée avec les écarts types mesurés.

**Décision.** À 1,96 ou plus : on annonce un gain. À −1,96 ou moins : on annonce une perte. Entre les deux : on écrit « rien de net », et on garde A. Dans tous les cas, on publie l'écart et son erreur type. Si l'écart type reste de 1,5, le seuil tombe vers 0,7 point.

**Exclusions.** Un essai est exclu seulement si le programme s'arrête avant la fin. On le relance avec la même graine, et on le signale. Un mauvais score n'est pas un motif.

**Arrêt.** Après les 72 essais. Aucun regard sur les scores avant.

**Dépôt.** Texte daté, déposé avant le premier essai. Tout changement sera noté, avec sa date et sa raison.
:::

:::methode titre="À toi : rédige le tien, puis corrige-le"
Choisis une comparaison que tu pourrais vraiment lancer. Écris une page, avec les mêmes rubriques. Puis vérifie chaque ligne. Une réponse « non » veut dire que la rubrique est à réécrire.

1. La question peut-elle recevoir un non ?
2. Un seul critère décide-t-il ?
3. Le plus petit gain utile vient-il de ton besoin, et non d'un résultat déjà vu ?
4. L'écart type a-t-il une source, et le calcul du nombre d'essais est-il écrit ?
5. Les essais comptés sont-ils indépendants ?
6. La décision est-elle écrite pour les trois cas : gain, perte, rien de net ?
7. Peut-on appliquer les exclusions sans connaître le score ?
8. Sait-on quand on s'arrête, et combien de fois on regarde ?

Dernier essai : donne la page à un camarade, avec des résultats inventés. S'il hésite sur la conclusion, le plan est incomplet.
:::

Pourquoi un seul critère principal ? Avec $k$ critères indépendants à 5 %, la chance d'au moins une fausse alerte vaut $1 - 0{,}95^k$. Pour dix critères, c'est environ 40 %. Si l'on tient à garder plusieurs critères, on divise le seuil par leur nombre.

Robert Kaplan et Veronica Irvin ont comparé 55 grands essais cardiovasculaires. Avant 2000, 17 sur 30 montraient un bénéfice net sur le critère principal. Ensuite, 2 sur 25 [kaplan-2015]. L'enregistrement préalable accompagne cette baisse. Rien ne prouve qu'il la cause, et les auteurs le disent eux-mêmes [equator-2015].

:::attention
Un plan n'interdit pas de regarder ailleurs. Une découverte imprévue s'écrit comme une piste, à vérifier sur des données neuves. Un changement de plan se note, avec sa date et sa raison.
:::

:::point id=P3 type=nombre reponse="0.0975" forme=probabilite
Une méthode sans effet, 2 critères indépendants à 5 %. Quelle est la chance d'au moins une fausse alerte ?
:::

## Savoir quand s'arrêter {#S5}

:::propriete id=prop-miroir titre="Le prix des regards"
Sans effet, on joue $n$ duels et on note l'avance de B. La chance que cette avance atteigne $a$ à un moment vaut la chance de finir à $a$ ou plus, augmentée de la chance de finir strictement au-dessus de $a$. Ici, $a$ est un entier positif.
:::

Pour le voir, prends une suite qui atteint $a$. Repère le **premier** moment où l'avance vaut $a$. Après ce moment, échange les victoires et les défaites. Une suite qui finissait au-dessus de $a$ finit maintenant en dessous, à la même distance.

L'échange ne touche pas aux duels joués jusqu'à ce premier moment : il reste donc le même. Refaire l'échange redonne la suite de départ. Les suites vont ainsi par paires, l'une au-dessus de $a$, l'autre en dessous. Et toutes les suites sont aussi probables les unes que les autres.

Il y a donc autant de suites qui atteignent $a$ puis finissent en dessous que de suites qui finissent au-dessus. On ajoute celles qui finissent à $a$ ou plus, et le compte y est.

Avec 4 duels et $a = 2$ : 5 suites finissent à 2 ou plus, 1 finit au-dessus. Cela fait 6 suites sur 16, au lieu de 5. Avec 100 duels et $a = 20$, on passe d'environ 2,8 % à environ 4,6 %.

:::methode titre="Trois arrêts acceptables"
1. Le nombre d'essais prévu est atteint.
2. Une panne est visible sans regarder quelle méthode gagne. On la note, on répare, on recommence.
3. Le plan prévoyait un regard, avec son seuil. Pour un succès, ce seuil est plus sévère. Pour un échec, on arrête quand le but est hors d'atteinte.
:::

:::point id=P4 type=nombre reponse="19"
Plan : 30 duels, il faut 21 victoires. Après 20 duels, B en a 9. Combien en aura-t-il au mieux ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Trois graines, et vous gagnez 2 points. On publie ? »"
Le cas est inventé. L'écart type entre graines est de 2 points. Un gain de 1 point serait déjà utile. Il n'y a pas de plan écrit.

--- solution ---

Raisonne d'abord sur le bruit. L'erreur type de l'écart vaut $2 \times \sqrt{2/3}$, environ 1,6 point. Un gain de 2 points ne fait que 1,2 erreur type : il est sous le seuil.

Combien d'essais ensuite ? Ne mets pas les 2 points mesurés dans la règle. Ce nombre est très incertain, et il est souvent gonflé quand on l'a retenu parce qu'il plaisait. Pars du plus petit gain utile, 1 point : $16 \times (2/1)^2 = 64$ essais par méthode. Avec les 2 points, tu aurais prévu 16 essais. Si le vrai gain est de 1 point, ils n'auraient donné qu'environ 29 % de puissance.

Puis dis-le en deux phrases : « Ces trois graines sont une piste, pas une preuve. J'écris un plan pour 64 nouveaux essais par méthode, calculé sur le plus petit gain utile, et je publie le résultat quel qu'il soit. »
:::

## Récapitulatif {#S7}

:::resume
- La puissance est la chance de voir un effet qui existe.
- Environ $16\,\sigma^2 / d^2$ essais indépendants par méthode, pour 80 % de puissance.
- On règle sur le plus petit gain utile.
- Un plan daté fixe le critère, le seuil, les exclusions et la décision dans chaque cas.
- S'arrêter quand le résultat plaît augmente les fausses alertes.
:::

:::references
- [card-2020] couvre : la puissance d'expériences courantes en traitement des langues, dont le test de 2 000 phrases. En anglais.
- [kaplan-2015] couvre : la part de grands essais positifs avant et après 2000. En anglais.
- [equator-2015] couvre : la réserve des auteurs sur le lien de cause à effet. En anglais.
:::
