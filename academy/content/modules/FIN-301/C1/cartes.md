## L'or dans un an {#S1}

:::mission ref=K01 kp=FIN-301.C1:portage retour=S3 titre="Un prix pour l'an prochain"
Personne ne connaît l'avenir. Et pourtant, un prix pour dans un an s'affiche chaque jour, au centime près.
--- apres ---
Un prix à terme n'est pas une prévision. C'est une recette : acheter aujourd'hui, garder, livrer plus tard. On additionne ce que cela coûte, on retire ce que cela rapporte.
:::

:::predire ref=K02 kp=FIN-301.C1:continu titre="Des intérêts à chaque seconde"
La banque te verse les intérêts de plus en plus souvent.
--- apres ---
Voilà le nombre $e \approx 2{,}718$. Les professionnels comptent les intérêts ainsi, car les calculs deviennent beaucoup plus simples.
:::

## L'argent en continu {#S2}

:::carte ref=K03/1 kp=FIN-301.C1:continu lire=def-continu titre="Avancer dans le temps"
On multiplie par $e^{rT}$. Le taux est par an, la durée en années.
:::

:::carte ref=K05/1 kp=FIN-301.C1:continu titre="Reculer dans le temps"
Même calcul, dans l'autre sens.
:::

:::piege ref=K06 kp=FIN-301.C1:continu confiance=oui titre="Six pour cent, six mois"
Deux fois le même chiffre, et deux unités.
--- apres ---
Toujours en années : un mois, c'est $\frac{1}{12}$ ; un trimestre, $0{,}25$.
:::

:::carte ref=K04/1 kp=FIN-301.C1:continu titre="Traduire un taux"
Deux façons de dire la même chose.
:::

:::recap refs=P1,K03/2 kp=FIN-301.C1:continu titre="En avant"
:::

## La recette du vendeur {#S3}

:::estompe ref=K07 kp=FIN-301.C1:portage montrer=0 figure=portage titre="L'achat financé"
**L'idée** : tu promets de livrer dans un an. Tu te couvres dès maintenant.
--- etape but="Acheter à crédit" ---
L'action coûte 50 € : tu les empruntes.
--- etape but="Rembourser" ---
Avec les intérêts : $50 \times e^{0{,}04} \approx 52{,}04$ €.
--- etape but="Encaisser" ---
Le client paie 53 € : il reste 0,96 €.
:::

:::carte ref=K08/1 kp=FIN-301.C1:portage lire=prop-portage titre="Le juste prix à terme"
Celui où le vendeur ne gagne rien, et ne perd rien.
:::

:::piege ref=K09 kp=FIN-301.C1:portage confiance=oui titre="Vent d'optimisme"
Une seule chose a changé : l'humeur.
--- apres ---
Le prix à terme et le prix d'aujourd'hui sont attachés par une corde : le coût de garde. L'un ne bouge pas sans l'autre.
:::

:::manipuler modele=fonction famille=exponentielle u0=100 taux=0.04 x=0 x_min=0 x_max=10 x_pas=1 y_min=90 y_max=150 niveau=120 nom_x="échéance" nom_y="prix à terme" unite_x=ans unite_y=€ sans=formule masquer=antecedent lettre=n ref=K11 kp=FIN-301.C1:portage titre="Plus loin, plus cher"
Recule l'échéance, année par année.
--- apres ---
Cette courbe monte toujours, même pour une action que tout le monde déteste.
:::

:::recap refs=P2,K10/1 kp=FIN-301.C1:portage titre="Dans les deux sens"
:::

## Et si l'action rapporte ? {#S4}

:::predire ref=K12 kp=FIN-301.C1:revenu titre="À qui le dividende ?"
Le contrat est signé. L'action, elle, n'a pas encore changé de mains.
--- apres ---
Garder coûte des intérêts, mais rapporte parfois un **revenu**. Le vendeur le déduit de son prix.
:::

:::exemple ref=K13/1 kp=FIN-301.C1:revenu pourquoi_apres=2 titre="Un dividende en route"
Exemple fictif : action à 200 €, dividende de 5 € dans six mois, taux continu 2 %, échéance un an.
--- etape but="Le coût de garde" ---
$200 \times e^{0{,}02} \approx 204{,}04$ €.
--- etape but="Le dividende, placé six mois" ---
$5 \times e^{0{,}01} \approx 5{,}05$ €.
--- etape but="Le prix à terme" ---
204,04 − 5,05 = 198,99 €.
:::

:::carte ref=K14/1 kp=FIN-301.C1:revenu lire=prop-revenu titre="Des centaines de dividendes"
Dans un indice, il en tombe presque chaque jour. On les compte comme un taux.
:::

:::piege ref=K15 kp=FIN-301.C1:revenu confiance=oui titre="Moins cher à terme"
Un journal en ferait un titre inquiétant.
--- apres ---
Avant d'y voir une prédiction, calcule $r - q$. Le plus souvent, l'écart est déjà expliqué.
:::

