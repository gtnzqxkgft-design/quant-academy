## Dérouler le cercle {#S1}

:::mission ref=K01 kp=MATH-107.C2:phase retour=S5 figure=casque titre="Le casque qui répète"
Un casque rejoue à ton oreille ce que son micro vient d'entendre, un tout petit peu plus tard. Et le bourdonnement disparaît, comme sur ce dessin. Puis arrive un son plus aigu. Réponds à l'instinct.
--- apres ---
Un même retard efface un son et en double un autre : tout dépend de la part de tour qu'il représente. Compte le retard en périodes, pas en secondes.
:::

:::predire ref=K02 kp=MATH-107.C2:courbe figure=profils titre="La valve filmée de côté"
La roue tourne sans rouler. Suis la valve du doigt pendant un tour et demi, en ne regardant que sa hauteur.
--- apres ---
La courbe est ronde en haut, mais ce n'est pas un morceau de cercle : elle traverse le milieu en pente, sans jamais être verticale.
:::

:::predire ref=K03 kp=MATH-107.C2:courbe confiance=oui titre="À mi-hauteur, à mi-temps ?"
Donne ta première idée à voix haute. Puis dessine le cercle, place le voyant à mi-hauteur, et regarde l'angle au centre.
--- apres ---
Un tiers du temps pour la première moitié de la montée, deux tiers pour la seconde. Vite au milieu, lentement près du sommet : voilà pourquoi la courbe s'arrondit.
:::

:::carte ref=K04 kp=MATH-107.C2:courbe lire=def-fonctions figure=derouler titre="Deux fonctions sortent du cercle"
À chaque nombre $t$, le cercle associe un point $M(t)$. Sa hauteur est la fonction **sinus** ; sa position horizontale, la fonction **cosinus**. Elles existent pour tout $t$, en radians, et restent entre $-1$ et $1$. Leurs courbes s'appellent des **sinusoïdes**.
:::

:::classer ref=K05 kp=MATH-107.C2:courbe titre="Cinq points avant de relier"
Au tour du cosinus. Place le point sur le cercle, lis sa position **horizontale**, et range-la. Cinq points suffisent pour dessiner toute la vague.
:::

:::pont ref=K06 kp=MATH-107.C2:courbe domaine=physique figure=membrane titre="Le son, vu de tout près"
Dans un haut-parleur, une membrane avance et recule. Elle pousse l'air, puis l'aspire : ton oreille appelle cela un son. Lis sur la courbe le moment où elle est rentrée.
--- apres ---
Un son pur est une sinusoïde. Les vrais sons en empilent plusieurs, de rythmes différents.
:::

:::recap refs=P1,K03/2 titre="Sans regarder"
:::

## Ce qui revient {#S2}

:::predire ref=K07 kp=MATH-107.C2:periode figure=deux-points titre="Deux mesures identiques"
L'atelier n'a que deux points. Un collègue conclut tout de suite. Et toi ?
--- apres ---
Une courbe peut repasser par la même hauteur sans avoir fini son tour : elle montait, maintenant elle descend. Un seul couple de points ne prouve rien.
:::

:::manipuler modele=secante f="3*cos(pi*t/4)" lettre=t a=1 a_min=0 a_max=8 a_pas=1 h=1 h_min=1 h_max=12 h_pas=1 x_min=0 x_max=20 sans=derivee unite_x=ms nom_x=temps nom_y=signal ref=K08 kp=MATH-107.C2:periode titre="L'écart qui marche partout"
Trouve un écart $h$ qui rend $f(a)$ et $f(a + h)$ égales, en partant de $a = 1$. Change ensuite le départ $a$ : l'écart tient-il encore ? Un seul survit. Laisse la sécante et le taux de côté : ils serviront à autre chose.
--- apres ---
$6$ ms marche en partant de $1$, et échoue en partant de $2$. Ce qui compte, c'est « pour **tout** départ ».
:::

:::carte ref=K09 kp=MATH-107.C2:periode lire=def-periode titre="Le mot : période"
Un signal $s$ est **périodique** s'il existe $T > 0$ tel que $s(t + T) = s(t)$ **pour tout** $t$. Sa **période** est le plus petit $T$ qui convient. Pour le sinus et le cosinus, c'est $2\pi$ : un tour complet. Connaître un signal sur une période, c'est le connaître partout.
:::

:::predire ref=K10 kp=MATH-107.C2:parite titre="Le film à l'envers"
Le point part de la droite. Une fois, il tourne vers la gauche ; l'autre fois, on passe la bande à l'envers.
--- apres ---
Remonter le temps, c'est remplacer $t$ par $-t$. Le cosinus ne s'en aperçoit pas ; le sinus change de signe.
:::

