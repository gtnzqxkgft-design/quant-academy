## Du noyau à l'Univers observable {#S1}

:::mission ref=K01 kp=PHYS-101.C4:temps-lumiere retour=S5 titre="Voyager 1 et l'étoile la plus proche"
Le 18 novembre 2026, la sonde Voyager 1 est devenue le premier engin humain à un jour-lumière de la Terre, après près de cinquante ans de voyage. Est-ce loin, comparé à l'étoile la plus proche du Soleil ? Estime, et indique ta confiance : à la fin du chapitre, tu sauras le calculer.
--- apres ---
Proxima est à $4{,}2465 \times 365{,}25 \approx 1\,551$ jours-lumière. La distance de Voyager 1 en vaut donc environ $\dfrac{1}{1\,551}$, moins d'un millième. Pour aller aussi loin au même rythme moyen, il faudrait environ $1\,500$ fois près de cinquante ans : des dizaines de milliers d'années.
:::

:::predire ref=K02 kp=PHYS-101.C4:echelle-tailles confiance=oui titre="Du noyau à l'Univers"
Le plus petit objet de ce chapitre est le noyau d'un atome ; le plus grand, l'Univers observable. Prédis l'écart entre les deux.
--- apres ---
Une personne, de l'ordre du mètre, est entre les deux : une quinzaine de puissances de dix au-dessus du proton, un peu plus de vingt-six au-dessous de l'Univers observable. Aucune règle ordinaire ne peut montrer les deux bouts à la fois.
:::

:::carte kp=PHYS-101.C4:echelle-tailles lire=def-puissance-taille figure=echelle-univers titre="Quarante décades"
Pour situer un objet, écris sa taille en mètres en notation scientifique, $a \times 10^{n}$ : l'exposant $n$ le range entre $10^{n}$ et $10^{n+1}$ m. Sur la figure, chaque graduation multiplie la longueur par cent mille, du proton à l'Univers observable.
:::

:::exemple kp=PHYS-101.C4:echelle-tailles ref=K03 pourquoi_apres=2 titre="La Station spatiale, résolu"
L'Agence spatiale européenne donne pour la Station spatiale internationale une altitude de $370$ à $460$ km. Dans quelle puissance de dix se trouve-t-elle ?
--- etape but="Convertir en mètres" ---
$370 \text{ km} = 370\,000 \text{ m} = 3{,}7 \times 10^{5}$ m, et $460 \text{ km} = 4{,}6 \times 10^{5}$ m.
--- etape but="Lire l'exposant" ---
Les deux bornes ont l'exposant $5$ : la Station orbite entre $10^{5}$ et $10^{6}$ m d'altitude.
:::

:::estompe ref=K04 kp=PHYS-101.C4:echelle-tailles montrer=2 parties=b titre="Voyager 1, avec de l'aide"
Même méthode pour la distance de Voyager 1. La notation scientifique est écrite ; termine.
--- etape but="Écrire en kilomètres" ---
$25\,902\,068\,356 \text{ km} \approx 2{,}59 \times 10^{10}$ km.
--- etape but="Passer aux mètres" ---
Un kilomètre vaut $10^{3}$ m : on multiplie par $10^{3}$, donc on ajoute $3$ à l'exposant.
--- etape but="Lire l'exposant" ---
$2{,}59 \times 10^{13}$ m : l'exposant vaut $13$.
:::

:::carte ref=K05 kp=PHYS-101.C4:echelle-tailles titre="À toi, sans aide"
Sans aide : convertis d'abord en mètres, puis lis l'exposant.
:::

:::carte kp=PHYS-101.C4:rapport-tailles lire=prop-rapport-tailles titre="Comparer par le rapport"
Pour comparer $A = a \times 10^{n}$ m et $B = b \times 10^{m}$ m, divise : $\dfrac{A}{B} = \dfrac{a}{b} \times 10^{\,n - m}$. La différence des exposants compte les puissances de dix ; le quotient des mantisses corrige d'au plus une. Attention aux exposants négatifs : $-11 - (-16) = 5$.
:::

