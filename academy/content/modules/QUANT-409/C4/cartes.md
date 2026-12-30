## +400 % en un an {#S1}

:::mission ref=K01 kp=QUANT-409.C4:controle retour=S5 figure=miracle titre="+400 % en un an"
Il est minuit. Tu relis le chiffre trois fois.
--- apres ---
Un résultat trop beau est une **alarme**. Le moteur que tu vas écrire sait la déclencher.
:::

:::predire ref=K02 kp=QUANT-409.C4:comptes titre="Ce qui reste sur le compte"
Compte tout ce qui sort.
--- apres ---
Argent, actions, frais : trois colonnes, tenues chaque jour.
:::

## Jour après jour {#S2}

:::estompe ref=K03 kp=QUANT-409.C4:boucle montrer=0 figure=chaine titre="Le signal du lundi soir"
**L'idée** : on agit toujours après avoir su.
--- etape but="Le vrai prix" ---
Quand la Bourse rouvre-t-elle ?
--- etape but="Le vrai gain" ---
Depuis ton prix d'achat.
--- etape but="Le gain inventé" ---
Compare les deux gains.
:::

:::carte ref=K04 kp=QUANT-409.C4:boucle titre="Brique 1 : le résultat du jour"
Un indice de décalage, et tout change.
:::

:::piege ref=K05 kp=QUANT-409.C4:boucle confiance=oui titre="Le matin même"
Mets-toi à 9 heures, devant l'écran.
--- apres ---
Un programme sans erreur est-il honnête ? Pas forcément : il connaît tout le fichier, toi non.
:::

:::carte ref=K21 kp=QUANT-409.C4:boucle titre="Brique 5 : le signal"
Seulement les jours d'avant.
:::

:::recap refs=P1,K20/1 kp=QUANT-409.C4:boucle titre="La position de la veille"
:::

## Le livre de comptes {#S3}

:::predire ref=K07 kp=QUANT-409.C4:comptes titre="Combien vaux-tu ce soir ?"
De l'argent, et des actions.
--- apres ---
**Valeur** = argent + actions × prix. Tous les soirs, sans exception.
:::

:::estompe ref=K08 kp=QUANT-409.C4:comptes montrer=0 titre="Un aller-retour complet"
**L'idée** : suivre l'argent, ligne par ligne.
--- etape but="L'achat" ---
Deux sorties d'argent.
--- etape but="La soirée" ---
Ajoute les actions.
--- etape but="La vente" ---
Une entrée, une sortie.
:::

:::carte ref=K09 kp=QUANT-409.C4:comptes titre="Brique 2 : un ordre"
Achat ou vente, la même ligne.
:::

:::manipuler ref=K15 kp=QUANT-409.C4:comptes modele=fonction famille=affine m=-0.3 p=12 x=0 x_min=0 x_max=60 x_pas=5 y_min=-8 y_max=14 nom_x="allers-retours par an" nom_y="gain net (%)" nom_zero="plus rien" sans=formule masquer=racines titre="Mangé par les frais"
Chaque aller-retour grignote un peu.
:::

:::piege ref=K10 kp=QUANT-409.C4:comptes confiance=oui titre="Moins trois mille"
Qui a payé ?
--- apres ---
Un compte peut-il devenir négatif ? Pas chez toi : l'ordre est refusé.
:::

:::recap refs=P2,K06/1 kp=QUANT-409.C4:comptes titre="Tenir la caisse"
:::

## Deux nombres côte à côte {#S4}

:::predire ref=K11 kp=QUANT-409.C4:mesures titre="+8 %, et pourtant"
Regarde le chemin, pas l'arrivée.
--- apres ---
La **pire baisse** se mesure depuis le dernier sommet.
:::

:::estompe ref=K13 kp=QUANT-409.C4:mesures montrer=0 titre="D'un jour à une année"
**L'idée** : la moyenne suit les jours, le risque suit leur racine.
--- etape but="Le gain" ---
Fois 256.
--- etape but="Les secousses" ---
Fois 16.
--- etape but="Le rapport" ---
L'un divisé par l'autre.
:::

:::carte ref=K14 kp=QUANT-409.C4:mesures titre="Brique 3 : le bilan"
Le sommet avance avec le temps.
:::

:::exemple ref=K12/2 kp=QUANT-409.C4:mesures pourquoi_apres=1 titre="Une baisse, un sommet"
Sommet 320 €, creux 240 €.
--- etape but="La perte" ---
$320 - 240 = 80$ €.
--- etape but="Depuis le sommet" ---
$80 \div 320 = 25$ %.
:::

:::carte ref=K25 kp=QUANT-409.C4:mesures titre="Un an, ou dix ans ?"
Deux nombres, deux durées.
:::

:::recap refs=P3,K12/1 kp=QUANT-409.C4:mesures titre="La pire baisse"
:::

## Chasser les erreurs {#S5}

:::predire ref=K16 kp=QUANT-409.C4:controle titre="Le placebo"
Que devrait gagner le hasard ?
--- apres ---
On fait passer à son propre moteur des tests **dont on connaît la réponse**.
:::

:::estompe ref=K17 kp=QUANT-409.C4:controle montrer=0 titre="Acheter et garder"
**L'idée** : la feuille de papier contre le moteur.
--- etape but="Sur papier" ---
30 % de plus.
--- etape but="L'écart" ---
Moteur moins papier.
--- etape but="La réaction" ---
Même s'il t'arrange ?
:::

:::classer ref=K24 kp=QUANT-409.C4:controle titre="Trois faux miracles"
Un défaut chacun.
:::

:::carte ref=K18 kp=QUANT-409.C4:controle titre="Brique 4 : le surveillant"
Il relit les comptes chaque soir.
:::

:::piege ref=K26 kp=QUANT-409.C4:controle confiance=oui titre="Le meilleur de 200"
Et si les 200 étaient des placebos ?
--- apres ---
Choisir après coup, est-ce tester ? Non. Il faut des années que le réglage n'a pas vues.
:::

:::recap refs=P4,K23/1 kp=QUANT-409.C4:controle titre="Le cours figé"
:::

## Comme un quant {#S6}

:::carte ref=K22 kp=QUANT-409.C4:boucle lire=def-jour titre="Une journée du moteur"
Où places-tu l'ordre décidé hier ?
:::

:::carte ref=K29 kp=QUANT-409.C4:comptes titre="Brique 6 : le glissement"
Le prix prévu n'est jamais le prix obtenu.
:::

:::carte ref=K27 kp=QUANT-409.C4:mesures titre="Perdre souvent, gagner quand même"
Compte les fois, puis les euros.
:::

:::piege ref=K19 kp=QUANT-409.C4:controle confiance=oui titre="Tous les voyants au vert"
Qu'as-tu vérifié, au juste ?
--- apres ---
Un bon moteur fait-il une bonne stratégie ? Non. Il permet seulement de la juger sans se mentir.
:::

:::carte ref=K28 kp=QUANT-409.C4:controle titre="« Il en existe des gratuits »"
Une question piquante.
:::

:::recap refs=K30/1,K30/2 kp=QUANT-409.C4:comptes titre="La facture de l'année"
:::
