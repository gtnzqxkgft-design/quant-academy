## Un rayon de bibliothèque {#S1}

:::presentation
Ce module termine le parcours : tu y construis un projet à toi, et tu le défends. Le premier chapitre tient sur une page. Il dit quelle décision tu éclaires, ce que tu laisses dehors, avec quelles données, et à partir de quel écart tu auras gagné. C'est la page la plus courte du projet. C'est aussi celle qui le sauve. Toutes les entreprises de ce chapitre sont fictives.
:::

:::objectifs
- Écrire une question qui éclaire une décision.
- Donner un prix au problème, avant de commencer.
- Choisir un périmètre qui tient dans tes heures.
- Fixer le critère avant de connaître le résultat.
:::

## Une question, pas un sujet {#S2}

:::definition id=def-question titre="Question de projet"
Une phrase qui se termine par un point d'interrogation, et dont la réponse **change une décision**. On doit pouvoir dire qui décidera, entre quoi et quoi, et quand la question sera répondue.
:::

:::exemple titre="Trois essais pour une phrase"
« La gestion des retours. » Puis : « Comment mieux gérer les retours ? » Puis : « Faut-il contrôler les retours à la réception, ou à l'atelier, pour les revendre plus vite ? » Qu'est-ce qui a changé ?

--- solution ---

La première est un titre. La deuxième a un point d'interrogation, et c'est tout : on pourrait y répondre pendant vingt ans. La troisième nomme deux choix et une mesure. On peut y répondre en six semaines, et avoir tort. Les étudiants du MIT en logistique doivent d'ailleurs fournir, avant de commencer, une proposition avec la question, le périmètre, la méthode, les données et le calendrier. Dans cet ordre-là, la question vient d'abord.
:::

:::attention
Fais relire la question par celui qui décidera, dès le premier jour. Une phrase se corrige au stylo. Trois semaines de modèle, non.
:::

:::point id=P1 type=nombre unite="€" reponse="18000"
Une entreprise traite 5 000 commandes par mois. 12 % partent en retard, et chaque retard coûte 30 €. Combien coûte le problème, par mois ?
:::

## Ce que l'on laisse dehors {#S3}

:::definition id=def-perimetre titre="Périmètre"
La liste de ce que l'on étudie, et surtout de ce que l'on **n'étudie pas**. Le périmètre dépend des heures disponibles, des données, et de ce qui peut changer la réponse. Il s'écrit, pour que le lecteur sache où s'arrête ta conclusion.
:::

:::exemple titre="Deux pays, ou deux entrepôts"
Tu as quarante heures. L'entreprise propose d'étudier toute la France et toute l'Espagne. Tu préfères deux entrepôts. Comment l'expliquer sans avoir l'air paresseux ?

--- solution ---

Avec le calcul. Douze heures de modèle, dix de rédaction, et six de nettoyage par entrepôt : il en reste dix-huit, soit trois entrepôts au mieux. Tu en prends deux, très différents, et tu gardes une marge. Puis tu écris ce que l'on pourra en dire pour les autres, et ce que l'on ne pourra pas. Une petite étude qui connaît sa taille est plus utile qu'une grande qui l'ignore.
:::

:::attention
Le périmètre protège le lecteur autant que toi. Ne le cache pas en bas de page.
:::

:::point id=P2 type=nombre unite="familles" reponse="6"
Tu as 40 heures. Modéliser et écrire en prennent 16. Chaque famille de produits en demande 4. Combien de familles au maximum ?
:::

## Les données que l'on a vraiment {#S4}

:::definition id=def-donnee titre="Données utilisables"
Ce qui reste quand on a retiré les lignes illisibles, les doublons et ce qui est hors du périmètre. On compte à chaque étape, et l'on compare le total avec une **autre source** : la comptabilité, un relevé, un comptage à la main.
:::

:::propriete id=prop-deux titre="Deux retraits successifs"
On retire une part $a$ d'un fichier, puis une part $b$ de ce qui reste. Il reste la part $(1-a)(1-b)$, et elle est toujours au moins égale à $1 - a - b$.
:::

:::demonstration de=prop-deux
Après le premier retrait, il reste la part $1 - a$. Le second en garde la part $1 - b$ : il reste donc $(1-a)(1-b)$. On développe : $1 - a - b + ab$. Comme $a$ et $b$ sont positifs ou nuls, le produit $ab$ l'est aussi. Le reste est donc au moins égal à $1 - a - b$. L'écart vaut exactement $ab$ : les lignes que l'on aurait retirées deux fois.
:::

