## Une distance et un angle {#S1}

:::presentation
Un atelier d'image et de radio : une photo à redresser, un message porté par des angles, un son qui s'éteint, un rythme caché dans un calendrier. Partout la même idée : un nombre complexe est une distance et une direction, et multiplier fait tourner. Ce chapitre donne l'écriture qui rend ces calculs courts. Elle sert à tout ce qui tourne, vibre ou revient.
:::

:::objectifs
- Passer de $a + bi$ à une distance et une direction, et l'inverse, avec des valeurs exactes.
- Multiplier et diviser sans développer : les modules d'un côté, les arguments de l'autre.
- Lire et écrire un nombre complexe avec la notation $re^{i\theta}$.
- Faire tourner un point autour de $0$, puis autour de n'importe quel centre.
- Calculer une grande puissance, et dire si une suite de multiplications s'éteint, tourne ou explose.
- Trouver toutes les solutions de $z^n = 1$ et expliquer pourquoi leur somme est nulle.
:::

La photo, le radar, l'antenne, l'écho, la boutique et l'activité trimestrielle sont des exemples fictifs.

Un radar annonce « $10$ km, direction $60$° ». Une carte demande des kilomètres vers l'est et vers le nord : $10\cos 60$° $= 5$ et $10\sin 60$° $= 5\sqrt 3$. C'est le même point, avec deux adresses.

:::definition id=def-trigo titre="Forme trigonométrique"
Soit $z$ un nombre complexe non nul, de module $r$ et d'argument $\theta$. Alors $z = r(\cos\theta + i\sin\theta)$. Cette écriture est une **forme trigonométrique** de $z$. On y lit une distance, $r > 0$, et une direction, $\theta$.
:::

Pourquoi est-ce vrai ? $\dfrac{z}{r}$ est à la distance $1$ de $0$ : c'est un point du cercle trigonométrique, donc ses coordonnées sont $\cos\theta$ et $\sin\theta$. On multiplie par $r$.

:::exemple titre="Deux nombres, deux directions"
Donne la forme trigonométrique de $1 + i\sqrt 3$ et de $-4\sqrt 3 + 4i$.

--- solution ---

1. $\lvert 1 + i\sqrt 3 \rvert = \sqrt{1 + 3} = 2$. En facteur : $2\left(\dfrac{1}{2} + \dfrac{\sqrt 3}{2}i\right)$. On reconnaît $\dfrac{\pi}{3}$.
2. $\lvert -4\sqrt 3 + 4i \rvert = \sqrt{48 + 16} = 8$. En facteur : $8\left(-\dfrac{\sqrt 3}{2} + \dfrac{1}{2}i\right)$.
3. Ce second point est en haut à gauche, avec un sinus de $\dfrac{1}{2}$ : son argument est $\pi - \dfrac{\pi}{6} = \dfrac{5\pi}{6}$.
:::

:::attention
$-4\left(\cos\dfrac{\pi}{5} + i\sin\dfrac{\pi}{5}\right)$ n'est pas une forme trigonométrique : un module n'est pas négatif. Le signe moins est un demi-tour. Le module est $4$ et l'argument $\dfrac{\pi}{5} - \pi = -\dfrac{4\pi}{5}$.
:::

Une antenne peut coder ses symboles par des directions : par exemple $\dfrac{\pi}{4}$, $\dfrac{3\pi}{4}$, $-\dfrac{3\pi}{4}$ et $-\dfrac{\pi}{4}$. Même si le signal arrive très affaibli, la direction reste lisible : il suffit de regarder les deux signes.

:::point id=P1 type=vecteur reponse="(2racine(2) ; 3pi/4)"
Donne le couple (module ; argument) de $-2 + 2i$, avec l'argument dans $]-\pi ; \pi]$. Valeurs exactes.
:::

## Multiplier, c'est ajouter des angles {#S2}

Multiplier par $3$ étire une flèche trois fois. Multiplier par $i$ la tourne d'un quart de tour. Un point à la distance $2$, dans la direction $60$°, multiplié par $3i$, arrive donc à la distance $6$, dans la direction $150$°.

:::propriete id=prop-produit titre="Produit et quotient"
Soit $z$ de module $r$ et d'argument $a$, et $w$ de module $s$ et d'argument $b$, tous deux non nuls.

- $zw$ a pour module $rs$ et pour argument $a + b$, à un nombre entier de tours près.
- $\dfrac{z}{w}$ a pour module $\dfrac{r}{s}$ et pour argument $a - b$, à un nombre entier de tours près.
:::

