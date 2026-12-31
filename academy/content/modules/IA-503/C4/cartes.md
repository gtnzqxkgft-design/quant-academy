## Un seul budget {#S1}

:::mission ref=K01 kp=IA-503.C4:budget retour=S3 titre="Le grand ou le petit ?"
Le calcul est payé. Il reste à choisir ce qu'on en fait.
--- apres ---
**Un budget de calcul se partage entre la taille et les textes.** Gopher, le grand, avait la place mais peu de lecture. Chinchilla, le petit, a gagné avec un partage différent. Le bon partage se cherche en petit, avant de dépenser en grand.
:::

:::predire ref=K02 kp=IA-503.C4:droite titre="Un axe qui multiplie"
Un graphique, et des graduations étranges.
--- apres ---
**Sur une échelle logarithmique, une même distance veut dire un même facteur.** On y fait tenir un modèle d'un million de paramètres et un autre de cent milliards.
:::

## Une droite qui cache une puissance {#S2}

:::exemple ref=K03/3 kp=IA-503.C4:droite pourquoi_apres=1 titre="Compter des crans"
La taille va de $10^6$ à $10^{10}$, l'erreur de $10^3$ à $10^2$.
--- etape but="Les crans de chaque axe" ---
4 crans vers la droite, 1 cran vers le bas.
--- etape but="La pente" ---
$-1 / 4 = -0{,}25$. Dix mille fois plus de paramètres, pour une erreur divisée par dix.
:::

:::carte ref=K04 kp=IA-503.C4:droite titre="Deux points de GPT-3"
Deux lignes d'un tableau, publiées en 2020. Le coût, pas la qualité.
:::

:::manipuler ref=K05 kp=IA-503.C4:droite modele=fonction famille=exponentielle u0=80 taux=-0.5 x=1 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=80 niveau=10 nom_x="quadruplements" nom_y="erreur" sans=formule masquer=antecedent titre="Quadrupler, encore"
Avance d'un quadruplement à la fois. Quand touches-tu la ligne ?
--- apres ---
**Chaque baisse coûte plus cher que la précédente.** L'erreur perd 40, puis 20, puis 10. La taille, elle, quadruple à chaque fois.
:::

:::carte ref=K07 kp=IA-503.C4:droite lire=def-puissance titre="Cent fois plus grand"
La facture est claire. Le gain, moins.
:::

:::carte ref=K06 kp=IA-503.C4:droite titre="La pente, en code"
Deux points suffisent à ta fonction.
:::

:::piege ref=K08 kp=IA-503.C4:droite confiance=oui titre="« Dix milliards de plus »"
Il pose sa règle sur l'écran.
--- apres ---
Comment éviter l'erreur ? **Lis d'abord les graduations, ensuite la forme.** La même loi, tracée sur des axes ordinaires, est une courbe qui s'aplatit.
:::

:::recap refs=P1,K03/1 kp=IA-503.C4:droite titre="La droite"
:::

## Un budget, deux dépenses {#S3}

:::carte ref=K09 kp=IA-503.C4:budget titre="Le travail d'un paramètre"
Trois nombres publiés en cachent un quatrième.
:::

:::exemple ref=K10/3 kp=IA-503.C4:budget pourquoi_apres=1 titre="Estimer une facture"
10 milliards de paramètres, 300 milliards de jetons.
--- etape but="Le produit" ---
$10 \times 300 = 3\,000$ milliards de milliards de couples paramètre-jeton.
--- etape but="Les opérations" ---
$6 \times 3\,000 = 18\,000$, soit $1{,}8 \times 10^{22}$ opérations. Doubler la taille ou doubler les textes coûte pareil.
:::

:::estompe ref=K11 kp=IA-503.C4:budget montrer=0 titre="Gopher contre Chinchilla"
**L'idée** : un produit donne le budget, un rapport donne le partage.
--- etape but="Le partage du grand" ---
Des jetons, divisés par des paramètres.
--- etape but="Le partage du petit" ---
Le même rapport.
--- etape but="Les deux budgets" ---
Cette fois, des produits.
:::

:::carte ref=K12 kp=IA-503.C4:budget lire=def-budget titre="Du budget à la taille"
On connaît la somme à dépenser et le partage voulu.
:::

:::carte ref=K13 kp=IA-503.C4:budget titre="Sans calculatrice"
La réunion commence. On te demande un ordre de grandeur.
:::

:::piege ref=K14 kp=IA-503.C4:budget confiance=oui titre="« Quatre fois moins cher »"
L'argument tient en une ligne.
--- apres ---
Où est l'économie, alors ? **À l'usage.** Chaque jeton servi fait travailler 70 milliards de paramètres, au lieu de 280.
:::

:::recap refs=P2,K10/1 kp=IA-503.C4:budget titre="Le budget"
:::

## Le meilleur partage {#S4}

:::predire ref=K15 kp=IA-503.C4:optimum titre="Deux causes d'erreur"
Tu tires la couverture d'un côté.
--- apres ---
**Il existe donc un milieu.** Il reste aussi un **plancher** : même un modèle immense, qui aurait lu énormément, ne devine pas chaque mot. On étudie l'écart à ce plancher.
:::

