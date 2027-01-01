## À qui d'abord ? {#S1}

:::presentation
Parfois, tout est bien fait, et il n'y en a quand même pas assez. Il faut alors choisir. Ce chapitre compare trois règles de partage, calcule ce que chacune donne, et oblige à dire qui perd avec chacune. Il ne désigne pas la bonne : c'est une question de valeurs, et des gens sérieux ne sont pas d'accord. Les situations sont fictives. Les faits réels portent leur source.
:::

:::objectifs
- Calculer une part égale, et dire égale entre qui.
- Compter ce qu'évite une priorité au plus en danger.
- Mesurer ce que coûte un village éloigné, et ce que coûte son oubli.
- Choisir une règle avant de voir la liste, et l'expliquer.
:::

## Une part égale {#S2}

:::definition id=def-egal titre="La part égale"
Chacun reçoit la même chose, sans autre condition. Il faut dire **entre qui** : entre les personnes, les familles ou les villages. Ces trois partages donnent trois résultats différents.
:::

:::exemple titre="Vingt pour cent pour chaque pays"
En 2020, l'OMS propose un plan pour un vaccin encore rare : tous les pays avancent ensemble, jusqu'à environ 20 % de leurs habitants. Ensuite seulement, on regarde la menace et la fragilité de chacun. Quelle règle est-ce ?

--- solution ---

Une part égale par habitant, d'abord, entre les pays. Puis une priorité au risque. Ezekiel Emanuel et d'autres l'ont critiquée : un pays peu touché recevrait autant qu'un pays où l'on meurt beaucoup. En face, on répond que chaque pays a des soignants et des gens fragiles à protéger. Aucun des deux camps n'a fait d'erreur de calcul.
:::

:::attention
« Premier arrivé, premier servi » n'est pas une part égale. C'est une priorité à ceux qui savent, qui sont près, et qui peuvent rester debout.
:::

:::point id=P1 type=nombre unite="colis" reponse="150"
600 colis, à parts égales entre les habitants. Un village en compte 1 000, l'autre 3 000. Combien de colis pour le village de 1 000 ?
:::

## Le plus en danger d'abord {#S3}

:::definition id=def-risque titre="La priorité au risque"
On range les groupes du plus exposé au moins exposé, et l'on sert dans cet ordre. Il faut connaître le risque de chacun, et un **signe vérifiable**, le même partout.
:::

:::exemple titre="Ce que le calcul suppose"
On a 2 000 traitements. Groupe fragile : 2 000 personnes, 40 cas graves pour 1 000. Groupe solide : 10 000 personnes, 1 pour 1 000. Le traitement évite la moitié des cas. Combien en évite-t-on, avec chaque groupe ?

--- solution ---

Chez les fragiles : $2\,000 \times 0{,}040 \times 0{,}5 = 40$. Chez les solides : $2\,000 \times 0{,}001 \times 0{,}5 = 1$. La priorité au risque évite quarante fois plus de cas. Elle suppose que l'on sait qui est fragile, que le traitement marche aussi bien chez les deux, et qu'il ne protège pas les voisins. Change une de ces trois phrases, et refais le calcul.
:::

:::attention
Une priorité que l'on obtient en la déclarant ne dure pas. En une semaine, tout le monde est prioritaire.
:::

:::point id=P2 type=nombre unite="cas" reponse="45"
Sans traitement, 20 cas graves pour 1 000 personnes. Avec, 5. On traite 3 000 personnes. Combien de cas graves évite-t-on ?
:::

## Le plus de monde possible {#S4}

:::definition id=def-nombre titre="La règle du nombre"
On choisit le plan qui sert le plus de personnes avec les moyens du jour. Elle favorise ce qui est **proche, groupé et facile**.
:::

:::exemple titre="Trois buts, trois tournées"
En 2012, Michael Huang, Karen Smilowitz et Burcu Balcik comparent trois buts pour une tournée de secours : dépenser peu, livrer vite et assez, livrer à tous de façon comparable. Obtient-on la même tournée ?

--- solution ---

Non. La tournée la moins chère va au plus court, et garde le village isolé pour la fin. La tournée équitable accepte un détour, pour que le dernier servi n'attende pas beaucoup plus que le premier. Le planificateur ne peut pas dire « j'ai pris la meilleure ». Il doit dire la meilleure **pour quoi**.
:::

:::attention
Le calcul donne la même réponse tous les matins. Le village oublié aujourd'hui le sera demain, si personne ne change la règle.
:::

