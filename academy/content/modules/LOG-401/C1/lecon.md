## La douche trop chaude {#S1}

:::presentation
On tourne le robinet, et rien ne vient. On tourne encore. Puis tout arrive d'un coup. Une chaîne logistique fait la même chose, avec des semaines à la place des secondes. Ce chapitre apprend à lire un stock comme une baignoire, à reconnaître les boucles, à compter ce qui est en route, et à essayer une décision sur le papier avant de l'essayer sur un entrepôt. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Calculer un stock à partir de ce qui entre et de ce qui sort.
- Reconnaître une boucle qui amplifie et une boucle qui stabilise.
- Compter ce qui est déjà en route avant de commander.
- Programmer une boucle avec un délai.
:::

## Une baignoire et deux tuyaux {#S2}

:::definition id=def-boucle titre="Stock, flux, boucle"
Un **stock** est ce qui s'accumule. Un **flux** est ce qui entre ou sort, par jour ou par semaine. Il y a une **boucle** quand le stock change la décision, et que la décision change le stock. Elle **stabilise** si elle ramène vers un niveau. Elle **amplifie** si elle pousse toujours plus loin.
:::

:::exemple titre="Plus d'entrées, moins de stock"
Un entrepôt recevait 80 palettes par jour. Il en reçoit maintenant 95. Il en sort 110. Le stock remonte-t-il ?

--- solution ---

Non. Avant, il perdait $110 - 80 = 30$ palettes par jour. Maintenant, il en perd $110 - 95 = 15$. Il baisse deux fois moins vite, et il baisse quand même.
:::

:::attention
Un niveau rassurant peut cacher un flux dangereux. Demande toujours : « Dans quel sens va-t-il, et à quelle vitesse ? »
:::

:::point id=P1 type=nombre unite="pièces" reponse="120"
Un stock contient 300 pièces. Chaque jour, 40 entrent et 55 sortent. Combien en reste-t-il dans 12 jours ?
:::

## Ce qui roule déjà {#S3}

:::definition id=def-delai titre="Le délai"
Le temps qui sépare une décision de son effet. Pendant ce temps, les pièces commandées sont **en route** : elles ne sont pas dans le stock, et elles vont arriver.
:::

:::propriete id=prop-route titre="Combien de pièces en route"
Si l'on commande $q$ pièces par semaine, chaque semaine, et que la livraison prend $L$ semaines, alors $q \times L$ pièces sont en route.
:::

:::demonstration de=prop-route
Regarde la route juste après une commande. Celle d'aujourd'hui y est. Celle d'il y a une semaine aussi, et ainsi de suite jusqu'à celle d'il y a $L - 1$ semaines. Celle d'il y a $L$ semaines vient d'arriver. Cela fait $L$ commandes de $q$ pièces, donc $q \times L$.
:::

:::exemple titre="Ralentir trop tard"
On commande 300 pièces par semaine, avec six semaines de délai. Les ventes tombent à 225. On réagit le jour même. Combien de pièces de trop arriveront-elles ?

--- solution ---

Il y a $300 \times 6 = 1\,800$ pièces en route. Pendant six semaines, il en arrive 75 de plus qu'il ne s'en vend : $6 \times 75 = 450$. On a pourtant réagi tout de suite. C'est le délai qui coûte, et non la lenteur de la personne.
:::

:::attention
Tant que le délai n'est pas écoulé, l'absence d'effet ne veut rien dire. Ce n'est ni un échec, ni une raison de recommencer.
:::

:::point id=P2 type=nombre unite="pièces" reponse="600"
On commande 200 pièces chaque semaine. La livraison prend 3 semaines. Combien de pièces sont en route ?
:::

## Corriger juste ce qu'il faut {#S4}

:::definition id=def-vrai-manque titre="Le vrai manque"
Le stock visé, moins le stock présent, **moins le rattrapage déjà en route**. C'est lui qu'il faut commander, en plus de ce qui se vend.
:::

:::propriete id=prop-trop titre="Le prix de l'oubli"
Il manque $e$ pièces, et la livraison prend $L$ semaines. Si l'on recommande tout le manque chaque semaine sans compter la route, on commande $(L - 1) \times e$ pièces de trop avant la première arrivée.
:::

:::demonstration de=prop-trop
Rien n'arrive pendant $L$ semaines. Le manque visible reste donc $e$, et l'on commande $e$ à chacune de ces $L$ semaines : $L \times e$ en tout. Une seule commande suffisait. L'excès vaut $L \times e - e = (L - 1) \times e$.
:::

