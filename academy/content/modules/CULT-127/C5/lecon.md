## Une conférence, un soir de mars {#S1}

:::presentation
Le mot « nous » a fait naître des pays, et il a servi à en chasser des gens. Ce chapitre expose l'idée nationale à partir d'une conférence de 1882. Il distingue la nation, l'État et le peuple, il donne le meilleur argument, puis deux critiques. Il montre la même idée qui libère en 1945 et qui exclut en 1935. Il ne conclut pas à ta place.
:::

:::objectifs
- Distinguer la nation, l'État et le peuple.
- Exposer l'argument de la confiance, et sa critique.
- Montrer deux usages opposés de la même idée.
- Lire ce qui vient après le mot « nous ».
:::

## Une nation, un État, un peuple {#S2}

:::definition id=def-nation titre="Trois mots que l'on mélange"
La **nation** est un **« nous »** qui se reconnaît une histoire et veut continuer ensemble. L'**État** est une **organisation** : des lois, des bureaux, une police, un impôt. Le **peuple**, ici, ce sont **les gens** sur qui l'État a du pouvoir, et à qui il doit des comptes.
:::

:::exemple titre="Le plébiscite de tous les jours"
Le 11 mars 1882, à Paris, Ernest Renan écarte la race, la langue et la religion. Que garde-t-il ?

--- solution ---

Des souvenirs communs, des oublis communs, et la volonté de vivre ensemble : « un plébiscite de tous les jours ». Il cite la Suisse, où l'on parle plusieurs langues. Cette définition a une conséquence : on ne peut pas décréter de l'extérieur qui est de la nation. Il faut le demander aux gens.
:::

:::attention
« Oublier ensemble » est dangereux si cela veut dire cacher. Les historiens gardent la mémoire, et les voisins peuvent quand même se parler.
:::

:::point id=P1 type=nombre unite="%" reponse="90"
Dans un pays fictif, 80 % parlent une première langue, 30 % une seconde, et 20 % les deux. Combien parlent au moins une des deux, en pour cent ?
:::

## Payer pour des inconnus {#S3}

:::definition id=def-confiance titre="La confiance entre inconnus"
Penser que des gens **que l'on ne connaît pas** feront **aussi leur part**. Pour **David Miller**, se sentir du **même pays** aide à cette confiance, et sans elle il n'y a pas de **justice sociale**.
:::

:::exemple titre="Le meilleur argument, et sa critique"
Un habitant des montagnes paie pour les tempêtes de la côte. Pourquoi le fait-il, selon Miller ? Et que répond Andreas Føllesdal ?

--- solution ---

Miller : parce qu'il dit « nos maisons ». Ce sentiment n'oblige pas à effacer les autres appartenances, comme la région ou la religion. Føllesdal : il n'est pas prouvé que la nation soit la seule source de cette confiance, ni même qu'elle en soit une. Des bureaux honnêtes ou de bonnes écoles pourraient l'expliquer. Pour trancher, il faut comparer des pays qui se ressemblent.
:::

:::attention
Deux choses qui vont ensemble ne disent pas laquelle cause l'autre.
:::

:::point id=P2 type=nombre unite="euros" reponse="1500"
Une région fictive compte 12 000 habitants. Chacun verse 10 euros dans une caisse. Il y a 80 malades. Combien d'euros pour chacun d'eux ?
:::

## Un « nous » qui libère {#S4}

:::definition id=def-liberation titre="La nation qui libère"
Un peuple gouverné par un autre dit : **« nous voulons nous gouverner nous-mêmes »**. Il demande d'être **l'égal** des autres, et pas leur maître.
:::

:::exemple titre="Après 1945"
En 1945, environ 750 millions de personnes vivent sous domination coloniale. C'est près d'un tiers de l'humanité. Que se passe-t-il ensuite ?

--- solution ---

Plus de 80 anciennes colonies sont devenues membres de l'ONU. L'idée nationale a servi à demander l'indépendance. Le calcul donne l'échelle : si 750 millions font un tiers, le monde compte alors un peu plus de deux milliards d'habitants. Être libéré de l'empire ne règle pas tout : des guerres entre nouveaux pays, et des minorités oubliées, ont aussi suivi.
:::

:::attention
Un mouvement peut libérer les uns et oublier les autres. Demande aussi ce que devient celui qui n'est pas dans le nouveau « nous ».
:::

:::point id=P3 type=nombre unite="%" reponse="75"
Un empire fictif : 30 millions de personnes votent, 90 millions ne votent pas. Quelle part ne vote pas, en pour cent ?
:::

