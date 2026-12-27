## La commande qui vide la caisse {#S1}

:::mission ref=K01 kp=FIN-104.C4:bfr retour=S5 titre="Rentable, mais incapable de payer"
Réponds avant les calculs. Tu reprendras cette décision à la fin.
--- apres ---
La bonne décision n'est ni accepter ni refuser d'office : elle commence par le besoin de financement.
:::

:::predire ref=K02 kp=FIN-104.C4:bfr confiance=oui titre="Facturé n'est pas encaissé"
Suis seulement le mouvement de banque du jour.
:::

:::carte ref=K03 kp=FIN-104.C4:bfr lire=def-bfr titre="Emplois moins ressources"
Classe chaque poste avant de retenir son signe.
:::

:::exemple ref=K04 kp=FIN-104.C4:bfr pourquoi_apres=2 titre="Du bilan au mouvement de caisse"
Calcule le niveau, puis compare-le à l'ancien.
--- etape but="Additionner les emplois" ---
$350 + 550 = 900$ k€.
--- etape but="Retrancher la ressource" ---
$900 - 300 = 600$ k€.
--- etape but="Changer de signe pour la caisse" ---
$480 - 600 = -120$ k€.
:::

:::estompe ref=K05 kp=FIN-104.C4:bfr montrer=1 parties=b,c titre="Le même raisonnement, presque seul"
La première étape est faite. Termine sans recopier les signes.
--- etape but="Nouveau BFR" ---
$280 + 490 - 260 = 510$ k€.
--- etape but="Hausse du besoin" ---
$510 - 410 = 100$ k€.
--- etape but="Effet sur la banque" ---
$410 - 510 = -100$ k€.
:::

:::carte ref=K06 kp=FIN-104.C4:bfr titre="À toi : le montant immobilisé"
Écris la formule avec les signes avant de calculer.
:::

:::piege ref=K07 kp=FIN-104.C4:bfr confiance=oui titre="Le bénéfice ne paie pas seul les salaires"
Compare les deux mouvements avant de conclure.
:::

:::recap kp=FIN-104.C4:bfr refs=K06 titre="Un autre bilan, sans aide"
:::

## Le temps d'attente des clients {#S2}

:::predire ref=K08 kp=FIN-104.C4:delais confiance=oui titre="Plus tard, combien de plus ?"
Raisonne sur la durée, pas encore sur les euros.
:::

:::carte ref=K09 kp=FIN-104.C4:delais lire=def-delais titre="Comparer ce que le client doit"
Vérifie que les deux montants incluent la même taxe.
:::

:::exemple ref=K10 kp=FIN-104.C4:delais pourquoi_apres=2 titre="Corriger la taxe avant le délai"
Rends les montants comparables, puis divise.
--- etape but="Passer aux ventes TTC" ---
$5\,000 \times 1{,}2 = 6\,000$ k€.
--- etape but="Rapporter la créance aux ventes" ---
$600 / 6\,000 = 0{,}1$ année.
--- etape but="Convertir en jours" ---
$0{,}1 \times 360 = 36$ jours.
:::

:::estompe ref=K11 kp=FIN-104.C4:delais montrer=1 parties=b,c titre="La taxe, avec moins d'aide"
La conversion est montrée. Fais le rapport et la conversion en jours.
--- etape but="Ventes TTC" ---
$4\,000 \times 1{,}2 = 4\,800$ k€.
--- etape but="Fraction d'année" ---
$720 / 4\,800 = 0{,}15$.
--- etape but="Délai" ---
$0{,}15 \times 360 = 54$ jours.
:::

:::carte ref=K12 kp=FIN-104.C4:delais titre="À toi : le délai clients"
Les montants sont déjà cohérents. Fais le calcul complet.
:::

:::piege ref=K13 kp=FIN-104.C4:delais confiance=oui titre="Le délai gonflé par la taxe"
Cherche l'incohérence dans les montants, pas dans la durée.
:::

:::carte ref=K14 kp=FIN-104.C4:delais titre="Même créance, autre activité"
Calcule mentalement les deux fractions d'année.
:::

:::recap kp=FIN-104.C4:delais refs=K12 titre="Un autre délai, sans aide"
:::

## Le cycle complet {#S3}

:::predire ref=K15 kp=FIN-104.C4:cycle confiance=oui titre="Quand le fournisseur attend"
Pars du sens du financement, avant la formule.
:::

:::carte ref=K16 kp=FIN-104.C4:cycle lire=def-cycle titre="Trois délais, un seul cycle"
Donne un sens à chaque signe.
:::

