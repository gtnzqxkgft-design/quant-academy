## L'angle qui se mesure en chemin {#S1}

:::presentation
Tu as la formule de Taylor ; il reste à s'en servir. Quatre fonctions suffisent pour presque tout : $e^x$, $\ln(1+x)$, $\sin x$ et $\cos x$. Près de $0$, chacune se remplace par un petit polynôme. On peut alors calculer de tête la montée d'une balançoire, le retard d'une horloge, ou ce que l'agitation d'un titre coûte en un an. À une condition : savoir de combien on triche.
:::

:::objectifs
- Mesurer un angle en radians et dire pourquoi le calcul l'exige.
- Écrire les développements de $e^x$, $\sin x$, $\cos x$ et $\ln(1+x)$.
- Justifier l'approximation des petits angles, avec une borne de l'erreur.
- Corriger une somme de rendements avec le terme $-\dfrac{r^2}{2}$.
- Remplacer, multiplier, et lever une forme indéterminée.
:::

Le rayon de la Terre et les rendements du fonds SPY en 2025 sont des données réelles. Le parc d'attractions, le bateau, les comptes et les autres titres sont des exemples fictifs.

Une nacelle avance de $5$ m sur une roue de $10$ m de rayon. De combien la roue a-t-elle tourné ? On peut répondre « 28,6 degrés », en passant par le nombre $360$, qui est une convention. On peut aussi répondre « $0{,}5$ », le chemin compté en rayons.

:::definition id=def-radian titre="Radian"
Sur un cercle de rayon $R$, un point parcourt un chemin de longueur $\ell$. L'angle balayé, en **radians**, est $\dfrac{\ell}{R}$. Un tour complet vaut $2\pi$ radians ; 180 degrés valent $\pi$ radians.
:::

Pour convertir, on multiplie les degrés par $\dfrac{\pi}{180} \approx 0{,}01745$. Un radian vaut environ 57,3 degrés. Sur une roue de rayon $1$, l'angle est le chemin lui-même.

:::definition id=def-sinus titre="Cosinus et sinus"
Sur le cercle de rayon $1$ centré en $(0 \, ; 0)$, un point part de $(1 \, ; 0)$ et parcourt un chemin $t$ dans le sens contraire des aiguilles d'une montre. Il arrive au point de coordonnées $(\cos t \, ; \sin t)$. Si $t$ est négatif, il part dans l'autre sens.
:::

Reculer au lieu d'avancer change le signe de la hauteur, et rien d'autre : $\cos(-t) = \cos t$ (le cosinus est **pair**) et $\sin(-t) = -\sin t$ (le sinus est **impair**).

:::propriete id=prop-derivees titre="Dérivées, en radians" admis="mit-18-01sc"
Pour tout nombre $t$ : $\sin'(t) = \cos t$ et $\cos'(t) = -\sin t$.
:::

Pourquoi ? Si la nacelle avance à la vitesse $1$, son chemin à l'instant $t$ est $t$ et sa position $(\cos t \, ; \sin t)$. Sa vitesse a pour longueur $1$ et reste perpendiculaire au rayon : c'est $(-\sin t \, ; \cos t)$. Or la vitesse est la dérivée de la position. C'est un argument de mouvement ; la preuve par les limites est dans les livres.

:::attention
Ces règles ne sont vraies qu'en radians. En degrés, la pente du sinus en $0$ vaut $\dfrac{\pi}{180} \approx 0{,}01745$, et non $1$. Avant tout calcul, vérifie le réglage : $\sin 1$ doit donner $0{,}8415$.
:::

:::point id=P1 type=nombre reponse="6" unite="m" tolerance="0.01"
Une roue de $8$ m de rayon tourne de $0{,}75$ radian. Quel chemin une nacelle parcourt-elle, en mètres ?
:::

## Sinus et cosinus en polynômes {#S2}

