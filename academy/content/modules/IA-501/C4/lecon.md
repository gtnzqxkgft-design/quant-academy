## Deux tasses {#S1}

:::presentation
On sait rarement écrire la réponse idéale. On sait presque toujours dire laquelle de deux réponses est la meilleure. Tu apprends à transformer ces choix en nombres, puis en entraînement, et à voir quand le modèle apprend la mauvaise leçon.
:::

:::objectifs
- Passer d'une comparaison à une chance.
- Écrire la perte d'un choix, et lire sa pente.
- Expliquer l'optimisation directe des préférences.
- Repérer un modèle qui triche avec sa récompense.
:::

## Comparer deux réponses {#S2}

:::definition id=def-force titre="Score et chance"
Chaque réponse a un score $s$, et une force $e^s$. La chance que A soit préférée à B vaut $\frac{e^{s_A}}{e^{s_A} + e^{s_B}} = \frac{1}{1 + e^{-(s_A - s_B)}}$. Seule la différence des scores compte.
:::

:::point id=P1 type=nombre reponse="0.8" forme=probabilite
A a une force de 4, B une force de 1. Quelle est la chance que A soit préférée ?
:::

## Une perte tirée d'un choix {#S3}

:::propriete id=prop-pente titre="On apprend de la surprise"
Soit $p$ la chance donnée à la réponse préférée. La perte $-\ln p$ a pour pente $-(1 - p)$, par rapport à l'écart des scores.
:::

:::demonstration de=prop-pente
Avec $d = s_A - s_B$, on a $p = \frac{1}{1 + e^{-d}}$, donc $-\ln p = \ln(1 + e^{-d})$. Sa dérivée vaut $\frac{-e^{-d}}{1 + e^{-d}} = -(1 - p)$. Quand $p$ approche de $1$, la pente s'éteint : il n'y a plus rien à apprendre de cette paire.
:::

:::point id=P2 type=nombre reponse="0.8"
Le modèle donnait 0,6 de chance à A, et A gagne. On monte son score de 2 fois la surprise. De combien ?
:::

## Préférer directement {#S4}

:::propriete id=prop-direct titre="Les facteurs communs disparaissent"
Le modèle de départ donne à une réponse une chance proportionnelle à $q_0(x)$. On le corrige par un score : sa nouvelle chance est proportionnelle à $q_0(x)\,e^{s(x)}$. Alors, pour deux réponses A et B, le logarithme de la marge vaut $s(A) - s(B)$.
:::

:::demonstration de=prop-direct
La nouvelle chance de A vaut $q_0(A)\,e^{s(A)} / Z$, où $Z$ est la somme sur toutes les réponses possibles, impossible à calculer. A a donc été multipliée par $e^{s(A)} / Z$, et B par $e^{s(B)} / Z$. Dans le rapport, $Z$ se simplifie : il reste $e^{s(A) - s(B)}$. Voilà pourquoi on peut apprendre des préférences sans modèle de récompense séparé : la marge joue le rôle de l'écart des scores.
:::

:::point id=P3 type=nombre reponse="6"
Après l'ajustement, A est passée de 0,1 à 0,3, et B de 0,4 à 0,2. Quelle est la marge ?
:::

## Quand il triche {#S5}

Un modèle inventé a 500 réponses possibles. Chacune a une exactitude et une longueur, sans lien entre elles, et de moyenne nulle. Les juges aiment l'exactitude, et un peu trop la longueur. On apprend sur 400 paires.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
reponses = rng.normal(0, 1, (500, 2))              # exactitude, longueur
gout = np.array([1.0, 0.8])                        # ce que les juges récompensent vraiment

def chance(z):
    return 1 / (1 + np.exp(-z))

def comparer(n, meme_longueur):
    paires = rng.integers(0, 500, (40 * n, 2))
    D = reponses[paires[:, 0]] - reponses[paires[:, 1]]
    if meme_longueur:
        D = D[np.abs(D[:, 1]) < 0.15]
    D = D[:n]
    gagne = rng.random(len(D)) < chance(D @ gout)
    return np.where(gagne[:, None], D, -D)         # la préférée moins l'autre

for nom, meme in (('paires au hasard', False), ('paires de même longueur', True)):
    D, w = comparer(400, meme), np.zeros(2)        # w = 0 : le modèle de départ
    print(nom)
    for t in range(1, 301):
        w += 0.1 * D.T @ (1 - chance(D @ w)) / len(D)
        if t in (1, 30, 300):
            q = np.exp(reponses @ w)
            q /= q.sum()                           # ses réponses, après t pas
            e, l = q @ reponses
            perte = -np.log(chance(D @ w)).mean()
            print(f'   {t:3d} pas   perte {perte:.2f}   exactitude {e:5.2f}   longueur {l:5.2f}')
```
:::

La perte descend dans les deux cas. Avec des paires au hasard, l'exactitude monte à 0,90, mais la longueur monte aussi, à 0,71 : le modèle délaie, sans que personne l'ait demandé. Avec des paires de même longueur, la longueur reste à zéro, et l'exactitude monte à 0,68. Elle monte moins haut, car le modèle s'éloigne moins de son point de départ.

La perte, elle, ne te dit rien de tout cela. Elle est même plus basse dans le premier cas. Il faut mesurer la longueur à part pour la voir bouger.

:::point id=P4 type=nombre reponse="75" unite="%"
200 paires. Les juges ont choisi la plus longue 150 fois. Quelle part, en % ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Nos clients préfèrent la version B »"
72 % des juges l'ont choisie. Faut-il la mettre en service ?

--- solution ---

« Trois vérifications d'abord. Les juges étaient-ils d'accord entre eux ? À 72 %, je veux savoir si c'est un goût partagé ou du bruit. B est-elle plus longue ? Je refais le compte sur des paires de même longueur. Et surtout : B est-elle exacte ? Je la passe sur notre test, avec les documents. Si elle plaît plus et se trompe autant, je la mets en service pour une petite part des demandes. Si elle plaît plus et se trompe plus, c'est non. »
:::

## Récapitulatif {#S7}

:::resume
- Comparer est plus sûr que noter.
- Seul l'écart des scores compte.
- La correction vaut $1 - p$ : la surprise.
- On reste près du modèle de départ.
- Une mesure hors de la récompense révèle la triche.
:::

:::references
- [arxiv-dpo] couvre : optimiser les préférences sans modèle de récompense séparé. En anglais.
:::
