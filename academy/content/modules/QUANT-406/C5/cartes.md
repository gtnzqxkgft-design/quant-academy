## 95 % des mauvais payeurs {#S1}

:::mission ref=K01 kp=QUANT-406.C5:fuite retour=S5 titre="95 % des mauvais payeurs"
Le directeur du crédit relit le chiffre deux fois.
--- apres ---
**Un modèle ne vaut que ce que valent ses dates.** Chaque information à l'heure où elle est connue, une réponse bien choisie, et trois tests pour débusquer ce qui triche.
:::

:::predire ref=K02 kp=QUANT-406.C5:cible titre="Une belle hausse"
Tout l'écran est vert ce jour-là.
--- apres ---
**La réponse doit ressembler à la décision.** Pour choisir entre des actions, on apprend un écart avec les autres.
:::

## Fabriquer une information {#S2}

:::exemple ref=K03/3 kp=QUANT-406.C5:variable pourquoi_apres=1 titre="30, est-ce beaucoup ?"
D'habitude 24, avec un écart type de 4. Aujourd'hui, 30.
--- etape but="La distance" ---
$30 - 24 = 6$.
--- etape but="En écarts types" ---
$6 / 4 = 1{,}5$. Inhabituel, sans être rare. Une autre action, à 300 au lieu de 240 avec un écart type de 40, aurait la même valeur.
:::

:::carte ref=K04 kp=QUANT-406.C5:variable titre="Le géant et la petite"
Le géant vaut 100 milliards en Bourse, la petite 500 millions.
:::

:::classer ref=K06 kp=QUANT-406.C5:variable titre="Trois colonnes brutes"
Elles sortent tout droit du fichier.
:::

:::estompe ref=K05 kp=QUANT-406.C5:variable montrer=2 titre="L'habitude du moment"
**L'idée** : on compare aujourd'hui aux derniers jours, et seulement à eux.
--- etape but="La moyenne et l'écart type" ---
Calculés sur la même fenêtre.
--- etape but="L'écart réduit" ---
La distance, divisée par l'écart type.
--- etape but="La fenêtre" ---
Quels jours a-t-on le droit de regarder ?
:::

:::carte ref=K07 kp=QUANT-406.C5:variable titre="Premier, dernier, au milieu"
On oublie les valeurs. On ne garde que l'ordre.
:::

:::piege ref=K08 kp=QUANT-406.C5:variable confiance=oui titre="« −90 % en un jour »"
La ligne rouge traverse tout l'écran.
--- apres ---
Quels autres événements font mentir un prix ? **Les dividendes, les fusions, les changements de monnaie.** Demande toujours si une série de prix est ajustée, et de quoi.
:::

:::recap refs=P1,K03/1 kp=QUANT-406.C5:variable titre="L'information"
:::

## Choisir ce que l'on prévoit {#S3}

:::exemple ref=K10/3 kp=QUANT-406.C5:cible pourquoi_apres=1 titre="8 %, est-ce exceptionnel ?"
8 % en 4 jours, pour une action qui varie de 2 % par jour.
--- etape but="L'habitude sur 4 jours" ---
$2 \times \sqrt{4} = 4$ %.
--- etape but="La réponse" ---
$8 / 4 = 2$ : deux fois son habitude. Pour une action qui varie de 4 % par jour, ce serait un mouvement ordinaire.
:::

:::carte ref=K09 kp=QUANT-406.C5:cible titre="Mieux que les autres ?"
Vingt jours ont passé. On fait les comptes.
:::

:::carte ref=K12 kp=QUANT-406.C5:cible figure=barrieres titre="Entre deux lignes"
Suis la courbe depuis la gauche.
:::

:::carte ref=K11 kp=QUANT-406.C5:cible titre="La première touchée"
Un programme qui lit la courbe à ta place.
:::

:::carte ref=K13 kp=QUANT-406.C5:cible titre="Demain, ou dans trois mois ?"
Même idée, deux horizons.
:::

:::piege ref=K14 kp=QUANT-406.C5:cible confiance=oui titre="« Donc je gagne ! »"
54 sur 100, vérifié sur des jours neufs.
--- apres ---
Comment le savoir ? **Regarde le gain moyen quand il a raison, et la perte moyenne quand il a tort.** Deux nombres de plus, et la phrase « donc je gagne » devient vraie, ou fausse.
:::

:::recap refs=P2,K10/1 kp=QUANT-406.C5:cible titre="La réponse"
:::

## La bonne date {#S4}

:::exemple ref=K15/3 kp=QUANT-406.C5:aligner pourquoi_apres=1 titre="Jour 270, plus trente"
Le trimestre finit au jour 270. Les comptes paraissent 30 jours plus tard, le soir.
--- etape but="La publication" ---
$270 + 30 = 300$, après la clôture.
--- etape but="La première décision" ---
Le matin du jour 301. Avant, ces nombres n'existent pas.
:::

