## 91 % de réussite {#S1}

:::presentation
Tu sais entraîner et noter un modèle. Sur un marché, trois choses changent : les exemples se suivent dans le temps, le signal est minuscule, et les règles bougent. Ce chapitre pose le problème proprement, avant tout calcul. Il sert à tous les modèles du module. Les chiffres sont inventés.
:::

:::objectifs
- Fabriquer les informations et les réponses, sans jamais regarder demain.
- Dire ce que vaut un signal très faible, une fois les frais payés.
- Couper les données dans le temps, avec un écart, et avancer la coupure.
- Séparer trois maladies : trop raide, trop nerveux, trop vieux.
:::

## Ce que l'on sait, ce que l'on prévoit {#S2}

:::definition id=def-exemple titre="Un exemple"
Pour chaque jour $t$, un exemple réunit des informations connues au moment de décider, et une réponse : le rendement entre $t$ et $t + h$. Le nombre $h$ s'appelle l'horizon.
:::

:::point id=P1 type=nombre reponse="480"
Tu as 500 jours de prix, et tu veux prévoir le rendement des 20 jours suivants. Pour combien de jours connais-tu déjà la réponse ?
:::

## Un signal très faible {#S3}

:::propriete id=prop-nombre titre="La force du nombre"
Si chaque pari rapporte en moyenne $c$ fois son risque, et si les $n$ paris n'ont aucun lien entre eux, l'avantage total vaut $c \sqrt{n}$ écarts types.
:::

:::demonstration de=prop-nombre
Prends des paris de risque 1. Le gain moyen total vaut $n c$. Les paris sont sans lien : leurs variances s'ajoutent, donc l'écart type total vaut $\sqrt{n}$. Le rapport des deux est $n c / \sqrt{n} = c \sqrt{n}$.
:::

:::attention
« Sans aucun lien » est une condition sévère. Cent banques achetées le même jour forment presque un seul pari.
:::

:::point id=P2 type=nombre reponse="0.36"
La corrélation entre tes prévisions et la réalité vaut 0,06. Quelle part des variations expliques-tu, en % ?
:::

## Couper dans le temps {#S4}

:::methode titre="Avancer la coupure"
1. **Mets de côté** la dernière période, et n'y touche plus.
2. **Apprends** sur le début, saute $h$ jours, puis note le morceau suivant.
3. **Avance** la coupure, et recommence jusqu'à la période mise de côté.
4. **Choisis** un modèle avec ces notes, puis note-le une seule fois sur la dernière période.
:::

:::point id=P3 type=nombre reponse="280"
Tu as 1 000 jours. Tu apprends sur les 700 premiers, puis tu laisses un écart de 20 jours. Sur combien de jours notes-tu le modèle ?
:::

## Bruit, ou passé trop vieux {#S5}

Fabriquons un marché dont on connaît la vérité : une information explique 1 % des variations, le reste est du bruit. On apprend sur 250 jours, avec des courbes de plus en plus souples, et l'on recommence 400 fois.

:::python
```python
import numpy as np

g = np.random.default_rng(3)
essais, n = 400, 250
pente = 0.1                                   # la vérité : y = 0,1 x + bruit
grille = np.linspace(-2, 2, 41)
verite = pente * grille

print('réglages   appris    neuf    biais²  variance')
for degre in (1, 3, 6, 10):
    courbes, appris, neuf = [], [], []
    for _ in range(essais):
        x, x2 = g.normal(size=n), g.normal(size=n)
        y = pente * x + g.normal(size=n)
        y2 = pente * x2 + g.normal(size=n)
        c = np.polyfit(x, y, degre)
        ref = y.mean()
        appris.append(1 - np.sum((y - np.polyval(c, x)) ** 2)
                      / np.sum((y - ref) ** 2))
        garde = np.abs(x2) < 2
        e = np.sum((y2 - np.polyval(c, x2))[garde] ** 2)
        neuf.append(1 - e / np.sum((y2 - ref)[garde] ** 2))
        courbes.append(np.polyval(c, grille))
    courbes = np.array(courbes)
    biais = np.mean((courbes.mean(axis=0) - verite) ** 2)
    variance = np.mean(courbes.var(axis=0))
    print(f'{degre + 1:8d} {100 * np.mean(appris):7.1f} % '
          f'{100 * np.mean(neuf):6.1f} %  {biais:7.4f}  {variance:7.4f}')
```
:::

Lis la colonne « appris » : plus la courbe est souple, plus elle semble savoir de choses, jusqu'à 5 %. Or la vérité est de 1 %. Tout le reste est du bruit appris par cœur.

La colonne « neuf » le confirme. La droite, avec ses 2 réglages, garde 0,4 %. La courbe à 11 réglages fait pire que la simple moyenne : −1,6 %. Le biais est presque nul partout, et c'est la variance qui coûte. Voilà pourquoi, sur un marché, on commence simple.

:::point id=P4 type=nombre reponse="0.05"
Un rendement varie de 1 % par jour. Tu estimes sa moyenne sur 400 jours. Quelle est l'erreur type de cette moyenne, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="« Posez le problème »"
« Prévoyez le rendement de cent actions. » Le recruteur ne veut aucun modèle, seulement la façon de poser la question. Que réponds-tu ?

--- solution ---

« Je fixe d'abord l'horizon : vingt jours, décision à l'ouverture. La réponse est le rendement de chaque action, moins celui de la moyenne des cent, car je veux les comparer entre elles.

Les informations viennent de la veille au plus tard, chacune avec son heure de publication.

La note est la corrélation entre prévision et réalité, puis le gain après frais. J'attends une corrélation de quelques centièmes. Au-dessus de 0,2, je chercherais une erreur.

Je mets les deux dernières années de côté. Sur le reste, j'avance la coupure tous les trois mois, avec vingt jours d'écart. Je commence par une moyenne simple et une régression : tout modèle plus savant devra les battre. »
:::

## Récapitulatif {#S7}

:::resume
- Informations avant, réponse après.
- Une heure de publication par colonne.
- Quelques dixièmes de % expliqués : c'est normal.
- 35 % : c'est une fuite.
- Un écart égal à l'horizon.
- La dernière période ne sert qu'une fois.
- Beaucoup de bruit : un modèle simple d'abord.
:::

:::references
- [stanford-cs229] couvre : le biais, la variance et la sélection d'un modèle. En anglais.
- [mit-18-05] couvre : l'erreur type d'une moyenne et la corrélation. En anglais.
:::
