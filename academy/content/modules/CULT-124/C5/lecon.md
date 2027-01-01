## Le billet de retour {#S1}

:::presentation
Entre 1850 et 1913, environ trente millions d'Européens partent aux États-Unis, et un sur trois finit par revenir. On parle beaucoup de migrations, et souvent avec le mauvais mot, ou la moitié d'un nombre. Ce chapitre apprend à lire ces nombres. Il ne dit pas s'il faut plus ou moins de migrants : c'est une question de choix, et l'on en discute mieux quand on compte la même chose.
:::

:::objectifs
- Séparer un stock et un flux.
- Employer les mots immigré, étranger et réfugié dans leur sens exact.
- Mesurer l'écart entre ce que l'on croit et ce que l'on compte.
- Dire ce qu'un nombre national ne montre pas.
:::

## Ceux qui reviennent {#S2}

:::definition id=def-migrant titre="Un migrant international"
Pour l'ONU, une personne qui **vit hors du pays où elle est née**. Certains pays, faute de mieux, comptent la nationalité. Le mot ne dit rien de la richesse, ni de la raison du départ.
:::

:::exemple titre="Les Norvégiens revenus"
Trois chercheurs ont suivi, dans les registres, des Norvégiens partis en Amérique puis rentrés. Ils venaient de familles plutôt pauvres. Comment s'en sortent-ils ensuite ?

--- solution ---

Ils ont de meilleurs métiers que ceux qui n'étaient jamais partis. Comme ils partaient de plus bas, on ne peut pas dire qu'ils étaient favorisés au départ. Rentrer n'était donc pas forcément un échec. Cela ne prouve pas que chaque départ réussit : on ne retrouve pas tout le monde dans les registres.
:::

:::attention
Compter des départs, ce n'est pas compter des gens qui restent.
:::

:::point id=P1 type=nombre unite="personnes" reponse="2600"
D'un port fictif, 4 000 personnes partent outre-mer. 35 % reviennent. Combien sont restées là-bas ?
:::

## Le stock et le flux {#S3}

:::definition id=def-stock titre="Stock et flux"
Un **stock** : combien de gens sont là, **à une date**. Un **flux** : combien arrivent ou partent, **pendant une durée**. Le premier est une photo, le second est un film.
:::

:::propriete id=prop-stock titre="Du flux au stock"
Le stock à la fin d'une année est le stock du début, **plus** les arrivées, **moins** les départs.
:::

:::demonstration de=prop-stock
Prends chaque personne présente à la fin. Elle était déjà là au début et n'est pas partie, ou elle est arrivée dans l'année et n'est pas repartie. Partons du groupe du début. On lui ajoute tous ceux qui entrent, puis on retire tous ceux qui sortent. Il ne reste que les présents. Pour être exact, il faudrait aussi compter les décès, et ceux qui changent de case sans bouger, en prenant une nationalité par exemple.
:::

:::exemple titre="Fin 2025, dans le monde"
Le rapport du HCR donne 117,8 millions de déplacés de force, dont 68,7 millions dans leur propre pays et 41,6 millions de réfugiés. Pendant l'année, 5,4 millions de personnes ont fui à l'étranger et 4,4 millions de réfugiés sont rentrés. Quels nombres sont des stocks ?

--- solution ---

Les trois premiers. Les deux derniers sont des flux. On lit aussi que 58 % des déplacés n'ont pas quitté leur pays, et que 65 % des réfugiés vivent dans un pays voisin. La plupart des gens qui fuient ne vont donc pas loin.
:::

:::python
```python
def niveau(x, L):
    for v in L:
        x = x + v
    return x

print(niveau(310, [54, -30]))
print(round(68.7 / 117.8 * 100, 1))
print(round(304 / 154, 2))
```
```sortie
334
58.3
1.97
```
:::

:::attention
Entre 1990 et 2024, le nombre de migrants passe de 154 à 304 millions, et leur part de 2,9 à 3,7 %. Donne toujours les deux.
:::

:::point id=P2 type=nombre unite="milliers" reponse="530"
Une ville fictive compte 500 milliers d'habitants nés à l'étranger. Dans l'année, 90 milliers arrivent et 60 milliers repartent. Combien de milliers à la fin ?
:::

## Le mot exact {#S4}

:::definition id=def-refugie titre="Trois mots"
**Immigré** : né étranger, à l'étranger, et vivant ici. Il le reste, même s'il devient français. **Étranger** : n'a pas la nationalité du pays où il vit. **Réfugié** : protégé par un pays, parce qu'il serait en danger chez lui. Tant qu'il attend la réponse, il est **demandeur d'asile**.
:::

