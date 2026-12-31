## Une machine qui attend {#S1}

:::mission ref=K01 kp=IA-504.C1:temps retour=S2 titre="Deux offres, un budget"
Ton service écrit trop lentement. Le vendeur pose deux devis sur la table.
--- apres ---
**Accélérer ce qui n'est pas la limite ne change rien.** On calcule la durée de chaque partie, on repère la plus longue, et on paie pour celle-là. Ensuite, on recommence : la limite a pu changer de place.
:::

:::predire ref=K02 kp=IA-504.C1:remede titre="La crêperie"
La file s'allonge devant la porte. Le cuisinier regarde sa montre.
--- apres ---
**Un trajet coûte cher : il faut s'en servir plusieurs fois.** Dans un ordinateur, le trajet va de la mémoire aux calculateurs. Servir plusieurs personnes avec les mêmes poids, c'est faire plusieurs crêpes avec un sac.
:::

## Lire et calculer {#S2}

:::exemple ref=K03/3 kp=IA-504.C1:temps pourquoi_apres=1 titre="Deux durées, une seule compte"
**Gop** : un milliard d'opérations, additions ou multiplications. **Go** : un milliard d'octets. Ici, 500 Gop et 40 Go.
--- etape but="Le calcul" ---
$500 / 2\,000 = 0{,}25$ s.
--- etape but="La lecture" ---
$40 / 50 = 0{,}8$ s. Elle finit la dernière : l'ensemble dure 0,8 s.
:::

:::carte ref=K05 kp=IA-504.C1:temps lire=def-durees titre="La durée, en code"
Quatre nombres entrent. Un seul sort.
:::

:::carte ref=K04 kp=IA-504.C1:temps titre="Deux compteurs"
Ils regardent la même carte de calcul, au même moment.
:::

:::estompe ref=K06 kp=IA-504.C1:temps montrer=0 titre="Un jeton, de bout en bout"
**L'idée** : on compte, on divise, on compare.
--- etape but="Les octets" ---
Chaque poids voyage une fois.
--- etape but="La lecture" ---
Des Go, divisés par des Go par seconde.
--- etape but="Le calcul" ---
Deux opérations par poids.
--- etape but="La part utile" ---
Le petit temps, sur le grand.
:::

:::carte ref=K07 kp=IA-504.C1:temps titre="Sans calculatrice"
On te demande un ordre de grandeur, tout de suite.
:::

:::piege ref=K08 kp=IA-504.C1:temps confiance=oui titre="« Donc 10 ms »"
La règle était pourtant bien apprise.
--- apres ---
De combien se trompe-t-on, au pire ? **D'un facteur deux.** La somme de deux durées ne dépasse pas deux fois la plus longue. La règle reste donc bonne pour un ordre de grandeur.
:::

:::recap refs=P1,K03/1 kp=IA-504.C1:temps titre="Les deux durées"
:::

## Des opérations par octet {#S3}

:::predire ref=K09 kp=IA-504.C1:intensite titre="Qui attend le plus ?"
Deux programmes, lancés l'un après l'autre.
--- apres ---
**L'intensité arithmétique** est le nombre d'opérations faites par octet lu ou écrit en mémoire. Elle décrit le calcul, pas la machine.
:::

:::exemple ref=K10/3 kp=IA-504.C1:intensite pourquoi_apres=1 titre="Le seuil d'une machine"
4 500 Gop/s d'un côté, 300 Go/s de l'autre.
--- etape but="Le seuil" ---
$4\,500 / 300 = 15$ opérations par octet.
--- etape but="S'en servir" ---
Un calcul à 5 opérations par octet attend la mémoire. Un calcul à 60 la fait attendre. On compare deux nombres, sans connaître la durée.
:::

:::carte ref=K14 kp=IA-504.C1:intensite titre="Trouve la limite"
Trois calculs passent sur la même machine.
:::

:::carte ref=K11 kp=IA-504.C1:intensite titre="L'enquête"
Tout le monde a déjà une idée de la panne. Toi, tu comptes.
:::

:::estompe ref=K13 kp=IA-504.C1:intensite montrer=0 titre="Jusqu'où monte l'intensité ?"
**L'idée** : on compte avec des nombres, puis avec des lettres.
--- etape but="Les opérations" ---
Chaque poids sert une fois par liste.
--- etape but="Les octets" ---
Le tableau, puis les listes, à l'aller et au retour.
--- etape but="Le rapport" ---
Cherche ce qui est commun au haut et au bas.
--- etape but="La limite" ---
En bas, quel terme finit par l'emporter ?
:::

:::carte ref=K12 kp=IA-504.C1:intensite lire=prop-lot titre="L'intensité, en code"
Une ligne manque : ce qui passe par la mémoire.
:::

:::piege ref=K15 kp=IA-504.C1:intensite confiance=oui titre="« Q finira avant »"
Les calculateurs de Q ne s'arrêtent presque pas.
--- apres ---
Prends 1 000 Gop/s et 100 Go/s. **P finit en 1 s, Q en 5 s.** L'intensité dit ce qui limite. Elle ne dit pas si les opérations sont utiles.
:::

