## Un seul budget {#S1}

:::presentation
Tu as une quantité de calcul, et une seule. Tu peux l'employer à construire un modèle plus grand, ou à lui faire lire plus de textes. Ce chapitre montre comment des essais en petit guident ce choix, et dans quels cas la règle obtenue ne vaut plus.
:::

:::objectifs
- Lire une droite sur un graphique à deux échelles logarithmiques.
- Relier un budget de calcul à une taille et à un nombre de jetons.
- Démontrer où se trouve le meilleur partage, sur une loi simple.
- Dire quand la règle échoue : plancher, usage, textes manquants.
:::

## Une droite qui cache une puissance {#S2}

Sur une échelle logarithmique, chaque cran multiplie par 10. Une même distance représente donc un même facteur.

:::definition id=def-puissance titre="Loi de puissance"
Une grandeur $y$ suit une loi de puissance si $y = A\,x^{p}$, avec $A > 0$ et $x > 0$. Alors $\log y = \log A + p \log x$ : sur deux échelles logarithmiques, on voit une droite de pente $p$.
:::

Avec $p = -0{,}5$, multiplier $x$ par 100 divise $y$ par 10. Le facteur sur $y$ est le facteur sur $x$, élevé à la puissance $p$.

Un exemple réel : dans l'article de GPT-3, tous les modèles ont lu 300 milliards de jetons. Le coût, tracé selon la taille, donne une pente de 1. Cette droite parle du coût. Elle ne dit rien de la qualité.

:::point id=P1 type=nombre reponse="2"
La taille est multipliée par 1 000, et le coût par 1 000 000. Quelle est la pente, sur deux échelles logarithmiques ?
:::

## Un budget, deux dépenses {#S3}

:::definition id=def-budget titre="Le coût d'un entraînement"
Soit $N$ le nombre de paramètres et $D$ le nombre de jetons lus. On estime le coût par $C \approx 6\,N\,D$ opérations. C'est une approximation : environ 2 opérations par paramètre et par jeton à l'aller, et 4 au retour.
:::

Le produit $N \times D$ donne le budget. Le rapport $D / N$ donne le partage. En 2022, Gopher avait environ 1,1 jeton par paramètre, et Chinchilla 20. Selon la formule, leurs coûts diffèrent d'environ 17 %. Chinchilla obtient pourtant 67,6 % au test de connaissances MMLU, contre 60,0 %. Une autre page de la même étude donne 67,5 %.

:::methode titre="Du budget à la taille"
1. Choisis le nombre $k$ de jetons par paramètre : $D = kN$.
2. Remplace dans le coût : $C = 6kN^2$.
3. Isole la taille : $N = \sqrt{C / (6k)}$.
4. Calcule les jetons : $D = kN$, puis vérifie que $6ND$ redonne $C$.
:::

:::point id=P2 type=nombre reponse="3000"
Un modèle de 5 milliards de paramètres lit 20 jetons par paramètre. Quel est le coût, en milliards de milliards d'opérations ?
:::

## Le meilleur partage {#S4}

On prend une loi simple, inventée pour comprendre : $L = f + \frac{a}{\sqrt{N}} + \frac{b}{\sqrt{D}}$. Le nombre $f$ est le plancher, que l'on n'atteint pas. La deuxième part vient d'un modèle trop petit, la troisième d'une lecture trop courte.

:::propriete id=prop-partage titre="Au mieux, les deux parts sont égales"
Avec cette loi, $a$ et $b$ positifs, et un produit $N \times D$ fixé, la perte est la plus petite quand $\frac{a}{\sqrt{N}} = \frac{b}{\sqrt{D}}$. Le nombre de jetons par paramètre vaut alors $\frac{D}{N} = \left(\frac{b}{a}\right)^2$, quel que soit le budget.
:::

:::demonstration de=prop-partage
Pose $x = \frac{a}{\sqrt{N}}$ et $y = \frac{b}{\sqrt{D}}$. Leur produit $xy = \frac{ab}{\sqrt{ND}}$ est fixé par le budget. Or $(x + y)^2 = (x - y)^2 + 4xy$. Le dernier terme ne bouge pas, et le carré est au mieux nul. La somme est donc minimale quand $x = y$. On en tire $\sqrt{D} = \frac{b}{a}\sqrt{N}$, puis le rapport annoncé en élevant au carré.
:::