:::point id=P3 type=nombre unite="personnes" reponse="1200"
On a 24 heures de camion. Un tour dure 4 heures et sert 200 personnes. Combien de personnes sert-on en tout ?
:::

## Choisir, et le dire {#S5}

:::definition id=def-attente titre="Le coût de l'attente"
Une façon de compter la peine de ceux qui attendent, à côté du prix des camions. Elle grandit **de plus en plus vite** avec le temps. Dans ce chapitre, on prend le carré des jours : c'est un choix simple, et non une mesure.
:::

:::propriete id=prop-carre titre="Le carré n'aime pas les oubliés"
Deux groupes de même taille attendent $a$ et $b$ jours. Si l'on remplace ces deux attentes par leur moyenne, la somme des carrés baisse de $\frac{(a - b)^2}{2}$, pour une personne de chaque groupe. Elle ne reste la même que si $a = b$.
:::

:::demonstration de=prop-carre
La moyenne vaut $\frac{a + b}{2}$. Deux fois son carré donnent $\frac{(a + b)^2}{2}$. On le retire de $a^2 + b^2$ : $a^2 + b^2 - \frac{a^2 + 2ab + b^2}{2} = \frac{a^2 - 2ab + b^2}{2} = \frac{(a - b)^2}{2}$. Un carré n'est jamais négatif : la somme ne peut donc que baisser. Plus les deux attentes étaient éloignées, plus elle baisse.
:::

:::python
```python
for a in range(4):
    b = 6 - a
    print(a, b, a + b, a**2 + b**2)
```
```sortie
0 6 6 36
1 5 6 26
2 4 6 20
3 3 6 18
```
:::

:::exemple titre="Six jours à partager"
Dans ce tableau, deux groupes se partagent six jours d'attente. La troisième colonne ne bouge pas. Que fait la quatrième ?

--- solution ---

Elle tombe de 36 à 18. Ne faire attendre qu'un seul groupe compte double. José Holguín-Veras et ses collègues proposent de faire entrer la peine de l'attente dans le calcul des secours, au lieu de ne compter que les camions. Leur courbe est plus travaillée que notre carré. L'idée est la même : un plan peu coûteux qui oublie quelqu'un n'est pas un plan peu coûteux.
:::

:::methode titre="Partager ce qui manque"
1. Cherche d'abord s'il reste un moyen d'en avoir assez.
2. Écris la règle, avant de voir les noms.
3. Montre-la à ceux qu'elle concerne.
4. Applique-la sans exception cachée.
5. Dis qui n'a rien reçu, et ce que tu feras demain pour eux.
:::

:::attention
Une réserve, une exception, un cas particulier : publie-les. Ce qui est caché finit par servir des amis.
:::

:::point id=P4 type=nombre unite="points" reponse="900"
La peine est le carré des jours. 100 personnes attendent 1 jour. 50 personnes attendent 4 jours. Quelle est la peine totale ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La dernière part"
À la maison, nous étions cinq enfants. Le dimanche, il restait toujours une part. Ma mère disait : « Qui n'en a pas eu assez ? » Cinq mains se levaient. Elle ne donnait la part à personne tout de suite. Elle nous regardait, l'un après l'autre. Que cherchait-elle ?

--- solution ---

Celui qui avait levé la main moins haut que d'habitude. Un dimanche, ce fut mon frère. Elle lui a donné la part, sans un mot. Nous avons crié que ce n'était pas juste, il en avait déjà eu deux. Il l'a mangée en pleurant. On a su le soir qu'il avait enterré un oiseau. Ma mère n'avait pas de règle. Elle avait cinq enfants, et elle les connaissait par cœur. Quand on ne peut pas connaître tout le monde par cœur, il faut une règle. Mais il faut se souvenir de ce qu'elle remplace.
:::

## Récapitulatif {#S7}

:::resume
Trois règles : la même part pour chacun, le plus en danger d'abord, le plus de monde possible. Chacune a ses perdants : ceux qui ont tout perdu, ceux du milieu, ceux qui sont loin. Calcule, puis nomme-les. L'attente pèse de plus en plus lourd. Écris la règle avant la liste, et dis ce qu'elle coûte.
:::

:::references
- [oms-covax] couvre : le plan de 2020, jusqu'à environ 20 % des habitants.
- [critique-covax] couvre : la critique d'Ezekiel Emanuel.
- [huang-equite-2012] couvre : trois buts, trois tournées différentes.
- [holguin-veras-2013] couvre : la peine de l'attente dans le calcul.
:::
