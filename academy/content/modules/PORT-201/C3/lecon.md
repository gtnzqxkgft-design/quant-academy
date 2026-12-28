## Le prudent se trompe {#S1}

:::presentation
Une fondation a tout mis en obligations, par prudence. Peut-elle espérer plus sans accepter le moindre risque en plus ? Tu vas dessiner la carte des mélanges possibles, trouver le moins risqué de tous, et barrer ceux qui ne méritent pas un regard.
:::

:::objectifs
- Placer un portefeuille de deux titres sur la carte risque-rendement, et expliquer la forme de la courbe.
- Trouver le portefeuille de variance minimale de deux titres, et le démontrer.
- Dire à partir de quelle corrélation un second titre ne réduit plus le risque.
- Reconnaître un portefeuille dominé, et délimiter la frontière efficiente.
- Tracer numériquement la frontière de plusieurs titres, et dire ce que ce calcul suppose.
:::

Dans tout le chapitre : une seule période, un an ; ni frais ni impôts ; pas de vente à découvert, sauf si c'est dit. Tous les fonds et tous les chiffres sont fictifs. $w_1$ et $w_2$ sont les parts des deux titres, $\sigma_{12}$ leur covariance, $\rho$ leur corrélation. Quand il n'y a que deux titres, on note souvent $x$ la part du second.

:::definition id=def-carte titre="La carte risque-rendement"
On représente un portefeuille par un point du plan : en abscisse sa **volatilité** $\sigma_p$, en ordonnée son **rendement espéré** $E(R_p)$. Plus à gauche : plus calme. Plus haut : plus rentable, en espérance.
:::

:::propriete id=prop-courbe titre="Le chemin entre deux titres"
Quand la part $x$ du second titre va de $0$ à $1$, le point du mélange a pour coordonnées

$$\begin{aligned} \sigma_p^2 = {} & (1-x)^2\sigma_1^2 + x^2\sigma_2^2 \\ & + 2x(1-x)\rho\,\sigma_1\sigma_2 \end{aligned}$$

$$E(R_p) = (1-x)E(R_1) + xE(R_2)$$

Pour $\rho = 1$, il parcourt le segment qui relie les deux titres. Pour $\rho < 1$, il passe strictement à gauche de ce segment, sauf aux deux extrémités.
:::

:::demonstration de=prop-courbe
**Idée.** On compare la variance au carré de la moyenne des volatilités.

Pour $0 \leq x \leq 1$, le segment donne à la même hauteur la volatilité $m = (1-x)\sigma_1 + x\sigma_2$. Or $m^2 = (1-x)^2\sigma_1^2 + x^2\sigma_2^2 + 2x(1-x)\sigma_1\sigma_2$. On soustrait la variance du mélange :

$$m^2 - \sigma_p^2 = 2x(1-x)(1-\rho)\,\sigma_1\sigma_2.$$

Cet écart est nul si $\rho = 1$, ou si $x$ vaut $0$ ou $1$. Dans tous les autres cas, il est positif : $\sigma_p < m$.
:::

:::exemple titre="Trois points d'une courbe"
Exemple fictif. Socle : $3$ % espérés, volatilité $8$ %. Cimes : $7$ % et $16$ %. Corrélation : $-0{,}25$. Où se placent les mélanges à $10$, $40$ et $50$ % de Cimes ?

--- solution ---

1. Covariance : $-0{,}25 \times 0{,}08 \times 0{,}16 = -0{,}0032$.
2. À $10$ % : variance $0{,}004864$, donc le point $(7{,}0\,; 3{,}4)$.
3. À $40$ % : variance $0{,}004864$ encore, donc le point $(7{,}0\,; 4{,}6)$.
4. À $50$ % : variance $0{,}0064$, donc le point $(8\,; 5)$. Même risque que Socle seul, deux points de plus.
:::

:::point id=P1 type=nombre reponse="5.2" unite="%" tolerance="0.05"
Exemple fictif. Deux titres ont des volatilités de $6$ % et $12$ %. Leur corrélation est de $-0{,}5$. Quelle est la volatilité du mélange moitié-moitié, en %, au dixième ?
:::

## Le creux de la courbe {#S2}

:::propriete id=prop-minimum titre="Le portefeuille de variance minimale"
Soient deux titres dont l'écart de rendement $R_1 - R_2$ n'est pas constant. Parmi tous leurs mélanges, vente à découvert permise, un seul a la plus petite variance. Sa part du titre $1$ est

$$w_1^* = \frac{\sigma_2^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}}$$

La part du titre $2$ est $w_2^* = 1 - w_1^*$, soit