La tangente au sinus en $0$ est la droite $y = x$. Elle est étonnamment bonne : quand $h$ est divisé par deux, l'erreur est divisée par huit, et non par quatre. La raison est dans les dérivées successives du sinus : $\cos x$, $-\sin x$, $-\cos x$, $\sin x$, puis le cycle recommence. En $0$, elles valent $1$, $0$, $-1$, $0$. La dérivée seconde est nulle : le terme en $x^2$ n'existe pas.

:::definition id=def-petit-o titre="Négligeable : petit o"
Soit $n$ un entier. On note $o(x^n)$, quand $x$ tend vers $0$, toute quantité qui, **divisée par** $x^n$, tend vers $0$. Par exemple, $x^3$ est un $o(x^2)$, mais $5x^2$ et $\dfrac{x}{1\,000}$ n'en sont pas.
:::

:::propriete id=prop-sin-cos titre="Développements du sinus et du cosinus en 0"
Quand $x$ tend vers $0$ :
$$\sin x = x - \dfrac{x^3}{6} + o(x^4)$$

$$\cos x = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{24} + o(x^5)$$
De plus, pour **tout** $x$ : $|\sin x - x| \leq \dfrac{|x|^3}{6}$ et $\left|\cos x - 1 + \dfrac{x^2}{2}\right| \leq \dfrac{x^4}{24}$.
:::

:::demonstration de=prop-sin-cos
**Idée.** La formule de Taylor en $0$, avec $M = 1$ : toutes les dérivées du sinus et du cosinus sont, au signe près, des sinus ou des cosinus.

1. Les valeurs en $0$ de $\sin$ et de ses dérivées sont $0$, $1$, $0$, $-1$, $0$, $1$. En divisant par $k!$, on obtient $x - \dfrac{x^3}{6}$, puis $\dfrac{x^5}{120}$.
2. Le terme en $x^4$ est nul : $x - \dfrac{x^3}{6}$ est le polynôme d'ordre $4$. Son reste est d'au plus $\dfrac{|x|^5}{120}$. Divisé par $x^4$, il tend vers $0$ : c'est un $o(x^4)$.
3. De même, $x$ est le polynôme d'ordre $2$ du sinus : le reste est d'au plus $\dfrac{|x|^3}{6}$.
4. Pour le cosinus, les valeurs sont $1$, $0$, $-1$, $0$, $1$, $0$. Le terme en $x^3$ est nul : $1 - \dfrac{x^2}{2}$ est d'ordre $3$, et son reste est d'au plus $\dfrac{x^4}{24}$. Le terme en $x^5$ est nul lui aussi, d'où le $o(x^5)$.
:::

Les livres disent aussi **développement limité** : c'est un développement de Taylor dont on ne précise pas le reste, sauf qu'il est négligeable.

:::exemple titre="Un sinus à la main"
Calcule $\sin 0{,}5$ et garantis l'erreur.

--- solution ---

1. $0{,}5 - \dfrac{0{,}125}{6} \approx 0{,}479\,167$.
2. Erreur : au plus $\dfrac{0{,}5^5}{120} \approx 0{,}000\,26$.
3. Contrôle : la calculatrice donne $0{,}479\,426$. L'écart, $0{,}000\,259$, respecte la garantie.
:::

:::attention
Un angle en degrés dans $x - \dfrac{x^3}{6}$ donne n'importe quoi : pour « 10 », on trouve $-156{,}7$. En radians, 10 degrés font $0{,}174533$, et l'on trouve $0{,}173647$, à un millionième près de la vraie valeur.
:::

:::point id=P2 type=expression reponse="x - x^3/6 + x^5/120" variables=x
Donne le développement de $\sin x$ à l'ordre $5$, près de $0$ (sans écrire le reste).
:::

## Petits angles {#S3}

:::propriete id=prop-petits-angles titre="Approximation des petits angles"
Pour un angle $\theta$ en radians, proche de $0$ : $\sin\theta \approx \theta$ et $\cos\theta \approx 1 - \dfrac{\theta^2}{2}$. Pour $\theta \neq 0$, l'erreur commise sur le sinus, comparée à $\theta$, est d'au plus $\dfrac{\theta^2}{6}$.
:::

