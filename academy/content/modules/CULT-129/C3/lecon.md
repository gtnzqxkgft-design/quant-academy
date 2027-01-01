## Huit, ce n'est pas deux fois quatre {#S1}

:::presentation
Ce chapitre apprend à lire un séisme. Il montre ce que cache un point de magnitude. Il trouve une distance avec deux secousses, puis un endroit avec trois stations. Il compte les secondes qu'une alerte peut offrir. Enfin, il sépare la magnitude, unique, et l'intensité, qui change d'une rue à l'autre.
:::

:::objectifs
- Comparer deux magnitudes sans se tromper d'échelle.
- Trouver la distance d'un séisme avec l'écart entre deux ondes.
- Dire pourquoi il faut trois stations, et ce qu'est une alerte.
- Distinguer magnitude et intensité.
:::

## Un point de plus {#S2}

:::definition id=def-magnitude titre="La magnitude"
**Un seul nombre pour tout le séisme.** Un point de plus multiplie l'amplitude des ondes par **10**, et l'énergie libérée par environ **32**.
:::

:::exemple titre="Haïti et Le Teil"
En 2010, Haïti est frappée par un séisme de magnitude 7,0. En 2019, Le Teil, en Ardèche, par un séisme de 4,9. Combien de fois plus d'énergie pour le premier ?

--- solution ---

L'écart est de 2,1 points. Deux points font déjà $32 \times 32$, environ 1 000 fois. Avec le dixième de point en plus, un calcul plus fin donne environ 1 400 fois. Dire « une fois et demie », parce que $7{,}0 \div 4{,}9$ vaut à peu près $1{,}4$, c'est diviser deux étiquettes. On compare des magnitudes en les soustrayant.
:::

:::attention
Dix pour l'amplitude, trente-deux pour l'énergie. Quand tu lis « dix fois plus fort », demande : plus haut, ou plus d'énergie ?
:::

:::point id=P1 type=nombre unite="fois" reponse="1000"
Deux séismes ont pour magnitude 4,6 et 7,6. Combien de fois l'amplitude du second est-elle plus grande ?
:::

## Deux ondes, une distance {#S3}

:::definition id=def-ondes titre="Les ondes P et S"
Elles **partent ensemble**. **P** pousse et tire la roche, et va à environ 6 km par seconde. **S** la secoue de côté, et va à environ 4 km par seconde. P arrive donc la première.
:::

:::propriete id=prop-ecart titre="L'écart donne la distance"
Avec ces deux vitesses, si S arrive $t$ secondes après P, alors le séisme a eu lieu à $12 \times t$ kilomètres.
:::

:::demonstration de=prop-ecart
Soit $d$ la distance, en kilomètres. P met $\dfrac{d}{6}$ secondes, et S met $\dfrac{d}{4}$ secondes. L'écart vaut $t = \dfrac{d}{4} - \dfrac{d}{6} = \dfrac{3d}{12} - \dfrac{2d}{12} = \dfrac{d}{12}$. Donc $d = 12 \times t$. Avec une onde S à 3,5 km par seconde, le même calcul donnerait environ 8 au lieu de 12 : la règle dépend de la roche traversée.
:::

:::python
```python
for t in [5, 10, 25]:
    km = 12 * t
    p = km / 6
    print(t, km, p)
```
```sortie
5 60 10.0
10 120 20.0
25 300 50.0
```
:::

:::exemple titre="Lire la sortie"
Le programme donne l'écart, la distance, et le temps mis par P. Que dit la dernière ligne, pour quelqu'un qui vient de sentir les deux secousses ?

--- solution ---

Un écart de 25 secondes place le séisme à 300 km. L'onde P a mis 50 secondes pour arriver. Au moment où les verres ont tinté, la roche avait donc lâché depuis presque une minute. Ce que l'on sent est toujours déjà passé.
:::

:::attention
L'écart dépend de la distance, et pas de la taille. Un petit séisme lointain a un grand écart.
:::

:::point id=P2 type=nombre unite="km" reponse="216"
L'onde S arrive 18 secondes après l'onde P. Chaque seconde d'écart vaut 12 km. À quelle distance est le séisme ?
:::

## Trois cercles, et quelques secondes {#S4}

:::definition id=def-alerte titre="Une alerte sismique"
Un signal envoyé **quand le séisme a déjà commencé**, par une station proche de lui. Le signal va plus vite que les ondes, et il offre quelques secondes à ceux qui sont plus loin.
:::

