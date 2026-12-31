## Le chemin le plus court {#S1}

:::presentation
Dans un espace de Hilbert, le point le plus proche s'obtient en abaissant une perpendiculaire. Ce chapitre le démontre, puis l'applique trois fois : pour approcher une fonction, pour ajuster une droite sur des données, et pour prévoir une quantité incertaine.
:::

:::objectifs
- Calculer une projection sur une ou plusieurs directions, et son erreur.
- Redresser une famille avec Gram-Schmidt.
- Lire une régression et un $R^2$ comme une projection et un angle.
- Relier l'espérance conditionnelle à la meilleure prévision.
:::

## Le reste est perpendiculaire {#S2}

:::propriete id=prop-projection titre="Théorème de projection"
Soit $F$ un sous-espace **fermé** d'un espace de Hilbert, et $f$ un élément de cet espace. Il existe un unique $p$ dans $F$ qui rend $\lVert f - p\rVert$ minimale. C'est le seul élément de $F$ tel que $f - p$ soit orthogonal à tout $F$. On l'appelle la **projection orthogonale** de $f$ sur $F$.
:::

:::demonstration de=prop-projection
**Existence.** Soit $m$ la plus petite valeur dont on peut s'approcher, et $(p_n)$ des éléments de $F$ avec $\lVert f - p_n\rVert$ qui tend vers $m$. L'identité du parallélogramme, appliquée à $f - p_n$ et $f - p_k$, donne $\lVert p_n - p_k\rVert^2 = 2\lVert f - p_n\rVert^2 + 2\lVert f - p_k\rVert^2 - 4\left\lVert f - \frac{p_n + p_k}{2}\right\rVert^2$. Le milieu de $p_n$ et $p_k$ est dans $F$, donc le dernier terme vaut au moins $4m^2$. Le total tend vers $2m^2 + 2m^2 - 4m^2 = 0$. La suite est de Cauchy. Elle a une limite $p$, qui est dans $F$ puisque $F$ est fermé, et $\lVert f - p\rVert = m$. **Unicité.** La même identité, avec deux points à la distance $m$, montre qu'ils sont confondus.

**Orthogonalité.** Soit $g$ dans $F$, non nul. Pour tout nombre $t$, $\lVert f - p - t g\rVert^2 \geq \lVert f - p\rVert^2$, donc $t^2\lVert g\rVert^2 - 2t\langle f - p, g\rangle \geq 0$. Si le produit scalaire n'était pas nul, un petit $t$ de même signe que lui rendrait cette expression négative. **Réciproque.** Si $f - p$ est orthogonal à $F$, alors pour tout $q$ de $F$, Pythagore donne $\lVert f - q\rVert^2 = \lVert f - p\rVert^2 + \lVert p - q\rVert^2$, qui est plus grand dès que $q$ diffère de $p$.
:::

:::propriete id=prop-direction titre="Projeter sur une direction"
La projection de $f$ sur la direction de $g$, non nul, est $\frac{\langle f, g\rangle}{\lVert g\rVert^2}\, g$. Le carré de l'erreur vaut $\lVert f\rVert^2 - \frac{\langle f, g\rangle^2}{\lVert g\rVert^2}$.
:::

:::demonstration de=prop-direction
On cherche $a$ tel que $\langle f - a g, g\rangle = 0$, soit $\langle f, g\rangle = a\lVert g\rVert^2$. L'erreur vient de Pythagore, avec $\lVert a g\rVert^2 = a^2\lVert g\rVert^2$. On retrouve au passage l'inégalité de Cauchy-Schwarz : ce carré ne peut pas être négatif.
:::

:::exemple titre="Une constante pour remplacer une fonction"
Sur $[0 ; 1]$, quelle constante est la plus proche de $f$ ?

--- solution ---

$\lVert 1\rVert^2 = 1$, donc le coefficient est $\langle f, 1\rangle = \int_0^1 f$ : la **moyenne** de $f$. Le carré de l'erreur est $\int f^2 - \left(\int f\right)^2$ : sa **variance**. Pour $f = 6x^2$, on trouve 2, puis $7{,}2 - 4 = 3{,}2$.
:::