$$w_2^* = \frac{\sigma_1^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}}.$$
:::

:::demonstration de=prop-minimum
**Idée.** Une fois $w_2$ remplacé par $1 - w_1$, la variance est un trinôme, et l'on sait où est le sommet d'un trinôme.

On part de $V = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\sigma_{12}$ et l'on pose $w_2 = 1 - w_1$ :

$$\begin{aligned} V = {} & w_1^2\sigma_1^2 + (1 - 2w_1 + w_1^2)\sigma_2^2 \\ & + 2(w_1 - w_1^2)\sigma_{12}. \end{aligned}$$

On regroupe :

$$\begin{aligned} V = {} & (\sigma_1^2 + \sigma_2^2 - 2\sigma_{12})\,w_1^2 \\ & - 2(\sigma_2^2 - \sigma_{12})\,w_1 + \sigma_2^2. \end{aligned}$$

Le nombre placé devant $w_1^2$ est la variance de $R_1 - R_2$. Il est positif, puisque cet écart n'est pas constant. La parabole a donc un creux, à l'abscisse $-\dfrac{b}{2a}$ avec $a = \sigma_1^2 + \sigma_2^2 - 2\sigma_{12}$ et $b = -2(\sigma_2^2 - \sigma_{12})$ : c'est la formule annoncée.

Avec la dérivée, la fin tient en une ligne : $V'(w_1) = 2aw_1 + b = 0$ donne le même $w_1$.
:::

:::exemple titre="Le mélange le plus calme de Socle et Cimes"
Exemple fictif. Variances : $0{,}0064$ et $0{,}0256$. Covariance : $-0{,}0032$.

--- solution ---

1. En bas : $0{,}0064 + 0{,}0256 + 0{,}0064 = 0{,}0384$.
2. Part de Socle : $(0{,}0256 + 0{,}0032)/0{,}0384 = 0{,}75$. Part de Cimes : $0{,}25$.
3. Variance : $0{,}75^2 \times 0{,}0064 + 0{,}25^2 \times 0{,}0256 - 2 \times 0{,}75 \times 0{,}25 \times 0{,}0032 = 0{,}004$. Volatilité : $6{,}3$ %, moins que Socle seul.
:::

:::attention
En haut de $w_1^*$, c'est la variance de l'**autre** titre. Un contrôle rapide : au creux, le titre le plus calme a la plus grosse part.
:::

La parabole est symétrique autour de son creux. En partant de $100$ % du titre $1$, on retrouve donc le risque de départ quand la part du titre $2$ atteint le **double** de $w_2^*$, si ce double ne dépasse pas $1$. Pour Socle et Cimes : $2 \times 0{,}25 = 0{,}5$.

:::propriete id=prop-seuil titre="Quand un second titre ne calme plus rien"
On part de $100$ % du titre $1$ et l'on y ajoute un peu du titre $2$. La variance commence par baisser si, et seulement si,

$$\rho < \frac{\sigma_1}{\sigma_2}.$$
:::

:::demonstration de=prop-seuil
**Idée.** On regarde de quel côté du départ se trouve le creux.

La part $w_2^*$ a le signe de $\sigma_1^2 - \sigma_{12} = \sigma_1(\sigma_1 - \rho\sigma_2)$. Si $\rho < \sigma_1/\sigma_2$, le creux est à droite de $0$ : la variance descend en partant. Si $\rho$ est égal au seuil, le creux est en $0$. S'il est plus grand, le creux est à gauche : la variance monte dès le premier pas.
:::

:::exemple titre="Au-delà du seuil"
Exemple fictif. Socle ($8$ %) et Cimes ($16$ %), avec une corrélation de $0{,}75$.

--- solution ---

1. Seuil : $8/16 = 0{,}5$. On est au-dessus.
2. En points au carré, la formule donne $(64 - 96)/(64 + 256 - 192) = -0{,}25$ pour Cimes.
3. Vente à découvert permise : on vend $25$ % de Cimes, on détient $125$ % de Socle.
4. Vente à découvert interdite : le mélange le moins risqué est $100$ % de Socle.
:::

:::point id=P2 type=nombre reponse="0.8" tolerance="0.005"
Exemple fictif. Un titre $1$ a une variance de $0{,}02$, un titre $2$ une variance de $0{,}05$ ; leur covariance est de $0{,}01$. Quelle part du titre $1$ donne le mélange le moins risqué, en décimal ?
:::

:::point id=P3 type=nombre reponse="0.7"
Exemple fictif. Un titre a une volatilité de $14$ %, un autre de $20$ %. À partir de quelle corrélation le second ne peut-il plus réduire le risque du premier ? Réponds en décimal.
:::

