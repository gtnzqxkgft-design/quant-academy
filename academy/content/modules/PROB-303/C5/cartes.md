## Des jours en grappes {#S1}

:::mission ref=K01 kp=PROB-303.C5:grappes retour=S7 figure=grappes titre="Cent dix jours de bourse"
Vers le haut : hausse. Vers le bas : baisse.
--- apres ---
Le sens d'un mouvement ne se prévoit presque pas. Sa taille, si. Ce chapitre la calcule.
:::

:::predire ref=K02 kp=PROB-303.C5:grappes titre="Après la chute"
Pense à la mer, le lendemain d'une tempête.
--- apres ---
Prévoir l'ampleur sans le sens, c'est déjà beaucoup : tout le calcul du risque repose dessus.
:::

## Ce qui a de la mémoire {#S2}

:::exemple ref=K04/1 kp=PROB-303.C5:grappes pourquoi_apres=1 titre="Du jour à l'année"
Variance d'un jour : 0,36. L'année compte 252 jours.
--- etape but="La variance d'un an" ---
$252 \times 0{,}36 = 90{,}72$. Les variances s'additionnent.
--- etape but="La volatilité d'un an" ---
$\sqrt{90{,}72} \approx 9{,}5$ %. On prend la racine à la fin.
:::

:::classer ref=K03 kp=PROB-303.C5:grappes titre="Où est la mémoire ?"
Le sens, l'ampleur, et un dé.
:::

:::piege ref=K29 kp=PROB-303.C5:grappes confiance=oui titre="Calmes et agités"
On mélange, puis on regarde l'ensemble.
--- apres ---
Voilà pourquoi les marchés font plus d'accidents que la loi normale ne l'annonce.
:::

:::recap refs=P1,K04/2 kp=PROB-303.C5:grappes titre="Variance et volatilité"
:::

## La variance de demain {#S3}

:::carte ref=K05/1 kp=PROB-303.C5:garch lire=def-arch titre="Une première idée"
Hier a beaucoup bougé ? Alors aujourd'hui aussi.
:::

:::classer ref=K07 kp=PROB-303.C5:garch titre="Trois termes, trois rôles"
On ajoute un terme, et tout change.
:::

:::estompe ref=K10 kp=PROB-303.C5:garch montrer=0 titre="Le lendemain d'une chute"
**L'idée** : un plancher, une nouvelle, une mémoire.
--- etape but="La nouvelle" ---
$0{,}1 \times (-4)^2 = 1{,}6$.
--- etape but="La mémoire" ---
$0{,}8 \times 1{,}5 = 1{,}2$.
--- etape but="Le total" ---
$0{,}1 + 1{,}6 + 1{,}2 = 2{,}9$.
:::

:::carte ref=K06/1 kp=PROB-303.C5:garch lire=def-garch titre="À toi, en entier"
Le rendement au carré, la variance telle quelle.
:::

:::manipuler modele=fonction famille=trinome a=0.1 b=0 c=0.9 x=0 x_min=-8 x_max=8 x_pas=1 y_min=0 y_max=8 niveau=4.5 masquer=antecedent sans=formule,delta,sommet ref=K13 kp=PROB-303.C5:garch nom_x="rendement (%)" nom_y="variance de demain" titre="La courbe des nouvelles"
Essaie une hausse, puis une baisse.
--- apres ---
La courbe est symétrique : ce modèle ne voit que la taille. Et elle ne touche pas zéro.
:::

:::carte ref=K08 kp=PROB-303.C5:garch titre="Vingt ans en une ligne"
Une seule ligne de calcul, répétée chaque jour.
:::

:::piege ref=K09 kp=PROB-303.C5:garch confiance=oui titre="Hausse ou baisse ?"
Réponds pour ce modèle-là, pas pour le marché.
--- apres ---
Un modèle ne sait que ce que sa formule contient. Ici, le signe a disparu.
:::

:::recap refs=P2,K06/2 kp=PROB-303.C5:garch titre="Variance du lendemain"
:::

## Le niveau normal {#S4}

:::carte ref=K11/1 kp=PROB-303.C5:long lire=prop-long titre="Quand tout se calme"
Cherche la variance qui ne bouge plus.
:::

:::predire ref=K15 kp=PROB-303.C5:long titre="Deux tempéraments"
Même somme, mais pas le même caractère.
--- apres ---
Le coefficient $a$ dit la force du sursaut. La somme $a + b$ dit sa durée.
:::

