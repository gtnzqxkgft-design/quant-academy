## Une seconde pour douter {#S1}

:::presentation
Un entretien de trading commence souvent par du calcul mental. Ce n'est pas un don : ce sont quelques raccourcis, un réflexe de contrôle et une façon de gérer le temps. Dix minutes par jour suffisent pour progresser.
:::

:::objectifs
- Multiplier vite en passant par un nombre facile.
- Découper et retourner un pourcentage.
- Repérer une réponse impossible en une seconde.
- Décider quand répondre et quand passer.
:::

## Des nombres qui s'arrangent {#S2}

:::propriete id=prop-voisins titre="L'astuce des voisins"
$(m - d)(m + d) = m^2 - d^2$. Le produit de deux nombres placés de part et d'autre de $m$ vaut le carré du milieu, moins le carré de l'écart.
:::

:::demonstration de=prop-voisins
On développe : $(m - d)(m + d) = m^2 + md - dm - d^2$. Les deux termes du milieu s'annulent. Il reste $m^2 - d^2$.
:::

:::point id=P1 type=nombre reponse="1596"
De tête : $38 \times 42$ ?
:::

## Retourner les pourcentages {#S3}

:::methode titre="Trois façons d'attaquer un pourcentage"
1. Retourner : 18 % de 50, c'est 50 % de 18.
2. Découper : 17,5 %, c'est 10 %, 5 % et 2,5 %.
3. Reconnaître une fraction : 12,5 %, c'est un huitième.
:::

:::point id=P2 type=nombre reponse="9"
De tête : 18 % de 50 ?
:::

## Un coup d'œil {#S4}

:::propriete id=prop-racine titre="Racine d'un voisin"
Si $e$ est petit devant $c^2$, alors $\sqrt{c^2 + e}$ vaut à peu près $c + \frac{e}{2c}$.
:::

:::demonstration de=prop-racine
On met la réponse proposée au carré : $\left(c + \frac{e}{2c}\right)^2 = c^2 + e + \frac{e^2}{4c^2}$. On retrouve $c^2 + e$, plus un terme très petit quand $e$ est petit devant $c^2$. L'approximation est donc toujours un peu trop grande.
:::

:::point id=P3 type=nombre reponse="4000"
Estime $79 \times 52$ en arrondissant à la dizaine.
:::

## Contre la montre {#S5}

:::definition id=def-seance titre="Une séance utile"
1. Une série chronométrée.
2. Le type de calcul qui coûte le plus.
3. Une astuce pour ce type.
4. Une nouvelle série chronométrée.
5. La comparaison des deux scores.
:::

Voici une machine à exercices. Lance-la, cache les réponses avec la main, et chronomètre-toi :

:::python
```python
import random

h = random.Random(1)
t = []
for i in range(6):
    m = h.choice([20, 30, 40, 50])
    d = h.randint(1, 4)
    t.append((m - d, m + d))
for a, b in t:
    print(a, 'x', b, '= ?')
print()
print('Réponses')
for a, b in t:
    print(a * b)
```
:::

Change le nombre dans `Random(1)` pour obtenir une nouvelle série. Quand tu fais les six en moins de 30 secondes sans erreur, remplace `[20, 30, 40, 50]` par des nombres plus grands.

:::point id=P4 type=nombre reponse="0.5"
Barème +1 / −1. Tu es sûr à 75 %. Points en moyenne si tu réponds ?
:::

## Comme en entretien {#S6}

:::exemple titre="« 17 fois 23 ? »"
L'intervieweur attend, sans rien dire.

--- solution ---

« Autour de 20 : 400 moins 9, donc 391. Je vérifie : 7 fois 3 finit par 1, et c'est un peu moins que 400. C'est bon. » Cinq secondes, et l'on a entendu la méthode, la réponse et le contrôle. Si le nombre avait été faux, l'intervieweur aurait su exactement où t'aider.
:::

## Récapitulatif {#S7}

:::resume
- Chercher un voisin facile avant de calculer.
- $a$ % de $b$, c'est $b$ % de $a$.
- Taille, puis dernier chiffre : deux gestes de contrôle.
- Répondre quand la moyenne des points est positive, sinon passer.
:::

:::references
- [jane-street-guide] couvre : style des questions posées à voix haute ; guide non relu en détail, en anglais.
- [python-tutoriel-fr] couvre : boucles et tirages utilisés dans le programme.
:::