:::exemple titre="La France en 2024"
L'Insee compte 7,7 millions d'immigrés, soit 11,3 % des habitants, et 6,0 millions d'étrangers. 2,6 millions d'immigrés sont devenus français. Combien d'étrangers ne sont pas immigrés ?

--- solution ---

Il reste 7,7 − 2,6 = 5,1 millions d'immigrés étrangers. Donc 6,0 − 5,1 = 0,9 million d'étrangers nés en France. Ces nombres sont provisoires. L'enquête a aussi changé en 2024, ce qui gêne la comparaison avec les années d'avant.
:::

:::attention
Deux personnes peuvent donner deux nombres justes pour « la même chose ». Demande à chacune quel mot elle compte.
:::

:::point id=P3 type=nombre unite="milliers" reponse="38"
Une région fictive a 50 milliers d'immigrés. 18 milliers ont pris la nationalité du pays. 6 milliers d'étrangers sont nés sur place. Combien de milliers d'étrangers en tout ?
:::

## Ce que l'on croit, ce que l'on compte {#S5}

:::definition id=def-impression titre="L'impression et le compte"
Une **impression** vient de ce que l'on voit et de ce que l'on entend. Un **compte** vient d'une méthode, la même partout. Les deux peuvent être **loin l'un de l'autre**, et un compte national peut **cacher de grandes différences** entre deux quartiers.
:::

:::exemple titre="Une enquête dans six pays"
Aux États-Unis, les immigrés en règle sont environ 10 % des habitants. Les personnes interrogées répondent 36 %. En Italie : 10 % en vrai, 26 % dans les réponses. Que faut-il en penser ?

--- solution ---

L'écart est énorme, et il existe dans les six pays. Il montre que notre impression compte mal. Ceux qui trouvent que l'on exagère le sujet s'appuient sur lui. Ceux qui s'inquiètent répondent qu'une moyenne nationale ne dit rien de leur école, de leur métier ou d'une année d'arrivées massives. Les deux remarques sont justes : elles ne parlent pas du même endroit.
:::

:::methode titre="Avant de discuter d'un nombre"
1. Quel mot ?
2. Stock, ou flux ?
3. Où, et quand ?
4. Quelle part du total ?
5. Que ne montre-t-il pas ?
:::

:::attention
Se tromper sur un nombre ne rend pas un souci imaginaire. Avoir le bon nombre ne donne pas la bonne décision.
:::

:::point id=P4 type=nombre unite="personnes" reponse="320"
Dans un village fictif de 2 000 habitants, 10 % des gens sont nés à l'étranger. Les habitants croient que c'est 26 %. Combien de personnes imaginent-ils en trop ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le contour du pied"
Mon arrière-grand-mère était partie en Argentine, avec un bébé. Chaque Noël, elle écrivait au village. Au dos de la lettre, elle posait le pied de son fils, et elle en faisait le tour au crayon. Sa mère tricotait des chaussettes à la bonne taille, et les envoyait par bateau. J'ai retrouvé les lettres. Il y en a vingt-trois. Pourquoi n'y a-t-il pas de pied au dos de la dernière ?

--- solution ---

J'ai posé les feuilles par terre, dans l'ordre. Le pied grandissait d'un bout à l'autre du couloir. À la vingt-deuxième, il était aussi grand que le mien. Sur la dernière, il n'y avait que ces mots : « Cette année, il vient les chercher lui-même. » C'était mon grand-père. Il est descendu du car avec des chaussures trop fines, c'était en janvier. Sa grand-mère ne l'avait pas revu depuis le berceau. Elle n'a pas regardé son visage d'abord. Elle s'est baissée.
:::

## Récapitulatif {#S7}

:::resume
On part, et l'on revient aussi. Un stock est une photo, un flux est un film. Immigré, étranger et réfugié sont trois mots différents. Nos impressions comptent mal, et les moyennes cachent les quartiers. Avec le bon mot, la date et la part, on peut enfin discuter du reste.
:::

:::references
- [abramitzky-retours] couvre : les retours des Européens et des Norvégiens.
- [onu-migrants-2024] couvre : les migrants dans le monde en 1990 et en 2024.
- [hcr-2025] couvre : les déplacés et les réfugiés à la fin de 2025.
- [insee-immigres-2024] couvre : les immigrés et les étrangers en France.
- [alesina-perceptions] couvre : ce que les gens croient, dans six pays.
:::
