## Sous deux kilomètres d'eau {#S1}

:::presentation
Ce chapitre descend au fond de la mer. Il raconte la vallée que Marie Tharp a dessinée, et qu'on n'a pas voulu voir. Il calcule l'âge d'un plancher avec une distance et une vitesse. Il distingue trois sortes de bords. Enfin, il compte ce qui naît et ce qui disparaît, et il dit ce que l'on discute encore.
:::

:::objectifs
- Trouver une profondeur avec un écho.
- Calculer l'âge d'un plancher, et la vitesse d'une plaque.
- Distinguer trois sortes de bords entre les plaques.
- Dire ce qui est mesuré, et ce qui reste discuté.
:::

## Une vallée que personne ne voit {#S2}

:::definition id=def-dorsale titre="Une dorsale"
Une longue **chaîne de montagnes sous la mer**, avec une vallée à son sommet. C'est l'endroit où le fond de l'océan **s'ouvre**.
:::

:::exemple titre="Du bavardage de fille"
En 1952, Marie Tharp transforme des sondages faits par des bateaux en dessin du fond de l'Atlantique. Elle voit une vallée au sommet de la chaîne. Son collègue Bruce Heezen répond que c'est du bavardage de fille. Qui avait raison, et comment l'a-t-on su ?

--- solution ---

La vallée était là. Heezen a mis environ un an à changer d'avis. En 1957, leur carte de l'Atlantique Nord paraît. En 1977, celle de tous les fonds marins. La remarque ne parlait pas du dessin, elle parlait de la personne qui dessinait. Les mesures, elles, ne savaient pas qui tenait le crayon.
:::

:::attention
Le son va à environ 1 500 m par seconde dans l'eau de mer. C'est une valeur ronde : elle change un peu avec le froid, le sel et la profondeur.
:::

:::point id=P1 type=nombre unite="m" reponse="3900"
Un écho revient après 5,2 secondes. Le son va à 1 500 m par seconde. Quelle est la profondeur, en mètres ?
:::

## Un plancher jeune {#S3}

:::definition id=def-plancher titre="Le plancher de l'océan"
La roche, sous l'eau et sous la boue. Elle **naît au milieu**, sur la dorsale, puis elle s'éloigne. Presque partout, elle a **moins de 200 millions d'années**.
:::

:::propriete id=prop-age titre="La distance donne l'âge"
Si une roche s'éloigne de la dorsale à $c$ cm par an, toujours à la même vitesse, alors à $d$ km de la dorsale, elle a $\dfrac{d}{10 \times c}$ millions d'années.
:::

:::demonstration de=prop-age
En un million d'années, 1 cm par an fait un million de centimètres. Cent centimètres font un mètre : cela fait 10 000 mètres, donc 10 km. À $c$ cm par an, la roche fait donc $10 \times c$ km par million d'années. Pour faire $d$ km, il lui faut autant de millions d'années que $10 \times c$ tient de fois dans $d$.
:::

:::exemple titre="Deux nombres qui se répondent"
L'Atlantique s'ouvre d'environ 2,5 cm par an. Là où il mesure 5 000 km, depuis combien de temps s'ouvre-t-il, si la vitesse n'a pas changé ?

--- solution ---

2,5 cm par an font 25 km par million d'années. $5\,000 \div 25 = 200$ millions d'années. Or les roches les plus vieilles que l'on trouve presque partout au fond des mers ont un peu moins de 200 millions d'années. L'un vient d'une règle, l'autre d'un laboratoire. Ils tombent au même endroit, et cela rend les deux plus solides.
:::

:::attention
Compte bien ce que tu mesures. La largeur de l'océan utilise la vitesse d'ouverture entière. La distance à la dorsale n'en utilise qu'un côté.
:::

:::point id=P2 type=nombre reponse="30"
Une roche s'éloigne de la dorsale à 3 cm par an. Elle est à 900 km. Quel est son âge, en millions d'années ?
:::

## Trois sortes de bords {#S4}

:::definition id=def-bords titre="Les bords des plaques"
Les plaques **s'écartent**, comme au milieu de l'Atlantique. Elles **se rapprochent**, comme l'Inde et l'Asie. Ou elles **glissent côte à côte**.
:::

:::exemple titre="L'Inde et l'Asie"
Il y a 80 millions d'années, l'Inde était à environ 6 400 km de l'Asie, et elle avançait d'environ 9 m par siècle. Le choc a eu lieu il y a 40 à 50 millions d'années. Et aujourd'hui ?

--- solution ---

