## Debout, puis couché {#S1}

:::presentation
Ce chapitre apprend à lire une falaise. Il donne la règle : le bas est le début. Il montre ensuite que le livre a des pages arrachées, et qu'il est parfois à l'envers. Il range toute l'histoire de la Terre dans une année. Enfin, il sépare deux questions : qui était là avant, et depuis combien de temps.
:::

:::objectifs
- Mettre des couches dans l'ordre, et dire ce qui te ferait changer d'avis.
- Reconnaître un temps qui manque, et le mesurer.
- Ramener un très grand nombre à une durée familière.
- Dire pourquoi un ordre ne donne pas un âge, et ce qu'est une demi-vie.
:::

## Le bas est le début {#S2}

:::definition id=def-couches titre="La règle des couches"
Dans des roches que **rien n'a bousculées**, une couche est **plus jeune** que celle qu'elle recouvre. Nicolas Sténon l'écrit en 1669.
:::

:::exemple titre="Des dents de requin dans la pierre"
On trouvait dans la roche des pointes luisantes, que l'on appelait « langues de pierre ». Sténon les compare aux dents d'un requin : ce sont les mêmes. Qu'est-ce que cela prouve sur la roche ?

--- solution ---

La dent était là d'abord. Elle est tombée dans une boue encore molle, qui a durci autour. La pierre a donc une histoire : elle n'a pas toujours été de la pierre. C'est la même idée que pour les couches. Ce qui porte, et ce qui est enfermé, étaient là avant.
:::

:::attention
Une couche épaisse n'a pas forcément demandé plus de temps qu'une couche mince. Un torrent dépose vite, et un lac calme lentement.
:::

:::point id=P1 type=nombre unite="ans" reponse="360"
Une couche de boue mesure 180 cm. Le lac en déposait 5 mm par an. Combien d'années a-t-il fallu ?
:::

## Des pages arrachées {#S3}

:::definition id=def-discordance titre="Une discordance"
Une surface entre deux paquets de roches qui **ne se suivent pas**. Entre les deux, des roches ont été basculées ou usées. Elle marque un **temps qui manque**.
:::

:::exemple titre="Siccar Point, juin 1788"
Sur la côte d'Écosse, James Hutton conduit deux amis devant une falaise. Du grès rouge, presque couché, repose sur des couches plus anciennes, dressées debout. John Playfair écrit que l'esprit a le vertige, à regarder si loin dans le temps. Que voyait-il ?

--- solution ---

Cinq moments dans un seul mur. Des couches se déposent à plat. Elles durcissent. Elles sont dressées. Elles sont usées. Puis d'autres viennent par-dessus. Aucun de ces moments n'est rapide. Hutton n'avait pas de nombre d'années à donner. Il pouvait seulement montrer qu'il en fallait énormément.
:::

:::attention
Des couches peuvent être retournées. Avant d'appliquer la règle, cherche un indice du haut et du bas : des traces de pas, des rides laissées par l'eau.
:::

:::point id=P2 type=nombre unite="m" reponse="810"
Dans une falaise fictive, le paquet du bas finit il y a 320 millions d'années, et celui du haut commence il y a 185 millions. Il se dépose d'habitude 6 m par million d'années. Combien de mètres manquent ?
:::

## Toute l'histoire en un an {#S4}

:::definition id=def-calendrier titre="Le calendrier de la Terre"
La Terre a environ **4,54 milliards d'années**, à moins de 1 % près. Rangées dans une année, **un jour** vaut environ 12,4 millions d'années, et **une minute** environ 8 600 ans.
:::

:::methode titre="Placer un événement"
1. Écris son âge en millions d'années.
2. Divise par 12,4 : tu as un nombre de jours avant la fin.
3. Recule depuis le 31 décembre à minuit.
4. S'il reste moins d'un jour, compte en minutes.
:::

:::exemple titre="Trois dates sur le calendrier"
Le Cambrien commence il y a 538,8 millions d'années. Les plus anciens restes connus de notre espèce ont environ 315 000 ans. La visite de Siccar Point date de 1788. Où les poser ?

--- solution ---

Le Cambrien : $538{,}8 \div 12{,}4$, environ 43 jours avant la fin, vers le 18 novembre. Notre espèce : $315\,000 \div 8\,600$, environ 37 minutes avant minuit, vers 23 h 23. La visite de 1788 : moins de deux secondes. Hutton et nous avons regardé la falaise presque en même temps.
:::

:::attention
Ce calendrier aide à sentir les durées. Il n'explique rien. Les grands événements ne sont pas arrivés « parce que » c'était novembre.
:::

