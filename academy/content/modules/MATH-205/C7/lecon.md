## Un milliard de noms {#S1}

:::presentation
Combien de temps prendra un calcul, si les données sont mille fois plus nombreuses ? Et que devient une quantité qui dépend de sa valeur d'hier, ou des deux dernières ? Ce chapitre répond aux deux questions : comparer des croissances, puis résoudre des récurrences.
:::

:::objectifs
- Prévoir l'effet d'un changement de taille.
- Utiliser la notation $O$ sans se tromper sur son sens.
- Trouver le point fixe d'une récurrence, et dire s'il attire ou repousse.
- Résoudre une récurrence linéaire d'ordre deux.
:::

## Et si c'était dix fois plus gros ? {#S2}

:::methode titre="Changer d'échelle"
1. Écris le temps comme une puissance de $n$.
2. Remplace $n$ par $kn$.
3. Fais sortir $k$ : un temps en $n^p$ est multiplié par $k^p$.
:::

:::point id=P1 type=nombre reponse="4"
Un programme met un temps proportionnel à $n^2$. On double $n$. Par combien le temps est-il multiplié ?
:::

## Ne garder que l'essentiel {#S3}

:::definition id=def-grando titre="Notation O"
On dit que $f(n)$ est en $O(g(n))$ s'il existe un nombre $C$ et un rang à partir duquel $f(n) \leq C \times g(n)$. Autrement dit : à un facteur près, $f$ ne grandit pas plus vite que $g$. C'est une borne supérieure.
:::

:::propriete id=prop-ordre titre="L'ordre des croissances"
Du plus lent au plus rapide : $\ln n$, puis $n$, $n \ln n$, $n^2$, $n^3$, et enfin $2^n$. Toute exponentielle de base plus grande que $1$ finit par dépasser toute puissance de $n$.
:::

:::demonstration de=prop-ordre
Comparons $2^n$ et $n^p$. Quand $n$ passe à $n + 1$, $2^n$ est multiplié par $2$, et $n^p$ par $(1 + \frac{1}{n})^p$, qui tend vers $1$. À partir d'un certain rang, ce facteur est plus petit que $1{,}5$. Le rapport de $n^p$ à $2^n$ est alors multiplié à chaque pas par moins de $0{,}75$ : il tend vers $0$.
:::

:::point id=P2 type=nombre reponse="3"
$4n^3 + 9n + 1$ est en $O(n^k)$. Quel est le plus petit $k$ possible ?
:::

## Couper en deux {#S4}

:::propriete id=prop-dichotomie titre="Recherche par moitiés"
Dans une liste triée, $k$ essais suffisent pour trouver un élément parmi $2^k - 1$. Le nombre d'essais est donc en $O(\ln n)$.
:::

:::demonstration de=prop-dichotomie
Par récurrence. Avec un essai, on traite une liste d'un seul nom. Supposons que $k$ essais suffisent pour $2^k - 1$ noms. Pour $2^{k+1} - 1$ noms, on ouvre celui du milieu : de chaque côté, il en reste $2^k - 1$. Un essai de plus suffit donc.
:::

:::point id=P3 type=nombre reponse="5"
Combien de fois faut-il couper $32$ en deux pour arriver à $1$ ?
:::

## Multiplier, puis ajouter {#S5}

:::propriete id=prop-affine titre="Récurrence d'ordre un"
Soit $u_{n+1} = a u_n + b$, avec $a \neq 1$. Le point fixe est $\ell = \frac{b}{1 - a}$, et $u_n = \ell + a^n (u_0 - \ell)$. Si $a$ est entre $-1$ et $1$, la suite tend vers $\ell$. Si $a > 1$, elle s'en éloigne, sauf si elle en part.
:::

:::demonstration de=prop-affine
On retire $\ell = a\ell + b$ de $u_{n+1} = a u_n + b$ : il reste $u_{n+1} - \ell = a (u_n - \ell)$. L'écart est donc une suite géométrique de raison $a$, et il vaut $a^n (u_0 - \ell)$ au rang $n$.
:::

