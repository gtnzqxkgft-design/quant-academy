## Première, sans bouger {#S1}

:::presentation
En 2018, Jakarta est la 33e ville du monde. En 2025, elle est la première. Entre les deux, l'ONU a surtout changé sa façon de tracer les villes. Ce chapitre apprend à demander où s'arrête une ville, d'où vient un nombre que tout le monde répète, et comment une ville grandit vraiment. Il ne dit pas s'il faut y vivre.
:::

:::objectifs
- Dire ce qu'une règle fait entrer dans une ville, et ce qu'elle laisse dehors.
- Remonter d'un nombre répété à celui qui a compté.
- Séparer les naissances et les arrivées dans la croissance d'une ville.
- Calculer ce que l'on partage quand on vit serrés.
:::

## Où s'arrête une ville {#S2}

:::definition id=def-ville titre="Une ville, selon l'ONU depuis 2025"
Des **carrés d'un kilomètre de côté qui se touchent**, avec **au moins 1 500 habitants** chacun, et **au moins 50 000** en tout. La règle est la **même pour tous les pays**, et elle ignore les limites des communes.
:::

:::exemple titre="Jakarta passe devant Tokyo"
Rapport de 2018 : Tokyo première, 37 millions d'habitants, Jakarta 33e. Rapport de 2025 : Jakarta première avec 41,9 millions, Dacca deuxième, Tokyo troisième avec 33,4. Comment est-ce possible ?

--- solution ---

La règle a changé. Avant, chaque pays donnait sa propre définition. Maintenant, on suit les carrés peuplés, même au-delà de la mairie. Tokyo « perd » 3,6 millions d'habitants qui n'ont pas bougé. Jakarta grandit aussi pour de bon, mais ce saut-là vient de la carte.
:::

:::attention
Ne compare pas deux rapports sans avoir vérifié qu'ils utilisent la même règle.
:::

:::point id=P1 type=nombre unite="%" reponse="75"
Une commune fictive a 200 milliers d'habitants. Autour, sans un champ entre les deux, vivent 150 milliers de personnes. Si l'on compte tout, de combien de pour cent la ville grandit-elle ?
:::

## Un nombre qui flotte {#S3}

:::definition id=def-marge titre="Un nombre qui flotte"
Deux comptes sérieux d'un même lieu donnent rarement le **même nombre** : la limite, la date et la méthode changent. On donne alors une **fourchette**. Un nombre **six fois trop grand**, lui, n'est pas une marge.
:::

:::exemple titre="Le million de Kibera"
On a longtemps écrit que Kibera, un quartier de Nairobi, avait un million d'habitants. Le recensement de 2009 en compte 170 070. Un relevé avec des cartes, la même année, en trouve environ 200 000, et un autre projet un peu plus. Que retient-on ?

--- solution ---

Environ 200 000, selon la méthode. Le million est presque six fois trop grand par rapport au recensement. Il a été recopié, d'un texte à l'autre. Un recensement peut aussi oublier des gens : c'est pour cela que l'on garde la fourchette, et non un seul nombre.
:::

:::methode titre="Remonter à la source"
1. Cherche qui le texte cite.
2. Ouvre ce texte-là, et recommence.
3. Arrête-toi devant celui qui a compté.
4. Note sa date, sa limite et sa méthode.
:::

:::attention
Corriger un nombre ne veut pas dire que le problème est petit. Cela sert à prévoir la bonne quantité d'aide.
:::

:::point id=P2 type=nombre unite="fois" reponse="6"
On répète qu'un quartier fictif a 900 000 habitants. Des agents en comptent 150 000. Le nombre répété est combien de fois trop grand ?
:::

## Comment une ville grandit {#S4}

:::definition id=def-croissance titre="Trois façons de grandir"
Une ville grandit par ses **naissances, moins ses décès**, par ses **arrivées, moins ses départs**, et en **absorbant** les villages voisins.
:::

:::propriete id=prop-part titre="La part des naissances"
Avec $a$ naissances, $b$ décès, $c$ arrivées et $d$ départs, la part de la croissance due aux naissances est $(a - b) \div (a - b + c - d)$, quand les deux gains sont positifs.
:::

:::demonstration de=prop-part
Les naissances et les décès changent la population de $a - b$. Les arrivées et les départs la changent de $c - d$. Le changement total est la somme des deux. Une part, c'est le morceau sur le tout : on divise donc $a - b$ par cette somme. Si l'un des deux gains était négatif, le mot « part » n'aurait plus de sens simple, et l'on donnerait les deux nombres.
:::

