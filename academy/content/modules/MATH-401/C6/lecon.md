## La carte déformée {#S1}

:::presentation
Deux probabilités peuvent regarder les mêmes scénarios et leur donner des poids différents. Ce chapitre explique comment passer de l'une à l'autre, dit quand c'est possible, puis donne deux usages : fixer le prix d'une option, et simuler un événement rare.
:::

:::objectifs
- Calculer une densité entre deux probabilités, et vérifier qu'elle est correcte.
- Énoncer le théorème de Radon-Nikodym et reconnaître quand il ne s'applique pas.
- Trouver la probabilité risque neutre d'un modèle à deux branches.
- Estimer un événement rare par échantillonnage préférentiel.
:::

## Changer les poids {#S2}

:::definition id=def-densite titre="Densité entre deux probabilités"
Soit $P$ une probabilité et $Z$ une fonction positive dont l'espérance sous $P$ vaut 1. La formule $Q(A) = \int_A Z\, dP$ définit une nouvelle probabilité $Q$. On dit que $Z$ est la **densité** de $Q$ par rapport à $P$, et l'on écrit $Z = \frac{dQ}{dP}$.
:::

:::propriete id=prop-changement titre="Changer de probabilité dans une espérance"
Si $Z = \frac{dQ}{dP}$, alors $E_Q(X) = E_P(Z X)$ pour toute variable $X$ positive, ou intégrable sous $Q$.
:::

:::demonstration de=prop-changement
Si $X$ vaut 1 sur $A$ et 0 ailleurs, la formule dit $Q(A) = \int_A Z\, dP$ : c'est la définition. Par addition, elle est vraie pour les fonctions étagées. Par convergence monotone, elle est vraie pour les fonctions positives. Pour les autres, on sépare les gains et les pertes.
:::

:::exemple titre="Une pièce pipée"
$P$ : pile et face à 0,5. $Q$ : pile à 0,8, face à 0,2. Quelle est la densité ?

--- solution ---

$Z = 0{,}8 \div 0{,}5 = 1{,}6$ sur pile, et $0{,}2 \div 0{,}5 = 0{,}4$ sur face. Contrôle : $1{,}6 \times 0{,}5 + 0{,}4 \times 0{,}5 = 1$.
:::

:::point id=P1 type=nombre reponse="2.5"
Un scénario passe d'une probabilité de 0,2 à une probabilité de 0,5. Quel est le multiplicateur ?
:::

## Quand une densité existe {#S3}

:::definition id=def-equivalentes titre="Absolue continuité, équivalence"
$Q$ est **absolument continue** par rapport à $P$ si tout ensemble de mesure nulle pour $P$ est de mesure nulle pour $Q$. Si c'est vrai dans les deux sens, $P$ et $Q$ sont **équivalentes** : elles jugent impossibles les mêmes événements.
:::

:::propriete id=prop-radon-nikodym titre="Théorème de Radon-Nikodym"
Soit $P$ et $Q$ deux probabilités sur la même tribu. $Q$ a une densité par rapport à $P$ si et seulement si $Q$ est absolument continue par rapport à $P$. Cette densité est unique, à un ensemble de mesure nulle près.
:::

:::demonstration de=prop-radon-nikodym
**Un sens est immédiat** : si $P(A) = 0$, alors $\int_A Z\, dP = 0$. **Pour l'autre sens**, voici l'idée, due à John von Neumann. On travaille dans l'espace $L^2$ de la mesure $P + Q$. L'application qui à $f$ associe $\int f\, dQ$ y est linéaire et continue, par Cauchy-Schwarz. Dans un espace complet muni d'un produit scalaire, une telle application est un produit scalaire avec une fonction fixe $h$ : c'est le théorème de Riesz, démontré dans le module sur les espaces de Hilbert. On en tire $\int f (1 - h)\, dQ = \int f h\, dP$. L'absolue continuité assure que $h < 1$ presque partout, et l'on pose $Z = \frac{h}{1 - h}$.
:::

:::attention
Une densité n'est pas une probabilité : elle peut dépasser 1. La densité $2x$ sur $[0 ; 1]$ vaut 1,8 en 0,9. Seule son intégrale totale doit valoir 1.
:::

:::point id=P2 type=nombre reponse="0.25"
$Q$ a pour densité $2x$ par rapport au tirage uniforme sur $[0 ; 1]$. Quelle probabilité donne-t-elle à $[0 ; 0{,}5]$ ?
:::

## La probabilité des prix {#S4}

