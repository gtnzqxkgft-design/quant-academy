## Dérouler le cercle {#S1}

:::presentation
Une valve de vélo monte et descend, une membrane avance et recule, des ventes grimpent en décembre et retombent en avril. Tous ces mouvements se décrivent avec un point qui tourne sur un cercle. Dans ce chapitre, tu déroules le cercle pour obtenir une courbe, puis tu apprends à la lire : son milieu, son amplitude, son rythme, son avance. À la fin, tu sais dire quels sons un casque efface, et lesquels il double.
:::

:::objectifs
- Passer du cercle aux courbes du sinus et du cosinus.
- Dire si une fonction est périodique, paire ou impaire, et s'en servir pour calculer.
- Lire le milieu, l'amplitude, la période et la phase d'un signal, sur sa courbe ou dans sa formule.
- Écrire la formule d'une oscillation à partir de quelques mesures.
:::

Le casque, les capteurs, les micros, la boutique et les températures sont des exemples fictifs. Le casque est un modèle simplifié. Tous les angles sont en radians.

Une roue tourne à vitesse constante. On note la hauteur de sa valve, comptée depuis le centre. La courbe obtenue n'est ni une ligne brisée, ni une suite de demi-cercles. La valve traverse la hauteur du centre à pleine vitesse ; près du sommet, elle se déplace presque à l'horizontale, et sa hauteur ne change presque plus.

:::definition id=def-fonctions titre="Les fonctions sinus et cosinus"
À chaque nombre $t$, on associe le point $M(t)$ du cercle trigonométrique, atteint après un angle de $t$ radians. La fonction **sinus** donne sa hauteur, $\sin t$. La fonction **cosinus** donne sa position horizontale, $\cos t$. Elles sont définies pour tout $t$ et prennent leurs valeurs entre $-1$ et $1$. Leurs courbes s'appellent des **sinusoïdes**.
:::

Cinq points suffisent pour dessiner le cosinus sur un tour : $1$ en $0$, puis $0$ en $\dfrac{\pi}{2}$, $-1$ en $\pi$, $0$ en $\dfrac{3\pi}{2}$ et $1$ en $2\pi$. On les relie par une courbe arrondie.

:::exemple titre="À mi-hauteur"
Une roue fait un tour en $36$ s. Un voyant part de la droite et monte. Quand est-il à mi-hauteur entre le centre et le sommet ?

--- solution ---

1. La hauteur vaut la moitié du rayon quand $\sin\theta = \dfrac{1}{2}$, donc pour $\theta = \dfrac{\pi}{6}$.
2. $\dfrac{\pi}{6}$ est un douzième de tour : $\dfrac{36}{12} = 3$ s.
3. Le sommet est atteint à $9$ s. La seconde moitié de la montée prend donc $6$ s, deux fois plus que la première.
:::

:::point id=P1 type=expression reponse="5pi/6"
En $t = \dfrac{\pi}{6}$, la courbe du sinus est à une certaine hauteur. À quel autre instant, entre $0$ et $\pi$, repasse-t-elle à cette hauteur ?
:::

## Ce qui revient {#S2}

Un signal vaut $2$ mV à $1$ ms, puis de nouveau $2$ mV à $7$ ms. A-t-il recommencé ? On ne peut pas le savoir : il pouvait monter la première fois et descendre la seconde. Pour parler de répétition, il faut comparer **tous** les instants.

:::definition id=def-periode titre="Période"
Une fonction $s$ est **périodique** s'il existe un nombre $T > 0$ tel que $s(t + T) = s(t)$ **pour tout** $t$. Sa **période** est le plus petit de ces nombres $T$. Le sinus et le cosinus ont pour période $2\pi$.
:::

Si $s(t + 6) = s(t)$ pour tout $t$, la période n'est pas toujours $6$ : elle peut être $3$, $2$ ou $6$ divisé par un autre entier, car plusieurs répétitions tiennent alors dans $6$.

:::attention
On ne retire à un angle que des multiples de $2\pi$. Retirer $\pi$ amène au point opposé du cercle : le cosinus et le sinus changent de signe.
:::

:::definition id=def-parite titre="Fonction paire, fonction impaire"
Une fonction $f$, définie pour tout $t$, est **paire** si $f(-t) = f(t)$ pour tout $t$ : l'axe vertical est un miroir pour sa courbe. Elle est **impaire** si $f(-t) = -f(t)$ pour tout $t$ : un demi-tour autour de l'origine laisse sa courbe en place.
:::

:::propriete id=prop-parite titre="Parité du cosinus et du sinus"
Pour tout $t$, $\cos(-t) = \cos t$ et $\sin(-t) = -\sin t$. Le cosinus est pair, le sinus est impair.
:::

:::demonstration de=prop-parite
**Idée.** Tourner dans l'autre sens, c'est regarder le cercle dans un miroir horizontal.

