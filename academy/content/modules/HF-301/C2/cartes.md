## Le pari à l'envers {#S1}

:::mission ref=K01 kp=HF-301.C2:danger retour=S7 titre="Le pari à l'envers"
Gagner quand une action baisse : c'est possible, et c'est dangereux.
--- apres ---
Acheter et vendre à découvert ne sont pas symétriques. L'un a un plancher, l'autre n'a pas de plafond.
:::

:::predire ref=K02 kp=HF-301.C2:mecanique figure=deux-paris titre="Deux droites"
Elles se croisent au prix de départ.
--- apres ---
Regarde les bouts : à gauche, le gain du vendeur s'arrête. À droite, sa perte continue de descendre.
:::

## Emprunter, vendre, racheter {#S2}

:::carte ref=K03 kp=HF-301.C2:mecanique lire=def-short titre="Quatre gestes"
L'ordre surprend la première fois.
:::

:::exemple ref=K04/1 kp=HF-301.C2:mecanique pourquoi_apres=1 titre="Vendre 60, racheter 48"
20 actions vendues à 60 €, rachetées à 48 €.
--- etape but="Pour une action" ---
$60 - 48 = 12$ € gardés.
--- etape but="Pour toutes" ---
$12 \times 20 = 240$ € de gain.
:::

:::manipuler modele=fonction famille=affine m=-1 p=100 x=100 x_min=0 x_max=200 x_pas=5 y_min=-110 y_max=120 niveau=-60 sans=formule,racines masquer=antecedent ref=K05 kp=HF-301.C2:mecanique nom_x="cours de rachat" nom_y="gain" unite_x=€ unite_y=€ titre="Descendre la pente"
Déplace le cours de rachat.
--- apres ---
Un pas de 5 € vers la droite coûte 5 €, à chaque fois, sans fin.
:::

:::predire ref=K06 kp=HF-301.C2:mecanique titre="Un dividende en route"
L'action a changé de mains deux fois.
--- apres ---
Avant de vendre à découvert, on regarde la date du prochain dividende.
:::

:::recap refs=P1,K04/2 kp=HF-301.C2:mecanique titre="Gain, ou perte ?"
:::

## Ce que coûte l'emprunt {#S3}

:::predire ref=K11 kp=HF-301.C2:cout titre="Un dépôt"
Mets-toi à la place du prêteur.
--- apres ---
Ce dépôt change chaque jour avec le cours : quand l'action monte, le prêteur en demande plus.
:::

:::classer ref=K10 kp=HF-301.C2:cout titre="Facile à emprunter ?"
Trois actions, trois prix.
:::

:::carte ref=K08/1 kp=HF-301.C2:cout lire=def-couts titre="Louer une action"
Un taux par an, une durée en mois.
:::

:::estompe ref=K09 kp=HF-301.C2:cout montrer=0 titre="Le compte complet"
**L'idée** : le gain sur le cours, moins tout ce qu'il a coûté.
--- etape but="Le cours" ---
$(50 - 42) \times 1\,000 = 8\,000$ €.
--- etape but="L'emprunt" ---
1 000 € par an, donc 500 € pour six mois.
--- etape but="Le net" ---
$8\,000 - 1\,000 - 500 = 6\,500$ €.
:::

:::recap refs=P2,K07/1 kp=HF-301.C2:cout titre="Le vrai gain"
:::

## Ce qui peut mal tourner {#S4}

:::carte ref=K14 kp=HF-301.C2:danger titre="Deux erreurs"
La même somme au départ, la même erreur de jugement.
:::

:::carte ref=K15 kp=HF-301.C2:danger titre="L'étranglement"
Le cours monte parce qu'il monte.
:::

:::carte ref=K17 kp=HF-301.C2:danger lire=def-risques titre="« Rendez-la-moi »"
Un message du prêteur, un matin.
:::

:::piege ref=K16 kp=HF-301.C2:danger confiance=oui titre="Avoir raison trop tôt"
La fraude était réelle. Tu l'avais vue le premier.
--- apres ---
Il ne suffit pas d'avoir raison : il faut encore tenir jusque-là. D'où des positions courtes plus petites que les autres.
:::

