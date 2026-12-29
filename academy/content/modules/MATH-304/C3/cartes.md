## L'orange {#S1}

:::mission ref=K01 kp=MATH-304.C3:volumes retour=S6 figure=orange titre="Combien de peau dans une orange ?"
Réponds d'instinct, sans calculer.
--- apres ---
Dans une boule, l'essentiel du volume est près de la surface. Ce chapitre donne le repère qui rend ce calcul facile.
:::

:::predire ref=K02 kp=MATH-304.C3:reperes titre="Décrire une route"
Le meilleur repère est celui où peu de nombres changent.
--- apres ---
Autour d'un point ou d'un axe, on remplace des distances par des angles.
:::

## Deux nouveaux repères {#S2}

:::carte ref=K03/1 kp=MATH-304.C3:reperes figure=cylindre-point lire=def-cylindriques titre="Cylindriques : un axe"
Les coordonnées polaires, plus une hauteur.
:::

:::exemple ref=K04/1 kp=MATH-304.C3:reperes pourquoi_apres=1 titre="Deux distances différentes"
Le point $(3 \,; 4 \,; 12)$.
--- etape but="Distance à l'axe" ---
$\sqrt{9 + 16} = 5$ : c'est le $r$ des cylindriques.
--- etape but="Distance à l'origine" ---
$\sqrt{25 + 144} = 13$ : c'est le $r$ des sphériques.
:::

:::piege ref=K06/1 kp=MATH-304.C3:reperes figure=sphere-point confiance=oui titre="Le même angle que sur une carte ?"
Regarde d'où part $\theta$.
--- apres ---
D'où part chaque angle ? La latitude part de l'équateur, $\theta$ part du pôle.
:::

:::estompe ref=K05 kp=MATH-304.C3:reperes montrer=0 titre="Passer en sphériques"
**L'idée** : deux triangles rectangles de suite.
--- etape but="L'axe" ---
Oublie la hauteur.
--- etape but="L'origine" ---
Ajoute la hauteur.
--- etape but="L'angle" ---
Le côté qui touche l'angle, sur l'hypoténuse.
:::

:::classer ref=K21 kp=MATH-304.C3:reperes titre="Choisir son repère"
Un point, un axe, ou des bords droits ?
:::

:::recap refs=P1,K07/1 kp=MATH-304.C3:reperes titre="Un satellite"
:::

## Des petits morceaux qui changent de taille {#S3}

:::predire ref=K08 kp=MATH-304.C3:elements titre="Un pas vers l'est"
Même angle, endroits différents.
--- apres ---
Un angle ne devient une longueur qu'une fois multiplié par un rayon.
:::

:::carte ref=K09/2 kp=MATH-304.C3:elements titre="De l'angle à la longueur"
L'angle est en radians.
:::

:::estompe ref=K10 kp=MATH-304.C3:elements montrer=0 titre="Une boîte sur la sphère"
**L'idée** : trois longueurs, puis leur produit.
--- etape but="Nord-sud" ---
Le rayon est $r$.
--- etape but="Est-ouest" ---
Le rayon est $r \sin \theta$.
--- etape but="Le volume" ---
Avec l'épaisseur $\mathrm{d}r$.
:::

:::manipuler ref=K11 kp=MATH-304.C3:elements modele=fonction famille=trinome a=4 b=0 c=0 x=1 x_min=0 x_max=6 x_pas=0.5 y_min=0 y_max=150 niveau=100 nom_x="rayon" nom_y="aire (× π)" sans=formule,racines,delta,sommet masquer=antecedent titre="L'aire d'une sphère"
Agrandis le rayon.
:::

:::piege ref=K12 kp=MATH-304.C3:elements confiance=oui titre="Peindre une boule"
L'épaisseur de peinture ne change pas.
--- apres ---
Quelle grandeur mesures-tu ? Une couche mince suit l'aire, pas le volume de la boule.
:::

:::recap refs=P2,K13/1 kp=MATH-304.C3:elements titre="Une coquille mince"
:::

## Additionner les couches {#S4}

:::predire ref=K14 kp=MATH-304.C3:volumes titre="Une boule creuse"
La moitié du rayon, est-ce la moitié de la pierre ?
--- apres ---
Doubler le rayon multiplie le volume par huit.
:::

:::carte ref=K15/1 kp=MATH-304.C3:volumes lire=prop-boule titre="Une boule, couche par couche"
Une aire, fois une épaisseur, additionnées.
:::

:::estompe ref=K16 kp=MATH-304.C3:volumes montrer=0 titre="Une masse qui varie"
**L'idée** : la même somme, avec un facteur de plus.
--- etape but="Une coquille" ---
Masse volumique, fois aire.
--- etape but="La primitive" ---
Une puissance de plus.
--- etape but="Le total" ---
On remplace $r$ par 2.
:::

:::piege ref=K17 kp=MATH-304.C3:volumes confiance=oui titre="Trois bornes et une erreur"
Le résultat a l'air propre.
--- apres ---
Un volume est-il proportionnel à $R$, ou à $R^3$ ? Cette question repère l'erreur en une seconde.
:::

:::recap refs=P3,K18/1 kp=MATH-304.C3:volumes titre="Le débit d'un tuyau"
:::

## Dériver un champ rond {#S5}

:::predire ref=K19 kp=MATH-304.C3:radial titre="Autour d'un radiateur"
Tourne autour, puis éloigne-toi.
--- apres ---
Pour un champ qui ne dépend que de $r$, le gradient est dirigé selon le rayon et vaut $f'(r)$.
:::

:::carte ref=K20/1 kp=MATH-304.C3:radial lire=prop-laplacien titre="Le laplacien en sphériques"
Une dérivée seconde, plus un terme nouveau.
:::

:::estompe ref=K22 kp=MATH-304.C3:radial montrer=0 titre="Le champ d'une planète"
**L'idée** : calculer chaque terme en $r = 2$.
--- etape but="Le premier terme" ---
Remplace dans $f''$.
--- etape but="Le second terme" ---
Attention au signe de $f'$.
--- etape but="La somme" ---
Regarde ce qui se passe.
:::

:::piege ref=K23 kp=MATH-304.C3:radial confiance=oui titre="Une seule variable, une seule dérivée ?"
Le champ ne dépend que de $r$.
--- apres ---
Pourquoi un terme de plus ? Parce que chaque couche est plus grande que la précédente.
:::

:::recap refs=P4,K24/1 kp=MATH-304.C3:radial titre="Autour d'un axe"
:::

## Comme en examen {#S6}

:::carte ref=K28/1 kp=MATH-304.C3:elements lire=prop-elements titre="Suivre un parallèle"
Le chemin est plus court que tu ne crois.
:::

:::carte ref=K25/1 kp=MATH-304.C3:radial titre="La température d'une coquille"
Deux inconnues, deux températures connues.
:::

:::carte ref=K26 kp=MATH-304.C3:radial titre="Le tuyau isolé"
Essaie chaque forme dans l'équation.
:::

:::carte ref=K29 kp=MATH-304.C3:elements titre="La calotte polaire"
Une part d'aire, avec une intégrale.
:::

:::carte ref=K30 kp=MATH-304.C3:radial lire=def-spheriques titre="Regarder avant de calculer"
Un champ qui dépend de $r$ et de $\theta$.
:::

:::recap refs=K27/1,K31/1 kp=MATH-304.C3:volumes titre="Planète et étoile"
:::