:::piege ref=K06 kp=PHYS-101.C4:rapport-tailles confiance=oui titre="L'atome et son noyau"
--- apres ---
Grossis le noyau jusqu'à une bille de $1$ cm de rayon : l'atome aurait un rayon d'environ $630$ m. En oubliant les mantisses, tu annoncerais $1$ km. Presque tout l'atome est vide.
:::

:::carte ref=K07 kp=PHYS-101.C4:rapport-tailles titre="À toi, sans aide"
Sans aide : divise les mantisses, soustrais les exposants, puis écris le résultat comme un nombre.
:::

:::pont ref=K08 kp=PHYS-101.C4:rapport-tailles domaine=info titre="Des octets aux téraoctets"
Les préfixes du SI servent aussi pour les données : kilooctet, mégaoctet, gigaoctet, téraoctet. En informatique, on compte aussi en puissances de deux : $2^{10} = 1\,024$, proche de $10^{3}$.
--- apres ---
$\dfrac{10^{12}}{10^{3}} = 10^{9}$ : un milliard de kilooctets dans un téraoctet. En puissances de deux, $2^{40} \approx 1{,}0995 \times 10^{12}$ : l'écart avec $10^{12}$ atteint $10$ %, et il grandit à chaque préfixe.
:::

:::memo ref=K09 kp=PHYS-101.C4:echelle-tailles titre="À retenir : en mètres d'abord"
:::

:::recap refs=K05,P1 titre="Sans regarder"
:::

## L'échelle logarithmique {#S2}

:::predire ref=K10 kp=PHYS-101.C4:echelle-log confiance=oui titre="Une règle ordinaire"
Une règle ordinaire place chaque longueur à sa vraie proportion. Que devient le système solaire quand la règle va jusqu'au bord de l'Univers observable ? Prédis, puis indique ta confiance.
--- apres ---
$\dfrac{1{,}5 \times 10^{11}}{4{,}3 \times 10^{26}} \approx 3{,}5 \times 10^{-16}$ : sur $10$ cm, cela fait $3{,}5 \times 10^{-15}$ cm. Sur une règle ordinaire, tout le système solaire est écrasé contre le zéro. Pour voir toute l'échelle, on place les exposants, pas les valeurs.
:::

:::carte kp=PHYS-101.C4:echelle-log lire=def-echelle-log figure=log-lineaire titre="Une décade, un pas"
Sur une échelle logarithmique, on place $x$ à la hauteur $p$ telle que $x = 10^{p}$ : c'est le logarithme décimal, $\log_{10} x$. Les graduations $1$, $10$, $100$, $1\,000$ sont également espacées ; chaque pas, une décade, multiplie par $10$. Une valeur $a \times 10^{n}$ se place à $n + \log_{10} a$.
:::

:::exemple kp=PHYS-101.C4:echelle-log ref=K11 pourquoi_apres=2 titre="La Station sur l'échelle, résolu"
Avec une altitude de $400$ km, à quelle hauteur placer la Station spatiale sur l'échelle logarithmique des longueurs en mètres ?
--- etape but="Écrire en mètres" ---
$400$ km $= 4 \times 10^{5}$ m : la Station est dans la décade qui va de $10^{5}$ à $10^{6}$ m.
--- etape but="Ajouter le logarithme de la mantisse" ---
$\log_{10} 4 \approx 0{,}60$, donc la hauteur vaut $5 + 0{,}60 = 5{,}60$.
:::

:::estompe ref=K12 kp=PHYS-101.C4:echelle-log montrer=1 parties=b titre="La Terre, avec de l'aide"
Même méthode pour le rayon de la Terre. La décade est lue ; termine.
--- etape but="Lire la décade" ---
L'exposant vaut $6$ : le rayon est entre $10^{6}$ et $10^{7}$ m.
--- etape but="Ajouter le logarithme" ---
$6 + 0{,}81 = 6{,}81$.
:::

