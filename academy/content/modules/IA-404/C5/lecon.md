## La tache et la photo {#S1}

:::presentation
Salir une image est facile. La nettoyer est difficile, mais facile à corriger : on connaît la tache, puisqu'on l'a posée. Un modèle de diffusion apprend ainsi à retirer un peu de bruit, puis encore un peu, jusqu'à créer une donnée neuve. Tu refais ici chaque calcul sur un seul nombre.
:::

:::objectifs
- Sauter directement à l'étape de bruit voulue.
- Retrouver le départ à partir du bruit deviné.
- Écrire un pas de débruitage à partir du bruit prédit.
- Expliquer pourquoi le retour demande de petits pas.
:::

## Sauter à l'étape voulue {#S2}

:::definition id=def-gardee titre="Bruit d'une étape, part gardée"
À l'étape $t$, de bruit $\beta_t$ entre 0 et 1, on rétrécit le point, puis on ajoute un bruit neuf : $x_t = \sqrt{1 - \beta_t}\,x_{t-1} + \sqrt{\beta_t}\,\varepsilon_t$. Les $\varepsilon_t$ sont des tirages gaussiens indépendants, de moyenne 0 et de variance 1. La **part gardée** est le produit $g_t = (1 - \beta_1)(1 - \beta_2)\cdots(1 - \beta_t)$.
:::

:::propriete id=prop-saut titre="Le saut direct"
Pour toute étape $t$, on peut écrire $x_t = \sqrt{g_t}\,x_0 + \sqrt{1 - g_t}\,\varepsilon$, où $\varepsilon$ est un seul tirage gaussien de moyenne 0 et de variance 1.
:::

:::demonstration de=prop-saut
C'est vrai pour $t = 1$, par définition. Supposons-le vrai à l'étape $t - 1$. Alors $x_t = \sqrt{1 - \beta_t}\,\sqrt{g_{t-1}}\,x_0$ plus deux bruits indépendants. Le premier facteur vaut $\sqrt{g_t}$. Les deux bruits sont gaussiens et indépendants, donc leur somme est gaussienne, et leurs variances s'ajoutent : $(1 - \beta_t)(1 - g_{t-1}) + \beta_t = 1 - (1 - \beta_t)\,g_{t-1} = 1 - g_t$. La propriété passe donc d'une étape à la suivante.
:::

En 2020, Ho, Jain et Abbeel utilisent 1000 étapes, avec un bruit qui monte en ligne droite de 0,0001 à 0,02. La somme des bruits vaut environ 10, et la part gardée finale est de l'ordre de $e^{-10}$ : il ne reste presque rien du départ.

:::point id=P1 type=nombre reponse="4.3"
La part gardée vaut 0,64. Le départ vaut 5, le bruit tiré vaut 0,5. Où est le point bruité ?
:::

## Deviner le bruit {#S3}

:::definition id=def-perte titre="La perte"
Le réseau reçoit $x_t$ et l'étape $t$. Il rend un bruit deviné $\hat\varepsilon$. La perte est la moyenne de $(\varepsilon - \hat\varepsilon)^2$, sur des données, des étapes et des bruits tirés au hasard.
:::

:::methode titre="Retrouver le départ"
1. Retire le bruit deviné : $x_t - \sqrt{1 - g_t}\,\hat\varepsilon$.
2. Remets à l'échelle : divise par $\sqrt{g_t}$.
:::

:::attention
Une erreur sur le bruit devient une erreur sur le départ, multipliée par $\sqrt{(1 - g_t)/g_t}$. Avec une part gardée de 0,1, elle est multipliée par 3. Aux étapes très bruitées, le départ deviné n'est qu'une ébauche.
:::

**Deviner le bruit ou deviner le départ ?** L'un se calcule à partir de l'autre. Mais la perte change : l'erreur au carré sur le bruit est celle sur le départ, multipliée par $g_t/(1 - g_t)$. Avec une part gardée de 0,1, ce poids vaut 1/9. Avec 0,9, il vaut 9. Viser le bruit donne donc peu de poids aux étapes très bruitées. Aucun calcul fait ici ne dit que ce poids est le meilleur : cela se juge à l'essai.

Il faut aussi un repère pour lire la perte. Le bruit a une variance de 1 : un réseau qui répond zéro partout obtient une perte de 1.

:::point id=P2 type=nombre reponse="1.75"
La part gardée vaut 0,64. Le point bruité vaut 2, le bruit deviné vaut 1. Quel est le départ ?
:::

## Un pas en arrière {#S4}

:::propriete id=prop-retour titre="Le centre du pas de retour"
Si l'on connaît $x_t$ et le bruit $\varepsilon$ qu'il contient, alors $x_{t-1}$ suit une loi gaussienne. Son centre est $\frac{1}{\sqrt{1 - \beta_t}}\left(x_t - \frac{\beta_t}{\sqrt{1 - g_t}}\,\varepsilon\right)$, et sa variance $\beta_t\,\frac{1 - g_{t-1}}{1 - g_t}$.
:::

