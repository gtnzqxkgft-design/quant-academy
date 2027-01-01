## Une barrière sur la route {#S1}

:::presentation
Pourquoi garder ce que l'on ne comprend pas ? Ce chapitre expose la famille conservatrice à partir d'une barrière, et de cent crapauds envoyés en Australie. Il lui donne son meilleur argument : on casse plus vite que l'on ne refait. Puis deux critiques solides, et une fois où la prudence a fait du tort. Il ne parle d'aucun parti d'aujourd'hui, et il ne conclut pas à ta place.
:::

:::objectifs
- Expliquer la prudence devant le changement.
- Comparer un coût visible et un dégât rare.
- Donner deux critiques solides.
- Montrer une fois où la tradition a fait du tort.
:::

## Comprendre avant d'ôter {#S2}

:::definition id=def-conservatisme titre="Le conservatisme"
Une famille d'idées qui part de cette remarque : ce qui **marche** peut être **cassé plus vite que refait**, et l'on ne sait pas toujours **pourquoi** cela marche. Elle demande de **comprendre avant de changer**.
:::

:::exemple titre="La barrière de Chesterton"
En 1929, G. K. Chesterton imagine une barrière en travers d'une route. Un homme dit : « Je n'en vois pas l'usage, ôtons-la. » Que répond le plus sage des deux ?

--- solution ---

Si tu n'en vois pas l'usage, je ne te laisserai pas l'ôter. Va réfléchir. Quand tu sauras me dire à quoi elle sert, je te laisserai peut-être la détruire. Ce « peut-être » compte : Chesterton ne défend pas la barrière. Il refuse que l'on décide sans savoir.
:::

:::attention
« Un conservateur refuse tout changement » : c'est faux pour cet argument. Une fois la raison connue, et disparue, on peut scier.
:::

:::point id=P1 type=nombre unite="euros" reponse="25"
Une règle fictive coûte 35 euros par an. Sans elle, une fois tous les 20 ans, on perd 1 200 euros. Combien d'euros gagne-t-on par an, en moyenne, à la garder ?
:::

## Ce que l'on n'avait pas prévu {#S3}

:::definition id=def-imprevu titre="L'effet imprévu"
Une **suite** que personne n'avait vue venir. Plus une décision est **difficile à défaire**, plus il vaut mieux **l'essayer en petit** d'abord.
:::

:::exemple titre="Les crapauds du Queensland"
En juin 1935, une centaine de crapauds arrivent d'Hawaï en Australie, pour manger un insecte de la canne à sucre. En août, environ 2 400 sont relâchés. Que se passe-t-il ?

--- solution ---

Ils ne règlent pas le problème de l'insecte. Ils se répandent : en 1959, ils occupent presque toute la côte est du Queensland. Le lien avec le conservatisme est fait ici, par ce cours. La prudence aurait demandé un essai dans un lieu fermé, et un moyen de revenir en arrière.
:::

:::attention
Ne rien faire a aussi des suites. La canne était mangée, et des gens perdaient leur travail. Compare deux risques, pas un risque et rien.
:::

:::point id=P2 type=nombre unite="bêtes" reponse="1280"
On relâche 40 bêtes fictives. Leur nombre double chaque année. Combien y en a-t-il après 5 ans ?
:::

## La part des vivants {#S4}

:::definition id=def-vivants titre="Première critique : les vivants"
Pour **Thomas Paine**, en 1791, chaque génération a **les mêmes droits** que les précédentes. Ce sont **les vivants** qu'il faut servir, et gouverner depuis la tombe est une tyrannie.
:::

:::exemple titre="Paine contre Burke"
Edmund Burke vient de défendre les institutions anciennes. Paine lui répond. Peut-on donner raison aux deux ?

--- solution ---

En partie. Burke rappelle que nous recevons plus que nous ne fabriquons, et qu'une institution contient de l'expérience. Paine rappelle que l'expérience des morts ne leur donne pas le droit de commander. On peut garder une vieille règle parce qu'on l'a examinée et choisie. C'est différent de la garder parce qu'elle est vieille.
:::

:::attention
L'âge d'une règle ne prouve rien tout seul : ni qu'elle est bonne, ni qu'elle est mauvaise.
:::

:::point id=P3 type=nombre unite="%" reponse="85"
Un village fictif compte 200 adultes. 30 seulement avaient pu voter une vieille règle. Quelle part n'a pas pu la voter, en pour cent ?
:::

