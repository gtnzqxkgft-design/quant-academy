## La lampe {#S1}

:::presentation
Un entraînement échoue rarement avec un message d'erreur. Il donne un mauvais résultat, en silence. Tu vas apprendre à lire ses courbes, à trouver la panne, puis à chercher de meilleurs réglages sans te mentir.
:::

:::objectifs
- Dire, avec deux courbes, si un réseau apprend trop peu ou s'il récite.
- Vérifier un entraînement avant de le lancer.
- Choisir un remède qui répond au bon problème.
- Comparer des réglages sans confondre progrès et hasard.
:::

## Lire les courbes {#S2}

:::definition id=def-courbes titre="Courbes d'apprentissage"
On note la perte à chaque passage, deux fois : sur les images **apprises**, et sur des images **neuves**, gardées à part. Les deux courbes ensemble donnent le diagnostic.
:::

:::exemple titre="Les trois formes"
Que voit-on, et que veut-on dire ?

--- solution ---

Les deux courbes restent hautes : le réseau apprend **trop peu**. L'une descend, l'autre remonte : il **récite**. Elles sautent d'un pas à l'autre : le pas est **trop grand**. Si elles descendent ensemble puis se posent, tout va bien.
:::

:::point id=P1 type=nombre reponse="8"
3 % d'erreurs sur les images apprises, 11 % sur les neuves. Quel est l'écart, en points ?
:::

## Vérifier avant d'entraîner {#S3}

:::propriete id=prop-depart titre="La perte de départ"
Avec $k$ catégories aussi fréquentes, un réseau qui donne toujours les mêmes probabilités $p_1, \dots, p_k$ a une perte moyenne d'au moins $\ln k$. Elle vaut exactement $\ln k$ quand il hésite également entre toutes : $p_j = 1/k$.
:::

:::demonstration de=prop-depart
Chaque catégorie apparaît une fois sur $k$. La perte moyenne vaut donc $-\frac{1}{k}\sum_j \ln p_j$. Le logarithme est concave : la moyenne des logarithmes ne dépasse pas le logarithme de la moyenne. Donc $\frac{1}{k}\sum_j \ln p_j \le \ln\left(\frac{1}{k}\sum_j p_j\right) = \ln\frac{1}{k}$. En changeant les signes, la perte est au moins $\ln k$. Il y a égalité quand tous les $p_j$ sont égaux.
:::

:::methode titre="Cinq gestes avant un long entraînement"
1. Regarde vingt images avec leurs étiquettes.
2. Calcule le résultat d'une réponse toujours identique. C'est le plancher.
3. Lis la perte de départ : elle doit être proche de $\ln k$.
4. Fais réciter dix images au réseau. Sa perte doit tomber presque à zéro.
5. Vérifie qu'aucune image n'est dans deux parts à la fois.
:::

:::point id=P2 type=nombre reponse="5"
20 catégories aussi fréquentes. Un réseau répond au hasard. Quel pourcentage de bonnes réponses attends-tu ?
:::

## Choisir le bon remède {#S4}

Cinq entraînements, sur le même problème à deux réponses. Un seul va bien. Lance, et donne ton diagnostic **avant** de lire la suite.

