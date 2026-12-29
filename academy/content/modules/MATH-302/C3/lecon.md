## Un million de pixels {#S1}

:::presentation
Toute matrice, même rectangulaire, étire un cercle en une ellipse. Les longueurs des demi-axes de cette ellipse sont ses valeurs singulières. Elles permettent d'écrire la matrice comme une somme de couches très simples, et de ne garder que les plus utiles.
:::

:::objectifs
- Calculer les valeurs singulières d'une petite matrice, et ses directions.
- Écrire une matrice comme une somme de couches de rang 1.
- Construire la meilleure approximation, et mesurer l'erreur.
- Estimer combien de nombres on économise.
:::

Les données de ce chapitre sont inventées.

## Le cercle s'étire {#S2}

:::definition id=def-sing titre="Valeurs singulières"
Les pointes des flèches $Av$, pour toutes les flèches $v$ de longueur 1, dessinent une ellipse. Les longueurs de ses demi-axes sont les valeurs singulières de $A$ : $\sigma_1 \geq \sigma_2 \geq 0$. La plus grande est l'étirement maximal.
:::

:::attention
Ce ne sont pas les valeurs propres. $\begin{pmatrix} 0 & 4 \\ 1 & 0 \end{pmatrix}$ a pour valeurs propres 2 et −2, mais pour valeurs singulières 4 et 1.
:::

:::point id=P1 type=nombre reponse="5"
$A = \begin{pmatrix} 5 & 0 \\ 0 & -2 \end{pmatrix}$. Quelle est sa plus grande valeur singulière ?
:::

## Les calculer {#S3}

:::propriete id=prop-calcul titre="Calcul par la matrice symétrique"
Les valeurs singulières de $A$ sont les racines carrées des valeurs propres de $A^{T}A$.
:::

:::demonstration de=prop-calcul
Le carré de la longueur de $Av$ est $(Av)^{T}(Av) = v^{T}(A^{T}A)v$. $A^{T}A$ est symétrique, et cette forme n'est jamais négative : ses valeurs propres sont donc positives ou nulles. Sur les flèches de longueur 1, le maximum est la plus grande valeur propre $\lambda_1$. L'étirement maximal est donc $\sqrt{\lambda_1}$, et de même pour les suivants, dans les directions perpendiculaires.
:::

:::propriete id=prop-svd titre="Décomposition"
Soit $v_i$ une direction propre de $A^{T}A$, de longueur 1, et $\sigma_i$ non nul. On pose $u_i = Av_i \div \sigma_i$. Les $u_i$ sont de longueur 1 et perpendiculaires entre eux, et $Av_i = \sigma_i u_i$. On range les $u_i$ dans $U$, les $v_i$ dans $V$, les $\sigma_i$ dans $\Sigma$ : alors $A = U\Sigma V^{T}$.
:::

:::demonstration de=prop-svd
Le produit $u_i^{T}u_j$ vaut $v_i^{T}A^{T}Av_j \div (\sigma_i\sigma_j) = \sigma_j^2\, v_i^{T}v_j \div (\sigma_i\sigma_j)$. Il vaut 1 si $i = j$, et 0 sinon, car les $v_i$ sont perpendiculaires. Ensuite, $AV = U\Sigma$, et $V$ est orthogonale : on multiplie à droite par $V^{T}$.
:::

:::point id=P2 type=nombre reponse="6"
Les valeurs propres de $A^{T}A$ sont 36 et 4. Quelle est la plus grande valeur singulière de $A$ ?
:::

## Une colonne, une ligne {#S4}

:::definition id=def-couche titre="Couche de rang 1"
Une colonne $u$ multipliée par une ligne $v^{T}$ donne une table entière, dont toutes les lignes sont proportionnelles. On dit que cette table est de rang 1.
:::

:::propriete id=prop-somme titre="Une somme de couches"
$A = \sigma_1 u_1v_1^{T} + \sigma_2 u_2v_2^{T} + \dots$ Le nombre de valeurs singulières non nulles est le rang de $A$.
:::

:::demonstration de=prop-somme
On développe le produit $U\Sigma V^{T}$ colonne par ligne : chaque valeur singulière multiplie une colonne de $U$ et une ligne de $V^{T}$. Les couches où $\sigma_i = 0$ disparaissent. Celles qui restent ont des $u_i$ perpendiculaires, donc indépendants : le rang est leur nombre.
:::

:::point id=P3 type=nombre reponse="1"
Combien $\begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$ a-t-elle de valeurs singulières non nulles ?
:::

## Garder l'essentiel {#S5}

:::propriete id=prop-approche titre="La meilleure approximation"
On garde les $k$ premières couches. L'étirement maximal de l'erreur est $\sigma_{k+1}$. Aucune autre matrice de rang $k$ ne fait mieux.
:::

:::demonstration de=prop-approche
L'erreur est la somme des couches jetées : sa plus grande valeur singulière est $\sigma_{k+1}$. Soit maintenant $B$ une matrice de rang $k$. Parmi les combinaisons de $v_1, \dots, v_{k+1}$, il y a $k + 1$ directions, et $B$ n'en voit que $k$ : elle en écrase donc une, notée $w$, de longueur 1. Alors $(A - B)w = Aw$, dont la longueur est au moins $\sigma_{k+1}$. L'erreur de $B$ n'est donc pas plus petite.
:::

L'énergie d'une couche est $\sigma_i^2$. L'énergie totale est la somme des carrés de toutes les cases de la matrice.

:::point id=P4 type=nombre reponse="3"
Les valeurs singulières de $A$ sont 8, 3 et 1. On garde une seule couche. Quel est l'étirement maximal de l'erreur ?
:::

## Compresser {#S6}

:::propriete id=met-compresser titre="Le prix d'une approximation"
Pour une table de $m$ lignes et $n$ colonnes, garder $k$ couches demande $k(m + n + 1)$ nombres, au lieu de $mn$.
:::

:::point id=P5 type=nombre reponse="302"
Une image de 100 lignes et 50 colonnes est gardée avec 2 couches. Combien de nombres faut-il noter, valeurs singulières comprises ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Tu as les rendements de 500 actions, sur 250 jours. Comment vois-tu combien de forces les font bouger ? » (exemple fictif)

--- solution ---

1. **Ranger.** Une table : un jour par ligne, une action par colonne. On retire à chaque colonne sa moyenne.
2. **Décomposer.** On calcule les valeurs singulières, et leurs carrés.
3. **Regarder la chute.** Si la première couche porte 40 % de l'énergie, une force commune domine : le marché.
4. **Choisir un seuil.** On garde les couches qui dépassent nettement ce que donnerait du hasard pur.
5. **Rester prudent.** Avec peu de jours et beaucoup d'actions, même du bruit donne quelques grandes valeurs.
:::

**Ton tour.** Écris une table $3 \times 3$ de rang 1, puis change une seule case. Combien de couches faut-il maintenant pour la refaire exactement ?

## Récapitulatif {#S8}

:::resume
- Un cercle devient une ellipse : ses demi-axes sont les valeurs singulières.
- Elles sont les racines des valeurs propres de $A^{T}A$.
- Une couche : une colonne fois une ligne. $A$ est une somme de couches.
- Garder $k$ couches : l'erreur vaut $\sigma_{k+1}$, et c'est le mieux possible.
- Prix : $k(m + n + 1)$ nombres.
:::

:::references
- [mit-18-06] couvre : la décomposition en valeurs singulières et ses applications ; en anglais.
- [strang-linear-algebra] couvre : les couches de rang 1 et la compression d'images ; en anglais.
:::
