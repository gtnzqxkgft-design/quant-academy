## Des flèches partout {#S1}

:::presentation
Une température donne un nombre en chaque point de l'espace. Un vent donne une flèche en chaque point. Ces champs décrivent la chaleur, les fluides, l'électricité et la gravité. Ce chapitre présente les outils qui les étudient, tous construits avec des dérivées partielles.
:::

:::objectifs
- Calculer un gradient dans l'espace et dire ce qu'il montre.
- Calculer une divergence et un rotationnel.
- Dire ce que chacun mesure, avec une image simple.
- Calculer un laplacien et relier les opérateurs entre eux.
:::

:::definition id=def-champ titre="Champ scalaire, champ de vecteurs"
Un **champ scalaire** associe un nombre à chaque point : la température, l'altitude, la pression. Un **champ de vecteurs** associe un vecteur à chaque point : la vitesse d'un fluide, une force.
:::

## Le gradient dans l'espace {#S2}

:::definition id=def-gradient titre="Gradient"
Le gradient d'un champ scalaire $f$ est le champ de vecteurs
$$\nabla f = \left(\frac{\partial f}{\partial x} \,; \frac{\partial f}{\partial y} \,; \frac{\partial f}{\partial z}\right).$$
Il pointe vers la plus forte montée. Sa longueur est la pente dans cette direction.
:::

:::exemple titre="Trois dérivées"
$f(x, y, z) = 2x^2 + yz$, au point $(1 \,; 2 \,; 3)$.

--- solution ---

$\nabla f = (4x \,; z \,; y)$, soit $(4 \,; 3 \,; 2)$ en ce point.
:::

La chaleur s'écoule vers le froid, donc à l'opposé du gradient. Le flux de chaleur vaut $-k \nabla T$, où $k$ dépend du matériau : c'est la loi de Fourier.

:::attention
Un gradient nul ne dit rien de la valeur. Il dit que le champ varie très peu autour du point : sommet, creux, col ou plateau.
:::

:::point id=P1 type=nombre reponse="12"
$f(x, y, z) = 2x^2 - y + 5$. Quelle est la première composante de son gradient, au point $(3 \,; 1 \,; 4)$ ?
:::

## La divergence : ce qui sort {#S3}

:::definition id=def-divergence titre="Divergence"
La divergence d'un champ $\vec{v} = (v_x \,; v_y \,; v_z)$ est le nombre
$$\operatorname{div} \vec{v} = \frac{\partial v_x}{\partial x} + \frac{\partial v_y}{\partial y} + \frac{\partial v_z}{\partial z}.$$
Pour la vitesse d'un fluide, elle mesure ce qui sort d'une boîte minuscule, moins ce qui y entre, par unité de volume et de temps.
:::

:::propriete id=prop-boite titre="Pourquoi cette somme de dérivées"
Pour une boîte de côtés $h$, très petite, le débit sortant moins le débit entrant vaut environ $h^3 \operatorname{div} \vec{v}$.
:::

:::demonstration de=prop-boite
Selon $x$, il entre $v_x(x) \, h^2$ par la face gauche et il sort $v_x(x + h) \, h^2$ par la face droite. La différence vaut environ $\frac{\partial v_x}{\partial x} \, h \times h^2$. On fait de même selon $y$ et $z$, puis on additionne.
:::

:::exemple titre="Un liquide"
$\vec{v} = (2x \,; 3y \,; cz)$ est la vitesse d'un liquide incompressible.

--- solution ---

Rien ne s'accumule, donc $\operatorname{div} \vec{v} = 2 + 3 + c = 0$, et $c = -5$.
:::

:::point id=P2 type=nombre reponse="4"
$\vec{v} = (3x \,; 2y \,; -z)$. Quelle est sa divergence ?
:::

## Le rotationnel : ce qui tourne {#S4}

:::definition id=def-rotationnel titre="Rotationnel"
Le rotationnel de $\vec{v}$ est le vecteur
$$\operatorname{rot} \vec{v} = \left(\frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z} \,; \frac{\partial v_x}{\partial z} - \frac{\partial v_z}{\partial x} \,; \frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right).$$
Pour un champ dans le plan, seule la dernière composante peut être non nulle. Une petite roue à aubes tourne quand le rotationnel n'est pas nul.
:::