:::demonstration de=prop-retour
Prenons $t \geq 2$. Deux informations portent sur $x_{t-1}$.

**Le départ.** Sachant $x_0$, le point $x_{t-1}$ a pour centre $\sqrt{g_{t-1}}\,x_0$ et pour variance $1 - g_{t-1}$.

**L'arrivée.** Sachant $x_{t-1}$, le point $x_t$ a pour centre $\sqrt{1 - \beta_t}\,x_{t-1}$ et pour variance $\beta_t$.

Le produit de ces deux densités est une gaussienne en $x_{t-1}$. L'inverse de sa variance est la somme $\frac{1}{1 - g_{t-1}} + \frac{1 - \beta_t}{\beta_t}$. Au même dénominateur, le haut vaut $\beta_t + (1 - \beta_t)(1 - g_{t-1}) = 1 - g_t$. La variance est donc $\beta_t\,\frac{1 - g_{t-1}}{1 - g_t}$.

Le centre est cette variance, multipliée par $\frac{\sqrt{g_{t-1}}\,x_0}{1 - g_{t-1}} + \frac{\sqrt{1 - \beta_t}\,x_t}{\beta_t}$. Il vaut donc $\frac{\beta_t\sqrt{g_{t-1}}\,x_0 + \sqrt{1 - \beta_t}\,(1 - g_{t-1})\,x_t}{1 - g_t}$.

Remplace $x_0$ par $(x_t - \sqrt{1 - g_t}\,\varepsilon)/\sqrt{g_t}$, et note que $\sqrt{g_{t-1}/g_t} = 1/\sqrt{1 - \beta_t}$. Le nombre devant $x_t$ devient $\frac{\beta_t + (1 - \beta_t)(1 - g_{t-1})}{\sqrt{1 - \beta_t}\,(1 - g_t)} = \frac{1}{\sqrt{1 - \beta_t}}$. Celui devant $\varepsilon$ devient $-\frac{\beta_t}{\sqrt{1 - \beta_t}\,\sqrt{1 - g_t}}$. C'est la formule annoncée.

Pour $t = 1$, le bruit accumulé avant l'étape est nul. La formule rend exactement $x_0$, avec une variance nulle.
:::

En pratique, on remplace $\varepsilon$ par le bruit deviné $\hat\varepsilon$. Le résultat devient une approximation, d'autant meilleure que le pas est petit et que le réseau devine bien.

:::methode titre="Un pas de débruitage"
1. Demande au réseau le bruit deviné.
2. Retire-en la fraction $\beta_t / \sqrt{1 - g_t}$.
3. Divise par $\sqrt{1 - \beta_t}$.
4. Ajoute un bruit neuf, sauf au dernier pas.
:::

:::point id=P3 type=nombre reponse="1.5"
Le bruit de l'étape vaut 0,19 et la part gardée 0,64. Le point vaut 1,54, le bruit deviné 0,6. Quel est le centre du pas de retour ?
:::

## De petits pas vers les données {#S5}

:::definition id=def-score titre="Le score"
Le score est la pente du logarithme de la densité. Il indique dans quelle direction les points deviennent plus fréquents.
:::

Il y a ici deux densités, donc deux scores. Le score **sachant le départ** suppose $x_0$ connu. Le score **global** est celui de tous les points bruités à l'étape $t$, d'où qu'ils viennent. Au retour, le départ est inconnu : c'est le score global qui sert.

:::propriete id=prop-score titre="Le score et le bruit"
Sachant le départ, le score de $x_t$ vaut $-\varepsilon / \sqrt{1 - g_t}$. Le score global vaut $-E[\varepsilon \mid x_t] / \sqrt{1 - g_t}$, où $E[\varepsilon \mid x_t]$ est la moyenne des bruits possibles quand on voit $x_t$. Un réseau bien entraîné devine à peu près cette moyenne : $-\hat\varepsilon / \sqrt{1 - g_t}$ est donc une estimation du score global.
:::

:::demonstration de=prop-score
**Sachant le départ.** Le logarithme de la densité de $x_t$ sachant $x_0$ vaut $-\frac{(x_t - \sqrt{g_t}\,x_0)^2}{2(1 - g_t)}$, à une constante près. Sa dérivée par rapport à $x_t$ est $-\frac{x_t - \sqrt{g_t}\,x_0}{1 - g_t}$. Or $x_t - \sqrt{g_t}\,x_0 = \sqrt{1 - g_t}\,\varepsilon$. Il reste $-\varepsilon / \sqrt{1 - g_t}$.

**Sans connaître le départ.** La densité globale $q(x_t)$ est la moyenne, sur tous les départs, des densités $q(x_t \mid x_0)$. Sa dérivée est donc la moyenne des dérivées. Or la dérivée de $q(x_t \mid x_0)$ est $q(x_t \mid x_0)$ multipliée par le score sachant $x_0$. Divise le tout par $q(x_t)$ : chaque départ reçoit le poids $q(x_0)\,q(x_t \mid x_0) / q(x_t)$. C'est sa probabilité sachant $x_t$, par la formule de Bayes. Le score global est donc la moyenne, sachant $x_t$, des scores sachant le départ, soit $-E[\varepsilon \mid x_t] / \sqrt{1 - g_t}$.