:::carte ref=K13 kp=PHYS-101.C4:echelle-log titre="À toi, sans aide"
Sans aide : trouve la décade, puis ajoute le logarithme de la mantisse. Attention au signe quand l'exposant est négatif.
:::

:::carte kp=PHYS-101.C4:echelle-log lire=prop-log-rapport titre="Même écart, même rapport"
Sur une échelle logarithmique, l'écart entre deux points mesure leur rapport : $\dfrac{B}{A} = 10^{\,q - p}$. De $10$ à $100$ ou de $1\,000$ à $10\,000$, le rapport vaut $10$ : même écart, une décade. Un écart de $0{,}30$ correspond à un rapport d'environ $2$.
:::

:::piege ref=K14 kp=PHYS-101.C4:echelle-log confiance=oui titre="Le milieu de l'échelle"
--- apres ---
Le milieu est à la hauteur $\dfrac{0 + 6}{2} = 3$ : la longueur $10^{3}$ m. De $1$ m à $10^{3}$ m et de $10^{3}$ m à $10^{6}$ m, le rapport vaut $1\,000$ les deux fois. Le milieu ordinaire, $5 \times 10^{5}$ m, se place à la hauteur $5{,}70$, tout près du haut.
:::

:::pont ref=K15 kp=PHYS-101.C4:echelle-log domaine=finance titre="Une crise en échelle logarithmique"
Entre le 9 octobre 2007 et le 9 mars 2009, l'indice S&P 500, qui suit 500 grandes entreprises américaines, a perdu plus de la moitié de sa valeur. Les graphiques boursiers de longue durée utilisent souvent une échelle logarithmique : voici pourquoi.
--- apres ---
$\dfrac{1\,565{,}15}{676{,}53} \approx 2{,}31$ : la chute divise par $2{,}31$, la remontée multiplie par $2{,}31$. Même rapport, même hauteur. Les pourcentages trompent : $-56{,}78$ % et $+131{,}35$ % décrivent le même mouvement, aller et retour. Ces chiffres décrivent le passé.
:::

:::python kp=PHYS-101.C4:echelle-log titre="La hauteur avec Python"
```python
import math
altitude_m = 400e3
print(round(math.log10(altitude_m), 2))
```
```sortie
5.6
```
--- apres ---
$400$ km $= 4 \times 10^{5}$ m, et $\log_{10}(4 \times 10^{5}) = 5 + \log_{10} 4 \approx 5{,}60$. `round(..., 2)` arrondit à deux décimales, et Python n'écrit pas le zéro final : il affiche `5.6`.
:::

:::memo ref=K16 kp=PHYS-101.C4:echelle-log titre="À retenir : une décade"
:::

:::recap refs=K13,P3 titre="Sans regarder"
:::

## Les distances des étoiles et des galaxies {#S3}

:::predire ref=K17 kp=PHYS-101.C4:distances-astro confiance=oui titre="À quel point la connaît-on ?"
La galaxie d'Andromède est notre grande voisine. Avec quelle précision connaît-on sa distance ? Prédis, puis indique ta confiance.
--- apres ---
C'est mieux que $2$ %, pour une galaxie dont la lumière voyage depuis deux millions et demi d'années. En distance, ce petit pourcentage représente quand même des dizaines de milliers d'années-lumière.
:::

:::carte kp=PHYS-101.C4:distances-astro lire=def-incertitude titre="Valeur et incertitude"
$761 \pm 11$ kpc : la mesure vaut $761$ kpc, la vraie valeur est probablement entre $750$ et $772$. L'incertitude absolue vaut $11$ kpc ; l'incertitude relative, $\dfrac{11}{761} \approx 1{,}4$ %. Une conversion multiplie la valeur et l'incertitude absolue par le même facteur ; l'incertitude relative ne change pas.
:::

