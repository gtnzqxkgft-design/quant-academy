## « Dis-moi quoi faire » {#S1}

:::presentation
Avant de calculer le meilleur plan, il faut l'écrire dans une langue qu'un programme comprend : des nombres à choisir, des limites, un total à réduire. Ce chapitre suit une petite livraison du début à la fin, puis montre comment vérifier un modèle avant de le croire. Les dépôts, les magasins et les tarifs sont des exemples fictifs.
:::

:::objectifs
- Nommer les variables d'une décision.
- Écrire chaque limite sous forme d'inégalité.
- Écrire un coût, et le prix de ce qui manque.
- Vérifier un modèle avec le passé et avec un plancher.
:::

## Nommer ce que l'on décide {#S2}

:::definition id=def-variable titre="Variable de décision, donnée"
Une **variable de décision** est un nombre que l'on choisit. Elle se définit avec un objet, une unité et une durée. Une **donnée** est un nombre que l'on reçoit : une demande, un tarif, une distance. Un **indice** sert à nommer beaucoup de variables d'un coup : $x_{i,j}$ est la quantité envoyée du dépôt $i$ au magasin $j$.
:::

Dans tout le chapitre, deux dépôts servent trois magasins. Les tarifs sont en euros par palette.

| | Île | Val | Baie | Stock |
|---|---|---|---|---|
| Nord | 4 | 6 | 9 | 40 |
| Sud | 5 | 3 | 7 | 30 |
| Demande | 25 | 20 | 15 | |

:::exemple titre="Les variables de cette livraison"
Que faut-il décider ?

--- solution ---

Pour chaque dépôt $i$ et chaque magasin $j$, le nombre $x_{i,j}$ de palettes envoyées cette semaine. Il y a $2 \times 3 = 6$ variables. Les tarifs, les stocks et les demandes sont des données.
:::

:::attention
Un bon choix de variables peut faire disparaître une règle compliquée. Si chaque personne travaille cinq jours de suite, compte celles qui **commencent** chaque jour, et non celles qui sont présentes.
:::

:::point id=P1 type=nombre reponse="15"
Trois dépôts peuvent livrer cinq magasins. Combien de quantités faut-il choisir ?
:::

## Écrire ce qui est interdit {#S3}

:::definition id=def-contrainte titre="Contrainte, plan possible"
Une **contrainte** est une inégalité, ou une égalité, que les variables doivent respecter. Un plan est **possible** s'il les respecte toutes. S'il n'existe aucun plan possible, le modèle est **contradictoire**.
:::

Pour notre livraison :

- Nord : $x_{1,1} + x_{1,2} + x_{1,3} \le 40$. Sud : $x_{2,1} + x_{2,2} + x_{2,3} \le 30$.
- Île : $x_{1,1} + x_{2,1} \ge 25$. Val : $x_{1,2} + x_{2,2} \ge 20$. Baie : $x_{1,3} + x_{2,3} \ge 15$.
- Aucune quantité n'est négative.

:::propriete id=prop-stock titre="La ligne du stock"
Si $s_t$ est le stock à la fin de la période $t$, $p_t$ la production et $d_t$ la demande servie, alors $s_t = s_{t-1} + p_t - d_t$, avec $s_t \ge 0$. Cette égalité relie chaque période à la suivante.
:::

:::python
```python
def possible(x, stock, dem):
    for i in range(len(stock)):
        if sum(x[i]) > stock[i]:
            return False
    for j in range(len(dem)):
        recu = 0
        for i in range(len(stock)):
            recu = recu + x[i][j]
        if recu < dem[j]:
            return False
    return True

print(possible([[25, 0, 5], [0, 20, 10]], [40, 30], [25, 20, 15]))
print(possible([[25, 0, 0], [0, 20, 15]], [40, 30], [25, 20, 15]))
```
```sortie
True
False
```
:::

:::point id=P2 type=nombre reponse="15" unite="palettes"
Un dépôt a 40 palettes. Il en envoie 25 à Île. Combien peut-il en envoyer, au plus, aux autres magasins ?
:::

