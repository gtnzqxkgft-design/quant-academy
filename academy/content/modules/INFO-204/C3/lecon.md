## Plus haut, plus bas {#S1}

:::presentation
Le taux d'une obligation à dix coupons n'a pas de formule. La volatilité que suppose le prix d'une option non plus. On les trouve en cherchant, comme dans le jeu « plus haut, plus bas ». SciPy joue très vite, à condition de lui poser la question sous la bonne forme et de vérifier sa réponse. Les prix sont inventés.
:::

:::objectifs
- Encadrer une solution et la trouver avec `brentq`.
- Transformer une question de finance en recherche de zéro.
- Trouver un minimum, avec ou sans limites.
- Contrôler ce que rend un solveur.
:::

## Encadrer une solution {#S2}

:::propriete id=prop-signe titre="Le changement de signe"
Si $f$ est continue sur l'intervalle de $a$ à $b$, et si $f(a)$ et $f(b)$ sont de signes opposés, alors $f$ s'annule au moins une fois entre $a$ et $b$.
:::

:::demonstration de=prop-signe
Coupe l'intervalle en deux. Si $f$ s'annule au milieu, c'est fini. Sinon, l'une des deux moitiés a encore des signes opposés à ses bouts : garde-la, et recommence. Les bouts gauches ne reculent jamais, les bouts droits n'avancent jamais, et leur écart est divisé par deux à chaque coupe. Les deux suites tendent donc vers un même point $c$. Comme $f$ est continue, $f(c)$ est la limite de nombres d'un signe, et aussi la limite de nombres du signe opposé. Il ne reste que $f(c) = 0$.
:::

:::attention
« Au moins une fois » ne veut pas dire « une seule fois ».
:::

:::point id=P1 type=nombre reponse="1.25"
Un intervalle de largeur 20 est coupé en deux quatre fois. Quelle largeur reste-t-il ?
:::

## Ramener à zéro {#S3}

:::methode titre="Du problème au solveur"
1. **Nomme l'inconnue** : un taux, une volatilité, une durée.
2. **Écris l'écart** : ce que ton calcul donne, moins ce que tu veux.
3. **Affiche l'écart aux deux bouts** : les signes doivent être opposés.
4. **Cherche** avec `brentq(ecart, a, b)`.
5. **Remets la réponse** dans la formule.
:::

Une obligation verse 4 € par an pendant cinq ans, puis rend 100 €. Elle vaut 96 €. Voici trois façons de trouver son taux, puis la même idée pour une option.

:::python
```python
from math import log
from scipy.optimize import brentq, newton
from scipy.stats import norm

appels = 0

def ecart(r):
    global appels
    appels += 1
    coupons = sum(4 / (1 + r) ** k for k in range(1, 6))
    return coupons + 100 / (1 + r) ** 5 - 96

def coupe(f, a, b):
    while b - a > 1e-10:
        m = (a + b) / 2
        a, b = (a, m) if f(a) * f(m) <= 0 else (m, b)
    return a

for nom, cherche in (('couper en deux', lambda: coupe(ecart, 0, 1)),
                     ('brentq', lambda: brentq(ecart, 0, 1)),
                     ('newton', lambda: newton(ecart, 0.04))):
    appels = 0
    r = cherche()
    print(f'{nom:15s} {100 * r:.6f} %   {appels} appels')

def option(v, action=100, exercice=100):
    d = (log(action / exercice) + v * v / 2) / v      # un an, taux nul
    return action * norm.cdf(d) - exercice * norm.cdf(d - v)

print()
for marche in (4, 8, 16):
    v = brentq(lambda v: option(v) - marche, 0.001, 3)
    print(f'option à {marche:2d} € : volatilité {100 * v:.1f} %')
try:
    brentq(lambda v: option(v) - 120, 0.001, 3)
except ValueError as erreur:
    print('option à 120 € :', erreur)
```
:::

Les trois méthodes tombent sur le même taux. Couper en deux demande 34 coupes, à deux appels chacune. `brentq` y arrive en neuf appels, parce qu'il trace des droites et des courbes au lieu de couper bêtement au milieu. Newton fait encore mieux ici, car le départ de 4 % est tout près de la réponse.

Pour l'option, la fonction change, et rien d'autre. La dernière ligne montre un prix impossible : une option d'achat ne peut pas valoir plus que l'action. Aucun des deux bouts n'encadre 120 €, et SciPy le dit.

:::point id=P2 type=nombre reponse="10"
300 € deviennent 363 € en deux ans, au même taux chaque année. Quel est ce taux, en % ?
:::

## Chercher le plus bas {#S4}

:::definition id=def-min titre="Minimum local, minimum global"
Un point est un minimum local si aucun point voisin n'est plus bas. C'est un minimum global si aucun point, voisin ou non, n'est plus bas.
:::

:::point id=P3 type=nombre reponse="0.2"
Un risque vaut $5x^2 - 2x + 3$ pour une part $x$. Quelle part le rend le plus petit ?
:::

## Vérifier le solveur {#S5}

:::methode titre="Quatre contrôles"
1. **`r.success`** : le calcul s'est-il terminé ?
2. **La réponse, remise dans la formule** : l'écart est-il presque nul ?
3. **D'autres départs** : tombe-t-on sur le même point ?
4. **Un cas connu** : retrouve-t-on la réponse que l'on sait déjà ?
:::

:::point id=P4 type=nombre reponse="-0.04"
On cherche $x^2 = 2$, et un programme rend 1,4. Combien vaut $x^2 - 2$ ?
:::

## Comme un quant {#S6}

:::exemple titre="« Dix mille volatilités, chaque soir »"
Chaque soir, un programme calcule la volatilité implicite de dix mille options. Parfois, il s'arrête au milieu de la nuit. Que proposes-tu ?

--- solution ---

« Je garderais `brentq`, entre une volatilité presque nulle et 300 %. Il est un peu plus lent que Newton, mais il ne s'enfuit pas.

Il s'arrête quand aucun des deux bouts n'encadre le prix. Cela arrive avec un prix périmé, ou plus bas que ce que l'option vaut déjà. Je testerais donc les deux bouts d'abord. Si les signes sont les mêmes, je note l'option dans une liste, avec son prix, et je passe à la suivante.

Le matin, je regarde la liste. Trois options, c'est normal. Trois cents, c'est que le fichier de prix a un problème. »
:::

## Récapitulatif {#S7}

:::resume
- Deux bouts de signes opposés encadrent une solution.
- L'écart : ce que l'on a, moins ce que l'on veut.
- Maximiser, c'est minimiser l'opposé.
- `r.success`, puis la réponse remise dans la formule.
- Plusieurs départs, quand il y a plusieurs creux.
:::

:::references
- [mit-6-100l] couvre : la recherche par dichotomie et la méthode de Newton, programmées en Python. En anglais.
:::
