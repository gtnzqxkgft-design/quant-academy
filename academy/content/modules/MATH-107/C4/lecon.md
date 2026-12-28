## Tourner deux fois {#S1}

:::presentation
Un disjoncteur réglé à $6$ A n'a pas coupé, alors que deux appareils tiraient $3$ A et $4$ A. Est-il en panne ? Pour répondre, il faut savoir additionner deux oscillations. Tout part d'un seul geste : tourner un dessin entier d'un bloc. Ce geste donne les formules d'addition, puis celles du double, puis la réunion de deux vagues en une. En chemin, tu apprends à retrouver tous les instants où une oscillation atteint une valeur, sans en perdre.
:::

:::objectifs
- Calculer le cosinus et le sinus d'une somme de deux angles, avec une valeur exacte.
- Passer d'un angle à son double, et choisir la bonne écriture de $\cos 2a$.
- Trouver la valeur efficace d'un courant, et l'écart-type d'une saison.
- Résoudre $\cos x = k$ et $\sin x = k$ sur un intervalle, sans perdre de solution.
- Écrire $A\cos x + B\sin x$ comme une seule oscillation, et lire sa crête.
:::

Le disjoncteur, les courants, le robot et les ventes sont des exemples fictifs. Dans ce chapitre, $a$ et $b$ sont deux **angles**, en radians sauf si « ° » est écrit.

$\cos 45^\circ \approx 0{,}71$ et $\cos 30^\circ \approx 0{,}87$, mais $\cos 75^\circ \approx 0{,}26$ : ce n'est ni la somme, ni le produit, ni la moyenne. La vraie règle vient d'un dessin.

:::propriete id=prop-addition titre="Formules d'addition"
Pour tous les angles $a$ et $b$ :

- $\cos(a + b) = \cos a\cos b - \sin a\sin b$ ;
- $\sin(a + b) = \sin a\cos b + \cos a\sin b$ ;
- $\cos(a - b) = \cos a\cos b + \sin a\sin b$ ;
- $\sin(a - b) = \sin a\cos b - \cos a\sin b$.
:::

:::demonstration de=prop-addition
**Idée.** Faire tourner tout le dessin de l'angle $a$, sans changer la recette.

1. Depuis l'origine, $\cos b$ pas vers la droite puis $\sin b$ pas vers le haut mènent au point d'angle $b$. Un nombre négatif de pas recule.
2. On tourne tout de $a$. Un pas « vers la droite » arrive en $(\cos a ; \sin a)$. Un pas « vers le haut » est à un quart de tour vers la gauche du précédent : il arrive en $(-\sin a ; \cos a)$.
3. La recette n'a pas changé : $\cos b$ fois le premier, puis $\sin b$ fois le second. On arrive en $(\cos a\cos b - \sin a\sin b \; ; \; \sin a\cos b + \cos a\sin b)$.
4. Ce point est aussi celui d'angle $a + b$ : on a tourné de $b$, puis de $a$. Ses coordonnées sont donc $\cos(a + b)$ et $\sin(a + b)$.
5. Pour $a - b$, on remplace $b$ par $-b$ : $\cos(-b) = \cos b$ et $\sin(-b) = -\sin b$.
:::

:::exemple titre="Deux valeurs exactes"
Calcule $\cos\dfrac{5\pi}{12}$ et $\sin\dfrac{7\pi}{12}$.

--- solution ---

1. $\dfrac{5\pi}{12} = \dfrac{\pi}{4} + \dfrac{\pi}{6}$ : on choisit deux angles connus.
2. $\cos\dfrac{5\pi}{12} = \dfrac{\sqrt 2}{2} \times \dfrac{\sqrt 3}{2} - \dfrac{\sqrt 2}{2} \times \dfrac{1}{2} = \dfrac{\sqrt 6 - \sqrt 2}{4} \approx 0{,}26$.
3. $\dfrac{7\pi}{12} = \dfrac{\pi}{4} + \dfrac{\pi}{3}$, donc $\sin\dfrac{7\pi}{12} = \dfrac{\sqrt 2}{2} \times \dfrac{1}{2} + \dfrac{\sqrt 2}{2} \times \dfrac{\sqrt 3}{2} = \dfrac{\sqrt 2 + \sqrt 6}{4} \approx 0{,}97$.
:::

:::attention
Le signe moins est dans la formule du **cosinus** de la somme. Pour vérifier un signe, essaie $a = b = \dfrac{\pi}{4}$ : le cosinus de $\dfrac{\pi}{2}$ doit donner $0$. Un essai avec $b = 0$ ne dit rien, car le terme douteux disparaît.
:::

Un bras de robot à deux segments s'en sert sans arrêt. Le premier segment est levé de $a$, le second tourne encore de $b$ : vu du sol, le second pointe vers $a + b$.

