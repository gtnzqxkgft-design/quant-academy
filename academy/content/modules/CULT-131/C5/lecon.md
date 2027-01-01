## Le voisin formidable {#S1}

:::presentation
Ce chapitre suit des mots qui ont changé d'avis. « Formidable » faisait peur. « Viande » nommait aussi le pain. « Grève » voulait presque dire le contraire. On verra comment une machine repère ces changements sans rien comprendre, et ce que vaut une loi quand on lui demande l'avenir d'un seul mot.
:::

:::objectifs
- Lire un mot ancien avec le sens de sa date.
- Nommer trois mouvements du sens, et mesurer ce qui reste en commun.
- Mesurer un changement en comptant les voisins d'un mot.
- Dire ce qu'une loi en moyenne promet, et ce qu'elle ne promet pas.
:::

## Un mot s'use à force de servir {#S2}

:::definition id=def-usure titre="L'usure d'un mot"
Un mot fort **perd de sa force** quand on l'emploie pour de petites choses. On en prend alors un autre, plus neuf, et il s'use à son tour.
:::

:::exemple titre="Formidable, de la crainte au compliment"
En 1392, « formidable » veut dire : qui inspire la crainte. En 1826, chez Balzac, il veut dire : extraordinaire. En 1835, le Dictionnaire de l'Académie ne donne encore que l'ancien sens. Qui a raison, en 1835 ?

--- solution ---

Les deux. Un sens nouveau circule dans la rue et dans les romans avant d'entrer dans un dictionnaire. Pendant un temps, les deux vivent ensemble. Pour lire une phrase de cette époque, il faut regarder qui parle, et de quoi. « Terrible » et « sensationnel » ont suivi le même chemin.
:::

:::attention
« Le vrai sens, c'est le premier » est une idée répandue. Elle obligerait à dire d'un ami formidable qu'il fait peur. Le sens d'un mot, c'est son usage, à une date et dans un milieu.
:::

:::point id=P1 type=nombre unite="ans" reponse="90"
Le sens nouveau d'un mot fictif fait 14 % des emplois. Il gagne 4 points tous les dix ans. Au bout de combien d'années atteint-il la moitié ?
:::

## Rétrécir, s'élargir, se retourner {#S3}

:::definition id=def-mouvements titre="Trois mouvements"
Un mot **rétrécit** quand il nomme moins de choses, comme « viande ». Il **s'élargit** quand il en nomme plus, comme « kangourou ». Il **se retourne** quand il finit presque à l'opposé, comme « grève » ou « énerver ».
:::

:::exemple titre="La place de Grève"
À Paris, une place au bord de la Seine s'appelle Grève dès 1260. Les ouvriers sans travail y attendent l'embauche. En mai 1805, un rapport parle de tailleurs de pierre qui font « grève » pour être mieux payés. Que manque-t-il à ce récit ?

--- solution ---

Le milieu. On connaît un point de départ et un point d'arrivée. Entre les deux, ce cours n'a pas trouvé de texte daté qui montre le moment où le mot bascule. L'histoire est solide, et elle a un trou. On le dit, et on n'y met pas une légende.
:::

:::exemple titre="Viande et énerver"
« Viande » vient d'un mot latin qui veut dire : ce qu'il faut pour vivre. Et « énerver » ?

--- solution ---

Il vient de « retirer les nerfs ». Au XIIIe siècle, c'est priver de force. Un homme énervé était un homme mou. Le sens d'agacer est venu après, et il a pris presque toute la place. Dans un vieux livre, méfie-toi : un héros énervé a surtout besoin de s'asseoir.
:::

:::attention
Un mot retourné est le plus dangereux pour un lecteur. Un mot inconnu, on le cherche. Un mot connu, on ne le cherche pas, et l'on comprend l'inverse.
:::

:::point id=P2 type=nombre unite="%" reponse="50"
L'ancien sens d'un mot fictif nommait 35 choses. Le nouveau en nomme 25. Et 20 sont communes aux deux. Quelle part de toutes ces choses est commune, en % ?
:::

## On le reconnaît à ses voisins {#S4}

:::definition id=def-voisins titre="Les voisins d'un mot"
Ce sont les mots qui l'**entourent** dans les phrases. Deux mots qui ont souvent les mêmes voisins ont souvent des **sens proches**. Quand les voisins changent, le sens a sans doute bougé.
:::

:::propriete id=prop-moitie titre="La moitié de la somme des écarts"
Sur un même nombre de phrases avant et après, le nombre de phrases qui ont changé de voisin est, au moins, la moitié de la somme des écarts.
:::

:::demonstration de=prop-moitie
On a $n$ phrases avant, et $n$ après. Certains voisins perdent des phrases, et d'autres en gagnent. Comme le total reste $n$, la somme des pertes est égale à la somme des gains. Appelons-la $s$. La somme de tous les écarts vaut $s + s = 2 \times s$. Or il faut au moins $s$ phrases déplacées pour expliquer $s$ pertes. Donc le nombre de phrases déplacées est au moins la moitié de la somme des écarts.
:::

