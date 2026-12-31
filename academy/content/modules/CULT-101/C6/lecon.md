## Le sol mouillé {#S1}

:::presentation
On n'est presque jamais certain. Il faut pourtant décider, et parfois changer d'avis. Ce chapitre donne quatre outils : peser un indice en comparant deux mondes, partir de ce qui est fréquent, exiger plus de preuves quand l'erreur coûte cher, et bouger d'un pas à la taille de l'indice.
:::

:::objectifs
- Dire si un indice est lourd ou léger.
- Compter les fausses alertes avant d'avoir peur.
- Régler le niveau de preuve sur le prix de l'erreur.
- Changer d'avis de la bonne quantité, et le dire.
:::

## Ce que pèse un indice {#S2}

:::definition id=def-poids titre="Poids d'un indice"
Le nombre de fois que l'on voit l'indice plus souvent si l'idée est vraie que si elle est fausse. À 1, il ne vaut rien. À 25, il pèse lourd. Les statisticiens l'appellent le rapport de vraisemblance.
:::

:::exemple titre="Deux indices sans lien"
Un premier indice est 4 fois plus fréquent si l'idée est vraie, un second 3 fois. Combien pèsent-ils ensemble ?

--- solution ---

$4 \times 3 = 12$ fois. Cela ne marche que si les deux indices sont indépendants : deux journaux qui recopient la même dépêche n'en font qu'un.
:::

:::point id=P1 type=nombre reponse="4" unite="fois"
Un indice se voit 60 fois sur 100 si l'idée est vraie, 15 fois sur 100 si elle est fausse. Combien de fois plus souvent quand elle est vraie ?
:::

## Rare au départ, rare à l'arrivée {#S3}

:::definition id=def-base titre="Taux de base"
La fréquence d'une chose avant tout indice : combien de malades sur mille, combien de vols par an.
:::

:::exemple titre="La question posée à Harvard"
Une maladie touche une personne sur 1 000. Le test donne une fausse alerte à 5 % des gens bien portants. Une personne est positive. Quelle chance qu'elle soit malade ? En 1978, on pose la question à 60 médecins et étudiants.

--- solution ---

Sur 1 000 personnes : un malade, repéré si le test les trouve tous, et environ 50 fausses alertes. $1 \div 51 \approx 2$ %. Dans l'étude, 27 personnes sur 60 répondent 95 %, et 11 répondent 2 %.
:::

:::methode titre="Remplacer les pourcentages par des gens"
1. Imaginer 1 000 personnes.
2. Compter celles qui sont concernées, puis les vraies alertes.
3. Compter les autres, puis les fausses alertes.
4. Diviser les vraies par toutes les alertes.
:::

:::point id=P2 type=nombre reponse="10" unite="%"
Un test donne 5 vraies alertes et 45 fausses. Quelle part des alertes est vraie ?
:::

## Combien de preuve faut-il ? {#S4}

:::propriete id=prop-charge titre="Charge de la preuve"
Celui qui affirme apporte la preuve. Plus la chose est rare au départ, plus la preuve doit être lourde.
:::

:::propriete id=prop-enjeu titre="Preuve et enjeu"
Le niveau de preuve se règle sur le prix des deux erreurs. Si agir coûte $c$ et si ne rien faire peut coûter $p$, agir devient moins cher, en moyenne, quand la chance du dommage dépasse $c \div p$.
:::

:::attention
Un calcul en euros ne dit pas tout. Une vie, une confiance ou une liberté ne se remboursent pas : c'est un choix de valeurs, et il faut le dire à voix haute.
:::

:::point id=P3 type=nombre reponse="2"
Laquelle demande le plus de preuves avant de dire oui : 1, essayer une nouvelle pizza ; 2, sauter avec un parachute plié par un inconnu ; 3, éteindre une lampe ?
:::

## Changer d'avis, un peu ou beaucoup {#S5}

:::exemple titre="Semmelweis et les mains propres"
À Vienne, dans la première clinique d'accouchement, 11,3 % des mères meurent entre 1840 et 1846. En 1847, Semmelweis fait laver les mains des médecins au chlore. De juin 1847 à février 1849 : 2,0 %. Pourquoi tant de médecins ont-ils refusé d'y croire ?

--- solution ---

Il ne pouvait pas expliquer le mécanisme : on ne connaissait pas encore les microbes. Et accepter le résultat voulait dire que des médecins avaient transmis la maladie. Aucune de ces raisons n'est un indice contre lui. L'écart, le moment et le nombre de mères pesaient très lourd.
:::

:::definition id=def-calibre titre="Être bien calibré"
Quand on se dit sûr à 80 %, avoir raison environ 80 fois sur 100. Cela se vérifie avec un carnet, et cela s'apprend.
:::

:::methode titre="Changer d'avis proprement"
1. Dire ce que l'on pensait, avec un degré de certitude.
2. Dire le fait nouveau, et son poids.
3. Bouger d'autant : un petit indice, un petit pas ; un grand, un grand.
4. Oublier ce qui est déjà dépensé.
:::

:::point id=P4 type=nombre reponse="30" unite="prédictions"
Quelqu'un se dit « sûr à 75 % » pour 40 prédictions. S'il se connaît bien, combien se réalisent ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez-moi une fois où vous avez changé d'avis. »"
On donne l'avis d'avant, le fait, puis ce qui a changé.

--- solution ---

« Je pensais qu'il fallait envoyer un message chaque semaine à nos adhérents. En regardant les chiffres, j'ai vu que la moitié ne les ouvrait plus après le troisième. J'ai proposé un message par mois, plus court. Je tenais à mon idée ; le chiffre pesait plus qu'elle. » L'exemple est fictif.
:::

## Récapitulatif {#S7}

:::resume
- Un indice pèse par la comparaison de deux mondes.
- Avant l'indice, demande si la chose est fréquente.
- Celui qui affirme prouve, et l'enjeu fixe le niveau.
- On peut décider en doutant : choisis ce qui se corrige.
- Un grand indice, un grand pas ; un petit, un petit.
:::

:::references
- [casscells-1978-boumans] couvre : la question du test et de la maladie rare. En anglais.
- [semmelweis-2022] couvre : les chiffres de Vienne, recalculés. En anglais.
- [mit-24-00] couvre : des introductions à la connaissance et au doute. En anglais.
:::