:::carte ref=K11 kp=MATH-107.C2:parite lire=def-parite figure=plier titre="Les mots : paire, impaire"
$f$ est **paire** si $f(-t) = f(t)$ pour tout $t$ : plie la feuille le long de l'axe vertical, les deux moitiés se superposent. $f$ est **impaire** si $f(-t) = -f(t)$ : un demi-tour autour de l'origine la laisse en place.
:::

:::classer ref=K12 kp=MATH-107.C2:parite titre="Plier, tourner, ou rien"
Remplace $t$ par $-t$ partout, puis compare avec le départ. L'une de ces fonctions n'obéit à aucune des deux règles.
:::

:::exemple ref=K13 kp=MATH-107.C2:periode pourquoi_apres=2 titre="Un angle monstrueux"
Calcule $\cos\left(-\dfrac{25\pi}{3}\right)$ sans calculatrice. Deux outils suffisent.
--- etape but="Effacer le signe" ---
Le cosinus est pair : $\cos\left(-\dfrac{25\pi}{3}\right) = \cos\left(\dfrac{25\pi}{3}\right)$.
--- etape but="Retirer les tours entiers" ---
$\dfrac{25\pi}{3} = 8\pi + \dfrac{\pi}{3}$ : quatre tours pour rien, puis $\dfrac{\pi}{3}$.
--- etape but="Lire sur le cercle" ---
$\cos\dfrac{\pi}{3} = \dfrac{1}{2}$.
:::

:::estompe ref=K14 kp=MATH-107.C2:periode montrer=0 titre="À ton tour, avec un sinus"
**L'idée** : le signe d'abord, les tours ensuite, la lecture à la fin. Attention, le sinus n'a pas la même symétrie.
--- etape but="S'occuper du signe" ---
Le sinus est impair : $\sin\left(-\dfrac{17\pi}{4}\right) = -\sin\left(\dfrac{17\pi}{4}\right)$.
--- etape but="Retirer les tours entiers" ---
$\dfrac{17\pi}{4} = 4\pi + \dfrac{\pi}{4}$ : deux tours, puis $\dfrac{\pi}{4}$.
--- etape but="Lire et rendre le signe" ---
$\sin\dfrac{\pi}{4} = \dfrac{\sqrt 2}{2}$, donc le résultat est $-\dfrac{\sqrt 2}{2}$.
:::

:::recap refs=P2,K11/2 titre="Sans regarder"
:::

## Milieu, amplitude, rythme {#S3}

:::predire ref=K15 kp=MATH-107.C2:amplitude figure=capteur titre="Régler l'alarme"
Ce capteur est collé sur une machine. Il ne tremble pas autour de zéro. Avant de chercher une formule, lis la courbe.
--- apres ---
Un milieu, et un écart autour du milieu. Deux nombres suffisent pour dire jusqu'où va le signal.
:::

:::carte ref=K16 kp=MATH-107.C2:amplitude lire=def-amplitude titre="Le mot : amplitude"
Une oscillation s'écrit $M + A\cos(\dots)$. $M$ est le **milieu**. $A \geq 0$ est l'**amplitude** : le plus grand écart avec le milieu. Comme un cosinus reste entre $-1$ et $1$, le signal va de $M - A$ à $M + A$.
:::

:::piege ref=K17/1 kp=MATH-107.C2:amplitude confiance=oui titre="Un signe moins devant la vague"
--- apres ---
$-\cos t$ est la même vague, retournée : ses crêtes sont à la place des creux. L'amplitude reste un nombre positif, celui qui multiplie la vague, sans son signe.
:::

:::predire ref=K18 kp=MATH-107.C2:frequence titre="Le plus aigu des deux"
Deux formules, deux nombres qui attirent l'œil dans chacune. Lequel s'entend comme une note plus haute ?
--- apres ---
Le nombre **devant** dit la force ; le nombre **dedans** dit le rythme. $400\pi$ radians par seconde, ce sont $200$ tours par seconde.
:::

:::carte ref=K19 kp=MATH-107.C2:frequence lire=def-frequence titre="Trois façons de dire un rythme"
La **fréquence** $f$ compte les vibrations par seconde, en **hertz** (Hz). Une vibration dure $T = \dfrac{1}{f}$ : c'est la période. Pendant ce temps, l'angle $\omega t$ fait un tour. Le nombre $\omega$ (« oméga »), la **pulsation**, est l'angle parcouru par seconde : $\omega = 2\pi f$.
:::

