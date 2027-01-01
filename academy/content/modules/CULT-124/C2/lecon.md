## Une antenne sur le toit {#S1}

:::presentation
Au Brésil, là où arrivent les feuilletons d'une chaîne de télévision, les femmes ont moins d'enfants. En Iran, une femme en avait presque sept vers 1984, et deux vers 2000. Presque partout, les familles ont rétréci. Ce chapitre montre comment on le mesure, dans quel ordre cela arrive, et pourquoi les chercheurs se disputent sur la cause. Il ne dit à personne combien d'enfants avoir.
:::

:::objectifs
- Lire un indice de fécondité sans lui faire dire autre chose.
- Raconter la transition démographique dans l'ordre.
- Séparer ce qui a commencé avant un programme de ce qui vient après.
- Distinguer vouloir et pouvoir.
:::

## Ce que l'on voit chez les autres {#S2}

:::definition id=def-norme titre="La norme"
**Ce qui paraît normal** autour de soi. Ce n'est pas une loi, personne ne la vote. On l'apprend en regardant les voisins, les cousins, et parfois un écran.
:::

:::exemple titre="Globo, ville après ville"
Une étude de 2012 compare les zones du Brésil couvertes par la chaîne Globo et celles qui ne le sont pas encore. Que trouve-t-elle, et comment écarte-t-elle le hasard ?

--- solution ---

Les femmes des zones couvertes ont moins d'enfants, surtout les plus modestes. Comme la chaîne arrive à des dates différentes, on peut comparer des endroits semblables, avec et sans elle. Et des enfants y portent plus souvent le prénom d'un personnage : on regardait vraiment. Je n'ai pas vu la taille exacte de l'effet.
:::

:::attention
« Après la télévision » ne veut pas dire « à cause de la télévision ». Il faut un endroit semblable où elle n'est pas arrivée.
:::

:::point id=P1 type=nombre unite="%" reponse="12.5"
Une ville fictive passe de 480 à 420 naissances par an. De combien de pour cent les naissances baissent-elles ?
:::

## Des enfants par femme {#S3}

:::definition id=def-indice titre="L'indice de fécondité"
Le **nombre moyen d'enfants par femme**, si chacune vivait toute sa vie avec les habitudes d'une année donnée. C'est une moyenne : elle ne décrit aucune femme.
:::

:::exemple titre="L'Iran en seize ans"
L'indice iranien est de 6,8 en 1984, d'environ 5,5 en 1988 et de près de 2 vers 2000. À quelle vitesse baisse-t-il ?

--- solution ---

De 4,8 enfants en seize ans : 0,3 par an en moyenne. Le point de départ varie un peu d'une source à l'autre. La chute est l'une des plus rapides que l'on connaisse. Elle tient entre la naissance d'une fille et le moment où elle devient mère.
:::

:::python
```python
def moyenne(L):
    return sum(L) / len(L)

anciennes = [7, 6, 8, 4, 9]
jeunes = [2, 1, 0, 3, 2]
print(moyenne(anciennes))
print(moyenne(jeunes))
print(round((6.8 - 2) / 16, 2))
```
```sortie
6.8
1.6
0.3
```
:::

:::attention
L'indice change avec l'année. Si beaucoup de femmes attendent un peu plus longtemps, il baisse, même si elles auront finalement autant d'enfants.
:::

:::point id=P2 type=nombre unite="enfants" reponse="2.5"
140 femmes interrogées ont eu 350 enfants en tout. Combien d'enfants par femme ?
:::

## On meurt moins, puis on naît moins {#S4}

:::definition id=def-transition titre="La transition démographique"
Le passage de **beaucoup de naissances et de décès** à **peu des deux**. Les décès baissent **d'abord**. Les naissances suivent, avec du retard. Pendant ce retard, la population grandit vite.
:::

:::propriete id=prop-solde titre="Le solde naturel"
Un pays de $n$ habitants, avec $a$ naissances et $b$ décès pour mille, gagne $n \times (a - b) \div 1\,000$ habitants par an, sans compter les arrivées et les départs.
:::

:::demonstration de=prop-solde
Il y a $n \div 1\,000$ groupes de mille habitants. Dans chacun, $a$ personnes naissent et $b$ meurent : le groupe gagne $a - b$ personnes. On multiplie par le nombre de groupes. Si $a = b$, la population ne bouge pas, que les deux nombres soient grands ou petits. Deux pays au même solde peuvent donc avoir des vies très différentes.
:::

