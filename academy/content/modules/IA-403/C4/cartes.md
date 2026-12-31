## Trente réponses sans raison {#S1}

:::mission ref=K01 kp=IA-403.C4:hasard retour=S2 titre="La trente et unième carte"
Trente cartes à apprendre. Au dos de chacune, + ou −, tiré à pile ou face. Personne n'a prévenu Léa ni Tom.
--- apres ---
**Léa a montré sa souplesse, pas sa compréhension.** Retrouver des étiquettes sans logique se mesure : c'est la complexité de Rademacher. Plus elle est grande, moins un bon score sur des exemples prouve que la règle est comprise.
:::

:::predire ref=K02 kp=IA-403.C4:hasard titre="Cent lancers"
Le modèle est enregistré. La pièce est lancée ensuite.
--- apres ---
**Un modèle fixé d'avance ne bat pas une pièce.** Mais prends mille modèles, et garde le meilleur après le tirage : il fera mieux que 50. Cet avantage vient du choix, pas d'une règle.
:::

## Face à des étiquettes au hasard {#S2}

:::exemple ref=K03/3 kp=IA-403.C4:hasard pourquoi_apres=1 titre="Accords moins désaccords"
40 étiquettes, 36 retrouvées.
--- etape but="Les désaccords" ---
$40 - 36 = 4$.
--- etape but="Le score" ---
$(36 - 4) / 40 = 0{,}8$. Tout retrouver donne 1, en retrouver la moitié donne 0, tout rater donne $-1$. Zéro est donc le niveau du hasard.
:::

:::carte ref=K05 kp=IA-403.C4:hasard titre="Le score, en code"
Deux listes de même longueur, faites de 1 et de -1.
:::

:::manipuler ref=K09 kp=IA-403.C4:hasard modele=fonction famille=affine m=0.025 p=-1 x=20 x_min=0 x_max=80 x_pas=5 y_min=-1 y_max=1 niveau=0.5 nom_x="retrouvées" nom_y="score" sans=formule,racines masquer=antecedent titre="Jusqu'à un score de 0,5"
Ajoute des étiquettes retrouvées. Où le score atteint-il le niveau ?
--- apres ---
**Chaque étiquette corrigée compte double** : un accord de plus, un désaccord de moins.
:::

:::predire ref=K04 kp=IA-403.C4:hasard titre="Un modèle et son contraire"
Quand l'un dit +, l'autre dit −.
--- apres ---
**Deux modèles suffisent déjà à battre la pièce en moyenne.** On choisit après avoir vu le tirage. C'est ce choix que l'on va mesurer.
:::

:::carte ref=K06 kp=IA-403.C4:hasard lire=def-rad titre="Mesurer la souplesse"
Une famille : tous les modèles entre lesquels l'entraînement peut choisir.
:::

:::classer ref=K07 kp=IA-403.C4:hasard titre="Trois familles"
De la plus raide à la plus souple.
:::

:::piege ref=K08 kp=IA-403.C4:hasard confiance=oui titre="« Elle apprendra mieux »"
Le tableau affiche 0,97 face au hasard.
--- apres ---
Une famille souple peut contenir la bonne règle. **Ce qui manque, c'est la preuve.** Avec une famille raide, un bon score surprend. Avec celle-ci, il était attendu.
:::

:::recap refs=P1,K03/1 kp=IA-403.C4:hasard titre="Le score face au hasard"
:::

## Le calcul sur quatre points {#S3}

:::predire ref=K10 kp=IA-403.C4:calcul titre="Le meilleur seuil"
Une droite, quatre points, un curseur à placer.
--- apres ---
**Trois accords, un désaccord : un total de 2, donc un score de 0,5.** Il reste quinze autres tirages. La complexité est la moyenne des seize meilleurs scores.
:::

:::exemple ref=K11/3 kp=IA-403.C4:calcul pourquoi_apres=1 titre="Seize tirages, une moyenne"
Des seuils qui peuvent aussi répondre + à gauche. Huit tirages sont reproduits exactement, huit à une erreur près.
--- etape but="La somme des meilleurs totaux" ---
$8 \times 4 + 8 \times 2 = 48$.
--- etape but="La moyenne sur les tirages" ---
$48 / 16 = 3$.
--- etape but="La part par point" ---
$3 / 4 = 0{,}75$. Cette famille est très souple sur quatre points.
:::

:::estompe ref=K12 kp=IA-403.C4:calcul montrer=0 titre="Deux modèles, à la main"
**L'idée** : compter les tirages par paquets.
--- etape but="Les tirages" ---
Deux choix pour chaque point.
--- etape but="Les tirages sans erreur" ---
Que sait reproduire cette famille ?
--- etape but="À une erreur près" ---
Un signe est seul contre trois.
--- etape but="La moyenne" ---
Une somme, puis deux divisions.
:::

:::carte ref=K13 kp=IA-403.C4:calcul titre="Tous les tirages, en code"
À chaque point, le chemin se sépare en deux.
:::

:::piege ref=K14 kp=IA-403.C4:calcul confiance=oui titre="« Chacun fait zéro »"
Le raisonnement tient en une ligne.
--- apres ---
Vérifie avec « tout + » et « tout − » sur un seul point. Chacun a une moyenne nulle. **Pourtant, le meilleur des deux a raison à chaque fois** : la complexité vaut 1.
:::

