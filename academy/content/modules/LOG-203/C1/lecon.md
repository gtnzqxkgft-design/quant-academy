## « B, évidemment » {#S1}

:::presentation
Une pièce à dix euros à côté, une pièce à sept euros au bout du monde. Laquelle coûte le moins ? Ce chapitre t'apprend à répondre avec un seul nombre, le coût total : prix, transport, droits, pièces ratées, argent bloqué en mer, mise en route. Puis il te montre quand ne pas croire ce nombre. Les offres et les taux sont des exemples fictifs. Les vrais droits de douane se cherchent au chapitre 5.
:::

:::objectifs
- Calculer le prix d'une pièce rendue à ta porte.
- Ajouter ce que coûtent les pièces ratées.
- Chiffrer l'argent bloqué pendant un voyage.
- Dire en combien de temps un changement se rembourse.
:::

## Le prix rendu à ta porte {#S2}

:::definition id=def-rendu titre="Prix rendu"
Ce que coûte une pièce **quand elle entre chez toi** : prix, transport, assurance, droit de douane, dernier camion. Le droit se calcule sur la valeur à la frontière, transport compris : c'est la règle à l'entrée de l'Union européenne.
:::

:::methode titre="Pas à pas"
- Prix plus transport et assurance jusqu'à la frontière.
- Plus le droit : un pourcentage de cette somme.
- Plus les frais après la frontière.
- Divise les frais fixes par le nombre de pièces du chargement.
:::

:::exemple titre="Le conteneur à moitié vide"
Un conteneur coûte 4 000 euros. Combien par pièce, avec 4 000 pièces ? Avec 1 000 ?

--- solution ---

Un euro, puis quatre euros. Le prix du voyage est fixe : il se partage. Une petite commande fait payer cher la place vide.
:::

:::point id=P1 type=nombre reponse="52" unite="euros"
Une pièce coûte 42 euros au départ. Transport et assurance : 8 euros. Droit de douane : 4 % de l'ensemble. Prix rendu ?
:::

## Ce que coûte une pièce ratée {#S3}

:::propriete id=prop-defauts titre="Deux façons de compter les pièces ratées"
**Jetées et non remboursées** : le coût d'une bonne pièce est $\dfrac{p}{1-d}$, avec $p$ le prix rendu et $d$ la part de ratées. **Remboursées, mais à démonter** : le coût moyen est $p + d \times D$, avec $D$ le coût d'un démontage.
:::

:::demonstration de=prop-defauts
Sur $N$ pièces payées, on dépense $N \times p$ et on garde $N \times (1-d)$ bonnes pièces. On divise : $\dfrac{p}{1-d}$. Dans le second cas, $N \times d$ pièces demandent un démontage, donc on dépense $N \times p + N \times d \times D$ pour $N$ pièces montées. On divise par $N$.
:::

:::exemple titre="Douze ou neuf ?"
A : 12 euros, aucun défaut. B : 9 euros, 3 % de ratées, 200 euros de démontage. Laquelle ?

--- solution ---

B : $9 + 0{,}03 \times 200 = 15$ euros en moyenne. A gagne de trois euros. L'écart de prix disait l'inverse.
:::

:::point id=P2 type=nombre reponse="20" unite="euros"
Une pièce rendue coûte 19 euros. 5 % sont ratées, jetées, et personne ne les rembourse. Coût d'une bonne pièce ?
:::

## L'argent qui dort sur la route {#S4}

:::definition id=def-route titre="Stock en route"
Ce qui est **payé** et n'est **pas encore arrivé**. En moyenne : les achats d'un jour, multipliés par les jours de voyage. Il coûte le prix de l'argent, chaque année.
:::

:::exemple titre="Avion ou bateau"
Une puce de 1 gramme vaut 300 euros. Le bateau prend 40 jours de plus que l'avion. L'argent coûte 9 % par an, sur 360 jours. Que coûte l'attente ?

--- solution ---

$300 \times 0{,}09 \times \dfrac{40}{360} = 3$ euros. Faire voler un gramme coûte bien moins. Pour un sac de ciment à dix euros, l'attente coûte dix centimes : il prendra le bateau.
:::

:::attention
Un voyage **long** coûte de l'argent. Un voyage **irrégulier** coûte en plus un stock de sécurité, parce qu'il faut tenir jusqu'au bateau en retard.
:::

:::point id=P3 type=nombre reponse="4000" unite="euros"
Une cargaison vaut 365 000 euros, payée au départ. Elle voyage 40 jours. L'argent coûte 10 % par an, sur 365 jours. Combien coûte l'attente ?
:::

## Le coût total, et sa limite {#S5}

:::definition id=def-total titre="Coût total"
Tout ce que coûte un choix, **du premier coup de téléphone à la dernière panne** : prix rendu, défauts, argent en route, stock en plus, retards, mise en route. Il sert à **comparer** deux offres sur la même ligne. Il ne décide pas seul.
:::

:::exemple titre="Ce que disent deux études"
Un ingénieur de Boeing en 2001, trois chercheurs en 2013 : que montrent-ils ?

--- solution ---

Le premier : quand on donne tout le travail utile, on donne aussi les profits, et l'on garde les surprises. Les seconds : les entreprises qui partent à l'étranger se trompent surtout sur les coûts de mise en route. Aucun ne dit de tout faire chez soi. Tous disent de compter avant.
:::

:::point id=P4 type=nombre reponse="8000" unite="pièces"
Tout compté, A coûte 50 euros et B 47 euros. Démarrer avec B coûte 24 000 euros. Au bout de combien de pièces B devient-elle la moins chère ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Pourquoi payer 20 % de plus ? »"
Tu as choisi le fournisseur local. Défends-le.

--- solution ---

« Vingt pour cent sur le prix. Quatre sur le coût total, une fois comptés le voyage, les défauts et l'argent. Et rien du tout, si un bateau a trois semaines de retard dans l'année. » Trois nombres, du plus grand au plus petit.
:::

## Récapitulatif {#S7}

:::resume
- Un prix a une adresse : demande toujours où.
- Les bonnes pièces paient pour les ratées.
- Ce qui voyage est de l'argent bloqué.
- Un changement se rembourse : compte en années.
- Un écart plus petit que ton doute n'est pas un écart.
:::

:::references
- [seattle-hart-smith] couvre : la note de 2001 et les réactions.
- [larsen-couts-caches] couvre : les coûts de mise en route oubliés.
- [douane-valeur] couvre : le droit calculé sur la valeur à la frontière.
- [global-value-chain] couvre : le vocabulaire des achats internationaux.
:::
