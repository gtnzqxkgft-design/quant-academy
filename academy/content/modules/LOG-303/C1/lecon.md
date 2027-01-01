## Depuis la fenêtre de l'entrepôt {#S1}

:::presentation
Un entrepôt vide fait peur, et pourtant il a peut-être tout livré hier. Ce chapitre apprend à compter le stock de toute la chaîne, à tenir compte de ce qui arrive et de ce qui est promis, et à commander avec une seule règle. Les entreprises et les chiffres sont fictifs, sauf quand une source est citée.
:::

:::objectifs
- Compter un stock échelon.
- Calculer une position échelon.
- Éviter une double commande.
- Fixer un niveau à atteindre, et en déduire la commande du jour.
:::

## Compter tout ce qui est en aval {#S2}

:::definition id=def-echelon titre="Stock échelon"
Le **stock échelon** d'un étage est son propre stock, plus tout ce qui est **en aval** : ce qui est sur la route vers les étages suivants, et ce que ces étages possèdent. Il baisse lorsqu'un client achète, pas lorsqu'un camion part.
:::

:::propriete id=prop-emboite titre="Les stocks échelon s'emboîtent"
Dans une chaîne en ligne, le stock échelon d'un étage est égal à son stock local, plus le stock en route vers l'étage suivant, plus le stock échelon de l'étage suivant.
:::

:::demonstration de=prop-emboite
Ce qui est en aval d'un étage se partage en deux : ce qui roule vers l'étage suivant, et ce qui est chez cet étage ou après lui. La seconde partie est, par définition, le stock échelon de l'étage suivant. On peut donc calculer en remontant, du client vers l'usine.
:::

:::exemple titre="Une usine, un entrepôt, deux magasins"
À l'usine 500, vers l'entrepôt 100, à l'entrepôt 150, vers les magasins 50, dans les magasins 120 et 80. Calculer les stocks échelon.

--- solution ---

Magasins : 120 et 80. Entrepôt : $150 + 50 + 200 = 400$. Usine : $500 + 100 + 400 = 1\,000$. Il y a 1 000 produits en tout, et non $1\,000 + 400 + 200$.
:::

:::attention
Une rupture, c'est un client qui repart sans son produit. Un étage vide n'en est pas une si les étages suivants ont de quoi servir.
:::

:::point id=P1 type=nombre reponse="200"
Un entrepôt a 120 gourdes. Il y en a 30 sur la route et 50 dans les magasins. Quel est son stock échelon ?
:::

## Ce qui arrive, ce qui est promis {#S3}

:::definition id=def-position titre="Position échelon"
La **position échelon** est le stock échelon, plus les commandes en cours chez le fournisseur, moins ce qui est dû à des clients. C'est elle que l'on compare à un objectif pour décider de commander.
:::

:::exemple titre="Trois nombres, trois signes"
Stock échelon 320, commande en cours 100, 20 clients en attente. Quelle est la position, et que se passe-t-il si l'on oublie la commande ?

--- solution ---

$320 + 100 - 20 = 400$. Sans la commande, on croit être à 300. On commande alors 100 de trop. Le lendemain, si l'on oublie encore, on recommence.
:::

:::python
```python
def pos(ici, aval, cde, att):
    total = ici + sum(aval)
    return total + cde - att

print(pos(80, [40, 200], 100, 20))
print(pos(0, [60, 50, 70], 0, 0))
```
```sortie
400
180
```
:::

:::attention
La position change au moment où une information change : une vente, une commande passée, une annulation. Elle n'attend pas que les étagères bougent.
:::

:::point id=P2 type=nombre reponse="270"
Stock échelon 200, commande en cours 80, 10 produits dus à des clients. Quelle est la position échelon ?
:::

## La commande de trop {#S4}

:::definition id=def-double titre="Double commande"
Une **double commande** remplace des produits qui ne sont pas encore vendus : ils ont seulement changé d'étage. Elle arrive quand un étage décide en regardant son seul stock, ou en prenant les commandes de ses clients pour des ventes.
:::

