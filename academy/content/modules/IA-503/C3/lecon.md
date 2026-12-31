## Quarante-sept, ou treize ? {#S1}

:::presentation
Un modèle peut stocker beaucoup de paramètres et n'en utiliser qu'une partie à chaque jeton. On remplace le bloc dense par plusieurs petits blocs, les experts, et un routeur choisit lesquels appeler. Tu apprends à compter ce qui travaille, et à voir quand un expert reçoit trop de jetons.
:::

:::objectifs
- Calculer les paramètres actifs pour un jeton.
- Suivre le choix du routeur et le mélange des sorties.
- Mesurer la surcharge d'un expert, lot par lot.
- Corriger l'équilibre, et vérifier ce que cela coûte.
:::

## Stockés, ou actifs {#S2}

:::definition id=def-actifs titre="Paramètres stockés, paramètres actifs"
Soit $c$ le poids des parties communes, $e$ le poids d'un expert (toutes couches additionnées), $n$ le nombre d'experts et $k$ le nombre d'experts appelés par jeton, à chaque couche. Le modèle stocke $c + n\,e$ paramètres. Pour un jeton, $c + k\,e$ sont actifs.
:::

Mixtral 8x7B stocke 47 milliards de paramètres et en active 13, avec 2 experts sur 8. Une autre étude compte 46,7 milliards au total. La part active est d'environ 28 %, et non 25 %, car les parties communes servent à chaque jeton. DeepSeek-V3 active 37 milliards de paramètres sur 671, soit environ 5,5 %.

:::attention
Le nombre de paramètres actifs renseigne sur le calcul par jeton. Pour la mémoire, on compte les paramètres stockés : le jeton suivant peut appeler d'autres experts.
:::

:::point id=P1 type=nombre reponse="11"
Les parties communes pèsent 3 milliards. Il y a 8 experts de 4 milliards, et chaque jeton en appelle 2. Combien de milliards sont actifs ?
:::

## Le routeur choisit {#S3}

:::definition id=def-routeur titre="Le routeur"
Pour chaque jeton, le routeur donne un score $s_i$ à chaque expert $i$. Sa force est $e^{s_i}$. On garde les $k$ experts de plus grande force. Le poids d'un expert gardé est sa force, divisée par la somme des forces gardées. La sortie de la couche est la somme des sorties des experts gardés, chacune multipliée par son poids.
:::

Un expert qui n'est pas gardé ne calcule rien. L'erreur mesurée sur ce jeton ne lui apprend donc rien.

Le choix est tout ou rien. Si deux experts se disputent la dernière place avec des scores de 1,000 et 1,001, un changement de 0,002 suffit pour remplacer l'un par l'autre, et la sortie peut sauter.

:::point id=P2 type=nombre reponse="14"
Deux experts sont gardés. Leurs forces valent 3 et 2, leurs sorties 10 et 20. Que sort la couche ?
:::

## Un expert surchargé {#S4}

:::definition id=def-surcharge titre="Charge juste et surcharge"
Un lot de $T$ jetons fait $T\,k$ appels. La charge juste d'un expert est $T\,k / n$. La surcharge du lot est la charge de l'expert le plus demandé, divisée par la charge juste. Elle vaut 1 quand tous les experts reçoivent autant.
:::

Si chaque expert a sa machine, la couche finit avec le plus chargé. Une surcharge de 3 multiplie par 3 le temps de calcul des experts, par rapport à une charge égale.

:::attention
Mesure la surcharge dans chaque lot. Deux lots à 90 et 10 jetons, puis 10 et 90, donnent une moyenne égale et une surcharge de 1,8 à chaque fois. Et sur un très petit lot, le hasard seul crée des écarts : mesure sur beaucoup de jetons avant de corriger.
:::

:::point id=P3 type=nombre reponse="2.2"
600 jetons appellent chacun 2 experts sur 8. Le plus demandé reçoit 330 jetons. Quelle est sa surcharge ?
:::

## Corriger l'équilibre {#S5}

:::definition id=def-biais titre="Le biais"
Le biais $b_i$ est un nombre attaché à l'expert $i$. Il sert seulement au choix : on garde les $k$ experts qui ont les plus grands $s_i + b_i$. Les poids du mélange se calculent ensuite avec les scores d'origine $s_i$ des experts gardés, sans le biais.
:::

Un biais négatif freine un expert, un biais positif l'aide à être choisi. Une fois l'expert choisi, sa sortie compte autant que le routeur le voulait.

:::methode titre="Équilibrer sans casser"
1. Compter la charge de chaque expert, lot par lot.
2. Baisser un peu le biais des experts surchargés, monter celui des experts sous leur charge juste, ne pas toucher à ceux qui y sont.
3. Si la charge oscille, réduire le pas.
4. Comparer la perte avec et sans la correction.
:::

Une autre méthode ajoute une pénalité à la perte. Il faut alors choisir avec soin ce que l'on appelle la part d'un expert.

:::definition id=def-part titre="La part donnée par le routeur"
Pour un jeton, la probabilité de l'expert $i$ est sa force divisée par la somme des forces de tous les experts, gardés ou non. Sa part $p_i$ est la moyenne de cette probabilité sur les jetons du lot. Les $n$ parts ont pour somme 1.
:::

