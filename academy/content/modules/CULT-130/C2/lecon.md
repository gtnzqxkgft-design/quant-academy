## Tu viens de le faire {#S1}

:::presentation
Ce chapitre suit un souffle. Il compte ce que l'air laisse dans le corps et ce qu'il emporte. Il mesure tout l'air d'une journée. Il cherche ce qui donne envie de respirer, et pourquoi cette alarme peut se taire. Il finit chez des plongeurs d'Indonésie, avec une question : naît-on ainsi, ou le devient-on ?
:::

:::objectifs
- Calculer l'oxygène gardé, à partir de l'air qui entre et de l'air qui sort.
- Estimer le volume d'air respiré en une journée.
- Expliquer d'où vient l'envie de respirer, au repos.
- Distinguer ce qui vient de la naissance et ce qui vient de l'habitude.
:::

## Ce que l'air laisse, ce qu'il emporte {#S2}

:::definition id=def-echange titre="Un échange"
Dans les poumons, l'air et le sang passent de chaque côté d'une paroi très mince. L'**oxygène** va vers le sang, le **dioxyde de carbone** va vers l'air. Chacun se déplace de là où il y en a beaucoup vers là où il y en a peu.
:::

:::exemple titre="Le même air, avant et après"
L'air qui entre contient 21 % d'oxygène et 0,04 % de dioxyde de carbone. L'air qui sort contient environ 16 % et 4 %. Que s'est-il passé ?

--- solution ---

Le corps a gardé environ 5 litres d'oxygène pour 100 litres d'air, et il a rendu près de 4 litres de gaz carbonique. L'azote, 78 % de l'air, n'a fait que passer. Ce qui sort n'est donc ni vide, ni pur. C'est presque le même air, avec une petite différence, et nous vivons de cette différence.
:::

:::attention
Ce cours explique un corps qui marche normalement. Aucun nombre de cette page ne sert à surveiller ta respiration. Une question sur ton souffle se pose à un médecin.
:::

:::point id=P1 type=nombre unite="litres" reponse="30"
600 litres d'air entrent avec 21 % d'oxygène et ressortent avec 16 %. Combien de litres d'oxygène le corps a-t-il gardés ?
:::

## Onze mille litres par jour {#S3}

:::definition id=def-ventilation titre="La ventilation"
Le **volume d'air** déplacé en une minute : la taille d'un souffle, multipliée par le nombre de souffles. Au repos, chez l'adulte, environ 400 à 500 millilitres par souffle, 12 à 20 fois par minute.
:::

:::methode titre="D'un souffle à une journée"
1. Prends la taille d'un souffle, en litres.
2. Multiplie par le nombre de souffles d'une minute.
3. Multiplie par 1 440 minutes.
4. Écris « environ », car tu n'as pas dormi debout devant la mesure.
:::

:::python
```python
souffle = 0.5
par_min = 15
jour = souffle * par_min * 1440
print(jour)
print(jour * 5 / 100)
print(par_min * 1440)
```
```sortie
10800.0
540.0
21600
```
:::

:::exemple titre="Lire la sortie"
Le programme affiche l'air d'un jour, l'oxygène gardé, et le nombre de souffles. Que retenir ?

--- solution ---

Environ 10 800 litres d'air, dont 540 litres d'oxygène gardés, en 21 600 souffles. Personne ne pourrait faire cela exprès. Vingt et un mille fois par jour, le corps pense à toi, et toi, tu penses à autre chose.
:::

:::attention
Compter ses propres souffles les change. Pour mesurer quelqu'un, on le regarde sans le lui dire, ou l'on utilise un appareil.
:::

:::point id=P2 type=nombre unite="litres" reponse="210"
Une personne fictive respire 500 ml par souffle, 14 fois par minute, pendant 30 minutes. Combien de litres d'air ?
:::

## D'où vient l'envie de respirer {#S4}

:::definition id=def-alarme titre="L'alarme du souffle"
Au repos, le corps règle la respiration surtout d'après le **dioxyde de carbone** du sang. Quand il monte, l'envie de respirer vient, **bien avant** que l'oxygène ne manque.
:::

:::propriete id=prop-vidage titre="Vider la poubelle retarde l'alarme"
Une alarme sonne quand une quantité atteint une limite. Si l'on part de plus bas, elle sonne plus tard, même si la réserve, elle, n'a pas changé.
:::

:::demonstration de=prop-vidage
Soit $s$ la limite, $a$ la quantité au départ, et $c$ ce qui s'ajoute chaque minute. L'alarme sonne après $(s - a) \div c$ minutes. Si $a$ diminue, $s - a$ grandit, donc ce temps s'allonge. La réserve d'oxygène n'apparaît nulle part dans ce calcul : l'alarme ne la regarde pas. Si la réserve se vide avant, rien ne prévient.
:::

