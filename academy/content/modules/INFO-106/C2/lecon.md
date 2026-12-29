## Un salaire de rêve {#S1}

:::presentation
Mille rendements ne se lisent pas. On les résume avec quelques nombres : un centre, une dispersion, quelques places dans la file. Chaque nombre dit quelque chose, et cache autre chose.
:::

:::objectifs
- Choisir entre moyenne et médiane.
- Calculer un écart type, à la main et avec NumPy.
- Lire un quantile.
- Ramener une moyenne et un écart type à l'année.
:::

## Moyenne ou médiane {#S2}

:::definition id=def-mediane titre="Moyenne et médiane"
Rendements $r_1, \dots, r_n$. La moyenne est $\bar{r} = \frac{1}{n} \sum r_i$. La médiane est la valeur du milieu une fois la série rangée ; si $n$ est pair, la moyenne des deux valeurs du milieu.
:::

La moyenne utilise toutes les valeurs : un krach la déplace. La médiane ne regarde que l'ordre. Quand elles sont loin l'une de l'autre, quelques valeurs extrêmes sont cachées dans la série.

:::point id=P1 type=nombre reponse="2" unite=%
Trois rendements : 7 %, −1 %, 2 %. Médiane, en % ?
:::

## Mesurer les secousses {#S3}

:::definition id=def-ecart titre="Écart type"
$$s = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (r_i - \bar{r})^2}$$
:::

:::propriete id=prop-centre titre="La moyenne est le meilleur centre"
La somme $\sum (r_i - c)^2$ est la plus petite quand $c = \bar{r}$.
:::

:::demonstration de=prop-centre
La dérivée par rapport à $c$ vaut $-2 \sum (r_i - c)$. Elle s'annule quand $\sum r_i = n c$, donc pour $c = \bar{r}$. La dérivée seconde vaut $2n$, positive : c'est bien un minimum.
:::

Voilà pourquoi on divise par $n - 1$. Autour de la vraie moyenne, inconnue, la somme serait un peu plus grande.

:::attention
`np.std(r)` divise par $n$. `np.std(r, ddof=1)` et `s.std()` de pandas divisent par $n - 1$.
:::

:::point id=P2 type=nombre reponse="2" unite=%
Sur 9 jours, la somme des carrés des écarts vaut 32 (en %²). Écart type, en % ?
:::

## Du pire au meilleur {#S4}

:::definition id=def-quantile titre="Quantile"
Le quantile d'ordre $p$ est la valeur qui laisse une part $p$ des rendements en dessous d'elle. À 50 %, c'est la médiane. L'**écart interquartile** va du quantile à 25 % au quantile à 75 %.
:::

En Python : `np.quantile(r, 0.05)` ou `s.quantile(0.05)`. Les deux prennent une valeur intermédiaire quand la place tombe entre deux jours.

:::point id=P3 type=nombre reponse="8"
On range 400 rendements. Combien sont pires que le quantile à 2 % ?
:::

## D'un jour à une année {#S5}

:::propriete id=prop-annee titre="Passer à N jours"
Rendements indépendants, de même loi, de moyenne $m$ et d'écart type $s$. La somme de $N$ rendements a pour moyenne $N m$ et pour écart type $s \sqrt{N}$.
:::

:::demonstration de=prop-annee
La moyenne d'une somme est la somme des moyennes : $N m$. Les rendements étant indépendants, la variance de la somme est la somme des variances : $N s^2$. On prend la racine : $s \sqrt{N}$.
:::

:::attention
On additionne ici des rendements. C'est exact pour les rendements logarithmiques, et une bonne approximation pour des rendements simples d'un jour.
:::

:::point id=P4 type=nombre reponse="8" unite=%
Écart type d'un jour : 0,5 %. Avec 256 jours par an, écart type annuel, en % ?
:::

## Comme un quant {#S6}

Mille jours tirés au hasard, dont cinq krachs. Compare les deux centres et les deux mesures de dispersion :

```python
import random
import statistics as st
import matplotlib.pyplot as plt
random.seed(4)
r = [random.gauss(0.05, 1)
     for _ in range(995)]
def resume(r):
    t = sorted(r)
    n = len(t)
    print('moyenne', round(st.mean(r), 2))
    print('médiane', round(st.median(r), 2))
    print('écart type',
          round(st.stdev(r), 2))
    print('milieu', round(
        t[3 * n // 4] - t[n // 4], 2))
resume(r)
print('--- avec cinq krachs')
r = r + [-15] * 5
resume(r)
plt.hist(r, bins=40)
plt.xlabel('rendement (%)')
plt.ylabel('jours')
plt.show()
```

:::exemple titre="« Résume-moi ce fonds en quatre nombres »"
On te donne cinq ans de rendements journaliers.

--- solution ---

La moyenne et l'écart type, ramenés à l'année. La médiane, pour voir si quelques jours font tout. Le quantile à 1 %, pour les mauvais jours. Et une phrase sur ce que ces nombres cachent : la pire perte, et les périodes où les jours se suivent.
:::

## Récapitulatif {#S7}

:::resume
- Moyenne : sensible aux extrêmes. Médiane : le milieu de la file.
- Écart type : carrés, division par $n - 1$, racine.
- NumPy : `ddof=1`. pandas : déjà fait.
- Quantile : une place dans la file.
- Année : moyenne fois $N$, écart type fois $\sqrt{N}$.
:::

:::references
- [openstax-finance] couvre : moyenne et écart type de rendements ; en anglais.
- [mit-18-05] couvre : statistiques descriptives ; en anglais.
- [numpy-debutants] couvre : les fonctions sur les tableaux ; en anglais.
- [matplotlib-debut] couvre : l'histogramme ; en anglais.
:::
