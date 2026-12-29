## Trop court pour être une note {#S1}

:::mission ref=K01 kp=MATH-304.C5:largeur retour=S6 titre="Une note d'un centième de seconde"
Fie-toi à ton oreille.
--- apres ---
Bref dans le temps, étalé en fréquence : aucun appareil n'y peut rien. Ce chapitre explique pourquoi.
:::

:::predire ref=K02 kp=MATH-304.C5:spectre figure=spectres titre="Flûte ou claquement ?"
Chaque courbe montre les fréquences présentes.
--- apres ---
Une note longue concentre tout sur une fréquence. Un bruit bref en mélange beaucoup.
:::

## Lire un spectre {#S2}

:::carte ref=K03/1 kp=MATH-304.C5:spectre lire=def-spectre titre="Une onde, une raie"
Position : la vitesse. Hauteur : l'amplitude.
:::

:::exemple ref=K04/1 kp=MATH-304.C5:spectre pourquoi_apres=1 titre="De la période à la pulsation"
Un signal se répète toutes les 0,2 s.
--- etape but="La fréquence" ---
$1 \div 0{,}2 = 5$ tours par seconde.
--- etape but="La pulsation" ---
$\omega = 2\pi \times 5 = 10\pi$ radians par seconde.
:::

:::piege ref=K05 kp=MATH-304.C5:spectre confiance=oui titre="Des motifs de plus en plus rares"
Le motif ne change pas. Son retour, oui.
--- apres ---
Et si le motif ne revient jamais ? Les raies se touchent : la série devient une intégrale.
:::

:::recap refs=P1,K06/1 kp=MATH-304.C5:spectre titre="Assez de mesures ?"
:::

## La transformée de Fourier {#S3}

:::predire ref=K07 kp=MATH-304.C5:transformee titre="Un son qui ne revient pas"
Reprends la recette des séries de Fourier.
--- apres ---
On la note $\hat{f}(\omega)$ : combien de l'onde $\omega$ y a-t-il dans $f$ ?
:::

:::carte ref=K08/1 kp=MATH-304.C5:transformee lire=def-transformee titre="Le cas le plus simple"
En $\omega = 0$, l'onde est constante.
:::

:::estompe ref=K09 kp=MATH-304.C5:transformee montrer=0 figure=porte titre="La porte"
**L'idée** : lire la formule en trois endroits.
--- etape but="Au centre" ---
C'est une aire.
--- etape but="Un point" ---
Remplace $\omega$, puis divise.
--- etape but="Le premier zéro" ---
Quand le sinus s'annule-t-il ?
:::

:::carte ref=K10/1 kp=MATH-304.C5:transformee titre="Un son qui s'éteint"
La transformée peut être un nombre complexe.
:::

:::piege ref=K11 kp=MATH-304.C5:transformee confiance=oui titre="Le même son, plus tard"
Rien d'autre ne change.
--- apres ---
Où est passé le décalage ? Dans l'argument du nombre complexe, pas dans son module.
:::

:::recap refs=P2,K12/1 kp=MATH-304.C5:transformee titre="Dériver sans dériver"
:::

## La cloche de Gauss {#S4}

:::predire ref=K13 kp=MATH-304.C5:gaussienne titre="Un signal sans bord"
La porte s'arrêtait net. La cloche s'éteint en douceur.
--- apres ---
Une cloche dans le temps, une cloche dans le spectre.
:::

:::carte ref=K14/1 kp=MATH-304.C5:gaussienne lire=thm-gauss titre="Deux largeurs inverses"
L'une rétrécit, l'autre s'étale.
:::

:::estompe ref=K15 kp=MATH-304.C5:gaussienne montrer=0 titre="Pourquoi une cloche ?"
**L'idée** : une équation différentielle qui ne change pas.
--- etape but="Dans le temps" ---
Dérive l'exponentielle.
--- etape but="Dans le spectre" ---
Même équation, même solution.
--- etape but="La hauteur" ---
L'aire sous la cloche.
:::

:::piege ref=K16 kp=MATH-304.C5:gaussienne confiance=oui titre="Une cloche plus large"
Pense aussi à la hauteur du spectre.
--- apres ---
Que vaut $\hat{f}(0)$ ? L'aire du signal. Quand elle double, le centre du spectre double aussi.
:::

:::recap refs=P3,K17/1 kp=MATH-304.C5:gaussienne titre="Loin du centre"
:::

## Durée contre précision {#S5}

:::predire ref=K18 kp=MATH-304.C5:largeur titre="Accorder deux cordes"
440 et 441 vibrations par seconde.
--- apres ---
Pour séparer deux fréquences proches, il faut écouter longtemps.
:::

:::manipuler ref=K21 kp=MATH-304.C5:largeur modele=limite u="1/n" limite=0 epsilon=0.2 epsilon_crans=0.05,0.1,0.2 rang=1 rang_min=1 rang_max=40 rang_pas=1 n_max=50 y_min=-0.3 y_max=1.1 titre="Écouter plus longtemps"
Le rang $n$ est ici une durée, en secondes.
:::

:::carte ref=K19/1 kp=MATH-304.C5:largeur lire=thm-largeurs titre="Une limite infranchissable"
Le produit des deux largeurs a un minimum.
:::

:::carte ref=K20/1 kp=MATH-304.C5:largeur titre="Avance rapide"
Le temps se comprime.
:::

:::piege ref=K22 kp=MATH-304.C5:largeur confiance=oui titre="L'électron enfermé"
La même règle, à l'échelle de l'atome.
--- apres ---
Une incertitude de mesure, ou une propriété des ondes ? La seconde : elle ne disparaît pas avec un meilleur appareil.
:::

:::recap refs=P4,K23/1 kp=MATH-304.C5:largeur titre="Une connexion rapide"
:::

## Comme en examen {#S6}

:::carte ref=K24/1 kp=MATH-304.C5:transformee titre="Une porte plus longue"
Cherche la première annulation.
:::

:::carte ref=K26 kp=MATH-304.C5:spectre titre="Une photo sans détails"
Un bord net, c'est un saut.
:::

:::carte ref=K29/1 kp=MATH-304.C5:spectre titre="La roue qui tourne à l'envers"
Trop peu d'images par seconde.
:::

:::carte ref=K27/1 kp=MATH-304.C5:gaussienne titre="Deux flous de suite"
Multiplie les deux spectres.
:::

:::carte ref=K25 kp=MATH-304.C5:transformee lire=prop-regles titre="Une intégrale sans primitive"
L'énergie, calculée de deux façons.
:::

:::carte ref=K28 kp=MATH-304.C5:largeur titre="Le filtre idéal"
Une seule fréquence, et rien d'autre.
:::

:::recap refs=K30/1,K17/2 kp=MATH-304.C5:gaussienne titre="Lire une cloche"
:::