1. Les points $M(t)$ et $M(-t)$ partent du même endroit et tournent du même angle, l'un vers la gauche, l'autre vers la droite.
2. Ils sont donc symétriques par rapport à l'axe horizontal.
3. Cette symétrie garde la position horizontale et change le signe de la hauteur.
:::

La plupart des fonctions ne sont ni paires ni impaires. $1 + \sin t$ vaut $2$ en $\dfrac{\pi}{2}$ et $0$ en $-\dfrac{\pi}{2}$ : ces deux valeurs ne sont ni égales, ni opposées.

:::exemple titre="Réduire un angle"
Calcule $\cos\left(-\dfrac{25\pi}{3}\right)$.

--- solution ---

1. Le cosinus est pair : on calcule $\cos\dfrac{25\pi}{3}$.
2. $\dfrac{25\pi}{3} = 8\pi + \dfrac{\pi}{3}$ : quatre tours entiers, que l'on retire.
3. $\cos\dfrac{\pi}{3} = \dfrac{1}{2}$.
:::

:::point id=P2 type=expression reponse="-1/2"
Quelle est la valeur exacte de $\cos\left(-\dfrac{20\pi}{3}\right)$ ?
:::

## Milieu, amplitude, rythme {#S3}

Un capteur oscille entre $1{,}5$ V et $3{,}9$ V. Il oscille autour du milieu, $\dfrac{3{,}9 + 1{,}5}{2} = 2{,}7$ V, et s'en écarte d'au plus $\dfrac{3{,}9 - 1{,}5}{2} = 1{,}2$ V.

:::definition id=def-amplitude titre="Milieu et amplitude"
Dans $M + A\cos(\omega t + \varphi)$, le nombre $M$ est le **milieu** et le nombre $A \geq 0$ est l'**amplitude** : le plus grand écart entre le signal et son milieu. Le signal varie entre $M - A$ et $M + A$.
:::

:::attention
L'amplitude n'est ni la plus grande valeur, ni la distance entre le creux et la crête : c'est la moitié de cette distance. Et $4 - 3\cos t$ a pour amplitude $3$ : le signe moins retourne la vague, il ne la rapetisse pas.
:::

:::definition id=def-frequence titre="Période, fréquence, pulsation"
Dans $\cos(\omega t)$, avec $\omega > 0$ et $t$ en secondes, $\omega$ est la **pulsation** : l'angle parcouru par seconde, en radians. La **fréquence** $f$ est le nombre de tours par seconde, en **hertz** (Hz). On a $\omega = 2\pi f$ et $T = \dfrac{1}{f} = \dfrac{2\pi}{\omega}$.
:::

:::propriete id=prop-periode titre="La période de cos(ωt)"
Si $\omega > 0$, la fonction $\cos(\omega t)$ a pour période $T = \dfrac{2\pi}{\omega}$.
:::

:::demonstration de=prop-periode
**Idée.** On suit l'angle, pas la courbe.

1. Quand $t$ augmente de $T$, l'angle $\omega t$ augmente de $h = \omega T$. Quand $t$ prend toutes les valeurs, $x = \omega t$ aussi : on veut $\cos(x + h) = \cos x$ pour tout $x$.
2. En $x = 0$, il faut $\cos h = 1$ : le point est revenu tout à droite, donc $h$ est un nombre entier de tours. Le plus petit possible est $2\pi$.
3. Un tour entier convient pour tout $x$. Donc $\omega T = 2\pi$, et $T = \dfrac{2\pi}{\omega}$.
:::

Le facteur placé **devant** change la hauteur, le facteur placé **dedans** change le rythme. $2\cos x$ monte à $2$ et fait une vague par tour. $\cos(2x)$ ne dépasse pas $1$ et en fait deux.

:::python
```python
import math
for n in range(4):
    t = n / 25
    vif = math.cos(2 * math.pi * 24 * t)
    lent = math.cos(2 * math.pi * 1 * t)
    print(round(vif, 2), round(lent, 2))
```
```sortie
1.0 1.0
0.97 0.97
0.88 0.88
0.73 0.73
```
:::

Mesuré $25$ fois par seconde, un signal de $24$ Hz donne exactement les mêmes nombres qu'un signal de $1$ Hz. Prendre des mesures à intervalles réguliers s'appelle échantillonner (*sampling*). Pour ne pas inventer de rythme, il faut plus de deux mesures par période du signal le plus rapide.

:::finance sans_donnees="exemple fictif : les ventes d'une boutique de jouets"
Une boutique vend $100 + 20\cos\left(\dfrac{\pi m}{6}\right)$ milliers d'euros par mois, $m$ mois après décembre. Elle passe de $120$ en décembre à $100$ en mars : une baisse de $16{,}7$ %, sans aucune mauvaise nouvelle. Pour juger un mois, on le compare à ce que la saison laissait attendre, pas au mois de décembre.
:::

:::point id=P3 type=nombre reponse="40" unite="ms"
Un signal vaut $7 + 2\cos(50\pi t)$, avec $t$ en secondes. Quelle est sa période, en millisecondes ?
:::

