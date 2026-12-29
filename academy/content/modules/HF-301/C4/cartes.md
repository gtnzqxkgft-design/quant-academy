## Parier sur un pays {#S1}

:::mission ref=K01 kp=HF-301.C4:scenario retour=S7 titre="Seul contre tous"
La banque centrale parle dans une heure.
--- apres ---
Un fonds *global macro* transforme un scénario sur l'économie en positions : taux, monnaies, indices.
:::

:::predire ref=K02 kp=HF-301.C4:scenario titre="L'annonce prévue"
Les journaux en parlent depuis un mois.
--- apres ---
Un scénario juste ne suffit pas. Il doit être **différent** de celui que le marché a déjà payé.
:::

## Du scénario à la position {#S2}

:::carte ref=K05 kp=HF-301.C4:scenario lire=def-macro titre="Le point de départ"
Trois fonds, trois façons de commencer la journée.
:::

:::classer ref=K03 kp=HF-301.C4:scenario titre="Un chiffre tombe"
8 h 45, l'institut statistique publie.
:::

:::carte ref=K04 kp=HF-301.C4:scenario titre="La chaîne"
De la caisse du supermarché à la salle de marché.
:::

:::piege ref=K06 kp=HF-301.C4:scenario confiance=oui titre="Juste, et perdant"
Ta prévision était la bonne.
--- apres ---
Écris les deux nombres côte à côte avant chaque annonce : ce que le marché attend, et ce que tu attends.
:::

:::recap refs=P1,K07/1 kp=HF-301.C4:scenario titre="Mesurer la surprise"
:::

## Parier sur les taux {#S3}

:::exemple ref=K08/1 kp=HF-301.C4:taux pourquoi_apres=1 titre="Du taux au prix"
Une obligation de sensibilité 5. Le taux monte de 0,2 point.
--- etape but="Le sens" ---
Le taux monte, donc le prix baisse.
--- etape but="La taille" ---
$-5 \times 0{,}2 = -1$ %.
:::

:::carte ref=K09/1 kp=HF-301.C4:taux lire=prop-taux titre="Un point de base, combien d'euros ?"
Un point de base, c'est 0,01 point.
:::

:::manipuler modele=fonction famille=affine m=800 p=0 x=0 x_min=-1 x_max=1 x_pas=0.1 y_min=-900 y_max=900 niveau=400 sans=formule,racines masquer=antecedent ref=K10 kp=HF-301.C4:taux nom_x="hausse du taux" nom_y="gain du vendeur" unite_x=% unite_y=k€ titre="Combien de hausse ?"
Fais monter le taux, dixième par dixième.
--- apres ---
Et si le taux baisse, la droite descend du même pas : le vendeur perd autant.
:::

:::carte ref=K12 kp=HF-301.C4:taux titre="Pourquoi si gros ?"
Des positions énormes, sur des prix presque immobiles.
:::

:::estompe ref=K11 kp=HF-301.C4:taux montrer=0 titre="Parier sur une pente"
**L'idée** : effacer la hausse générale, garder l'écart.
--- etape but="Le 10 ans" ---
$8 \% \times 10\,000 = 800$ k€ par point.
--- etape but="Le 2 ans" ---
$800 \div 2 \% = 40\,000$ k€, soit 40 M€.
--- etape but="L'écart grandit" ---
$0{,}2 \times 800 = 160$ k€.
:::

:::recap refs=P2,K08/2 kp=HF-301.C4:taux titre="Le prix, à l'envers"
:::

## Emprunter ici, placer là-bas {#S4}

:::exemple ref=K13/1 kp=HF-301.C4:portage pourquoi_apres=1 titre="Gagner sans que rien ne bouge"
Une monnaie s'emprunte à 1,5 %. Une autre se place à 6 %.
--- etape but="Recevoir" ---
6 % sur le placement.
--- etape but="Payer" ---
1,5 % sur l'emprunt : il reste 4,5 %.
:::

:::carte ref=K14/1 kp=HF-301.C4:portage lire=prop-portage titre="Et si le change bouge ?"
Tu devras revenir dans la première monnaie.
:::

