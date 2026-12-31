## Huit cartes sur la table {#S1}

:::mission ref=K01 kp=IA-504.C2:amdahl retour=S2 titre="Huit cartes sur la table"
Le client attend une date. Tu dois l'écrire ce soir.
--- apres ---
**Une durée partagée a deux morceaux** : ce qui se divise, et ce qui reste entier. Avant de promettre une date, on chronomètre le second. C'est lui qui fixe le plafond.
:::

:::predire ref=K02 kp=IA-504.C2:donnees titre="Huit paquets de copies"
Une seule moyenne à afficher, pour tout le monde.
--- apres ---
**On échange des résumés, pas les données.** Un gradient de lot est aussi une moyenne sur des exemples. Des cartes peuvent donc se partager les exemples, puis réunir leurs résultats.
:::

## La part qui ne se partage pas {#S2}

:::exemple ref=K03/3 kp=IA-504.C2:amdahl pourquoi_apres=1 titre="Deux morceaux de durée"
50 h sur une carte, dont 10 h fixes. Dix cartes.
--- etape but="Ce qui se partage" ---
$50 - 10 = 40$ h. À dix : $40 / 10 = 4$ h.
--- etape but="La durée" ---
$10 + 4 = 14$ h. Les heures fixes étaient un cinquième du calcul. Elles en sont maintenant plus des deux tiers.
:::

:::carte ref=K04 kp=IA-504.C2:amdahl titre="Un budget sans limite"
On te donne toutes les cartes que tu demandes.
:::

:::carte ref=K06 kp=IA-504.C2:amdahl lire=def-accel titre="L'accélération, en code"
Une durée avant, une durée après.
:::

:::manipuler modele=fonction famille=affine ref=K05 kp=IA-504.C2:amdahl titre="Tenir la promesse" m=0.875 p=10 x=4 x_min=0 x_max=80 x_pas=1 y_min=0 y_max=80 nom_x="heures fixes" nom_y="durée à huit (h)" niveau=24 sans=formule,racines masquer=antecedent
Ajoute des heures fixes. Où la promesse casse-t-elle ?
--- apres ---
**La part fixe se négocie avant les cartes.** Ici, chaque heure fixe rendue partageable fait gagner 0,875 h, sans acheter de carte.
:::

:::estompe ref=K07 kp=IA-504.C2:amdahl montrer=0 titre="Le plafond, démontré"
**L'idée** : la durée reste au-dessus de la part fixe.
--- etape but="La durée" ---
Une part entière, une part divisée.
--- etape but="La comparaison" ---
Qu'ajoute-t-on à $s$ ?
--- etape but="L'inverse" ---
Une durée plus grande, une vitesse plus petite.
--- etape but="Un nombre" ---
5 % du calcul ne se partage pas.
:::

:::piege ref=K08 kp=IA-504.C2:amdahl confiance=oui titre="« Partagé à 99 % »"
L'expert montre une salle pleine de machines.
--- apres ---
Quand ce plafond ne vaut-il plus ? **Quand le travail grandit avec les cartes.** Il suppose un calcul de taille fixe. Demande donc : même travail, ou travail plus gros ?
:::

:::recap refs=P1,K03/1 kp=IA-504.C2:amdahl titre="La part fixe"
:::

## Partager les exemples {#S3}

:::carte ref=K09 kp=IA-504.C2:donnees titre="Huit copies, huit avis"
Les huit cartes viennent de finir leur calcul.
:::

:::carte ref=K13 kp=IA-504.C2:donnees titre="Un pas, à plusieurs"
Un seul de ces gestes passe par le réseau.
:::

:::carte ref=K11 kp=IA-504.C2:donnees lire=prop-moyenne titre="Réunir des paquets inégaux"
Une carte a reçu deux exemples, l'autre un seul.
:::

:::carte ref=K16 kp=IA-504.C2:donnees titre="Le tour de l'anneau"
Chaque carte ne parle qu'à sa voisine.
:::

:::exemple ref=K10/3 kp=IA-504.C2:donnees pourquoi_apres=1 titre="Le prix d'une moyenne"
10 milliards de poids. Un lien de 100 Go/s.
--- etape but="La taille du gradient" ---
$10 \times 4 = 40$ Go.
--- etape but="L'échange" ---
$2 \times 40 / 100 = 0{,}8$ s, à chaque pas. Si le calcul dure 8 s, c'est peu. S'il dure 0,8 s, la moitié du temps y passe.
:::

:::estompe ref=K12 kp=IA-504.C2:donnees montrer=0 titre="Huit cartes, combien de fois plus ?"
**L'idée** : compter des exemples par seconde.
--- etape but="La durée d'un pas" ---
Le calcul, puis l'échange.
--- etape but="Le débit" ---
Tous les exemples lus, sur un pas entier.
--- etape but="La comparaison" ---
Une carte seule n'échange rien.
:::

