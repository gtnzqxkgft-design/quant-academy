## Mille réglages, un gagnant {#S1}

:::mission ref=K01 kp=QUANT-402.C5:ecart retour=S6 titre="De 30 % à 1 %"
Rien n'a changé dans le programme.
--- apres ---
Un bon score sur les données qui ont servi à régler ne prouve rien. Il faut mesurer sur des données jamais vues.
:::

:::predire ref=K02 kp=QUANT-402.C5:decoupage titre="Le corrigé de l'examen"
Vingt sur vingt, mais avec quoi sous les yeux ?
--- apres ---
Un backtest réglé et mesuré sur les mêmes années, c'est un examen passé avec son corrigé.
:::

## Couper l'historique {#S2}

:::classer ref=K03 kp=QUANT-402.C5:decoupage titre="Trois périodes, trois métiers"
Apprendre, choisir, mesurer.
:::

:::carte ref=K05 kp=QUANT-402.C5:decoupage figure=coupe lire=def-coupe titre="L'ordre à respecter"
Le temps va de gauche à droite.
:::

:::exemple ref=K04/1 kp=QUANT-402.C5:decoupage pourquoi_apres=1 titre="Répartir les années"
18 ans de données : 50 % pour apprendre, un tiers pour valider.
--- etape but="Apprendre" ---
$18 \times 0{,}5 = 9$ ans.
--- etape but="Valider" ---
$18 \div 3 = 6$ ans.
--- etape but="Tester" ---
Il reste $18 - 9 - 6 = 3$ ans, à la fin.
:::

:::carte ref=K06 kp=QUANT-402.C5:decoupage titre="Trois morceaux de liste"
Deux coupures suffisent.
:::

:::piege ref=K07 kp=QUANT-402.C5:decoupage confiance=oui titre="Encore un petit essai"
Compte combien de fois tu as ouvert le test.
--- apres ---
Pourquoi as-tu recommencé ? Parce que le résultat te déplaisait. À cet instant, le test a cessé d'en être un.
:::

:::recap refs=P1,K08/1 kp=QUANT-402.C5:decoupage titre="Durées et dates"
:::

## Ce qui se perd {#S3}

:::predire ref=K09 kp=QUANT-402.C5:ecart titre="Le meilleur des cent"
Aucun des cent n'a de valeur. Un seul est en tête.
--- apres ---
On garde le plus chanceux, et la chance ne se garde pas.
:::

:::estompe ref=K12 kp=QUANT-402.C5:ecart montrer=0 titre="Le vrai, et la chance"
**L'idée** : un gain affiché = un vrai gain + de la chance.
--- etape but="Pendant l'apprentissage" ---
Additionne.
--- etape but="Pendant le test" ---
La chance a changé de signe.
--- etape but="La part de chance" ---
Compare-la au gain affiché.
:::

:::carte ref=K10/1 kp=QUANT-402.C5:ecart lire=def-ecart titre="Mesurer la perte"
Le hors échantillon, rapporté à l'apprentissage.
:::

:::manipuler ref=K31 kp=QUANT-402.C5:ecart modele=fonction famille=trinome a=-0.25 b=2 c=1 x=0 x_min=0 x_max=10 x_pas=1 y_min=-5 y_max=7 nom_x="paramètres" nom_y="gain hors éch." unite_y=% sans=formule,racines,delta,sommet titre="Trop simple, ou trop compliqué ?"
Ajoute des paramètres un par un.
:::

:::carte ref=K11 kp=QUANT-402.C5:ecart titre="Choisir ici, mesurer là"
Deux listes, un seul choix.
:::

:::piege ref=K13 kp=QUANT-402.C5:ecart confiance=oui titre="De 15 % à 6 %"
Compare 6 % à quoi ?
--- apres ---
Fallait-il attendre 15 % ? Non : ce nombre contenait de la chance. La vraie question est de savoir si 6 % se distingue de zéro.
:::

:::recap refs=P2,K14/1 kp=QUANT-402.C5:ecart titre="Prévoir la baisse"
:::

## Avancer pas à pas {#S4}

:::predire ref=K15 kp=QUANT-402.C5:avancer titre="Comme un vrai gérant"
Chaque 1er janvier, que sais-tu ?
--- apres ---
C'est le **walk-forward**, ou validation glissante : régler, mesurer, avancer, recommencer.
:::

:::carte ref=K16/1 kp=QUANT-402.C5:avancer figure=glisser lire=def-avancer titre="Compter les étapes"
Retire d'abord la première fenêtre d'apprentissage.
:::

:::estompe ref=K18 kp=QUANT-402.C5:avancer montrer=0 titre="Douze ans, pas à pas"
**L'idée** : chaque test commence où le précédent finit.
--- etape but="Le premier test" ---
Après quatre années pleines.
--- etape but="Le nombre de fenêtres" ---
Avance de deux ans en deux ans.
--- etape but="Le total mesuré" ---
Additionne les tests.
:::

:::carte ref=K17 kp=QUANT-402.C5:avancer titre="Fabriquer les fenêtres"
De combien faut-il avancer ?
:::

:::piege ref=K19 kp=QUANT-402.C5:avancer confiance=oui titre="La fenêtre idéale"
Trente longueurs essayées, une seule publiée.
--- apres ---
Qu'as-tu optimisé, en fait ? Le test lui-même. Présente plutôt le résultat de **toutes** les longueurs.
:::

:::recap refs=P3,K20/1 kp=QUANT-402.C5:avancer titre="Étapes et gain total"
:::

## Couper pour de vrai {#S5}

:::predire ref=K21 kp=QUANT-402.C5:chevauchement titre="Le 31 mars"
Le signal regarde vingt jours en avant.
--- apres ---
Une coupure nette dans le calendrier ne suffit pas : l'horizon du signal la traverse.
:::

:::carte ref=K22/1 kp=QUANT-402.C5:chevauchement lire=met-purge titre="La purge"
Retire les jours qui regardent de l'autre côté.
:::

:::carte ref=K23 kp=QUANT-402.C5:chevauchement titre="Purger en Python"
Le résultat du jour `j` arrive plus tard.
:::

:::carte ref=K25/1 kp=QUANT-402.C5:chevauchement titre="Purge et embargo"
Un espace avant, un espace après.
:::

:::piege ref=K24 kp=QUANT-402.C5:chevauchement confiance=oui titre="Mélanger les jours"
Cherche les voisins d'un jour de test.
--- apres ---
Que sais-tu du mardi, si tu as appris le lundi et le mercredi ? Presque tout. On coupe donc par blocs, dans l'ordre du temps.
:::

:::recap refs=P4,K25/2 kp=QUANT-402.C5:chevauchement titre="Les jours perdus"
:::

## Comme un quant {#S6}

:::carte ref=K26 kp=QUANT-402.C5:chevauchement titre="Une moyenne de trop"
La coupure est propre. Et avant la coupure ?
:::

:::carte ref=K27 kp=QUANT-402.C5:avancer titre="Glisser ou grandir"
Calcule le début de chaque fenêtre.
:::

:::carte ref=K28 kp=QUANT-402.C5:avancer titre="Le walk-forward complet"
Chaque année : un choix, puis un gain.
:::

:::carte ref=K29 kp=QUANT-402.C5:decoupage titre="Cinq équipes, un seul test"
Qui a choisi, et avec quoi ?
:::

:::carte ref=K30/1 kp=QUANT-402.C5:ecart titre="Le test pourra-t-il conclure ?"
Calcule-le **avant** de l'ouvrir.
:::

:::recap refs=K14/2,K10/2 kp=QUANT-402.C5:ecart titre="Deux derniers contrôles"
:::
