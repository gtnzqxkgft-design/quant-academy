## Quatorze pour cent {#S1}

:::mission ref=K01 kp=HF-301.C7:alpha retour=S7 titre="Le gérant veut sa prime"
Il pose son rapport sur ton bureau. Un seul chiffre est en gras.
--- apres ---
Un résultat se découpe : la part du marché, la part du gérant, et la part de la chance.
:::

:::predire ref=K02 kp=HF-301.C7:alpha titre="Moins que le marché, et pourtant"
Compare avec ce que tu aurais obtenu sans lui.
--- apres ---
On compare toujours à un mélange aussi risqué : de l'indice, et du placement sans risque.
:::

## Le marché et le gérant {#S2}

:::manipuler modele=fonction famille=affine m=0.6 p=0.4 x=4 x_min=-5 x_max=5 x_pas=1 y_min=-3 y_max=4 sans=formule,racines ref=K04 kp=HF-301.C7:alpha nom_x="marché" nom_y="fonds" unite_x="%" unite_y="%" titre="Quand le marché dort"
Chaque point de la droite relie un mois du marché à un mois du fonds.
--- apres ---
Une droite, deux nombres : la hauteur en zéro est l'alpha, la pente est le bêta.
:::

:::carte ref=K05 kp=HF-301.C7:alpha figure=nuage lire=def-alpha-beta titre="La pente du nuage"
Soixante mois, un nuage, une droite.
:::

:::exemple ref=K03/1 kp=HF-301.C7:alpha pourquoi_apres=1 titre="Un alpha, à la main"
Fonds : 12 %. Sans risque : 2 %. Marché : 10 %. Bêta : 0,5.
--- etape but="La part du marché" ---
$2 + 0{,}5 \times (10 - 2) = 6$ %.
--- etape but="Le reste" ---
$12 - 6 = 6$ %. C'est l'alpha.
:::

:::estompe ref=K06 kp=HF-301.C7:alpha montrer=0 titre="Trois mois, une droite"
**L'idée** : des écarts à la moyenne, multipliés deux à deux.
--- etape but="La moyenne du fonds" ---
$(0 + 1 + 2) \div 3 = 1$ %.
--- etape but="La pente" ---
$(2 + 0 + 2) \div (4 + 0 + 4) = 0{,}5$.
--- etape but="L'alpha" ---
$1 - 0{,}5 \times 1 = 0{,}5$ %.
:::

:::piege ref=K07 kp=HF-301.C7:alpha confiance=oui titre="Bêta nul"
La phrase figure en première page de la brochure.
--- apres ---
Bêta nul veut dire « sans lien avec le marché ». Rien de plus.
:::

:::recap refs=P1,K03/2 kp=HF-301.C7:alpha titre="Retirer le marché"
:::

## Le prix du risque {#S3}

:::carte ref=K09/1 kp=HF-301.C7:ratios lire=def-mesures titre="Gagner plus, ou gagner mieux"
Un gain, rapporté au risque pris.
:::

:::carte ref=K10 kp=HF-301.C7:ratios titre="Douze contre huit"
Quel fonds préfères-tu ? Calcule avant de répondre.
:::

:::carte ref=K11/1 kp=HF-301.C7:ratios titre="Du sommet au creux"
Ce que vit un client entré au pire moment.
:::

:::predire ref=K12/1 kp=HF-301.C7:ratios titre="Remonter la pente"
Le fonds a perdu la moitié de sa valeur.
--- apres ---
Plus la chute est profonde, plus la remontée devient longue.
:::

:::classer ref=K13 kp=HF-301.C7:ratios titre="Trois questions de client"
Choisis la mesure qui répond.
:::

:::recap refs=P2,K12/2 kp=HF-301.C7:ratios titre="Risque et chute"
:::

## Trop lisse {#S4}

:::predire ref=K14 kp=HF-301.C7:lissage figure=lissage titre="Des immeubles bien calmes"
Deux courbes, un seul fonds.
--- apres ---
Un placement évalué rarement paraît calme. Il ne l'est pas.
:::