:::estompe ref=K16 kp=FIN-301.C1:revenu montrer=0 titre="L'autre chemin"
**L'idée** : retirer d'abord le dividende, puis avancer dans le temps.
--- etape but="Ramener le dividende" ---
$2 \times e^{-0{,}02} \approx 1{,}96$ €.
--- etape but="Le retirer" ---
80 − 1,96 = 78,04 €.
--- etape but="Avancer d'un an" ---
$78{,}04 \times e^{0{,}04} \approx 81{,}22$ €.
:::

:::recap refs=P3,K14/2 kp=FIN-301.C1:revenu titre="Le taux, moins le revenu"
:::

## Deux monnaies {#S5}

:::predire ref=K17 kp=FIN-301.C1:devise titre="Trois pour cent gratuits ?"
Tu l'as peut-être déjà entendu : « Place ton argent là-bas, ça rapporte plus. »
--- apres ---
Une monnaie étrangère est comme une action qui verse un dividende : son propre taux d'intérêt.
:::

:::carte ref=K18/1 kp=FIN-301.C1:devise lire=prop-devise titre="Le cours à terme"
Le taux de la monnaie dans laquelle on **compte**, moins l'autre.
:::

:::carte ref=K19 kp=FIN-301.C1:devise titre="La monnaie qui rapporte"
Ce que le taux donne d'une main…
:::

:::recap refs=P4,K20/1 kp=FIN-301.C1:devise titre="Aller et retour"
:::

## Du cuivre et du blé {#S6}

:::classer ref=K24 kp=FIN-301.C1:matiere figure=courbes titre="Deux mots de métier"
La courbe 1 est en report, la courbe 2 en déport.
:::

:::carte ref=K21/1 kp=FIN-301.C1:matiere lire=prop-matiere titre="L'entrepôt aussi se paie"
Une action tient dans un ordinateur. Pas une tonne de cuivre.
:::

:::piege ref=K22 kp=FIN-301.C1:matiere confiance=oui titre="Demain moins cher qu'aujourd'hui"
Pourtant, stocker coûte de l'argent.
--- apres ---
Un moulin sans blé s'arrête. Il paie pour en avoir **tout de suite** : c'est le rendement d'opportunité, noté $y$.
:::

:::carte ref=K23/1 kp=FIN-301.C1:matiere titre="Mesurer la pénurie"
On ne voit pas $y$. Mais les prix le trahissent.
:::

:::recap refs=P5,K21/2 kp=FIN-301.C1:matiere titre="Garder a un prix"
:::

## Un prix qui se trompe {#S7}

:::carte ref=K25 kp=FIN-301.C1:arbitrage titre="La machine à gagner"
Rien n'est laissé au hasard. L'ordre compte.
:::

:::carte ref=K26/1 kp=FIN-301.C1:arbitrage lire=met-arbitrage titre="Trop cher à terme"
On vend ce qui est cher, on fabrique ce qui ne l'est pas.
:::

:::piege ref=K28 kp=FIN-301.C1:arbitrage confiance=oui titre="Quinze centimes"
Les prix diffèrent, c'est certain.
--- apres ---
Des machines surveillent ces écarts en permanence. S'il en reste un, demande-toi d'abord quel coût tu as oublié.
:::

:::recap refs=P6,K26/2,K27/1 kp=FIN-301.C1:arbitrage titre="Dans les deux sens"
:::

## Six mois plus tard {#S8}

:::predire ref=K30 kp=FIN-301.C1:valeur titre="Le jour de la signature"
Un contrat important, et deux signatures.
--- apres ---
Le lendemain, tout change : les prix bougent, et l'un des deux commence à avoir l'avantage.
:::

:::carte ref=K29/1 kp=FIN-301.C1:valeur lire=prop-valeur titre="Mieux, ou moins bien que le marché ?"
Tu as un prix signé. Le marché en affiche un autre.
:::

:::carte ref=K31/1 kp=FIN-301.C1:valeur titre="Sans le prix à terme"
Une action à recevoir, une somme à payer.
:::

:::recap refs=P7,K29/2 kp=FIN-301.C1:valeur titre="La valeur d'une promesse"
:::

## Comme un quant {#S9}

:::carte ref=K32 kp=FIN-301.C1:matiere titre="Le fonds qui s'use"
Beaucoup d'épargnants découvrent ce problème trop tard.
:::

:::carte ref=K33/1 kp=FIN-301.C1:revenu titre="Faire parler un prix"
Le marché ne publie pas ses attentes de dividendes. Il les laisse dans les prix.
:::

:::carte ref=K13/3 kp=FIN-301.C1:revenu titre="Un dividende plus tard"
Combien de temps reste-t-il à le placer ?
:::

:::carte ref=K20/2 kp=FIN-301.C1:devise titre="Le tour du monde"
Trois étapes, sans rien oublier.
:::

:::recap refs=K33/2,K31/2,K23/2 kp=FIN-301.C1:valeur titre="Trois calculs de salle de marché"
:::