:::point id=P1 type=expression reponse="(racine(2)-racine(6))/4"
Quelle est la valeur exacte de $\cos\dfrac{7\pi}{12}$ ? Pour une racine, tape `racine(6)`.
:::

## Le double {#S2}

Il suffit de prendre $b = a$. Si $\cos a = 0{,}8$ et $\sin a = 0{,}6$, alors $\cos 2a = 0{,}64 - 0{,}36 = 0{,}28$ : le cosinus n'a pas doublé, il a chuté.

:::propriete id=prop-duplication titre="Formules de duplication"
Pour tout angle $a$ :

- $\cos 2a = \cos^2 a - \sin^2 a = 2\cos^2 a - 1 = 1 - 2\sin^2 a$ ;
- $\sin 2a = 2\sin a\cos a$.
:::

:::demonstration de=prop-duplication
**Idée.** Écrire $2a = a + a$.

1. $\cos(a + a) = \cos a\cos a - \sin a\sin a = \cos^2 a - \sin^2 a$.
2. $\sin^2 a = 1 - \cos^2 a$, donc $\cos 2a = \cos^2 a - (1 - \cos^2 a) = 2\cos^2 a - 1$.
3. De même, $\cos^2 a = 1 - \sin^2 a$ donne $\cos 2a = 1 - 2\sin^2 a$.
4. $\sin(a + a) = \sin a\cos a + \cos a\sin a = 2\sin a\cos a$.
:::

Avec $\sin a = \dfrac{2}{3}$ seulement, on choisit l'écriture qui ne contient que le sinus : $\cos 2a = 1 - 2 \times \dfrac{4}{9} = \dfrac{1}{9}$.

Dans l'autre sens, on perd une information. $\cos 2a = -\dfrac{1}{9}$ donne $\cos^2 a = \dfrac{4}{9}$, donc $\cos a = \dfrac{2}{3}$ ou $\cos a = -\dfrac{2}{3}$.

Un courant $10\cos x$ a une moyenne nulle, et pourtant il chauffe : la chaleur dépend de son **carré**, qui n'est jamais négatif.

:::propriete id=prop-carre titre="Carré d'un cosinus et valeur efficace"
Pour tout $x$, $\cos^2 x = \dfrac{1 + \cos 2x}{2}$. Sur un tour complet, $\cos^2 x$ vaut donc en moyenne $\dfrac{1}{2}$.

La **valeur efficace** (*root mean square*) d'un signal est la racine de la moyenne de ses carrés. Pour une oscillation de crête $A$ autour de zéro, elle vaut $\dfrac{A}{\sqrt 2}$.
:::

:::demonstration de=prop-carre
**Idée.** Lire $\cos 2x = 2\cos^2 x - 1$ à l'envers.

1. $2\cos^2 x = 1 + \cos 2x$. On divise par $2$.
2. Pendant un tour de $x$, $2x$ fait deux tours : $\cos 2x$ prend autant de valeurs positives que de valeurs opposées, et sa moyenne est nulle. Il reste $\dfrac{1}{2}$.
3. La moyenne de $A^2\cos^2 x$ est $\dfrac{A^2}{2}$. Sa racine est $\dfrac{A}{\sqrt 2}$.
:::

Avec une crête de $325$ V, la valeur efficace est $\dfrac{325}{\sqrt 2} \approx 230$ V. C'est elle qu'on écrit sur une prise. Un isolant, lui, doit tenir à la crête.

:::finance sans_donnees="exemple fictif : ventes mensuelles d'une boutique"
Des ventes valent $200 + 30\cos\left(\dfrac{\pi m}{6}\right)$ k€ au mois $m$. Leur écart-type sur douze mois est la racine de la moyenne des carrés des écarts : $\dfrac{30}{\sqrt 2} \approx 21{,}2$ k€. Il mesure l'ampleur de la saison, pas une incertitude : ces ventes sont entièrement prévisibles. Avant de parler de risque, on retire la saison.
:::

:::point id=P2 type=fraction reponse="120/169"
On sait que $\cos a = \dfrac{5}{13}$ et $\sin a = \dfrac{12}{13}$. Combien vaut $\sin 2a$ ? Donne une fraction irréductible.
:::

## Retrouver l'instant {#S3}

Le courant $10\cos\left(\dfrac{\pi t}{6}\right)$ vaut $5$ A à $t = 2$ ms. Il repasse par cette valeur à $10$, $14$ et $22$ ms : une fois en montant, une fois en descendant, à chaque période.

:::propriete id=prop-cos titre="Résoudre cos x = k"
Soit $k$ un nombre. On note $\alpha = \operatorname{arccos}(k)$ l'angle compris entre $0$ et $\pi$ dont le cosinus vaut $k$. Sur $[0 ; 2\pi[$, l'équation $\cos x = k$ a :