## Dire ce que l'on veut {#S4}

:::definition id=def-objectif titre="Objectif linéaire"
L'**objectif** est le nombre que l'on veut rendre le plus petit, ou le plus grand. Il est **linéaire** quand c'est une somme de « donnée fois variable ». Un modèle dont l'objectif et les contraintes sont linéaires s'appelle un **programme linéaire**.
:::

:::methode titre="Écrire un modèle"
1. Écris la question en une phrase, avec sa durée et son unité.
2. Nomme les nombres que tu choisis.
3. Écris chaque limite avec ces nombres.
4. Écris le coût, avec les mêmes nombres.
5. Essaie un plan simple à la main.
:::

:::exemple titre="Permettre de ne pas tout livrer"
Les dépôts ont 50 palettes, les magasins en demandent 60. Comment garder un modèle qui répond ?

--- solution ---

Pour chaque magasin $j$, on ajoute une variable $u_j \ge 0$, la quantité non livrée. La contrainte devient « reçu $+\ u_j \ge$ demande ». On ajoute au coût $q_j \times u_j$, où $q_j$ est le prix d'une palette manquante. Le programme choisit alors qui attend. Le prix $q_j$ se décide avec l'entreprise, pas dans le code.
:::

:::attention
Un coût fixe, payé dès que le camion part, n'est pas linéaire : il vaut 0 pour zéro palette, puis saute. Il demande une variable « oui ou non ». C'est le chapitre 5.
:::

:::point id=P3 type=nombre reponse="70" unite="€"
On envoie 10 palettes à 4 € et 5 palettes à 6 €. Quel est le coût du transport ?
:::

## Douter de sa réponse {#S5}

:::methode titre="Vérifier un modèle"
1. **Les unités.** Chaque terme d'une somme a la même.
2. **Le passé.** Le modèle retrouve le coût d'un plan déjà exécuté, et le déclare possible.
3. **Les cas évidents.** Demande nulle, un seul dépôt, stock immense : la réponse est celle que tu attends.
4. **Un plancher.** Compare avec un coût que personne ne peut battre.
5. **Le terrain.** Montre le plan à ceux qui vont l'exécuter.
:::

:::exemple titre="Le plancher de notre livraison"
Sans regarder les stocks, quel est le coût le plus bas ?

--- solution ---

Chaque magasin est servi par le dépôt le moins cher : $25 \times 4 + 20 \times 3 + 15 \times 7 = 265$ €. Le plan qui envoie 25 palettes de Nord à Île, 5 de Nord à Baie, 20 de Sud à Val et 10 de Sud à Baie coûte 275 €. Il est à 10 € du plancher. Le plan de la semaine passée coûtait 310 €.
:::

:::point id=P4 type=nombre reponse="20" unite="€"
Un modèle annonce 1 200 € pour livrer 60 palettes. Combien cela fait-il par palette ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Aidez-nous à planifier l'usine »"
On te dit : « Nous fabriquons deux produits, la demande change chaque mois. Par quoi commencez-vous ? »

--- solution ---

« Par une phrase : quelle quantité de chaque produit fabriquer chaque mois, pour servir la demande au moindre coût. Mes variables : la production et le stock de fin de mois, par produit et par mois. Mes limites : la capacité, et la ligne du stock. Mon coût : fabriquer, garder, et manquer. Puis je fais passer les six derniers mois dans le modèle. S'il ne retrouve pas vos coûts, nous cherchons ensemble ce qui manque, avant de lui demander un plan. »
:::

## Récapitulatif {#S7}

:::resume
- Variable : un nombre que l'on choisit.
- Capacité : au plus. Besoin : au moins. Compte : égal.
- Le stock relie une période à la suivante.
- « Impossible » : deux limites se contredisent.
- Toute addition fixe un prix.
- Le passé et un plancher vérifient le modèle.
:::

:::references
- [mit-15-053] couvre : écrire des modèles linéaires, séance 2.
- [mit-15-093j] couvre : des applications de l'optimisation linéaire, séance 1.
:::
