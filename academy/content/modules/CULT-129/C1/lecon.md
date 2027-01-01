## Des feuilles sous la glace {#S1}

:::presentation
Ce chapitre raconte une idée refusée qui avait raison. Il rassemble des indices des deux côtés d'un océan. Il montre pourquoi trois témoins qui ne se connaissent pas valent mieux que trois copies. Il calcule un mouvement trop lent pour être vu. Enfin, il prend au sérieux ceux qui ont dit non.
:::

:::objectifs
- Donner trois indices d'un ancien continent unique.
- Dire si deux indices sont indépendants, et ce que cela change.
- Calculer le chemin parcouru par une côte en plusieurs siècles.
- Dire pourquoi une bonne idée a été refusée, sans se moquer.
:::

## Des deux côtés de l'océan {#S2}

:::definition id=def-indice titre="Un bon indice"
Un fait que **l'idée explique bien**, et que le reste explique **mal**. Un animal qui ne peut pas traverser la mer, trouvé sur ses deux rives, est un bon indice.
:::

:::exemple titre="Trente-cinq livres de roches"
En février 1912, l'équipe de Robert Scott revient du pôle Sud, épuisée. Elle garde pourtant 35 livres de roches, environ 16 kg. Dedans, des feuilles fossiles d'une plante disparue, Glossopteris. Que peut-on en conclure, ce soir-là ?

--- solution ---

Que des plantes ont poussé en Antarctique. Rien de plus, pour l'instant : le climat a pu changer, ou la terre a pu se déplacer. Mais d'autres indices arrivent. Un petit reptile, Mesosaurus, ne se trouve qu'en Afrique australe et à l'est de l'Amérique du Sud. On discute encore de l'eau où il vivait. On ne pense pas qu'il ait pu traverser un océan.
:::

:::attention
Quand tu comptes ce qui va ensemble, compte aussi ce qui ne va pas, et mets à part ce que tu n'as pas pu voir.
:::

:::point id=P1 type=nombre unite="%" reponse="75"
On compare 24 couches de deux falaises. 18 se retrouvent dans le même ordre. Quelle part, en pour cent ?
:::

## Trois témoins qui ne se connaissent pas {#S3}

:::definition id=def-independants titre="Des indices indépendants"
Des indices dont **aucun ne vient d'un autre**. Connaître le premier ne t'aide pas à deviner le second par hasard.
:::

:::propriete id=prop-produit titre="Le hasard doit réussir plusieurs fois"
Si un premier indice arrive par hasard 1 fois sur $a$, et un second, indépendant, 1 fois sur $b$, alors les deux arrivent ensemble par hasard 1 fois sur $a \times b$.
:::

:::demonstration de=prop-produit
Imagine $a \times b$ mondes. Le premier hasard se produit dans une part $\dfrac{1}{a}$ d'entre eux, donc dans $b$ mondes. Comme le second ne dépend pas du premier, il se produit aussi 1 fois sur $b$ parmi ces $b$ mondes. Il en reste un seul. Si le second était une copie du premier, il se produirait dans tous ces $b$ mondes, et on n'aurait rien gagné.
:::

:::exemple titre="Le voyage d'Alexander du Toit"
En 1923, le géologue sud-africain Alexander du Toit passe cinq mois en Argentine, au Paraguay et au Brésil. Il compare les roches avec celles de son pays. En 1937, il publie un livre dont le titre veut dire « Nos continents vagabonds ». Qu'apporte-t-il de plus que la forme des côtes ?

--- solution ---

Un témoin nouveau. La forme d'une côte se voit sur une carte. L'ordre des roches se lit sur place, avec un marteau. Les fossiles sont un troisième témoin. Aucun des trois ne vient des autres, et ils racontent la même histoire. C'est bien plus fort que trois cartes.
:::

:::attention
Les « 1 sur 10 » de ce chapitre sont inventés pour l'exercice. Dans la vraie vie, ces chances sont difficiles à estimer. L'idée à garder : une copie n'ajoute rien.
:::

:::point id=P2 type=nombre reponse="360"
Un indice arrive par hasard 1 fois sur 12. Un autre, indépendant, 1 fois sur 30. Les deux ensemble : 1 fois sur combien ?
:::

## Deux mètres par vie {#S4}

:::definition id=def-lenteur titre="Un mouvement lent"
Un mouvement qu'une personne ne voit pas **pendant sa vie**, et qui change tout **parce qu'il dure**. Pour une côte, c'est souvent quelques centimètres par an.
:::

:::python
```python
vitesse = 2.5
for ans in [1, 80, 535]:
    cm = ans * vitesse
    print(ans, cm / 100)
```
```sortie
1 0.025
80 2.0
535 13.375
```
:::

