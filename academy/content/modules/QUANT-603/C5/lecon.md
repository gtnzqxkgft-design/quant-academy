## Freiner avant le virage {#S1}

:::presentation
Un signal de régime ne vaut rien tant qu'il ne change pas une décision. Ici, tu passes de la probabilité à la part investie, tu paies les frais, et tu compares honnêtement avec une règle qui ne sait rien.
:::

:::objectifs
- Transformer une probabilité de régime en part investie.
- Calculer les frais d'une règle et les réduire avec une bande.
- Comparer à une part fixe de même moyenne.
- Tester en avançant dans le temps, sans réutiliser les années jugées.
:::

## Combien investir ? {#S2}

:::definition id=def-dose titre="Cible de risque"
La part investie vaut le risque voulu divisé par le risque prévu, sans dépasser 100 %. Le risque prévu vient des deux régimes : $\sqrt{p \, \sigma_a^2 + (1 - p) \, \sigma_c^2}$, où $p$ est la chance d'être agité.
:::

:::attention
Cette formule suppose que les deux régimes ont la même moyenne. Sinon, il faut ajouter un terme. Sur un jour, il est très petit.
:::

:::point id=P1 type=nombre reponse="40" unite=%
Risque voulu : 6 % par an. Risque prévu : 15 %. Part à investir, en % ?
:::

## Chaque changement se paie {#S3}

:::definition id=def-rotation titre="Rotation et bande"
La **rotation** est la somme des changements de part, sans leur signe. Les frais lui sont proportionnels. Une **bande** ignore les écarts trop petits pour mériter un ordre.
:::

:::point id=P2 type=nombre reponse="1.2"
24 changements par an, à 0,05 point chacun. Coût annuel, en points ?
:::

## À armes égales {#S4}

:::propriete id=prop-apport titre="Apport du moment"
Le gain d'une règle, moins celui d'une part fixe égale à sa moyenne, mesure sa capacité à être investie au bon moment. Une part constante a un apport nul.
:::

:::demonstration de=prop-apport
Avec les parts $w_i$ et les rendements $r_i$, la règle gagne la somme des $w_i r_i$. La part fixe $m$, moyenne des $w_i$, gagne la somme des $m r_i$. La différence est la somme des $(w_i - m) r_i$. Si $w_i = m$ chaque jour, tous les termes sont nuls. Elle est positive quand les parts élevées tombent sur les bons jours.
:::

Un marché fabriqué, trois façons d'investir, 0,1 % de frais par changement complet :

:::python
```python
import numpy as np

g = np.random.default_rng(4)
A = np.array([[.98, .02], [.06, .94]])
s = np.array([0.6, 2.0])
e, t = 0, []
for i in range(2500):
    e = int(g.random() > A[e, 0])
    t.append(e)
u = np.array([.05, -.05])[t]
r = g.normal(u, s[t])
D = np.exp(-r[:, None]**2/2/s**2) / s
p, f = np.array([.75, .25]), []
for d in D:
    m = p @ A
    f.append(m[1])
    p = m * d / (m * d).sum()

def bilan(nom, w):
    c = np.abs(np.diff(w, prepend=w[0]))
    k = (w * r - 0.1 * c).cumsum()
    h = np.maximum.accumulate(k) - k
    print(nom, round(k[-1]), round(h.max()))

w = np.where(np.array(f) < .5, 1., 0.)
print('            gain chute')
bilan('100 %      ', np.ones(2500))
bilan('part fixe  ', 0*w + w.mean())
bilan('régimes    ', w)
```
:::

Sur ce marché, la règle chute le moins : 23 points, contre 27 pour la part fixe et 35 pour l'indice. Mais elle gagne aussi le moins.

Nous avons relancé le programme avec 100 graines. La règle chute moins que l'indice sur 96 marchés, et moins que la part fixe sur 88. Elle gagne plus que l'indice sur 51 marchés seulement. Ces marchés sont fabriqués avec la recette que le modèle connaît : dans la réalité, attends-toi à moins bien.

:::point id=P3 type=nombre reponse="15" unite=%
L'indice chute de 30 %. Tu y as mis la moitié de ton argent, le reste ne bouge pas. Ta chute, en % ?
:::

## Avancer sans tricher {#S5}

:::definition id=def-avancer titre="Test en avançant"
1. Estimer le modèle sur les années passées.
2. Figer les réglages.
3. Investir sur la période suivante.
4. Noter le résultat.
5. Avancer, et recommencer.
:::

:::point id=P4 type=nombre reponse="12"
18 ans de données, 6 ans pour apprendre, puis on juge une année à la fois. Combien d'années jugées ?
:::

## Comme un quant {#S6}

:::exemple titre="« Dois-je vous confier mon argent ? »"
Un client regarde ta règle : +7 % par an, contre +8 % pour l'indice.

--- solution ---

Je ne promets pas plus de gain. Je montre la pire chute, 18 % contre 40 %, et je la compare à une part fixe de même moyenne pour prouver que le signal compte. Je dis combien de règles j'ai essayées, sur quelles années j'ai jugé, et à partir de quelle perte j'arrête. S'il cherche le gain maximal et supporte 40 % de chute, l'indice lui convient mieux.
:::

## Récapitulatif {#S7}

:::resume
- La part suit le risque prévu, pas une opinion.
- On paie sur ce qui change : bande et patience.
- Adversaire : la part fixe de même moyenne.
- Juger sur la suite, une seule fois, en disant tous ses essais.
:::

:::references
- [mit-6-041] couvre : mélange de lois et variance ; en anglais.
- [numpy-debutants] couvre : tableaux et cumuls utilisés dans le programme ; en anglais.
- [pandas-10-minutes] couvre : différences et décalages sur des séries ; en anglais.
:::
