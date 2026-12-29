## « Prouve-le-moi » {#S1}

:::mission ref=K01 kp=MATH-301.C3:borne retour=S6 titre="« Prouve-le-moi »"
Ton plan est bon. Mais est-ce le meilleur ?
--- apres ---
En face de chaque problème d'optimisation, il en existe un second. Sa réponse prouve, en une ligne, que personne ne fera mieux.
:::

:::predire ref=K02 kp=MATH-301.C3:borne titre="Une phrase certaine"
Dix objets, deux prix, aucun calcul long.
--- apres ---
Une borne n'est pas une réponse. C'est un plancher, valable pour tout le monde.
:::

## Des murs et un rail {#S2}

:::estompe ref=K03 kp=MATH-301.C3:conditions figure=point-et-mur montrer=0 titre="Jusqu'au mur"
**L'idée** : le mur repousse le point, avec une force à trouver.
--- etape but="Sans la limite" ---
$3 + 2 = 5$, plus que 3.
--- etape but="La force du mur" ---
$x = 3 - \frac{\lambda}{2}$ et $y = 2 - \frac{\lambda}{2}$, donc $5 - \lambda = 3$ et $\lambda = 2$.
--- etape but="Le point" ---
$(2 \,; 1)$.
:::

:::classer ref=K04 kp=MATH-301.C3:conditions titre="Quel signe ?"
Un rail, un mur touché, un mur lointain.
:::

:::carte ref=K06 kp=MATH-301.C3:conditions lire=prop-kkt-mixte titre="Le rail et le mur ensemble"
Trois variables, une égalité, une limite.
:::

:::carte ref=K07 kp=MATH-301.C3:conditions titre="La méthode, dans l'ordre"
Cinq gestes, et souvent un seul passage.
:::

:::carte ref=K28 kp=MATH-301.C3:conditions titre="Un signe qui parle"
Ton calcul est juste. Et pourtant.
:::

:::recap refs=P1,K05/1,K29/1 kp=MATH-301.C3:conditions titre="La force du mur"
:::

## Quand peut-on faire confiance ? {#S3}

:::piege ref=K08 kp=MATH-301.C3:convexe confiance=oui titre="Un seul point permis"
Le minimum est évident. Que dit la méthode ?
--- apres ---
La méthode a besoin d'un peu de place pour travailler. Sans marge, elle peut rater la bonne réponse.
:::

:::classer ref=K09 kp=MATH-301.C3:convexe titre="Un peu de place ?"
Cherche un point qui ne touche aucun mur.
:::

:::carte ref=K10 kp=MATH-301.C3:convexe lire=prop-suffisant titre="Une cuvette"
Le mot « convexe » change tout.
:::

:::piege ref=K11 kp=MATH-301.C3:convexe confiance=oui titre="Conditions vraies, réponse fausse ?"
Cette fois, la fonction est une colline.
--- apres ---
Les conditions trouvent des candidats. Seule la convexité garantit que le candidat a gagné.
:::

:::recap refs=P2,K31/1 kp=MATH-301.C3:convexe titre="Regarder partout"
:::

## Une amende à la place du mur {#S4}

:::predire ref=K12 kp=MATH-301.C3:borne titre="Tout est permis, mais tout se paie"
On retire le mur. On met un péage.
--- apres ---
Le nouveau problème est plus facile, car il n'a plus de limite. Et son résultat est un plancher pour l'ancien.
:::

:::manipuler modele=fonction famille=trinome a=-0.25 b=3 c=0 x=1 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=11 nom_x="amende" nom_y="borne" sans=formule,racines,delta,sommet ref=K13 kp=MATH-301.C3:borne titre="Régler l'amende"
On minimise $x^2$ avec $x \geq 3$. Change l'amende, et regarde la borne.
--- apres ---
Trop faible, l'amende ne décourage personne. Trop forte, elle récompense ceux qui en font trop.
:::

:::exemple ref=K26/1 kp=MATH-301.C3:borne pourquoi_apres=1 titre="D'où sort cette borne ?"
On minimise $x^2 + \lambda(3 - x)$, avec $\lambda = 4$.
--- etape but="Le meilleur x" ---
$2x - 4 = 0$, donc $x = 2$.
--- etape but="Le coût" ---
$2^2 + 4 \times (3 - 2) = 8$.
--- etape but="Avec la formule" ---
$3\lambda - \frac{\lambda^2}{4} = 12 - 4 = 8$.
:::

:::estompe ref=K14 kp=MATH-301.C3:borne montrer=0 titre="Une borne, puis la réponse"
**L'idée** : fixer l'amende, minimiser, et comparer au vrai minimum.
--- etape but="Le meilleur x" ---
$2x = 4$, donc $x = 2$, et $y = 2$.
--- etape but="La borne" ---
$4 + 4 + 4 \times 4 = 24$.
--- etape but="Le vrai minimum" ---
$4^2 + 4^2 = 32$.
:::

:::carte ref=K15 kp=MATH-301.C3:borne figure=plan-et-borne lire=prop-dualite titre="Le logiciel s'arrête avant la fin"
Deux nombres à l'écran. Que valent-ils ensemble ?
:::

:::recap refs=P3,K16/1 kp=MATH-301.C3:borne titre="À combien du meilleur ?"
:::

## Le problème d'en face {#S5}

:::estompe ref=K17 kp=MATH-301.C3:dual montrer=0 titre="L'éleveur et le vendeur de poudres"
**L'idée** : deux personnes, deux problèmes, le même tableau de nombres.
--- etape but="Le mélange exact" ---
3 fois A et 4 fois B.
--- etape but="Son prix" ---
$3 \times 4 + 4 \times 3 = 24$ €.
--- etape but="Les poudres" ---
$10 \times 1{,}80 + 15 \times 0{,}40 = 24$ €.
:::

:::predire ref=K19 kp=MATH-301.C3:dual titre="24 € des deux côtés"
L'un descend, l'autre monte.
--- apres ---
Deux adversaires qui ne se parlent pas arrivent au même nombre. C'est l'un des plus beaux résultats de l'optimisation.
:::

:::carte ref=K18/1 kp=MATH-301.C3:dual titre="Le prix à ne pas dépasser"
Le vendeur doit rester moins cher que l'aliment.
:::

:::carte ref=K20 kp=MATH-301.C3:dual titre="Le même tableau, tourné"
Des lignes deviennent des colonnes.
:::

:::piege ref=K21 kp=MATH-301.C3:dual confiance=oui titre="Trop d'énergie"
Le mélange en contient plus qu'il n'en faut.
--- apres ---
Un prix nul dans le dual signale une contrainte qui ne gêne personne.
:::

:::recap refs=P4,K18/2 kp=MATH-301.C3:dual titre="Des prix pour des besoins"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=MATH-301.C3:borne titre="La preuve pour le chef"
Trois lignes, et la discussion est close.
:::

:::carte ref=K22 kp=MATH-301.C3:conditions titre="Trois variables, deux limites"
Un problème complet d'examen.
:::

:::carte ref=K24 kp=MATH-301.C3:dual titre="« Impossible »"
Le logiciel refuse. Explique pourquoi.
:::

:::carte ref=K23 kp=MATH-301.C3:dual titre="2 000 actions, 3 contraintes"
Une question d'entretien.
:::

:::recap refs=K27/1,K30/1 kp=MATH-301.C3:borne titre="Un minimum, un écart"
:::