:::estompe ref=K15 kp=HF-301.C7:lissage montrer=0 titre="Quatre mois publiés"
**L'idée** : chaque mois publié contient la moitié du mois d'avant.
--- etape but="Deuxième mois" ---
$(4 - 8) \div 2 = -2$ %.
--- etape but="Troisième mois" ---
$(-8 + 10) \div 2 = 1$ %.
--- etape but="Quatrième mois" ---
$(10 + 2) \div 2 = 6$ %.
:::

:::carte ref=K16/1 kp=HF-301.C7:lissage lire=prop-lissage titre="Retrouver le vrai risque"
Le rapport annonce 10 % de volatilité.
:::

:::carte ref=K17/1 kp=HF-301.C7:lissage titre="Un ratio trop beau"
Même fonds, même gain, vrai risque.
:::

:::carte ref=K18 kp=HF-301.C7:lissage titre="L'indice qui trahit"
Tu n'as que les résultats publiés, mois après mois.
:::

:::recap refs=P3,K16/2 kp=HF-301.C7:lissage titre="Défaire la moyenne"
:::

## Les disparus {#S5}

:::predire ref=K19 kp=HF-301.C7:survivants titre="Quarante sur cent"
Le tableau est complet, dit la légende : tous les fonds ouverts y sont.
--- apres ---
On ne demande pas seulement « combien ont gagné ? », mais « combien étaient-ils au départ ? ».
:::

:::carte ref=K20/1 kp=HF-301.C7:survivants lire=def-survivants titre="Remettre les absents"
Deux groupes, deux poids.
:::

:::carte ref=K21 kp=HF-301.C7:survivants titre="Trois fonds en secret"
Une vieille recette, faite de chiffres tous vrais.
:::

:::classer ref=K22 kp=HF-301.C7:survivants titre="Quel biais ?"
Trouve ce qui embellit chaque rapport.
:::

:::recap refs=P4,K23/1 kp=HF-301.C7:survivants titre="Compter les absents"
:::

## La part de chance {#S6}

:::predire ref=K28/1 kp=HF-301.C7:hasard titre="Mille gérants, une pièce"
Aucun n'a de talent. Chacun lance sa pièce, une fois par an.
--- apres ---
Un beau passé ne suffit donc pas. Il faut savoir combien de concurrents il y avait au départ.
:::

:::carte ref=K24/1 kp=HF-301.C7:hasard lire=prop-preuve titre="Le flou autour d'une moyenne"
Quatre années seulement.
:::

:::carte ref=K25/1 kp=HF-301.C7:hasard titre="Loin de zéro ?"
On compare l'alpha au flou qui l'entoure.
:::

:::piege ref=K26 kp=HF-301.C7:hasard confiance=oui titre="Neuf ans de réussite"
Le gérant te montre une courbe qui monte presque chaque année.
--- apres ---
On retient souvent 2 erreurs types comme premier seuil, et davantage quand on a trié beaucoup de fonds.
:::

:::carte ref=K27/1 kp=HF-301.C7:hasard titre="Combien d'années de preuve ?"
Un bon gérant, un petit alpha, beaucoup de bruit.
:::

:::recap refs=P5,K28/2 kp=HF-301.C7:hasard titre="Chance ou talent"
:::

## Comme un quant {#S7}

:::carte ref=K29 kp=HF-301.C7:lissage titre="Le fonds de prêts"
Onze pour cent, presque sans secousse.
:::

:::carte ref=K32 kp=HF-301.C7:alpha titre="Et sans gérant ?"
Un mélange simple peut-il faire mieux ?
:::

:::piege ref=K08 kp=HF-301.C7:alpha confiance=oui titre="L'alpha qui s'évapore"
Un analyste ajoute une colonne à sa régression.
--- apres ---
L'alpha dépend toujours de ce à quoi on compare le fonds.
:::

:::carte ref=K30 kp=HF-301.C7:lissage titre="Une question qui dérange"
Tu as droit à une seule question au gérant.
:::

:::carte ref=K31 kp=HF-301.C7:hasard titre="La question de l'entretien"
On te demande un oui ou un non.
:::

:::recap refs=K25/2,K24/2 kp=HF-301.C7:hasard titre="Mesurer le doute"
:::
