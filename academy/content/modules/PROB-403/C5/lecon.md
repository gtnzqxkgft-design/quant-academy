## Comparer sans bruit {#S1}

:::presentation
Le hasard laisse des trous. Des points choisis avec soin font parfois bien mieux. Et pour mesurer comment un prix réagit, il faut garder le même hasard des deux côtés de la comparaison.
:::

:::objectifs
- Construire une suite de points bien répartis.
- Dire quand elle bat le hasard, et mesurer sa précision.
- Mesurer un delta avec deux prix simulés.
- Expliquer pourquoi il faut garder les mêmes tirages.
:::

## Des points bien répartis {#S2}

:::definition id=def-vdc titre="Suite de van der Corput"
On écrit le numéro $n$ en base 2, puis on retourne ses chiffres derrière la virgule. Le premier chiffre lu compte $1/2$, le deuxième $1/4$, et ainsi de suite.

0,5 ; 0,25 ; 0,75 ; 0,125 ; 0,625 ; 0,375 ; 0,875 …
:::

:::definition id=def-halton titre="Suite de Halton"
Une base différente pour chaque direction : 2, 3, 5, 7… En dimension 2, le point numéro $n$ utilise la base 2 pour la largeur, et la base 3 pour la hauteur.
:::

:::point id=P1 type=nombre reponse="0,4375"
Le numéro 14 s'écrit 1110 en base 2. Quel est ce point de la suite ?
:::

## Combien y gagne-t-on ? {#S3}

:::propriete id=prop-qmc titre="Vitesse du quasi-Monte Carlo"
Avec $n$ points réguliers en dimension $d$, l'erreur est au plus de l'ordre de $\dfrac{(\ln n)^d}{n}$, pour une fonction assez régulière. Au hasard, elle est de l'ordre de $\dfrac{1}{\sqrt{n}}$.

Résultat admis. En petite dimension, on gagne beaucoup. En grande dimension, la garantie ne dit plus grand-chose.
:::

:::attention
La formule habituelle de l'erreur standard ne s'applique pas à ces points : ils ne sont pas indépendants. On décale toute la suite au hasard, plusieurs fois, et l'on compare les moyennes obtenues.
:::

:::point id=P2 type=nombre reponse="0,02"
Points réguliers, cas favorable. Erreur de 0,06 € avec 500 points. Avec 3 fois plus de points, environ, en € ?
:::

## Mesurer une pente {#S4}

:::propriete id=prop-centree titre="Différence centrée"
$P(S)$ : le prix pour un cours $S$. Pour un petit pas $h$ :

$$\frac{P(S + h) - P(S - h)}{2h}$$

L'erreur suit $h^2$. D'un seul côté, elle suit $h$.
:::

:::demonstration de=prop-centree
Autour de $S$, $P(S + h) \approx P + h P' + h^2 P''/2$ et $P(S - h) \approx P - h P' + h^2 P''/2$, avec des restes en $h^3$. En soustrayant, les termes en $h^2$ disparaissent. Il reste $2 h P'$, à un reste en $h^3$ près. On divise par $2h$.
:::

:::point id=P3 type=nombre reponse="0,5"
Une option vaut 6,20 € si l'action est à 52 €, et 4,20 € si elle est à 48 €. Delta à 50 € ?
:::

## Les mêmes tirages {#S5}

:::propriete id=met-delta titre="Méthode"
1. Tirer les nombres au hasard, et les garder.
2. Calculer les deux prix avec ces mêmes nombres.
3. Faire la différence.
4. Diviser par l'écart entre les deux cours.
:::

:::propriete id=prop-memes titre="Variance d'une différence"
Deux gains de même variance $\sigma^2$ et de corrélation $\rho$ ont une différence de variance $2 \sigma^2 (1 - \rho)$. Avec les mêmes tirages, $\rho$ est proche de 1.
:::

:::demonstration de=prop-memes
La variance de $A - B$ vaut $\mathrm{Var}(A) + \mathrm{Var}(B) - 2 \, \mathrm{Cov}(A, B)$, soit $\sigma^2 + \sigma^2 - 2 \rho \sigma^2$.
:::

:::point id=P4 type=nombre reponse="0,2"
Deux simulations indépendantes : erreurs de 0,06 € et 0,08 €. Pas de 0,25 €. Erreur sur le delta ?
:::

## Comme un quant {#S6}

La moyenne de $x^2$ entre 0 et 1 vaut $1/3$. Comparons les deux sortes de points :

```python
from random import random, seed

def point(n):
    x, p = 0, 0.5
    while n > 0:
        x += p * (n % 2)
        n //= 2
        p /= 2
    return x

seed(1)
for n in [15, 255, 4095]:
    a = b = 0
    for i in range(1, n + 1):
        a += point(i) ** 2
        b += random() ** 2
    e = abs(a / n - 1/3)
    f = abs(b / n - 1/3)
    print(n, round(e, 5), round(f, 5))
```

La première erreur appartient à la suite, la seconde au hasard.

:::exemple titre="Refaire les tirages, ou les garder ?"
Chaque gain a une variance de 100. On utilise 10 000 trajectoires et un pas de 0,5 €. Quelle erreur sur le delta, avec des tirages refaits ? Avec les mêmes, si la corrélation vaut 0,9998 ?

--- solution ---

Refaits : variance de la différence $200$, erreur $\sqrt{200 / 10\,000} \approx 0{,}14$ €. On divise par $2 \times 0{,}5 = 1$ : environ 0,14.

Les mêmes : variance $200 \times 0{,}0002 = 0{,}04$, erreur $\sqrt{0{,}04 / 10\,000} = 0{,}002$. C'est 70 fois mieux, pour le même temps de calcul.
:::

## Récapitulatif {#S7}

:::resume
- Point régulier : le numéro en base 2, retourné.
- Une suite par direction.
- Grand gain en petite dimension, sans saut.
- Delta : différence des deux prix ÷ $2h$.
- Mêmes tirages des deux côtés, sinon un petit pas fait exploser le bruit.
:::

:::references
- [hull-options] couvre : suites quasi aléatoires et calcul des sensibilités par simulation ; ouvrage non vérifié en ligne.
- [python-tutoriel-fr] couvre : les boucles et les fonctions des programmes.
:::