:::carte kp=PHYS-101.C4:distances-astro titre="Proxima du Centaure"
L'étoile la plus proche du Soleil. La NASA donne $4{,}2$ années-lumière. Le satellite Gaia a mesuré sa parallaxe, un petit déplacement apparent au fil de l'année : on en déduit $4{,}2465$ al, à moins de $0{,}001$ al près. Les deux valeurs sont compatibles : l'une est arrondie au dixième.
:::

:::exemple kp=PHYS-101.C4:distances-astro ref=K18 pourquoi_apres=2 titre="Proxima en km et en ua, résolu"
Exprime la distance de Proxima du Centaure, $4{,}2465$ al, en kilomètres et en unités astronomiques.
--- etape but="Convertir en kilomètres" ---
$4{,}2465 \, \text{al} \times \dfrac{9{,}4607 \times 10^{12} \, \text{km}}{1 \, \text{al}} \approx 4{,}0175 \times 10^{13}$ km.
--- etape but="Convertir en unités astronomiques" ---
$4{,}2465 \, \text{al} \times \dfrac{63\,241 \, \text{ua}}{1 \, \text{al}} \approx 268\,553$ ua.
:::

:::estompe ref=K19 kp=PHYS-101.C4:distances-astro montrer=1 parties=b titre="Andromède, avec de l'aide"
Même méthode pour la galaxie d'Andromède. Le kiloparsec est converti ; termine.
--- etape but="Convertir le kiloparsec" ---
$1$ kpc $= 1\,000$ pc $\approx 3\,261{,}56$ al.
--- etape but="Multiplier" ---
$761 \times 3\,261{,}56 \approx 2\,482\,047$ al.
--- etape but="Écrire en millions" ---
Environ $2{,}48$ millions d'années-lumière.
:::

:::carte ref=K20 kp=PHYS-101.C4:distances-astro titre="À toi, sans aide"
Sans aide : écris le facteur de conversion avec ses unités, puis donne le résultat dans l'unité demandée.
:::

:::carte kp=PHYS-101.C4:distances-astro titre="La Voie lactée : un ordre de grandeur"
Le disque de notre galaxie n'a pas de bord net. La NASA donne environ $100\,000$ al de diamètre ; en 2018, une équipe a trouvé des étoiles du disque à plus de $26$ kpc du centre, soit au moins $170\,000$ al de diamètre. On retient l'ordre de grandeur : $10^{5}$ al, de l'ordre de $10^{21}$ m.
:::

:::piege ref=K21 kp=PHYS-101.C4:distances-astro confiance=oui titre="Un nombre trop précis"
--- apres ---
Un nombre n'a droit qu'aux chiffres que la mesure garantit. Pour Proxima, $4{,}2465$ al est justifié : Gaia l'a mesurée à moins de $0{,}001$ al près.
:::

:::carte kp=PHYS-101.C4:distances-astro titre="L'Univers observable"
C'est la région d'où la lumière a eu le temps de nous parvenir. Son rayon se calcule avec un modèle de l'expansion : environ $45{,}7$ milliards d'al jusqu'à la source de la plus ancienne lumière visible, $46{,}5$ en remontant au tout début. On écrit « environ $46$ milliards d'années-lumière », soit environ $4{,}3 \times 10^{26}$ m.
:::

:::memo ref=K22 kp=PHYS-101.C4:distances-astro titre="À retenir : al, ua, km"
:::

:::recap refs=K20,P4 titre="Sans regarder"
:::

## Le temps de trajet de la lumière {#S4}

