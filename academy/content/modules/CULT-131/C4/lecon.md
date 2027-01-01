## Un d qui s'est trompé de porte {#S1}

:::presentation
Ce chapitre parle des lettres que l'on écrit et que l'on n'entend pas. Certaines se souviennent du latin. Une, au moins, se souvient de travers. On verra comment une famille de mots fait sonner une lettre muette, ce que mesure une dictée donnée deux fois, et ce que disent ceux qui veulent changer l'orthographe, et ceux qui veulent la garder.
:::

:::objectifs
- Dire si une lettre muette porte un vrai souvenir ou un faux.
- Retrouver une lettre muette grâce à un mot de la même famille.
- Comparer deux époques avec la même épreuve, sans inventer la cause.
- Exposer les deux camps, avec leurs meilleurs arguments.
:::

## Une lettre qui se souvient, parfois de travers {#S2}

:::definition id=def-muette titre="Une lettre muette"
C'est une lettre que l'on **écrit**, et que l'on **n'entend pas**. Elle peut rappeler un ancêtre, relier une famille, séparer deux mots qui sonnent pareil, ou être là par erreur.
:::

:::exemple titre="Poids, doigt, temps"
« Doigt » vient de « digitum ». « Temps » vient de « tempus ». « Poids » vient de « pensum ». Quelle lettre ment ?

--- solution ---

Le d de « poids ». Il y a un g dans « digitum », et un p dans « tempus ». Il n'y a pas de d dans « pensum ». On écrivait « pois » au XIIe siècle. Un imprimeur savant, Estienne, a cru que le mot venait de « pondus », et il a ajouté la lettre. Selon les pages, on date cette forme du XVe ou du XVIe siècle. Elle a au moins un mérite : elle évite de peser les petits pois.
:::

:::attention
Un mot latin qui ressemble n'est pas toujours l'ancêtre. « Pondus » veut bien dire « poids », et il n'a pourtant rien donné ici.
:::

:::point id=P1 type=nombre unite="min" reponse="12"
Une page fictive de 1 500 lettres, dont 16 % de muettes. On pose 20 lettres par minute. Combien de minutes pour les muettes ?
:::

## La famille fait entendre la lettre {#S3}

:::definition id=def-famille titre="Une famille de mots"
Ce sont des mots bâtis sur la **même racine**. Une lettre muette chez l'un **s'entend** souvent chez l'autre : « grand » et « grandeur », « long » et « longueur ».
:::

:::exemple titre="Bavard et buvard"
Des enfants écrivent plus souvent le d de « bavard » que celui de « buvard ». Les deux sont muets. Pourquoi cet écart ?

--- solution ---

Parce que « bavarder » existe, et que l'on y entend le d. « Buvard » n'a pas de parent de ce genre. Les enfants se servent donc des familles, même quand personne ne leur a donné la règle. Dans une autre expérience, avec des mots inventés, l'oubli de la lettre muette faisait 95 % des erreurs. Ils écrivaient très bien ce qu'ils entendaient.
:::

:::python
```python
def cousin(mot, v):
    for a in v:
        if a.startswith(mot):
            return a != mot
    return False

print(cousin("bavard", ["bavarder"]))
print(cousin("buvard", ["boire"]))
print(cousin("par", ["parapluie"]))
```
```sortie
True
False
True
```
:::

:::exemple titre="Lire la sortie"
Le troisième résultat dit que « par » a pour cousin « parapluie ». Est-ce vrai ?

--- solution ---

Non. Le programme compare des lettres, et il ignore le sens. Il trouve une ressemblance, comme Estienne avec « pondus ». Un outil qui cherche des cousins a besoin de quelqu'un qui connaît la famille.
:::

:::attention
L'astuce ne marche pas partout. Certains mots n'ont pas de cousin, et d'autres ont un cousin trompeur : « abri » n'a pas de t, et pourtant on dit « abriter ».
:::

:::point id=P2 type=nombre unite="mots" reponse="56"
Une dictée fictive de 80 mots. 60 ont un cousin, et on en réussit 80 %. Les 20 autres n'en ont pas, et on en réussit 40 %. Combien de mots réussis en tout ?
:::

## La même dictée, trente-quatre ans après {#S4}

:::definition id=def-comparer titre="Une comparaison honnête"
On donne la **même épreuve**, au **même âge**, avec la **même correction**. Alors seulement, l'écart parle des élèves, et non de l'épreuve.
:::

:::propriete id=prop-moyenne titre="Une moyenne tire vers le plus grand groupe"
Quand deux groupes ont des résultats différents, la moyenne de l'ensemble est entre les deux, et plus près de celle du groupe le plus nombreux.
:::

:::demonstration de=prop-moyenne
Soient $m$ élèves avec une moyenne $a$, et $n$ élèves avec une moyenne $b$, où $a < b$. La moyenne de tous est $(m \times a + n \times b) \div (m + n)$. Son écart avec $a$ vaut $n \times (b - a) \div (m + n)$. Son écart avec $b$ vaut $m \times (b - a) \div (m + n)$. Les deux sont positifs, donc elle est entre les deux. Si $m$ est plus grand que $n$, le premier écart est plus petit que le second : elle est plus près de $a$. En 2021, 19,4 est entre 15,5 et 21,9.
:::

