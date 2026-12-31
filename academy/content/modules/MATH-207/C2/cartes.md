## Chercher sans formule {#S1}

:::mission ref=K01 kp=MATH-207.C2:encadrer retour=S2 titre="Un taux à trouver"
Exemple inventé. Un logiciel donne l'écart entre le prix obtenu et le prix voulu, pour le taux que tu choisis.
--- apres ---
Un changement de signe, sans saut, prouve qu'une solution existe. On peut alors la resserrer autant que l'on veut, sans formule.
:::

:::predire ref=K02 kp=MATH-207.C2:maximum titre="Une courbe sans plafond ?"
Essaie de dessiner une telle courbe, d'un seul trait, d'un bord à l'autre.
--- apres ---
Avec un bord exclu, la réponse changerait : $\frac{1}{x}$ s'envole près de 0. Tout tient aux deux bords.
:::

## Coincer une solution {#S2}

:::predire ref=K03 kp=MATH-207.C2:encadrer titre="Traverser zéro"
Trace un chemin du premier point au second, sans lever le crayon.
--- apres ---
C'est le théorème des valeurs intermédiaires. Il dit qu'une solution existe, pas combien il y en a.
:::

:::carte ref=K04/1 kp=MATH-207.C2:encadrer lire=prop-tvi titre="Les valeurs du chemin"
Zéro n'a rien de spécial : chaque valeur entre les deux bords est atteinte.
:::

:::exemple ref=K05/3 kp=MATH-207.C2:encadrer pourquoi_apres=1 titre="Couper en deux, cinq fois"
On garde à chaque fois la moitié où le signe change. Cette méthode s'appelle la dichotomie.
--- etape but="Une coupe" ---
$2 \div 2 = 1$.
--- etape but="Cinq coupes" ---
On divise cinq fois par 2, donc par $2^5 = 32$.
--- etape but="La longueur" ---
$2 \div 32 = 0{,}0625$.
:::

:::estompe ref=K06 kp=MATH-207.C2:encadrer montrer=0 titre="Deux coupes à la main"
**L'idée** : le signe au milieu dit quelle moitié garder.
--- etape but="Le milieu" ---
$3{,}375 + 1{,}5 - 5 = -0{,}125$.
--- etape but="La moitié" ---
Moins en 1,5 et plus en 2 : on garde $[1{,}5 ; 2]$.
--- etape but="La coupe suivante" ---
Plus en 1,75 : on garde $[1{,}5 ; 1{,}75]$.
:::

:::carte ref=K08/1 kp=MATH-207.C2:encadrer titre="Combien de coupes ?"
Avant de lancer un calcul, on peut dire quand il s'arrêtera.
:::

:::carte ref=K07 kp=MATH-207.C2:encadrer titre="La machine à resserrer"
Le programme garde une image négative ou nulle à gauche, et positive à droite.
:::

:::piege ref=K09 kp=MATH-207.C2:encadrer confiance=oui titre="Deux courbes qui se croisent"
Le théorème parle d'une valeur atteinte par **une** fonction.
--- apres ---
Pour une égalité, on met tout du même côté. Puis on cherche un zéro.
:::

:::recap refs=P1,K05/1 kp=MATH-207.C2:encadrer titre="Longueurs après les coupes"
:::

## Pourquoi le zéro existe {#S3}

:::predire ref=K10 kp=MATH-207.C2:preuve titre="Le bord gauche avance"
Regarde seulement le bord gauche, coupe après coupe.
--- apres ---
Croissante et majorée : cette suite converge. Le bord droit, décroissant et minoré, converge aussi.
:::

:::carte ref=K15/1 kp=MATH-207.C2:preuve titre="Ramener à zéro"
Il suffit de démontrer le théorème pour la valeur 0.
:::

:::carte ref=K11 kp=MATH-207.C2:preuve lire=prop-tvi titre="La démonstration entière"
Chaque ligne se sert de celle d'avant.
:::

:::carte ref=K12 kp=MATH-207.C2:preuve titre="Le passage aux images"
Une seule ligne de la preuve utilise cette hypothèse.
:::

:::piege ref=K13 kp=MATH-207.C2:preuve confiance=oui titre="Une fonction qui saute"
Déroule la dichotomie sur cette fonction, ligne après ligne.
--- apres ---
Un contre-exemple sert à cela : il montre la ligne exacte où l'hypothèse travaille.
:::

:::classer ref=K14 kp=MATH-207.C2:preuve titre="L'hypothèse qui manque"
Vérifie les trois conditions, une par une.
:::