:::exemple titre="La vague"
Quatre magasins vendent chacun 10 gourdes par semaine et commandent par cartons de 60. Que voit l'entrepôt, s'ils commandent tous la même semaine ?

--- solution ---

Il voit partir 240 gourdes, puis plus rien pendant cinq semaines. La demande des clients est restée à 40 par semaine. Un cours du MIT sur les stocks à plusieurs étages décrit ce mécanisme : chaque étage transforme une demande régulière en demande par paquets, et l'on finit par garder de grands stocks de sécurité.
:::

:::attention
Si chacun de trois étages ajoute 10 % « pour être tranquille », la commande finale est gonflée de 33 %, et non de 10 %.
:::

:::point id=P3 type=nombre reponse="40"
Quatre magasins vendent chacun 10 gourdes par semaine. Cette semaine, l'entrepôt a reçu pour 120 gourdes de commandes. Quelle est la demande réelle des clients, par semaine ?
:::

## Un seul niveau pour toute la chaîne {#S5}

:::definition id=def-niveau titre="Niveau échelon"
Le **niveau échelon** est l'objectif que doit atteindre la position. Il couvre les ventes pendant le délai total, du fournisseur jusqu'au dernier étage, plus une marge de sécurité. On commande ce qui manque pour l'atteindre, et rien s'il est dépassé.
:::

:::methode titre="Le calcul du matin"
1. Compter l'entrepôt, la route et les magasins.
2. Ajouter les commandes en cours, retirer ce qui est dû.
3. Comparer au niveau visé.
4. Commander la différence, si elle est positive.
:::

:::exemple titre="Trois semaines, puis une"
Le fournisseur livre en 3 semaines, l'entrepôt livre les magasins en 1 semaine. Les ventes sont de 40 par semaine, la marge de 60, la position de 180. Que commander ?

--- solution ---

Le niveau vaut $(3 + 1) \times 40 + 60 = 220$. On commande $220 - 180 = 40$. En oubliant la dernière semaine, on aurait visé 180, et l'on n'aurait rien commandé.
:::

:::attention
En 1960, Clark et Scarf ont démontré que, pour une chaîne en ligne et sous leurs hypothèses, suivre un niveau échelon à chaque étage est la meilleure règle. Dans un réseau où un entrepôt sert plusieurs magasins, la règle reste utile, mais ce n'est plus exactement leur théorème.
:::

:::point id=P4 type=nombre reponse="30"
Le niveau visé est 300, la position est 270. Combien faut-il commander ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les parapluies de Monsieur Arnaud"
Mon voisin du dessous achète un parapluie chaque fois qu'il pleut. Il sort, il est mouillé, il entre dans la première boutique. Il dit qu'il n'a pas de parapluie. Un soir, je l'aide à porter un meuble. Que trouve-t-on ?

--- solution ---

Quatre derrière la porte. Deux dans la voiture. Un au bureau, « celui des réunions ». Trois chez sa fille. Nous les avons comptés à voix haute, assis sur le meuble. Il répétait : « Mais quand il pleut, je n'en ai pas. » C'était vrai aussi. Le problème n'était pas le nombre, c'était l'endroit. Il en a mis un dans chaque manteau. Il en restait cinq. Depuis, quand il pleut, il attend en bas, et il en tend un à ceux qui sortent. Il y en a qui reviennent. Les parapluies, parfois. Les gens, souvent.
:::

## Récapitulatif {#S7}

:::resume
Le stock échelon compte un étage et tout ce qui est en aval. La position ajoute ce qui arrive et retire ce qui est dû. Une commande de magasin n'est pas une vente. Vise un niveau qui couvre tout le délai, et commande seulement ce qui manque.
:::

:::references
- [clark-scarf-1960] couvre : la règle du niveau échelon pour une chaîne en ligne.
- [mit-esd-260j] couvre : les stocks à plusieurs étages et la demande par paquets.
- [mit-15-762j] couvre : la planification de chaînes à plusieurs étages.
:::
