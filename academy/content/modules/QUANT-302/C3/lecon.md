## Parier sans choisir le sens {#S1}

:::presentation
Avec un delta nul, le sens du cours ne compte presque plus. Il reste la courbure, qui profite à l'acheteur d'option, et le temps, qui profite au vendeur. Ce chapitre mesure ce combat, et montre ce qu'il compare vraiment : la volatilité payée et la volatilité vécue.
:::

:::objectifs
- Calculer le résultat d'une option couverte sur un jour.
- Trouver le mouvement du cours qui équilibre la journée.
- Relier le résultat aux volatilités réalisée et implicite.
- Expliquer pourquoi le chemin du cours compte.
:::

## Gamma contre thêta {#S2}

:::propriete id=prop-bilan titre="Résultat d'une option achetée et couverte"
Taux nul, delta annulé au début du pas. Si le cours varie de $\Delta S$ pendant une durée $\Delta t$, le résultat vaut environ
$$\frac{1}{2} \Gamma (\Delta S)^2 + \theta \, \Delta t,$$
où $\theta$ est négatif. Le vendeur couvert a le résultat opposé.
:::

:::demonstration de=prop-bilan
On développe le prix de l'option : à l'ordre 2 en $S$, à l'ordre 1 en $t$. On obtient $\Delta C \approx \Delta \cdot \Delta S + \theta \, \Delta t + \frac{1}{2} \Gamma (\Delta S)^2$. La couverture consiste à vendre $\Delta$ actions, dont le résultat est $-\Delta \cdot \Delta S$. La somme ne contient plus le terme en delta.
:::

:::exemple titre="Un jour agité"
Gamma $0{,}06$, usure de $0{,}1$ € par jour. L'action bouge de 3 €.

--- solution ---

$\frac{1}{2} \times 0{,}06 \times 9 - 0{,}1 = 0{,}17$ €, que l'action ait monté ou baissé.
:::

:::point id=P1 type=nombre reponse="0.04" unite="€"
Option achetée et couverte : gamma $0{,}02$, usure de $0{,}05$ € par jour. L'action bouge de 3 €. Quel est le résultat du jour ?
:::

## Le mouvement qui équilibre {#S3}

:::propriete id=prop-equilibre titre="Lien entre thêta et gamma"
Quand le taux est nul, une option vérifie, dans le modèle de Black-Scholes,
$$\theta = - \frac{1}{2} \Gamma S^2 \sigma_i^2,$$
où $\sigma_i$ est la volatilité implicite. L'usure est le prix exact de la courbure.
:::

On l'admet ici : c'est l'équation de Black-Scholes, démontrée plus tard dans le cursus. Avec un taux $r$, une position de valeur $\Pi$ neutre en delta vérifie $\theta + \frac{1}{2} \Gamma S^2 \sigma_i^2 = r \, \Pi$.

:::propriete id=prop-seize titre="Mouvement d'équilibre et règle du 16"
La courbure paie l'usure quand $|\Delta S| = S \, \sigma_i \sqrt{\Delta t}$. Une année compte environ 256 jours de bourse, et $\sqrt{256} = 16$. Le mouvement quotidien d'équilibre, en pour cent, vaut donc la volatilité implicite divisée par 16.
:::

:::demonstration de=prop-seize
On écrit $\frac{1}{2} \Gamma (\Delta S)^2 = \frac{1}{2} \Gamma S^2 \sigma_i^2 \Delta t$. Comme $\Gamma$ n'est pas nul, $(\Delta S)^2 = S^2 \sigma_i^2 \Delta t$. On prend la racine. Pour un jour, $\Delta t = 1/256$, donc $\sqrt{\Delta t} = 1/16$.
:::

:::point id=P2 type=nombre reponse="3" unite="%"
Une option est cotée avec 48 % de volatilité implicite. Quel mouvement quotidien équilibre, en pour cent ?
:::

## Réalisée contre implicite {#S4}