## Garder quoi, au juste ? {#S5}

:::definition id=def-critere titre="Seconde critique : la règle pour trier"
En 1960, **Friedrich Hayek** reproche au conservateur de **manquer de principes** : il sait dire « attention », et il ne dit pas **en général** quoi garder et quoi changer. Hayek ne dit pas qu'il manque de morale.
:::

:::exemple titre="Quand la tradition fait du tort"
En Suisse, les femmes votent pour le pays depuis 1971. Dans le demi-canton d'Appenzell Rhodes-Intérieures, les hommes leur refusent le vote cantonal en 1973, en 1982 et en 1990. Que se passe-t-il ensuite ?

--- solution ---

Le Tribunal fédéral l'impose, en novembre 1990. La première assemblée avec elles a lieu en 1991. La tradition était ancienne et sincèrement aimée, et elle privait la moitié du canton d'un droit. « Nous avons toujours fait ainsi » n'y répond pas. Un conservateur peut répondre qu'il faut garder ce qui ne fait de tort à personne. Il vient alors de donner une règle pour trier, et Hayek a gagné un point.
:::

:::propriete id=prop-intervalles titre="Votes et intervalles"
Entre le premier et le dernier de $n$ votes séparés de $k$ années, il y a $(n - 1) \times k$ années.
:::

:::demonstration de=prop-intervalles
Entre le premier vote et le deuxième, il y a une attente. Entre le deuxième et le troisième, une autre. Chaque vote, sauf le premier, est précédé d'une attente. Il y a donc $n - 1$ attentes. Chacune dure $k$ années. Le total est $(n - 1) \times k$.
:::

:::python
```python
votes = [1973, 1982, 1990]
for i in range(1, len(votes)):
    print(votes[i] - votes[i - 1])
print(votes[-1] - votes[0])
```
```sortie
9
8
17
```
:::

:::methode titre="Une vieille règle te gêne"
1. Cherche qui l'a faite, et contre quel danger.
2. Regarde si ce danger existe encore.
3. Demande à qui elle fait du tort aujourd'hui.
4. Essaie sans elle, dans un petit endroit.
5. Garde, répare ou enlève, et écris pourquoi.
:::

:::attention
La prudence est une façon de changer. Elle devient une excuse quand elle ne dit jamais « maintenant ».
:::

:::point id=P4 type=nombre unite="ans" reponse="28"
Dans un pays fictif, on vote 5 fois sur la même question, avec 7 ans entre deux votes. Combien d'années entre le premier et le dernier ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La quatrième marche"
Dans la maison de mes parents, la quatrième marche grinçait. Un cri, comme un canard. Quand j'avais seize ans, je rentrais tard, et je passais par-dessus en me tenant à la rampe. Mon père n'a jamais voulu la réparer. « Cela ne sert à rien », disait-il. J'ai hérité de la maison, et le menuisier est venu pour l'escalier. « Celle-là, a-t-il dit, c'est cinq minutes. » Maman a posé sa tasse. Qu'a-t-elle dit ?

--- solution ---

« Nous comptions », a-t-elle dit. « Ton père et moi, dans le lit. Un canard, c'était ta sœur. Deux canards, c'était ton frère, il est lourd. Et toi, c'était le silence, avec la rampe qui craque. Après, on dormait. » Le menuisier a refermé sa boîte. Il a réparé les autres marches. Ma fille a seize ans, maintenant. Hier, il était une heure du matin. J'avais les yeux ouverts dans le noir. J'ai entendu la porte, puis la rampe, tout doucement, et puis plus rien. Je me suis tourné de l'autre côté.
:::

## Récapitulatif {#S7}

:::resume
Le conservateur demande de comprendre avant d'ôter : on casse plus vite que l'on ne refait, et les dégâts évités ne se voient pas. Essaie en petit ce qui ne se défait pas. Paine : les vivants décident. Hayek : il manque une règle pour trier. À Appenzell, une tradition aimée privait les femmes du vote.
:::

:::references
- [barriere-chesterton] couvre : la barrière de Chesterton.
- [crapauds-1935] couvre : les crapauds du Queensland.
- [paine-1791] couvre : la réponse de Paine à Burke.
- [hayek-conservateur] couvre : le texte de Hayek, en 1960.
- [suisse-femmes-1991] couvre : le vote des femmes en Suisse et à Appenzell.
:::