:::python
```python
lignes = [("L1", "3 mai", 12),
          ("L2", "", 8),
          ("L3", "4 mai", 5),
          ("L1", "3 mai", 12)]
datees = [x for x in lignes if x[1]]
uniques = set(datees)
print(len(lignes), len(datees))
print(len(uniques))
```
```sortie
4 3
2
```
:::

:::exemple titre="Sans entreprise"
Personne ne t'a répondu. Peut-on quand même faire un vrai projet ?

--- solution ---

Oui. En France, le service statistique de l'État interroge chaque année environ 65 000 véhicules sur leurs trajets, pendant une semaine chacun, et publie les résultats. On y lit les distances, les tonnes, les retours à vide. Il y a là de quoi poser une question et y répondre. Ensuite, montre un graphique à trois transporteurs, et demande : « Est-ce que cela ressemble à ce que vous vivez ? » On te promet peut-être un café. On te donnera peut-être bien mieux. Rien n'est garanti.
:::

:::attention
Des lignes abîmées ne le sont presque jamais au hasard. Regarde d'où elles viennent avant de les effacer.
:::

:::point id=P3 type=nombre unite="%" reponse="6"
La comptabilité compte 4 000 commandes. Ton fichier en contient 3 760. Quelle part te manque-t-il ?
:::

## Le critère, avant le résultat {#S5}

:::definition id=def-critere titre="Critère de réussite"
Une **mesure**, un **seuil**, et la **personne** qui tranche, écrits avant le calcul. Une méthode connue d'analyse de données sépare deux critères : celui de l'entreprise (« dix pour cent de coûts en moins ») et celui du modèle (« une erreur sous huit pour cent »). Le second ne remplace pas le premier.
:::

:::methode titre="La page de cadrage"
1. La décision, et qui la prend.
2. La question, en une phrase.
3. Ce que l'on n'étudie pas.
4. Les données, et leurs trous.
5. Le critère, avec son seuil.
6. Les dates, avec une marge.
:::

:::exemple titre="La flèche et la cible"
Tu n'as pas écrit de critère. Tu trouves 7 % de baisse. « C'est bien », dis-tu. Le directeur répond : « J'en attendais quinze. » Qui a raison ?

--- solution ---

Personne, et c'est là le malheur. Aucun des deux n'avait parlé avant. Il pense que tu as échoué, et tu penses qu'il est difficile. Avec un critère écrit, la conversation dure dix secondes : « On avait dit dix. On a sept. On ne change pas, et voici ce que l'on a appris. » Un résultat négatif, annoncé contre un critère clair, vaut plus cher qu'un résultat positif dont personne ne sait quoi penser.
:::

:::attention
Si tu regardes vingt indicateurs, l'un d'eux sera bon par hasard. Annonce lequel compte avant de regarder.
:::

:::point id=P4 type=nombre unite="%" reponse="30"
Le coût actuel est de 90 000 € par an. Une solution coûte 9 000 €, et l'on exige qu'elle rapporte trois fois ce prix. Quelle baisse faut-il atteindre, en part du coût actuel ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Une seule question"
Mon oncle est rentré de l'hôpital. On nous avait dit de « bien l'entourer ». Personne ne savait ce que cela voulait dire. On était sept, dans une petite pièce. Qu'a-t-on fait ?

--- solution ---

On l'a entouré. Il étouffait. On parlait tous en même temps, d'une voix de dentiste. Ma cousine, qui a neuf ans, s'est approchée avec un papier. Elle avait écrit une question, parce qu'elle avait peur de l'oublier : « Tu préfères qu'on parle, ou qu'on se taise avec toi ? » Il a lu. Il a dit : « Qu'on se taise. » Six personnes sont sorties sans bruit. Elle est restée. Elle a colorié, assise contre lui, pendant deux heures. Il dormait. Il a gardé le papier. Il est dans son portefeuille, plié en quatre, derrière sa carte de bus.
:::

## Récapitulatif {#S7}

:::resume
Un projet commence par une décision, puis une phrase avec un point d'interrogation. Le périmètre dit ce que l'on ne regarde pas. Les données se vérifient sur dix lignes, puis contre une autre source. Le seuil de réussite s'écrit avant le calcul. Le tout tient sur une page, relue le premier jour par celui qui décidera.
:::

:::references
- [mit-projets-fin] couvre : ce que contient une proposition de projet.
- [mit-parrains-projets] couvre : des types de projets réels.
- [mit-scm-catalogue] couvre : la place du projet dans le diplôme.
- [crisp-purdue] couvre : le critère de l'entreprise et celui du modèle.
- [crisp-dummies] couvre : les analyses faites pour rien.
- [trm-sdes] couvre : l'enquête publique sur les camions.
:::
