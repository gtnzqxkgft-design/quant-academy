## Vendre une option, et dormir {#S1}

:::mission ref=K01 kp=QUANT-302.C2:position retour=S6 titre="Tu vends un call"
La prime est encaissée. Le risque commence.
--- apres ---
Détenir la bonne quantité d'actions, et l'ajuster : c'est la **couverture en delta**.
:::

:::predire ref=K02 kp=QUANT-302.C2:position titre="Une fraction d'action"
Un seul call, un petit mouvement.
--- apres ---
Un call vendu de delta 0,6 se couvre avec 0,6 action. Le delta total devient nul.
:::

## Annuler le delta {#S2}

:::exemple ref=K03/1 kp=QUANT-302.C2:position pourquoi_apres=1 titre="100 calls vendus"
Leur delta vaut 0,35.
--- etape but="Le risque" ---
Si l'action prend 1 €, tu perds $100 \times 0{,}35 = 35$ €.
--- etape but="La couverture" ---
35 actions gagnent 35 € au même moment.
:::

:::carte ref=K04/1 kp=QUANT-302.C2:position lire=prop-position titre="Et avec des puts achetés ?"
Le signe du delta décide du sens.
:::

:::classer ref=K05 kp=QUANT-302.C2:position titre="Acheter ou vendre l'action"
Trois positions, une décision pour chacune.
:::

:::piege ref=K06 kp=QUANT-302.C2:position confiance=oui titre="Le grand plongeon"
Delta nul la veille au soir.
--- apres ---
Un delta nul protège contre un **petit** mouvement. Contre un grand, il reste la courbure : le gamma.
:::

:::recap refs=P1,K07/1 kp=QUANT-302.C2:position titre="Combien d'actions ?"
:::

## Ajuster en chemin {#S3}

:::predire ref=K08 kp=QUANT-302.C2:suivi titre="Le cours a bougé"
Ta couverture d'hier ne suffit plus.
--- apres ---
On compare ce qu'il faut à ce qu'on a, puis on échange l'écart. C'est le **rééquilibrage**.
:::

:::manipuler ref=K10 kp=QUANT-302.C2:suivi modele=fonction famille=affine m=4 p=50 x=0 x_min=-10 x_max=10 x_pas=1 niveau=70 y_min=0 y_max=100 nom_x="variation du cours" nom_y="actions à détenir" unite_x=€ sans=formule,racines masquer=antecedent titre="Plus haut, plus d'actions"
Chaque euro de hausse demande d'autres actions.
:::

:::carte ref=K09/1 kp=QUANT-302.C2:suivi lire=def-reequilibrage titre="Échanger l'écart"
Attention au signe : achat ou vente.
:::

:::piege ref=K11 kp=QUANT-302.C2:suivi confiance=oui titre="Retour à la case départ"
Le cours monte, puis revient.
--- apres ---
Le vendeur d'options achète après la hausse et vend après la baisse. Chaque aller-retour lui coûte.
:::

:::estompe ref=K12 kp=QUANT-302.C2:suivi montrer=0 figure=aller-retour titre="Le prix d'un aller-retour"
**L'idée** : ne compter que les actions échangées.
--- etape but="L'achat" ---
Les actions en plus, au cours du haut.
--- etape but="La revente" ---
Les mêmes, au cours du bas.
--- etape but="L'écart" ---
Ce qui est sorti, moins ce qui est rentré.
:::

:::recap refs=P2,K13/1 kp=QUANT-302.C2:suivi titre="Suivre le delta"
:::

## Le résultat d'un pas {#S4}

:::predire ref=K14 kp=QUANT-302.C2:resultat titre="Bilan de la journée"
Deux positions, deux résultats de sens contraires.
--- apres ---
Une perte de 1 € au lieu de 65 € : la couverture a fait l'essentiel.
:::

:::carte ref=K15/1 kp=QUANT-302.C2:resultat lire=prop-resultat titre="Actions contre calls"
Compte chaque ligne avec son signe.
:::

:::estompe ref=K16 kp=QUANT-302.C2:resultat montrer=0 titre="Sans oublier la banque"
**L'idée** : la couverture se paie à crédit.
--- etape but="L'emprunt" ---
Le prix des actions, moins la prime reçue.
--- etape but="Un jour d'intérêts" ---
Le coût d'une année, divisé par 365.
--- etape but="Le résultat" ---
Actions, calls, intérêts.
:::

:::piege ref=K17 kp=QUANT-302.C2:resultat confiance=oui titre="Une journée sans histoire"
Rien n'a bougé, sauf le calendrier.
--- apres ---
Un jour calme rapporte au vendeur couvert. Un jour agité lui coûte. Le chapitre 3 dit où passe la limite.
:::

:::recap refs=P3,K18/1 kp=QUANT-302.C2:resultat titre="Trois lignes, un résultat"
:::

## Le compte d'argent {#S5}

:::predire ref=K19 kp=QUANT-302.C2:compte titre="Qui paie les actions ?"
1 040 € à trouver ce matin.
--- apres ---
Achats, ventes et intérêts passent par le même compte : la couverture est **autofinancée**.
:::

:::carte ref=K20/1 kp=QUANT-302.C2:compte lire=def-compte titre="La dette du soir"
Deux lignes s'ajoutent à celle du matin.
:::

:::classer ref=K21 kp=QUANT-302.C2:compte titre="Plus de dette, ou moins ?"
Suis l'argent.
:::

:::estompe ref=K22 kp=QUANT-302.C2:compte montrer=0 titre="Le dernier jour"
**L'idée** : solder les actions, puis la dette.
--- etape but="La livraison" ---
Les clients paient le prix d'exercice.
--- etape but="Le solde" ---
Ce qui est reçu, moins la dette.
:::

:::recap refs=P4,K23/1 kp=QUANT-302.C2:compte titre="Solder la couverture"
:::

## Comme en entretien {#S6}

:::carte ref=K24 kp=QUANT-302.C2:position titre="Dix mille puts"
La question qui piège les gens pressés.
:::

:::carte ref=K25 kp=QUANT-302.C2:suivi titre="Tous ensemble"
Une couverture isolée ne se voit pas. Mille couvertures, si.
:::

:::carte ref=K28 kp=QUANT-302.C2:compte titre="Et si le taux monte ?"
Pense à la dette.
:::

:::carte ref=K30/1 kp=QUANT-302.C2:position titre="Un petit livre d'options"
Des calls et des puts, vendus en même temps.
:::

:::recap refs=K29/1,K27 kp=QUANT-302.C2:resultat titre="De quoi vit un vendeur couvert"
:::