Conséquence : si le budget est multiplié par 4, la taille et les textes sont chacun multipliés par 2. L'écart au plancher est divisé par $\sqrt{2}$ seulement.

Le programme suivant retrouve ce partage en essayant des tailles, avec $a = 1$ et $b = 4$.

:::python
```python
def ecart(n, d):
    return n**-0.5 + 4*d**-0.5

for c in [256, 1024, 4096]:
    t = []
    for n in [1, 2, 4, 8, 16, 32]:
        d = c / n
        t.append((ecart(n, d), n))
    e, n = min(t)
    print(c, n, c / n, round(e, 2))
```
:::

La taille choisie vaut 4, puis 8, puis 16. À chaque fois, on trouve 16 jetons par paramètre. L'écart passe de 1 à 0,71, puis à 0,5.

:::attention
Le rapport fixe vient de l'égalité des deux puissances. Si la part des textes baissait plus lentement, par exemple en $D^{-0{,}25}$, le nombre de jetons par paramètre grandirait avec le budget.
:::

:::point id=P3 type=nombre reponse="10"
Le nombre de jetons par paramètre reste fixe. Le budget est multiplié par 100. Par combien la taille est-elle multipliée ?
:::

## Quand la règle casse {#S5}

**Le plancher.** Prends la loi inventée $1 + \frac{1}{\sqrt{N}}$. Entre $N = 1$ et $N = 4$, la perte est multipliée par 0,75. Prolonger ce facteur jusqu'à $N = 64$ donne environ 0,84. La vraie valeur est 1,125, et la perte reste au-dessus de 1. C'est l'écart au plancher qui suit une droite, pas la perte entière.

**L'usage.** L'étude de 2022 optimise l'entraînement. Un modèle très utilisé coûte surtout après. On peut alors préférer un modèle plus petit, entraîné bien au-delà de 20 jetons par paramètre.

**Les textes.** Si les bons textes manquent, le partage idéal est hors d'atteinte. La règle ne dit pas quoi faire du calcul restant.

:::methode titre="Lire une prévision"
1. Note la plage mesurée, en crans de 10.
2. Compte les crans entre la dernière mesure et la prévision.
3. Demande quel plancher a été supposé.
4. Refais la prévision avec un autre plancher plausible.
5. Demande quels coûts sont dans le budget.
:::

:::point id=P4 type=nombre reponse="125" unite="milliards"
Un petit modèle coûte 500 de plus à l'entraînement, et 4 de moins par milliard de jetons servis. Après combien de milliards de jetons servis le surcoût est-il remboursé ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Quelle taille pour notre budget ? »"
Une équipe dispose de $1{,}2 \times 10^{22}$ opérations (exemple inventé). Elle te demande une taille de modèle.

--- solution ---

Raisonne en trois temps. Un point de départ : avec 20 jetons par paramètre, $N = \sqrt{1{,}2 \times 10^{22} / 120} = 10^{10}$, soit 10 milliards de paramètres et 200 milliards de jetons. Une vérification : a-t-on 200 milliards de jetons de bonne qualité ? Une correction : combien de jetons le modèle servira-t-il ensuite ?

En deux phrases : « Je pars de 10 milliards de paramètres et je le vérifie avec de petits essais sur nos propres textes. Si l'usage domine la facture, je descends en taille et j'allonge l'entraînement. »
:::

## Récapitulatif {#S7}

:::resume
- Une droite sur deux échelles logarithmiques montre une loi de puissance.
- Le coût d'entraînement est proche de $6ND$ : un produit.
- Le partage se lit dans $D / N$ : un rapport.
- Dans la loi jouet, le meilleur partage rend les deux parts égales.
- Vingt jetons par paramètre est un repère d'entraînement. Il ignore l'usage.
- On prolonge l'écart au plancher, puis on vérifie.
:::

:::references
- [brown-2020] couvre : tailles et coûts des modèles GPT-3, tous entraînés sur 300 milliards de jetons. En anglais.
- [hoffmann-2022] couvre : le partage entre taille et textes, et la comparaison de Gopher et Chinchilla. En anglais.
- [statisticiens-2025] couvre : pourquoi on dépasse parfois cette règle quand l'usage coûte cher. En anglais.
:::
