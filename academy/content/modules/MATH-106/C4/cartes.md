## L'angle qui se mesure en chemin {#S1}

:::mission ref=K01 kp=MATH-106.C4:petits-angles retour=S6 titre="Le calculateur qui triche"
Tu accompagnes l'ingénieure d'un parc d'attractions. Elle te montre le bateau à balancier, puis la boîte qui le freine : « Cette boîte triche. Elle met l'angle à la place de son sinus. La vraie question, c'est jusqu'où. »
--- apres ---
Remplacer une fonction par sa tangente marche tant que l'écart reste petit. Le terme suivant du développement dit jusqu'où tu peux aller.
:::

:::predire ref=K02 kp=MATH-106.C4:radian confiance=oui titre="Deux calculatrices, un seul sinus"
Avant de remplacer un sinus, il faut savoir de quoi on prend le sinus.
--- apres ---
Une calculatrice ne prévient pas quand elle est dans le mauvais réglage. Pour comprendre cette autre unité, monte dans la grande roue.
:::

:::carte ref=K03 kp=MATH-106.C4:radian titre="À toi : cinq mètres de tour"
Tu connais le chemin parcouru. Retrouve l'angle, avec le périmètre du cercle.
--- apres ---
Tu as divisé par la longueur du tour, puis multiplié par $360$. Mais $360$ est une convention humaine. Sans elle, il reste *chemin divisé par rayon* : ici, $\dfrac{5}{10} = 0{,}5$. Ce nombre-là n'a besoin d'aucune convention.
:::

:::carte ref=K04 kp=MATH-106.C4:radian lire=def-radian figure=roue titre="Le mot : radian"
L'angle en **radians** est le chemin parcouru sur le cercle, divisé par le rayon. Sur une roue de rayon $1$, l'angle **est** le chemin.

Un tour complet vaut $2\pi$ radians. Un demi-tour, 180 degrés, vaut $\pi$ radians.
:::

:::carte ref=K05 kp=MATH-106.C4:radian lire=def-sinus figure=nacelle titre="Où est la nacelle ?"
Sur une roue de rayon $1$, la nacelle part de la droite et avance d'un chemin $t$. Elle se trouve alors en $(\cos t \, ; \sin t)$. Le **sinus** donne sa hauteur, le **cosinus** dit où elle est de gauche à droite.
--- apres ---
Le cosinus ne voit pas le sens de la marche : $\cos(-t) = \cos t$, il est **pair**. Le sinus change de signe : $\sin(-t) = -\sin t$, il est **impair**. Et regarde la hauteur : $0{,}0998$, pour un chemin de $0{,}1$. Tiens, tiens.
:::

:::estompe ref=K06 kp=MATH-106.C4:radian montrer=0 titre="La vitesse donne les dérivées"
**L'idée** : la vitesse est la dérivée de la position. Trouve la flèche, tu auras les deux dérivées d'un coup.
--- etape but="Regarder le départ" ---
En $(1 \, ; 0)$, la nacelle part droit vers le haut : sa vitesse est $(0 \, ; 1)$.
--- etape but="Tourner d'un quart de tour" ---
La vitesse reste perpendiculaire au rayon. Un quart de tour change $(a \, ; b)$ en $(-b \, ; a)$.
--- etape but="Lire les deux dérivées" ---
Position $(\cos t \, ; \sin t)$, vitesse $(-\sin t \, ; \cos t)$ : $\cos' = -\sin$ et $\sin' = \cos$. C'est un argument de mouvement ; la preuve par les limites est dans les livres.
:::

:::piege ref=K07 kp=MATH-106.C4:radian confiance=oui titre="Une pente de 0,017"
--- apres ---
En degrés, chaque dérivée traînerait un facteur $\dfrac{\pi}{180}$. Dans ce chapitre, tous les angles des formules sont donc en **radians**. Les degrés ne servent qu'à parler.
:::

## Sinus et cosinus en polynômes {#S2}

:::manipuler modele=secante f="sin(x)" a=0 h=1 h_crans=0.125,0.25,0.5,1 x_min=-0.5 x_max=1.5 approximation=oui ref=K08 kp=MATH-106.C4:sinus-cosinus titre="Une tangente trop bonne"
D'habitude, un pas deux fois plus petit divise l'erreur de la tangente par quatre. Descends $h$ cran par cran et compare les erreurs. Ici, que se passe-t-il ?
--- apres ---
Par huit, pas par quatre. Il manque quelque chose entre cette courbe et sa tangente : un terme en $x^2$. Pour le prouver, dérivons.
:::