:::definition id=def-risque-neutre titre="Probabilité risque neutre"
Une probabilité **risque neutre** est une probabilité équivalente à la vraie, sous laquelle tout prix actualisé est équitable : sa moyenne de demain est sa valeur d'aujourd'hui.
:::

:::propriete id=prop-deux-branches titre="Deux branches"
Une action vaut $s$ aujourd'hui, $u$ ou $d$ demain, avec $d < s < u$, et le taux est nul. La seule probabilité risque neutre donne à la hausse le poids $q = \frac{s - d}{u - d}$. Le prix d'une option qui paie $a$ en cas de hausse et $b$ en cas de baisse est $q a + (1 - q) b$.
:::

:::demonstration de=prop-deux-branches
L'équation $q u + (1 - q) d = s$ donne $q$. Pour le prix, on recopie l'option avec $n$ actions et une somme $c$ : il faut $n u + c = a$ et $n d + c = b$, donc $n = \frac{a - b}{u - d}$ et $c = b - n d$. La recette coûte $n s + c = b + n (s - d) = b + q (a - b)$, soit $q a + (1 - q) b$. Si l'option se vendait à un autre prix, on gagnerait sans risque en achetant le moins cher des deux et en vendant l'autre.
:::

:::attention
$q$ n'est pas une prévision. Il ne dépend pas de la vraie probabilité de hausse. Pour estimer une perte possible, on utilise la vraie probabilité, ou ce que l'on en sait.
:::

:::point id=P3 type=nombre reponse="0.4"
Une action vaut 100, et vaudra 130 ou 80 demain. Taux nul. Quelle est la probabilité risque neutre de la hausse ?
:::

## Provoquer les événements rares {#S5}

:::propriete id=prop-preferentiel titre="Échantillonnage préférentiel"
Si $P$ est absolument continue par rapport à $Q$, alors $E_P(X) = E_Q\left(X\, \frac{dP}{dQ}\right)$. On peut donc tirer selon $Q$, multiplier chaque tirage par $\frac{dP}{dQ}$, et faire la moyenne : elle tend vers $E_P(X)$.
:::

:::demonstration de=prop-preferentiel
C'est la formule de changement de probabilité, en échangeant les rôles de $P$ et de $Q$. La loi des grands nombres donne la convergence de la moyenne.
:::

:::exemple titre="Un accident sur mille"
Probabilité 0,001, coût 1 000. On tire l'accident une fois sur deux. Comparer les variances.

--- solution ---

Tirage ordinaire : moyenne 1, moyenne des carrés $0{,}001 \times 1\,000^2 = 1\,000$, variance 999. Tirage repondéré : l'accident compte $1\,000 \times 0{,}002 = 2$, une fois sur deux. Moyenne 1, moyenne des carrés 2, variance 1. Il faut 999 fois moins de tirages pour la même précision.
:::

:::python
```python
def estime(L, p, q):
    s = 0
    for x in L:
        if x == 1:
            s += p / q
    return round(s / len(L), 6)

print(estime([1, 0, 1, 0], 0.001, 0.5))
print(estime([1, 1, 0, 0, 0], 0.02, 0.4))
```
```sortie
0.001
0.02
```
:::

:::point id=P4 type=nombre reponse="0.002"
Un événement a une vraie probabilité de 0,001. On le tire une fois sur deux. Quel poids lui donner ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« D'où vient la probabilité risque neutre ? »"
On te demande de l'expliquer à quelqu'un qui ne connaît pas la théorie de la mesure.

--- solution ---

« Je peux recopier une option avec l'action et de l'argent placé. Le coût de cette recette est le prix de l'option, sinon on gagne de l'argent sans risque. Quand j'écris ce coût, je vois apparaître une moyenne pondérée des paiements. Les poids sont positifs et font 1 : c'est une probabilité. Mais elle vient des prix, pas des statistiques. En termes plus savants, c'est la vraie probabilité multipliée par une densité. »
:::

## Récapitulatif {#S7}

:::resume
- Densité : positive, de moyenne 1.
- $E_Q(X) = E_P(ZX)$.
- Radon-Nikodym : nul pour $P$, donc nul pour $Q$.
- Risque neutre : pour les prix, pas pour prévoir.
- Événement rare : provoquer, puis repondérer.
:::

:::references
- [mit-18-125] couvre : le théorème de Radon-Nikodym, au programme du cours.
- [iyer-risque-neutre] couvre : la définition d'une mesure risque neutre.
- [owen-monte-carlo] couvre : l'échantillonnage préférentiel.
:::