:::exemple ref=K17 kp=FIN-104.C4:cycle pourquoi_apres=2 titre="Un cycle qui se raccourcit"
Calcule le cycle, puis modifie seulement le délai fournisseurs.
--- etape but="Initial" ---
$45 + 60 - 30 = 75$ jours.
--- etape but="Nouveau délai fournisseurs" ---
$30 + 10 = 40$ jours.
--- etape but="Nouveau cycle" ---
$45 + 60 - 40 = 65$ jours.
:::

:::estompe ref=K18 kp=FIN-104.C4:cycle montrer=1 parties=b,c titre="Modifier un seul délai"
Le cycle initial est donné. Actualise le délai clients, puis le cycle.
--- etape but="Cycle initial" ---
$50 + 40 - 45 = 45$ jours.
--- etape but="Nouveau délai clients" ---
$40 + 6 = 46$ jours.
--- etape but="Nouveau cycle" ---
$50 + 46 - 45 = 51$ jours.
:::

:::carte ref=K19 kp=FIN-104.C4:cycle titre="À toi : le cycle"
Utilise les signes, sans chercher un montant en euros.
:::

:::piege ref=K20 kp=FIN-104.C4:cycle confiance=oui titre="Payer plus tôt coûte de l'avance"
Distingue le prix de l'achat et son calendrier.
:::

:::classer ref=K21 kp=FIN-104.C4:cycle titre="Trois changements, trois signes"
Traite chaque changement séparément.
:::

:::recap kp=FIN-104.C4:cycle refs=K19 titre="Un autre cycle, sans aide"
:::

## Accepter sans manquer de trésorerie {#S4}

:::predire ref=K22 kp=FIN-104.C4:croissance confiance=oui titre="Des délais stables, un besoin qui double"
Distingue le ratio en jours et le montant en euros.
:::

:::carte ref=K23 kp=FIN-104.C4:croissance lire=def-croissance titre="Traduire des jours en euros"
Écris d'abord le cycle comme fraction d'année.
:::

:::exemple ref=K24 kp=FIN-104.C4:croissance pourquoi_apres=2 titre="La commande passe-t-elle en caisse ?"
Chiffre le besoin avant de juger la commande.
--- etape but="Cycle en années" ---
$60 / 360 = 1/6$.
--- etape but="BFR supplémentaire" ---
$1\,800 \times 1/6 = 300$ k€.
--- etape but="Marge restante" ---
$350 - 300 = 50$ k€.
:::

:::estompe ref=K25 kp=FIN-104.C4:croissance montrer=1 parties=b,c titre="Le manque apparaît"
La fraction d'année est montrée. Calcule le besoin, puis le manque.
--- etape but="Cycle en années" ---
$45 / 360 = 0{,}125$.
--- etape but="Besoin" ---
$2\,400 \times 0{,}125 = 300$ k€.
--- etape but="Solde" ---
$280 - 300 = -20$ k€.
:::

:::manipuler ref=K26 kp=FIN-104.C4:croissance modele=fonction famille=affine m=20 p=-300 niveau=0 x=30 x_min=0 x_max=45 x_pas=1 nom_x="délai clients" nom_y="besoin externe" unite_x=jours unite_y=k€ sans=racines,formule masquer=antecedent titre="Jusqu'où peut-on laisser payer tard ?"
Fais varier le délai jusqu'à annuler le besoin externe, puis réponds.
--- apres ---
Chaque jour de délai ajoute $20$ k€ de créances. Au-delà du seuil, il faut une autre ressource.
:::

:::carte ref=K27 kp=FIN-104.C4:croissance titre="À toi : financer la hausse"
Calcule le montant, pas seulement le nombre de jours.
:::

:::piege ref=K28 kp=FIN-104.C4:croissance confiance=oui titre="Ni signature aveugle, ni refus automatique"
Traite séparément rentabilité et financement.
:::

:::recap kp=FIN-104.C4:croissance refs=K27 titre="Une autre croissance, sans aide"
:::

## Comme en entretien {#S5}

:::carte ref=K29 kp=FIN-104.C4:croissance titre="La croissance passe-t-elle ?"
Ne prends pas le nouveau BFR pour le besoin supplémentaire.
:::

:::carte ref=K30 kp=FIN-104.C4:delais titre="Corriger le directeur"
Refais le calcul avant de commenter son affirmation.
:::

:::carte ref=K31 kp=FIN-104.C4:cycle titre="Chiffrer une action"
Applique la variation de jours aux ventes annuelles.
:::

:::piege ref=K32 kp=FIN-104.C4:croissance confiance=oui titre="Reprendre la mission"
Compare le besoin après acompte à la trésorerie disponible.
:::