:::python
```python
import numpy as np

def suivre(n=400, m=20, pas=0.02, hasard=0.0):
    rng = np.random.default_rng(0)
    def points(n):
        X = rng.normal(0, 1, (n, 2))
        y = (X[:, 0] * X[:, 1] > 0) * 1
        return X, np.where(rng.random(n) < hasard, 1 - y, y)
    (X, y), (V, w) = points(n), points(1000)
    P = [rng.normal(0, 1, (2, m)), rng.normal(0, 0.5, m), rng.normal(0, 1 / m ** 0.5, m), 0.0]
    M, S = [0 * p for p in P], [0 * p for p in P]
    def prevoir(X):
        h = np.maximum(0, X @ P[0] + P[1])
        return h, 1 / (1 + np.exp(-np.clip(h @ P[2] + P[3], -30, 30)))
    def perte(X, y):
        p = prevoir(X)[1]
        return -np.mean(np.log(np.where(y == 1, p, 1 - p) + 1e-9))
    notes = []
    for t in range(601):
        if t in (0, 20, 100, 600):
            notes.append(f'{perte(X, y):5.2f} / {perte(V, w):4.2f}')
        h, p = prevoir(X)
        e = (p - y) / n
        r = np.outer(e, P[2]) * (h > 0)
        for i, g in enumerate((X.T @ r, r.sum(axis=0), h.T @ e, e.sum())):
            M[i] = 0.9 * M[i] + 0.1 * g
            S[i] = 0.99 * S[i] + 0.01 * g * g
            P[i] = P[i] - pas * M[i] / (1 - 0.9 ** (t + 1)) / (np.sqrt(S[i] / (1 - 0.99 ** (t + 1))) + 1e-8)
    return notes

print('perte : appris / neuf', *[f'pas n° {t:<5d}' for t in (0, 20, 100, 600)], sep='  ')
for nom, reglage in {'A': dict(), 'B': dict(pas=0.0002), 'C': dict(m=1),
                     'D': dict(n=25, m=60), 'E': dict(hasard=0.5)}.items():
    print(f'réseau {nom}             ', *suivre(**reglage), sep='  ')
```
:::

**A** va bien : les deux pertes descendent ensemble. **B** descend encore, lentement : son pas est cent fois trop petit. **C** s'est arrêté très haut : il n'a qu'un neurone. **D** a tout appris, et se trompe avec assurance sur le neuf : il n'a vu que 25 points. **E** ne quitte presque pas 0,69, qui vaut $\ln 2$ : ses étiquettes sont tirées au hasard, il n'y a rien à apprendre. Et s'il insiste, il récite.

:::point id=P3 type=nombre reponse="5"
Perte sur le neuf, passages 1 à 6 : 0,9 puis 0,6 puis 0,4 puis 0,5 puis 0,45 puis 0,3. Avec une patience de 2, à quel passage s'arrête-t-on ?
:::

## Chercher les réglages {#S5}

:::methode titre="Une recherche honnête"
1. Fixe le budget : combien d'entraînements peux-tu payer ?
2. Cherche d'abord le pas, de dix en dix. Affine ensuite.
3. Change une seule chose à la fois, et note tout.
4. Refais les meilleurs réglages avec plusieurs graines.
5. Juge le gagnant une seule fois, sur le test.
:::

:::attention
Une grille répète souvent la même valeur du réglage qui compte. Tirer les réglages au hasard explore plus de valeurs différentes, pour le même prix.
:::

:::point id=P4 type=nombre reponse="24"
3 pas, 4 tailles de réseau, 2 graines pour chaque réglage. Combien d'entraînements ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Il marche chez nous, pas chez le client »"
En interne, 95 % de bonnes réponses. Chez le client, 71 %.

--- solution ---

« Je regarde d'abord des images du client, à l'œil. Souvent, la lumière, l'appareil ou le cadrage ont changé. Je vérifie que la préparation est la même des deux côtés. Je cherche ensuite des images communes entre notre entraînement et notre test : nos 95 % étaient peut-être trop flatteurs. Enfin, j'ajoute des images du client dans l'entraînement, et j'en garde d'autres pour mesurer. À l'avenir, c'est sur elles que je juge. »
:::

## Récapitulatif {#S7}

:::resume
- Toujours deux courbes : l'appris et le neuf.
- Les deux hautes : trop peu appris. Un écart : récité.
- Perte de départ, dix images récitées, aucune fuite.
- Garder le meilleur passage, pas le dernier.
- Une chose à la fois, plusieurs graines, un seul test.
:::

:::references
- [stanford-cs231n] couvre : courbes d'apprentissage, vérifications avant l'entraînement, recherche des réglages. En anglais.
:::
