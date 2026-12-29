## La balançoire {#S1}

:::presentation
Au chapitre précédent, le ressort était lâché, puis laissé tranquille. Ici, quelqu'un le secoue. Le mouvement finit par suivre le rythme de cette force, avec une amplitude qu'on sait calculer. À un rythme précis, elle devient énorme : c'est la résonance.
:::

:::objectifs
- Deviner la forme d'une solution d'après le second membre.
- Séparer le transitoire et le régime établi.
- Calculer une amplitude avec un nombre complexe.
- Trouver la pulsation de résonance, et s'en éloigner.
:::

## Copier la forme {#S2}

:::propriete id=prop-forme titre="Forme de la solution forcée"
Pour $y'' + b\,y' + c\,y = f(x)$, on essaie une fonction de la même famille que $f$ :
- $f$ constante : $y = K$.
- $f = Fe^{sx}$ : $y = Ke^{sx}$.
- $f = F\cos\omega x$ ou $F\sin\omega x$ : $y = A\cos\omega x + B\sin\omega x$.

Si cet essai est déjà une solution sans second membre, on le multiplie par $x$.
:::

:::demonstration de=prop-forme
Prenons $y = Ke^{sx}$. En remplaçant : $K(s^2 + bs + c)e^{sx} = Fe^{sx}$. Donc $K = \frac{F}{s^2 + bs + c}$, dès que $s$ n'est pas une racine de l'équation caractéristique. La constante est le cas $s = 0$, et le cosinus est la partie réelle du cas $s = i\omega$.
:::

:::point id=P1 type=nombre reponse="3"
$y'' + 3y' + 4y = 12$. Quelle constante est solution ?
:::

## Ce qui passe, ce qui reste {#S3}

:::propriete id=prop-structure titre="Toutes les solutions"
Si $y_p$ est une solution de l'équation complète, toutes les autres s'écrivent $y_p + y_h$, où $y_h$ décrit les solutions sans second membre.
:::

:::demonstration de=prop-structure
Soit $y$ une autre solution. La différence $y - y_p$ donne $f(x) - f(x) = 0$ dans le membre de gauche, car l'équation est linéaire. C'est donc une solution sans second membre.
:::

:::definition id=def-regime titre="Transitoire et régime établi"
Avec un frottement, $y_h$ s'éteint : c'est le **transitoire**, la trace du départ. Ce qui reste est le **régime établi**. Il oscille à la pulsation de la force, pas à celle du ressort.
:::

:::point id=P2 type=nombre reponse="3"
$x = 3\cos 2t + 5e^{-t}$. Quelle est l'amplitude du mouvement après un long moment ?
:::

## Un seul calcul, avec i {#S4}

:::methode titre="Passer par les complexes"
1. Remplace $\cos\omega t$ par $e^{i\omega t}$, et cherche $z = Ze^{i\omega t}$.
2. $z' = i\omega z$ et $z'' = -\omega^2 z$.
3. Mets $Z$ en facteur : $Z\left[(c - \omega^2) + ib\omega\right] = F$.
4. L'amplitude est le module de $Z$.
:::

:::attention
Le $i$ au carré change un signe : la partie réelle est $c - \omega^2$, jamais $c + \omega^2$.
:::

:::point id=P3 type=nombre reponse="10"
Quel est le module de $6 + 8i$ ?
:::

## L'amplitude {#S5}

:::propriete id=prop-amplitude titre="Amplitude du régime établi"
Pour $m x'' + b x' + k x = F\cos\omega t$, l'amplitude est $\frac{F}{\sqrt{(k - m\omega^2)^2 + (b\omega)^2}}$.
:::

:::demonstration de=prop-amplitude
Avec $z = Ze^{i\omega t}$, l'équation devient $Z(-m\omega^2 + ib\omega + k) = F$. Le module d'un quotient est le quotient des modules. Le module du dénominateur est $\sqrt{(k - m\omega^2)^2 + (b\omega)^2}$.
:::

:::point id=P4 type=nombre reponse="5"
$x'' + 3x' + 12x = 50\cos 2t$. Quelle est l'amplitude du régime établi ?
:::

## La résonance {#S6}

:::definition id=def-resonance titre="Résonance"
La force agit à la pulsation propre $\sqrt{\frac{k}{m}}$. La partie réelle s'annule, et l'amplitude vaut $\frac{F}{b\omega}$. Moins il y a de frottement, plus elle est grande. Sans aucun frottement, elle grandit sans limite.
:::

Avec du frottement, le sommet exact de la courbe est un peu avant : pour $x'' + bx' + cx$, il est à $\omega^2 = c - \frac{b^2}{2}$. On le trouve en cherchant où $(c - \omega^2)^2 + b^2\omega^2$ est le plus petit.

:::point id=P5 type=nombre reponse="7" unite="rad/s"
$x'' + 49x = \cos\omega t$. Pour quelle pulsation y a-t-il résonance ?
:::

## La fuir, ou la chercher {#S7}

:::methode titre="Éloigner un moteur de la résonance"
1. Convertis : $\omega = \frac{2\pi \times \text{tours par minute}}{60}$.
2. Calcule la pulsation propre $\sqrt{\frac{k}{m}}$.
3. Trop proches ? Change la raideur ou la masse, ou ajoute un frottement.
:::

:::point id=P6 type=nombre reponse="90" unite="N/m"
Une masse de $10$ kg doit avoir une pulsation propre de $3$ rad/s. Quelle raideur choisir ?
:::

## Comme en examen {#S8}

:::exemple titre="Un problème complet"
$x'' + 2x' + 5x = 20\cos t$, avec $x(0) = 4$ et $x'(0) = 0$. Décris le mouvement.

--- solution ---

1. Partie libre : $r^2 + 2r + 5 = 0$ donne $-1 \pm 2i$. Le transitoire est $e^{-t}(A\cos 2t + B\sin 2t)$.
2. Partie forcée : $Z = \frac{20}{(5 - 1) + 2i} = \frac{20(4 - 2i)}{20} = 4 - 2i$.
3. On prend la partie réelle de $(4 - 2i)(\cos t + i\sin t)$ : $4\cos t + 2\sin t$.
4. Départ : $4 + A = 4$, donc $A = 0$. Vitesse : $2 + 2B - A = 0$, donc $B = -1$.
5. $x = 4\cos t + 2\sin t - e^{-t}\sin 2t$. L'amplitude finale est $\sqrt{16 + 4} \approx 4{,}5$.
:::

**Ton tour.** Refais cet exemple sur une feuille, avec $x(0) = 0$. Qu'est-ce qui change dans le transitoire ? Et après une minute ?

## Récapitulatif {#S9}

:::resume
- La réponse copie la forme de la force.
- Toutes les solutions : $y_p + y_h$.
- Le départ s'oublie, la force reste.
- Cosinus : passe par $e^{i\omega t}$, puis prends le module.
- Résonance : $\omega = \sqrt{\frac{k}{m}}$.
- Pour la fuir : change $k$, $m$, ou freine.
:::

:::references
- [mit-18-03] couvre : les oscillations forcées, la réponse en exponentielle complexe et la résonance ; en anglais.
:::
