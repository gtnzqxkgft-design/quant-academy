## Une longueur sans fin {#S1}

:::presentation
Le mouvement brownien est la marche aléatoire du chapitre 2, avec des pas infiniment nombreux et infiniment petits. C'est la brique de base de presque tous les modèles de cours. Sa propriété la plus étrange est aussi la plus utile : la somme des carrés de ses mouvements n'est pas aléatoire, elle vaut la durée écoulée.
:::

:::objectifs
- Calculer avec les accroissements, leur moyenne et leur écart-type.
- Donner la covariance entre deux dates.
- Reconnaître les martingales tirées du brownien.
- Calculer la probabilité de toucher un niveau.
- Démontrer que la variation quadratique vaut la durée, et dire ce que cela change.
:::

## Des accroissements {#S2}

:::definition id=def-brownien titre="Mouvement brownien"
$W$ est un mouvement brownien si $W_0 = 0$, si ses trajectoires sont continues, et si, pour $s < t$, l'accroissement $W_t - W_s$ est indépendant du passé jusqu'à $s$ et suit une loi normale de moyenne 0 et de variance $t - s$.
:::

On admet qu'un tel processus existe. Pour un cours $S_t = a + cW_t$, la moyenne est $a$ et l'écart-type vaut $c\sqrt{t}$.

:::point id=P1 type=nombre reponse="3"
Quel est l'écart-type de $W_{13} - W_4$ ?
:::

## Deux dates à la fois {#S3}

:::propriete id=prop-cov titre="Covariance"
Pour deux dates $s$ et $t$, $\mathrm{Cov}(W_s, W_t)$ est la plus petite des deux dates.
:::

:::demonstration de=prop-cov
Prenons $s < t$, et écrivons $W_t = W_s + (W_t - W_s)$. L'accroissement est indépendant de $W_s$, donc sa covariance avec $W_s$ est nulle. Il reste $\mathrm{Cov}(W_s, W_s) = \mathrm{Var}(W_s) = s$.
:::

:::point id=P2 type=nombre reponse="4"
Quelle est la covariance de $W_4$ et $W_{10}$ ?
:::

## Ses martingales {#S4}

:::propriete id=prop-mart titre="Deux martingales"
$W_t$ et $W_t^2 - t$ sont des martingales.
:::

:::demonstration de=prop-mart
Prenons $s < t$, et $D = W_t - W_s$, indépendant du passé, de moyenne 0 et de variance $t - s$. Compte tenu du passé, la moyenne de $W_t = W_s + D$ est $W_s$. Pour le carré, $W_t^2 = W_s^2 + 2W_sD + D^2$, de moyenne $W_s^2 + 0 + (t - s)$. En retirant $t$, on trouve $W_s^2 - s$.
:::

:::point id=P3 type=nombre reponse="16"
$W_9 = 5$. Que vaut la martingale $W_t^2 - t$ au temps 9 ?
:::

## Toucher un niveau {#S5}

:::propriete id=prop-max titre="Maximum et passage"
Pour un niveau $a > 0$, la probabilité de toucher $a$ avant le temps $t$, c'est-à-dire que le maximum dépasse $a$, vaut $2P(W_t > a)$.
:::

:::demonstration de=prop-max
C'est le principe de réflexion du chapitre 2, passé à la limite. La loi normale n'a pas de masse en un point, donc $P(W_t = a) = 0$ et le dernier terme disparaît.
:::

:::point id=P4 type=nombre reponse="0.32" forme=probabilite
Un brownien a une probabilité de 0,16 de finir au-dessus d'un niveau. Quelle est la probabilité qu'il le touche en route ?
:::

## La somme des carrés {#S6}

:::propriete id=prop-qv titre="Variation quadratique"
On découpe la durée $t$ en $n$ pas égaux, et l'on note $Q_n$ la somme des carrés des accroissements de $W$. Alors $E(Q_n) = t$ et $\mathrm{Var}(Q_n) = \frac{2t^2}{n}$. Quand $n$ grandit, $Q_n$ se rapproche de $t$ en moyenne quadratique. On note $[W]_t = t$.
:::

:::demonstration de=prop-qv
Chaque accroissement suit une loi normale de moyenne 0 et de variance $\frac{t}{n}$. Son carré a donc pour moyenne $\frac{t}{n}$, et $n$ carrés donnent $t$. Pour une loi normale centrée de variance $v$, la moyenne de la puissance quatrième vaut $3v^2$, donc le carré a pour variance $3v^2 - v^2 = 2v^2$. Les $n$ carrés sont indépendants : $\mathrm{Var}(Q_n) = n \times 2\left(\frac{t}{n}\right)^2 = \frac{2t^2}{n}$, qui tend vers 0. Or $E\left((Q_n - t)^2\right)$ est justement cette variance.
:::

Pour une courbe lisse, le même total tend vers 0. La somme des valeurs absolues, elle, grandit comme $\sqrt{n}$ : le brownien a une longueur infinie, et aucune pente (résultat admis).

:::point id=P5 type=nombre reponse="3"
On découpe très finement un brownien. Chaque pas dure 0,003, et il y en a 1 000. Vers quoi va la somme des carrés des mouvements ?
:::

## Comme un quant {#S7}

:::exemple titre="Volatilité réalisée, sur un exemple fictif"
Pendant une journée, on relève un cours cinq fois : 100, 101, 99, 100, 102. Quelle est sa volatilité ce jour-là ?

--- solution ---

1. **Mouvements** : +1, −2, +1, +2.
2. **Carrés** : 1, 4, 1, 4. Total : 10.
3. **Volatilité du jour** : $\sqrt{10} \approx 3{,}2$.
4. **Avec deux prix seulement**, 100 et 102, on aurait trouvé 2. Les allers et retours avaient disparu.
5. **Limite** : si l'on relève trop souvent, on mesure surtout l'écart entre prix d'achat et prix de vente.
:::

**Ton tour.** Relève un cours, ou une température, dix fois dans la journée. Calcule la somme des carrés des variations. Recommence avec un relevé sur deux. Que devient le total ?

## Récapitulatif {#S8}

:::resume
- Accroissement : normal, variance égale à la durée.
- Covariance : la plus petite des deux dates.
- Martingales : le brownien, et son carré moins le temps.
- Toucher un niveau : deux fois finir au-dessus.
- Somme des carrés : la durée, à coup sûr.
- Aucune pente : le calcul habituel ne suffit plus.
:::

:::references
- [mit-18-s096] couvre : le mouvement brownien, sa variation quadratique et ses martingales ; en anglais.
- [bertsekas-tsitsiklis] couvre : les lois normales, les sommes indépendantes et la covariance ; en anglais.
:::