:::exemple titre="De 10,7 à 19,4"
En France, la même dictée a été donnée en CM2. Erreurs en moyenne : 10,7 en 1987, 14,7 en 2007, 18 en 2015, 19,4 en 2021. Que peut-on dire, et que ne peut-on pas dire ?

--- solution ---

On peut dire que le nombre d'erreurs a presque doublé, et que la hausse a ralenti après 2015. On peut dire aussi que l'école compte : 15,5 erreurs dans les plus favorisées, 21,9 dans les moins favorisées. On ne peut pas dire pourquoi. Ce n'est pas la faute de la dictée. C'est un thermomètre.
:::

:::attention
« Le niveau baisse » est une phrase sans objet. Le niveau de quoi ? Cette dictée mesure l'orthographe d'un texte. Elle ne mesure ni la lecture, ni les idées.
:::

:::point id=P3 type=nombre unite="%" reponse="60"
Une dictée fictive, la même deux fois. 20 erreurs en moyenne la première année, et 32 la seconde. Quelle hausse, en % ?
:::

## Changer, ou garder {#S5}

:::definition id=def-convention titre="Une convention"
C'est un **accord**. Elle vaut parce qu'elle est **partagée**. On peut en choisir une autre, et il faut alors que beaucoup de gens changent ensemble.
:::

:::exemple titre="Deux camps, autant de place"
Faut-il simplifier l'orthographe du français ?

--- solution ---

Ceux qui veulent changer disent : certaines lettres sont des erreurs, et les heures passées à les apprendre manquent ailleurs. Ceux qui veulent garder répondent : l'écriture relie les familles de mots, elle garde lisibles les textes anciens, et deux formes à la fois troublent l'élève. En 1990, on a touché un peu plus de 2 000 mots, sans interdire l'ancienne forme. L'école française a pris les nouvelles pour référence en 2016. Aucun des deux camps n'a été content, et c'est parfois le signe d'un compromis.
:::

:::exemple titre="La Turquie change d'alphabet"
La loi du 1er novembre 1928 remplace l'alphabet arabe par l'alphabet latin. La part des gens qui savent lire passe de 10,5 % en 1927 à 20,4 % en 1935. L'alphabet a-t-il suffi ?

--- solution ---

On ne peut pas le dire. Une étude explique le manque de lecteurs par l'histoire du pays plus que par la difficulté des anciennes lettres. Les écoles ont changé en même temps. Et il y a un prix : les lettres d'un grand-père sont devenues illisibles pour ses petits-enfants.
:::

:::attention
Le temps gagné se compte bien. Ce que l'on perd se compte mal. Ce n'est pas une raison pour l'oublier, ni pour s'en servir à chaque fois comme d'un frein.
:::

:::point id=P4 type=nombre unite="ans" reponse="3"
Une réforme fictive. 54 millions d'adultes passent 4 heures à s'habituer, une fois. 9 millions d'élèves gagnent 8 heures par an. Au bout de combien d'années est-ce remboursé ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Cher Monsieur"
Ma grand-mère a appris à écrire à soixante et onze ans. Elle avait élevé cinq enfants, et elle n'avait jamais osé le leur dire. Elle signait les carnets de notes d'une croix très soignée. Sa première lettre a été pour mon grand-père. Il était assis dans la pièce à côté. Elle y a mis trois jours. Elle voulait que je corrige. Il y avait quatorze fautes en cinq lignes. Que fallait-il faire ?

--- solution ---

J'ai lu. « Cher Monsieur, je vous écri pour la premiere foi. Je suis tre contente de vous connaitre. » J'avais le crayon à la main. J'ai rendu la feuille, et j'ai dit qu'il manquait seulement un timbre. Elle est allée en chercher un. Elle a mis son manteau, et elle a posté la lettre au coin de la rue. Le facteur l'a rapportée le surlendemain. Mon grand-père l'a ouverte avec un couteau. Il l'a lue deux fois. Puis il est allé se raser, à quatre heures de l'après-midi, il a mis une cravate, et il a frappé à la porte de la cuisine.
:::

## Récapitulatif {#S7}

:::resume
Une lettre muette rappelle parfois un ancêtre, et parfois elle se trompe, comme le d de poids. Un mot de la même famille la fait entendre. La même dictée donnée deux fois mesure un écart, sans en dire la cause. L'orthographe est un accord : on peut la changer, à condition d'être nombreux.
:::

:::references
- [poids-academie] couvre : l'histoire du d de « poids ».
- [oqlf-muettes] couvre : les consonnes finales que l'on n'entend pas.
- [universalis-morphologie] couvre : « bavard » et « buvard ».
- [senechal-cnesco-2018] couvre : l'oubli de la lettre muette.
- [dictee-depp-2022] couvre : la même dictée, de 1987 à 2021.
- [rectifications-oqlf] couvre : les rectifications de 1990.
- [turquie-1928-cambridge] couvre : le changement d'alphabet en Turquie.
:::