:::recap refs=P2,K15/2 kp=MATH-207.C2:preuve titre="Zéro et signes"
:::

## Le point le plus haut {#S4}

:::predire ref=K16 kp=MATH-207.C2:maximum titre="Un bord retiré"
Un maximum est une valeur **atteinte**, plus grande que toutes les autres ou égale.
--- apres ---
Le nombre 1 est la borne supérieure : le plus petit des plafonds. Ici, il n'est pas atteint.
:::

:::carte ref=K19/1 kp=MATH-207.C2:maximum lire=prop-bornes titre="Regarder les bords"
Le théorème dit que le maximum existe. Il reste à le trouver.
:::

:::estompe ref=K17 kp=MATH-207.C2:maximum montrer=0 titre="Prouver un maximum"
**L'idée** : on calcule une valeur, puis on montre que rien ne la dépasse.
--- etape but="La valeur" ---
$3 \times 3 = 9$.
--- etape but="Le plafond" ---
Un carré est positif ou nul, donc $f(x) \leq f(3)$.
--- etape but="Le minimum" ---
$f(1) = 5$ et $f(4) = 8$ : le plus petit est 5.
:::

:::carte ref=K18 kp=MATH-207.C2:maximum titre="La limite est dans le segment"
Bolzano : d'une suite bornée, on extrait une suite qui converge.
:::

:::classer ref=K20 kp=MATH-207.C2:maximum titre="Par où s'échappe le maximum ?"
Regarde l'ensemble d'abord, la fonction ensuite.
:::

:::recap refs=P3,K19/2 kp=MATH-207.C2:maximum titre="Des carrés sur un segment"
:::

## Un seul delta pour tous {#S5}

:::predire ref=K21 kp=MATH-207.C2:uniforme titre="Le même pas, ailleurs"
Pense à la courbe du carré, de plus en plus raide.
--- apres ---
Sur tous les réels, aucun $\delta$ ne sert partout : assez loin, le même pas fait trop bouger l'image.
:::

:::carte ref=K22/1 kp=MATH-207.C2:uniforme titre="Mesurer l'écart"
Calcule l'écart entre les deux images.
:::

:::carte ref=K24 kp=MATH-207.C2:uniforme lire=def-uniforme titre="Un mot de plus"
Au chapitre 1, on fixait un point, puis on cherchait $\delta$.
:::

:::manipuler ref=K23 kp=MATH-207.C2:uniforme modele=fonction famille=affine m=10 p=0 x=0 x_min=0 x_max=1 x_pas=0.1 y_min=0 y_max=10 niveau=4 nom_x="delta" nom_y="majorant de l'écart" sans=formule masquer=antecedent titre="Régler delta"
Fais avancer delta, et regarde le majorant monter.
--- apres ---
Le segment donne le nombre 10. Sans bord droit, $x + y$ n'aurait aucun plafond.
:::

:::carte ref=K25 kp=MATH-207.C2:uniforme lire=prop-heine titre="Le théorème de Heine"
Sur un segment, la continuité suffit pour avoir un delta commun.
:::

:::recap refs=P4,K22/2 kp=MATH-207.C2:uniforme titre="Écarts et delta"
:::

## Comme en entretien {#S6}

:::carte ref=K26 kp=MATH-207.C2:maximum titre="La ligne qui casse"
« Pourquoi faut-il un segment ? » Réponds avec un exemple, puis avec la preuve.
:::

:::piege ref=K27 kp=MATH-207.C2:maximum confiance=oui titre="Corriger une preuve"
Lis chaque « donc », et demande quel théorème il utilise.
--- apres ---
Deux mots suffisent à réparer la preuve : « suite extraite ».
:::

:::estompe ref=K28 kp=MATH-207.C2:encadrer montrer=0 titre="Un point qui ne bouge pas"
**L'idée** : transformer une égalité en zéro.
--- etape but="Le bord gauche" ---
$g(0) = f(0) \geq 0$.
--- etape but="Le bord droit" ---
$g(1) = f(1) - 1 \leq 0$.
--- etape but="La conclusion" ---
$g(c) = 0$ pour au moins un $c$, donc $f(c) = c$.
:::

:::carte ref=K29 kp=MATH-207.C2:uniforme titre="Un « donc » à vérifier"
Avant d'utiliser un théorème, relis ses hypothèses.
:::

:::carte ref=K30 kp=MATH-207.C2:encadrer titre="Retour au taux"
Tu dois dire combien de temps durera la recherche, avant de la lancer.
:::

:::recap refs=K05/2,K08/2 kp=MATH-207.C2:encadrer titre="Coupes et précision"
:::
