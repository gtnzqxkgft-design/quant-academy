## En route pour Mars {#S1}

:::presentation
Tu as déjà fait quelques pas d'Euler à la main. Ici, tu les programmes, puis tu les améliores : une pente au milieu, puis quatre pentes par pas. Tu apprends aussi à avancer plusieurs grandeurs ensemble, et à surveiller un calcul dont personne ne connaît la réponse.
:::

:::objectifs
- Programmer Euler, le point milieu et Runge-Kutta 4.
- Comparer leurs erreurs à travail égal.
- Transformer une équation d'ordre 2 en deux équations d'ordre 1.
- Repérer une dérive grâce à une quantité qui devrait rester fixe.
:::

## Un pas, puis un autre {#S2}

:::propriete id=met-euler titre="Méthode d'Euler"
Pour $x' = f(t, x)$ et un pas $h$ : $x_{n+1} = x_n + h\, f(t_n, x_n)$, puis $t_{n+1} = t_n + h$. La pente se calcule avec les valeurs du **début** du pas.
:::

:::point id=P1 type=nombre reponse="3.6"
$x' = 2x$, on est en $x = 3$, le pas vaut 0,1. Où mène un pas d'Euler ?
:::

## La pente du milieu {#S3}

:::propriete id=met-milieu titre="Méthode du point milieu"
On calcule la pente $a$ au départ. On va voir au milieu : $m = x + \frac{h}{2} a$. On prend la pente à cet endroit, et l'on fait le pas entier depuis le départ : $x + h f(m)$.
:::

:::demonstration de=met-milieu
Pour une fonction lisse, $x(t + h) = x(t) + h x'(t) + \frac{h^2}{2} x''(t)$, à un terme en $h^3$ près. La pente au milieu vaut $x'(t) + \frac{h}{2} x''(t)$, à un terme en $h^2$ près. Multipliée par $h$, elle redonne les deux premiers termes. L'erreur d'un pas suit $h^3$ : après $\frac{T}{h}$ pas, l'erreur totale suit $h^2$.
:::

:::point id=P2 type=nombre reponse="6.5"
$x' = x$, on est en 4, le pas vaut 0,5. Où mène la méthode du point milieu ?
:::

## Quatre pentes {#S4}

:::propriete id=met-rk4 titre="Runge-Kutta 4"
Quatre pentes : $a$ au départ ; $b$ au milieu, atteinte avec $a$ ; $c$ au milieu, atteinte avec $b$ ; $d$ à l'arrivée, atteinte avec $c$. Puis $x + \frac{h}{6}(a + 2b + 2c + d)$.
:::

Si la pente ne dépend que du temps, $b = c$, et l'on retrouve la formule de Simpson.

:::point id=P3 type=nombre reponse="1.2"
Les quatre pentes valent 1, 2, 2 et 3. Le pas vaut 0,6. De combien $x$ augmente-t-il ?
:::

## À travail égal {#S5}

:::propriete id=prop-ordres titre="Ordre et prix de chaque méthode"
Euler : une pente par pas, erreur en $h$. Point milieu : deux pentes, erreur en $h^2$. Runge-Kutta 4 : quatre pentes, erreur en $h^4$. Ces ordres supposent une pente assez lisse.
:::

:::attention
Un moteur qui s'éteint, un choc, un tirage au hasard : la pente saute, et l'ordre s'effondre. On fait alors tomber un pas exactement à l'instant du saut.
:::

:::point id=P4 type=nombre reponse="0.0002"
Avec Runge-Kutta 4, l'erreur est de 0,0032. Tu divises le pas par 2. Quelle erreur attends-tu ?
:::

## Plusieurs nombres à la fois {#S6}

:::propriete id=met-systeme titre="D'une équation d'ordre 2 à deux équations"
$x'' = g(t, x, x')$ s'écrit avec la vitesse $v = x'$ : $x' = v$ et $v' = g(t, x, v)$. On calcule **toutes** les pentes avec les anciennes valeurs, puis on change toutes les valeurs.
:::

:::python
```python
x, v, h = 1, 0, 0.1
for i in range(10):
    a, b = v, -x
    x, v = x + h * a, v + h * b
print(round(x, 3), round(v, 3))
```
```sortie
0.571 -0.883
```
:::

:::point id=P5 type=nombre reponse="12" unite="m"
Une balle est à 10 m et monte à 4 m/s. Où Euler la place-t-il après un pas d'une demi-seconde ?
:::

## Le détecteur d'erreur {#S7}

:::propriete id=prop-energie titre="La dérive d'Euler sur un ressort"
Pour $x' = v$ et $v' = -x$, la quantité $x^2 + v^2$ est constante. Un pas d'Euler la multiplie par $1 + h^2$.
:::

:::demonstration de=prop-energie
Sa dérivée est $2x x' + 2v v' = 2xv - 2vx = 0$ : elle ne change pas. Après un pas d'Euler, elle vaut $(x + hv)^2 + (v - hx)^2 = x^2 + v^2 + h^2(v^2 + x^2)$, car les termes $2hxv$ s'annulent. C'est $(1 + h^2)(x^2 + v^2)$.
:::

:::point id=P6 type=nombre reponse="101"
On part de $(6 \,; 8)$. Un pas d'Euler de 0,1 mène à $(6{,}8 \,; 7{,}4)$. Que vaut maintenant $x^2 + v^2$ ?
:::

## Comme un quant {#S8}

:::exemple titre="Choisir et vérifier"
Tu dois simuler une dette, une fusée et un cours de bourse. Quelle méthode, et quelle vérification ?

--- solution ---

1. **La dette** : la pente est lisse. Runge-Kutta 4, comparé à la formule exacte, qui existe ici.
2. **La fusée** : Runge-Kutta 4 par morceaux, avec un pas qui tombe à l'extinction du moteur. On surveille l'énergie quand le moteur est éteint.
3. **Le cours de bourse** : un pas simple, avec un tirage au hasard, et des milliers de trajectoires. On vérifie la moyenne et l'écart-type.
:::

**Ton tour.** Reprends le programme du ressort. Fais cent pas, et affiche $x^2 + v^2$. De combien s'éloigne-t-il de 1 ?

## Récapitulatif {#S9}

:::resume
- Euler : la pente du départ, erreur en $h$.
- Point milieu : erreur en $h^2$.
- Runge-Kutta 4 : quatre pentes, erreur en $h^4$.
- Ordre 2 : position et vitesse ensemble.
- Toutes les pentes d'abord, puis tout avancer.
- Une quantité fixe qui bouge : le calcul dérive.
:::

:::references
- [driscoll-braun-fnc] couvre : les problèmes à valeur initiale, Euler et les méthodes de Runge-Kutta ; en anglais.
- [mit-18-330] couvre : les équations différentielles ordinaires, l'ordre et la stabilité ; en anglais.
:::