:::exemple titre="Ce que montre l'étude de 2017"
On explique souvent la croissance des villes par l'exode des campagnes. Que répondent Jedwab, Christiaensen et Gindelsky ?

--- solution ---

Que, dans beaucoup de pays en développement, de 1960 à 2010, les naissances en ville, plus nombreuses que les décès, expliquent une grande part de la croissance. Dans les villes d'usines de l'Europe d'autrefois, c'était l'inverse : les décès effaçaient les naissances, et il fallait des campagnards pour que la ville grandisse. La migration compte aussi. L'une n'annule pas l'autre.
:::

:::python
```python
def part(a, b, c, d):
    vies = a - b
    valises = c - d
    return vies * 100 / (vies + valises)

print(part(36, 8, 30, 18))
print(part(20, 8, 26, 8))
```
```sortie
70.0
40.0
```
:::

:::attention
« La ville attire » et « la ville fait des enfants » sont deux phrases vraies. Demande laquelle pèse le plus, ici et maintenant.
:::

:::point id=P3 type=nombre unite="%" reponse="60"
Une ville fictive, en un an, en milliers : 34 naissances, 10 décès, 30 arrivées, 14 départs. Quelle part de sa croissance vient de ses naissances, décès retirés ?
:::

## Vivre serrés {#S5}

:::definition id=def-densite titre="La densité"
Le **nombre d'habitants au kilomètre carré**. Une ville peut être immense et peu dense, ou petite et très serrée.
:::

:::exemple titre="Un kilomètre de rue, deux prix"
Un kilomètre de rue fictive coûte 60 000 euros. Il dessert 75 habitants au village, et 2 400 en ville. Que montre la comparaison, et que cache-t-elle ?

--- solution ---

Elle montre 800 euros par habitant d'un côté, et 25 de l'autre. Vivre serrés permet de partager les tuyaux, les bus et les hôpitaux. Elle cache le loyer, le bruit, l'air, les maladies qui passent d'une personne à l'autre, et le prix que chacun donne au silence. Ceux qui aiment la ville et ceux qui la fuient peuvent tous refaire ce calcul, et le trouver juste.
:::

:::attention
« Coûter plus cher » ne veut pas dire « devoir payer plus ». La première phrase se calcule. La seconde se décide.
:::

:::point id=P4 type=nombre unite="euros" reponse="50"
Une rue fictive coûte 90 000 euros. Elle a 30 immeubles de 60 habitants. Combien d'euros par habitant ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La soupe de la gare"
Mon père est arrivé en ville à dix-neuf ans, avec une valise et une adresse sur un papier. L'adresse n'existait pas. Il a passé la nuit dans la gare. Vers cinq heures, une femme qui ouvrait son comptoir lui a servi un bol de soupe. « Tu paieras quand tu travailleras », a-t-elle dit. Il l'a payée six mois plus tard. Pourquoi retourne-t-il encore à la gare, chaque année, le 3 octobre ?

--- solution ---

Il arrive vers cinq heures. Il commande deux soupes, et il regarde les bancs. Je l'ai accompagné, une fois. « Comment tu sais à qui la donner ? » Il a montré un garçon, au fond. « Ceux qui attendent un train enlèvent leurs chaussures », a-t-il dit. « Lui, il les a gardées lacées. Il ne sait pas où il va. » Il a traversé le hall avec le bol, sans en renverser. Je n'ai pas entendu ce qu'il disait. J'ai vu le garçon chercher de l'argent dans sa poche, et mon père faire non de la tête. Il est revenu s'asseoir. « Il paiera quand il travaillera », a-t-il dit.
:::

## Récapitulatif {#S7}

:::resume
Une ville n'a pas de bord naturel : une règle le trace, et le nombre en dépend. Un nombre répété partout peut n'avoir jamais été compté. Les villes grandissent par leurs naissances, et pas seulement par les arrivées. Elles absorbent aussi leurs voisins. Vivre serrés partage les coûts, et les gênes aussi.
:::

:::references
- [jakarta-2025] couvre : Jakarta, Tokyo, Dacca et la nouvelle règle.
- [wup-2025] couvre : la part des villes dans l'humanité.
- [kibera-2009] couvre : les comptes de Kibera.
- [jedwab-2017] couvre : les naissances dans la croissance des villes.
:::