:::demonstration de=prop-produit
**Idée.** Développer une fois, et reconnaître les formules d'addition.

1. $(\cos a + i\sin a)(\cos b + i\sin b)$ a pour partie réelle $\cos a\cos b - \sin a\sin b$, car $i^2 = -1$.
2. Sa partie imaginaire est $\cos a\sin b + \sin a\cos b$.
3. Ce sont $\cos(a + b)$ et $\sin(a + b)$ : le produit est le point du cercle d'argument $a + b$.
4. On multiplie par $rs$ : $zw = rs\left(\cos(a + b) + i\sin(a + b)\right)$, avec $rs > 0$.
5. Pour le quotient $q = \dfrac{z}{w}$, on applique la règle à $qw = z$ : le module de $q$, fois $s$, vaut $r$, et l'argument de $q$, plus $b$, vaut $a$.
:::

:::exemple titre="Un angle qui dépasse"
$z$ a pour argument $\dfrac{5\pi}{6}$ et $w$ a pour argument $\dfrac{2\pi}{3}$. Quel est l'argument de $zw$, dans $]-\pi ; \pi]$ ?

--- solution ---

1. $\dfrac{5\pi}{6} + \dfrac{4\pi}{6} = \dfrac{9\pi}{6} = \dfrac{3\pi}{2}$ : plus d'un demi-tour.
2. On retire un tour entier : $\dfrac{3\pi}{2} - 2\pi = -\dfrac{\pi}{2}$.
3. Même direction, autre nom : tout droit vers le bas.
:::

:::attention
Cette règle est celle du **produit**. Pour une somme, ni les modules ni les arguments ne s'ajoutent : on additionne les parties réelles entre elles et les parties imaginaires entre elles.
:::

Un nombre complexe est donc aussi une action. Multiplier tous les points du plan par $1 + i$, c'est tourner la grille de $45$° et l'agrandir $\sqrt 2$ fois, sans déformer les cases.

Un récepteur s'en sert pour défaire l'effet du trajet. On envoie un nombre convenu, $1 + i$, et l'on reçoit $-4 + 4i$. Le trajet a multiplié par $\dfrac{-4 + 4i}{1 + i} = 4i$. Il suffit ensuite de diviser par $4i$ tout ce qui arrive.

:::point id=P2 type=expression variables=i forme=reduite reponse="15i"
$z$ a pour module $3$ et pour argument $\dfrac{\pi}{8}$. $w$ a pour module $5$ et pour argument $\dfrac{3\pi}{8}$. Combien vaut $zw$ ? Donne la forme la plus simple.
:::

## Une écriture qui fait le travail {#S3}

Notons $E(\theta) = \cos\theta + i\sin\theta$. On vient de prouver que $E(a) \times E(b) = E(a + b)$, et $E(0) = 1$. La fonction exponentielle suit exactement ces deux règles : $e^a \times e^b = e^{a + b}$ et $e^0 = 1$.

:::definition id=def-expo titre="Notation exponentielle"
Pour tout nombre réel $\theta$, on note $e^{i\theta} = \cos\theta + i\sin\theta$. Un nombre complexe non nul s'écrit alors $z = re^{i\theta}$ : c'est sa **forme exponentielle**, avec $r$ son module et $\theta$ un argument, en radians.
:::

Il faut être honnête : ici, $e^{i\theta}$ est une **notation**. On la choisit parce qu'elle suit les règles des exposants :
$$re^{ia} \times se^{ib} = rs\,e^{i(a + b)}, \qquad \dfrac{re^{ia}}{se^{ib}} = \dfrac{r}{s}\,e^{i(a - b)}.$$
Que la fonction exponentielle elle-même se prolonge ainsi se démontre plus tard, avec les développements de Taylor.

Quelques valeurs à voir plutôt qu'à apprendre : $e^{i\pi/2} = i$, $e^{i\pi} = -1$, $e^{-i\pi/2} = -i$, $e^{2i\pi} = 1$.

:::attention
$e^{10} \approx 22\,026$, mais $e^{10i}$ est à la distance $1$ de $0$ : $\sqrt{\cos^2 10 + \sin^2 10} = 1$. Avec un $i$ dans l'exposant, l'exponentielle ne grandit pas, elle tourne.
:::

:::propriete id=prop-euler titre="Retrouver un cosinus"
Pour tout $\theta$ : $e^{i\theta} + e^{-i\theta} = 2\cos\theta$.
:::

