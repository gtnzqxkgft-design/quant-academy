## La machine invisible {#S1}

:::mission ref=K01 kp=MATH-304.C2:fluxdiv retour=S6 titre="Une salle fermée à clé"
Tu ne vois pas la machine. Tu l'entends.
--- apres ---
Mesurer sur le bord ce qui se passe à l'intérieur : c'est l'idée des deux théorèmes de ce chapitre.
:::

:::predire ref=K02 kp=MATH-304.C2:circulation titre="Le vent dans le dos"
Une force, une distance.
--- apres ---
Additionner la force le long d'un chemin, c'est calculer une **circulation**. Pour une force, on l'appelle le travail.
:::

## Le long d'un chemin {#S2}

:::exemple ref=K03/1 kp=MATH-304.C2:circulation pourquoi_apres=1 titre="Force constante, ligne droite"
$\vec{F} = (7 \,; 2)$, déplacement $(3 \,; -4)$.
--- etape but="Selon x" ---
$7 \times 3 = 21$ : la force aide.
--- etape but="Selon y" ---
$2 \times (-4) = -8$ : elle freine.
--- etape but="Au total" ---
$21 - 8 = 13$ joules.
:::

:::carte ref=K04/1 kp=MATH-304.C2:circulation titre="Un trajet horizontal"
Une seule composante travaille.
:::

:::estompe ref=K05 kp=MATH-304.C2:circulation montrer=0 titre="Un chemin courbe"
**L'idée** : avancer avec le temps $t$.
--- etape but="Un instant" ---
Force et vitesse, produit scalaire.
--- etape but="Tous les instants" ---
Le même calcul, avec la lettre $t$.
--- etape but="L'addition" ---
Une intégrale ordinaire.
:::

:::piege ref=K06 kp=MATH-304.C2:circulation confiance=oui titre="La valise"
Même départ, même arrivée.
--- apres ---
En général, une circulation dépend du chemin. Certaines forces font exception : tu vas les reconnaître.
:::

:::recap refs=P1,K07/1 kp=MATH-304.C2:circulation titre="Deux morceaux de chemin"
:::

## À travers une surface {#S3}

:::predire ref=K08 kp=MATH-304.C2:flux figure=filets titre="Trois filets"
Ils ont la même taille.
--- apres ---
Le **flux** ne compte que la vitesse **perpendiculaire** à la surface.
:::

:::carte ref=K09/1 kp=MATH-304.C2:flux lire=def-flux titre="Une plaque horizontale"
Trois composantes, une seule traverse.
:::

:::carte ref=K10/1 kp=MATH-304.C2:flux titre="La face d'un cube"
Une face carrée, posée en $x = 2$.
:::

:::piege ref=K12 kp=MATH-304.C2:flux confiance=oui titre="Le ballon dans le vent"
Une surface **fermée**, cette fois.
--- apres ---
Pour une surface fermée, on compte vers l'extérieur : ce qui entre est négatif.
:::

:::recap refs=P2,K13/1 kp=MATH-304.C2:flux titre="Entrer, sortir"
:::

## Du volume à son bord {#S4}

:::predire ref=K14 kp=MATH-304.C2:fluxdiv titre="Deux boîtes collées"
Suis l'air qui passe par la paroi commune.
--- apres ---
Empile des milliers de boîtes : il ne reste que le bord extérieur. C'est le **théorème de flux-divergence**.
:::

:::carte ref=K15/1 kp=MATH-304.C2:fluxdiv lire=thm-fluxdiv titre="Quelle que soit la forme"
Une divergence constante simplifie tout.
:::

:::manipuler ref=K11 kp=MATH-304.C2:fluxdiv modele=fonction famille=trinome a=5 b=0 c=0 x=1 x_min=0 x_max=6 x_pas=0.5 y_min=0 y_max=180 niveau=80 nom_x="côté du carré" nom_y="flux sortant" sans=formule,racines,delta,sommet masquer=antecedent titre="Agrandir le carré"
Le flux grandit avec la surface.
:::

:::estompe ref=K16 kp=MATH-304.C2:fluxdiv montrer=0 titre="Par le bord, par l'intérieur"
**L'idée** : calculer deux fois, comparer.
--- etape but="Le bord" ---
Quelle face est traversée ?
--- etape but="L'intérieur, selon x" ---
Une intégrale simple.
--- etape but="Tout le cube" ---
Chaque tranche a la même aire.
:::

:::piege ref=K17 kp=MATH-304.C2:fluxdiv confiance=oui titre="Une sphère deux fois plus grande"
La charge n'a pas changé.
--- apres ---
Surface quatre fois plus grande, champ quatre fois plus faible : d'où la loi en $1/r^2$.
:::

:::recap refs=P3,K18/1 kp=MATH-304.C2:fluxdiv titre="Retrouver la divergence"
:::

## De la surface à son contour {#S5}

:::predire ref=K19 kp=MATH-304.C2:stokes titre="Le tour du tourbillon"
Tu reviens exactement à ton départ.
--- apres ---
Une boucle peut donner un travail, si quelque chose tourne à l'intérieur : c'est le **théorème de Stokes**.
:::

:::carte ref=K20/1 kp=MATH-304.C2:stokes lire=thm-stokes titre="Le tour d'un rectangle"
Un seul calcul, au lieu de quatre côtés.
:::

:::estompe ref=K22 kp=MATH-304.C2:stokes montrer=0 figure=carre titre="Le tour d'un carré"
**L'idée** : le bord, puis l'intérieur.
--- etape but="À droite" ---
Tu montes : la deuxième composante compte.
--- etape but="En haut" ---
Tu recules : attention au signe.
--- etape but="À l'intérieur" ---
Une intégrale, fois la hauteur.
:::

:::classer ref=K21 kp=MATH-304.C2:stokes titre="Le bon raccourci"
Regarde le bord : entoure-t-il un volume, une surface, ou rien ?
:::

:::piege ref=K23 kp=MATH-304.C2:stokes confiance=oui titre="Une boucle de 12 km"
La force est un gradient.
--- apres ---
Rotationnel nul partout, donc circulation nulle sur toute boucle. Ces forces sont dites **conservatives**.
:::

:::recap refs=P4,K24/1 kp=MATH-304.C2:stokes titre="Le raccourci du potentiel"
:::

## Comme en examen {#S6}

:::carte ref=K25/1 kp=MATH-304.C2:stokes titre="Mesurer un terrain par son bord"
Un théorème, transformé en instrument.
:::

:::carte ref=K28/1 kp=MATH-304.C2:flux titre="Une vitesse qui varie"
Le débit n'est pas le même partout.
:::

:::carte ref=K30/1 kp=MATH-304.C2:circulation titre="Le plus court calcul"
Cherche un potentiel avant de calculer.
:::

:::carte ref=K26 kp=MATH-304.C2:stokes titre="Le fil électrique"
Deux affirmations vraies, qui semblent se contredire.
:::

:::recap refs=K29/1,K27 kp=MATH-304.C2:fluxdiv titre="La planète creuse"
:::