## Au-dessus, en dessous {#S3}

:::definition id=def-efficient titre="Dominé, efficient, frontière efficiente"
Un portefeuille est **dominé** s'il en existe un autre dont la volatilité est au plus égale et le rendement espéré au moins égal, l'un des deux étant strictement meilleur.

Un portefeuille **efficient** n'est dominé par aucun autre. L'ensemble des portefeuilles efficients est la **frontière efficiente** (*efficient frontier*).
:::

:::propriete id=prop-frontiere titre="La frontière efficiente de deux titres"
Soient deux titres tels que $E(R_2) > E(R_1)$, sans vente à découvert, et dont le creux est entre $0$ et $1$. Les mélanges efficients sont ceux dont la part $x$ du titre $2$ va de $w_2^*$ à $1$.
:::

:::demonstration de=prop-frontiere
**Idée.** Le rendement monte avec $x$ ; le risque, lui, change de sens au creux.

Si $x < w_2^*$, le mélange $w_2^*$ rapporte plus et risque moins : $x$ est dominé.

Si $x \geq w_2^*$, un mélange qui rapporte au moins autant a une part $x' \geq x$. À droite du creux, la variance augmente : ce mélange est plus risqué, ou c'est le même. Personne ne domine $x$.
:::

:::exemple titre="Tout en Socle"
Exemple fictif. Socle : $3$ % espérés et $8$ % de volatilité. Est-ce un portefeuille efficient, face à Cimes ($7$ % et $16$ %, corrélation $-0{,}25$) ?

--- solution ---

Non. Avec $25$ % de Cimes, on espère $4$ % pour $6{,}3$ % de volatilité : mieux des deux côtés. Les parts efficientes de Cimes vont de $0{,}25$ à $1$.
:::

:::attention
Le portefeuille de variance minimale est efficient, mais il n'est pas « le meilleur ». Un mélange plus haut sur la courbe rapporte plus, en espérance, pour plus de risque. La carte élimine les dominés ; elle ne dit pas quel risque accepter.
:::

:::point id=P4 type=nombre reponse="3.8" unite="%"
Exemple fictif. Un titre A rapporte $2$ % en espérance, un titre B $8$ %. Leur mélange le moins risqué contient $30$ % de B. À partir de quel rendement espéré, en %, un mélange est-il efficient ?
:::

## Trois fonds et un nuage {#S4}

Un titre dominé quand il est seul peut améliorer un mélange. Vallée, un fonds immobilier fictif, rapporte $5$ % en espérance pour $10$ % de volatilité. Le moitié-moitié de Socle et Cimes fait mieux : $5$ % pour $8$ %. Pourtant, avec les trois, on descend à $7{,}0$ %, toujours pour $5$ %.

:::exemple titre="Trois titres, une boîte"
Exemple fictif. Covariances : Socle–Cimes $-0{,}0032$, Socle–Vallée $0$, Cimes–Vallée $0{,}004$. Quelle est la volatilité du mélange $30$ % Socle, $30$ % Cimes, $40$ % Vallée ?

--- solution ---

1. Une boîte moitié Socle, moitié Cimes a une variance de $0{,}0064$. Sa covariance avec Vallée est $0{,}5 \times 0 + 0{,}5 \times 0{,}004 = 0{,}002$.
2. Avec $60$ % de boîte et $40$ % de Vallée : $0{,}36 \times 0{,}0064 + 0{,}16 \times 0{,}01 + 2 \times 0{,}24 \times 0{,}002 = 0{,}004864$. Volatilité : $7{,}0$ %.
3. L'écriture $w^\top \Sigma w$ donne le même nombre : $\Sigma w = (0{,}00096\,; 0{,}00832\,; 0{,}0052)$, puis $0{,}3 \times 0{,}00096 + 0{,}3 \times 0{,}00832 + 0{,}4 \times 0{,}0052 = 0{,}004864$.
:::

:::methode titre="Tracer la frontière de plusieurs titres"
1. Estimer les rendements espérés, les volatilités et les corrélations.
2. Fabriquer beaucoup de mélanges dont les parts font $100$ %, par exemple par tranches de $10$ %.
3. Calculer le rendement espéré et la volatilité de chacun.
4. À chaque niveau de rendement, garder le moins risqué.
5. Barrer ceux qui rapportent moins que le moins risqué de tous : ils sont dominés.
:::