:::carte ref=K15 kp=IA-403.C4:calcul titre="De tête"
Pas de calculatrice : un ordre de grandeur suffit.
:::

:::carte ref=K16 kp=IA-403.C4:calcul titre="Une famille plus grande"
Dix modèles de plus dans le catalogue.
:::

:::recap refs=P2,K11/1 kp=IA-403.C4:calcul titre="Le calcul"
:::

## La même famille, d'autres points {#S4}

:::predire ref=K17 kp=IA-403.C4:donnees titre="Quatre points confondus"
Quatre clients ont exactement le même âge.
--- apres ---
**La complexité appartient à la famille et aux points.** Pour les seuils : 0,594 avec quatre points séparés, 0,375 s'ils sont confondus.
:::

:::carte ref=K18 kp=IA-403.C4:donnees titre="Combien de réponses possibles ?"
Un seuil peut se placer n'importe où sur la droite.
:::

:::exemple ref=K19/3 kp=IA-403.C4:donnees pourquoi_apres=1 titre="Quand la réponse est un nombre"
Les points : 3 et 1. Le meilleur $a$ vaut $1$ ou $-1$, selon le signe du total.
--- etape but="Les quatre tirages" ---
En valeur absolue : 4, 2, 2 et 4.
--- etape but="La complexité" ---
La moyenne vaut 3, puis $3 / 2 = 1{,}5$. Avec des réponses de plus de 1, elle peut dépasser 1. L'échelle des données compte.
:::

:::estompe ref=K20 kp=IA-403.C4:donnees montrer=0 titre="Une démonstration, pas à pas"
**L'idée** : le carré se calcule sans lister.
--- etape but="Deux signes indépendants" ---
Quels produits sont possibles ?
--- etape but="La moyenne du carré" ---
Des carrés, et des doubles produits.
--- etape but="Du carré à la valeur absolue" ---
Une variance a un signe.
--- etape but="Le majorant" ---
Reviens à une valeur par point.
:::

:::piege ref=K21 kp=IA-403.C4:donnees confiance=oui titre="« Meilleurs avec les mots »"
Mêmes personnes, mêmes règles du jeu.
--- apres ---
**La même personne, d'autres données, une autre complexité.** Un mot s'accroche à une histoire que l'on invente. Une forme s'y prête sans doute moins : c'est une hypothèse, pas un résultat cité ici.
:::

:::recap refs=P3,K19/1 kp=IA-403.C4:donnees titre="L'effet des données"
:::

## De la souplesse à la garantie {#S5}

:::predire ref=K22 kp=IA-403.C4:borne titre="Zéro faute"
La réunion se termine sur ce chiffre.
--- apres ---
**Un score se lit avec la souplesse de la famille.** La garantie les additionne : erreur mesurée, plus complexité, plus une marge due au tirage des exemples.
:::

:::exemple ref=K23/3 kp=IA-403.C4:borne pourquoi_apres=1 titre="Trois termes"
500 fautes sur 5 000. Complexité 0,07, marge 0,06.
--- etape but="L'erreur mesurée" ---
$500 / 5\,000 = 0{,}1$.
--- etape but="Le plafond" ---
$0{,}1 + 0{,}07 + 0{,}06 = 0{,}23$. Le plafond vaut pour tous les modèles de la famille à la fois. On peut donc choisir le modèle après avoir vu les données.
:::

:::estompe ref=K24 kp=IA-403.C4:borne montrer=0 titre="Quand la règle ne dit plus rien"
**L'idée** : appliquer la règle à une famille qui récite tout.
--- etape but="La complexité" ---
Son meilleur score, à chaque tirage.
--- etape but="Le plafond" ---
Les trois mêmes termes.
--- etape but="La lecture" ---
Entre quelles valeurs une erreur se trouve-t-elle ?
:::

:::piege ref=K25 kp=IA-403.C4:borne confiance=oui titre="« C'est la preuve »"
L'article est célèbre, la phrase aussi.
--- apres ---
**Une garantie muette n'est pas une condamnation.** Elle signale que la souplesse seule n'explique pas la réussite de ces réseaux. Il faut chercher ailleurs.
:::

:::carte ref=K26 kp=IA-403.C4:borne titre="A ou B ?"
Un seul des deux ira en service.
:::

:::recap refs=P4,K23/1 kp=IA-403.C4:borne titre="La garantie"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-403.C4:hasard titre="« En une phrase ? »"
Elle pose son stylo et attend.
--- apres ---
Ajoute à quoi cela sert : **« Si elle est petite, un bon score sur les exemples veut dire quelque chose. »**
:::

:::carte ref=K28 kp=IA-403.C4:calcul titre="« Quatre fois plus d'exemples ? »"
Il propose de payer la collecte.
:::

:::predire ref=K29 kp=IA-403.C4:donnees titre="« Pourquoi pas la dimension ? »"
Elle connaît les deux mesures.
--- apres ---
Donne aussi le prix : **« Il faut avoir les points, et chercher le meilleur modèle à chaque tirage. »** La dimension, elle, se connaît avant les données.
:::

:::carte ref=K30 kp=IA-403.C4:borne titre="« Et en pratique ? »"
Des millions de réglages, aucun calcul exact possible.
:::

:::recap refs=K11/2,K23/2 kp=IA-403.C4:calcul titre="Avant de partir"
:::
