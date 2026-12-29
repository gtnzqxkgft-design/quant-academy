## Contre qui joue-t-il ? {#S1}

:::mission ref=K01 kp=PORT-503.C2:juste retour=S6 titre="La brochure flatteuse"
Cherche ce que le fonds achète vraiment.
--- apres ---
Un bon résultat n'existe que par comparaison. Changer d'indice suffit pour transformer un retard en avance.
:::

:::predire ref=K02 kp=PORT-503.C2:qualites titre="Un mandat mélangé"
La référence doit ressembler au mandat.
--- apres ---
Un mandat à deux marchés se compare à un mélange, avec les mêmes poids.
:::

## Un adversaire juste {#S2}

:::piege ref=K03 kp=PORT-503.C2:qualites confiance=oui titre="Choisi en décembre"
Combien d'indices peut-il essayer ?
--- apres ---
Un indice sérieux suffit-il ? Non : il doit aussi être choisi **avant** la période.
:::

:::carte ref=K04 kp=PORT-503.C2:qualites lire=def-reference titre="Le meilleur quart"
Imagine que tu veuilles l'acheter ce matin.
:::

:::classer ref=K05 kp=PORT-503.C2:qualites titre="Que manque-t-il ?"
Clair, fixé d'avance, adapté.
:::

:::carte ref=K06 kp=PORT-503.C2:qualites titre="Le mélange, en Python"
Une moyenne avec des poids.
:::

:::recap refs=P1,K07/1 kp=PORT-503.C2:qualites titre="Deux mélanges"
:::

## Comparer ce qui est comparable {#S3}

:::predire ref=K08 kp=PORT-503.C2:juste titre="Les dividendes oubliés"
L'indice de prix ne compte que les cours.
--- apres ---
On compare toujours à un indice **dividendes réinvestis**.
:::

:::estompe ref=K09 kp=PORT-503.C2:juste montrer=0 titre="Des dollars et des euros"
**L'idée** : tout ramener dans la même monnaie.
--- etape but="L'indice, en euros" ---
Multiplie les deux coefficients.
--- etape but="L'écart" ---
Fonds moins référence, tous deux en euros.
:::

:::piege ref=K11 kp=PORT-503.C2:juste confiance=oui titre="Gagnant quand ça monte"
Regarde aussi les mois de baisse.
--- apres ---
Battre son indice suffit-il ? Non, si l'on a pris plus de risque que lui.
:::

:::exemple ref=K29/1 kp=PORT-503.C2:juste pourquoi_apres=1 titre="Ce qui reste au client"
Fonds : 10 % avant frais, 1,8 % de frais. Fonds indiciel : 8 %, avec 0,3 % de frais.
--- etape but="Le fonds, après frais" ---
$10 - 1{,}8 = 8{,}2$ %.
--- etape but="La solution de rechange" ---
$8 - 0{,}3 = 7{,}7$ %.
--- etape but="L'écart" ---
0,5 point, et non 2.
:::

:::recap refs=P2,K10/1 kp=PORT-503.C2:juste titre="Dividendes et monnaie"
:::

## Des moyennes trop belles {#S4}

:::predire ref=K12 kp=PORT-503.C2:biais titre="Qui manque à l'appel ?"
Pense à ceux que l'on ne voit plus.
--- apres ---
Quand les perdants disparaissent, la moyenne monte sans que personne ait mieux travaillé.
:::

:::estompe ref=K13 kp=PORT-503.C2:biais montrer=0 figure=survivants titre="Dix fonds au départ"
**L'idée** : remettre les absents dans la moyenne.
--- etape but="Ce que montre l'indice" ---
Seulement les ouverts.
--- etape but="Ce qui s'est passé" ---
Les dix.
--- etape but="L'écart" ---
Une soustraction.
:::

:::piege ref=K16 kp=PORT-503.C2:biais confiance=oui titre="Un passé ajouté"
Tous ces rendements sont vrais.
--- apres ---
Des chiffres vrais peuvent-ils tromper ? Oui, si l'on n'a gardé que les beaux.
:::

:::classer ref=K17 kp=PORT-503.C2:biais titre="Trois embellissements"
Un fonds disparaît, un passé apparaît, un prix se lisse.
:::

:::carte ref=K14 kp=PORT-503.C2:biais titre="Le biais, en Python"
Que vaut un fonds fermé dans la somme ?
:::

:::recap refs=P3,K15/1 kp=PORT-503.C2:biais titre="Deux moyennes complètes"
:::

## Et pour un fonds alternatif ? {#S5}

:::predire ref=K19 kp=PORT-503.C2:alternatif titre="5 % quand le marché fait 20 %"
Quel risque de marché a-t-il pris ?
--- apres ---
La référence doit porter le même risque que le fonds, ni plus, ni moins.
:::

:::estompe ref=K20 kp=PORT-503.C2:alternatif montrer=0 titre="Fabriquer sa référence"
**L'idée** : mélanger l'indice et le taux sans risque.
--- etape but="La part d'indice" ---
Le bêta donne le poids.
--- etape but="Le mélange" ---
Ajoute la part sans risque.
--- etape but="Le verdict" ---
Fonds moins référence.
:::

:::manipuler ref=K23 kp=PORT-503.C2:alternatif modele=fonction famille=affine m=8 p=2 x=0 x_min=0 x_max=1 x_pas=0.1 niveau=6 y_min=0 y_max=11 nom_x="bêta" nom_y="référence" unite_y=% sans=formule,racines masquer=antecedent titre="Quel bêta aurait suffi ?"
Augmente le bêta, cran par cran.
:::

:::piege ref=K22 kp=PORT-503.C2:alternatif confiance=oui titre="8 % quoi qu'il arrive"
Cherche où acheter cette référence.
--- apres ---
Un objectif fait-il une référence ? Non : il ne dit rien du risque pris pour l'atteindre.
:::

:::recap refs=P4,K21/1 kp=PORT-503.C2:alternatif titre="Deux références fabriquées"
:::

## Comme en entretien {#S6}

:::classer ref=K26 kp=PORT-503.C2:alternatif titre="Une référence pour chacun"
Commence par le bêta.
:::

:::carte ref=K27 kp=PORT-503.C2:alternatif titre="Il a changé de terrain"
D'où vient son avance ?
:::

:::carte ref=K28 kp=PORT-503.C2:qualites titre="Un titre trop gros"
Le gérant pourrait-il copier l'indice ?
:::

:::carte ref=K30 kp=PORT-503.C2:qualites titre="Deux références, un seul choix"
Et si le résultat avait été inverse ?
:::

:::carte ref=K18 kp=PORT-503.C2:biais titre="Trop beau, trop calme"
Haut ou bas de la fraction ?
:::

:::carte ref=K25 kp=PORT-503.C2:alternatif titre="Avant de signer"
Du mandat à la signature.
:::

:::recap refs=K21/2,K21/3 kp=PORT-503.C2:alternatif titre="Deux fonds prudents"
:::