:::estompe ref=K20 kp=MATH-107.C2:frequence montrer=0 titre="D'où sort la période ? La preuve"
**L'idée** : suivre l'angle, pas la courbe. Le signal est $\cos(\omega t)$, avec $\omega > 0$.
--- etape but="Suivre l'angle" ---
De $t$ à $t + T$, l'angle passe de $\omega t$ à $\omega t + \omega T$ : il augmente de $\omega T$.
--- etape but="Trouver le plus petit retour" ---
$\cos(x + h) = \cos x$ doit tenir pour tout $x$. En $x = 0$ : $\cos h = 1$, donc $h$ est un nombre entier de tours. Le plus petit est $2\pi$, et il convient partout.
--- etape but="En tirer T" ---
$\omega T = 2\pi$ donne $T = \dfrac{2\pi}{\omega}$.
:::

:::piege ref=K21/1 kp=MATH-107.C2:frequence confiance=oui titre="Combien de fois par seconde ?"
--- apres ---
Le nombre collé à $t$ compte des **radians** par seconde. Pour compter des tours, il faut encore diviser par $2\pi$.
:::

:::classer ref=K22 kp=MATH-107.C2:frequence figure=rythmes titre="À chaque formule sa courbe"
En pointillés, $\cos x$, toujours le même. Compare la hauteur, puis le nombre de vagues entre $0$ et $2\pi$.
:::

:::python kp=MATH-107.C2:frequence titre="Un son vif, un son lent"
```python
import math
# 25 mesures par seconde
for n in range(3):
    t = n / 25
    # un signal de 24 Hz
    vif = math.cos(2 * math.pi * 24 * t)
    # un signal de 1 Hz
    lent = math.cos(2 * math.pi * t)
    # True si égaux, False sinon
    print(round(vif, 2) == round(lent, 2))
```
```sortie
True
True
True
```
--- apres ---
$1$, puis $0{,}97$, puis $0{,}88$ : les deux signaux donnent les mêmes mesures, et cela continue. Ce n'est pas une erreur du programme. Entre deux mesures, le signal vif fait presque un tour entier, et personne ne le voit.
:::

:::pont ref=K23 kp=MATH-107.C2:frequence domaine=info figure=camera titre="Le rythme qui n'existe pas"
Prendre des mesures à intervalles réguliers s'appelle **échantillonner** (*sampling*). Ici, les points racontent la vague en tirets, qui n'existe pas. La règle des ingénieurs : **plus de deux mesures** par période du signal le plus rapide.
--- apres ---
Un son enregistré, un capteur de moteur, une série de prix relevée une fois par mois : partout où l'on mesure par petits pas, un rythme trop rapide se déguise en rythme lent.
:::

:::pont ref=K24 kp=MATH-107.C2:amplitude domaine=finance titre="Des ventes qui respirent"
Jouets, glaces, voyages : beaucoup de ventes montent et descendent avec l'année. On les approche par une sinusoïde de période $12$ mois.
--- apres ---
La boutique va aussi bien qu'avant : seule la saison a tourné. Avant de commenter une baisse, on retire la vague habituelle. Tu le feras à la fin du chapitre.
:::

:::recap refs=P3,K16/2 titre="Sans regarder"
:::

## En avance, en retard {#S4}

:::predire ref=K25 kp=MATH-107.C2:phase confiance=oui titre="La vague change de place"
On ajoute $\dfrac{\pi}{3}$ à $t$, dans la parenthèse. La vague garde sa forme et sa hauteur. Où sont passées ses crêtes ?
--- apres ---
Avec un angle déjà avancé, la crête arrive **plus tôt**. Ajouter dans la parenthèse déplace la courbe vers la **gauche**.
:::

:::manipuler modele=fonction famille=affine m=0.1 p=0 p_min=0 p_max=0.75 p_pas=0.25 x=0 x_min=0 x_max=12 x_pas=0.5 niveau=1 y_min=0 y_max=2 lettre=t nom_x=temps nom_y="tours faits" unite_x=ms unite_y=tour masquer=antecedent sans=racines ref=K26 kp=MATH-107.C2:phase titre="Partir avec un quart de tour"
La droite compte les tours faits. $p$ est ce qui est déjà fait au départ. Règle-le sur un quart de tour, puis avance le temps jusqu'à finir le premier tour : c'est là que tombe la crête.
--- apres ---
Sans avance, la crête arrivait à $10$ ms. Un quart de tour déjà fait, et elle arrive un quart de période plus tôt.
:::

:::carte ref=K27 kp=MATH-107.C2:phase lire=def-phase titre="Le mot : phase"
Dans $A\cos(\omega t + \varphi)$, le nombre $\varphi$ (« phi ») est la **phase** : l'angle déjà fait à $t = 0$, en radians. Si $\varphi > 0$, la courbe est **en avance** de $\dfrac{\varphi}{\omega}$. Si $\varphi < 0$, elle est **en retard**. Un tour d'avance ne se voit pas.
:::

:::carte ref=K28 kp=MATH-107.C2:phase figure=avance titre="À toi : deux micros"
Le même son atteint deux micros. Deux écarts se lisent sur la figure : d'une crête à la suivante, sur une même courbe, et d'une courbe à l'autre. Ne les confonds pas.
:::

