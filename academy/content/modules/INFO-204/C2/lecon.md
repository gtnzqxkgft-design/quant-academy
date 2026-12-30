## Vingt amis et une pièce {#S1}

:::presentation
Une stratégie a gagné. Est-ce une bonne idée, ou de la chance ? SciPy répond en une ligne, à condition de poser la bonne question et de bien lire la réponse. Ce chapitre apprend les deux, puis montre comment on se trompe quand même : en essayant trop. Les données sont inventées.
:::

:::objectifs
- Tester une moyenne, et dire ce que vaut une p-valeur.
- Choisir entre des paires et deux groupes séparés.
- Vérifier si une loi normale convient.
- Tenir compte du nombre d'essais avant de conclure.
:::

## Une moyenne, ou du hasard ? {#S2}

:::definition id=def-pvaleur titre="La p-valeur"
C'est la probabilité, si l'hypothèse de départ est vraie, d'obtenir une statistique au moins aussi extrême que celle que l'on a observée.
:::

:::attention
Ce n'est ni la probabilité que l'hypothèse soit vraie, ni la probabilité de gagner.
:::

:::point id=P1 type=nombre reponse="2"
Un rendement moyen de 0,4 %, un écart type de 1 %, 25 jours. Combien vaut la statistique t, pour une moyenne testée de zéro ?
:::

## Comparer deux séries {#S3}

:::methode titre="Quel test choisir"
1. **Une série** contre une valeur : `ttest_1samp(x, valeur)`.
2. **Des paires** (les mêmes jours, les mêmes clients) : `ttest_rel(a, b)`.
3. **Deux groupes séparés** : `ttest_ind(a, b, equal_var=False)`.
4. **Lis les deux nombres** : `r.statistic` donne le sens, `r.pvalue` la surprise.
:::

:::point id=P2 type=nombre reponse="3"
L'écart entre deux moyennes vaut 1,2 %, et son erreur type 0,4 %. Combien vaut la statistique t ?
:::

## Est-ce une loi normale ? {#S4}

:::definition id=def-jb titre="Le test de Jarque-Bera"
Avec $n$ données, une asymétrie $S$ et un aplatissement $K$ (nul pour une loi normale), la statistique vaut $\frac{n}{6}\left(S^2 + \frac{K^2}{4}\right)$. Si les données sont normales et nombreuses, elle suit à peu près une loi du khi-deux à 2 degrés de liberté.
:::

:::point id=P3 type=nombre reponse="2"
300 jours, une asymétrie nulle, un aplatissement de 0,4. Combien vaut la statistique de Jarque-Bera ?
:::

## Combien d'essais ? {#S5}

Deux cents stratégies tirées au sort, sans aucune valeur. On les teste, on garde la meilleure, puis on la rejoue sur une année neuve.

:::python
```python
import random
from scipy.stats import ttest_1samp

h = random.Random(8)
annee = lambda: [h.gauss(0, 1) for _ in range(250)]

essais = []
for k in range(200):
    jours = annee()
    r = ttest_1samp(jours, 0)
    essais.append((float(r.pvalue), float(r.statistic), k))

bons = [e for e in essais if e[0] < 0.05]
print(f'sous 5 % : {len(bons)} sur 200, sans aucune valeur')
stricts = [e for e in essais if e[0] < 0.05 / 200]
print(f'sous le seuil partagé : {len(stricts)}')

p, t, k = max(essais, key=lambda e: e[1])
print()
print(f'la meilleure : numéro {k}, t = {t:.2f}, p = {p:.4f}')
for suite in (1, 2, 3):
    r = ttest_1samp(annee(), 0)
    print(f'  année neuve {suite} : t = {float(r.statistic):+.2f}, p = {float(r.pvalue):.2f}')
```
:::

Neuf stratégies passent sous 5 %, alors qu'aucune ne vaut rien. On en attendait dix : le test fait exactement son travail. C'est le nombre d'essais qui pose problème.

Avec un seuil divisé par 200, il n'en reste aucune. Et la meilleure de toutes, avec $t = 2{,}37$, retombe à 1,18, puis 0,97, puis 0,47 sur des années neuves. Rien ne s'est « cassé » entre-temps : il n'y avait rien.

Remarque ce qui manque dans un rapport qui ne montre que la meilleure : le nombre 200.

:::point id=P4 type=nombre reponse="4"
Tu testes 80 stratégies sans valeur, avec un seuil de 5 %. Combien auront l'air bonnes, en moyenne ?
:::

## Comme un quant {#S6}

:::exemple titre="« Votre résultat est-il significatif ? »"
Sur trois ans, ton signal bat l'ancien de 0,02 % par jour, avec t = 2,6. Tu as essayé une douzaine de variantes. Que réponds-tu ?

--- solution ---

« Pris seul, oui : la p-valeur est d'environ 1 %. Mais j'ai essayé douze variantes. En partageant le seuil de 5 %, il faut descendre sous 0,4 %, et je n'y suis pas.

Je ne dirais donc pas que c'est prouvé. J'ai gardé les six derniers mois sans jamais les regarder. Je propose de choisir la règle maintenant, de la jouer une seule fois sur ces six mois, et de décider après les frais. Si l'avance disparaît, on abandonne. »
:::

## Récapitulatif {#S7}

:::resume
- La p-valeur part de « si rien ne se passait ».
- Des paires : `ttest_rel`. Deux groupes : `ttest_ind`, avec `equal_var=False`.
- Jarque-Bera part de « c'est normal ».
- Plus d'essais, seuil plus sévère.
- Significatif ne veut pas dire utile.
:::

:::references
- [mit-18-05] couvre : les tests de Student, la p-valeur et ses mauvaises lectures. En anglais.
:::
