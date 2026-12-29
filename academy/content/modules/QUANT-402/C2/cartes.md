## Vingt ans de gagnantes {#S1}

:::mission ref=K01 kp=QUANT-402.C2:survivant retour=S6 titre="Les 40 plus grandes"
Demande-toi quand la liste a été écrite.
--- apres ---
Une liste écrite aujourd'hui connaît déjà les gagnantes. Un test honnête part de la liste de l'époque, disparues comprises.
:::

:::predire ref=K02 kp=QUANT-402.C2:fouille titre="Un génie du lancer"
Une foule, et une pièce chacun.
--- apres ---
Avec assez de monde, un exploit au hasard devient presque certain.
:::

## La fuite du futur {#S2}

:::classer ref=K03 kp=QUANT-402.C2:anticipation titre="Le savais-tu ce jour-là ?"
Place-toi à la date de la décision.
:::

:::carte ref=K04 kp=QUANT-402.C2:anticipation lire=def-fuite titre="Une moyenne honnête"
La moyenne doit grandir avec le temps.
:::

:::exemple ref=K05/1 kp=QUANT-402.C2:anticipation pourquoi_apres=1 titre="Celui qui sait tout"
L'action fait $+2$ %, $-4$ %, $+3$ %.
--- etape but="Ce que fait l'action" ---
$2 - 4 + 3 = 1$ %.
--- etape but="Ce que fait le tricheur" ---
Il vend avant la baisse : $2 + 4 + 3 = 9$ %.
:::

:::estompe ref=K06 kp=QUANT-402.C2:anticipation montrer=0 titre="Du hasard à 125 %"
**L'idée** : une fuite gagne même quand il n'y a rien à gagner.
--- etape but="L'action seule" ---
Fais la moyenne de $+1$ et $-1$.
--- etape but="Le tricheur, par jour" ---
Il agit un jour sur deux.
--- etape but="Le tricheur, par an" ---
Multiplie par 250 jours.
:::

:::piege ref=K07 kp=QUANT-402.C2:anticipation confiance=oui titre="Le seuil bien réglé"
Le signal est honnête. Et le réglage ?
--- apres ---
D'où vient ton 3 % ? Un paramètre choisi sur toute la période a lu toute la période. Le chapitre 5 montre comment faire.
:::

:::recap refs=P1,K08/1 kp=QUANT-402.C2:anticipation titre="Le prix d'une tricherie"
:::

## Les disparus {#S3}

:::predire ref=K09 kp=QUANT-402.C2:survivant titre="Effacer les perdants"
Pense à une classe dont on retire les plus mauvaises notes.
--- apres ---
C'est le **biais du survivant** : on mesure ceux qui restent, et on croit mesurer tout le monde.
:::

:::carte ref=K10/1 kp=QUANT-402.C2:survivant titre="Remettre les fermés"
Deux groupes, deux tailles.
:::

:::estompe ref=K11 kp=QUANT-402.C2:survivant montrer=0 titre="Cinq entreprises, dix ans"
**L'idée** : la même somme, avec et sans les faillites.
--- etape but="Les survivantes" ---
La moyenne de trois gains.
--- etape but="Toutes les cinq" ---
Compte ce que tu possèdes vraiment.
--- etape but="L'erreur" ---
Compare.
:::

:::carte ref=K12 kp=QUANT-402.C2:survivant lire=def-survivant titre="La liste du jour"
Un univers change avec le temps.
:::

:::piege ref=K13 kp=QUANT-402.C2:survivant confiance=oui titre="Dix actions familières"
Aucune des dix n'a fait faillite.
--- apres ---
Pourquoi celles-là te viennent-elles à l'esprit ? On ne pense presque jamais à une entreprise disparue.
:::

:::recap refs=P2,K14/1 kp=QUANT-402.C2:survivant titre="Ce qui manque à la base"
:::

## La fouille {#S4}

