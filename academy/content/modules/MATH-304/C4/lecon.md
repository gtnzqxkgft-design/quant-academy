## Un carré fait de vagues {#S1}

:::presentation
Un son, une marée, un battement de cœur : beaucoup de signaux se répètent. Une série de Fourier les décompose en ondes simples, chacune avec sa fréquence et son amplitude. C'est la base du traitement du son et des images, et l'outil qui résoudra l'équation de la chaleur au chapitre 6.
:::

:::objectifs
- Lire une somme d'ondes : rang, amplitude, période.
- Calculer les coefficients de Fourier d'un créneau.
- Prévoir la vitesse à laquelle les coefficients diminuent.
- Appliquer l'égalité de Parseval.
:::

## Lire une somme d'ondes {#S2}

:::definition id=def-serie titre="Série de Fourier"
Pour un signal $f$ de période $2\pi$, on écrit
$$f(x) = \frac{a_0}{2} + a_1 \cos x + b_1 \sin x + a_2 \cos(2x) + b_2 \sin(2x) + \cdots$$
Le terme constant $\dfrac{a_0}{2}$ est la moyenne du signal. L'onde de rang $n$ va $n$ fois plus vite que l'onde de base : on l'appelle l'harmonique de rang $n$.
:::

Pour un signal de période $T$, on remplace $nx$ par $\dfrac{2\pi n t}{T}$. L'harmonique de rang $n$ a pour fréquence $\dfrac{n}{T}$.

:::point id=P1 type=nombre reponse="4"
$f(x) = 6 \sin x + 2 \sin(3x)$. Combien vaut $f\left(\dfrac{\pi}{2}\right)$ ?
:::

## Extraire une onde {#S3}

:::propriete id=prop-orthogonalite titre="Orthogonalité et coefficients"
Sur un tour complet, l'intégrale du produit de deux ondes différentes est nulle, et celle de $\sin^2(nx)$ ou de $\cos^2(nx)$ vaut $\pi$, pour $n \geq 1$. Donc
$$a_n = \frac{1}{\pi} \int_{-\pi}^{\pi} f(x) \cos(nx) \, \mathrm{d}x, \qquad b_n = \frac{1}{\pi} \int_{-\pi}^{\pi} f(x) \sin(nx) \, \mathrm{d}x.$$
:::

:::demonstration de=prop-orthogonalite
On part de $\sin(mx) \sin(nx) = \dfrac{\cos((m-n)x) - \cos((m+n)x)}{2}$. Si $m \neq n$, chaque cosinus fait un nombre entier de tours : son intégrale est nulle. Si $m = n$, le premier cosinus vaut 1, et l'intégrale vaut $\dfrac{2\pi}{2} = \pi$. Le calcul est semblable pour deux cosinus. Le produit d'un sinus et d'un cosinus est impair, donc d'intégrale nulle. On multiplie alors la série par $\sin(nx)$ et on intègre terme à terme : il ne reste que $b_n \pi$. On suppose ici que l'on peut intégrer terme à terme, ce qui est vrai pour une série qui converge uniformément.
:::