:::definition id=def-realisee titre="Volatilité réalisée"
La **volatilité réalisée** $\sigma_r$ mesure le mouvement observé du cours pendant la vie de l'option. L'**implicite** $\sigma_i$ est celle qui était dans le prix.
:::

:::propriete id=prop-volatilites titre="Ce que gagne l'acheteur couvert"
Taux nul. Sur une durée $\Delta t$, si le mouvement observé vérifie $(\Delta S)^2 = \sigma_r^2 S^2 \Delta t$, le résultat de l'acheteur vaut environ
$$\frac{1}{2} \Gamma S^2 \left(\sigma_r^2 - \sigma_i^2\right) \Delta t.$$
Il est positif quand le cours s'agite plus que prévu.
:::

:::demonstration de=prop-volatilites
On remplace, dans le résultat d'un pas, $(\Delta S)^2$ par $\sigma_r^2 S^2 \Delta t$ et $\theta$ par $-\frac{1}{2} \Gamma S^2 \sigma_i^2$. On met $\frac{1}{2} \Gamma S^2 \Delta t$ en facteur.
:::

:::point id=P3 type=nombre reponse="16" unite="€"
$\frac{1}{2} \Gamma S^2 = 200$ €, volatilité réalisée 30 %, implicite 10 %, un an. Que gagne l'acheteur couvert ?
:::

## Additionner les jours {#S5}

:::propriete id=prop-cumul titre="Le résultat total"
Si l'on se couvre de nouveau à chaque pas, le résultat total est la somme des résultats de chaque pas. Chacun utilise **son** gamma et **son** mouvement. Un jour agité compte beaucoup près du prix d'exercice, peu quand on en est loin.
:::

:::attention
On additionne les carrés des mouvements, pas les mouvements. Une hausse de 3 € suivie d'une baisse de 3 € rapporte deux fois la courbure à l'acheteur.
:::

L'acheteur connaît beaucoup de petites pertes et quelques gros gains. Le vendeur connaît le contraire : son passé peut sembler très régulier jusqu'au premier grand choc.

:::point id=P4 type=nombre reponse="0.1" unite="€"
Gamma $0{,}02$ (supposé fixe), usure de $0{,}05$ € par jour. L'action bouge de 2 €, puis de 4 € le lendemain. Quel est le résultat total de l'acheteur, couvert chaque soir ?
:::

## Comme en entretien {#S6}

:::python
```python
from math import log
from statistics import NormalDist
N = NormalDist().cdf
V = 0.16
def d1(s, t):
    e = V * t ** 0.5
    return log(s / 100) / e + e / 2
def call(s, t):
    d = d1(s, t)
    e = V * t ** 0.5
    return s * N(d) - 100 * N(d - e)
def bilan(m, s=100, total=0):
    for j in range(32):
        t = (64 - j) / 256
        p = s * (1 + m * (-1) ** j)
        dc = call(p, t - 1/256)
        dc -= call(s, t)
        total += dc - N(d1(s, t)) * (p - s)
        s = p
    return round(total, 2)
for m in [0, 0.01, 0.02]:
    print(m, bilan(m))
```
:::

**Ton tour.** Une option à 16 % d'implicite est couverte chaque jour pendant 32 jours. Le programme affiche le résultat de l'acheteur si l'action bouge de 0, 1 ou 2 % par jour. Lequel devait être proche de zéro ? Essaie ensuite de partir d'un cours de 130 €.

## Récapitulatif {#S7}

:::resume
- Un jour, pour l'acheteur couvert : $\frac{1}{2} \Gamma (\Delta S)^2$, moins l'usure.
- Seuil quotidien, en pour cent : l'implicite divisée par 16.
- Total : l'écart entre les carrés de la réalisée et de l'implicite.
- Chaque jour pèse selon son gamma.
- Vendeur : petits gains fréquents, grosses pertes rares.
:::

:::references
- [hull-options] couvre : la relation entre delta, thêta et gamma, et le résultat d'une option couverte ; ouvrage non vérifié en ligne.
:::