:::predire ref=K23 kp=PHYS-101.C4:temps-lumiere confiance=oui titre="La lumière de Proxima"
Ce soir, un télescope de l'hémisphère Sud vise Proxima du Centaure, l'étoile la plus proche du Soleil. Voit-il l'étoile telle qu'elle est maintenant ? Prédis, puis indique ta confiance.
--- apres ---
Le même décalage existe partout : tu vois le Soleil tel qu'il était il y a environ $8$ minutes, et la Lune telle qu'elle était il y a un peu plus d'une seconde.
:::

:::carte kp=PHYS-101.C4:temps-lumiere lire=prop-temps-lumiere titre="Durée = distance / vitesse"
La lumière parcourt $d$ dans le vide en $t = \dfrac{d}{c}$, avec $c = 299\,792\,458$ m/s. Pour une distance en années-lumière, la durée en années est le même nombre. Regarder loin, c'est donc regarder le passé : on voit un objet tel qu'il était quand sa lumière l'a quitté.
:::

:::exemple kp=PHYS-101.C4:temps-lumiere ref=K24 pourquoi_apres=2 titre="Voyager 1, résolu"
Le 18 novembre 2026, Voyager 1 était à $25\,902\,068\,356$ km de la Terre. Combien de temps un signal radio, qui voyage à la vitesse de la lumière, met-il pour lui parvenir ?
--- etape but="Diviser par la vitesse de la lumière" ---
$t = \dfrac{25\,902\,068\,356 \text{ km}}{299\,792{,}458 \text{ km/s}} \approx 86\,400$ s.
--- etape but="Convertir en heures" ---
$\dfrac{86\,400}{3\,600} = 24$ h : la sonde est à un jour-lumière.
:::

:::estompe ref=K25 kp=PHYS-101.C4:temps-lumiere montrer=2 parties=b titre="Une sonde lointaine, avec de l'aide"
Une sonde lointaine et le délai de sa réponse. L'aller et le retour sont calculés ; termine.
--- etape but="Durée d'un trajet" ---
$40 \times 499{,}0 = 19\,960$ s.
--- etape but="Aller et retour" ---
$2 \times 19\,960 = 39\,920$ s.
--- etape but="Convertir en heures" ---
$\dfrac{39\,920}{3\,600} \approx 11{,}1$ h.
:::

:::carte ref=K26 kp=PHYS-101.C4:temps-lumiere titre="À toi, sans aide"
Sans aide : divise la distance par la vitesse de la lumière, puis convertis les secondes.
:::

:::piege ref=K27 kp=PHYS-101.C4:temps-lumiere confiance=oui titre="Une photo d'Andromède"
--- apres ---
La lumière qui touche le capteur a quitté Andromède il y a environ $2{,}48$ millions d'années : la photo montre ce passé. Ce que la galaxie est devenue depuis, aucune lumière ne nous l'a encore appris.
:::

:::pont ref=K28 kp=PHYS-101.C4:temps-lumiere domaine=physique titre="Piloter une sonde à un jour-lumière"
Une sonde à un jour-lumière, comme Voyager 1 en novembre 2026, reçoit ses commandes par radio, à la vitesse de la lumière, et renvoie de même sa confirmation.
--- apres ---
$24$ h pour l'aller, $24$ h pour le retour : au moins $48$ h entre l'envoi et la confirmation. Impossible de piloter la sonde en direct : chaque manœuvre se prépare à l'avance.
:::

:::memo ref=K29 kp=PHYS-101.C4:temps-lumiere titre="À retenir : la durée du trajet"
:::

:::recap refs=K26,P5 titre="Sans regarder"
:::

## Ce qu'il faut retenir {#S5}

:::classer ref=K30 kp=PHYS-101.C4:echelle-log titre="Quel outil ?"
Une unité se choisit à la taille de ce qu'elle mesure ; un graphique, à l'écart entre ses valeurs.
:::

:::recap refs=K05,K07,K13,K20,K26 titre="Tout le chapitre, sans regarder"
Cinq questions à nouvelles valeurs, une par grande idée du chapitre : puissance de dix, rapport, échelle logarithmique, distances, temps de trajet.
:::
