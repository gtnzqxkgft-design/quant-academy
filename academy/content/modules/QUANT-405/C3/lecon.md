## Un score, trois réponses {#S1}

:::presentation
Tu as une paire et un ratio. Ce chapitre écrit la règle : quand entrer, quand sortir, quand admettre une erreur, et avec quelle taille. Le tout dans un programme qui ne connaît jamais l'avenir.
:::

:::objectifs
- Calculer un score avec les jours passés seulement.
- Programmer une règle qui se souvient de sa position.
- Fixer un arrêt de perte et une durée maximale.
- Choisir une taille à partir de la perte acceptée.
:::

:::attention
Les scores et les gains de ce chapitre sont inventés. Une règle claire ne garantit aucun gain.
:::

## Noter sans tricher {#S2}

:::definition id=def-score titre="Score sans avenir"
$z_t = \dfrac{e_t - m_t}{s_t}$, où $m_t$ et $s_t$ sont la moyenne et l'écart type des $n$ jours **avant** $t$. Le jour $t$ ne fait pas partie de sa propre fenêtre.
:::

:::point id=P1 type=nombre reponse="-1.5"
Écart : 34 €. Moyenne passée : 40 €. Écart type : 4 €. Score ?
:::

## Dedans ou dehors {#S3}

:::definition id=def-regle titre="Règle à deux seuils"
- Dehors : on entre si $\lvert z \rvert$ dépasse le seuil d'entrée. Score positif, on vend l'écart ; négatif, on l'achète.
- Dedans : on garde jusqu'à ce que le score atteigne zéro.
:::

:::python
```python
import random
import matplotlib.pyplot as plt

g = random.Random(2)
e, z = 0, []
for _ in range(120):
    e = 0.9 * e + g.gauss(0, 0.5)
    z.append(e)

p, pos = 0, []
for v in z:
    if p == 0 and abs(v) > 1.5:
        p = -1 if v > 0 else 1
    elif p * v >= 0:
        p = 0
    pos.append(p)

plt.plot(z, label='score')
plt.plot(pos, label='position')
plt.axhline(0)
plt.legend()
plt.xlabel('jour')
plt.show()
```
:::

La position reste ouverte bien après que le score est repassé sous le seuil d'entrée. Change 1,5 en 0,5 : compte les opérations.

:::point id=P2 type=nombre reponse="1000" unite=€
100 unités vendues au score 2,5, rachetées à 0. Un écart type vaut 4 €. Gain avant frais, en € ?
:::

## Trois portes de sortie {#S4}

:::propriete id=prop-minimum titre="Réussites nécessaires"
Avec un gain $G$ par réussite et une perte $L$ par arrêt, la règle ne perd rien en moyenne si la part de réussites atteint $\dfrac{L}{G + L}$.
:::

:::demonstration de=prop-minimum
Avec une part $p$ de réussites, le résultat moyen vaut $p\,G - (1 - p)\,L$. Il est nul quand $p\,(G + L) = L$.
:::

La **durée maximale** se compte en demi-vies : après trois demi-vies, il ne devrait rester qu'un huitième de l'écart.

:::point id=P3 type=nombre reponse="50" unite=%
Entrée à 2, sortie à 0, arrêt à 4. Quel pourcentage de réussites pour ne rien perdre, sans frais ?
:::

## La bonne taille {#S5}

:::methode titre="Une taille à partir de la perte"
1. Choisis la perte acceptée, en euros.
2. Calcule la perte par unité : écarts types entre l'entrée et l'arrêt, fois la valeur d'un écart type.
3. Divise, et arrondis vers le bas.
4. Ne dépasse jamais une taille maximale fixée d'avance.
:::

:::point id=P4 type=nombre reponse="200"
Perte acceptée : 1 200 €. Entrée à 2, arrêt à 4. Un écart type vaut 3 €. Combien d'unités ?
:::

## Comme un quant {#S6}

:::exemple titre="« Décrivez votre règle en trente secondes. »"
Une question d'entretien.

--- solution ---

Score sur soixante jours passés. J'entre à 2, je sors à 0. Arrêt à 4, puis j'attends un retour à zéro avant de rejouer cette paire. Durée maximale : trois demi-vies. La taille est fixée pour qu'un arrêt coûte 0,2 % du fonds, avec un plafond. Avec 1,8 ou 2,2, les résultats se ressemblent.
:::

## Récapitulatif {#S7}

:::resume
- Le score du jour se mesure avec les jours d'avant.
- Une règle dépend du score et de la position.
- Trois sorties : retour, arrêt, temps.
- Taille : perte acceptée, divisée par la perte à l'arrêt.
:::

:::references
- [gatev-2006] couvre : ouvrir une paire quand l'écart dépasse deux écarts types ; article non ouvert, en anglais.
- [avellaneda-lee-2010] couvre : scores et seuils d'entrée et de sortie ; article non ouvert, en anglais.
- [pandas-10-minutes] couvre : décalage et fenêtres glissantes ; en anglais.
:::
