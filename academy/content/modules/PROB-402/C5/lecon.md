## La pièce sans fenêtre {#S1}

:::presentation
Le marché est-il calme ou agité ? Personne ne l'affiche. On voit seulement des rendements, plus ou moins grands. Ce chapitre montre comment deviner un état caché, jour après jour, et comment ne pas se mentir en testant une stratégie.
:::

:::objectifs
- Séparer l'état caché et l'observation.
- Comparer la vraisemblance d'un jour dans deux régimes.
- Mettre à jour la probabilité du régime.
- Distinguer filtrer, lisser et prédire.
:::

## Ce qu'on voit, ce qu'on devine {#S2}

:::definition id=def-hmm titre="Chaîne de Markov cachée"
- Un état caché suit une chaîne de Markov, avec sa matrice de transition.
- Chaque jour, on voit une observation dont la loi ne dépend que de l'état du jour : c'est la **loi d'émission**.
:::

:::point id=P1 type=nombre reponse="0.22" forme=probabilite
Le marché est agité avec probabilité 0,3. Il bouge beaucoup avec probabilité 0,5 s'il est agité, 0,1 s'il est calme. Probabilité d'une grosse variation ?
:::

## Quelle courbe explique ce jour ? {#S3}

:::definition id=def-vraisemblance titre="Vraisemblance"
La hauteur de la loi d'émission au point observé. Pour un rendement $x$, une moyenne nulle et un écart-type $\sigma$, elle est proportionnelle à :

$$\frac{1}{\sigma} \, e^{-x^2 / (2 \sigma^2)}$$

Près de 0, le régime calme gagne. Loin de 0, le régime agité gagne.
:::

:::point id=P2 type=nombre reponse="4"
Deux courbes en cloche centrées sur 0, d'écarts-types 2 % et 8 %. Au centre, combien de fois la première est-elle plus haute que la seconde ?
:::

## Le filtre {#S4}

:::propriete id=met-filtre titre="L'algorithme forward, jour après jour"
On note $p$ la probabilité d'être agité hier soir, $a$ celle de rester agité, $b$ celle de le devenir, $u$ et $v$ les vraisemblances du jour.
- **Prédire** : $q = p a + (1 - p) b$.
- **Corriger** : $p' = \dfrac{q u}{q u + (1 - q) v}$.
:::

:::demonstration de=met-filtre
La prévision est un pas de matrice de transition. La correction est la règle de Bayes : la probabilité d'un régime, sachant l'observation, est proportionnelle à sa probabilité avant, multipliée par sa vraisemblance. On divise par le total pour que les deux fassent 1.
:::

```python
def filtre(p, a, b, jours):
    for u, v in jours:
        q = p * a + (1 - p) * b
        x = q * u
        p = x / (x + (1 - q) * v)
    return p

jours = [(0.4, 0.1), (0.6, 0.9)]
p = filtre(0.25, 0.5, 0.1, jours)
print(round(p, 3))
```

:::point id=P3 type=nombre reponse="0.75" forme=probabilite
Avant de regarder, probabilité d'être agité : 0,5. Vraisemblance du jour : 0,6 si agité, 0,2 si calme. Probabilité d'être agité, après avoir regardé ?
:::

## S'en servir honnêtement {#S5}

:::definition id=def-trois titre="Filtrer, lisser, prédire"
- **Filtrer** : le régime d'aujourd'hui, avec les données jusqu'à aujourd'hui.
- **Lisser** : un régime passé, avec des données postérieures.
- **Prédire** : un régime futur.
:::

:::attention
Un test de stratégie qui utilise des régimes lissés voit le futur. On ne teste qu'avec des probabilités filtrées, et des réglages estimés avant la période de test.
:::

:::point id=P4 type=nombre reponse="0.39" forme=probabilite
Ce soir, probabilité d'être agité : 0,4. Un marché agité le reste avec probabilité 0,9, un calme le devient avec probabilité 0,05. Probabilité d'être agité demain ?
:::

## Comme un quant {#S6}

:::exemple titre="Combien de jours pour être convaincu ?"
Au départ, « agité » est 27 fois moins probable que « calme ». Chaque jour est 3 fois plus plausible en régime agité, et le régime ne change pas. Combien de jours pour arriver à égalité ?

--- solution ---

$3 \times 3 \times 3 = 27$ : trois jours. Un filtre réagit donc toujours avec un peu de retard.
:::

## Récapitulatif {#S7}

:::resume
- Le régime est caché, le rendement est observé.
- Vraisemblance : la hauteur de la courbe au point observé.
- Prédire avec la matrice, puis corriger avec l'indice.
- Diviser par le total des poids.
- Tester avec du filtré, jamais avec du lissé.
:::

:::references
- [mit-16-410] couvre : chaînes de Markov cachées et algorithme forward ; extraits lus, diapositives non ouvertes.
- [mit-6-041] couvre : chaînes de Markov et règle de Bayes.
- [python-tutoriel-fr] couvre : les boucles et les listes du programme.
:::