:::python
```python
avant = [70, 24, 6]
apres = [12, 10, 78]
s = 0
for i in range(3):
    s += abs(avant[i] - apres[i])
print(s)
print(s / 2)
```
```sortie
144
72.0
```
:::

:::exemple titre="Lire la sortie"
C'est le compte fictif du mot anglais « broadcast », qui voulait dire semer à la volée. Que dit le programme ?

--- solution ---

Qu'au moins 72 phrases sur cent ont changé de compagnie. Le mot sortait avec le grain, et il sort avec la voix. Le programme ne sait pas ce qu'est un champ. La vraie étude fait la même chose avec des listes de nombres bien plus longues, sur des textes de deux siècles.
:::

:::attention
Les voisins changent aussi quand c'est le monde qui change. Si l'on écrit plus souvent sur la ville que sur la ferme, « cheval » perdra des voisins, et il restera un cheval.
:::

:::point id=P3 type=nombre unite="phrases" reponse="42"
Sur 100 phrases fictives. Avant : 52 avec « nuit », 28 avec « loup », 20 avec « fête ». Après : 22, 16 et 62. Combien ont changé de voisin ?
:::

## Des lois, et personne en particulier {#S5}

:::definition id=def-loi titre="Une loi en moyenne"
C'est une **tendance** vraie sur un **grand nombre** de cas. Elle peut être solide pour la foule, et **se tromper** sur un cas précis.
:::

:::exemple titre="Deux lois pour les mots"
En 2016, trois chercheurs ont suivi des mots dans six grands ensembles de textes, en quatre langues, sur deux siècles. Ils trouvent deux régularités. Lesquelles ?

--- solution ---

Les mots fréquents changent plus lentement. Et, à fréquence égale, les mots qui ont déjà plusieurs sens changent plus vite. Peut-être parce qu'on est vite corrigé sur un mot courant. C'est une explication que les chercheurs avancent, et non une preuve. On peut aussi leur faire trois reproches. Quatre langues, c'est peu, quand il en existe des milliers. Ce sont des textes écrits, et non des conversations. Et ce sont des moyennes : elles ne prédisent aucun mot en particulier.
:::

:::methode titre="Face à une loi en moyenne"
Demande sur combien de cas elle a été mesurée. Demande lesquels. Puis regarde le cas que tu as devant toi, avant de lui appliquer la moyenne.
:::

:::attention
Une exception ne détruit pas une loi en moyenne. Et une loi en moyenne ne détruit pas une exception.
:::

:::point id=P4 type=nombre unite="voisins" reponse="9"
Loi fictive : un mot quatre fois plus fréquent change deux fois moins vite. Un mot rare perd 36 voisins sur cent par siècle. Combien en perd un mot 16 fois plus fréquent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Madame"
J'avais onze ans quand on m'a placée chez elle. Une dame en gris m'a poussée dans l'entrée : « Dis bonjour à madame Roussel. » J'ai dit : « Bonjour, madame. » Elle m'a proposé de dire Jeanne. Je n'ai pas pu. À seize ans, je disais « Madame ». À mon mariage, sur le plan de table, j'ai écrit « Madame ». Mon mari m'a demandé si ce n'était pas un peu froid. L'était-ce ?

--- solution ---

Je lui ai raconté une nuit. J'avais douze ans, et de la fièvre. J'ai crié ce mot-là dans mon sommeil, de toutes mes forces. Elle est arrivée pieds nus, avec un seul bigoudi, et elle a dormi par terre, contre mon lit. Le mot voulait dire cela, depuis. Il n'avait pas changé de lettres. Ma fille a deux ans. Quand la voiture se gare devant la maison, elle secoue les barreaux de la grille, et elle appelle. Elle ne sait pas encore dire le mot en entier. Elle dit la première moitié : « Ma ! »
:::

## Récapitulatif {#S7}

:::resume
Un mot s'use, comme « formidable ». Il rétrécit, s'élargit ou se retourne, comme « viande », « kangourou » et « grève ». On repère le changement à ses voisins. En moyenne, les mots fréquents changent moins vite. Cette loi parle d'une foule, et ne prédit aucun mot en particulier.
:::

:::references
- [formidable-cnrtl] couvre : « formidable », de 1392 à 1835.
- [greve-cnrtl] couvre : la place de Grève, et le rapport de 1805.
- [viande-etymonline] couvre : l'ancien sens de « viande ».
- [enerver-academie-9] couvre : l'ancien sens d'« énerver ».
- [enerver-academie-8] couvre : les deux sens, en 1935.
- [kangourou-macquarie] couvre : une espèce, puis toutes.
- [hamilton-2016] couvre : les deux lois, et « broadcast ».
- [histwords-stanford] couvre : les deux lois en mots simples.
:::
