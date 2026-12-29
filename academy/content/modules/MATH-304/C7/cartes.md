## Au centre du tambour {#S1}

:::mission ref=K01 kp=MATH-304.C7:bessel retour=S6 titre="Un coup au centre"
Pense à un caillou lancé dans une mare.
--- apres ---
Cette vague porte un nom : c'est une fonction de Bessel. Dans ce chapitre, tu apprends à t'en servir.
:::

:::predire ref=K02 kp=MATH-304.C7:reconnaitre titre="Et le sinus ?"
Tu utilises déjà des fonctions sans formule simple.
--- apres ---
Bessel, Legendre, Gamma : trois noms de plus, pour trois besoins qui reviennent sans cesse.
:::

## Quelle équation, quelle fonction ? {#S2}

:::classer ref=K03 kp=MATH-304.C7:reconnaitre titre="Corde, tambour ou boule"
Regarde la forme de l'objet.
:::

:::carte ref=K04/1 kp=MATH-304.C7:reconnaitre lire=def-bessel titre="L'ordre d'une équation de Bessel"
Superpose les deux équations.
:::

:::exemple ref=K05/1 kp=MATH-304.C7:reconnaitre pourquoi_apres=1 titre="Le rang d'une équation de Legendre"
$(1 - x^2) y'' - 2x y' + 6y = 0$.
--- etape but="Chercher deux entiers qui se suivent" ---
$6 = 2 \times 3$.
--- etape but="Prendre le plus petit" ---
$n(n+1) = 6$ donne $n = 2$.
--- etape but="Nommer la solution" ---
$P_2$, finie en $-1$ et en 1.
:::

:::piege ref=K06 kp=MATH-304.C7:reconnaitre confiance=oui titre="Et si ce n'est pas un bon nombre ?"
Rien ne doit exploser aux pôles.
--- apres ---
Quels nombres sont permis ? 0, 2, 6, 12, 20… En physique quantique, c'est ce qui rend certaines grandeurs discrètes.
:::

:::recap refs=P1,K24/1 kp=MATH-304.C7:reconnaitre titre="Deux nombres à lire"
:::

## Les polynômes de Legendre {#S3}

:::predire ref=K07 kp=MATH-304.C7:legendre figure=legendre titre="Combien de passages ?"
Compte sur le dessin, puis prolonge.
--- apres ---
$P_n$ coupe l'axe $n$ fois entre $-1$ et 1, et vaut toujours 1 en 1.
:::

:::carte ref=K08/1 kp=MATH-304.C7:legendre lire=def-legendre titre="Une valeur de P₂"
Un simple polynôme.
:::

:::estompe ref=K09 kp=MATH-304.C7:legendre montrer=0 titre="Vérifier l'équation"
**L'idée** : un seul point suffit pour trouver la constante.
--- etape but="La dérivée seconde" ---
Dérive deux fois.
--- etape but="La constante" ---
Prends $x = 0$.
--- etape but="Le rang" ---
Deux entiers qui se suivent.
:::

:::carte ref=K10/1 kp=MATH-304.C7:legendre titre="Du deuxième au troisième"
C'est ainsi qu'un ordinateur les calcule.
:::

:::manipuler ref=K25 kp=MATH-304.C7:legendre modele=limite u="2/(2*n+1)" limite=0 epsilon=0.2 epsilon_crans=0.1,0.2,0.4 rang=1 rang_min=1 rang_max=20 rang_pas=1 n_max=25 y_min=-0.5 y_max=0.8 titre="Des aires de plus en plus petites"
Règle la marge sur 0,1, puis cherche le rang.
:::

:::piege ref=K11 kp=MATH-304.C7:legendre confiance=oui titre="Deux fonctions paires"
Souviens-toi des ondes de Fourier.
--- apres ---
Pourquoi zéro ? Les parties négatives du produit compensent les positives. On dit que les deux fonctions sont orthogonales.
:::

:::recap refs=P2,K12/1 kp=MATH-304.C7:legendre titre="La taille d'un polynôme"
:::

## Les fonctions de Bessel {#S4}

:::predire ref=K13 kp=MATH-304.C7:bessel figure=bessel titre="Presque un cosinus"
Regarde où la courbe pleine coupe l'axe.
--- apres ---
Loin du centre, une onde ronde ressemble de plus en plus à une onde droite, qui s'affaiblit.
:::

:::carte ref=K14/1 kp=MATH-304.C7:bessel lire=prop-bessel titre="Tout près du centre"
Deux termes suffisent.
:::

:::estompe ref=K15 kp=MATH-304.C7:bessel montrer=0 titre="Calculer une valeur de la table"
**L'idée** : additionner quelques termes d'une série.
--- etape but="Le terme 1" ---
Attention au signe.
--- etape but="Le terme 2" ---
La factorielle est au carré.
--- etape but="La somme" ---
Garde deux décimales.
:::

:::carte ref=K16 kp=MATH-304.C7:bessel titre="Lire entre deux lignes"
Une table n'a pas toutes les valeurs.
:::

:::piege ref=K17 kp=MATH-304.C7:bessel confiance=oui titre="La note d'un tambour"
Divise par 2,405 pour comparer.
--- apres ---
Quels rapports trouves-tu ? 1, puis 1,59, puis 2,30. Une corde donnerait 1, 2, 3.
:::

:::recap refs=P3,K18/1 kp=MATH-304.C7:bessel titre="Un tambour plus grand"
:::

## La fonction Gamma {#S5}

:::predire ref=K19 kp=MATH-304.C7:gamma titre="Une factorielle entre deux entiers"
1, 2, 6, 24, 120…
--- apres ---
La fonction $\Gamma$ relie ces points par une courbe lisse, grâce à une intégrale.
:::

:::carte ref=K20/1 kp=MATH-304.C7:gamma lire=def-gamma titre="Un décalage à retenir"
Gamma a un rang de retard sur la factorielle.
:::

:::estompe ref=K21 kp=MATH-304.C7:gamma montrer=0 titre="D'où vient la factorielle"
**L'idée** : intégrer par parties fait descendre l'exposant.
--- etape but="Le crochet" ---
Compare une puissance et une exponentielle.
--- etape but="Ce qui reste" ---
Dérive $t^2$.
--- etape but="Le résultat" ---
Multiplie.
:::

:::piege ref=K22 kp=MATH-304.C7:gamma confiance=oui titre="Une demi-factorielle"
Choisis bien le $x$ de la formule.
--- apres ---
Quel est le $x$ ici ? $\frac{1}{2}$, car $x + 1 = \frac{3}{2}$.
:::

:::recap refs=P4,K23/1 kp=MATH-304.C7:gamma titre="Une intégrale sans calcul"
:::

## Comme en examen {#S6}

:::carte ref=K26/1 kp=MATH-304.C7:bessel titre="Le cylindre dans la glace"
Le premier zéro doit tomber sur le bord.
:::

:::carte ref=K27/1 kp=MATH-304.C7:gamma lire=prop-gamma titre="Une exponentielle plus rapide"
Un changement de variable, puis Gamma.
:::

:::carte ref=K29 kp=MATH-304.C7:reconnaitre titre="Les lobes de l'atome"
Cherche la symétrie du problème.
:::

:::carte ref=K28 kp=MATH-304.C7:legendre titre="Décomposer un carré"
Comme une série de Fourier, avec des polynômes.
:::

:::carte ref=K30/1 kp=MATH-304.C7:bessel titre="Plus loin du caillou"
La vague faiblit, mais lentement.
:::

:::recap refs=K18/2,K14/2 kp=MATH-304.C7:bessel titre="Deux calculs de tambour"
:::