:::point id=P1 type=nombre reponse="1.5"
$\langle f, g\rangle = 6$ et $\lVert g\rVert^2 = 4$. Quel est le coefficient de la projection de $f$ sur $g$ ?
:::

## Plusieurs directions à la fois {#S3}

:::definition id=def-orthonormee titre="Famille orthonormée"
Une famille $(e_1, e_2, \dots)$ est **orthonormée** si chaque $e_k$ a une norme de 1 et si $\langle e_j, e_k\rangle = 0$ dès que $j$ et $k$ diffèrent.
:::

:::propriete id=prop-bessel titre="Projection et inégalité de Bessel"
Si $(e_1, \dots, e_n)$ est orthonormée, la projection de $f$ sur l'espace engendré est $\sum_k \langle f, e_k\rangle\, e_k$, et $\sum_k \langle f, e_k\rangle^2 \leq \lVert f\rVert^2$.
:::

:::demonstration de=prop-bessel
Posons $p = \sum_k \langle f, e_k\rangle e_k$. Alors $\langle f - p, e_j\rangle = \langle f, e_j\rangle - \langle f, e_j\rangle = 0$ pour chaque $j$ : le reste est orthogonal à l'espace. Pythagore donne $\lVert p\rVert^2 = \sum_k \langle f, e_k\rangle^2$, et $\lVert p\rVert \leq \lVert f\rVert$.
:::

:::methode titre="Redresser une famille : Gram-Schmidt"
1. Garde la première fonction, et divise-la par sa norme.
2. À la suivante, retire sa projection sur toutes les directions déjà obtenues.
3. Divise ce qui reste par sa norme. S'il ne reste rien, elle était déjà dans l'espace : ignore-la.
4. Recommence.
:::

:::exemple titre="Redresser 1 et $x$ sur $[0 ; 1]$"
Trouver une direction perpendiculaire à 1 dans l'espace des droites.

--- solution ---

$\langle x, 1\rangle = 0{,}5$ et $\lVert 1\rVert^2 = 1$. On retire donc 0,5 : il reste $x - 0{,}5$. Le carré de sa norme vaut $\frac{1}{3} - \frac{1}{4} = \frac{1}{12}$. La direction cherchée est $\sqrt{12}\,(x - 0{,}5)$. Tu reconnais $\frac{1}{12}$ : la variance d'un nombre tiré au hasard entre 0 et 1.
:::

:::attention
Additionner des projections n'est juste que pour des directions **orthogonales**. Sinon, leur partie commune est comptée plusieurs fois.
:::

:::point id=P2 type=nombre reponse="3"
$\lVert f\rVert^2 = 25$, et sa projection a pour norme au carré 16. À quelle distance $f$ est-elle du sous-espace ?
:::

## Une régression est une projection {#S4}

:::propriete id=prop-normales titre="Équations normales"
Soit $y$ une colonne de $n$ observations et $X$ le tableau des variables, dont une colonne de 1. Les coefficients $\beta$ qui rendent $\lVert y - X\beta\rVert$ minimale vérifient $X^T(y - X\beta) = 0$. Les résidus sont donc orthogonaux à chaque colonne de $X$, et leur somme est nulle.
:::

:::demonstration de=prop-normales
Les $X\beta$ forment le sous-espace engendré par les colonnes de $X$. En dimension finie, il est fermé. Le théorème de projection dit que $y - X\beta$ est orthogonal à chaque colonne, ce qui s'écrit $X^T(y - X\beta) = 0$. Avec la colonne de 1, cela donne une somme nulle.
:::

:::propriete id=prop-r2 titre="Le R² est le carré d'un cosinus"
Avec une constante dans le modèle, $R^2 = 1 - \frac{\text{reste}}{\text{total}}$ est le carré du cosinus de l'angle entre la colonne $y$ centrée et sa projection. Il ne peut pas baisser quand on ajoute une variable.
:::

:::demonstration de=prop-r2
Après centrage, le total est $\lVert y_c\rVert^2$, et Pythagore le partage en projection et reste. Donc $R^2 = \frac{\lVert p\rVert^2}{\lVert y_c\rVert^2}$, un côté sur l'hypoténuse, au carré. Ajouter une colonne agrandit le sous-espace : la distance de $y$ au nouveau sous-espace est au plus l'ancienne.
:::