:::demonstration de=prop-petits-angles
**Idée.** Diviser par $|\theta|$ la borne du paragraphe précédent.

1. $|\sin\theta - \theta| \leq \dfrac{|\theta|^3}{6}$, parce que la dérivée troisième du sinus, $-\cos$, reste entre $-1$ et $1$.
2. On divise par $|\theta|$ : $\left|\dfrac{\sin\theta - \theta}{\theta}\right| \leq \dfrac{\theta^2}{6}$.
:::

À 5 degrés, l'erreur est de $0{,}13$ % ; à 10 degrés, de $0{,}51$ % ; à 45 degrés, elle atteint $10$ %. Un angle deux fois plus petit donne une erreur quatre fois plus petite. Pour rester sous une erreur donnée $e$, on résout $\dfrac{\theta^2}{6} = e$.

:::exemple titre="La montée d'un bateau à balancier"
Un bateau pend au bout d'un bras de $10$ m. Écarté de $\theta = 0{,}2$ radian, il monte de $10(1 - \cos\theta)$ mètres. De combien ?

--- solution ---

1. $1 - \cos\theta \approx \dfrac{\theta^2}{2} = 0{,}02$.
2. Le bateau monte d'environ $10 \times 0{,}02 = 0{,}20$ m. La valeur exacte est $0{,}1993$ m.
:::

:::attention
« $\cos\theta \approx 1$ » donnerait ici $0$. L'approximation n'est pas fausse, elle est trop courte : quand les gros termes s'annulent, il faut garder le premier terme qui survit.
:::

**L'horloge.** La physique montre que la durée d'un aller-retour d'un balancier est multipliée par environ $1 + \dfrac{\theta^2}{16}$ quand il monte jusqu'à l'angle $\theta$, frottements ignorés. À 5 degrés, soit $0{,}0873$ radian, cela fait $0{,}000476$ de plus : environ $41$ secondes de retard par jour.

:::point id=P3 type=expression reponse="3*x^2" variables=x
Un bateau pend au bout d'un bras de $6$ m. Écarté d'un petit angle $x$ (en radians), il monte de $6(1 - \cos x)$ mètres. Donne une valeur approchée de cette montée, à l'ordre $2$.
:::

## Petits taux {#S4}

:::propriete id=prop-petits-taux titre="Exponentielle et logarithme près de 0"
Quand $x$ tend vers $0$ :
$$e^x = 1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6} + o(x^3)$$

$$\ln(1+x) = x - \dfrac{x^2}{2} + \dfrac{x^3}{3} + o(x^3)$$
Pour un petit taux $r$ en décimal : $\ln(1+r) \approx r - \dfrac{r^2}{2}$ et $e^r - 1 \approx r + \dfrac{r^2}{2}$.
:::

:::demonstration de=prop-petits-taux
**Idée.** Ce sont les développements de Taylor du chapitre précédent ; il reste à voir que le reste est négligeable.

1. À l'ordre $3$, le reste de chacune des deux fonctions est d'au plus $M\dfrac{x^4}{4!}$ pour $x$ entre $-\dfrac{1}{2}$ et $\dfrac{1}{2}$, où $M$ majore la dérivée quatrième sur cet intervalle.
2. Divisé par $|x|^3$, ce reste est d'au plus $M\dfrac{|x|}{24}$, qui tend vers $0$ : c'est un $o(x^3)$.
:::

Un taux continu de $4$ % rapporte donc environ $4 + 0{,}08 = 4{,}08$ % en un an.

:::exemple titre="Dix de gagnés, dix de perdus"
Un titre gagne $10$ % puis perd $10$ %. Que devient son logarithme ?

--- solution ---

1. $\ln 1{,}1 \approx 0{,}1 - 0{,}005 = 0{,}095$.
2. $\ln 0{,}9 \approx -0{,}1 - 0{,}005 = -0{,}105$.
3. Total : $-0{,}01$. Les $r$ se compensent, les carrés s'ajoutent. En vrai, $\ln 0{,}99 \approx -0{,}01005$.
:::

