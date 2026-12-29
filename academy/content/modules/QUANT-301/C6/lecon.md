## Un jour impossible {#S1}

:::presentation
La formule de Black-Scholes est exacte dans un monde imaginaire. Ce chapitre fait la liste des différences entre ce monde et le nôtre. Pour chacune, tu apprends ce qu'elle change au prix et à la couverture.
:::

:::finance faits="dow_jones_1987_10_19_pct"
Le 19 octobre 1987, l'indice américain Dow Jones a perdu 22,6 % en une seule séance.
:::

:::objectifs
- Énoncer les hypothèses du modèle et un fait qui contredit chacune.
- Mesurer l'effet d'un saut sur le prix d'une option.
- Mesurer l'effet d'une volatilité incertaine.
- Estimer l'erreur et le coût d'une couverture réelle.
:::

## Ce que le modèle suppose {#S2}

:::definition id=def-hypotheses titre="Les hypothèses de Black-Scholes"
1. Le cours bouge sans saut, et le logarithme de ses variations suit une loi normale.
2. La volatilité est constante et connue.
3. On ajuste la copie sans arrêt, sans frais, et on peut vendre à découvert.
4. Le taux sans risque est constant ; on prête et on emprunte à ce taux.
5. L'action ne verse pas de dividende, ou un dividende connu.
:::

| Hypothèse | Ce que l'on observe |
|---|---|
| Pas de saut | Des cours qui ouvrent loin de la veille, des krachs |
| Volatilité constante | Le sourire, des périodes calmes puis agitées |
| Couverture gratuite et continue | Des commissions, des marchés fermés la nuit |
| Taux constant | Des taux qui changent selon la date et l'emprunteur |

:::point id=P1 type=nombre reponse="4"
Une action a une volatilité de 32 % par an. Elle perd 8 % en un jour. Combien d'écarts-types quotidiens, avec 256 séances ?
:::

## Quand le cours saute {#S3}

:::propriete id=prop-sauts titre="Effet des sauts"
Le prix reste une moyenne risque-neutre actualisée, avec des cas de saut en plus. Les options loin de la monnaie valent alors plus que ne le dit la formule. Des sauts vers le bas relèvent la volatilité implicite des prix d'exercice bas. La copie exacte n'existe plus : le marché est incomplet.
:::

:::point id=P2 type=nombre reponse="1" unite="€"
Taux nul. Un put de prix d'exercice 80 € ne gagne que si l'action saute à 55 €, avec une probabilité risque-neutre de 0,04. Que vaut-il ?
:::

## Quand la volatilité change {#S4}

:::propriete id=prop-variable titre="Effet d'une volatilité incertaine"
Si la volatilité est tirée au hasard, indépendamment du cours, le prix est la **moyenne** des prix de Black-Scholes. À la monnaie, le prix est presque une droite en fonction de $\sigma$ : peu d'effet. Loin de la monnaie, la courbe est creusée vers le haut : le prix monte. On retrouve un sourire.
:::

:::exemple titre="Un call de prix d'exercice 140 €"
Action à 100 €, un an, taux nul. La volatilité sera de 10 % ou de 30 %, à pile ou face.

--- solution ---

La formule donne 0,00 € et 2,32 €. Le prix est donc de 1,16 €. Avec la volatilité moyenne de 20 %, on aurait trouvé 0,45 €, soit bien moins de la moitié.
:::

:::point id=P3 type=nombre reponse="1.3" unite="€"
Avec une probabilité de 0,25, une option vaudra 4 €. Sinon, elle vaudra 0,40 €. Quel est son prix, à taux nul ?
:::

## Se couvrir pour de vrai {#S5}

:::propriete id=prop-frais titre="Erreur et frais de couverture"
Avec $n$ ajustements réguliers, l'erreur de couverture diminue comme $\frac{1}{\sqrt{n}}$, tandis que les frais augmentent avec $n$. Le vendeur couvert gagne, en moyenne, si la volatilité réalisée est plus basse que celle à laquelle il a vendu.
:::

:::point id=P4 type=nombre reponse="0.5" unite="€"
Une erreur-type de 2 €. Tu ajustes 16 fois plus souvent. Combien vaut-elle environ ?
:::

## Comme un quant {#S6}

:::python
```python
import random, math
from statistics import NormalDist
N = NormalDist().cdf
def d1(s, k, v, t):
    e = v * math.sqrt(t)
    return math.log(s / k) / e + e / 2
def erreur(n, v, prime):
    s, k, h = 100, 100, 1 / n
    a = N(d1(s, k, v, 1))
    c = prime - a * s
    for i in range(1, n):
        z = random.gauss(0, 1)
        x = v * math.sqrt(h) * z
        s *= math.exp(x - v * v * h / 2)
        b = N(d1(s, k, v, 1 - i * h))
        c -= (b - a) * s
        a = b
    return c + a * s - max(s - k, 0)
random.seed(1)
for n in (4, 16, 64):
    e = [erreur(n, 0.2, 7.97) for i in range(2000)]
    m = sum(e) / 2000
    q = sum((x - m) ** 2 for x in e)
    print(n, round(math.sqrt(q / 2000), 2))
```
:::

**Ton tour.** Lance ce programme. L'erreur est-elle bien divisée par deux quand le nombre d'ajustements est multiplié par quatre ? Ajoute ensuite une commission à chaque ajustement.

## Récapitulatif {#S7}

:::resume
- Le modèle suppose : pas de saut, volatilité constante, couverture gratuite.
- Sauts : les options lointaines valent plus, la copie exacte disparaît.
- Volatilité incertaine : moyenne des prix, donc un sourire.
- Couverture réelle : erreur en $1/\sqrt{n}$, frais qui montent avec $n$.
:::

:::references
- [hull-options] couvre : les hypothèses du modèle, les sauts et la volatilité stochastique ; ouvrage non vérifié en ligne.
- [fed-histoire-1987] couvre : la chute du 19 octobre 1987 ; en anglais.
:::