## En avance, en retard {#S4}

La courbe de $\cos t$ a une crête en $0$. Celle de $\cos\left(t + \dfrac{\pi}{3}\right)$ a une crête quand $t + \dfrac{\pi}{3} = 0$, donc en $-\dfrac{\pi}{3}$ : plus tôt.

:::definition id=def-phase titre="Phase"
Dans $A\cos(\omega t + \varphi)$, avec $\omega > 0$, le nombre $\varphi$ est la **phase** (*phase*) : l'angle déjà parcouru à $t = 0$. Si $\varphi > 0$, la courbe est **en avance** de $\dfrac{\varphi}{\omega}$ sur celle de $A\cos(\omega t)$ : elle est décalée vers la gauche. Si $\varphi < 0$, elle est **en retard**, décalée vers la droite.
:::

La phase est connue à un multiple de $2\pi$ près : un tour d'avance ne se voit pas. Le sinus est un cosinus en retard d'un quart de tour : $\sin t = \cos\left(t - \dfrac{\pi}{2}\right)$.

:::exemple titre="D'un relevé à une formule"
Un signal oscille entre $2$ et $10$ V, avec une période de $6$ ms. Une crête arrive à $1$ ms. Écris-le sous la forme $M + A\cos(\omega t + \varphi)$.

--- solution ---

1. Milieu : $\dfrac{10 + 2}{2} = 6$. Amplitude : $\dfrac{10 - 2}{2} = 4$.
2. Pulsation : $\omega = \dfrac{2\pi}{6} = \dfrac{\pi}{3}$ radian par ms.
3. À la crête, l'angle vaut $0$ : $\dfrac{\pi}{3} \times 1 + \varphi = 0$, donc $\varphi = -\dfrac{\pi}{3}$.
4. Contrôle : $6 + 4\cos\left(\dfrac{\pi t}{3} - \dfrac{\pi}{3}\right)$ vaut $10$ en $t = 1$.
:::

:::attention
Un même retard en millisecondes n'est pas le même angle pour tous les sons. $2$ ms font un quart de tour à $125$ Hz, et trois quarts de tour à $375$ Hz.
:::

:::propriete id=prop-opposition titre="Une demi-période de retard efface"
Pour tout $x$, $\cos(x - \pi) = -\cos x$. La somme d'un signal $A\cos(\omega t)$ et de sa copie, retardée d'une demi-période, est nulle à chaque instant.
:::

:::demonstration de=prop-opposition
**Idée.** On traduit le retard en angle, puis on regarde le cercle.

1. Une période correspond à $2\pi$, donc une demi-période à $\pi$ : la copie vaut $A\cos(\omega t - \pi)$.
2. Reculer d'un demi-tour amène au point opposé, dont les deux coordonnées ont changé de signe : $\cos(x - \pi) = -\cos x$.
3. La somme vaut $A\cos(\omega t) - A\cos(\omega t) = 0$.
:::

Avec une période entière de retard, la copie est identique à l'original : la somme est deux fois plus grande.

:::point id=P4 type=nombre reponse="1.5" unite="ms"
Un signal vaut $5\cos\left(\dfrac{\pi t}{6} - \dfrac{\pi}{4}\right)$, avec $t$ en millisecondes. À quel instant arrive sa première crête après $t = 0$ ?
:::

## Comme un quant {#S5}

**Retirer la saison.** Un chiffre ne se compare pas au mois précédent, mais à ce que l'on attendait pour ce mois. L'écart avec la vague habituelle est la seule information nouvelle.

**Compter depuis la crête.** Pour lire une valeur sur une oscillation, on place l'origine à une crête et l'on mesure le temps en parts de tour. La phase disparaît.

**Chercher le multiple commun.** Deux signaux de périodes $6$ et $8$ se retrouvent dans le même état après $24$ : le plus petit multiple commun.

**Se demander à quelle cadence on a mesuré.** Une roue filmée peut sembler reculer. Une série de chiffres prise trop rarement peut montrer un cycle lent qui n'existe pas.

:::resume
- $\sin t$ est la hauteur du point $M(t)$, $\cos t$ sa position horizontale. Les deux restent entre $-1$ et $1$.
- Période : le plus petit $T > 0$ tel que $s(t + T) = s(t)$ pour tout $t$. Pour $\cos(\omega t)$, $T = \dfrac{2\pi}{\omega}$.
- $\cos(-t) = \cos t$ ; $\sin(-t) = -\sin t$.
- Milieu : demi-somme des extrêmes. Amplitude : demi-différence.
- $\omega = 2\pi f$ : des radians par seconde, pas des tours.
- $\varphi > 0$ : la crête arrive plus tôt, de $\dfrac{\varphi}{\omega}$.
- Une demi-période de retard efface, une période entière double.
:::

:::references
- [mit-8-03sc] couvre : oscillations, ondes et sons, avec les équations qui les produisent, pour aller plus loin ; en anglais.
:::