:::finance faits="spy_2025_nb_rendements,spy_2025_somme_rendements_pct,spy_2025_ecart_type_pct,spy_2025_log_rendement_pct"
En 2025, les $250$ rendements journaliers du fonds SPY, qui suit $500$ grandes sociétés américaines, s'additionnent à $18{,}17$ %. Son rendement logarithmique n'est que de $16{,}31$ %. L'écart-type, la taille habituelle des écarts à la moyenne, était de $1{,}2275$ %. La correction $-\dfrac{r^2}{2}$ retire donc environ $250 \times \dfrac{0{,}012275^2}{2} \approx 0{,}0188$, soit $1{,}88$ point : on retrouve $16{,}29$ %. Cette perte due à l'agitation s'appelle la **perte de volatilité**, en anglais *volatility drag*.
:::

:::attention
Pour $r = -0{,}5$, l'ordre $2$ donne $-0{,}625$ au lieu de $-0{,}693$. Pour $\ln(1+x)$, $x$ doit rester petit ; le chapitre suivant dit jusqu'où l'on peut aller en ajoutant des termes.
:::

:::point id=P4 type=nombre reponse="0.0582" tolerance="0.0001"
Avec le développement d'ordre $2$, donne une valeur approchée de $\ln 1{,}06$, avec quatre décimales.
:::

## Remplacer, multiplier, lever l'indécision {#S5}

Dériver quatre fois $e^{-x^2}$ est pénible. Inutile : on connaît $e^u = 1 + u + \dfrac{u^2}{2} + o(u^2)$, et l'on met $-x^2$ à la place de $u$. On obtient $e^{-x^2} = 1 - x^2 + \dfrac{x^4}{2} + o(x^4)$.

:::methode titre="Remplacer"
1. Écrire la fonction avec $e^u$, $\ln(1+u)$, $\sin u$ ou $\cos u$, où $u$ dépend de $x$.
2. Vérifier que $u$ **tend vers** $0$ quand $x$ tend vers $0$. Sinon, sortir d'abord le morceau qui ne s'annule pas : $e^{1+x} = e \times e^x$.
3. Remplacer, puis jeter tout ce qui dépasse l'ordre voulu.
:::

:::exemple titre="La courbe en cloche"
Développe $e^{-x^2/2}$ à l'ordre $4$.

--- solution ---

1. $u = -\dfrac{x^2}{2}$ tend vers $0$ : le remplacement est permis.
2. $1 + u + \dfrac{u^2}{2} = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{8}$.
3. $e^{-x^2/2} = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{8} + o(x^4)$. En $0{,}5$ : $0{,}8828$, pour une vraie valeur de $0{,}8825$.
:::

:::methode titre="Multiplier"
Développer chaque facteur au même ordre $n$, puis ramasser les termes puissance par puissance, sans calculer ceux qui dépassent $x^n$.
:::

Exemple : $e^x\cos x = \left(1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6}\right)\left(1 - \dfrac{x^2}{2}\right) + o(x^3) = 1 + x - \dfrac{x^3}{3} + o(x^3)$. Le terme en $x^2$ disparaît.

:::methode titre="Lever une forme indéterminée"
1. Lire la puissance de $x$ en bas.
2. Développer le haut jusqu'à cette puissance, ou jusqu'au premier terme qui ne s'annule pas.
3. Diviser. Ce qui reste du $o$ tend vers $0$, par définition.
:::

:::exemple titre="Zéro sur zéro"
Quelle est la limite de $\dfrac{x - \sin x}{x^3}$ quand $x$ tend vers $0$ ?

--- solution ---

1. En bas, $x^3$ : on développe le sinus à l'ordre $3$ au moins.
2. $x - \sin x = \dfrac{x^3}{6} + o(x^4)$.
3. On divise : la limite est $\dfrac{1}{6}$. Remplacer $\sin x$ par $x$ aurait donné $0$, une réponse fausse.
:::