:::predire ref=K09 kp=MATH-106.C4:sinus-cosinus titre="Dériver en rond"
Le sinus se dérive sans jamais se compliquer. Regarde où il finit.
--- apres ---
Au bout de quatre, on retombe sur ses pieds. En $0$, ces dérivées valent $1$, $0$, $-1$, $0$, puis cela recommence. La seconde est nulle : voilà pourquoi ta tangente était trop bonne.
:::

:::estompe ref=K10 kp=MATH-106.C4:sinus-cosinus montrer=1 parties=b,c titre="Le polynôme du sinus"
**L'idée** : la recette du chapitre précédent, au point $0$. Devant $x^k$, la dérivée $k$-ième en $0$, divisée par $k!$.
--- etape but="Relever les valeurs en 0" ---
$\sin 0 = 0$, puis les dérivées : $1$, $0$, $-1$, $0$, $1$.
--- etape but="Diviser par la factorielle" ---
Devant $x^3$ : $\dfrac{-1}{3!}$. Devant $x^5$ : $\dfrac{1}{5!}$.
--- etape but="Écrire le polynôme" ---
$$\sin x \approx x - \dfrac{x^3}{6} + \dfrac{x^5}{120}$$
:::

:::carte ref=K11 kp=MATH-106.C4:sinus-cosinus lire=prop-sin-cos figure=sinus-entre titre="Une fois sur deux, et les signes alternent"
Près de $0$ :
$$\sin x \approx x - \dfrac{x^3}{6}$$

$$\cos x \approx 1 - \dfrac{x^2}{2} + \dfrac{x^4}{24}$$
Le sinus, impair, ne garde que les puissances impaires ; le cosinus, pair, les paires. Les livres disent aussi **développement limité**.
:::

:::classer ref=K12 kp=MATH-106.C4:sinus-cosinus titre="Ce qu'on a le droit de jeter"
On note $o(x^2)$, « petit o de $x^2$ », toute quantité qui, **divisée par** $x^2$, tend encore vers $0$. À l'ordre $2$, on la jette. À toi de trier.
--- apres ---
Tendre vers $0$ ne suffit pas : il faut y aller **plus vite** que $x^2$. La règle vaut à tout ordre : un $o(x^4)$ est ce qui, divisé par $x^4$, tend encore vers $0$.
:::

:::exemple ref=K13 kp=MATH-106.C4:sinus-cosinus pourquoi_apres=2 titre="Un sinus à la main, avec garantie"
Calcule $\sin 0{,}5$ sans touche « sin », et dis de combien tu te trompes au plus.
--- etape but="Remplacer" ---
$0{,}5 - \dfrac{0{,}5^3}{6} \approx 0{,}479\,167$.
--- etape but="Garantir" ---
Les dérivées du sinus ne dépassent pas $1$ : $M = 1$. L'erreur est d'au plus $\dfrac{0{,}5^5}{120} \approx 0{,}000\,26$.
--- etape but="Contrôler" ---
La calculatrice affiche $0{,}479\,426$. On est trop bas de $0{,}000\,259$ : la garantie tient.
:::

:::piege ref=K14 kp=MATH-106.C4:sinus-cosinus confiance=oui titre="Un sinus de moins 157"
--- apres ---
Un sinus est une coordonnée sur une roue de rayon $1$ : il reste entre $-1$ et $1$. Ce contrôle prend une seconde, et il attrape la plupart des erreurs d'unité.
:::

:::recap refs=P1,K15,P2 kp=MATH-106.C4:sinus-cosinus titre="Sans regarder"
:::

## Petits angles {#S3}

:::predire ref=K16 kp=MATH-106.C4:petits-angles confiance=oui figure=bateau titre="Le bateau qui ne monte pas"
Le gérant veut savoir s'il faut une barrière plus haute. Son calcul : « $\cos\theta$ vaut presque $1$, donc le bateau ne monte pas. »
--- apres ---
« $\cos\theta \approx 1$ » est vrai, et pourtant il efface toute la réponse. Quand on retire $1$, ce qu'on avait négligé devient **tout** ce qui reste. On garde donc le premier terme qui survit.
:::