:::exemple titre="Pourquoi on ne souffle pas avant de plonger"
Des nageurs respirent très fort, plusieurs fois, avant de plonger sans bouteille. Ils se sentent mieux, et ils tiennent plus longtemps. Où est le danger ?

--- solution ---

Ils ont surtout fait baisser le gaz carbonique. Leur réserve d'oxygène a très peu changé. L'envie de respirer arrive trop tard, et l'on peut perdre connaissance sous l'eau, sans signal. C'est pourquoi les règles de sécurité disent deux choses simples : on ne souffle pas ainsi avant de plonger, et l'on ne plonge jamais seul.
:::

:::attention
Ce modèle est simplifié. Des spécialistes discutent encore de ce qui fait céder quelqu'un qui retient son souffle : le gaz carbonique pèse lourd, mais d'autres signaux comptent. N'essaie pas de trouver ta limite, et surtout pas dans l'eau.
:::

:::point id=P3 type=nombre unite="jours" reponse="4.5"
Une alarme sonne à 30 sacs. Il y en a déjà 12. On en ajoute 4 par jour. Dans combien de jours sonne-t-elle ?
:::

## Né ainsi, ou devenu ainsi {#S5}

:::definition id=def-separer titre="Séparer la naissance de l'habitude"
Deux causes vont souvent **ensemble** : ce que l'on reçoit à la naissance, et ce que l'on fait chaque jour. Pour savoir laquelle agit, il faut trouver des gens qui ont **l'une sans l'autre**.
:::

:::exemple titre="Les plongeurs bajau"
En Indonésie, les Bajau plongent à plus de 70 mètres, et passent environ 60 % de leur temps de travail sous l'eau. Une étude de 2018 compare leur rate, une réserve de globules rouges, à celle de leurs voisins, les Saluan. Elle est environ 50 % plus grosse. Que fallait-il vérifier ensuite ?

--- solution ---

Si l'exercice suffisait à l'expliquer. Les chercheurs ont donc aussi mesuré des Bajau qui ne plongent pas. Leur rate était plus grosse, elle aussi. Cela fait penser à un trait transmis, et un gène a été trouvé associé à cette taille. Associé : le mot est prudent, et il faut le garder. Personne n'en conclut que l'on naît plongeur. Il faut encore apprendre, et avoir quelqu'un qui montre.
:::

:::attention
Une différence moyenne entre deux groupes ne dit rien d'une personne. Et une différence du corps n'explique pas à elle seule une façon de vivre.
:::

:::point id=P4 type=nombre unite="%" reponse="35"
Un organe mesure 297 unités dans un groupe fictif, et 220 chez ses voisins. De combien de pour cent est-il plus gros ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le ballon jaune"
Il avait gonflé onze ballons pour mes six ans. Le jaune ne voulait pas mourir. Les autres ont fait ce que font les ballons, et lui, il s'est traîné derrière le buffet, de plus en plus petit. Mon père est mort en novembre, sans prévenir. Un jour, ma mère a déplacé le buffet. Que fait-on, d'un vieux ballon ?

--- solution ---

Elle est restée à genoux. Il était mou, pas plus gros qu'une poire. Elle a mis longtemps à parler. « C'est lui qui l'a gonflé. » J'ai compris avant qu'elle ne le dise. Nous l'avons rangé dans une boîte à chaussures, avec du coton. J'ai trente-quatre ans. La boîte est chez moi. Il ne reste presque rien, une petite peau jaune avec un nœud très serré. Je ne l'ai jamais défait. Samedi, ma fille a eu six ans. J'ai gonflé les ballons un par un, à la bouche. Cela m'a fait tourner la tête. Mon mari m'a montré la pompe. J'ai dit non merci.
:::

## Récapitulatif {#S7}

:::resume
Le corps garde environ un quart de l'oxygène inspiré et rend du gaz carbonique. Au repos, onze mille litres d'air par jour. L'envie de respirer vient surtout du gaz carbonique : souffler fort avant de plonger fait taire l'alarme. Pour séparer naissance et habitude, on cherche ceux qui ont l'une sans l'autre.
:::

:::references
- [air-expire-libretexts] couvre : la composition de l'air inspiré et expiré.
- [ventilation-wtcs] couvre : le volume et le rythme d'un souffle au repos.
- [controle-respiration] couvre : le rôle du dioxyde de carbone.
- [splf-apnee-2016] couvre : le danger de respirer très fort avant une apnée.
- [apnee-chemorecepteurs] couvre : la discussion sur ce qui fait reprendre son souffle.
- [bajau-rate-2018] couvre : les plongeurs bajau et la taille de leur rate.
- [bajau-non-plongeurs] couvre : les Bajau qui ne plongent pas, et le gène associé.
:::