:::carte ref=K12/1 kp=PROB-303.C5:long titre="La durée d'un choc"
Le même calcul que pour un écart de prix.
:::

:::carte ref=K14 kp=PROB-303.C5:long titre="Le cas limite"
Regarde le bas de la fraction.
:::

:::recap refs=P3,K11/2 kp=PROB-303.C5:long titre="Variance de long terme"
:::

## Plus loin que demain {#S5}

:::predire ref=K17 kp=PROB-303.C5:prevoir titre="Un an après"
Le krach est loin, les journaux parlent d'autre chose.
--- apres ---
La prévision part de l'agitation d'aujourd'hui et rejoint le niveau normal, peu à peu.
:::

:::carte ref=K16/1 kp=PROB-303.C5:prevoir lire=met-prevoir-var titre="Une variance qui redescend"
Travaille sur l'écart au niveau normal.
:::

:::estompe ref=K18 kp=PROB-303.C5:prevoir montrer=0 titre="Trois jours en tout"
**L'idée** : une variance par jour, puis on additionne.
--- etape but="Deuxième jour" ---
L'écart passe de 2 à 1 : $2 + 1 = 3$.
--- etape but="Troisième jour" ---
L'écart passe à 0,5 : $2 + 0{,}5 = 2{,}5$.
--- etape but="Le total" ---
$4 + 3 + 2{,}5 = 9{,}5$.
:::

:::piege ref=K19 kp=PROB-303.C5:prevoir confiance=oui titre="Vingt fois demain"
Une multiplication, et le tour est joué ?
--- apres ---
Après un choc, la règle simple surestime. Pendant un calme, elle sous-estime.
:::

:::carte ref=K20/1 kp=PROB-303.C5:prevoir titre="La version de poche"
Deux poids, qui s'additionnent à 1.
:::

:::recap refs=P4,K16/2 kp=PROB-303.C5:prevoir titre="Prévoir une variance"
:::

## Vérifier, puis utiliser {#S6}

:::carte ref=K21 kp=PROB-303.C5:usage titre="La méthode complète"
On ne modélise que ce qui existe.
:::

:::carte ref=K22/1 kp=PROB-303.C5:usage lire=def-standard titre="Une chute, dans son contexte"
3 % un jour calme, ce n'est pas 3 % un jour de tempête.
:::

:::carte ref=K23 kp=PROB-303.C5:usage titre="Ce qu'il doit rester"
Le même contrôle qu'au chapitre 2, sur les carrés.
:::

:::estompe ref=K24 kp=PROB-303.C5:usage montrer=0 titre="Du modèle aux euros"
**L'idée** : volatilité, pourcentage, montant.
--- etape but="La volatilité" ---
$\sqrt{4} = 2$ %.
--- etape but="Le seuil" ---
$1{,}65 \times 2 = 3{,}3$ %.
--- etape but="Le montant" ---
$10\,000 \times 0{,}033 = 330$ €.
:::

:::recap refs=P5,K22/2 kp=PROB-303.C5:usage titre="Rendement standardisé"
:::

## Comme un quant {#S7}

:::carte ref=K30/1 kp=PROB-303.C5:usage titre="Garder le même risque"
Le capital investi s'adapte à la prévision.
:::

:::piege ref=K25 kp=PROB-303.C5:long confiance=oui titre="Huit mois de calme"
Le tableau de bord est au vert.
--- apres ---
Une volatilité basse décrit le passé récent. Elle ne promet rien.
:::

:::carte ref=K31 kp=PROB-303.C5:garch titre="La peur n'est pas symétrique"
Sur les actions, les données contredisent le modèle simple.
:::

:::carte ref=K28/1 kp=PROB-303.C5:long titre="À l'envers"
Le niveau normal se mesure bien. On s'en sert pour trouver $c$.
:::

:::carte ref=K26 kp=PROB-303.C5:usage titre="Pourquoi pas une droite ?"
Demande-toi ce que l'on observe vraiment.
:::

:::carte ref=K27 kp=PROB-303.C5:usage titre="La question de l'entretien"
Une phrase, sans formule.
:::

:::recap refs=K30/2,K28/2 kp=PROB-303.C5:usage titre="Exposition et plancher"
:::