**Ce que le réseau apprend.** Pour un $x_t$ donné, une réponse $c$ coûte en moyenne $E[(\varepsilon - c)^2 \mid x_t]$. Ce coût est la variance de $\varepsilon$ sachant $x_t$, plus $(c - E[\varepsilon \mid x_t])^2$. Il est minimal pour $c = E[\varepsilon \mid x_t]$. La perte au carré pousse donc $\hat\varepsilon$ vers cette moyenne, et $-\hat\varepsilon / \sqrt{1 - g_t}$ vers le score global.
:::

**Pourquoi ne pas reculer d'un seul saut ?** Prends des données qui valent −1 ou +1, une fois sur deux. Depuis un bruit presque pur, les deux départs sont presque aussi probables. Le meilleur départ deviné est proche de 0, qui n'est pas une donnée. Un petit pas, lui, n'a pas à choisir entre −1 et +1 : il penche un peu d'un côté, et le pas suivant repart de là.

Le programme suivant connaît le bruit deviné idéal pour ces deux données. Il n'y a donc aucun réseau à accuser : seule la taille des pas change.

:::python
```python
import numpy as np

rng = np.random.default_rng(0)
bruits = np.linspace(0.0001, 0.02, 1000)                  # la recette de 2020
gardee = np.concatenate([[1.0], np.cumprod(1 - bruits)])  # gardee[t], avec gardee[0] = 1

for t in (100, 500, 1000):
    print(f'étape {t:4d}   part gardée {gardee[t]:.5f}')

def bruit_ideal(x, g):
    depart = np.tanh(np.sqrt(g) * x / (1 - g))            # moyenne pesée de -1 et +1
    return (x - np.sqrt(g) * depart) / np.sqrt(1 - g)

for pas in (1, 4, 20, 1000):
    etapes = np.linspace(1000, 0, pas + 1).round().astype(int)
    x = rng.normal(0, 1, 4000)                            # on part d'un bruit pur
    for t, s in zip(etapes, etapes[1:]):
        g, h = gardee[t], gardee[s]
        b = 1 - g / h                                     # le bruit de ce pas
        x = (x - b / np.sqrt(1 - g) * bruit_ideal(x, g)) / np.sqrt(1 - b)
        x += np.sqrt(b * (1 - h) / (1 - g)) * rng.normal(0, 1, 4000)
    proches = np.mean(np.abs(np.abs(x) - 1) < 0.1)
    print(f'{pas:4d} pas   points proches de -1 ou +1 : {100 * proches:.0f} %')
```
:::

La part gardée descend à environ 0,9 à l'étape 100, à 0,08 à l'étape 500, puis à 0,00004 à la fin. En un seul pas, aucun point n'arrive près de −1 ou de +1 : tous restent près de 0. En mille pas, presque tous y arrivent. Lis toi-même les deux lignes du milieu, puis essaie 8 ou 50 pas.

Les auteurs de 2020 disent avoir choisi 1000 étapes sans comparer d'autres valeurs. Créer une image demande alors environ 1000 appels successifs au réseau. Ce nombre est un réglage, à mesurer sur ses propres données.

:::point id=P4 type=nombre reponse="-2"
La part gardée vaut 0,64 et le bruit deviné vaut 1,2. Quel est le score estimé ?
:::

## Comme en entretien {#S6}

:::exemple titre="« On saute à l'aller. Pourquoi pas au retour ? »"
Un chef d'équipe veut créer chaque image en un seul appel, avec le réseau actuel.

--- solution ---

**Comment raisonner.** À l'aller, le départ est connu : une seule cloche décrit le résultat, quel que soit le nombre d'étapes sautées. Au retour, on part d'un bruit qui peut venir de beaucoup d'images. La loi du départ a plusieurs bosses, et le pas de retour n'en dessine qu'une. Il tombe donc entre les bosses.

**Comment le dire.** « Ajouter du bruit ne demande aucun choix, alors que remonter en demande un, et un seul grand pas répond par une moyenne floue. Je propose de réduire peu à peu le nombre de pas avec le même réseau, et de garder le plus petit nombre qui ne dégrade pas nos mesures. »
:::

## Récapitulatif {#S7}

:::resume
- Part gardée : le produit des $1 - \beta$.
- Le saut direct utilise les racines de ces deux parts.
- Le réseau devine le bruit. Le départ s'en déduit.
- Un pas de retour : retirer, ragrandir, remettre un peu de bruit.
- Le score pointe à l'opposé du bruit deviné.
- Un grand pas vise une moyenne. De petits pas mènent à une donnée.
:::

:::references
- [ho-2020] couvre : le saut direct à une étape quelconque, et les 1000 étapes choisies sans essai comparatif. En anglais.
- [ddpm-arizona-2024] couvre : les niveaux de bruit de la recette de 2020 et l'écart final d'environ 0,00001. En anglais.
:::