:::exemple titre="Trois moments d'un pays fictif"
Pour mille habitants : 42 naissances et 38 décès, puis 40 et 15, puis 14 et 12. Que raconte cette suite ?

--- solution ---

D'abord, on gagne 4 personnes pour mille. Puis 25 : les décès se sont effondrés, et les naissances ont à peine bougé. Enfin 2. L'explosion du milieu ne vient pas d'un plus grand nombre de naissances. Elle vient des enfants qui ne meurent plus.
:::

:::attention
Une population où les familles sont devenues petites peut grandir encore longtemps, si elle est jeune.
:::

:::point id=P3 type=nombre unite="milliers" reponse="100"
Un pays fictif de 4 000 milliers d'habitants a 38 naissances et 13 décès pour mille. Combien de milliers d'habitants gagne-t-il en un an ?
:::

## Vouloir et pouvoir {#S5}

:::definition id=def-vouloir titre="Deux questions"
**Vouloir** : combien d'enfants les gens désirent. **Pouvoir** : ont-ils les moyens d'en avoir autant, ou de ne pas en avoir davantage ? Un pays peut manquer de l'un, de l'autre, ou d'aucun.
:::

:::exemple titre="La dispute de 1994"
Lant Pritchett affirme que le nombre d'enfants voulu explique environ 90 % des écarts entre pays, et que l'offre de contraception compte peu. Que lui répond-on ?

--- solution ---

Que les deux vont ensemble. En Iran, la baisse commence vers 1984, avant la reprise du programme public de 1989 : le désir avait déjà changé. Mais la chute la plus forte vient après : le programme l'a accélérée, disent les mêmes chercheurs. D'autres études critiquent aussi la méthode de Pritchett. Le débat n'est pas fermé.
:::

:::methode titre="Juger l'effet d'un programme"
1. Note la date où il commence.
2. Mesure la pente avant cette date.
3. Mesure la pente après.
4. Cherche un endroit semblable, sans programme.
:::

:::attention
En France, les familles ont commencé à rétrécir vers les années 1760, plus d'un siècle avant l'Angleterre. Une étude parle du recul de l'influence religieuse, d'autres de l'héritage partagé. Aucune pilule dans l'histoire.
:::

:::point id=P4 type=nombre unite="%" reponse="20"
Dans un pays fictif, l'indice passe de 7 à 6. Un programme commence, et l'indice descend à 2. Quelle part de toute la baisse a eu lieu avant le programme ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le berceau"
Dans notre famille, il y a un berceau en noyer. Sous le fond, chaque père a gravé des encoches, une par enfant. Mon arrière-grand-père en a fait onze. Mon grand-père, six. Mon père, une seule : c'est moi. Le berceau a passé trente ans au grenier, avec des pots de peinture dedans. Qu'ai-je fait, quand ma fille est née ?

--- solution ---

Je l'ai descendu, je l'ai lavé, et je l'ai retourné pour graver la mienne. J'ai compté les onze, avec le pouce. Quatre étaient plus petites que les autres, et il y avait un point à côté. J'ai appelé mon père. Il a mis du temps à répondre. « Ceux-là n'ont pas dormi longtemps dedans », a-t-il dit. Ma fille pleurait, dans l'autre pièce. J'ai gravé une encoche, toute seule, bien droite, sans point. Puis je l'ai couchée dessus. Il y avait de la place, beaucoup de place, et j'ai trouvé cela très beau.
:::

## Récapitulatif {#S7}

:::resume
Presque partout, on meurt moins, puis on naît moins. Entre les deux, la population grandit vite. L'indice de fécondité est une moyenne, et il ne juge personne. Pour trouver une cause, regarde ce qui avait commencé avant, et compare avec un endroit semblable. Vouloir et pouvoir jouent ensemble : on discute encore de leur part.
:::

:::references
- [globo-novelas] couvre : les feuilletons au Brésil.
- [iran-fecondite] couvre : la baisse en Iran et le programme de 1989.
- [wpp-2024] couvre : un enfant de moins que vers 1990.
- [pritchett-1994] couvre : le nombre d'enfants voulu.
- [france-fecondite-ancienne] couvre : la France des années 1760.
- [insee-bilan-2025] couvre : l'indice français de 2025.
:::
