## Tout, ou rien {#S1}

:::mission ref=K01 kp=PROB-402.C4:ruine retour=S6 titre="10 € contre 90 €"
La pièce ne triche pas. Et pourtant.
--- apres ---
Un jeu équitable ne donne pas les mêmes chances à deux fortunes inégales. Le plus riche résiste mieux aux mauvaises séries.
:::

:::predire ref=K02 kp=PROB-402.C4:attente titre="Attendre un six"
Certaines parties sont courtes, d'autres très longues.
--- apres ---
Une chance sur six à chaque lancer : six lancers en moyenne.
:::

## Un pas, puis on recommence {#S2}

:::predire ref=K03 kp=PROB-402.C4:pas titre="Gagner tout de suite, ou plus tard"
Sépare ce qui se passe au premier tour.
--- apres ---
C'est la méthode du **premier pas** : regarder où il mène, puis repartir de là.
:::

:::classer ref=K05 kp=PROB-402.C4:pas titre="Ce que l'on sait déjà"
Certaines réponses ne demandent aucun calcul.
:::

:::estompe ref=K04 kp=PROB-402.C4:pas montrer=0 titre="Le sort d'une B"
**L'idée** : rester B, c'est rejouer la même partie.
--- etape but="Les années qui comptent" ---
Additionne les deux sorties.
--- etape but="Quelle sortie ?" ---
Une part de ces départs.
--- etape but="L'autre fin" ---
Le reste.
:::

:::piege ref=K07 kp=PROB-402.C4:pas confiance=oui titre="Un an n'est pas une vie"
Que deviennent celles qui restent B ?
--- apres ---
Combien d'années une B reste-t-elle exposée ? Plusieurs. Une probabilité par an n'est pas une probabilité finale.
:::

:::carte ref=K08 kp=PROB-402.C4:pas lire=met-pas titre="La méthode"
Quatre gestes, dans l'ordre.
:::

:::recap refs=P1,K06/1 kp=PROB-402.C4:pas titre="Deux fins possibles"
:::

## La ruine du joueur {#S3}

:::predire ref=K09 kp=PROB-402.C4:ruine figure=jeu titre="À mi-chemin"
Les deux bouts arrêtent la partie.
--- apres ---
Autant de chances de chaque côté, par symétrie.
:::

:::estompe ref=K10 kp=PROB-402.C4:ruine montrer=0 figure=jeu titre="De case en case"
**L'idée** : une manche, puis une case voisine.
--- etape but="Depuis 1 €" ---
Une fois sur deux, c'est fini.
--- etape but="Depuis 3 €" ---
Une fois sur deux, c'est gagné.
--- etape but="La règle générale" ---
Observe la suite des réponses.
:::

:::manipuler ref=K12 kp=PROB-402.C4:ruine modele=fonction famille=affine m=2.5 p=0 x=0 x_min=0 x_max=40 x_pas=4 niveau=60 y_min=0 y_max=100 nom_x="euros au départ" nom_y="chances" unite_x=€ unite_y=% sans=formule,racines masquer=antecedent titre="Une droite de 0 à 40 €"
Ajoute 4 € à la fois.
:::

:::piege ref=K13 kp=PROB-402.C4:ruine confiance=oui titre="49 %, presque équitable"
Pense au nombre de manches.
--- apres ---
Un petit désavantage reste-t-il petit après des milliers de manches ? Non, il s'accumule. C'est ainsi que vivent les casinos.
:::

:::carte ref=K14 kp=PROB-402.C4:ruine titre="Petites mises, ou grande mise ?"
Compte les occasions de subir le désavantage.
:::

:::recap refs=P2,K11/1 kp=PROB-402.C4:ruine titre="Deux objectifs"
:::

## Combien de temps ? {#S4}

:::predire ref=K16 kp=PROB-402.C4:attente titre="Un départ sur cinq"
Une fois tous les combien ?
--- apres ---
Une probabilité $a$ à chaque pas donne une attente moyenne de $1/a$ pas.
:::

:::estompe ref=K17 kp=PROB-402.C4:attente montrer=0 titre="Deux bureaux"
**L'idée** : une durée moyenne par étape.
--- etape but="Premier bureau" ---
L'inverse d'une probabilité.
--- etape but="Second bureau" ---
Même calcul.
--- etape but="En tout" ---
L'un après l'autre.
:::

:::piege ref=K19 kp=PROB-402.C4:attente confiance=oui titre="Vingt ans en moyenne"
Certaines tombent dès la première année.
--- apres ---
Une moyenne est-elle un cas typique ? Pas ici. Beaucoup de vies courtes, et quelques-unes très longues.
:::

:::recap refs=P3,K18/1 kp=PROB-402.C4:attente titre="Deux durées"
:::

## Avec des retours en arrière {#S5}

:::predire ref=K23 kp=PROB-402.C4:equation titre="Pile-pile, ou pile-face ?"
Chaque suite a une chance sur quatre. Et pourtant.
--- apres ---
Quand un échec fait **tout recommencer**, l'attente s'allonge.
:::

:::carte ref=K21 kp=PROB-402.C4:equation lire=met-temps titre="Le 1 de l'équation"
Une durée, écrite avec elle-même.
:::

:::exemple ref=K29/1 kp=PROB-402.C4:equation pourquoi_apres=1 titre="Rester, puis partir"
On reste en A avec probabilité 0,5. Sinon on va en B, d'où il reste 7 pas en moyenne.
--- etape but="Écrire l'équation" ---
$m = 1 + 0{,}5 \times m + 0{,}5 \times 7$.
--- etape but="Regrouper" ---
$0{,}5 \times m = 4{,}5$.
--- etape but="Conclure" ---
$m = 9$ : 2 pas en A, puis 7.
:::

:::estompe ref=K28 kp=PROB-402.C4:equation montrer=0 figure=lancers titre="Deux piles de suite"
**L'idée** : découpe l'attente en essais.
--- etape but="Le premier pile" ---
Une chance sur deux.
--- etape but="Un essai" ---
Un lancer de plus.
--- etape but="Le total" ---
Combien d'essais en moyenne ?
:::

:::recap refs=P4,K20/1 kp=PROB-402.C4:equation titre="Deux temps moyens"
:::

## Comme en entretien {#S6}

:::carte ref=K22/1 kp=PROB-402.C4:equation titre="Le temps moyen avant défaut"
Deux états, deux équations.
:::

:::carte ref=K24 kp=PROB-402.C4:pas titre="Rachat, ou défaut ?"
Avance question par question.
:::

:::carte ref=K25 kp=PROB-402.C4:ruine titre="Gagner quatre fois sur cinq"
Pèse les gains et les pertes.
:::

:::carte ref=K27 kp=PROB-402.C4:ruine titre="Contre une banque sans limite"
Combien de portes de sortie ?
:::

:::carte ref=K15/1 kp=PROB-402.C4:ruine titre="Quand le jeu est défavorable"
Deux puissances, puis une division.
:::

:::carte ref=K30 kp=PROB-402.C4:pas titre="L'autre fin"
Peut-on rester de passage pour toujours ?
:::

:::recap refs=K26/1,K26/2 kp=PROB-402.C4:ruine titre="Objectif et seuil"
:::