:::piege ref=K29/1 kp=MATH-107.C2:phase confiance=oui titre="Même retard, autre son"
--- apres ---
Un retard en millisecondes ne dit rien tout seul. Il faut le comparer à la période : le même retard peut être un quart de tour pour un son grave et bien plus pour un son aigu.
:::

:::manipuler modele=secante f="2*cos(0.2*pi*t)" lettre=t a=0 a_min=0 a_max=8 a_pas=1 h=1 h_min=1 h_max=12 h_pas=1 x_min=0 x_max=20 sans=derivee unite_x=ms nom_x=temps nom_y=son ref=K30 kp=MATH-107.C2:phase titre="L'écart qui oppose tout"
Cette fois, cherche un écart $h$ pour que $f(a)$ et $f(a + h)$ soient **opposées** : $2$ et $-2$, par exemple. Vérifie avec d'autres départs $a$.
--- apres ---
Une hauteur et son opposée, à chaque instant : si on les ajoutait, il ne resterait rien.
:::

:::estompe ref=K31 kp=MATH-107.C2:phase montrer=0 titre="Le silence, prouvé"
**L'idée** : traduire le retard en angle, puis regarder le cercle. On ajoute à $\cos(\omega t)$ sa copie, retardée d'une demi-période.
--- etape but="Traduire le retard" ---
Une période fait $2\pi$. Une demi-période fait $\pi$ : la copie s'écrit $\cos(\omega t - \pi)$.
--- etape but="Regarder le cercle" ---
Un demi-tour amène au point opposé : les deux coordonnées changent de signe. Donc $\cos(x - \pi) = -\cos x$.
--- etape but="Ajouter" ---
$\cos x + (-\cos x) = 0$, quel que soit $x$ : le silence, à chaque instant.
:::

:::exemple ref=K32 kp=MATH-107.C2:phase pourquoi_apres=3 titre="D'un relevé à une formule"
Exemple fictif. Un bras vibre entre $1$ et $7$ mm, une fois toutes les $10$ ms. Sa première crête arrive à $2$ ms. Écris sa position sous la forme $M + A\cos(\omega t + \varphi)$.
--- etape but="Le milieu et l'amplitude" ---
$\dfrac{7 + 1}{2} = 4$ et $\dfrac{7 - 1}{2} = 3$.
--- etape but="La pulsation" ---
$\omega = \dfrac{2\pi}{10} = \dfrac{\pi}{5}$ radian par ms.
--- etape but="La phase" ---
À la crête, l'angle vaut $0$ : $\dfrac{\pi}{5} \times 2 + \varphi = 0$, donc $\varphi = -\dfrac{2\pi}{5}$.
--- etape but="Le contrôle" ---
$4 + 3\cos\left(\dfrac{\pi t}{5} - \dfrac{2\pi}{5}\right)$ vaut bien $4 + 3 = 7$ en $t = 2$.
:::

:::estompe ref=K33 kp=MATH-107.C2:phase figure=capteur montrer=0 titre="Le capteur de l'alarme, en une formule"
Tu connais déjà son milieu, $2{,}7$ V, et son amplitude, $1{,}2$ V. Une ligne fine par milliseconde : lis le reste, puis écris.
--- etape but="Mesurer la période" ---
D'une crête à la suivante : de $3$ à $11$ ms, soit $8$ ms.
--- etape but="Calculer la pulsation" ---
$\omega = \dfrac{2\pi}{8} = \dfrac{\pi}{4}$.
--- etape but="Placer une crête" ---
$\dfrac{\pi}{4} \times 3 + \varphi = 0$, donc $\varphi = -\dfrac{3\pi}{4}$.
:::

:::recap refs=P4,K27/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K34 kp=MATH-107.C2:amplitude titre="À toi : le directeur est inquiet"
Il a comparé deux mois. Toi, tu connais la vague de l'année : sers-t'en.
:::

:::carte ref=K35 kp=MATH-107.C2:phase titre="À toi : dix-neuf heures, en été"
Deux relevés, une forme connue. Dessine la vague, place la crête, puis demande-toi où en est l'angle.
:::

:::carte ref=K36 kp=MATH-107.C2:periode titre="À toi : deux boucles, un même départ"
Chacune revient à son rythme. L'ensemble a son propre rythme.
:::

:::carte ref=K37 kp=MATH-107.C2:phase titre="À toi : ce que le casque efface"
La question du début, retournée : cette fois, on fixe le retard et on cherche les sons.
:::

:::carte ref=K38 kp=MATH-107.C2:frequence confiance=oui titre="À toi : la roue au cinéma"
La caméra ne voit pas un mouvement, seulement des positions. Oublie la roue : suis sa marque, d'une image à la suivante.
:::
