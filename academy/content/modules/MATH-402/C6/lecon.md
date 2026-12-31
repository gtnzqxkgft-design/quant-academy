## Vibrer sur ses propres notes {#S1}

:::presentation
Une corde fixée aux deux bouts ne joue que certaines notes. Ce sont les valeurs propres d'un opérateur. Ce chapitre étudie les opérateurs compacts, que des tableaux finis approchent bien, puis démontre le théorème spectral. Il l'applique enfin au hasard : composantes principales et mouvement brownien.
:::

:::objectifs
- Trouver les valeurs propres d'un opérateur simple.
- Reconnaître un opérateur compact, et mesurer l'erreur d'un résumé.
- Énoncer et démontrer le théorème spectral.
- Interpréter les vecteurs propres d'une covariance.
:::

## Des fonctions qui gardent leur forme {#S2}

:::definition id=def-propre titre="Valeur propre, vecteur propre"
Un vecteur $e$ **non nul** est un **vecteur propre** de $A$ s'il existe un nombre $\lambda$ tel que $A e = \lambda e$. Le nombre $\lambda$ est la **valeur propre**. Quand $e$ est une fonction, on parle de fonction propre.
:::

:::propriete id=prop-corde titre="La corde fixée aux deux bouts"
Sur $[0 ; L]$, les solutions non nulles de $-u'' = \lambda u$ avec $u(0) = u(L) = 0$ sont les multiples de $\sin\left(\frac{n\pi x}{L}\right)$, avec $\lambda_n = \left(\frac{n\pi}{L}\right)^2$, pour $n = 1, 2, 3, \dots$
:::

:::demonstration de=prop-corde
On multiplie par $u$ et on intègre : $\lambda\int u^2 = -\int u'' u = \int u'^2$, car $u$ est nulle aux bouts. Donc $\lambda \geq 0$, et $\lambda = 0$ donnerait $u$ constante, donc nulle. Les solutions sont alors $a\cos(\sqrt{\lambda}\, x) + b\sin(\sqrt{\lambda}\, x)$. La condition en 0 donne $a = 0$. La condition en $L$ donne $\sqrt{\lambda}\, L = n\pi$.
:::

:::propriete id=prop-orthogonales titre="Valeurs propres d'un opérateur autoadjoint"
Si $A$ est autoadjoint, deux vecteurs propres de valeurs propres différentes sont orthogonaux.
:::

:::demonstration de=prop-orthogonales
Si $Ae = \lambda e$ et $Af = \mu f$, alors $\lambda\langle e, f\rangle = \langle Ae, f\rangle = \langle e, Af\rangle = \mu\langle e, f\rangle$. Comme $\lambda \neq \mu$, $\langle e, f\rangle = 0$.
:::

:::point id=P1 type=nombre reponse="16"
Sur $[0 ; \pi]$, on pose $Au = -u''$. Quelle est la valeur propre de $\sin(4x)$ ?
:::

## Des notes de plus en plus faibles {#S3}

:::definition id=def-compact titre="Opérateur compact"
$A$ est **compact** si, de toute suite bornée $f_n$, on peut extraire une sous-suite telle que $A f_n$ converge. Dans un espace de Hilbert, cela revient à dire que $A$ est limite, pour la norme, d'opérateurs de rang fini. Cette équivalence est admise ici.
:::

:::propriete id=prop-eteint titre="Les valeurs propres s'éteignent"
Soit $A$ compact, et $e_n$ une suite orthonormée de vecteurs propres, de valeurs propres $\lambda_n$. Alors $\lambda_n$ tend vers zéro.
:::

:::demonstration de=prop-eteint
Sinon, il existe $\delta > 0$ et une infinité d'indices tels que $|\lambda_n| \geq \delta$. Pour deux d'entre eux, $\lVert A e_n - A e_m\rVert^2 = \lambda_n^2 + \lambda_m^2 \geq 2\delta^2$. Ces images restent toutes à distance les unes des autres : aucune sous-suite ne converge. C'est contraire à la compacité.
:::