- deux solutions, $\alpha$ et $2\pi - \alpha$, si $-1 < k < 1$ ;
- une seule si $k = 1$ (c'est $0$) ou si $k = -1$ (c'est $\pi$) ;
- aucune si $k > 1$ ou $k < -1$.
:::

Un cosinus est une position horizontale : les deux solutions sont l'une au-dessus de l'autre. Pour $\cos x = -\dfrac{1}{2}$, on trouve $\dfrac{2\pi}{3}$ et $\dfrac{4\pi}{3}$.

:::propriete id=prop-sin titre="Résoudre sin x = k"
Si $-1 < k < 1$, on note $\alpha = \operatorname{arcsin}(k)$ l'angle compris entre $-\dfrac{\pi}{2}$ et $\dfrac{\pi}{2}$ dont le sinus vaut $k$. À un tour près, les solutions de $\sin x = k$ sont $\alpha$ et $\pi - \alpha$. Pour $k = 1$ ou $k = -1$, il n'y a qu'un point ; au-delà, aucun.
:::

Un sinus est une hauteur : les deux solutions sont côte à côte. Pour $\sin x = -\dfrac{\sqrt 2}{2}$, la calculatrice rend $-\dfrac{\pi}{4}$. Sur $[0 ; 2\pi[$, on écrit $\dfrac{7\pi}{4}$ et $\dfrac{5\pi}{4}$.

:::attention
Ne divise pas par $\sin x$ ou par $\cos x$ : ce nombre peut être nul. $\sin 2x = \sin x$ devient $\sin x\,(2\cos x - 1) = 0$. Sur $[0 ; 2\pi[$, il y a quatre solutions : $0$, $\dfrac{\pi}{3}$, $\pi$ et $\dfrac{5\pi}{3}$. En divisant par $\sin x$, on perd $0$ et $\pi$.
:::

:::methode titre="Quand l'angle n'est pas x tout seul"
1. Donner un nom à l'angle qui est dans le cosinus : $X$.
2. Suivre $X$ quand $t$ parcourt son intervalle : d'où part-il, où arrive-t-il ?
3. Lister **tous** les angles $X$ de ce trajet qui conviennent.
4. Revenir à $t$, puis contrôler une solution.
:::

:::exemple titre="Deux instants sur 24 ms"
Un courant vaut $6\cos\left(\dfrac{\pi t}{12} - \dfrac{\pi}{4}\right)$ ampères, $t$ en millisecondes. Quand vaut-il $3$ A, entre $0$ et $24$ ms ?

--- solution ---

1. $X = \dfrac{\pi t}{12} - \dfrac{\pi}{4}$, et l'équation devient $\cos X = \dfrac{1}{2}$.
2. $X$ va de $-\dfrac{\pi}{4}$ à $\dfrac{7\pi}{4}$.
3. Dans ce trajet : $X = \dfrac{\pi}{3}$ et $X = \dfrac{5\pi}{3}$. L'angle $-\dfrac{\pi}{3}$ vient avant le départ.
4. $t = \dfrac{12}{\pi}X + 3$ : $t = 7$ et $t = 23$ ms.
:::

Un seuil se lit aussi sur le cercle. Un cosinus dépasse $\dfrac{1}{2}$ quand l'angle est entre $-\dfrac{\pi}{3}$ et $\dfrac{\pi}{3}$ : c'est un tiers du tour, pas la moitié.

:::point id=P3 type=ensemble reponse="{7pi/6 ; 11pi/6}"
Résous $2\sin x = -1$ sur $[0 ; 2\pi[$. Donne l'ensemble des solutions, entre accolades.
:::

## Deux courants en un {#S4}

Au banc d'essai, le second courant passe par sa crête un quart de période après le premier. Comme $\cos\left(x - \dfrac{\pi}{2}\right) = \sin x$, le total s'écrit $3\cos x + 4\sin x$.

:::propriete id=prop-resultante titre="Réunir deux oscillations"
Soit $A$ et $B$ deux nombres, non tous deux nuls. On note $R$ la distance du point $(A ; B)$ à l'origine et $\varphi$ son angle. Pour tout $x$ :

$$A\cos x + B\sin x = R\cos(x - \varphi)$$

avec $R = \sqrt{A^2 + B^2}$. La somme est une seule oscillation, de crête $R$, en retard de $\varphi$ sur $\cos x$.
:::

:::demonstration de=prop-resultante
**Idée.** Ramener le point $(A ; B)$ sur le cercle, puis reconnaître une formule.

1. $R > 0$. Le point $\left(\dfrac{A}{R} ; \dfrac{B}{R}\right)$ est à la distance $1$ de l'origine : il est sur le cercle trigonométrique, à l'angle $\varphi$.
2. Donc $A = R\cos\varphi$ et $B = R\sin\varphi$.
3. $A\cos x + B\sin x = R\left(\cos x\cos\varphi + \sin x\sin\varphi\right) = R\cos(x - \varphi)$.
:::

Le signe moins dit que la crête arrive **plus tard**, quand $x = \varphi$. Dans l'écriture $A\cos(\omega t + \varphi)$ des signaux, ce serait une phase négative : la courbe est la même.

:::exemple titre="Une somme exacte"
Écris $\cos x + \sqrt 3\sin x$ sous la forme $R\cos(x - \varphi)$.

--- solution ---

1. $R = \sqrt{1^2 + (\sqrt 3)^2} = 2$.
2. $\left(\dfrac{1}{2} ; \dfrac{\sqrt 3}{2}\right)$ est le point d'angle $\dfrac{\pi}{3}$ : $\varphi = \dfrac{\pi}{3}$.
3. La somme vaut $2\cos\left(x - \dfrac{\pi}{3}\right)$. Contrôle en $x = 0$ : $2 \times \dfrac{1}{2} = 1$.
:::

:::attention
Deux conditions : le **même rythme**, et un écart d'**un quart de période**. $3\cos(100\pi t) + 4\cos(120\pi t)$ atteint $7$, en $t = 0$. Avec le même rythme mais un autre retard, la crête du total va de la différence des deux crêtes à leur somme.
:::

:::python
```python
import math
for retard in [0, 90, 180]:
    r = math.radians(retard)
    total = []
    for k in range(3600):
        x = math.radians(k / 10)
        total.append(6 * math.cos(x) + 8 * math.cos(x - r))
    print(retard, round(max(total), 2))
```
```sortie
0 14.0
90 10.0
180 2.0
```
:::

La crête de $3\cos x + 4\sin x$ est $\sqrt{9 + 16} = 5$ A. Le seuil de $6$ A n'est jamais atteint : le disjoncteur a eu raison de ne pas couper.

Deux saisons décalées de trois mois se combinent de la même façon : des ventes qui oscillent de $15$ k€ et de $20$ k€ font un total qui oscille de $25$ k€, pas de $35$.

:::point id=P4 type=nombre reponse="26"
Quelle est la plus grande valeur atteinte par $10\cos x - 24\sin x$ ?
:::

## Comme un quant {#S5}

**Deux tirs, une portée.** Sans air, la portée d'un tir est proportionnelle à $\sin 2\theta$. $\sin 40^\circ = \sin 140^\circ$ : les tirs à $20$° et à $70$° retombent au même endroit. Deux angles dont la somme fait $90$° donnent la même portée.

**Trois courants, un fil.** Trois courants égaux, décalés d'un tiers de période : $\cos\left(x - \dfrac{2\pi}{3}\right) + \cos\left(x + \dfrac{2\pi}{3}\right) = 2\cos x\cos\dfrac{2\pi}{3} = -\cos x$. La somme des trois est nulle à chaque instant.

**Une somme cache un produit.** $\cos(u + v) + \cos(u - v) = 2\cos u\cos v$. Deux sons de $440$ et $444$ Hz font une note de $442$ Hz qui s'éteint $4$ fois par seconde.

**Un produit qui s'effondre.** Pour $\cos 20^\circ\cos 40^\circ\cos 80^\circ$, on multiplie par $\sin 20^\circ$, et la formule du double sert trois fois. On trouve $\dfrac{1}{8}\sin 160^\circ = \dfrac{1}{8}\sin 20^\circ$ : le produit vaut $\dfrac{1}{8}$.

:::resume
- $\cos(a + b) = \cos a\cos b - \sin a\sin b$ et $\sin(a + b) = \sin a\cos b + \cos a\sin b$.
- $\cos 2a = 2\cos^2 a - 1 = 1 - 2\sin^2 a$ et $\sin 2a = 2\sin a\cos a$.
- $\cos^2 x$ vaut en moyenne $\dfrac{1}{2}$ : valeur efficace $= \dfrac{\text{crête}}{\sqrt 2}$.
- Même cosinus : $\alpha$ et $2\pi - \alpha$. Même sinus : $\alpha$ et $\pi - \alpha$.
- On suit l'angle $X$ sur tout son trajet, et on factorise au lieu de diviser.
- $A\cos x + B\sin x = R\cos(x - \varphi)$ avec $R = \sqrt{A^2 + B^2}$, si le rythme est le même.
:::

:::references
- [mit-8-03sc] couvre : les oscillations, leur superposition et les battements ; en anglais.
:::