:::predire ref=K15 kp=QUANT-402.C2:fouille titre="Vingt billets de loterie"
Chaque stratégie est un billet à 5 %.
--- apres ---
On calcule la chance que **toutes** échouent, puis on prend le contraire.
:::

:::carte ref=K16/1 kp=QUANT-402.C2:fouille lire=prop-essais titre="Le contraire est plus simple"
Une puissance, puis une soustraction.
:::

:::manipuler ref=K19 kp=QUANT-402.C2:fouille modele=limite u="0.95^n" limite=0 epsilon=0.2 epsilon_crans=0.05,0.1,0.2 rang=1 rang_min=1 rang_max=80 rang_pas=1 n_max=90 y_min=-0.3 y_max=1.1 titre="Quand le hasard gagne presque toujours"
Règle la marge sur 0,05, puis avance dans les essais.
:::

:::estompe ref=K18 kp=QUANT-402.C2:fouille montrer=0 titre="Cinquante signaux vides"
**L'idée** : comparer ton meilleur résultat à celui du hasard.
--- etape but="Le nombre attendu" ---
2 % de 50.
--- etape but="La chance d'en voir un" ---
Passe par le contraire.
--- etape but="Le seuil corrigé" ---
Divise par le nombre d'essais.
:::

:::piege ref=K17 kp=QUANT-402.C2:fouille confiance=oui titre="Une p-valeur de 2 %"
Compte les essais avant de conclure.
--- apres ---
Que vaut le meilleur de cinquante ? Il faut le comparer au meilleur de cinquante hasards, pas à un hasard seul.
:::

:::recap refs=P3,K16/2 kp=QUANT-402.C2:fouille titre="Trente essais de plus"
:::

## Les données de l'époque {#S5}

:::predire ref=K20 kp=QUANT-402.C2:donnees titre="De 1 000 à 100 €"
Un gâteau coupé en dix parts.
--- apres ---
Il faut **ajuster** l'historique : divisions de titres, et dividendes si l'on veut le rendement total.
:::

:::carte ref=K21/1 kp=QUANT-402.C2:donnees lire=met-ajuster titre="Réécrire les vieux cours"
Tous les cours d'avant la division changent.
:::

:::carte ref=K23 kp=QUANT-402.C2:donnees titre="L'ajustement en une condition"
Où s'arrêtent les anciens cours ?
:::

:::carte ref=K22/1 kp=QUANT-402.C2:donnees titre="Le dividende compte"
Le cours baisse souvent le jour où il est versé.
:::

:::piege ref=K24 kp=QUANT-402.C2:donnees confiance=oui titre="0,2 % ou 0,6 % ?"
Un chiffre économique est souvent corrigé.
--- apres ---
Quel chiffre avais-tu en avril ? 0,2 %. Un test honnête se trompe comme toi, au même moment.
:::

:::recap refs=P4,K22/2 kp=QUANT-402.C2:donnees titre="Division et dividende"
:::

## Comme un quant {#S6}

:::carte ref=K25/1 kp=QUANT-402.C2:anticipation titre="Le tricheur à découvert"
Il gagne dans les deux sens.
:::

:::carte ref=K29/1 kp=QUANT-402.C2:survivant titre="Deux ans de fermetures"
Les pertes se composent.
:::

:::carte ref=K26 kp=QUANT-402.C2:donnees titre="Ce qui est paru"
Trois mois, deux publications.
:::

:::carte ref=K27/1 kp=QUANT-402.C2:donnees titre="Division, dividende, cours"
Compte d'abord tes titres.
:::

:::carte ref=K28 kp=QUANT-402.C2:fouille titre="Un seul test, vraiment ?"
Qui a trié avant eux ?
:::

:::carte ref=K30 kp=QUANT-402.C2:fouille titre="Le graphique du vendeur"
Une seule question suffit souvent.
:::

:::recap refs=K10/2,K14/2 kp=QUANT-402.C2:survivant titre="Deux derniers contrôles"
:::
