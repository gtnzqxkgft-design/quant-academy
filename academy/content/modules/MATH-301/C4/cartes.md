## Faut-il tout recommencer ? {#S1}

:::mission ref=K01 kp=MATH-301.C4:enveloppe retour=S2 titre="Faut-il tout recommencer ?"
Trois jours de calcul. Puis une donnée change.
--- apres ---
Autour d'un optimum, l'ancienne solution reste presque la meilleure. On connaît donc le nouveau résultat sans refaire le calcul.
:::

:::predire ref=K02 kp=MATH-301.C4:enveloppe titre="Dix centimes de plus"
Tu avais trouvé la meilleure quantité. Le prix bouge.
--- apres ---
Un petit changement de prix agit sur chaque tonne vendue. Le reste est presque invisible.
:::

## Garder le même plan {#S2}

:::estompe ref=K03 kp=MATH-301.C4:enveloppe montrer=0 titre="La vitesse du meilleur gain"
**L'idée** : trouver le meilleur point, puis dériver par rapport à la donnée, et à elle seule.
--- etape but="La meilleure quantité" ---
$10 - 2q = 0$, donc $q = 5$.
--- etape but="Le meilleur gain" ---
$10 \times 5 - 5^2 = 25$.
--- etape but="La dérivée selon p" ---
$q$ reste fixe : la dérivée de $pq - q^2$ est $q$, soit 5.
:::

:::manipuler modele=fonction famille=trinome a=-1 b=12 c=0 x=5 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=42 nom_x="quantité" nom_y="gain, en €" sans=formule,racines,delta,sommet ref=K06 kp=MATH-301.C4:enveloppe titre="Ne rien changer, combien ça coûte ?"
Tu es à 5 tonnes. Cherche le sommet, et compare.
--- apres ---
Près du sommet, la courbe est plate. C'est là toute l'explication du théorème.
:::

:::carte ref=K05 kp=MATH-301.C4:enveloppe lire=prop-enveloppe titre="La réaction que l'on oublie"
Tu t'adaptes, bien sûr. Alors pourquoi ne pas le compter ?
:::

:::carte ref=K07 kp=MATH-301.C4:enveloppe titre="La démonstration, en cinq lignes"
Une règle déjà connue, et un zéro.
:::

:::carte ref=K28 kp=MATH-301.C4:enveloppe titre="Vérifier sur la formule"
Ici, on connaît la meilleure valeur. Dérive-la.
:::

:::recap refs=P1,K04/1 kp=MATH-301.C4:enveloppe titre="Une donnée qui bouge"
:::

## Le prix d'une limite {#S3}

:::predire ref=K08 kp=MATH-301.C4:prix titre="Un pour cent de liberté"
Le logiciel affiche un prix. Lis-le.
--- apres ---
Le multiplicateur du chapitre précédent a un sens très concret : ce que l'on gagne en reculant le mur d'une unité.
:::

:::estompe ref=K09 kp=MATH-301.C4:prix montrer=0 titre="Le prix, puis la réalité"
**L'idée** : comparer ce que le multiplicateur annonce à ce qui arrive vraiment.
--- etape but="Le coût pour c = 6" ---
$3^2 + 3^2 = 18$.
--- etape but="Le prix" ---
$2x = 6$.
--- etape but="Le coût pour c = 7" ---
$3{,}5^2 + 3{,}5^2 = 24{,}5$.
:::

:::classer ref=K10 kp=MATH-301.C4:prix titre="Desserrer, resserrer"
Un mur bouge. Que fait le meilleur coût ?
:::

:::piege ref=K12 kp=MATH-301.C4:prix confiance=oui titre="Mille heures de plus"
Un patron a lu le prix d'une heure.
--- apres ---
Un prix de contrainte est une dérivée. Et une dérivée ne promet rien loin de son point.
:::

:::carte ref=K13/1 kp=MATH-301.C4:prix lire=prop-prix titre="Un prix qui fond"
Chaque heure ajoutée vaut un peu moins que la précédente.
:::

:::recap refs=P2,K11/1 kp=MATH-301.C4:prix titre="Un prix par unité"
:::

## Une limite de portefeuille {#S4}

:::piege ref=K14 kp=MATH-301.C4:portefeuille confiance=oui titre="Ton chef veut 6 %"
Une exigence de plus, un risque à recalculer.
--- apres ---
« Au moins » et « au plus » n'ont pas le même sens. Demande-toi seulement : ai-je plus de choix, ou moins ?
:::

:::exemple ref=K23/1 kp=MATH-301.C4:prix pourquoi_apres=1 titre="Le prix d'un plafond"
On maximise $11x - x^2$, avec $x \leq 4$.
--- etape but="Sans le plafond" ---
$11 - 2x = 0$ donne 5,5 : le plafond est actif.
--- etape but="La pente au bord" ---
$11 - 2 \times 4 = 3$.
--- etape but="La lecture" ---
Un peu de place en plus rapporte 3 par unité.
:::

:::carte ref=K15 kp=MATH-301.C4:portefeuille titre="Trois millions à placer"
Un partage, un prix, une réponse rapide.
:::

:::carte ref=K16 kp=MATH-301.C4:portefeuille titre="Faut-il payer pour plus de place ?"
Une estimation, puis le vrai calcul.
:::

:::recap refs=P3,K27/1 kp=MATH-301.C4:portefeuille titre="Au bord de la limite"
:::

## Quand le plan change {#S5}

:::carte ref=K29 kp=MATH-301.C4:plan figure=deux-plans titre="Toujours la ligne du dessus"
Deux plans, et le droit de changer.
:::

:::piege ref=K19 kp=MATH-301.C4:plan confiance=oui titre="Un grand choc"
Le taux s'envole, et l'entreprise réagit.
--- apres ---
Celui qui peut s'adapter perd moins que prévu, et gagne plus que prévu. Cette souplesse a une valeur : c'est l'idée d'une option.
:::

:::carte ref=K17 kp=MATH-301.C4:plan titre="Le prix d'un kilo dans l'espace"
Une pièce chère, mais légère.
:::

:::recap refs=P4,K18/1 kp=MATH-301.C4:plan titre="Un plan, un taux"
:::

## Comme un quant {#S6}

:::predire ref=K21 kp=MATH-301.C4:portefeuille titre="Le gérant se plaint"
Six limites, une seule bonne question.
--- apres ---
Une plainte générale devient un tableau de six nombres. On peut alors décider.
:::

:::carte ref=K24 kp=MATH-301.C4:portefeuille titre="Laquelle discuter ?"
Trois prix, une priorité.
:::

:::carte ref=K22 kp=MATH-301.C4:portefeuille titre="Un problème d'examen"
Le point, le prix, puis la prévision.
:::

:::carte ref=K20 kp=MATH-301.C4:enveloppe titre="La part de l'adaptation"
Un grand mouvement, découpé en deux.
:::

:::recap refs=K25/1,K30/1,K26 kp=MATH-301.C4:enveloppe titre="Trois réflexes"
:::