:::demonstration de=prop-euler
**Idée.** Deux flèches en miroir.

1. $e^{-i\theta} = \cos\theta - i\sin\theta$ : même partie réelle que $e^{i\theta}$, hauteur opposée.
2. En ajoutant, les hauteurs s'annulent et il reste deux fois $\cos\theta$.
:::

:::exemple titre="Une formule que l'on ne retient pas"
Exprime $\cos 2\theta$ avec $\cos\theta$ et $\sin\theta$, sans formule d'addition.

--- solution ---

1. $\left(e^{i\theta}\right)^2 = e^{2i\theta}$ a pour partie réelle $\cos 2\theta$.
2. $(\cos\theta + i\sin\theta)^2 = \cos^2\theta - \sin^2\theta + 2i\cos\theta\sin\theta$.
3. Deux nombres égaux ont la même partie réelle : $\cos 2\theta = \cos^2\theta - \sin^2\theta$.
:::

:::python
```python
import cmath
import math
z = cmath.exp(1j * math.pi)
print(z == -1)
print(round(abs(z + 1), 10))
```
```sortie
False
0.0
```
:::

Python utilise une valeur arrondie de $\pi$ : il tombe à $10^{-16}$ de $-1$. On ne demande pas à deux nombres à virgule s'ils sont égaux, on mesure leur écart.

:::point id=P3 type=expression variables=i forme=reduite reponse="3-3racine(3)*i"
Écris $6e^{-i\pi/3}$ sous la forme $a + bi$. Valeur exacte.
:::

## Tourner autour d'un point {#S4}

Multiplier par $e^{i\theta}$ garde la distance et ajoute $\theta$ à la direction : c'est tourner de $\theta$ autour de $0$. Pour $30$°, le nombre est $\dfrac{\sqrt 3}{2} + \dfrac{1}{2}i$, et non $\dfrac{i}{3}$, qui tourne toujours de $90$° et réduit trois fois.

:::exemple titre="Tourner de 60°"
On tourne $4 + 2i$ de $60$° vers la gauche autour de $0$.

--- solution ---

1. $e^{i\pi/3} = \dfrac{1}{2} + \dfrac{\sqrt 3}{2}i$.
2. $(4 + 2i)\left(\dfrac{1}{2} + \dfrac{\sqrt 3}{2}i\right) = 2 + 2\sqrt 3\,i + i - \sqrt 3$.
3. On regroupe : $(2 - \sqrt 3) + (1 + 2\sqrt 3)i \approx 0{,}27 + 4{,}46i$.
4. Contrôle : $4^2 + 2^2 = 20$ et $0{,}27^2 + 4{,}46^2 \approx 20$.
:::

Un nombre de module $1$ tourne sans agrandir, même s'il est donné sans angle : $0{,}8 + 0{,}6i$ envoie $5 + 5i$ sur $1 + 7i$. L'angle a pour cosinus $0{,}8$ : environ $36{,}9$°.

:::propriete id=prop-rotation titre="Rotation autour d'un centre"
La rotation de centre $c$ et d'angle $\theta$ envoie le point $z$ sur
$$z' = c + e^{i\theta}(z - c).$$
:::

:::demonstration de=prop-rotation
**Idée.** Ramener le centre en $0$, tourner, revenir.

1. $z - c$ est le chemin qui va du centre au point.
2. Tourner ce chemin de $\theta$, c'est le multiplier par $e^{i\theta}$.
3. On repart du centre : on ajoute $c$.
:::

:::exemple titre="Autour de la punaise"
On tourne $6 + 4i$ d'un quart de tour vers la gauche, autour de $2 + i$.

--- solution ---

1. Vu de la punaise : $6 + 4i - (2 + i) = 4 + 3i$.
2. On tourne : $i(4 + 3i) = -3 + 4i$.
3. On revient : $-3 + 4i + 2 + i = -1 + 5i$.
:::

:::attention
$i(6 + 4i) = -4 + 6i$ serait la rotation autour de $0$ : la punaise elle-même aurait bougé. Contrôle rapide d'une formule de rotation : le centre doit rester en place.
:::

Un cosinus est la partie réelle d'une flèche qui tourne : $A\cos(\omega t + \varphi)$ est la partie réelle de $Ae^{i\varphi}e^{i\omega t}$. Deux ondes de même rythme s'additionnent donc comme deux flèches fixes. Avec des crêtes de $8$ et $3$ et un tiers de tour de décalage : $8 + 3\left(-\dfrac{1}{2} + \dfrac{\sqrt 3}{2}i\right)$ a pour module $\sqrt{42{,}25 + 6{,}75} = 7$.