:::methode titre="Trouver l'endroit"
1. À chaque station, mesure l'écart entre P et S.
2. Multiplie-le par 12 : c'est une distance.
3. Trace un cercle de ce rayon autour de la station.
4. Deux cercles se coupent en général en deux points.
5. Le troisième cercle passe près d'un seul des deux.
:::

:::exemple titre="Pourquoi pas une seule station ?"
Une station très moderne mesure un écart de 25 secondes, au millième près. Peut-elle placer le séisme sur une carte, avec cette seule mesure ?

--- solution ---

Non. Elle connaît la distance, 300 km, avec une belle précision. Mais tous les points d'un cercle sont à 300 km. Mesurer mieux ne donne pas une direction. Il faut mesurer d'ailleurs. C'est une différence utile dans beaucoup de situations : plus de précision, ou un autre point de vue.
:::

:::attention
L'alerte aide surtout ceux qui sont loin. Juste au-dessus du séisme, elle arrive en même temps que la secousse.
:::

:::point id=P3 type=nombre unite="s" reponse="38"
Une ville est à 200 km d'un séisme. L'onde S va à 4 km par seconde. L'alerte part après 12 secondes. Combien de secondes reste-t-il à la ville ?
:::

## Un nombre pour la Terre, un pour la rue {#S5}

:::definition id=def-intensite titre="L'intensité"
Ce qui a été **ressenti et abîmé à un endroit donné**. On la note de **I à XII**. Elle dépend de la distance, du sol et des constructions.
:::

:::exemple titre="Le Teil, 11 novembre 2019"
La magnitude n'était que de 4,9. Pourtant, le sol s'est déchiré sur 4 à 5 km. On ne voit cela, d'habitude, qu'au-dessus de 6. Que s'est-il passé ?

--- solution ---

Le séisme est parti d'environ un kilomètre de profondeur seulement. Les ondes n'ont presque pas eu de chemin pour s'affaiblir. La même énergie, plus bas, aurait fait bien moins de dégâts. Une carrière se trouve près de là, et son rôle possible est discuté entre spécialistes. On peut le dire sans trancher.
:::

:::attention
Quand quelqu'un dit « ce n'était que 4,9 », il parle de toute la Terre. Celui qui répond parle de sa cuisine. Ils peuvent avoir raison tous les deux.
:::

:::point id=P4 type=nombre unite="%" reponse="45"
Dans un village fictif de 120 maisons, 54 sont fissurées. Quelle part, en pour cent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Entre l'éclair et le tonnerre"
Les nuits d'orage, nous allions tous dans le lit de ma grand-mère. Un éclair passait derrière le volet, et elle comptait avec nous. « Un. Deux. Trois. Quatre. » Boum. « Il était à quatre. » À l'éclair suivant, nous arrivions à six, et elle disait : « Il s'en va. » Nous dormions avant dix. À quoi cela nous a-t-il servi, plus tard ?

--- solution ---

À connaître une distance, d'abord. Et puis ma sœur a eu un bébé. C'était long, et il faisait nuit. Ma grand-mère était chez elle, à deux cents kilomètres, au téléphone. Entre deux douleurs, ma sœur a commencé à compter tout haut, sans y penser. « Cent douze. Cent treize. » « Il est encore loin », a dit ma grand-mère. Elles ont compté ensemble jusqu'au matin. Quatre-vingts. Cinquante. « Il s'approche. » Trente. Et puis plus de nombres du tout, et un cri si fort que toute la chambre l'a entendu, et le téléphone aussi. Il y a eu un silence sur la ligne. « Zéro », a dit ma grand-mère.
:::

## Récapitulatif {#S7}

:::resume
Un point de magnitude multiplie l'amplitude par dix et l'énergie par environ trente-deux. Deux ondes partent ensemble ; leur écart donne la distance, et trois distances donnent un endroit. L'alerte part quand le séisme a commencé. Il y a une magnitude par séisme, et une intensité par lieu. La profondeur et le sol comptent beaucoup.
:::

:::references
- [usgs-magnitude-energie] couvre : ce que vaut un point de magnitude.
- [iris-ondes-p-s] couvre : les deux ondes et leurs vitesses.
- [teil-cnrs-2020] couvre : le séisme du Teil.
- [haiti-canterbury-2010] couvre : la magnitude du séisme d'Haïti.
- [ems-98-court] couvre : l'échelle d'intensité, de I à XII.
:::
