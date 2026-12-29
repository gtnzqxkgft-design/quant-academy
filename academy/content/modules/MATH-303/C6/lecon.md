## Le café qui explose {#S1}

:::presentation
Une méthode peut être juste et donner un résultat absurde, simplement parce que le pas est trop grand. Ce chapitre explique pourquoi, donne la limite à ne pas dépasser, puis construit deux réponses : une méthode qui n'explose pas, et un programme qui règle son pas tout seul.
:::

:::objectifs
- Trouver le pas au-delà duquel Euler explose.
- Reconnaître une équation raide.
- Faire un pas d'Euler implicite.
- Mesurer l'erreur d'un pas sans connaître la solution.
- Programmer un réglage automatique du pas.
:::

## Le facteur de chaque pas {#S2}

:::propriete id=prop-limite titre="Stabilité d'Euler"
Pour $x' = -ax$, avec $a > 0$, chaque pas multiplie $x$ par $1 - ah$. Le calcul s'éteint quand $-1 < 1 - ah < 1$, c'est-à-dire quand $h < \frac{2}{a}$.
:::

:::demonstration de=prop-limite
Un pas d'Euler donne $x + h(-ax) = (1 - ah)x$. Après $n$ pas, on trouve $(1 - ah)^n x$. Cette suite tend vers 0 quand la taille du facteur est sous 1. Comme $ah > 0$, le facteur est déjà sous 1. Il reste à demander $1 - ah > -1$, soit $ah < 2$.
:::

:::attention
Entre $\frac{1}{a}$ et $\frac{2}{a}$, le calcul s'éteint en zigzag, alors que la vraie solution ne change pas de signe. Stable ne veut pas dire juste.
:::

:::point id=P1 type=nombre reponse="-0.2"
$x' = -6x$, avec un pas de 0,2. Par quel facteur Euler multiplie-t-il $x$ à chaque pas ?
:::

## Deux vitesses à la fois {#S3}

:::definition id=def-raide titre="Équation raide"
Une équation où une partie très rapide et une partie lente cohabitent. La partie rapide s'éteint vite, mais elle continue d'imposer un pas minuscule aux méthodes directes comme Euler ou Runge-Kutta 4.
:::

:::point id=P2 type=nombre reponse="0.005"
La partie la plus rapide d'une équation a un rythme de 400. Quel est le pas limite d'Euler ?
:::

## La pente d'arrivée {#S4}

:::propriete id=met-implicite titre="Euler implicite"
On cherche $y$ tel que $y = x + h f(y)$ : la pente est prise à l'arrivée. Pour $x' = -ax$, on trouve $y = \frac{x}{1 + ah}$. Ce facteur est entre 0 et 1 pour tout pas positif.
:::

:::demonstration de=met-implicite
$y = x - ahy$ donne $y + ahy = x$, donc $(1 + ah)y = x$. Comme $ah > 0$, on divise par un nombre plus grand que 1 : la taille diminue à chaque pas, quel que soit $h$.
:::

Si $f$ n'est pas affine, on cherche $y$ avec la méthode de Newton. Pour un système, chaque tour demande de résoudre un système linéaire.

:::point id=P3 type=nombre reponse="3"
$x' = -3x$, on est en 12, le pas vaut 1. Où mène un pas d'Euler implicite ?
:::

## Mesurer sans connaître la réponse {#S5}

:::propriete id=met-estimer titre="Estimer l'erreur d'un pas"
On fait un pas de $h$, puis, depuis le même départ, deux pas de $\frac{h}{2}$. L'écart entre les deux résultats donne l'ordre de grandeur de l'erreur. S'il dépasse la tolérance, on recommence depuis le même point, avec un pas plus court.
:::

:::point id=P4 type=nombre reponse="0.03"
Un pas donne 1,20. Deux demi-pas donnent 1,23. Quelle est l'erreur estimée ?
:::

## Régler le pas {#S6}

:::propriete id=met-regler titre="Choisir le pas suivant"
Si l'erreur d'un pas suit $h^q$, le pas qui respecte la tolérance est $h \left(\frac{tol}{err}\right)^{1/q}$. On garde une marge, souvent 0,9. Euler : $q = 2$. Runge-Kutta 4 : $q = 5$.
:::

:::demonstration de=met-regler
Si $err = Ch^q$, un pas de $rh$ donne une erreur $C r^q h^q = r^q\, err$. On veut $r^q\, err = tol$, donc $r = \left(\frac{tol}{err}\right)^{1/q}$.
:::

:::attention
La tolérance porte sur un pas. L'erreur finale peut être plus grande. On relance avec une tolérance dix fois plus petite, et l'on compare les deux arrivées.
:::

:::point id=P5 type=nombre reponse="0.15"
Euler, pas de 0,3. L'erreur du pas est 0,04, la tolérance 0,01. Quel pas la respecte tout juste ?
:::

## Comme un quant {#S7}

:::exemple titre="Un programme complet, à pas adaptatif"
Suis $x' = -50x + 50$, à partir de 3, jusqu'à $t = 1$, avec une tolérance de 0,001 par pas.

--- solution ---

```python
def f(x):
    return 50 - 50 * x

x, t, h = 3, 0, 0.01
n = 0
while t < 1:
    h = min(h, 1 - t)
    a = x + h * f(x)
    m = x + h / 2 * f(x)
    b = m + h / 2 * f(m)
    e = abs(b - a) + 1e-12
    if e < 0.001:
        x, t = b, t + h
        n += 1
    r = 0.9 * (0.001 / e) ** 0.5
    h = h * min(r, 2)
print(round(x, 2), n)
```

Le programme accepte 61 pas. Le plus petit vaut environ 0,0008, le plus grand environ 0,28. Vers la fin, dès que le pas devient trop long, l'écart remonte et le programme raccourcit : il oscille autour de la limite de stabilité.
:::

**Ton tour.** Change le rythme 50 en 500, et compte les pas acceptés. Que remarques-tu ?

## Récapitulatif {#S8}

:::resume
- Euler sur $x' = -ax$ : facteur $1 - ah$, pas limite $\frac{2}{a}$.
- Raide : la partie rapide impose son pas.
- Euler implicite : $\frac{x}{1 + ah}$, sans limite ici.
- Un pas contre deux demi-pas : l'écart mesure l'erreur.
- Nouveau pas : racine de tolérance sur erreur, pour Euler.
:::

:::references
- [driscoll-braun-fnc] couvre : les méthodes à pas adaptatif, les méthodes implicites et la stabilité ; en anglais.
- [mit-18-330] couvre : l'ordre et la stabilité des méthodes pour les équations différentielles ; en anglais.
:::