## Un « nous » qui ferme {#S5}

:::definition id=def-exclusion titre="La nation qui exclut"
Un « nous » défini par ce que l'on **ne peut pas choisir**, comme les ancêtres. Celui qui est dehors **ne peut pas entrer**, quoi qu'il fasse. Pour **Rabindranath Tagore**, en 1917, la nation peut devenir une **machine** qui organise un peuple **contre** les autres.
:::

:::exemple titre="Le 15 septembre 1935"
En Allemagne, une loi réserve la citoyenneté aux personnes « de sang allemand ou apparenté ». Les Juifs ne peuvent plus être citoyens. En novembre, des mesures s'étendent aux Roms et aux personnes noires. Quelle différence avec Renan ?

--- solution ---

Renan demande une volonté. La loi de 1935 invente un sang, et elle ne demande rien à personne. Des gens nés en Allemagne, qui voulaient y vivre, cessent d'être « nous » en une nuit. Cette loi a préparé les persécutions et le génocide qui ont suivi. Le mot n'avait pas changé. La porte, si.
:::

:::propriete id=prop-portes titre="Deux conditions l'une après l'autre"
Si $a$ % des gens remplissent une première condition, et $p$ % de ceux-là une seconde, alors $a \times p \div 100$ pour cent des gens remplissent les deux.
:::

:::demonstration de=prop-portes
Prenons cent personnes. $a$ d'entre elles remplissent la première condition. La seconde condition ne concerne plus que ces $a$ personnes, et $p$ sur cent la remplissent : cela fait $a \times p \div 100$ personnes. Avec $a = 90$ et $p = 70$, il en reste 63 sur cent. Chaque condition paraît large. Ensemble, elles laissent 37 personnes dehors.
:::

:::python
```python
reste = 100
for part in [90, 80, 70]:
    reste = reste * part / 100
    print(part, round(reste, 1))
```
```sortie
90 90.0
80 72.0
70 50.4
```
:::

:::methode titre="Écouter le mot « nous »"
1. Qui est dedans ?
2. Peut-on y entrer, et comment ?
3. Que demande ce « nous », et à qui ?
4. Que dit-il de ceux du dehors ?
:::

:::attention
Aimer son pays et vouloir fermer la porte sont deux choses. On peut faire la première sans la seconde.
:::

:::point id=P4 type=nombre unite="personnes" reponse="260"
Un club fictif de 500 personnes ajoute deux conditions. 80 % remplissent la première. Parmi eux, 60 % remplissent la seconde. Combien de personnes restent dehors ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La langue du chien"
Ma grand-mère venait d'ailleurs. Elle parlait notre langue avec nous, sans accent, et elle disait qu'elle avait oublié l'autre. Elle avait un chien, Pirate, qui n'obéissait à personne. Nous criions « assis », et il regardait le mur. Quand elle est morte, il est resté devant sa porte, trois jours, sans manger. Nous avons tout essayé. Qui a trouvé ?

--- solution ---

La voisine. « Elle ne lui parlait pas comme à vous », a-t-elle dit. « Le soir, sur le balcon, je l'entendais. Je ne comprenais pas. » Elle se rappelait un mot, à peu près. Mon frère l'a dit, accroupi dans le couloir. Pirate a levé une oreille. Mon frère l'a redit, en changeant un peu le début. Le chien s'est mis debout, et il est venu poser sa tête sur son genou. Nous avons cherché la langue, puis un professeur. Nous sommes cinq, le jeudi soir, avec des cahiers. Pirate dort sous la table. Quand l'un de nous prononce bien, il bouge la queue.
:::

## Récapitulatif {#S7}

:::resume
La nation est un « nous », l'État une organisation, le peuple des gens. Renan : une volonté, chaque jour. Miller : ce « nous » crée la confiance ; Føllesdal demande la preuve. Après 1945, l'idée libère. En 1935, elle exclut par le « sang ». Demande qui est dedans, et si l'on peut entrer.
:::

:::references
- [renan-1882] couvre : la définition de Renan.
- [miller-nationalite] couvre : l'argument de la confiance et de la solidarité.
- [follesdal-nation] couvre : la critique de cet argument.
- [onu-decolonisation] couvre : les 750 millions de personnes de 1945.
- [onu-info-2010] couvre : les anciennes colonies devenues membres de l'ONU.
- [nuremberg-1935] couvre : les lois de 1935.
- [tagore-1917] couvre : la critique de Tagore.
:::