:::manipuler modele=fonction famille=affine m=1 p=6 x=0 x_min=-20 x_max=10 x_pas=1 y_min=-15 y_max=18 sans=formule masquer=racines ref=K15 kp=HF-301.C4:portage nom_x="monnaie" nom_y="résultat" unite_x=% unite_y=% titre="Jusqu'où peut-elle baisser ?"
Fais baisser la monnaie du placement.
--- apres ---
Le portage est un coussin. Il amortit une petite baisse, pas une chute.
:::

:::estompe ref=K16 kp=HF-301.C4:portage montrer=0 titre="Suivre l'argent"
**L'idée** : aller, attendre un an, revenir, rembourser.
--- etape but="Un an de placement" ---
$10\,000 \times 1{,}07 = 10\,700$ couronnes.
--- etape but="Le retour" ---
$10\,700 \div 10{,}5 \approx 1\,019{,}05$ €.
--- etape but="Rembourser" ---
$1\,019{,}05 - 1\,020 = -0{,}95$ €.
:::

:::carte ref=K17/1 kp=HF-301.C4:portage titre="Avec du levier"
Le coussin est mince, le levier l'aplatit.
:::

:::recap refs=P3,K14/2 kp=HF-301.C4:portage titre="Le résultat d'un an"
:::

## L'escalier et la fenêtre {#S5}

:::predire ref=K18 kp=HF-301.C4:chute figure=escalier titre="Trois ans sans une ride"
La valeur d'un fonds, mois après mois.
--- apres ---
Beaucoup de stratégies ont cette forme. On les reconnaît à une question : qui me paie, et pour quel risque ?
:::

:::carte ref=K19/1 kp=HF-301.C4:chute titre="Combien d'années perdues ?"
Un seul mauvais jour, plusieurs bonnes années.
:::

:::carte ref=K21 kp=HF-301.C4:chute lire=def-chute titre="La même porte de sortie"
Des pays éloignés, une chute commune.
:::

:::classer ref=K22 kp=HF-301.C4:chute titre="Deux formes de résultat"
Qui paie une prime, qui la reçoit ?
:::

:::piege ref=K23 kp=HF-301.C4:chute confiance=oui titre="Un ratio superbe"
Le document commercial est très bien imprimé.
--- apres ---
Pour ce genre de fonds, regarde la pire chute possible, pas seulement la volatilité.
:::

:::recap refs=P4,K19/2 kp=HF-301.C4:chute titre="Se refaire"
:::

## Suivre sans comprendre {#S6}

:::predire ref=K24 kp=HF-301.C4:tendance figure=tendance titre="Le cours croise sa moyenne"
Une règle, pas une opinion.
--- apres ---
On appelle ces fonds des **CTA**. Leur règle tient en une ligne, et une machine l'applique.
:::

:::carte ref=K25/1 kp=HF-301.C4:tendance lire=def-tendance titre="La moyenne qui avance"
Quatre jours suffisent pour comprendre.
:::

:::carte ref=K26 kp=HF-301.C4:tendance titre="Sept erreurs sur dix"
Le carnet de paris d'un suiveur.
:::

:::carte ref=K28 kp=HF-301.C4:tendance titre="Le marché qui l'agace"
Toutes les stratégies ont leur ennemi.
:::

:::carte ref=K29 kp=HF-301.C4:tendance titre="Du blé à l'or"
Cinquante marchés, une seule règle.
:::

:::recap refs=P5,K27/1 kp=HF-301.C4:tendance titre="Moyenne et poids"
:::

## Comme un quant {#S7}

:::carte ref=K31 kp=HF-301.C4:taux titre="Une idée, deux positions"
Le chiffre est tombé. Fais le compte.
:::

:::carte ref=K33/1 kp=HF-301.C4:taux titre="Partir de la perte"
La taille se décide avant l'annonce.
:::

:::piege ref=K34 kp=HF-301.C4:chute confiance=oui titre="Vraiment diversifié ?"
Deux lignes qui n'ont rien à voir, en apparence.
--- apres ---
On mesure la corrélation pendant les pires mois, à part. C'est la seule qui compte ce jour-là.
:::

:::carte ref=K30 kp=HF-301.C4:tendance titre="Le même lingot"
Deux gérants, un seul achat.
:::

:::carte ref=K32 kp=HF-301.C4:scenario titre="Une idée macro ?"
Trois candidats, un seul rappel.
:::

:::recap refs=K17/2,K14/3 kp=HF-301.C4:portage titre="Portage, encore"
:::