:::point id=P4 type=expression variables=i forme=reduite reponse="5i"
On tourne le point $4 + 3i$ d'un quart de tour vers la gauche, autour du point $1 + 2i$. Où arrive-t-il ?
:::

## Recommencer n fois {#S5}

$(1 + i)^{20}$ : à chaque multiplication, $45$° de plus et $\sqrt 2$ fois plus loin. Vingt fois $45$° font deux tours et demi, et $(\sqrt 2)^{20} = 2^{10} = 1\,024$. Donc $(1 + i)^{20} = -1\,024$.

:::propriete id=prop-puissances titre="Puissance d'un nombre complexe"
Pour tout entier $n \geq 1$ : $\left(re^{i\theta}\right)^n = r^n e^{in\theta}$. Le module est élevé à la puissance $n$, l'argument est multiplié par $n$.
:::

:::demonstration de=prop-puissances
**Idée.** Appliquer $n - 1$ fois la règle du produit.

1. Pour $n = 1$, il n'y a rien à prouver.
2. Si $\left(re^{i\theta}\right)^n = r^n e^{in\theta}$, on multiplie encore une fois par $re^{i\theta}$ : le module devient $r^{n+1}$ et l'argument $(n + 1)\theta$.
3. La règle passe donc d'un entier au suivant : elle est vraie pour tous.
:::

:::exemple titre="Une puissance sept"
Calcule $(-1 + i)^7$.

--- solution ---

1. $-1 + i = \sqrt 2\,e^{3i\pi/4}$.
2. Module : $(\sqrt 2)^7 = 8\sqrt 2$. Argument : $\dfrac{21\pi}{4} - 6\pi = -\dfrac{3\pi}{4}$.
3. $8\sqrt 2\left(-\dfrac{\sqrt 2}{2} - \dfrac{\sqrt 2}{2}i\right) = -8 - 8i$.
:::

:::propriete id=prop-destins titre="Trois destins"
On part de $1$ et l'on multiplie sans fin par $z$. Si $\lvert z \rvert < 1$, le point se rapproche de $0$. Si $\lvert z \rvert = 1$, il reste sur le cercle. Si $\lvert z \rvert > 1$, il s'éloigne sans limite.
:::

La raison : après $n$ multiplications, la distance à $0$ vaut $\lvert z \rvert^n$. C'est une suite géométrique.

:::attention
$0{,}9 + 0{,}6i$ a deux parties plus petites que $1$, mais $0{,}81 + 0{,}36 = 1{,}17$ : son module dépasse $1$, et ses puissances s'enfuient. Il faut calculer la somme des carrés.
:::

Un écho multiplié par $0{,}9\,e^{i\pi/6}$ à chaque aller-retour perd $10$ % de sa force et tourne de $30$°. Il passe sous $0{,}1$ au $22$ᵉ passage : $0{,}9^{21} \approx 0{,}109$ et $0{,}9^{22} \approx 0{,}098$. Le module dit combien de temps il dure, l'argument à quel rythme il oscille.

:::point id=P5 type=expression variables=i forme=reduite reponse="-81"
Calcule $\left(3e^{i\pi/4}\right)^4$. Donne la forme la plus simple.
:::

## Revenir au départ {#S6}

Un manège tourne trois fois du même angle et se retrouve à sa place. Il a pu tourner de $0$°, de $120$° ou de $240$° à chaque fois : le trajet total doit seulement être un nombre entier de tours.

:::propriete id=prop-racines titre="Racines de l'unité"
Pour tout entier $n \geq 1$, l'équation $z^n = 1$ a exactement $n$ solutions :
$$e^{2ik\pi/n}, \qquad k = 0, 1, \dots, n - 1.$$
On les appelle les **racines $n$-ièmes de l'unité**. Pour $n \geq 3$, ce sont les sommets d'un polygone régulier, dont l'un est $1$.
:::

:::demonstration de=prop-racines
**Idée.** Traiter la distance, puis l'angle.

1. Si $z^n = 1$, alors $\lvert z \rvert^n = 1$, avec $\lvert z \rvert$ positif : donc $\lvert z \rvert = 1$ et $z = e^{i\theta}$.
2. $e^{in\theta} = 1$ veut dire que $n\theta$ est un nombre entier de tours : $n\theta = 2k\pi$, donc $\theta = \dfrac{2k\pi}{n}$.
3. Pour $k$ de $0$ à $n - 1$, ces angles sont tous différents et font moins d'un tour. Les suivants redonnent les mêmes points.
:::