:::exemple ref=K16/3 kp=IA-503.C4:optimum pourquoi_apres=1 titre="Une loi jouet"
N = 16 et D = 256, en milliards.
--- etape but="Chaque part" ---
Taille : $1/4 = 0{,}25$. Textes : $4/16 = 0{,}25$.
--- etape but="L'écart" ---
$0{,}25 + 0{,}25 = 0{,}5$. Aucune part ne domine : agrandir seulement le modèle, ou lire seulement plus, laisserait l'autre part intacte.
:::

:::estompe ref=K17 kp=IA-503.C4:optimum montrer=0 titre="Démontrer le partage"
**L'idée** : si un produit est fixe, sa somme a un minimum.
--- etape but="Ce qui ne bouge pas" ---
Multiplie les deux fractions.
--- etape but="Le minimum" ---
Un carré n'est pas négatif.
--- etape but="Le rapport" ---
Isole la racine de D, puis élève au carré.
--- etape but="Le partage" ---
Remplace D par son expression selon N.
:::

:::carte ref=K18 kp=IA-503.C4:optimum lire=prop-partage titre="Laisser chercher"
Le programme ne connaît pas ta démonstration.
:::

:::piege ref=K19 kp=IA-503.C4:optimum confiance=oui titre="« Tout dans la taille »"
Quatre fois plus de machines arrivent lundi.
--- apres ---
De combien se trompe-t-on ? Pars de N = 4 et D = 64. **Tout d'un seul côté : écart de 0,75. Partagé : environ 0,71.** Près du meilleur point, une petite erreur de partage coûte peu.
:::

:::recap refs=P3,K16/1 kp=IA-503.C4:optimum titre="Le partage"
:::

## Quand la règle casse {#S5}

:::predire ref=K20 kp=IA-503.C4:limites titre="Au-delà des mesures"
La règle dépasse du papier.
--- apres ---
**Extrapoler, c'est prolonger une loi hors de ce qu'on a mesuré.** On y est obligé : le grand modèle ne s'entraîne souvent qu'une fois. Il faut donc savoir ce qui peut casser.
:::

:::estompe ref=K21 kp=IA-503.C4:limites montrer=0 titre="Une prévision impossible"
**L'idée** : prolonger la droite, puis la comparer à la vraie loi.
--- etape but="Le facteur" ---
L'arrivée, divisée par le départ.
--- etape but="La prévision" ---
Compte les quadruplements restants.
--- etape but="La réalité" ---
Reprends la loi de l'énoncé.
:::

:::carte ref=K22 kp=IA-503.C4:limites titre="La droite s'aplatit"
De près, elle semblait droite.
:::

:::exemple ref=K23/3 kp=IA-503.C4:limites pourquoi_apres=1 titre="Payer avant, ou après"
Le grand : 900, puis 9 par milliard servi. Le petit : 1 500, puis 4.
--- etape but="Le surcoût et l'économie" ---
Surcoût : $1\,500 - 900 = 600$. Économie : $9 - 4 = 5$ par milliard.
--- etape but="Le point d'égalité" ---
$600 / 5 = 120$ milliards de jetons servis. Au-delà, le petit revient moins cher, malgré son entraînement plus long.
:::

:::carte ref=K24 kp=IA-503.C4:limites titre="Essayer en petit"
Un seul grand essai est payé. Les petits coûtent peu.
:::

:::piege ref=K25 kp=IA-503.C4:limites confiance=oui titre="« Une loi de la nature »"
La phrase est sur la première diapositive.
--- apres ---
Et si l'on dépasse vingt ? Une synthèse de 2025 rapporte que **des modèles de 8 et 70 milliards progressaient encore à 15 000 milliards de jetons.** Pour le plus petit, cela fait 1 875 jetons par paramètre.
:::

:::recap refs=P4,K23/1 kp=IA-503.C4:limites titre="Les limites"
:::

## Comme en entretien {#S6}

:::predire ref=K26 kp=IA-503.C4:droite titre="« Une belle droite »"
Elle tourne ton graphique vers elle.
--- apres ---
Ajoute la plage : **« de tel nombre à tel nombre de paramètres ».** Une loi sans sa plage de mesure est incomplète.
:::

:::carte ref=K27 kp=IA-503.C4:budget titre="« Pourquoi le petit ? »"
Il connaît le résultat. Il veut la raison.
:::

:::predire ref=K28 kp=IA-503.C4:optimum titre="« Et si je double ? »"
Une question rapide, sans papier.
--- apres ---
Vérifie à voix haute : **$1{,}4 \times 1{,}4 \approx 2$.** Un contrôle dit en une seconde vaut mieux qu'une formule récitée.
:::

:::carte ref=K29 kp=IA-503.C4:limites titre="« Des millions de fois »"
Le produit existe déjà. Les clients aussi.
:::

:::carte ref=K30 kp=IA-503.C4:limites titre="« Quatre crans plus loin »"
L'article est sur la table, page des prévisions.
:::

:::recap refs=K03/2,K23/2 kp=IA-503.C4:limites titre="Avant de partir"
:::
