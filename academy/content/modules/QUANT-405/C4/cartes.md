## Un seul jour de décalage {#S1}

:::mission ref=K01 kp=QUANT-405.C4:resultat retour=S2 figure=decalage titre="Un seul jour de décalage"
25 % de gain, ou 3 % de perte. Une seule ligne change.
--- apres ---
Un test est honnête s'il n'utilise que ce que l'on **savait**, au moment où l'on pouvait agir.
:::

:::predire ref=K02 kp=QUANT-405.C4:resultat titre="Vendu ce soir"
Combien demain ?
--- apres ---
Résultat du jour : **position d'hier**, fois mouvement d'aujourd'hui.
:::

## Le résultat, jour après jour {#S2}

:::estompe ref=K03 kp=QUANT-405.C4:resultat montrer=0 titre="Quatre soirs dans un carnet"
**L'idée** : regarder la position de la veille.
--- etape but="Le jour de la hausse" ---
Étais-tu déjà vendeur ?
--- etape but="Le lendemain" ---
Vendu à 106.
--- etape but="Le dernier jour" ---
Sorti le soir seulement.
:::

:::carte ref=K04 kp=QUANT-405.C4:resultat titre="Le décalage en Python"
Une tranche sans la fin, une sans le début.
:::

:::exemple ref=K05/2 kp=QUANT-405.C4:resultat pourquoi_apres=1 titre="Une journée"
Position de −300. L'écart passe de 8 à 8,5 €.
--- etape but="Le mouvement" ---
$+0{,}5$ €.
--- etape but="Le résultat" ---
$-300 \times 0{,}5 = -150$ €.
:::

:::piege ref=K06 kp=QUANT-405.C4:resultat confiance=oui titre="Le dividende"
Ces titres ne sont pas à toi.
--- apres ---
Qui doit être payé ? Celui qui t'a prêté ses titres. Un test sans dividendes embellit les ventes.
:::

:::recap refs=P1,K05/1 kp=QUANT-405.C4:resultat titre="Position fois mouvement"
:::

## La facture {#S3}

:::predire ref=K07 kp=QUANT-405.C4:frais titre="Compte les ordres"
Deux actions, une entrée, une sortie.
--- apres ---
Une paire, c'est **quatre** ordres. Et des titres empruntés, que l'on paie chaque jour.
:::

:::estompe ref=K08 kp=QUANT-405.C4:frais montrer=0 titre="300 € avant la facture"
**L'idée** : deux factures à retirer.
--- etape but="Les ordres" ---
0,05 % de 20 000, quatre fois.
--- etape but="L'emprunt" ---
Un an, puis un cinquième.
--- etape but="Ce qui reste" ---
Retire les deux.
:::

:::manipuler ref=K10 kp=QUANT-405.C4:frais modele=fonction famille=affine m=-0.75 p=9 x=2 x_min=0 x_max=20 x_pas=1 y_min=-7 y_max=10 nom_x="frais par ordre" nom_y="gain annuel (%)" nom_zero="seuil fatal" sans=formule masquer=racines titre="Quand les frais gagnent"
Un centième de % après l'autre.
:::

:::carte ref=K09 kp=QUANT-405.C4:frais titre="Payer à chaque changement"
Une position gardée ne coûte pas d'ordre.
:::

:::piege ref=K11 kp=QUANT-405.C4:frais confiance=oui titre="Vendre ce qui s'effondre"
Qui te prête ces titres ?
--- apres ---
Un gain sur le papier existait-il vraiment ? Seulement si les titres étaient disponibles, à un prix raisonnable.
:::

:::recap refs=P2,K12/1 kp=QUANT-405.C4:frais titre="La facture de l'année"
:::

## Avancer, recommencer {#S4}

:::predire ref=K13 kp=QUANT-405.C4:tours titre="Pourquoi recommencer ?"
Six mois passent. Que sais-tu de plus ?
--- apres ---
Chaque **tour** rejoue ta vraie vie : une année pour choisir, six mois pour parier.
:::

:::estompe ref=K14 kp=QUANT-405.C4:tours montrer=0 titre="Enchaîner trois tours"
**L'idée** : chaque tour part du montant laissé par le précédent.
--- etape but="Premier" ---
10 % de plus.
--- etape but="Deuxième" ---
10 % de moins, mais sur quoi ?
--- etape but="Troisième" ---
20 % de plus.
:::

:::classer ref=K15 kp=QUANT-405.C4:tours titre="D'où vient ce nombre ?"
Avant, ce soir, ou jamais ?
:::

:::carte ref=K16 kp=QUANT-405.C4:tours titre="Découper le temps"
Trois nombres par tour.
:::

:::carte ref=K17 kp=QUANT-405.C4:tours titre="Apprendre, puis appliquer"
Qu'est-ce qui est fixé au jour `f` ?
:::

:::piege ref=K18 kp=QUANT-405.C4:tours confiance=oui titre="Les opérations terminées"
Lesquelles se terminent vite ?
--- apres ---
Que cache un rapport sans positions ouvertes ? Ses plus grosses pertes.
:::

:::recap refs=P3,K19/1 kp=QUANT-405.C4:tours titre="Deux tours de suite"
:::

## Mieux que le hasard ? {#S5}

:::predire ref=K20 kp=QUANT-405.C4:hasard titre="6 % contre 5,8 %"
À qui doit-on ce gain ?
--- apres ---
Des paires **au hasard** disent ce que vaut la règle seule. Le reste vient de ton choix.
:::

:::estompe ref=K21 kp=QUANT-405.C4:hasard montrer=0 figure=tirages titre="Deux cents adversaires"
**L'idée** : combien font aussi bien, sans réfléchir ?
--- etape but="Ton apport" ---
Toi, moins le hasard moyen.
--- etape but="La part" ---
Huit sur deux cents.
--- etape but="Et avec dix ?" ---
Pense à ce que tu pourrais rater.
:::

:::carte ref=K22 kp=QUANT-405.C4:hasard titre="Deux nombres pour un rapport"
Une moyenne, une part.
:::

:::piege ref=K23 kp=QUANT-405.C4:hasard confiance=oui titre="Un faux adversaire"
Qu'est-ce qui change entre les deux groupes ?
--- apres ---
Que prouve une comparaison où tout change ? Rien de précis. Une seule différence à la fois.
:::

:::recap refs=P4,K24/1 kp=QUANT-405.C4:hasard titre="Quelle part te bat ?"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-405.C4:hasard lire=def-resultat titre="Cinq épreuves"
Laquelle vient avant les autres ?
:::

:::carte ref=K26 kp=QUANT-405.C4:resultat titre="Gagner, mais à quel prix ?"
Le chemin compte autant que l'arrivée.
:::

:::carte ref=K29 kp=QUANT-405.C4:hasard titre="Une règle célèbre"
Que devient un secret partagé ?
:::

:::piege ref=K28 kp=QUANT-405.C4:hasard confiance=oui titre="De 5 000 € à 50 millions"
Qui est en face de toi ?
--- apres ---
Un petit test vaut-il pour un gros fonds ? Non : à cette taille, tu deviens le marché.
:::

:::carte ref=K27 kp=QUANT-405.C4:hasard titre="« 40 % par an »"
Joie, ou inquiétude ?
:::

:::recap refs=K30/1,K30/2 kp=QUANT-405.C4:frais titre="Le rendement qui reste"
:::
