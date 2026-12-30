## La meilleure de cent {#S1}

:::presentation
Un Sharpe de 1,2 est-il bon ? La question n'a pas de réponse tant que l'on ne connaît pas le nombre d'essais. Ce chapitre t'apprend à calculer le Sharpe du meilleur hasard, à mesurer de combien tu le dépasses, à compter tes essais sans tricher, et à écrire une conclusion que tu pourras défendre. Les chiffres sont inventés.
:::

:::objectifs
- Estimer le meilleur Sharpe que donnerait le hasard, avec autant d'essais.
- Mesurer l'écart en marges d'erreur.
- Compter ses essais, même quand ils se ressemblent.
- Conclure, et rétrécir un Sharpe avant de s'en servir.
:::

## Le meilleur hasard {#S2}

:::definition id=def-hasard titre="Le meilleur hasard"
C'est le Sharpe moyen de la meilleure stratégie, quand on en essaie $N$ qui n'ont aucune valeur. Il se mesure en marges d'erreur : environ 1,5 pour 10 essais, 2,5 pour 100, 3,2 pour 1 000.
:::

:::propriete id=prop-plafond titre="Un plafond pour le hasard"
Le meilleur de $N$ hasards de loi normale, de moyenne 0 et d'écart type 1, vaut en moyenne au plus $\sqrt{2 \ln N}$.
:::

:::demonstration de=prop-plafond
Soit $M$ la moyenne du meilleur, et $a$ un nombre positif. L'exponentielle est convexe, donc $e^{aM}$ ne dépasse pas la moyenne de $e^{a \times \text{meilleur}}$. Cette dernière ne dépasse pas la somme des moyennes de $e^{aZ}$ pour chacun des $N$ hasards, qui vaut $N e^{a^2 / 2}$. On obtient $M \le \frac{\ln N}{a} + \frac{a}{2}$. Le membre de droite est le plus petit pour $a = \sqrt{2 \ln N}$, et il vaut alors $\sqrt{2 \ln N}$.
:::

:::point id=P1 type=nombre reponse="0.5"
Le meilleur de cent hasards se trouve à 2,5 marges d'erreur de zéro. Tu as 25 ans de données. Quel Sharpe annuel affiche-t-il ?
:::

Vérifions, puis cachons une vraie stratégie au milieu des hasards. Elle a un Sharpe de 1. Arrive-t-elle première ?

:::python
```python
import numpy as np
from scipy.stats import norm

g = np.random.default_rng(10)
ans, tours, euler = 4, 4000, 0.5772
marge = 1 / ans ** 0.5

print('essais   simulé   formule   Sharpe du meilleur hasard')
for n in (10, 100, 1000):
    simule = g.normal(size=(tours, n)).max(axis=1).mean()
    formule = ((1 - euler) * norm.ppf(1 - 1 / n)
               + euler * norm.ppf(1 - 1 / (n * np.e)))
    print(f'{n:6d}{simule:9.2f}{formule:10.2f}{simule * marge:14.2f}')

print()
print('une vraie stratégie de Sharpe 1, cachée parmi les autres')
for n in (10, 100, 1000):
    s = g.normal(size=(tours, n)) * marge
    s[:, 0] += 1
    premier = s.argmax(axis=1)
    print(f'{n:6d} essais : première {100 * (premier == 0).mean():3.0f} fois'
          f' sur 100, Sharpe affiché par la première {s.max(axis=1).mean():.2f}')
```
:::

La formule et la simulation s'accordent à quelques centièmes. Sur quatre ans, le meilleur de mille hasards affiche 1,62 : de quoi faire une belle présentation, avec rien derrière.

La seconde partie est plus inquiétante. Une vraie stratégie, avec un vrai Sharpe de 1, ne sort première qu'une fois sur trois parmi cent essais, et 12 fois sur 100 parmi mille. Chercher davantage ne la révèle pas : cela la cache. Et le Sharpe affiché par la gagnante grandit sans arrêt, pendant que sa qualité baisse.

## Mesurer ce qui dépasse {#S3}

:::methode titre="Corriger un Sharpe sélectionné"
1. **Compte** les essais, et lis la hauteur du meilleur hasard, en marges.
2. **Traduis** cette hauteur en Sharpe : divise par la racine du nombre d'années.
3. **Soustrais** ce Sharpe du tien.
4. **Divise** par la marge d'erreur.
5. **Lis** le résultat : au-dessus de 2, c'est solide. En dessous de 0, c'est le hasard.
:::

:::attention
La marge $\frac{1}{\sqrt{T}}$ suppose un petit Sharpe et des rendements en forme de cloche. De rares pertes énormes l'élargissent.
:::

:::point id=P2 type=nombre reponse="1.8"
Ta meilleure stratégie a un Sharpe de 1,4 sur 9 ans. Le meilleur hasard ferait 0,8. De combien de marges d'erreur le dépasses-tu ?
:::

## Compter ses essais {#S4}

:::definition id=def-effectifs titre="Les essais vraiment différents"
Si $N$ essais ont une corrélation moyenne $\rho$, ils valent à peu près $\rho + (1 - \rho) N$ essais sans lien. Sans aucun lien, on retrouve $N$. Pour des copies exactes, on retrouve 1.
:::

:::point id=P3 type=nombre reponse="90"
Tu essaies 6 durées, 5 seuils et 3 marchés, dans toutes les combinaisons. Combien d'essais as-tu faits ?
:::

## Décider {#S5}

:::definition id=def-retrecir titre="Rétrécir un Sharpe"
Pour prévoir, on ne garde qu'une part du Sharpe mesuré : $\frac{T}{T + k}$, où $T$ est le nombre d'années. Le nombre $k$ se tire du passé de l'équipe : plus ses découvertes ont déçu, plus il est grand.
:::

:::point id=P4 type=nombre reponse="1"
Dans une équipe, la part gardée d'un Sharpe vaut $\frac{T}{T + 4}$. Une stratégie affiche 1,5 sur 8 ans. Quel Sharpe attends-tu ?
:::

## Comme un quant {#S6}

:::exemple titre="« Voici ma meilleure stratégie »"
Tu as essayé 1 000 réglages sur neuf ans de données. Le meilleur a un Sharpe de 1,5. Les réglages se ressemblent beaucoup : corrélation moyenne de 0,9. Que présentes-tu ?

--- solution ---

« J'ai fait 1 000 essais. Avec neuf ans, la marge d'un Sharpe est d'un tiers. Le meilleur de 1 000 hasards ferait donc 3,2 divisé par 3, soit 1,07.

Mon Sharpe de 1,5 le dépasse de 0,43, c'est-à-dire de 1,3 marge. Mes essais se ressemblent : ils valent plutôt une centaine d'essais différents. Le meilleur hasard tombe alors à 0,83, et l'écart monte à 2 marges.

La vérité est entre les deux. Je n'annonce pas 1,5. Je propose de suivre la stratégie pendant un an, sans argent, et j'ai déjà écrit le résultat qui me ferait arrêter. »
:::

## Récapitulatif {#S7}

:::resume
- La gagnante se compare au meilleur hasard.
- 1,5 marge pour 10 essais, 2,5 pour 100, 3,2 pour 1 000.
- On divise par la racine du nombre d'années.
- Deux marges au-dessus : solide.
- Les réglages se multiplient.
- Un essai abandonné compte.
- On rétrécit avant de prévoir.
:::

:::references
- [mit-18-05] couvre : la loi normale et l'erreur type. En anglais.
- [stanford-cs229] couvre : le choix parmi plusieurs modèles. En anglais.
:::