:::exemple titre="Un manège"
Un solide tourne à la vitesse $\omega$ : $\vec{v} = (-\omega y \,; \omega x \,; 0)$.

--- solution ---

La dernière composante vaut $\omega - (-\omega) = 2\omega$. Le rotationnel est le double de la vitesse de rotation, dirigé selon l'axe.
:::

:::attention
Un courant tout droit peut avoir un rotationnel. Si $\vec{v} = (y \,; 0 \,; 0)$, le rotationnel vaut $(0 \,; 0 \,; -1)$ : une feuille tourne, car un de ses côtés est plus poussé que l'autre.
:::

:::point id=P3 type=nombre reponse="8"
Dans un plan, $\vec{v} = (-2y \,; 6x)$. Que vaut son rotationnel ?
:::

## Combiner les opérateurs {#S5}

:::definition id=def-laplacien titre="Laplacien"
Le laplacien de $f$ est la divergence de son gradient :
$$\Delta f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}.$$
Il est positif quand la valeur en un point est plus basse que la moyenne de ses voisins proches.
:::

L'équation de la chaleur s'écrit $\dfrac{\partial T}{\partial t} = \alpha \, \Delta T$ : un point plus froid que ses voisins se réchauffe. Le chapitre 6 la résout.

:::propriete id=prop-identites titre="Deux combinaisons toujours nulles"
Pour des champs dont les dérivées secondes sont continues, le rotationnel d'un gradient est nul, et la divergence d'un rotationnel est nulle.
:::

:::demonstration de=prop-identites
La dernière composante de $\operatorname{rot}(\nabla f)$ est $\dfrac{\partial}{\partial x} \dfrac{\partial f}{\partial y} - \dfrac{\partial}{\partial y} \dfrac{\partial f}{\partial x}$. L'ordre des dérivées ne change pas le résultat, donc elle est nulle. Les deux autres aussi. Pour $\operatorname{div}(\operatorname{rot} \vec{v})$, chaque dérivée croisée apparaît deux fois, avec des signes contraires.
:::

Conséquence : un champ dont le rotationnel n'est pas nul n'est le gradient d'aucune fonction. En sens inverse, un champ de rotationnel nul **dans tout l'espace** est un gradient. On dit qu'il dérive d'un potentiel.

:::point id=P4 type=nombre reponse="4"
$f(x, y, z) = 3x^2 + y^2 - 2z^2$. Quel est son laplacien ?
:::

## Comme en examen {#S6}

:::methode titre="Retrouver une fonction à partir de son gradient"
1. Vérifier que le rotationnel est nul.
2. Chercher une fonction dont la dérivée selon $x$ est la première composante.
3. Ajuster avec les autres composantes, puis avec une valeur connue.
:::

:::exemple titre="Un champ qui s'éloigne sans source"
$\vec{E} = \left(\dfrac{x}{r^3} \,; \dfrac{y}{r^3} \,; \dfrac{z}{r^3}\right)$, avec $r = \sqrt{x^2 + y^2 + z^2}$, hors du centre.

--- solution ---

La première dérivée vaut $\dfrac{1}{r^3} - \dfrac{3x^2}{r^5}$. En ajoutant les deux autres, on trouve $\dfrac{3}{r^3} - \dfrac{3 r^2}{r^5} = 0$. Toute la source est au centre. C'est le champ d'une charge électrique ou, au signe près, celui de la gravité d'une planète vue de loin.
:::

## Récapitulatif {#S7}

:::resume
- Gradient : vers la plus forte montée. La chaleur va à l'opposé.
- Divergence : ce qui sort d'un point, moins ce qui y entre.
- Rotationnel : la rotation d'une petite roue, même dans un courant droit.
- Laplacien : l'écart avec les voisins.
- Rotationnel d'un gradient : toujours nul.
:::

:::references
- [mit-18-02] couvre : le gradient, la divergence, le rotationnel et leurs interprétations.
- [boas-methods] couvre : les champs, le gradient, la divergence, le rotationnel et le laplacien ; ouvrage non vérifié en ligne.
:::