:::python
```python
x = [-2, -1, 0, 1, 2]
y = [2, 3, 7, 8, 10]
n = len(x)
b = sum(y) / n
h = sum(u * v for u, v in zip(x, y))
a = h / sum(u * u for u in x)
R = [v - b - a * u
     for u, v in zip(x, y)]
reste = sum(e * e for e in R)
total = sum((v - b)**2 for v in y)
print(round(a, 2), round(b, 2))
print(round(1 - reste / total, 3))
```
```sortie
2.1 6.0
0.959
```
:::

:::point id=P3 type=nombre reponse="0.75"
Le total des carrés vaut 80. Il en reste 20 après la régression. Quel est le $R^2$ ?
:::

## La meilleure prévision {#S5}

:::propriete id=prop-esperance titre="L'espérance conditionnelle est une projection"
Soit $X$ une variable de $L^2$ et $Y$ une observation. Parmi toutes les fonctions de $Y$ de carré intégrable, celle qui rend $E\left((X - h(Y))^2\right)$ minimale est $E(X \mid Y)$.
:::

:::demonstration de=prop-esperance
Les variables $h(Y)$ de carré intégrable forment un sous-espace fermé de $L^2$ : c'est lui-même un espace $L^2$, pour la tribu de $Y$. La projection $p$ de $X$ existe donc, et $E\left((X - p)\, h(Y)\right) = 0$ pour toute $h$. En prenant pour $h(Y)$ l'indicatrice d'un événement décrit par $Y$, on obtient que $X$ et $p$ ont la même intégrale sur cet événement. C'est la définition de $E(X \mid Y)$.
:::

:::exemple titre="Le glacier"
Pluie : 10 ou 20 cornets. Soleil : 40 ou 60. Tout est équiprobable. Que gagne-t-on à regarder le ciel ?

--- solution ---

Sans regarder, la meilleure prévision est la moyenne, 32,5, avec une erreur quadratique moyenne de 368,75. En regardant, on prévoit 15 ou 50, et il reste $\frac{25 + 100}{2} = 62{,}5$. La différence, 306,25, est la variance de la prévision elle-même : $17{,}5^2$. Pythagore encore. Les probabilistes appellent cette égalité la formule de la variance totale.
:::

:::attention
Tout ceci suppose que l'on compte les erreurs **au carré**. Avec la valeur absolue, la meilleure prévision est la médiane. Avec une pénalité différente dans chaque sens, c'est un autre quantile. Le module sur les stocks de sécurité s'en sert.
:::

:::point id=P4 type=nombre reponse="4"
On lance un dé, et l'on te dit que le résultat est pair. Quelle est ta meilleure prévision, pour l'erreur quadratique ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Quel lien entre une régression et un espace de Hilbert ? »"
On te demande de relier un outil de tous les jours à une théorie abstraite.

--- solution ---

« Une régression linéaire est une projection. Mes observations sont un vecteur, avec une coordonnée par individu. Mes variables engendrent un sous-espace. Les moindres carrés cherchent son point le plus proche, et la condition est que les résidus soient perpendiculaires à chaque variable. Si je remplace les colonnes par des fonctions, ou par toutes les fonctions d'une observation, la même phrase me donne les séries de Fourier, puis l'espérance conditionnelle. La théorie sert à cela : une seule preuve pour tous ces cas. »
:::

## Récapitulatif {#S7}

:::resume
- Le plus proche : le reste est perpendiculaire.
- Coefficient : $\frac{\langle f, g\rangle}{\lVert g\rVert^2}$.
- Erreur : Pythagore.
- Orthonormée : chaque coefficient se calcule seul.
- $R^2$ : un cosinus au carré, qui ne baisse pas.
- Prévision au carré : l'espérance conditionnelle.
- Garantie : un sous-espace fermé.
:::

:::references
- [mit-18-102-notes] couvre : les points les plus proches dans un convexe fermé et les compléments orthogonaux (séance 17), les familles orthonormées (séances 14 et 15).
- [mit-18-102] couvre : la page du cours, avec les vidéos des séances.
:::