:::propriete id=prop-penalite titre="La pénalité est la plus petite à parts égales"
Soit $p_1, \dots, p_n$ des parts de somme 1. La pénalité $n\,(p_1^2 + \dots + p_n^2)$ vaut au moins 1, et elle vaut 1 seulement quand toutes les parts sont égales.
:::

:::demonstration de=prop-penalite
On écrit $p_i = \frac{1}{n} + d_i$. La somme des parts vaut 1, donc la somme des $d_i$ vaut 0. On développe : $p_i^2 = \frac{1}{n^2} + \frac{2}{n} d_i + d_i^2$. On additionne les $n$ lignes : le premier terme donne $\frac{1}{n}$, le deuxième donne 0, et il reste la somme des $d_i^2$. La pénalité vaut donc $1 + n\,(d_1^2 + \dots + d_n^2)$. Un carré n'est pas négatif : le minimum est 1, atteint quand tous les $d_i$ sont nuls.
:::

La preuve marche aussi avec les parts de jetons comptées après le choix. Mais cette version sert seulement à mesurer. Quand un score bouge un peu, le comptage ne change pas, sauf si un jeton bascule d'un expert à l'autre. Son gradient est donc nul presque partout, et le routeur n'apprendrait rien. Les probabilités, elles, suivent les scores en douceur : c'est par elles que la pénalité agit.

:::attention
Des probabilités presque égales ne donnent pas forcément des charges égales. Deux experts, un seul appelé, et le routeur donne 0,51 et 0,49 à chaque jeton : la pénalité vaut 1,0004, presque le minimum. Pourtant, le premier expert reçoit tous les jetons. Compte donc aussi les appels.
:::

Les auteurs de DeepSeek-V3 remplacent l'essentiel de la pénalité par un biais ajusté pendant l'entraînement, car une pénalité trop forte abîme le modèle. Leur rapport apporte une nuance, mesurée sur des modèles de 3 milliards de paramètres : une pénalité calculée sur le lot entier fait jeu égal avec la méthode sans pénalité (perte de 2,080). Calculée texte par texte, elle donne 2,085.

Le programme suivant montre les deux mouvements sur un cas inventé : la boule de neige, puis le biais.

:::python
```python
a, b = 3, 2
for lot in range(5):
    p = a / (a + b)
    print(lot, round(p, 3))
    a = a * p
    b = b * (1 - p)

# avance de A pour 100 jetons
ecarts = []
for i in range(100):
    ecarts += [(i - 20.5) / 100]

biais = 0
for lot in range(10):
    n = 0
    for e in ecarts:
        if e + biais > 0:
            n = n + 1
    print(lot, n)
    if n > 50:
        biais = biais - 0.04
    else:
        biais = biais + 0.04
```
:::

Sans correction, la part de A passe de 0,6 à 0,998 en quatre lots. Avec le biais, A reçoit d'abord 79 jetons sur 100, puis 4 de moins à chaque lot, jusqu'à 51. Ensuite il alterne entre 47 et 51 : le pas est trop grand pour atteindre 50. Ici, `biais` règle directement l'écart entre A et B.

:::point id=P4 type=nombre reponse="1.14"
En moyenne sur un lot, le routeur donne à trois experts les probabilités 0,5, 0,3 et 0,2. La pénalité vaut 3 fois la somme de leurs carrés. Combien ?
:::

## Comme en entretien {#S6}

:::exemple titre="« 60 milliards de paramètres, au prix de 10 »"
Un fournisseur inventé vend un modèle à experts : 60 milliards de paramètres stockés, 10 actifs. Ton équipe hésite avec un modèle classique de 10 milliards. Que demandes-tu ?

--- solution ---

Comment raisonner : sépare le calcul, la mémoire et la qualité. Le calcul par jeton est proche dans les deux cas. La mémoire est six fois plus grande pour le modèle à experts. La qualité ne se déduit d'aucun de ces nombres : elle se mesure sur tes propres tâches. Demande aussi la surcharge par lot, car un expert débordé ralentit la couche.

Comment le dire en deux phrases : « Il calcule comme un modèle de 10 milliards, mais il faut la mémoire de 60. Je le choisis s'il est nettement meilleur sur notre test, et si nous avons assez de demandes pour occuper les machines. »
:::

## Récapitulatif {#S7}

:::resume
- Actifs : les parties communes, plus les experts appelés.
- La mémoire se compte sur les paramètres stockés.
- Le routeur choisit pour chaque jeton, à chaque couche d'experts.
- Un petit avantage peut grossir : on mesure la surcharge.
- Le biais change le choix, pas les poids du mélange.
- La pénalité passe par les probabilités du routeur.
- Après toute correction, on vérifie la perte.
:::

:::references
- [jiang-2024] couvre : les paramètres stockés et actifs de Mixtral, avec 2 experts sur 8. En anglais.
- [routeurs-moe-2024] couvre : les tailles totales et actives de plusieurs modèles à experts. En anglais.
- [deepseek-2024] couvre : les 37 milliards actifs sur 671, le biais, et la comparaison des pénalités. En anglais.
:::