:::recap refs=P2,K10/1 kp=IA-504.C1:intensite titre="L'intensité"
:::

## Le modèle du toit {#S4}

:::manipuler modele=fonction famille=affine ref=K17 kp=IA-504.C1:toit titre="Monter jusqu'au pic" m=0.5 p=0 x=5 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=20 nom_x="opérations par octet" nom_y="milliers de Gop/s" niveau=12 sans=formule,racines masquer=antecedent
Augmente l'intensité. La droite montre ce que la mémoire permet.
--- apres ---
**Au-delà du pic, la droite ne compte plus** : les calculateurs plafonnent. Une pente, puis un plafond plat : on appelle ce dessin le **modèle du toit**.
:::

:::exemple ref=K16/3 kp=IA-504.C1:toit pourquoi_apres=1 titre="Quelle part du pic ?"
Pic : 2 000 Gop/s. Mémoire : 100 Go/s. Intensité : 8.
--- etape but="Ce que la mémoire permet" ---
$8 \times 100 = 800$ Gop/s, sous le pic.
--- etape but="La part" ---
$800 / 2\,000 = 40\,\%$. À cette intensité, aucune réécriture ne fera mieux.
:::

:::carte ref=K19 kp=IA-504.C1:toit lire=def-toit titre="Le toit, en code"
Une pente et un plafond, en une ligne.
:::

:::carte ref=K18 kp=IA-504.C1:toit titre="900 sur 6 000"
Le chef de projet trouve cela décevant.
:::

:::carte ref=K20 kp=IA-504.C1:toit titre="À l'envers"
On a perdu la description du calcul. Il reste les mesures.
:::

:::piege ref=K21 kp=IA-504.C1:toit confiance=oui titre="« 40, donc tranquille »"
Le compte des opérations est juste. La machine, elle, rame.
--- apres ---
Comment s'en apercevoir ? **On mesure les octets qui voyagent vraiment**, au lieu de les compter sur le papier. On peut aussi découper le calcul en blocs assez petits pour tenir près des calculateurs.
:::

:::recap refs=P3,K16/1 kp=IA-504.C1:toit titre="Le toit"
:::

## Le changement qui aide {#S5}

:::exemple ref=K22/3 kp=IA-504.C1:remede pourquoi_apres=1 titre="Remplir l'attente"
Lecture : 20 ms pour tout le lot. Calcul : 0,4 ms par personne.
--- etape but="Le lot d'équilibre" ---
$20 / 0{,}4 = 50$ personnes.
--- etape but="Ce que cela change" ---
Jusqu'à 50, le pas dure 20 ms et chaque personne de plus est servie sans l'allonger. On néglige ici les données propres à chacune.
:::

:::classer ref=K23 kp=IA-504.C1:remede titre="Trois changements"
Trois collègues, trois idées, un seul chronomètre.
:::

:::carte ref=K24 kp=IA-504.C1:remede titre="Le débit d'un lot"
Une personne, huit, puis vingt. Le total grimpe-t-il sans fin ?
:::

:::carte ref=K25 kp=IA-504.C1:remede titre="L'un après l'autre"
Un vieux programme, qui ne sait faire qu'une chose à la fois.
:::

:::piege ref=K26 kp=IA-504.C1:remede confiance=oui titre="« Sans perte mesurée »"
L'article circule dans l'équipe depuis ce matin.
--- apres ---
Que vaut « sans perte mesurée » pour toi ? **Cela porte sur leurs modèles et leurs tests.** Refais deux mesures sur les tiens : la qualité des réponses, et la durée d'un pas.
:::

:::recap refs=P4,K22/1 kp=IA-504.C1:remede titre="Le bon changement"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-504.C1:temps titre="« Pourquoi pas plus vite ? »"
Elle a payé la carte, et elle attend une réponse.
--- apres ---
Raisonne ainsi : quelles sont les deux durées, laquelle a changé ? Puis dis-le : **« On a accéléré le calcul, mais c'est la lecture qu'on attend. Je regarderais d'abord le débit de mémoire. »**
:::

:::predire ref=K28 kp=IA-504.C1:intensite titre="« Pourquoi l'entraînement ? »"
Il compare deux courbes d'occupation, très différentes.
--- apres ---
Pars du rapport, opérations sur octets, et cherche lequel des deux change. Puis dis-le : **« Les poids sont lus pour beaucoup de jetons à la fois. L'intensité monte, donc les calculateurs attendent moins. »**
:::

:::carte ref=K29 kp=IA-504.C1:toit titre="« Mal écrit, non ? »"
Un seul chiffre au tableau, et déjà un verdict.
:::

:::carte ref=K30 kp=IA-504.C1:remede titre="« Je paie une seule chose »"
Le directeur a dix minutes, et un stylo pour signer.
:::

:::recap refs=K10/2,K16/2 kp=IA-504.C1:toit titre="Avant de partir"
:::