:::carte ref=K14 kp=IA-504.C2:donnees titre="Trop gros"
Le programme s'arrête : mémoire pleine.
:::

:::piege ref=K15 kp=IA-504.C2:donnees confiance=oui titre="« Huit fois plus d'exemples »"
Le débit affiché a bien été multiplié par huit.
--- apres ---
Quelle mesure demander ? **Le temps pour atteindre la même qualité.** Un débit dit à quelle vitesse on lit, pas à quelle vitesse on apprend.
:::

:::recap refs=P2,K10/1 kp=IA-504.C2:donnees titre="Partager les exemples"
:::

## Couper chaque matrice {#S4}

:::exemple ref=K17/3 kp=IA-504.C2:matrices pourquoi_apres=1 titre="Un huitième chacun"
24 milliards de poids, 4 octets chacun, 8 cartes.
--- etape but="Le modèle entier" ---
$24 \times 4 = 96$ Go.
--- etape but="Une carte" ---
$96 / 8 = 12$ Go. Avec des copies, chaque carte aurait porté 96 Go. Ici, aucune ne peut calculer seule : il faut se parler à chaque couche.
:::

:::estompe ref=K18 kp=IA-504.C2:matrices montrer=0 titre="Une matrice, deux découpages"
**L'idée** : qui détient quoi décide de l'échange.
--- etape but="Par colonnes" ---
A calcule une sortie entière.
--- etape but="Par lignes" ---
A calcule un bout de chaque sortie.
--- etape but="Réunir" ---
Que manque-t-il à chaque carte ?
:::

:::carte ref=K19 kp=IA-504.C2:matrices lire=def-matrices titre="Deux cartes, une sortie"
Les deux moitiés sont calculées. Reste à les réunir.
:::

:::carte ref=K20 kp=IA-504.C2:matrices titre="Se parler à chaque couche"
Un échange est court. Combien y en a-t-il ?
:::

:::carte ref=K22 kp=IA-504.C2:matrices titre="Combien de cartes, de tête ?"
Dix secondes, sans calculatrice.
:::

:::piege ref=K21 kp=IA-504.C2:matrices confiance=oui titre="Rapide dedans, lent dehors"
Le plan de la salle est sur la table.
--- apres ---
Qu'est-ce qui passe bien sur le réseau lent ? **Un échange rare et groupé.** La moyenne des gradients, une fois par pas, en est un exemple.
:::

:::recap refs=P3,K17/1 kp=IA-504.C2:matrices titre="Couper les matrices"
:::

## Couper la suite des couches {#S5}

:::exemple ref=K23/3 kp=IA-504.C2:chaine pourquoi_apres=1 titre="Trois postes, dix passages"
3 cartes, 10 petits lots, 1 s par poste.
--- etape but="Le premier" ---
Il traverse trois cartes : il sort à 3 s.
--- etape but="Les suivants" ---
Un par seconde, neuf fois : $3 + 9 = 12$ s. Chaque carte travaille 10 s et attend 2 s, au début ou à la fin.
:::

:::estompe ref=K24 kp=IA-504.C2:chaine montrer=0 titre="Étaler l'attente"
**L'idée** : l'attente est fixe, le travail grandit.
--- etape but="La durée" ---
Le premier, puis les autres.
--- etape but="La part utile" ---
Combien de secondes une carte travaille-t-elle ?
--- etape but="L'objectif" ---
L'attente, elle, ne change pas.
:::

:::carte ref=K25 kp=IA-504.C2:chaine lire=def-chaine titre="La chaîne, en code"
Un poste traîne. Que font les autres ?
:::

:::classer ref=K26 kp=IA-504.C2:chaine titre="Trois découpages"
Trois équipes te demandent conseil.
:::

:::recap refs=P4,K23/1 kp=IA-504.C2:chaine titre="La chaîne"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-504.C2:amdahl titre="« Seulement 5 % »"
Il a signé la facture des nouvelles cartes.
--- apres ---
Ajoute un chiffre : **« Si 10 % du calcul est fixe, je resterai sous dix fois, même avec mille cartes. »** Un plafond chiffré évite un achat inutile.
:::

:::predire ref=K28 kp=IA-504.C2:donnees titre="« Et pourquoi pas les poids ? »"
Elle dessine huit copies au tableau.
--- apres ---
Donne aussi la nuance : **moyenner les poids de temps en temps réduit les échanges.** Ce n'est plus le même calcul. On doit donc mesurer la qualité obtenue.
:::

:::carte ref=K29 kp=IA-504.C2:matrices titre="« Il ne tient pas »"
Ta réponse doit contenir une condition.
:::

:::carte ref=K30 kp=IA-504.C2:chaine titre="« Vos cartes dorment »"
Le graphique d'activité est plein de trous.
:::

:::recap refs=K10/2,K23/2 kp=IA-504.C2:donnees titre="Avant de partir"
:::
