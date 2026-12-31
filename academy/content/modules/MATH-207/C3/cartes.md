## Une vitesse que personne n'a mesurée {#S1}

:::mission ref=K01 kp=MATH-207.C3:accroissements retour=S3 titre="Deux caméras, aucun radar"
Tu contrôles une portion d'autoroute. L'exemple est inventé.
--- apres ---
Une moyenne connue oblige la vitesse à prendre cette valeur à un instant au moins. On ne sait pas quand, mais on sait que cet instant existe. C'est le théorème des accroissements finis.
:::

:::predire ref=K02 kp=MATH-207.C3:rolle titre="Partir et revenir"
Dessine l'altitude en fonction du temps.
--- apres ---
Même valeur au départ et à l'arrivée : la dérivée s'annule quelque part entre les deux. C'est le théorème de Rolle.
:::

## Même hauteur aux deux bouts {#S2}

:::carte ref=K03/1 kp=MATH-207.C3:rolle titre="Trouver le point plat"
Commence par un cas où tout se calcule.
:::

:::classer ref=K04 kp=MATH-207.C3:rolle titre="Au sommet, la pente est nulle"
Le quotient a pour limite $f'(c)$. Étudie son signe de chaque côté.
:::

:::carte ref=K05 kp=MATH-207.C3:rolle lire=prop-rolle titre="Démontrer Rolle"
Chaque hypothèse sert à une ligne précise.
:::

:::classer ref=K06 kp=MATH-207.C3:rolle titre="Ce qui casse"
Esquisse chaque courbe avant de répondre.
:::

:::piege ref=K07 kp=MATH-207.C3:rolle confiance=oui titre="Une tangente verticale"
Relis où chaque hypothèse est demandée.
--- apres ---
L'extremum utile est à l'intérieur. Ce qui arrive à la dérivée au bord ne compte pas.
:::

:::piege ref=K08 kp=MATH-207.C3:rolle confiance=oui titre="Dans l'autre sens"
Un extremum intérieur donne une dérivée nulle. Et l'inverse ?
--- apres ---
Une dérivée nulle désigne des candidats. Il faut ensuite vérifier chacun d'eux.
:::

:::carte ref=K09/1 kp=MATH-207.C3:rolle titre="Compter des solutions"
Rolle sert aussi à limiter un nombre de solutions.
:::

:::recap refs=P1,K03/2 kp=MATH-207.C3:rolle titre="Dérivée nulle"
:::

## La pente moyenne est atteinte {#S3}

:::estompe ref=K10 kp=MATH-207.C3:accroissements montrer=0 titre="Où la pente est-elle la bonne ?"
**L'idée** : calculer la pente entre les bornes, puis chercher où la dérivée lui est égale.
--- etape but="La pente" ---
$\frac{3 - 1}{9 - 1} = 0{,}25$.
--- etape but="L'équation" ---
$2\sqrt{c} = 4$, donc $\sqrt{c} = 2$.
--- etape but="Le point" ---
$c = 2^2 = 4$.
:::

:::exemple ref=K11/3 kp=MATH-207.C3:accroissements pourquoi_apres=1 titre="Le cas de l'inverse"
Entre 4 et 9, avec $f(x) = \frac{1}{x}$.
--- etape but="La pente" ---
$\frac{1}{9} - \frac{1}{4} = -\frac{5}{36}$, à diviser par 5 : $-\frac{1}{36}$.
--- etape but="L'équation" ---
$-\frac{1}{c^2} = -\frac{1}{36}$.
--- etape but="Le point" ---
$c$ est entre 4 et 9, donc positif : $c = 6$.
:::

:::manipuler ref=K12 kp=MATH-207.C3:accroissements modele=fonction famille=affine m=2 p=1 x=1 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=24 niveau=11 nom_x="point c" nom_y="dérivée en c" sans=formule masquer=antecedent titre="Chercher la bonne pente"
Déplace le point jusqu'à la hauteur voulue.
--- apres ---
Pour un polynôme de degré 2, la dérivée est affine, et le point est au milieu. Pour les deux fonctions précédentes, il n'y était pas.
:::

:::predire ref=K13 kp=MATH-207.C3:accroissements titre="Se ramener à Rolle"
Les deux bornes n'ont plus la même hauteur. Il faut corriger cela.
--- apres ---
Retirer $px$ remet les deux bornes à la même hauteur. Rolle s'applique alors à la nouvelle fonction.
:::

:::carte ref=K14/1 kp=MATH-207.C3:accroissements titre="Vérifier avec des nombres"
Calcule aussi la valeur à l'autre borne, pour comparer.
:::

:::carte ref=K15 kp=MATH-207.C3:accroissements lire=prop-af titre="La démonstration entière"
Tu as déjà choisi la fonction. Il reste à tout enchaîner.
:::