:::exemple titre="L'erreur d'un résumé"
$A$ est diagonal dans une base orthonormée, avec $|\lambda_1| \geq |\lambda_2| \geq \dots$ On garde les $N$ premières directions. Quelle est la norme de l'erreur ?

--- solution ---

L'erreur multiplie les $N$ premiers coefficients par 0, et les suivants par $\lambda_{N+1}, \lambda_{N+2}, \dots$ C'est un opérateur diagonal : sa norme est le plus grand facteur, $|\lambda_{N+1}|$. On ne peut pas faire mieux avec un opérateur de rang $N$. Ce dernier point est admis ici.
:::

:::attention
Un opérateur à noyau, avec $\int\int k(x, y)^2\, dx\, dy$ finie, est compact. L'identité d'un espace de dimension infinie ne l'est pas, ni la multiplication par $x$ sur $[0 ; 1]$.
:::

:::point id=P2 type=nombre reponse="0.0625"
Les valeurs propres de $A$ sont $\frac{1}{n^2}$. On garde les 3 premières directions. Quelle est la norme de l'erreur ?
:::

## Un tableau réduit à sa diagonale {#S4}

:::propriete id=prop-spectral titre="Théorème spectral, cas compact autoadjoint"
Soit $A$ compact et autoadjoint sur un espace de Hilbert $H$. Il existe une suite orthonormée, finie ou infinie, de vecteurs propres $e_n$, de valeurs propres réelles $\lambda_n$ non nulles, telle que $A f = \sum_n \lambda_n\langle f, e_n\rangle e_n$ pour toute $f$. Avec une base du noyau de $A$, on obtient une base de $H$.
:::

:::demonstration de=prop-spectral
**Un vecteur propre.** Soit $a = \lVert A\rVert$, supposé non nul. On choisit $f_n$ de norme 1 avec $\lVert A f_n\rVert$ qui tend vers $a$. Alors $\lVert A^2 f_n - a^2 f_n\rVert^2 = \lVert A^2 f_n\rVert^2 - 2a^2\lVert A f_n\rVert^2 + a^4 \leq a^2(a^2 - \lVert A f_n\rVert^2)$, qui tend vers zéro. Comme $A$ est compact, une sous-suite de $A^2 f_n$ converge, donc $f_n$ aussi, vers un $e$ de norme 1, avec $A^2 e = a^2 e$. Ainsi $(A - aI)(A + aI)e = 0$ : ou bien $Ae = -ae$, ou bien $(A + aI)e$ est un vecteur propre de valeur propre $a$.

**La suite.** Si $f$ est orthogonal à $e$, $\langle Af, e\rangle = \langle f, Ae\rangle = 0$ : $A$ conserve l'espace orthogonal à $e$. On y recommence. Les $|\lambda_n|$ décroissent, et tendent vers zéro. Si $f$ est orthogonal à tous les $e_n$, alors $\lVert Af\rVert \leq |\lambda_n|\, \lVert f\rVert$ pour tout $n$, donc $Af = 0$.
:::

:::exemple titre="Une fonction d'opérateur"
$A$ est compact, autoadjoint, avec des valeurs propres positives. Construire un opérateur $B$ tel que $B^2 = A$.

--- solution ---

On pose $B f = \sum_n \sqrt{\lambda_n}\, \langle f, e_n\rangle e_n$. Alors $B e_n = \sqrt{\lambda_n}\, e_n$, et $B^2 e_n = \lambda_n e_n$. On définit de même $e^{-tA}$, qui donne la solution de l'équation de la chaleur quand $-A$ est la dérivée seconde.
:::

:::point id=P3 type=nombre reponse="81"
$A e = 3e$. Quelle est la valeur propre de $A^4$ sur $e$ ?
:::

## Le hasard en quelques notes {#S5}