:::carte ref=K19 kp=QUANT-406.C5:aligner titre="Une ligne de trop tôt"
Un tableau bien rangé. À la mauvaise date.
:::

:::carte ref=K16 kp=QUANT-406.C5:aligner titre="0,2 %, puis 0,6 %"
L'économie n'a pas changé. Le nombre, si.
:::

:::estompe ref=K17 kp=QUANT-406.C5:aligner montrer=2 titre="Ce que l'on savait ce matin-là"
**L'idée** : on relit les publications, et l'on s'arrête au bon moment.
--- etape but="Le départ" ---
Rien n'est encore connu.
--- etape but="Le parcours" ---
Chaque publication remplace la précédente.
--- etape but="La condition" ---
Laquelle a le droit de compter ?
:::

:::carte ref=K20 kp=QUANT-406.C5:aligner titre="Le trou du mardi"
Une case vide, entre deux cases pleines.
:::

:::carte ref=K18 kp=QUANT-406.C5:aligner titre="Dans le bon ordre"
Cinq gestes. Le premier surprend toujours.
:::

:::piege ref=K21 kp=QUANT-406.C5:aligner confiance=oui titre="« J'ai décalé d'un jour »"
Une seule ligne de code, pour toutes les colonnes.
--- apres ---
Et si l'on ne connaît pas la date de publication ? **On prend le délai légal le plus long.** On perd un peu de fraîcheur, et l'on dort tranquille.
:::

:::recap refs=P3,K15/1 kp=QUANT-406.C5:aligner titre="Les dates"
:::

## Traquer les fuites {#S5}

:::exemple ref=K22/3 kp=QUANT-406.C5:fuite pourquoi_apres=1 titre="De 0,30 à 0,06"
La note passe de 0,30 à 0,06 quand on bouche la fuite.
--- etape but="Ce qui disparaît" ---
$0{,}30 - 0{,}06 = 0{,}24$.
--- etape but="La part" ---
$0{,}24 / 0{,}30 = 80$ %. Et pourtant 0,06 est un résultat sérieux : c'est celui-là qu'il faut défendre.
:::

:::carte ref=K23 kp=QUANT-406.C5:fuite titre="Le test du mélange"
On distribue les réponses comme un jeu de cartes.
:::

:::manipuler modele=fonction famille=affine ref=K24 kp=QUANT-406.C5:fuite m=-0.02 p=0.14 x=0 x_min=0 x_max=7 x_pas=1 y_min=0 y_max=0.16 niveau=0.04 nom_x="jours de retard" nom_y="note" sans=formule,racines masquer=antecedent titre="Le test du retard"
Retarde les informations, jour après jour. Quand la note tombe-t-elle à 0,04 ?
--- apres ---
**Un vrai signal s'use doucement. Une fuite s'effondre au premier jour.** Regarde surtout la première marche.
:::

:::carte ref=K25 kp=QUANT-406.C5:fuite titre="Une par une"
On enlève une colonne, on note, on la remet.
:::

:::piege ref=K26 kp=QUANT-406.C5:fuite confiance=oui titre="« Très proprement »"
La coupure est impeccable. Elle arrive juste un peu tard.
--- apres ---
Comment l'éviter pour toujours ? **Écris une seule fonction, qui fait tout** : trier, mettre à l'échelle, apprendre. Et ne lui donne jamais que la période d'apprentissage.
:::

:::recap refs=P4,K22/1 kp=QUANT-406.C5:fuite titre="Les fuites"
:::

## Comme un quant {#S6}

:::predire ref=K28 kp=QUANT-406.C5:cible titre="« Que prévoit-il, exactement ? »"
Il insiste sur le dernier mot.
--- apres ---
Entraîne-toi à le dire **en une seule phrase, pour chacun de tes projets**. Si la phrase est floue, le modèle l'est aussi.
:::

:::predire ref=K30 kp=QUANT-406.C5:fuite titre="« Convainquez-moi »"
Il croise les bras. Tu as trois minutes.
--- apres ---
Prépare ces trois lignes **avant** de montrer ta note. Un candidat qui attaque son propre résultat inspire plus confiance que n'importe quel graphique.
:::

:::carte ref=K27 kp=QUANT-406.C5:variable titre="« Trente ans de prix »"
Une question ouverte. Le nombre de tes idées compte moins que leurs raisons.
:::

:::carte ref=K29 kp=QUANT-406.C5:aligner titre="« Une base achetée »"
Elle coûte cher. Elle peut mentir quand même.
:::

:::recap refs=K15/2,K22/2 kp=QUANT-406.C5:aligner titre="Avant de partir"
:::