:::recap refs=P3,K13/1 kp=HF-301.C2:danger titre="Plus de 100 %"
:::

## Brute et nette {#S5}

:::exemple ref=K18/1 kp=HF-301.C2:exposition pourquoi_apres=1 titre="Tout ce qui est en jeu"
Capital : 10 M€. Achats : 12 M€. Ventes à découvert : 5 M€.
--- etape but="Ajouter" ---
$12 + 5 = 17$ M€ en jeu.
--- etape but="Rapporter au capital" ---
$17 \div 10$, soit une exposition brute de 170 %.
:::

:::carte ref=K19/1 kp=HF-301.C2:exposition lire=def-expo titre="De quel côté ?"
Cette fois, les deux camps se compensent.
:::

:::classer ref=K20 kp=HF-301.C2:exposition titre="Où penche-t-il ?"
Compare les deux montants.
:::

:::estompe ref=K21 kp=HF-301.C2:exposition montrer=0 titre="Tout monte de 10 %"
**L'idée** : un camp gagne, l'autre perd.
--- etape but="Les achats" ---
10 % de 130 : $+13$ M€.
--- etape but="Les ventes" ---
10 % de 50 : $-5$ M€.
--- etape but="Le fonds" ---
$13 - 5 = 8$ M€, sur 100 de capital.
:::

:::piege ref=K22 kp=HF-301.C2:exposition confiance=oui titre="Zéro net, zéro risque ?"
Une phrase de vendeur, à vérifier.
--- apres ---
La nette ne parle que du marché. Le reste du risque est dans la brute.
:::

:::recap refs=P4,K19/2 kp=HF-301.C2:exposition titre="La nette"
:::

## Neutre, vraiment ? {#S6}

:::carte ref=K23/1 kp=HF-301.C2:beta lire=prop-beta titre="Le bêta d'un fonds"
Chaque camp pèse avec son propre bêta.
:::

:::carte ref=K24 kp=HF-301.C2:beta titre="Supermarchés contre tech"
Autant d'achats que de ventes.
:::

:::manipuler modele=fonction famille=affine m=-0.8 p=1.2 x=0 x_min=0 x_max=2.5 x_pas=0.1 y_min=-1 y_max=1.5 sans=formule masquer=racines ref=K26 kp=HF-301.C2:beta nom_x="part vendue" nom_y="bêta du fonds" titre="Toucher zéro"
Augmente la part vendue, dixième par dixième.
--- apres ---
Un peu trop loin, et le fonds se met à parier contre le marché.
:::

:::piege ref=K27 kp=HF-301.C2:beta confiance=oui titre="Neutre, un jour de panique"
Le calcul était juste, la veille.
--- apres ---
On recalcule les bêtas souvent, et on garde une marge pour les jours où ils mentent.
:::

:::recap refs=P5,K25/1 kp=HF-301.C2:beta titre="Annuler le bêta"
:::

## Comme un quant {#S7}

:::carte ref=K28 kp=HF-301.C2:beta titre="Les trois chiffres"
La fiche complète d'un fonds.
:::

:::carte ref=K31/1 kp=HF-301.C2:exposition titre="Le mauvais jour"
Les achats baissent, les ventes montent.
:::

:::carte ref=K12/1 kp=HF-301.C2:cout titre="L'appel du prêteur"
Il veut plus de garantie, avant ce soir.
:::

:::carte ref=K29 kp=HF-301.C2:beta titre="Le même gain"
Deux gérants, un seul mérite ta commission.
:::

:::predire ref=K30 kp=HF-301.C2:danger titre="Des vautours ?"
On les accuse à chaque krach.
--- apres ---
En Europe, ils doivent déclarer leurs grosses positions, et les autorités peuvent limiter ces ventes en temps de crise.
:::

:::recap refs=K23/2,K25/2 kp=HF-301.C2:beta titre="Deux bêtas"
:::