:::manipuler modele=limite f="sin(x)/x" en=0 limite=1 epsilon=0.1 epsilon_crans=0.01,0.05,0.1 delta=1 delta_min=0.02 delta_max=1 delta_pas=0.02 x_min=-1.5 x_max=1.5 y_min=0.6 y_max=1.1 nom_x="angle (en radians)" nom_y="sinus / angle" ref=K17 kp=MATH-106.C4:petits-angles titre="Jusqu'où tricher ?"
À la hauteur $1$, le sinus et l'angle sont égaux. Règle la bande sur $0{,}05$, puis réduis $\delta$ jusqu'à ce que la courbe n'en sorte plus.
--- apres ---
Plus de trente degrés, pour $5$ % d'erreur ! La boîte du bateau, elle, n'a droit qu'à $1$ %. Il lui faut une règle qui marche sans curseur.
:::

:::estompe ref=K19 kp=MATH-106.C4:petits-angles montrer=0 titre="Justifier, comme au tableau"
**L'idée** : l'angle $\theta$ est le polynôme du sinus. Il reste à borner ce qu'on a laissé.
--- etape but="Choisir l'ordre" ---
Le terme en $\theta^2$ est nul : $\theta$ est le polynôme d'ordre $2$.
--- etape but="Majorer la dérivée suivante" ---
La dérivée troisième est $-\cos$, qui reste entre $-1$ et $1$ : $M = 1$.
--- etape but="Écrire la borne" ---
$|\sin\theta - \theta| \leq \dfrac{|\theta|^3}{6}$. Comparée à $\theta$, l'erreur est donc d'au plus $\dfrac{\theta^2}{6}$.
:::

:::carte ref=K18 kp=MATH-106.C4:petits-angles lire=prop-petits-angles titre="La règle des petits angles"
En radians, près de $0$ :
$$\sin\theta \approx \theta \qquad \cos\theta \approx 1 - \dfrac{\theta^2}{2}$$
Pour le sinus, l'erreur **relative** (l'erreur divisée par $\theta$) est d'au plus $\dfrac{\theta^2}{6}$. Un angle deux fois plus petit la divise par quatre.
:::

:::pont ref=K20 kp=MATH-106.C4:petits-angles domaine=physique titre="L'horloge qui se balance trop"
Dans le hall du parc, une vieille horloge à balancier. Son horloger l'a réglée en écrivant $\sin\theta = \theta$. Que coûte ce mensonge en une journée ?
--- apres ---
Quarante et une secondes par jour, pour 5 degrés. Un horloger préfère donc un balancement étroit et, surtout, le même d'un jour à l'autre : il peut alors corriger la longueur de la tige une fois pour toutes.
:::

:::recap refs=P3,K21,K18/2 kp=MATH-106.C4:petits-angles titre="Sans regarder"
:::

## Petits taux {#S4}

:::predire ref=K22 kp=MATH-106.C4:petits-taux confiance=oui titre="Un virgule quatre-vingt-six point"
Laisse le parc un instant. Même idée, autre décor : ici, ce qui est petit n'est plus un angle, c'est un rendement.
--- apres ---
En moyenne, l'écart d'un jour ne fait même pas un centième de point. Pourquoi les hausses n'ont-elles pas effacé les baisses ? Regardons de quel côté tombe l'erreur.
:::

:::manipuler modele=secante f="ln(1+x)" a=0 h=0.2 h_crans=-0.2,-0.1,-0.05,0.05,0.1,0.2 x_min=-0.4 x_max=0.4 approximation=oui ref=K23 kp=MATH-106.C4:petits-taux titre="De quel côté tombe l'erreur ?"
La courbe est le logarithme, la droite est $y = r$. Passe des hausses aux baisses, et lis l'erreur (vrai moins gardé) à chaque cran.
--- apres ---
Une hausse et une baisse peuvent se compenser. Leurs **erreurs**, non : elles valent toutes deux environ $-\dfrac{r^2}{2}$, et un carré oublie le signe.
:::

:::carte ref=K24 kp=MATH-106.C4:petits-taux lire=prop-petits-taux titre="La règle des petits taux"
Pour un petit taux $r$, écrit en décimal :
$$\ln(1 + r) \approx r - \dfrac{r^2}{2}$$