:::exemple titre="Le jeu de la bière"
Dans ce jeu du MIT, quatre joueurs tiennent quatre étages d'une chaîne : du magasin à l'usine. La vente au client ne change presque pas. Une équipe dépense pourtant en moyenne environ 2 000 dollars, alors qu'environ 200 suffiraient. Pourquoi ?

--- solution ---

John Sterman a étudié les décisions des joueurs. Ils tiennent mal compte des commandes déjà passées et pas encore reçues. Ils commandent donc plusieurs fois la même chose. Puis tout arrive, et ils ne commandent plus rien. L'étage du dessus voit alors des vagues, et il en fait de plus grandes.
:::

:::attention
Un écran plus rapide ne répare pas cet oubli. Ce qu'il faut ajouter au tableau, c'est une ligne : « commandé, pas encore reçu ».
:::

:::point id=P3 type=nombre unite="pièces" reponse="90"
Stock visé : 500. Stock présent : 350. Rattrapage déjà en route : 60. Combien de pièces manque-t-il vraiment ?
:::

## Essayer sur le papier {#S5}

:::definition id=def-simulation titre="Une simulation"
Des règles écrites, que l'on applique semaine après semaine pour voir ce qu'elles donnent. Elle ne prédit pas l'avenir. Elle montre où mènent les règles.
:::

:::methode titre="Construire une simulation de stock"
1. Nommer ce qui s'accumule : l'étagère, et la route.
2. Écrire ce qui entre et ce qui sort.
3. Écrire la règle de commande, et son délai.
4. Vérifier que rien ne bouge quand les ventes sont stables.
5. Donner un coup, puis changer une seule règle à la fois.
:::

:::python
```python
def essai(part, route):
    s, vus = 200, []
    file = [40] * 3
    for t in range(30):
        s += file.pop(0) - 60
        e = 200 - s
        if route:
            e -= sum(file)-120
        c = max(0, 60+part*e)
        file.append(c)
        vus.append(round(s))
    return min(vus), max(vus)

print(essai(1, False))
print(essai(0.25, False))
print(essai(0.25, True))
```
```sortie
(80, 420)
(140, 208)
(140, 200)
```
:::

:::exemple titre="Lire les trois lignes"
Les ventes passent de 40 à 60, et le délai dure trois semaines. Le stock visé est de 200. Chaque ligne donne le stock le plus bas, puis le plus haut, sur trente semaines. Que voit-on ?

--- solution ---

En corrigeant tout l'écart sans regarder la route, le stock tombe à 80, puis monte à 420 : c'est la douche. En corrigeant un quart, il descend à 140 et ne dépasse presque plus : 208. En comptant aussi ce qui est en route au-delà du courant normal, il revient à 200 sans dépasser. Le creux de 140 est le même dans les deux derniers cas : $200 - 3 \times 20$. Les trois premières commandes étaient déjà parties, et aucune règle ne peut les rappeler.
:::

:::point id=P4 type=nombre unite="pièces" reponse="140"
Les ventes sont de 100 par semaine. Le stock visé est de 400, le stock présent de 240, et rien d'autre n'est en route. On corrige un quart de l'écart. Combien commander ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le thermostat de mes parents"
Mon père a froid. Il monte le chauffage. Ma mère a chaud. Elle le baisse. Aucun des deux ne le dit à l'autre. Cela dure depuis 1994. Un hiver, un technicien est venu, et il a ouvert le boîtier. Qu'a-t-il trouvé ?

--- solution ---

Rien. Le fil était débranché. Sans doute depuis les travaux, en 1999. La chaudière chauffait à 20 degrés, toute seule, et personne n'avait jamais rien réglé. Le technicien a proposé de le réparer. Mes parents se sont regardés. Ils ont dit non, presque ensemble. Mon père monte toujours le chauffage. Ma mère passe derrière. En se croisant dans le couloir, maintenant, ils se touchent la main.
:::

## Récapitulatif {#S7}

:::resume
Un stock change de ce qui entre moins ce qui sort. Une boucle stabilise, ou elle amplifie. Un délai cache l'effet d'une décision, et l'on corrige alors plusieurs fois la même chose. Compte ce qui est en route, corrige petit à petit, et essaie tes règles dans une simulation avant de les appliquer.
:::

:::references
- [sterman-1989] couvre : l'oubli des commandes déjà passées, mesuré chez des joueurs.
- [sterman-simulateurs] couvre : les coûts moyens au jeu de la bière, et l'optimum.
- [mit-beer-game] couvre : le jeu lui-même, pour y jouer à plusieurs. En anglais.
- [mit-15-762j] couvre : la planification d'une chaîne, niveau master. En anglais.
:::
