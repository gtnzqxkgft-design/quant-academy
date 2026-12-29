## Un bêta ne suffit pas {#S1}

:::presentation
Un seul facteur ne sépare pas deux familles de fonds. On en met plusieurs dans la même régression. Elle donne une exposition par facteur et un alpha, mais elle peut aussi tromper : ce chapitre apprend à la surveiller.
:::

:::objectifs
- Lire coefficients, erreurs types et $R^2$ ajusté.
- Comprendre ce que veut dire « à autres facteurs fixés ».
- Prévoir l'effet d'un facteur oublié.
- Suivre des expositions qui changent.
:::

## Lire le tableau {#S2}

:::definition id=def-multi titre="Régression à plusieurs facteurs"
$$y = \alpha + \beta_1 F_1 + \beta_2 F_2 + \beta_3 F_3 + \varepsilon$$

$\beta_2$ est le mouvement moyen du fonds quand $F_2$ gagne 1 %, **les autres facteurs restant fixes**.
:::

:::definition id=def-ajuste titre="R² ajusté"
Avec $n$ périodes et $k$ facteurs :

$$\bar{R}^2 = 1 - (1 - R^2) \times \frac{n - 1}{n - k - 1}$$

Il peut baisser quand on ajoute un facteur inutile.
:::

:::point id=P1 type=nombre reponse="3"
Coefficient : 0,6. Erreur type : 0,2. Statistique t ?
:::

## Des facteurs qui bougent ensemble {#S3}

:::propriete id=prop-vif titre="Le prix de la ressemblance"
Si les autres facteurs expliquent une part $R_j^2$ des mouvements du facteur $j$, la variance de son coefficient est multipliée par $\dfrac{1}{1 - R_j^2}$, par rapport à un facteur sans lien avec les autres.
:::

Au-delà de 5 ou 10, beaucoup d'analystes retirent un facteur. C'est un usage, pas une loi.

:::point id=P2 type=nombre reponse="5"
Les autres facteurs expliquent 80 % d'un facteur. Par combien la variance de son coefficient est-elle multipliée ?
:::

## Le facteur oublié {#S4}

:::propriete id=prop-oubli titre="Biais du facteur oublié"
Le vrai modèle est $y = \alpha + \beta_1 F_1 + \beta_2 F_2 + \varepsilon$. Si l'on oublie $F_2$, la pente trouvée pour $F_1$ tend vers

$$\beta_1 + \beta_2 \, \delta \qquad \text{avec } \delta = \frac{\mathrm{Cov}(F_1, F_2)}{\mathrm{Var}(F_1)}$$
:::

:::demonstration de=prop-oubli
La pente simple vaut $\dfrac{\mathrm{Cov}(F_1, y)}{\mathrm{Var}(F_1)}$. On remplace $y$ : la covariance devient $\beta_1 \mathrm{Var}(F_1) + \beta_2 \mathrm{Cov}(F_1, F_2) + 0$, car $\varepsilon$ n'est pas corrélé à $F_1$. On divise par $\mathrm{Var}(F_1)$.
:::

Si $\delta = 0$, la pente est juste, et l'alpha trouvé vaut $\alpha + \beta_2$ fois le rendement moyen de $F_2$.

:::point id=P3 type=nombre reponse="3" unite=%
Vrai alpha : 1 %. Exposition de 0,5 à un facteur oublié, sans lien avec les autres, qui rapporte 4 % par an. Alpha apparent, en % ?
:::

## Rien n'est fixe {#S5}

:::methode titre="Surveiller une régression"
1. Fixer la liste de facteurs avant de regarder les résultats.
2. Régression sur toute la période, avec les erreurs types.
3. Fenêtres glissantes, d'une ou deux longueurs.
4. Écarts : se ressemblent-ils d'un mois à l'autre ? Si oui, corriger les erreurs types.
:::

:::attention
Des fenêtres voisines partagent presque tous leurs mois. Une belle courbe lisse ne veut pas dire beaucoup d'information.
:::

:::point id=P4 type=nombre reponse="25"
36 mois de données, fenêtres de 12 mois décalées d'un mois. Combien de fenêtres ?
:::

## Comme en entretien {#S6}

Un fonds qui passe d'une exposition de 0,2 à 0,9 au milieu de la période :

```python
import numpy as np
g = np.random.default_rng(8)
f = g.normal(0, 3, 96)
b = np.repeat([0.2, 0.9], 48)
y = b * f + g.normal(0, 1, 96)

def pente(u, v):
    d = u - u.mean()
    h = (d * v).sum()
    return round(float(h / (d @ d)), 2)

print('tout :', pente(f, y))
for k in range(0, 96, 24):
    u = f[k:k + 24]
    v = y[k:k + 24]
    print('mois', k + 1, 'à', k + 24,
          ':', pente(u, v))
```

La première ligne donne un nombre qui n'a existé à aucun moment. Les quatre fenêtres racontent la vraie histoire.

:::exemple titre="« Ce fonds a-t-il de l'alpha ? »"
Marché seul : alpha 3,6 % par an, $t = 2{,}4$. Avec taille et valeur : alpha 0,6 %, $t = 0{,}5$, exposition à la valeur 0,8 ($t = 6$).

--- solution ---

Avec le marché seul, l'alpha paraît solide. Mais l'exposition à la valeur est très nette, et l'alpha disparaît quand on l'ajoute. La réponse honnête : ce fonds est un fonds valeur. Son avance venait de son style, et rien ne montre un talent en plus.
:::

## Récapitulatif {#S7}

:::resume
- Un coefficient se lit à autres facteurs fixés.
- Le R² monte toujours : regarde le R² ajusté.
- Deux facteurs jumeaux : on ne peut pas les départager.
- Facteur oublié : la pente et l'alpha mentent.
- Une exposition change : fenêtres glissantes.
:::

:::references
- [mit-18-s096] couvre : la régression et les modèles de facteurs ; en anglais, cours avancé.
- [bkm-investments] couvre : les modèles à plusieurs facteurs, dont celui de Fama et French ; en anglais, ouvrage non ouvert.
- [numpy-debutants] couvre : les tableaux et les tirages du programme ; en anglais.
:::