$$e^r \approx 1 + r + \dfrac{r^2}{2}$$
Le logarithme passe un peu **sous** sa tangente, l'exponentielle un peu **au-dessus** de la sienne. L'écart est à peu près le même.
:::

:::estompe ref=K25 kp=MATH-106.C4:petits-taux montrer=1 parties=b,c titre="Dix de gagnés, dix de perdus"
**L'idée** : suivre le logarithme, qui s'additionne d'un jour à l'autre. Tout se fait de tête.
--- etape but="Monter de 10 %" ---
$\ln 1{,}1 \approx 0{,}1 - \dfrac{0{,}01}{2} = 0{,}095$.
--- etape but="Descendre de 10 %" ---
$\ln 0{,}9 \approx -0{,}1 - \dfrac{0{,}01}{2} = -0{,}105$.
--- etape but="Additionner" ---
$0{,}095 - 0{,}105 = -0{,}01$. Les $r$ se compensent, les carrés s'ajoutent.
:::

:::pont ref=K26 kp=MATH-106.C4:petits-taux domaine=finance titre="Retrouver les points perdus"
L'**écart-type** mesure l'agitation d'un titre : la taille habituelle de ses écarts à la moyenne. Avec lui et un seul terme de Taylor, tu peux refaire l'année 2025.
--- apres ---
$18{,}17 - 1{,}88 = 16{,}29$ %, pour $16{,}31$ % constatés. À moyenne égale, plus un titre s'agite, moins il en reste : les professionnels appellent cela la **perte de volatilité** (en anglais, *volatility drag*).
:::

:::piege ref=K27 kp=MATH-106.C4:petits-taux confiance=oui titre="Moins cinquante pour cent"
--- apres ---
Pour $\ln(1 + x)$, $x$ doit rester petit. Jusqu'où, exactement, peut-on aller en ajoutant des termes ? C'est tout le sujet du chapitre suivant.
:::

:::recap refs=P4,K28,K24/2 kp=MATH-106.C4:petits-taux titre="Sans regarder"
:::

## Remplacer, multiplier, lever l'indécision {#S5}

:::predire ref=K29 kp=MATH-106.C4:composer confiance=oui titre="Dériver quatre fois, vraiment ?"
La dérivée de $e^{-x^2}$ est $-2x\,e^{-x^2}$. La suivante est $(4x^2 - 2)\,e^{-x^2}$, et cela empire. Il y a peut-être un raccourci.
--- apres ---
Une ligne, au lieu de quatre dérivées. Tu n'as pas dérivé : tu as **remplacé**. Voyons ce qui te donnait le droit de le faire.
:::

:::exemple ref=K30 kp=MATH-106.C4:composer pourquoi_apres=1 titre="La courbe en cloche"
Développe $e^{-x^2/2}$ à l'ordre $4$. C'est, à un facteur près, la courbe en cloche des statistiques.
--- etape but="Vérifier le droit de remplacer" ---
Quand $x$ tend vers $0$, $u = -\dfrac{x^2}{2}$ tend vers $0$. C'est la condition.
--- etape but="Remplacer" ---
$1 + u + \dfrac{u^2}{2}$ devient $1 - \dfrac{x^2}{2} + \dfrac{1}{2} \times \dfrac{x^4}{4}$.
--- etape but="Écrire et contrôler" ---
$e^{-x^2/2} = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{8} + o(x^4)$. Pour $x = 0{,}5$, cela donne $0{,}8828$ ; la vraie valeur est $0{,}8825$.
:::

:::piege ref=K31 kp=MATH-106.C4:composer confiance=oui titre="Remplacer sans permission"
--- apres ---
Avant tout remplacement, une seule question : est-ce que $u$ tend vers $0$ ? Sinon, sors d'abord le morceau qui ne s'annule pas.
:::

:::estompe ref=K33 kp=MATH-106.C4:composer montrer=1 parties=b,c titre="Multiplier sans tout calculer"
**L'idée** : on développe chaque facteur au **même ordre**, ici $3$. Dans le produit, tout ce qui dépasse $x^3$ est un $o(x^3)$ : inutile de le calculer.
--- etape but="Écrire les deux facteurs" ---
$\left(1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6}\right)\left(1 - \dfrac{x^2}{2}\right)$.
--- etape but="Ramasser les termes en x²" ---
$\dfrac{x^2}{2} - \dfrac{x^2}{2} = 0$ : ils disparaissent.
--- etape but="Ramasser les termes en x³" ---
$\dfrac{x^3}{6} - \dfrac{x^3}{2} = -\dfrac{x^3}{3}$. Donc $e^x\cos x = 1 + x - \dfrac{x^3}{3} + o(x^3)$.
:::