Cela pousse toujours. L'Himalaya monte encore de plus d'un centimètre par an. Et le calcul nous apprend autre chose : à 9 m par siècle, il aurait fallu 71 millions d'années pour arriver. Elle en a mis 30 à 40. C'est notre raisonnement : elle est donc allée plus vite par moments.
:::

:::methode titre="Reconnaître un bord"
1. Cherche une ligne qui traversait : une route, une clôture, une côte.
2. Il y a un vide entre les deux morceaux : ils s'écartent.
3. Il y a un pli, ou un morceau passe sous l'autre : ils se rapprochent.
4. La ligne est décalée, sans vide ni pli : ils glissent.
:::

:::attention
Une vraie frontière mélange souvent deux gestes. Elle glisse, et elle pousse un peu en même temps.
:::

:::point id=P3 type=nombre unite="m" reponse="54"
Deux terres viennent l'une vers l'autre, à 7 et 2 cm par an. De combien de mètres se rapprochent-elles en 600 ans ?
:::

## Naître au milieu, disparaître au bord {#S5}

:::definition id=def-moteur titre="Ce que l'on sait du moteur"
Le **mouvement** des plaques est bien mesuré. Son **moteur** est encore discuté : la plaque qui plonge tire-t-elle le reste, ou la roche chaude du dessous l'entraîne-t-elle ?
:::

:::python
```python
mer = 2500
for n in [0, 10, 30, 50]:
    perte = (8 - 3) * 10 * n
    print(n, mer - perte)
```
```sortie
0 2500
10 2000
30 1000
50 0
```
:::

:::exemple titre="Ouvrir, puis refermer"
Une mer fictive de 2 500 km fabrique 3 cm de plancher par an, et en perd 8 sur ses bords. Que lui arrive-t-il ?

--- solution ---

Elle perd 50 km par million d'années. Au bout de 50 millions d'années, il ne reste rien, et deux terres se touchent. Si les bords avalaient moins que le milieu ne fabrique, elle s'élargirait. Un océan n'est donc pas un objet, avec un début et une forme. C'est un solde, entre une entrée et une sortie.
:::

:::attention
« On discute encore du moteur » ne veut pas dire « on ne sait pas si cela bouge ». Ce sont deux questions différentes, et la seconde a une réponse.
:::

:::point id=P4 type=nombre unite="km" reponse="1200"
Une mer de 2 000 km. Le milieu fabrique 3 cm par an, les bords en avalent 5. Quelle largeur lui reste-t-il dans 40 millions d'années, en km ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le plan de l'appartement"
Mon grand-père perdait la vue. Il ne sortait plus de sa chambre. Ma tante a passé trois nuits à mesurer l'appartement, en comptant ses pas dans le noir, les yeux fermés. Elle se cognait, et elle notait. Puis elle a fait une carte, sur un grand carton, avec de la ficelle collée pour les murs. Il a posé son doigt dessus. Qu'y a-t-il trouvé ?

--- solution ---

Le couloir, avec ses onze pas. La marche de la cuisine, faite avec deux épaisseurs. Il avançait lentement, et il disait « oui », « oui ». Au milieu du couloir, son doigt s'est arrêté sur un bouton de chemise. « Et là ? Il n'y a rien, là. » Elle a dit : « C'est là que je t'attends. » Le lendemain, il est sorti de sa chambre. Il a vécu sept ans avec cette carte, et il n'en a plus eu besoin au bout d'un mois. Nous avons rendu l'appartement au printemps. Nous l'avons traversé une dernière fois, vide. Au milieu du couloir, tout le monde s'est arrêté.
:::

## Récapitulatif {#S7}

:::resume
Le fond des océans naît sur les dorsales, là où Marie Tharp a vu une vallée. Il s'éloigne, puis il disparaît sur les bords : il est donc jeune. Un centimètre par an fait dix kilomètres par million d'années. Les plaques s'écartent, se rapprochent ou glissent. Leur mouvement est mesuré, leur moteur est encore discuté.
:::

:::references
- [tharp-aip] couvre : Marie Tharp, sa vallée et ses cartes.
- [usgs-mouvement-plaques] couvre : les vitesses et les trois sortes de bords.
- [croute-340-ma] couvre : l'âge des fonds marins, et l'exception méditerranéenne.
- [usgs-age-terre] couvre : l'âge de la Terre.
- [usgs-himalaya] couvre : le voyage de l'Inde et l'Himalaya.
- [plaques-moteur] couvre : les deux idées sur le moteur des plaques.
:::