:::python
```python
from math import sqrt

E = [3, 7, 5]
S = [[64, -32, 0], [-32, 256, 40], [0, 40, 100]]

def mesure(w):
    rendement = sum(w[i] * E[i] for i in range(3))
    variance = sum(w[i] * w[j] * S[i][j] for i in range(3) for j in range(3))
    return round(rendement, 1), round(sqrt(variance), 2)

meilleur = {}
for a in range(11):
    for b in range(11 - a):
        w = (a / 10, b / 10, (10 - a - b) / 10)
        r, v = mesure(w)
        if r not in meilleur or v < meilleur[r][0]:
            meilleur[r] = (v, w)

for r in [4.0, 4.2, 5.0, 5.2, 5.4]:
    print(r, meilleur[r])
```

```sortie
4.0 (5.76, (0.6, 0.1, 0.3))
4.2 (5.73, (0.6, 0.2, 0.2))
5.0 (6.97, (0.3, 0.3, 0.4))
5.2 (7.59, (0.3, 0.4, 0.3))
5.4 (8.2, (0.2, 0.4, 0.4))
```
:::

Les variances et covariances sont ici en points au carré, et les volatilités en %. Le mélange à $4{,}0$ % n'est pas efficient : celui à $4{,}2$ % rapporte plus et risque moins. Sous une limite de $8$ %, on peut espérer $5{,}2$ %. La bibliothèque NumPy fait le même calcul plus vite ; un tableur aussi, avec une ligne par mélange.

:::attention
Ce que le calcul suppose, et où il casse.

- Les rendements espérés et les corrélations sont traités comme **connus**, alors qu'on les estime. Avec des volatilités de $20$ et $25$ %, une corrélation de $0{,}7$ donne $15$ % du second titre ; $0{,}9$ donne $-40$ %.
- **Une seule période** : le calcul ignore les retraits prévus en route.
- Le risque est résumé par la **variance**, qui compte les bonnes surprises comme les mauvaises.
- **Aucun frais**, alors que rétablir les parts en coûte.
:::

:::finance sans_donnees="description générale de l'usage d'une frontière efficiente ; aucun nombre réel"
Les gérants qui utilisent ce calcul le brident souvent : part maximale par titre, prévisions testées une à une, parts arrondies. Ils savent qu'il est très sensible à ce qu'on lui donne. La corrélation entre actions et obligations, par exemple, n'a pas gardé le même signe à toutes les époques.
:::

:::point id=P5 type=nombre reponse="5" unite="%"
Exemple fictif. Pour chaque niveau de rendement espéré, voici la volatilité du mélange le moins risqué : $6{,}0$ % pour un rendement de $3$ % ; $5{,}2$ % pour $4$ % ; $4{,}9$ % pour $5$ % ; $5{,}6$ % pour $6$ % ; $7{,}1$ % pour $7$ %. À partir de quel rendement espéré, en %, ces mélanges sont-ils efficients ?
:::

## Comme en entretien {#S5}

Trois réflexes. Partir de $100$ % d'un titre et regarder le premier pas. Chercher la symétrie avant de calculer. Dire d'où viennent les nombres avant de vanter le résultat.

:::exemple titre="« Le portefeuille le moins risqué, c'est tout dans le titre le plus calme ? »"
Deux titres : $10$ % et $30$ % de volatilité, sans aucun lien. Réponds sans calculatrice.

--- solution ---

1. **Comment y penser.** Sans lien, la covariance est nulle. La part du second est $0{,}01/(0{,}01 + 0{,}09) = 10$ %.
2. **À voix haute.** « Non : même trois fois plus agité, le second a sa place, pour un dixième. Ce ne serait vrai que si leur corrélation dépassait un tiers, le rapport de leurs volatilités. »
:::

:::resume
- La carte : volatilité en abscisse, rendement espéré en ordonnée. Entre deux titres, le chemin est une courbe qui passe à gauche du segment dès que $\rho < 1$.
- Variance minimale : $w_1^* = \dfrac{\sigma_2^2 - \sigma_{12}}{\sigma_1^2 + \sigma_2^2 - 2\sigma_{12}}$. En haut, la variance de l'autre.
- Un second titre calme le premier tant que $\rho < \sigma_1/\sigma_2$. Au-delà, la formule donne une part négative.
- Dominé : quelqu'un fait au moins aussi bien des deux côtés, et mieux d'un côté. La frontière efficiente commence au portefeuille de variance minimale.
- Un titre dominé tout seul peut améliorer un mélange.
- Limites : estimations traitées comme des certitudes, une seule période, variance pour tout risque, aucun frais.
:::

:::references
- [bkm-investments] couvre : le choix d'un portefeuille risqué, la variance minimale et la frontière efficiente, en anglais.
- [mit-15-401] couvre : le risque, le rendement et la théorie du portefeuille, en anglais.
:::
