## Une courbe pour ce soir {#S1}

:::presentation
Une équation différentielle ne donne pas la courbe, mais elle sait noter une courbe. Tu apprends à transformer cette note en perte, à voir quand un terme écrase l'autre, puis à comparer le réseau avec un calcul classique.
:::

:::objectifs
- Calculer le résidu d'une courbe.
- Écrire la perte d'une équation différentielle simple.
- Repérer un déséquilibre entre la loi et le départ.
- Comparer avec le schéma d'Euler, à précision égale.
:::

## Ce qui reste à gauche {#S2}

:::definition id=def-residu titre="Le résidu"
On écrit l'équation avec zéro à droite. Ce que donne le côté gauche pour une courbe proposée est son **résidu**. Pour $y' = -y$, c'est $y'(t) + y(t)$. Il est nul à chaque instant si la courbe suit la loi, et seulement dans ce cas.
:::

Pour un réseau, $y'$ est la dérivée de la sortie par rapport à l'entrée $t$. Les poids ne bougent pas pendant ce calcul.

:::point id=P1 type=nombre reponse="0.2"
Loi : $y' = -y$. Courbe : $y = 1 - 0{,}4\,t$. Combien vaut son résidu en $t = 1$ ?
:::

## Une perte sans mesures {#S3}

:::definition id=def-perte titre="La perte d'une équation"
Pour $y' = -y$ avec $y(0) = 1$, on choisit des instants de contrôle $t_1, \dots, t_n$. La perte vaut $\lambda \times \frac{1}{n}\sum_i \big(y'(t_i) + y(t_i)\big)^2 + \big(y(0) - 1\big)^2$. Le nombre $\lambda$ est le poids de la loi. Un réseau entraîné ainsi est dit **informé par la physique**.
:::

:::propriete id=prop-borne titre="D'un petit résidu à une petite erreur"
Loi : $y' = -y$. Si le départ est juste et si le résidu reste entre $-\varepsilon$ et $\varepsilon$ à **chaque** instant, alors l'écart avec la vraie courbe ne dépasse pas $\varepsilon$.
:::