:::estompe ref=K17 kp=MATH-207.C3:accroissements montrer=0 titre="Un seul angle suffit"
**L'idée** : comparer la pente entre les bornes aux dérivées disponibles.
--- etape but="La pente" ---
$\frac{3 - 1}{4} = 0{,}5$.
--- etape but="La dérivée" ---
Elle vaut $-1$ ou 1 : 0,5 n'est pris nulle part.
--- etape but="L'hypothèse" ---
Il n'y a pas de dérivée en 0.
:::

:::recap refs=P2,K11/1 kp=MATH-207.C3:accroissements titre="Pente et dérivée"
:::

## Borner sans connaître {#S4}

:::predire ref=K18/1 kp=MATH-207.C3:majoration titre="Jusqu'où peut-elle monter ?"
Tu connais un point et une vitesse maximale.
--- apres ---
On ignore où est $c$, mais la borne sur la dérivée est vraie partout, donc en $c$ aussi.
:::

:::carte ref=K19 kp=MATH-207.C3:majoration lire=prop-sens titre="Pourquoi elle monte"
Tu utilises ce résultat depuis le lycée. Voici ce qui le démontre.
:::

:::piege ref=K20 kp=MATH-207.C3:majoration confiance=oui titre="Deux morceaux séparés"
Place un point dans chaque morceau.
--- apres ---
Le théorème relie deux points d'un même **intervalle**. Avec un trou entre eux, il ne dit rien.
:::

:::estompe ref=K21 kp=MATH-207.C3:majoration montrer=0 titre="Une erreur sous contrôle"
**L'idée** : la plus grande dérivée, fois la distance.
--- etape but="La dérivée" ---
$\frac{1}{2 \times 10} = 0{,}05$ au plus.
--- etape but="L'erreur" ---
$0{,}05 \times 2 = 0{,}1$ au plus.
--- etape but="L'encadrement" ---
$10 < \sqrt{102} < 10{,}1$.
:::

:::carte ref=K22/1 kp=MATH-207.C3:majoration lire=prop-ineg titre="Choisir une précision"
On fixe l'erreur d'abord, et l'on cherche la distance.
:::

:::classer ref=K23 kp=MATH-207.C3:majoration titre="Une inégalité pour tout nombre"
Le signe de $x$ change le raisonnement. Traite les deux cas.
:::

:::recap refs=P3,K22/2 kp=MATH-207.C3:majoration titre="Borne et distance"
:::

## Mieux qu'une constante : la tangente {#S5}

:::predire ref=K24 kp=MATH-207.C3:taylor titre="Dix fois plus près"
Calcule les deux erreurs avant de répondre.
--- apres ---
L'erreur d'une tangente suit le **carré** de la distance. Quand on s'approche, elle diminue bien plus vite que la distance.
:::

:::carte ref=K25/1 kp=MATH-207.C3:taylor lire=prop-taylor titre="La borne de l'erreur"
Le reste vaut $\frac{f''(c)}{2}$, multiplié par le carré de la distance.
:::

:::estompe ref=K26 kp=MATH-207.C3:taylor montrer=0 titre="Une racine avec trois décimales"
**L'idée** : la tangente donne la valeur, la dérivée seconde donne l'erreur.
--- etape but="La valeur" ---
$5 + 0{,}1 \times 1 = 5{,}1$.
--- etape but="La dérivée seconde" ---
$\frac{1}{4 \times 25 \times 5} = 0{,}002$ au plus.
--- etape but="L'erreur" ---
$\frac{0{,}002}{2} = 0{,}001$ au plus.
:::

:::carte ref=K27 kp=MATH-207.C3:taylor titre="Rolle, une fois de plus"
La fonction est donnée. Retrouve ce qu'on en fait.
:::

:::recap refs=P4,K25/2 kp=MATH-207.C3:taylor titre="Tangente et reste"
:::

## Comme en entretien {#S6}

:::carte ref=K29 kp=MATH-207.C3:rolle titre="Exactement une"
« Exactement » demande deux démonstrations : au moins une, et au plus une.
:::

:::carte ref=K16 kp=MATH-207.C3:accroissements titre="Trouver la ligne fragile"
La conclusion est vraie pour un certain point. Le raisonnement, lui, a un défaut.
:::

:::carte ref=K28 kp=MATH-207.C3:taylor titre="Au-dessus des tangentes"
Écris la différence entre la courbe et sa tangente.
:::

:::carte ref=K30/1 kp=MATH-207.C3:majoration titre="Répéter une fonction"
Beaucoup de calculs numériques avancent ainsi, par répétition.
:::

:::recap refs=K30/2,K18/2 kp=MATH-207.C3:majoration titre="Bornes et répétitions"
:::