:::point id=P4 type=nombre reponse="8"
Quelle est la valeur immobile de $u_{n+1} = 0{,}5\,u_n + 4$ ?
:::

## Deux souvenirs au lieu d'un {#S6}

:::propriete id=prop-caracteristique titre="Équation caractéristique"
Soit $u_{n+2} = p u_{n+1} + q u_n$. Si l'équation $r^2 = pr + q$ a deux racines différentes $r_1$ et $r_2$, toutes les solutions s'écrivent $u_n = A r_1^n + B r_2^n$. Les deux premiers termes donnent $A$ et $B$.
:::

:::demonstration de=prop-caracteristique
Si $r^2 = pr + q$, on multiplie par $r^n$ : $r^{n+2} = p r^{n+1} + q r^n$, donc $r^n$ est solution. Une somme de solutions, multipliées par des nombres, est encore solution. Enfin, le système $A + B = u_0$ et $A r_1 + B r_2 = u_1$ a une seule solution, car $r_1 \neq r_2$. Et deux suites qui ont les deux mêmes premiers termes et la même récurrence sont égales.
:::

:::point id=P5 type=nombre reponse="8"
$u_0 = 1$, $u_1 = 1$ et $u_{n+2} = u_{n+1} + u_n$. Combien vaut $u_5$ ?
:::

## Qui gagne à la longue ? {#S7}

:::propriete id=prop-double titre="Racine double"
Si l'équation caractéristique n'a qu'une racine $r$, non nulle, les solutions s'écrivent $u_n = (A + Bn) r^n$.
:::

:::demonstration de=prop-double
Une racine double veut dire $p = 2r$ et $q = -r^2$. Vérifions $n r^n$ : $p (n+1) r^{n+1} + q n r^n = 2(n+1) r^{n+2} - n r^{n+2} = (n + 2) r^{n+2}$. C'est bien le terme de rang $n + 2$. On conclut comme avant, avec $A = u_0$ et $(A + B) r = u_1$.
:::

C'est la même histoire que pour l'équation différentielle $y'' = 2ry' - r^2 y$, dont les solutions sont $(A + Bx) e^{rx}$.

:::point id=P6 type=nombre reponse="3"
$u_n = 3^n + 5 \times 2^n$. Quand $n$ est très grand, par combien chaque terme est-il à peu près multiplié ?
:::

## Comme un quant {#S8}

:::exemple titre="La formule de Fibonacci"
$F_0 = 0$, $F_1 = 1$ et $F_{n+2} = F_{n+1} + F_n$. Donne une valeur approchée de $F_{20}$.

--- solution ---

1. $r^2 = r + 1$ a pour racines $r_1 = \frac{1 + \sqrt{5}}{2} \approx 1{,}618$ et $r_2 = \frac{1 - \sqrt{5}}{2} \approx -0{,}618$.
2. $A + B = 0$ et $Ar_1 + Br_2 = 1$ : $A = \frac{1}{\sqrt{5}}$, et $B$ est l'opposé.
3. $r_2^{20}$ est minuscule : $F_{20} \approx \frac{r_1^{20}}{\sqrt{5}}$.
4. On trouve $6\,765$, à moins d'un dix-millième près.
:::

**Ton tour.** Avec Python, écris une boucle qui calcule ta dette mois après mois, en partant de $999$ €, puis de $1\,001$ €, avec $5\,\%$ d'intérêts et $50$ € remboursés. Combien de mois faut-il pour que la différence devienne spectaculaire ?

## Récapitulatif {#S9}

:::resume
- Un temps en $n^p$ : $k$ fois plus de données, $k^p$ fois plus long.
- $O$ : « au plus », à un facteur près.
- Couper en deux : un logarithme.
- Ordre un : point fixe, puis écart.
- Ordre deux : on essaie $r^n$.
- À la longue, la plus grande racine gagne.
:::

:::references
- [mit-6-042j] couvre : notation $O$ et récurrences linéaires ; en anglais.
- [lehman-mcs] couvre : les chapitres sur les sommes, les croissances et les récurrences ; en anglais.
:::