:::demonstration de=prop-borne
Soit $e$ l'écart avec la vraie courbe, et $\rho$ le résidu. La vraie courbe a un résidu nul, donc $e' + e = \rho$, avec $e(0) = 0$. On multiplie par $e^t$ (l'exponentielle) : la dérivée de $e^t \times e(t)$ vaut $e^t \rho(t)$. En additionnant de $0$ à $t$, la taille de $e^t \times e(t)$ ne dépasse pas $\varepsilon\,(e^t - 1)$. On divise par $e^t$ : la taille de l'écart ne dépasse pas $\varepsilon\,(1 - e^{-t})$, donc pas $\varepsilon$.
:::

:::attention
Cette borne dépend de la loi. Pour $y' = y$, le même calcul donne $\varepsilon\,(e^t - 1)$ : en $t = 5$, l'erreur peut atteindre environ 147 fois le résidu. Et la borne demande un petit résidu partout, alors que la perte ne regarde que quelques instants.
:::

:::point id=P2 type=nombre reponse="0.35"
Résidus : 0,6 et −0,4. Raté au départ : 0,3. La perte est la moyenne des carrés des résidus, plus le carré du raté. Combien vaut-elle ?
:::

## Quand un terme écrase l'autre {#S4}

:::propriete id=prop-poids titre="Un modèle trop simple obéit au terme lourd"
Un modèle constant $c$, avec la perte $\lambda c^2 + (c - 1)^2$, a son minimum en $c = \frac{1}{1 + \lambda}$.
:::

:::demonstration de=prop-poids
La dérivée vaut $2\lambda c + 2(c - 1)$. Elle est nulle quand $(1 + \lambda)\,c = 1$. La perte est une parabole tournée vers le haut : ce point est bien un minimum. Si $\lambda$ grandit, $c$ glisse vers zéro, et le départ est oublié.
:::

Un modèle capable de rendre la vraie courbe n'a pas ce défaut au minimum : les deux termes y sont nuls, quel que soit $\lambda$. Mais il faut encore y arriver. Un terme très lourd oblige à prendre un petit pas, et le terme léger n'avance presque plus.

:::methode titre="Avant d'accuser le réseau"
1. Affiche les deux termes de la perte séparément.
2. Impose le départ si tu peux : $y = 1 + t\,N(t)$, où $N$ est le réseau.
3. Calcule le résidu à des instants qui n'ont pas servi.
4. Commence par un cas facile, puis durcis-le peu à peu.
:::

Une étude de 2021, menée par Krishnapriyan et ses coauteurs, décrit de tels échecs sur des équations de convection (le transport), de réaction et de diffusion (l'étalement). Un problème à peine plus compliqué qu'un cas facile suffit parfois.

:::point id=P3 type=nombre reponse="0.4"
Un modèle constant $c$, avec la perte $1{,}5\,c^2 + (c - 1)^2$. Quel $c$ la rend la plus petite ?
:::

## Face au calcul classique {#S5}

Voici le même problème, $y' = -y$ de $t = 0$ à $t = 1$, par deux chemins. Le modèle est une petite parabole qui part de 1. Elle joue le rôle du réseau, avec deux réglages au lieu de milliers.

:::python
```python
import math

pts = [0, 0.5, 1]
a, b = 0, 0                    # y = 1 + a t + b t²
for tour in range(500):
    ga = gb = perte = 0
    for t in pts:
        da, db = 1 + t, 2 * t + t * t
        res = 1 + a * da + b * db
        ga += 2 * res * da / 3
        gb += 2 * res * db / 3
        perte += res ** 2 / 3
    a, b = a - 0.1 * ga, b - 0.1 * gb

y = 1
for i in range(10):            # Euler, dix pas
    y = y - 0.1 * y

print('perte  ', round(perte, 4))
print('modèle ', round(1 + a + b, 3))
print('Euler  ', round(y, 3))
print('vrai   ', round(math.exp(-1), 3))
```
:::

La perte finit à 0,0014. En $t = 1$, le modèle prédit 0,352 et Euler 0,349, pour une vraie valeur de 0,368. Les précisions se valent. L'effort, non : 500 corrections sur trois instants font 1 500 évaluations, contre dix pas.

Un bilan de 2024, signé Grossmann et ses coauteurs, oppose les réseaux informés par la physique aux éléments finis, une méthode classique qui découpe le domaine en petits morceaux. Sur les cas étudiés, il donne l'avantage à la méthode classique pour le temps de résolution et la précision. Une fois entraîné, le réseau répond parfois plus vite.

:::attention
Euler a aussi ses échecs. Pour $y' = -40y$ avec un pas de 0,1, chaque pas multiplie par $-3$ : la hauteur grandit en changeant de signe, alors que la vraie courbe s'éteint.
:::

:::point id=P4 type=nombre reponse="0.49"
Euler sur $y' = -y$, départ 1, pas de 0,3. Quelle hauteur après deux pas ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Remplaçons notre calcul par un réseau »"
Une équipe connaît sa loi et son départ. Elle veut remplacer son calcul classique par un réseau informé par la physique. Que lui dis-tu ?

--- solution ---

On raisonne en trois temps. Que manque-t-il au calcul actuel ? Si la loi et le départ sont connus, sans doute rien. Que compare-t-on ? Le temps total, entraînement compris, à précision égale, contre un calcul classique bien réglé. Comment saura-t-on que le réseau se trompe ? Par le résidu à des instants nouveaux, et par un cas dont on connaît la solution.

En deux phrases : « Pour une seule courbe et une loi connue, je garde le calcul classique. J'essaierais le réseau s'il manquait une constante et que nous avions des mesures, avec le calcul classique comme référence. »
:::

## Récapitulatif {#S7}

:::resume
- Le résidu note une courbe sans connaître la solution.
- La perte réunit la loi, à des instants choisis, et le départ.
- Une perte nulle aux instants de contrôle peut cacher une erreur entre eux.
- Un terme trop lourd fait oublier l'autre, ou bloque la descente.
- On compare à précision égale, entraînement compris.
:::

:::references
- [grossmann-2024] couvre : la comparaison avec les éléments finis, en temps et en précision. En anglais.
- [krishnapriyan-2021] couvre : des échecs d'apprentissage quand la physique est placée dans la perte. En anglais.
:::
