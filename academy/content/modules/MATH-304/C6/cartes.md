## Une barre dans la glace {#S1}

:::mission ref=K01 kp=MATH-304.C6:chaleur retour=S6 figure=dents titre="Un profil tout en dents"
Imagine le dessin, une minute après.
--- apres ---
Les détails fins disparaissent d'abord : il reste une seule bosse. Ce chapitre montre comment le calculer.
:::

:::predire ref=K02 kp=MATH-304.C6:equations titre="Une ligne droite"
Que perd le milieu ? Que gagne-t-il ?
--- apres ---
La température d'un point ne change que si le profil est **courbé** à cet endroit.
:::

## Trois équations à reconnaître {#S2}

:::classer ref=K03 kp=MATH-304.C6:equations titre="S'étaler, voyager ou rester"
Compte les dérivées par rapport au temps.
:::

:::exemple ref=K04/1 kp=MATH-304.C6:equations pourquoi_apres=1 titre="Vérifier une solution"
$T = \mathrm{e}^{-kt} \sin(5x)$, et $\frac{\partial T}{\partial t} = 2 \frac{\partial^2 T}{\partial x^2}$.
--- etape but="Dériver selon t" ---
$\frac{\partial T}{\partial t} = -k \, T$.
--- etape but="Dériver deux fois selon x" ---
$\frac{\partial^2 T}{\partial x^2} = -25 \, T$.
--- etape but="Comparer" ---
$-k = 2 \times (-25)$, donc $k = 50$.
:::

:::carte ref=K05/1 kp=MATH-304.C6:equations lire=def-edp titre="Longtemps après"
L'équilibre, c'est une dérivée seconde nulle.
:::

:::piege ref=K06 kp=MATH-304.C6:equations confiance=oui titre="Que manque-t-il ?"
L'équation dit comment ça change, pas d'où l'on part.
--- apres ---
Une équation seule suffit-elle ? Non : il faut aussi un départ et des bords.
:::

:::recap refs=P1,K07/1 kp=MATH-304.C6:equations titre="La vitesse d'une onde"
:::

## Séparer les variables {#S3}

:::predire ref=K08 kp=MATH-304.C6:separation titre="Le temps d'un côté, l'espace de l'autre"
Que se passe-t-il, si tu ne changes que $x$ ?
--- apres ---
Une équation à deux variables devient deux équations à une variable. On note la constante $-\lambda$.
:::

:::estompe ref=K09 kp=MATH-304.C6:separation montrer=0 titre="Les ondes qui tiennent"
**L'idée** : les bouts choisissent les ondes.
--- etape but="La première" ---
Quand le sinus revient-il à zéro ?
--- etape but="La deuxième" ---
Et la fois suivante ?
--- etape but="La constante" ---
Dérive deux fois.
:::

:::carte ref=K10/1 kp=MATH-304.C6:separation figure=ondes lire=prop-ondes titre="Une barre d'une autre longueur"
Voici les trois premières ondes.
:::

:::piege ref=K11 kp=MATH-304.C6:separation confiance=oui titre="Le signe de la constante"
Essaie les deux signes.
--- apres ---
Une exponentielle peut-elle s'annuler deux fois ? Non, un sinus oui. Voilà d'où vient le signe.
:::

:::recap refs=P2,K12/1 kp=MATH-304.C6:separation titre="La note d'une corde"
:::

## La chaleur qui s'étale {#S4}

:::predire ref=K13 kp=MATH-304.C6:chaleur titre="Une bosse et des rides"
La chaleur coule du chaud vers le froid.
--- apres ---
Une onde de rang $n$ s'éteint au taux $\alpha \left(\frac{n\pi}{L}\right)^2$ : les rides partent très vite.
:::

:::carte ref=K14/1 kp=MATH-304.C6:chaleur lire=thm-chaleur titre="Le taux d'une onde"
Reprends la constante $\lambda$.
:::

:::estompe ref=K15 kp=MATH-304.C6:chaleur montrer=0 titre="Deux ondes, deux vitesses"
**L'idée** : chaque onde s'éteint à son propre rythme.
--- etape but="La première onde" ---
$n = 1$.
--- etape but="La troisième" ---
$n = 3$.
--- etape but="Le même instant" ---
$\mathrm{e}^{-9t}$ est la puissance 9 de $\mathrm{e}^{-t}$.
:::

:::manipuler ref=K16 kp=MATH-304.C6:chaleur modele=fonction famille=exponentielle u0=80 taux=-0.5 x=0 x_min=0 x_max=8 x_pas=1 niveau=4 y_min=0 y_max=90 nom_x="heures" nom_y="hauteur" unite_y=°C lettre=t sans=formule masquer=antecedent titre="La bosse qui s'aplatit"
Avance dans le temps, heure par heure.
:::

:::piege ref=K17 kp=MATH-304.C6:chaleur confiance=oui titre="Deux fois plus long"
Cherche $L$ dans la formule du taux.
--- apres ---
Pourquoi 40 et pas 20 ? Le temps de diffusion suit le **carré** de la distance.
:::

:::recap refs=P3,K18/1 kp=MATH-304.C6:chaleur titre="Du profil plat à la bosse"
:::

## L'équilibre de Laplace {#S5}

:::predire ref=K19 kp=MATH-304.C6:laplace figure=plaque titre="Où fait-il le plus chaud ?"
Rien ne bouge plus.
--- apres ---
À l'équilibre, chaque point est à la moyenne de ses voisins. Il ne peut donc pas les dépasser tous.
:::

:::carte ref=K20/1 kp=MATH-304.C6:laplace lire=prop-moyenne titre="La règle de la moyenne"
C'est ainsi qu'un ordinateur résout $\Delta u = 0$.
:::

:::estompe ref=K21 kp=MATH-304.C6:laplace montrer=0 titre="Une onde et une exponentielle"
**L'idée** : la somme des deux courbures est nulle.
--- etape but="Le rang 1" ---
Calcule les deux dérivées secondes.
--- etape but="Le rang 3" ---
Même calcul.
--- etape but="Le bord froid" ---
Remplace $y$ par 0.
:::

:::piege ref=K22 kp=MATH-304.C6:laplace confiance=oui titre="Onduler partout ?"
Essaie $\sin x \sin y$.
--- apres ---
Que vaut $\Delta(\sin x \sin y)$ ? Pas zéro : $-2 \sin x \sin y$.
:::

:::recap refs=P4,K23/1 kp=MATH-304.C6:laplace titre="Loin du bord"
:::

## Comme en examen {#S6}

:::carte ref=K24/1 kp=MATH-304.C6:laplace titre="Le centre de la plaque"
Additionne quatre plaques, avec un seul bord chaud chacune.
:::

:::carte ref=K25/1 kp=MATH-304.C6:chaleur titre="Le mur qui sèche"
L'humidité diffuse comme la chaleur.
:::

:::carte ref=K27/1 kp=MATH-304.C6:chaleur titre="Une barre isolée"
Aucune chaleur ne sort.
:::

:::carte ref=K26 kp=MATH-304.C6:equations titre="La corde lâchée"
Une onde peut aller dans deux sens.
:::

:::carte ref=K28 kp=MATH-304.C6:laplace lire=thm-max titre="Une seule solution ?"
Regarde la différence.
:::

:::carte ref=K29/1 kp=MATH-304.C6:separation titre="Le tambour carré"
Une onde dans chaque direction.
:::

:::recap refs=K30/1,K23/2 kp=MATH-304.C6:laplace titre="Le voisin manquant"
:::