:::point id=P3 type=nombre unite="feuilles" reponse="24"
Sur un rouleau de papier, chaque feuille vaut 20 millions d'années. Un animal a vécu il y a 480 millions d'années. À combien de feuilles de la fin faut-il le poser ?
:::

## L'ordre n'est pas un âge {#S5}

:::definition id=def-demi-vie titre="La demi-vie"
Le temps au bout duquel **la moitié** des atomes instables s'est transformée. Ensuite, la moitié du reste. C'est l'horloge qui donne un **âge** à une roche.
:::

:::propriete id=prop-moities titre="Ce qui reste"
Après $k$ demi-vies, il reste une part $\dfrac{1}{2^k}$ des atomes du départ. Si chaque demi-vie dure $t$, l'âge est $k \times t$.
:::

:::demonstration de=prop-moities
Au départ, la part est 1. Après une demi-vie, elle est multipliée par $\dfrac{1}{2}$. Après une autre, elle l'est encore, et ainsi de suite. Au bout de $k$ fois, on a multiplié $k$ fois par $\dfrac{1}{2}$, et il reste $\left(\dfrac{1}{2}\right)^k = \dfrac{1}{2^k}$. Chaque étape a duré $t$, donc $k$ étapes ont duré $k \times t$. Ce reste n'est pas zéro, mais il devient vite trop petit pour être bien mesuré.
:::

:::exemple titre="Un coquillage à trois mille mètres"
Quelqu'un trouve un coquillage dans une roche, en haut d'une montagne. Il en conclut que la mer montait jusque-là. Est-ce la meilleure idée ?

--- solution ---

Il faudrait une quantité d'eau énorme, et dire où elle est partie. Il y a plus simple. Le coquillage est mort au fond d'une mer. La boue a durci autour. Puis le fond lui-même est monté, poussé par les plaques. L'Himalaya grandit encore. Le coquillage a fait le voyage sans bouger.
:::

:::python
```python
reste = 800
age = 0
while reste > 100:
    reste = reste / 2
    age = age + 50
    print(age, reste)
```
```sortie
50 400.0
100 200.0
150 100.0
```
:::

:::attention
« Plus vieux » répond à une question. « De combien » en est une autre. La pile répond à la première, et l'atome à la seconde.
:::

:::point id=P4 type=nombre reponse="105"
Dans une roche fictive, il reste un atome instable sur 8. La moitié disparaît tous les 35 millions d'années. Quel est l'âge de la roche, en millions d'années ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le portail"
Chaque printemps, mon père repeignait le portail, et l'un de nous choisissait la couleur. Il ne grattait pas la précédente. « Elle tient, laisse-la. » Il y a eu du bleu, de l'orange, un vert affreux qui était à moi. À la mort de mes parents, il a fallu vendre. L'acheteur voulait un portail neuf. Que faire du vieux ?

--- solution ---

Mon frère a apporté du papier de verre. Il a frotté un petit rond, pas plus grand qu'une pièce. Les couleurs sont apparues l'une autour de l'autre, comme dans une bille. Nous avons compté depuis le milieu. Le gris, c'était avant nous. Le bleu, mon frère. L'orange, ma sœur. Entre mon vert et le blanc, il y avait une ligne noire, très fine, de la saleté et de la pluie. Nous nous sommes regardés. C'était l'année où maman était à l'hôpital. Personne n'avait peint. L'acheteur attendait derrière, avec son mètre. Il s'est penché. Il a dit qu'après tout, un portail, c'était un portail. Sa fille a six ans. Elle a demandé si l'on pouvait choisir n'importe quelle couleur.
:::

## Récapitulatif {#S7}

:::resume
Dans des roches que rien n'a bousculées, le bas est le début. Mais des pages manquent, et le livre est parfois à l'envers. Rangée dans une année, l'histoire de la Terre nous place le 31 décembre, après 23 heures. L'ordre dit qui était là avant. L'âge se mesure, avec des atomes qui disparaissent par moitiés.
:::

:::references
- [stenon-couches] couvre : la règle des couches et les dents de requin.
- [siccar-point] couvre : la visite de 1788 et les deux paquets de roches.
- [usgs-age-terre] couvre : l'âge de la Terre.
- [ics-charte-2024] couvre : le début du Cambrien.
- [jebel-irhoud-2017] couvre : l'âge des plus anciens restes connus de notre espèce.
- [usgs-himalaya] couvre : une chaîne de montagnes qui grandit encore.
:::
