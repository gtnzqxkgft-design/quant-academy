## Bien choisi, ou bien porté ? {#S1}

:::presentation
L'arbitrage statistique parie sur de petits écarts entre actions qui se ressemblent. Pour les voir, il faut d'abord retirer tout ce qu'elles ont en commun : le marché, le secteur, et des mouvements communs sans nom. Ce chapitre apprend à calculer ce reste, puis à construire un portefeuille qui ne dépend plus que de lui.
:::

:::objectifs
- Calculer un résidu par rapport au marché et au secteur.
- Retirer une composante principale d'un tableau de rendements.
- Annuler le bêta d'un portefeuille.
- Repérer un pari caché derrière un total nul.
:::

## Retirer le marché {#S2}

:::definition id=def-residu titre="Résidu"
Pour une action de rendement $r$ et de bêta $\beta$, un jour où le marché fait $m$ :
$$e = r - \beta m, \qquad \beta = \frac{\mathrm{Cov}(r, m)}{\mathrm{Var}(m)}.$$
:::

:::exemple titre="Une baisse qui est une bonne nouvelle"
Bêta 1,5. Marché : −4 %. Action : −5 %. Que vaut le résidu ?

--- solution ---

On attendait $1{,}5 \times (-4) = -6$ %. Résidu : $-5 + 6 = 1$ %. L'action a mieux résisté que prévu.
:::

Le bêta s'estime sur une fenêtre glissante qui s'arrête **avant** le jour étudié. Sinon, le résidu contient déjà le futur.

:::point id=P1 type=nombre reponse="1,1" unite=%
Une action de bêta 1,2 prend 3,5 % un jour où le marché prend 2 %. Quel est son résidu, en % ?
:::

## Retirer le secteur {#S3}

:::definition id=def-secteur titre="Résidu sectoriel"
On retire à chaque action la moyenne de son secteur, ou le rendement d'un indice du secteur. La somme des écarts à la moyenne d'un secteur est toujours nulle.
:::

:::attention
Un secteur presque vide ne sert à rien : une action seule est comparée à elle-même.
:::

:::point id=P2 type=nombre reponse="2,5" unite=%
Une action prend 4 %, la moyenne de son secteur 1,5 %. Quel est son résidu, en % ?
:::

## Des mouvements communs sans nom {#S4}

:::definition id=met-composantes titre="Résidus par composantes principales"
1. Ramener chaque action à une moyenne nulle et une volatilité de 1.
2. Calculer la matrice des corrélations.
3. Garder les vecteurs propres $v_1, \dots, v_k$ des plus grandes valeurs propres.
4. Soustraire, pour chacun, « facteur du jour × charge de l'action ».
:::

:::propriete id=prop-part titre="Part expliquée"
Avec $n$ actions ramenées à une variance de 1, la composante de valeur propre $\lambda$ explique la part $\dfrac{\lambda}{n}$ de la variance totale.
:::

```python
import numpy as np
X = np.array([[5, 0], [1, 1]])
v = np.array([0.6, 0.8])
f = X @ v
E = X - np.outer(f, v)
print(f.round(2).tolist())
print((E @ v).round(6) + 0)
```

La deuxième ligne affichée est nulle : les résidus n'ont plus rien le long de `v`.

:::point id=P3 type=nombre reponse="1" unite=%
Une action prend 3 %. Le facteur commun vaut 4 % ce jour-là, et la charge de l'action 0,5. Quel est le résidu, en % ?
:::

## Un portefeuille neutre {#S5}

:::propriete id=prop-neutre titre="Neutralité au marché"
Si les positions $w_i$, en euros, vérifient $\sum w_i \beta_i = 0$, alors le gain du portefeuille ne dépend plus du marché : il vaut $\sum w_i e_i$.
:::

:::demonstration de=prop-neutre
Le gain vaut $\sum w_i r_i$, avec $r_i = \beta_i m + e_i$. Donc il vaut $m \sum w_i \beta_i + \sum w_i e_i$. Le premier terme est nul.
:::

:::exemple titre="Couvrir avec l'indice"
100 € achetés de bêta 1,2 et 50 € vendus de bêta 0,8. Quelle position sur l'indice ?

--- solution ---

$100 \times 1{,}2 - 50 \times 0{,}8 = 80$. On vend 80 € d'indice, dont le bêta vaut 1.
:::

:::point id=P4 type=nombre reponse="150" unite=€
Tu achètes 100 € d'une action de bêta 1,5. Combien d'euros vends-tu d'une action de bêta 1 pour annuler l'effet du marché ?
:::

## Comme un quant {#S6}

:::exemple titre="Beaucoup de petits paris"
400 résidus indépendants, chacun de volatilité 20 %, à parts égales. Quel risque reste-t-il ?

--- solution ---

$20 \div \sqrt{400} = 1$ %. Mais deux résidus ne sont jamais tout à fait indépendants : un facteur oublié les relie. Le vrai risque est plus grand, surtout pendant une panique.
:::

## Récapitulatif {#S7}

:::resume
- Résidu : observé moins bêta fois marché.
- Le secteur est la couche suivante.
- Les composantes principales trouvent les mouvements communs.
- Neutre en euros n'est pas neutre en bêta.
- Beaucoup de paris indépendants : un risque divisé par $\sqrt{n}$.
:::

:::references
- [avellaneda-lee-2010] couvre : les résidus par secteurs et par composantes principales ; notice et résumé lus, article non ouvert.
- [mit-18-s096] couvre : les modèles à facteurs et l'analyse en composantes principales ; en anglais.
- [numpy-debutants] couvre : les tableaux utilisés dans les programmes ; en anglais.
:::
