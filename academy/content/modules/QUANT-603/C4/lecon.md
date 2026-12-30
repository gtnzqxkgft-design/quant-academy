## Deux courbes, un seul modèle {#S1}

:::presentation
Chaque soir, tu veux savoir dans quel régime tu es. Le filtre répond avec ce qui est connu ce soir. Le lissage répond mieux, mais trop tard. Confondre les deux donne des tests magnifiques et faux.
:::

:::objectifs
- Faire vieillir une probabilité d'une nuit.
- La corriger avec le rendement du jour, et programmer le filtre.
- Distinguer probabilité filtrée, lissée et prévue.
- Repérer un biais d'anticipation, et le mesurer.
:::

## La nuit {#S2}

:::definition id=def-nuit titre="L'étape de la nuit"
Si $p$ est la chance d'être agité ce soir, celle de demain matin vaut $p \times p_a + (1 - p)(1 - p_c)$, avec $p_a$ et $p_c$ les chances de rester agité et de rester calme.
:::

:::point id=P1 type=nombre reponse="42" unite=%
Ce soir : 40 % agité. Rester agité : 90 %. S'agiter : 10 %. Demain matin, en % ?
:::

## Le soir {#S3}

:::definition id=def-filtre titre="Le filtre de Hamilton"
1. Reprendre la probabilité d'hier soir.
2. La faire vieillir d'une nuit.
3. Multiplier chaque régime par la densité du rendement du jour.
4. Diviser par le total.
:::

:::propriete id=prop-filtre titre="La correction"
Si $m$ est la probabilité du matin, et $d_a$, $d_c$ les densités du jour en régime agité et calme, la probabilité du soir vaut $\frac{m \, d_a}{m \, d_a + (1 - m) \, d_c}$.
:::

:::demonstration de=prop-filtre
C'est la formule de Bayes. La chance d'être agité **et** de voir ce rendement est proportionnelle à $m \times d_a$. Celle d'être calme et de le voir, à $(1 - m) \times d_c$. Sachant que ce rendement est arrivé, on garde la part du premier dans le total. Le passé n'intervient qu'à travers $m$ : c'est la propriété de Markov.
:::

:::point id=P2 type=nombre reponse="75" unite=%
Ce matin : 50 %. Densités du jour : 0,1 en régime calme, 0,3 en régime agité. Ce soir, en % ?
:::

## Relire avec la suite {#S4}

:::definition id=def-lisse titre="Filtrée, lissée, prévue"
- Filtrée : le régime d'un jour, avec les données jusqu'à ce jour.
- Lissée : le régime d'un jour, avec toutes les données, avant et après.
- Prévue : le régime de demain, avec les données d'aujourd'hui.
:::

:::point id=P3 type=nombre reponse="60" unite=%
Mardi soir : 20 % agité. La suite est 6 fois plus probable si mardi était agité. Probabilité lissée, en % ?
:::

## Le modèle qui savait tout {#S5}

:::definition id=def-biais titre="Biais d'anticipation"
L'erreur d'un test qui utilise, sans le dire, une information connue plus tard. Elle rend presque toujours le résultat trop beau.
:::

Un marché fabriqué, un seul modèle, deux façons de l'utiliser :

:::python
```python
import numpy as np

g = np.random.default_rng(7)
A = np.array([[.98, .02], [.06, .94]])
e, t = 0, []
for i in range(2500):
    e = int(g.random() > A[e, 0])
    t.append(e)
s = np.array([0.6, 2.0])
r = g.normal([[.08, -.15][k] for k in t], s[t])
D = np.exp(-r[:, None]**2/2/s**2) / s
p, f = np.array([.75, .25]), []
for d in D:
    p = p @ A * d
    p = p / p.sum()
    f.append(p)
b, l = np.ones(2), []
for p, d in zip(f[::-1], D[::-1]):
    l.append(p[1]*b[1] / (p*b).sum())
    b = A @ (d * b)
    b = b / b.sum()
l = np.array(l[::-1])
f = np.array(f)[:, 1]
print('indice  ', round(r.sum()))
print('filtrée ', round(r[1:][f[:-1] < .5].sum()))
print('lissée  ', round(r[l < .5].sum()))
```
:::

L'indice finit à −6 points, la version filtrée à 109, la version lissée à 158. Même modèle, mêmes rendements : 49 points viennent de la suite.

Change la graine. L'écart varie, et avec la graine 9 la filtrée passe même devant : sur un seul marché, le hasard brouille la comparaison. Note aussi que ce programme connaît la vraie recette et ne paie aucuns frais. Un vrai marché est moins généreux.

:::point id=P4 type=nombre reponse="12"
Gain annuel : 19 % avec les lissées, 7 % avec les filtrées. Points dus à la triche ?
:::

## Comme un quant {#S6}

:::exemple titre="« Pourquoi vos résultats réels sont-ils moins bons ? »"
Une question posée à un quant dont la stratégie de régime déçoit.

--- solution ---

Je reprends la chaîne à l'envers. Les probabilités du test étaient-elles filtrées, ou lissées ? Beaucoup de logiciels affichent les lissées par défaut. Les réglages du modèle ont-ils été estimés avec toute la période ? Les ordres partaient-ils le lendemain du signal ? Si tout est honnête, il reste le hasard et les frais. Le plus souvent, l'erreur est dans les trois premières questions.
:::

## Récapitulatif {#S7}

:::resume
- La nuit : la certitude vieillit vers la moyenne.
- Le soir : chaque régime pèse ce qu'il explique.
- Filtrée pour agir, lissée pour raconter.
- Un indicateur honnête ne change jamais ses valeurs passées.
:::

:::references
- [mit-6-041] couvre : formule de Bayes et chaînes de Markov ; en anglais.
- [mit-16-410] couvre : chaînes cachées et algorithme avant ; en anglais.
- [numpy-debutants] couvre : tableaux et tirages utilisés dans le programme ; en anglais.
:::