:::definition id=def-covariance titre="Opérateur de covariance"
Soit $X_t$ une courbe au hasard sur $[0 ; 1]$, de moyenne nulle et de carré intégrable. Son **opérateur de covariance** a pour noyau $c(s, t) = E(X_s X_t)$. Il est compact, autoadjoint, et ses valeurs propres sont positives.
:::

:::propriete id=prop-karhunen titre="Décomposition de Karhunen-Loève"
Soient $e_n$ les fonctions propres de la covariance, et $Z_n = \int_0^1 X_t\, e_n(t)\, dt$. Alors $X_t = \sum_n Z_n e_n(t)$, avec $E(Z_n Z_m) = 0$ si $n \neq m$, et $E(Z_n^2) = \lambda_n$.
:::

:::demonstration de=prop-karhunen
$E(Z_n Z_m) = \int\int E(X_s X_t)\, e_n(s) e_m(t)\, ds\, dt = \langle C e_n, e_m\rangle = \lambda_n\langle e_n, e_m\rangle$. La convergence de la série, dans $L^2$, vient de la décomposition de chaque courbe dans une base orthonormée.
:::

:::propriete id=prop-brownien titre="Le mouvement brownien"
Pour $c(s, t) = \min(s, t)$ sur $[0 ; 1]$, les fonctions propres sont $\sqrt{2}\sin\left((n - \tfrac{1}{2})\pi t\right)$, et $\lambda_n = \frac{4}{(2n - 1)^2\pi^2}$.
:::

:::demonstration de=prop-brownien
L'équation est $\int_0^t s\, e(s)\, ds + t\int_t^1 e(s)\, ds = \lambda e(t)$. On dérive : $\int_t^1 e(s)\, ds = \lambda e'(t)$. On dérive encore : $-e(t) = \lambda e''(t)$. De plus, $e(0) = 0$ et $e'(1) = 0$. C'est une corde fixée à gauche, et libre à droite.
:::

:::python
```python
from math import pi

L = [1/((k-0.5)*pi)**2
     for k in range(1, 2001)]
for n in (1, 2, 5, 20):
    print(n, round(2*sum(L[:n]), 3))
```
```sortie
1 0.811
2 0.901
5 0.96
20 0.99
```
:::

:::point id=P4 type=nombre reponse="70" unite="%"
Les valeurs propres d'une covariance sont 7, 2 et 1. Quelle part de la variance porte la première direction ?
:::

## Comme à l'oral {#S6}

:::exemple titre="« Résumez ce module en deux minutes »"
On te demande le fil qui relie les six chapitres, et pourquoi un futur analyste devrait s'y intéresser.

--- solution ---

« Une fonction est un vecteur, dans un espace où l'on mesure des angles. On y projette, ce qui donne la régression et l'espérance conditionnelle. On y choisit une base d'ondes, ce qui donne la compression. On y fait agir des opérateurs, et l'on découvre que certains amplifient le bruit. On y représente chaque mesure par un vecteur : un prix devient un produit scalaire. Enfin, le théorème spectral trouve les directions naturelles d'un problème. Ce sont les notes d'une corde, ou les trois grands mouvements d'une courbe de taux. »
:::

## Récapitulatif {#S7}

:::resume
- Fonction propre : une forme conservée, à un nombre près.
- Corde : fréquences proportionnelles à 1, 2, 3.
- Compact : des tableaux finis l'approchent.
- Erreur d'un résumé : la première valeur jetée.
- Théorème spectral : une base orthonormée de vecteurs propres.
- Covariance : les composantes principales.
- Brownien : 81 % sur une seule arche.
:::

:::references
- [mit-18-102-notes] couvre : les opérateurs compacts (séance 20), le spectre des opérateurs autoadjoints (séance 21), le théorème spectral (séance 22).
- [gordon-tambour-1992] couvre : deux tambours différents, avec les mêmes notes.
- [bliss-courbe-1997] couvre : les trois facteurs de la courbe des taux.
- [arxiv-brownien-kl] couvre : les valeurs propres du mouvement brownien.
:::