:::exemple titre="Une vie, un lit"
L'Atlantique s'ouvre d'environ 2,5 cm par an. Combien pendant une vie de 80 ans ? Et pendant 200 millions d'années ?

--- solution ---

$80 \times 2{,}5 = 200$ cm, soit 2 mètres. Et 200 millions d'années font 500 millions de centimètres, donc 5 000 km : un océan. C'est la même vitesse, et le même calcul. Seule la durée a changé. Notre vie est trop courte pour que nos yeux soient de bons témoins.
:::

:::attention
« Je ne l'ai jamais vu bouger » parle de toi, et de ta durée. Cela ne parle pas encore de la montagne.
:::

:::point id=P3 type=nombre unite="m" reponse="12"
Une côte avance de 4 cm par an. De combien de mètres avance-t-elle en 300 ans ?
:::

## Pourquoi on a dit non {#S5}

:::definition id=def-refus titre="Un bon refus"
Un refus qui **dit quelle preuve le ferait changer**. Il laisse une question ouverte. L'autre refus ferme la porte, et il ne parle que de celui qui refuse.
:::

:::methode titre="Accueillir une idée étrange"
1. Redis l'idée avec tes mots, jusqu'à ce que l'autre dise « oui, c'est cela ».
2. Cherche ce qu'elle explique bien.
3. Cherche ce qu'elle n'explique pas encore.
4. Dis quelle preuve te ferait changer d'avis.
5. Demande si un instrument peut déjà la donner.
:::

:::exemple titre="Ils n'étaient pas stupides"
Alfred Wegener présente son idée en janvier 1912. Il n'a ni moteur pour pousser les continents, ni mesure de leur mouvement. Aux États-Unis, beaucoup de géologues la refusent. Est-ce seulement de la moquerie ?

--- solution ---

Non. L'historienne Naomi Oreskes a montré que l'idée heurtait aussi leur façon de travailler, et ce qu'ils savaient de l'équilibre de la croûte terrestre. Refuser une idée sans moteur ni mesure n'était pas absurde. L'erreur, c'est notre lecture, était de passer de « pas encore montré » à « impossible ». Quand les mesures sont venues, l'idée est revenue avec elles.
:::

:::attention
Cette histoire ne dit pas que toute idée refusée est bonne. Pour un Wegener, il y a beaucoup d'armoires qui ne bougent pas la nuit.
:::

:::point id=P4 type=nombre unite="ans" reponse="200"
Un instrument se trompe de 6 m. Une côte avance de 3 cm par an. Au bout de combien d'années le mouvement dépasse-t-il l'erreur ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le puzzle en bois"
Mon grand-père avait un puzzle du monde, en bois. Nous le faisions chaque dimanche de pluie. Cet hiver-là, mes parents venaient de se séparer, et j'avais une valise chez l'un et une valise chez l'autre. J'avais huit ans. Un dimanche, il a pris l'Amérique du Sud, et il l'a poussée doucement contre l'Afrique. Pourquoi ?

--- solution ---

« Regarde », a-t-il dit. « Elles étaient ensemble. » J'ai demandé si elles allaient revenir. Il ne m'a pas menti. Il a dit que non, qu'il y avait un océan maintenant, et qu'il s'élargissait un peu chaque année. Puis il a posé un doigt de chaque côté. « Mais il y a les mêmes fougères ici et là. Dans la pierre. Personne ne peut les enlever. » J'ai longtemps regardé le bois. J'ai quarante ans. Mes parents vivent à six cents kilomètres l'un de l'autre. L'autre jour, ma fille a ri, la tête en arrière, et ils ont dit au téléphone, chacun de son côté : « C'est moi. »
:::

## Récapitulatif {#S7}

:::resume
Des fossiles, des roches et des côtes se répondent des deux côtés d'un océan. Des indices indépendants se renforcent ; une copie n'ajoute rien. Quelques centimètres par an suffisent, avec du temps. En 1912, il manquait un moteur et une mesure. Un bon refus dit quelle preuve le ferait changer d'avis.
:::

:::references
- [scott-glossopteris] couvre : les roches gardées par l'équipe de Scott.
- [geolsoc-fossiles-sud] couvre : Mesosaurus et les fossiles des deux rives.
- [du-toit-continents] couvre : le voyage et le livre d'Alexander du Toit.
- [usgs-wegener] couvre : Alfred Wegener et son idée de 1912.
- [usgs-mouvement-plaques] couvre : la vitesse d'ouverture de l'Atlantique.
- [oreskes-derive-refus] couvre : les raisons du refus aux États-Unis.
:::