La machine a le défaut inverse. Elle garde environ $16$ chiffres ; pour elle, $\cos(10^{-8})$ est exactement $1$.

:::python
```python
import math
for x in [0.1, 0.001, 1e-8]:
    haut = 1 - math.cos(x)
    r = haut / x**2
    print(round(r, 2))
```
```sortie
0.5
0.5
0.0
```
:::

La limite est pourtant $\dfrac{1}{2}$, car $1 - \cos x = \dfrac{x^2}{2} + o(x^3)$. Quand deux nombres presque égaux se soustraient, le développement est plus sûr que la différence.

:::point id=P5 type=expression reponse="1 - 2*x^2" variables=x
Développe $\cos(2x)$ à l'ordre $2$, près de $x = 0$ (sans écrire le reste).
:::

:::point id=P6 type=expression reponse="2" forme=limite
Quelle est la limite de $\dfrac{e^x - e^{-x}}{x}$ quand $x$ tend vers $0$ ?
:::

## Comme un quant {#S6}

**Une racine derrière un carré.** Tes yeux sont à une hauteur $h$ au-dessus de la mer. Si $R$ est le rayon de la Terre et $\theta$ l'angle, vu du centre, entre toi et l'horizon, alors $\cos\theta = \dfrac{R}{R+h}$. À l'ordre $2$, $\dfrac{\theta^2}{2} \approx \dfrac{h}{R}$, et la distance est $R\theta \approx \sqrt{2Rh}$. À $50$ m de haut, avec $R = 6\,378$ km, on voit à environ $25$ km. L'air, qui courbe un peu la lumière, est ignoré. Même idée pour un câble de $100$ m allongé de $2$ cm : soulevé en son milieu, il monte de $1$ m.

**Dire où une règle est fausse.** Un capital triple en $\dfrac{\ln 3}{\ln(1+r)}$ années. Pour un taux minuscule, c'est $\dfrac{110}{t}$, avec $t$ en %. Le terme suivant multiplie la durée par $1 + \dfrac{r}{2}$ : près de $8$ %, il vaut mieux prendre $\dfrac{114}{t}$.

**La moyenne ne dit pas tout.** Une action gagne en moyenne $0{,}06$ % par séance, avec un écart-type de $2$ %. Son logarithme n'avance que de $0{,}06 - 0{,}02 = 0{,}04$ % par séance : $10$ % sur $250$ séances, et non $15$.

**Un exposant qui explose.** $(\cos x)^{1/x^2}$ se traite avec un logarithme : $\dfrac{\ln(\cos x)}{x^2}$ tend vers $-\dfrac{1}{2}$, donc la limite est $e^{-1/2} \approx 0{,}607$.

:::resume
- Radian : chemin divisé par rayon. 180 degrés $= \pi$ radians. $\sin' = \cos$ et $\cos' = -\sin$ demandent des radians.
- $\sin x = x - \dfrac{x^3}{6} + o(x^4)$ ; $\cos x = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{24} + o(x^5)$.
- $e^x = 1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6} + o(x^3)$ ; $\ln(1+x) = x - \dfrac{x^2}{2} + \dfrac{x^3}{3} + o(x^3)$.
- Petits angles : $\sin\theta \approx \theta$, erreur relative d'au plus $\dfrac{\theta^2}{6}$. Le bateau du début peut aller jusqu'à 14 degrés environ, pour $1$ % d'erreur.
- Petits taux : $\ln(1+r) \approx r - \dfrac{r^2}{2}$. Les rendements se compensent, leurs carrés s'ajoutent.
- Remplacer : seulement si $u$ tend vers $0$. Multiplier : chaque facteur au même ordre.
- Limite $\dfrac{0}{0}$ : développer jusqu'au premier terme qui ne s'annule pas.
:::

:::references
- [mit-18-01sc] couvre : dérivées du sinus et du cosinus, approximations et développements de Taylor usuels ; en anglais.
:::