:::predire ref=K34 kp=MATH-106.C4:limites confiance=oui titre="L'élève qui jette trop tôt"
Zéro sur zéro. Tu sais factoriser et simplifier ; ici, il n'y a rien à factoriser.
--- apres ---
C'est le bateau du gérant qui recommence. Quand les gros morceaux s'annulent, la réponse est dans le premier terme qui **survit**.
:::

:::estompe ref=K35 kp=MATH-106.C4:limites montrer=0 titre="Lever l'indécision, en trois gestes"
**L'idée** : la puissance du bas dit jusqu'où développer le haut.
--- etape but="Lire le bas" ---
En bas, $x^2$. Ce qui est négligeable devant $x^2$ disparaîtra : on développe le haut à l'ordre $2$.
--- etape but="Développer le haut" ---
$\ln(1+x) - x = -\dfrac{x^2}{2} + o(x^2)$.
--- etape but="Diviser" ---
Il reste $-\dfrac{1}{2} + \dfrac{o(x^2)}{x^2}$, et ce dernier morceau tend vers $0$ : c'est la définition du petit o.
:::

:::python kp=MATH-106.C4:limites titre="La machine contre Taylor"
```python
import math
# La machine garde 16 chiffres.
# cos(1e-8) en demanderait 17 :
# 0.99999999999999995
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
--- apres ---
Taylor promet $\dfrac{1}{2}$, même pour $x = 10^{-8}$. Mais pour la machine, $\cos(10^{-8})$ est exactement $1$, et le haut vaut $0$. Rapprocher $x$ de $0$ améliore la formule et ruine la machine. Quand deux nombres presque égaux se soustraient, un bon programme calcule le développement, pas la différence.
:::

:::carte ref=K36 kp=MATH-106.C4:limites titre="À toi : remplacer, puis diviser"
Deux gestes à la suite. Vérifie d'abord que tu as le droit de remplacer.
:::

:::recap refs=P5,K32,P6 kp=MATH-106.C4:composer titre="Sans regarder"
:::

## Comme un quant {#S6}

:::carte ref=K37 kp=MATH-106.C4:petits-angles figure=horizon titre="À toi : jusqu'où voit-on ?"
Tout en haut de la grande roue, on te montre la mer. Aucune formule à connaître : un dessin, un petit angle, et tu réponds de tête.
--- apres ---
Un humain debout sur la plage voit à moins de $5$ km. La courbure de la Terre se cache dans un $\dfrac{\theta^2}{2}$.
:::

:::pont ref=K38 kp=MATH-106.C4:petits-angles domaine=pro figure=cable titre="Deux centimètres de trop"
La guirlande du parc traîne par terre : le monteur l'a coupée un tout petit peu trop longue. « Deux centimètres sur cent mètres, ça ne se verra pas. » Parie avant de calculer.
--- apres ---
On passe dessous en se baissant. Les ingénieurs lisent ce calcul à l'envers : un câble presque droit doit tirer énormément pour porter une petite charge.
:::

:::carte ref=K39 kp=MATH-106.C4:petits-taux titre="À toi : la règle pour tripler"
On te demande une règle de tête, puis on te demande **où elle est fausse**. C'est la seconde question qui compte.
:::

:::carte ref=K40 kp=MATH-106.C4:petits-taux titre="À toi : la moyenne qui ment"
« Ce titre gagne en moyenne $0{,}06$ % par séance, soit $15$ % par an. » Es-tu d'accord ?
--- apres ---
C'est le calcul de l'année 2025, fait cette fois avant l'année. Il ne prédit rien : il dit seulement ce que valent des hypothèses.
:::

:::carte ref=K41 kp=MATH-106.C4:limites titre="À toi : un à la puissance l'infini"
La base tend vers $1$, l'exposant vers l'infini. Qui gagne ?
--- apres ---
Ni l'un ni l'autre. La même forme se cache dans les intérêts composés de plus en plus souvent : tu l'y retrouveras au chapitre suivant.
:::
