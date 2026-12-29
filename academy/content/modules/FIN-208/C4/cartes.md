## 729 000 euros, ce soir {#S1}

:::mission ref=K01 kp=FIN-208.C4:cycle retour=S3 titre="729 000 euros, ce soir"
Le blé est là. L'argent, pas encore.
--- apres ---
Un négociant vend du blé, mais il transporte aussi du temps : entre l'argent qui sort et l'argent qui rentre, quelqu'un paie l'attente.
:::

:::predire ref=K02 kp=FIN-208.C4:cout titre="Le prix de l'attente"
Un gros montant, une durée courte.
--- apres ---
Un taux est donné pour une **année**. Une cargaison ne dure que quelques semaines.
:::

## Le coût de l'argent {#S2}

:::estompe ref=K03 kp=FIN-208.C4:cout montrer=0 titre="Une cargaison, 45 jours"
**L'idée** : calculer une année entière, puis n'en garder que quelques jours.
--- etape but="Le montant" ---
$3\,000 \times 243 = 729\,000$ €.
--- etape but="Quarante-cinq jours" ---
$729\,000 \times 0{,}05 \times 45 \div 360 \approx 4\,556$ €.
--- etape but="Par tonne" ---
$4\,556 \div 3\,000 \approx 1{,}52$ €.
:::

:::carte ref=K04/1 kp=FIN-208.C4:cout lire=prop-cout titre="Montant, taux, durée"
Trois nombres suffisent.
:::

:::carte ref=K05/1 kp=FIN-208.C4:cout titre="Ramener à la tonne"
La marge se compte par tonne. Le coût aussi.
:::

:::manipuler modele=fonction famille=affine m=100 p=0 x=0 x_min=0 x_max=90 x_pas=5 y_min=0 y_max=10500 niveau=6000 nom_x="jours" nom_y="coût, en €" sans=formule,racines masquer=antecedent ref=K06 kp=FIN-208.C4:cout titre="La marge qui fond"
Laisse passer les jours, cinq par cinq.
--- apres ---
Une bonne affaire payée trop tard devient une mauvaise affaire.
:::

:::carte ref=K30 kp=FIN-208.C4:cout titre="Une année de 360 jours"
Une vieille habitude des banques.
:::

:::recap refs=P1,K04/2 kp=FIN-208.C4:cout titre="Le prix du temps"
:::

## Compter les jours {#S3}

:::estompe ref=K07 kp=FIN-208.C4:cycle montrer=0 titre="Du fermier au client"
**L'idée** : oublier le bateau, et suivre l'argent.
--- etape but="Sortie, puis entrée" ---
$50 - 5 = 45$ jours.
--- etape but="Payé à l'arrivée" ---
$26 - 5 = 21$ jours.
--- etape but="Le fermier attend dix jours" ---
$50 - 15 = 35$ jours.
:::

:::exemple ref=K08/1 kp=FIN-208.C4:cycle pourquoi_apres=1 titre="Gagner des jours"
Cargaison de 360 000 €, à 6 % par an. Le client paie 5 jours plus tôt.
--- etape but="Un jour" ---
$360\,000 \times 0{,}06 \div 360 = 60$ €.
--- etape but="Cinq jours" ---
$5 \times 60 = 300$ €.
:::

:::carte ref=K09/1 kp=FIN-208.C4:cycle titre="Demander un acompte"
Une part tout de suite, le reste à la livraison.
:::

:::piege ref=K10 kp=FIN-208.C4:cycle confiance=oui titre="Le bateau en retard"
Le blé est intact, le prix est signé.
--- apres ---
Un retard ne se voit pas sur la facture. Il se voit sur le relevé de la banque.
:::

:::recap refs=P2,K29/1 kp=FIN-208.C4:cycle titre="Quand sort l'argent, quand il rentre"
:::

## Deux inconnus, une banque {#S4}

:::predire ref=K11 kp=FIN-208.C4:credoc titre="Chacun attend l'autre"
Personne n'a tort. Rien n'avance.
--- apres ---
L'idée est ancienne : remplacer la confiance entre deux inconnus par la promesse d'une banque.
:::

:::carte ref=K12 kp=FIN-208.C4:credoc lire=def-credoc titre="Cinq étapes"
Qui bouge en premier ?
:::

:::classer ref=K13 kp=FIN-208.C4:credoc titre="Ce que la banque regarde"
Trois choses que l'acheteur aimerait voir contrôlées.
:::

:::piege ref=K14 kp=FIN-208.C4:credoc confiance=oui titre="Le mauvais nom de port"
Un seul mot de travers.
--- apres ---
La banque ne juge pas l'intention. Elle compare des mots.
:::

:::classer ref=K15 kp=FIN-208.C4:credoc figure=trois-acteurs titre="Qui gagne quoi ?"
Un même papier, trois points de vue.
:::

:::recap refs=P3,K16/1 kp=FIN-208.C4:credoc titre="La promesse et son prix"
:::

## Quel moyen de paiement ? {#S5}

:::predire ref=K17 kp=FIN-208.C4:choisir titre="Le plus sûr"
Du côté du vendeur, seulement.
--- apres ---
Pour l'acheteur, l'ordre est exactement l'inverse : payer d'avance est le plus risqué.
:::

:::classer ref=K18 kp=FIN-208.C4:choisir titre="Trois clients"
Regarde la confiance, puis le montant.
:::

:::carte ref=K19 kp=FIN-208.C4:choisir titre="« Payer à 90 jours, c'est possible ? »"
Une demande banale. Combien coûte-t-elle ?
:::

:::carte ref=K20/1 kp=FIN-208.C4:choisir lire=prop-perte titre="Le client qui ne paie pas"
Un cas rare, et très cher.
:::

:::recap refs=P4,K20/2 kp=FIN-208.C4:choisir titre="Chiffrer un risque"
:::

## Ce que regarde la banque {#S6}

:::predire ref=K21 kp=FIN-208.C4:banque titre="Quatorze fois sa fortune"
Pourquoi prêter autant à quelqu'un qui a si peu ?
--- apres ---
Le blé en silo répond du prêt. D'où une question de tous les jours : combien vaut-il, ce matin ?
:::

:::carte ref=K22/1 kp=FIN-208.C4:banque lire=def-gage titre="Prêter sur un stock"
Moins que sa valeur, par prudence.
:::

:::piege ref=K25 kp=FIN-208.C4:banque confiance=oui titre="Un tas de blé, deux prêts"
Deux banques, le même reçu.
--- apres ---
Ce genre de fraude a déjà coûté très cher à des banques. Un papier original vaut le blé qu'il représente.
:::

:::recap refs=P5,K22/2 kp=FIN-208.C4:banque titre="Le stock en garantie"
:::

## Comme en entretien {#S7}

:::carte ref=K26 kp=FIN-208.C4:choisir titre="La marge complète"
Avec le temps, et avec un retard.
:::

:::carte ref=K27 kp=FIN-208.C4:choisir titre="« 1 % de moins, si tu paies ce soir »"
Une petite remise. Vraiment petite ?
:::

:::carte ref=K23 kp=FIN-208.C4:banque titre="Le prix tombe de 25 %"
Mets-toi à la place de la banque.
:::

:::carte ref=K28 kp=FIN-208.C4:choisir titre="Des euros, puis des dollars"
Un risque de plus, sans un grain de plus.
:::

:::recap refs=K24/1,K09/2 kp=FIN-208.C4:banque titre="Faire tourner l'argent"
:::