Pour $n = 3$, les solutions sont $1$, $-\dfrac{1}{2} + \dfrac{\sqrt 3}{2}i$ et $-\dfrac{1}{2} - \dfrac{\sqrt 3}{2}i$.

:::propriete id=prop-somme titre="La somme est nulle"
Pour $n \geq 2$, la somme des $n$ solutions de $z^n = 1$ vaut $0$.
:::

:::demonstration de=prop-somme
**Idée.** Tourner le dessin d'un cran ne le change pas.

1. Posons $q = e^{2i\pi/n}$ et $S = 1 + q + q^2 + \dots + q^{n-1}$.
2. $qS = q + q^2 + \dots + q^n$, et $q^n = 1$ : ce sont les mêmes termes dans un autre ordre. Donc $qS = S$.
3. $(q - 1)S = 0$. Comme $n \geq 2$, $q \neq 1$, donc $S = 0$.
:::

:::finance sans_donnees="exemple fictif : quatre jours de pointe d'une boutique en ligne"
Une boutique a eu des pointes les jours $1$, $8$, $15$ et $22$. Pour tester un rythme de $T$ jours, on ajoute les flèches $e^{2i\pi d/T}$. Avec $T = 7$, les quatre flèches se superposent : longueur $4$. Avec $T = 14$, elles s'opposent deux à deux : longueur $0$. Refaire ce test pour toutes les périodes, c'est calculer une transformée de Fourier, un outil courant pour chercher des saisons dans des chiffres.
:::

:::point id=P6 type=nombre unite=° reponse="36"
Les solutions de $z^{10} = 1$ sont dessinées dans le plan. Quel angle, vu de $0$, sépare deux solutions voisines ?
:::

## Comme un quant {#S7}

**La photo penchée.** Dans $(6 + 2i)\left(\dfrac{\sqrt 3}{2} + \dfrac{1}{2}i\right)$, la hauteur est $3 + \sqrt 3 \approx 4{,}73$. Le cadre s'arrête à $4{,}5$ : le repère sort.

**La marge entre voisins.** $n$ points réguliers sont séparés de $\dfrac{360}{n}$ degrés, et le récepteur choisit le plus proche. Il supporte donc une erreur de moins de $\dfrac{180}{n}$ degrés. Avec une erreur possible de $20$°, on peut aller jusqu'à $8$ points, soit $3$ bits par envoi.

**Un cycle sans cause extérieure.** « Prochain écart $= 1{,}2 \times$ écart actuel $- 0{,}72 \times$ écart précédent » cache $z^2 = 1{,}2z - 0{,}72$, donc $z = 0{,}6 \pm 0{,}6i$. Argument $45$° : un tour en $8$ trimestres. Module au carré $0{,}72$ : après un tour, il reste $0{,}72^4 \approx 27$ % de l'écart.

**Deux punaises.** Un quart de tour vers la gauche autour de $0$, puis un quart de tour vers la droite autour de $4$ : $z$ devient $iz$, puis $4 - i(iz - 4) = z + 4 + 4i$. Les angles s'annulent, pas les centres : la photo a glissé.

**Le produit des distances.** Sur un cercle de rayon $1$, on relie un point à $n - 1$ autres, tous régulièrement espacés. Le produit des distances vaut $n$. On le devine avec $2$, $3$ et $4$ points, puis on le prouve : $1 + z + \dots + z^{n-1}$ se factorise avec les racines autres que $1$, et l'on prend $z = 1$.

:::resume
- $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$ : une distance et une direction.
- Produit : modules multipliés, arguments ajoutés. Quotient : modules divisés, arguments soustraits.
- $e^{i\theta}$ est un point du cercle : son module vaut $1$. $e^{i\pi} = -1$.
- $e^{i\theta} + e^{-i\theta} = 2\cos\theta$.
- Tourner de $\theta$ autour de $c$ : $z' = c + e^{i\theta}(z - c)$.
- $\left(re^{i\theta}\right)^n = r^n e^{in\theta}$. Le module décide : sous $1$ on s'éteint, au-dessus on explose.
- $z^n = 1$ a $n$ solutions, régulièrement espacées sur le cercle. Leur somme est nulle dès que $n \geq 2$.
:::

:::references
- [exo7-algebre] couvre : les nombres complexes, leur forme exponentielle et les racines de l'unité, avec des exercices corrigés ; en français.
:::