:::exemple titre="Le créneau"
$f$ vaut 1 sur $]0 \,; \pi[$ et $-1$ sur $]-\pi \,; 0[$.

--- solution ---

$f$ est impaire : tous les $a_n$ sont nuls. Et $b_n = \dfrac{2}{\pi} \int_0^{\pi} \sin(nx) \, \mathrm{d}x = \dfrac{2}{\pi} \times \dfrac{1 - \cos(n\pi)}{n}$. Pour $n$ pair, $b_n = 0$. Pour $n$ impair, $b_n = \dfrac{4}{n\pi}$.
:::

Ce programme calcule ces coefficients sans aucune primitive, en découpant l'intervalle.

```python
from math import pi, sin

def b(n, pas=1000):
    h = pi / pas
    s = 0
    for k in range(pas):
        x = (k + 0.5) * h
        s += sin(n * x) * h
    return 2 / pi * s

for n in range(1, 6):
    print(n, round(b(n), 3))
```

:::point id=P2 type=nombre reponse="-3"
$f(x) = 5 \sin(2x) - 3 \sin(7x)$. Combien vaut $\dfrac{1}{\pi} \displaystyle\int_{-\pi}^{\pi} f(x) \sin(7x) \, \mathrm{d}x$ ?
:::

## Prévoir l'allure {#S4}

:::propriete id=thm-dirichlet titre="Convergence (théorème de Dirichlet)"
Si $f$ est périodique, et si $f$ et sa dérivée sont continues par morceaux, sa série de Fourier converge en tout point. Là où $f$ est continue, elle converge vers $f(x)$. À un saut, elle converge vers le milieu du saut.
:::

Ce théorème est admis ici. Trois réflexes évitent beaucoup de calculs :

- $f$ paire : seulement des cosinus. $f$ impaire : seulement des sinus.
- Un saut : les coefficients diminuent comme $\dfrac{1}{n}$.
- Aucun saut, mais des angles : ils diminuent comme $\dfrac{1}{n^2}$.

:::attention
Près d'un saut, la somme de $n$ ondes dépasse toujours d'environ 9 % de la hauteur du saut. Ajouter des ondes rend cette pointe plus étroite, pas moins haute.
:::

:::point id=P3 type=nombre reponse="7"
Un signal saute de 3 à 11. Vers quelle valeur va sa série de Fourier, à l'endroit du saut ?
:::

## Répartir l'énergie {#S5}

:::propriete id=thm-parseval titre="Égalité de Parseval"
La puissance moyenne d'un signal est la somme des puissances de ses ondes :
$$\frac{1}{2\pi} \int_{-\pi}^{\pi} f(x)^2 \, \mathrm{d}x = \left(\frac{a_0}{2}\right)^2 + \frac{1}{2} \sum_{n \geq 1} \left(a_n^2 + b_n^2\right).$$
:::

:::demonstration de=thm-parseval
On développe le carré de la série. Les produits de deux ondes différentes ont une moyenne nulle. Il reste le carré de la constante et, pour chaque onde, son amplitude au carré fois la moyenne de $\sin^2$ ou de $\cos^2$, qui vaut $\dfrac{1}{2}$.
:::

:::exemple titre="Une somme infinie"
Applique l'égalité au créneau.

--- solution ---

Sa puissance vaut 1. Donc $1 = \dfrac{1}{2} \times \dfrac{16}{\pi^2} \left(1 + \dfrac{1}{9} + \dfrac{1}{25} + \cdots\right)$, et la somme entre parenthèses vaut $\dfrac{\pi^2}{8}$.
:::

:::point id=P4 type=nombre reponse="20"
Quelle est la puissance moyenne de $6 \sin x + 2 \cos(5x)$ ?
:::

## Comme en examen {#S6}

:::methode titre="Trouver une série de Fourier"
1. Tracer le signal sur deux périodes. Y a-t-il une symétrie, des sauts ?
2. Calculer la moyenne : c'est $\dfrac{a_0}{2}$.
3. Couper l'intégrale là où la formule de $f$ change.
4. Contrôler la vitesse de décroissance et une valeur simple.
:::

:::exemple titre="Dent de scie et somme des inverses des carrés"
$f(x) = x$ sur $]-\pi \,; \pi[$, avec $b_n = \dfrac{2(-1)^{n+1}}{n}$.

--- solution ---

$\dfrac{1}{2\pi} \int_{-\pi}^{\pi} x^2 \, \mathrm{d}x = \dfrac{\pi^2}{3}$, et les ondes apportent $\dfrac{1}{2} \sum \dfrac{4}{n^2}$. Donc $1 + \dfrac{1}{4} + \dfrac{1}{9} + \cdots = \dfrac{\pi^2}{6}$.
:::

## Récapitulatif {#S7}

:::resume
- Un signal périodique est une moyenne plus des ondes.
- Pour extraire une onde : multiplier par elle, puis intégrer.
- Créneau : $\frac{4}{n\pi}$ pour les rangs impairs.
- À un saut, la série vise le milieu.
- Parseval : les puissances des ondes s'ajoutent.
:::

:::references
- [mit-18-03] couvre : les séries de Fourier, leurs coefficients et leurs propriétés.
- [boas-methods] couvre : les séries de Fourier et le théorème de Parseval ; ouvrage non vérifié en ligne.
:::
