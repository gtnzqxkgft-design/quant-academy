## Un hasard qui obéit {#S1}

:::mission ref=K01 kp=INFO-203.C1:uniforme retour=S6 titre="Trois défauts sur dix"
L'ordinateur ne sait donner qu'un nombre entre 0 et 1.
--- apres ---
Avec un nombre entre 0 et 1, on peut fabriquer n'importe quel hasard : une pièce, une panne, un krach, un rendement.
:::

:::predire ref=K02 kp=INFO-203.C1:graine titre="Une suite étrange"
Trois lignes de calcul, aucun hasard.
--- apres ---
C'est un petit générateur **pseudo-aléatoire**. Celui de NumPy suit la même idée, avec des calculs bien plus longs.
:::

## La graine {#S2}

:::classer ref=K04 kp=INFO-203.C1:graine titre="Pareil, ou pas pareil ?"
Qui choisit le départ de la suite ?
:::

:::predire ref=K05 kp=INFO-203.C1:graine titre="En deux fois, ou d'un coup"
Suis la place du générateur dans sa suite.
--- apres ---
Un générateur se souvient de l'endroit où il est arrivé.
:::

:::piege ref=K06 kp=INFO-203.C1:graine confiance=oui titre="Mille appels"
La graine est fixée, comme conseillé.
--- apres ---
C'est une faute très courante, et la moyenne de mille prix identiques paraît d'une précision remarquable.
:::

:::recap refs=P1,K03/1 kp=INFO-203.C1:graine titre="Le reste d'une division"
:::

## De 0 à 1 vers le reste {#S3}

:::exemple ref=K07/1 kp=INFO-203.C1:uniforme pourquoi_apres=1 titre="Étirer, puis déplacer"
Entre 50 et 70, avec `u` qui vaut 0,1.
--- etape but="La longueur" ---
$70 - 50 = 20$.
--- etape but="Le chemin parcouru" ---
$20 \times 0{,}1 = 2$.
--- etape but="Le départ" ---
$50 + 2 = 52$.
:::

:::carte ref=K08 kp=INFO-203.C1:uniforme lire=def-uniforme titre="N'importe quel intervalle"
Le même calcul, pour tout un tableau.
:::

:::carte ref=K10 kp=INFO-203.C1:uniforme titre="Une hausse, ou une baisse"
Un pas de cours, tiré au hasard.
:::

:::piege ref=K22 kp=INFO-203.C1:uniforme confiance=oui titre="Le même tableau pour deux"
Un tirage de moins à faire.
--- apres ---
Un tableau de hasard par source de risque. Pour un lien voulu entre deux actions, on règle leur corrélation : ce sera le chapitre 4.
:::

:::recap refs=P2,K09/1 kp=INFO-203.C1:uniforme titre="Des longueurs"
:::

## Lire la courbe à l'envers {#S4}

:::classer ref=K11 kp=INFO-203.C1:inversion figure=morceaux titre="Calme, agité, krach"
Trois morceaux mis bout à bout.
:::

:::carte ref=K12 kp=INFO-203.C1:inversion titre="Des bornes, pour toute liste"
Une seule ligne manque.
:::

:::manipuler ref=K13 kp=INFO-203.C1:inversion modele=fonction famille=trinome a=1 b=0 c=0 x=0 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=1.1 niveau=0.49 nom_x=tirage nom_y="part au-dessous" sans=formule,racines,delta,sommet masquer=antecedent titre="De la hauteur au tirage"
Le hasard choisit une hauteur. Trouve le point de la courbe.
:::

:::carte ref=K16 kp=INFO-203.C1:inversion lire=prop-inversion titre="Pourquoi ça marche"
Quatre phrases, une preuve complète.
:::

:::estompe ref=K15 kp=INFO-203.C1:inversion montrer=2 titre="Des temps d'attente"
**L'idée** : écrire $u = F(x)$, puis isoler $x$.
--- etape but="Écrire l'égalité" ---
$u = 1 - e^{-lx}$, donc $e^{-lx} = 1 - u$.
--- etape but="Prendre le logarithme" ---
$-lx = \ln(1 - u)$.
--- etape but="Isoler x" ---
On divise par $-l$.
:::

:::piege ref=K29 kp=INFO-203.C1:inversion confiance=oui titre="Un détail qui fait planter"
Une chance sur des milliards, mais des milliards de tirages.
--- apres ---
Une simulation passe par tous les cas rares. Une formule qui échoue une fois sur un milliard finira par échouer.
:::

:::recap refs=P3,K14/1,K28/1 kp=INFO-203.C1:inversion titre="De u à x"
:::

## Vérifier ses tirages {#S5}

:::predire ref=K18 kp=INFO-203.C1:verifier titre="0,62 au lieu de 0,5"
Dix tirages, une moyenne.
--- apres ---
Avant d'accuser le générateur, on calcule l'écart ordinaire.
:::

:::estompe ref=K20 kp=INFO-203.C1:verifier montrer=2 titre="Noter sa moyenne"
**L'idée** : un écart ne dit rien tant qu'on ne connaît pas l'erreur habituelle.
--- etape but="L'écart" ---
La moyenne obtenue, moins la moyenne attendue.
--- etape but="La note" ---
Cet écart, divisé par l'erreur habituelle.
--- etape but="L'erreur habituelle" ---
Celle d'une moyenne, qui rétrécit quand les tirages s'accumulent.
:::

:::carte ref=K21 kp=INFO-203.C1:verifier lire=met-verifier titre="Une note de 25"
Cette fois, il y a beaucoup de tirages.
:::

:::carte ref=K30 kp=INFO-203.C1:verifier titre="Dix boîtes"
On regarde la forme, plus seulement la moyenne.
:::

:::recap refs=P4,K19/1,K25/1 kp=INFO-203.C1:verifier titre="Ce qu'on attend"
:::

## Comme un quant {#S6}

:::carte ref=K24 kp=INFO-203.C1:inversion titre="Cinq cents attentes"
Le programme complet, en désordre.
:::

:::carte ref=K27 kp=INFO-203.C1:inversion titre="Défaire un carré"
La carte au curseur, cette fois pour des milliers de tirages.
:::

:::carte ref=K23 kp=INFO-203.C1:uniforme titre="Le hasard et son miroir"
Une astuce utilisée dans les vraies simulations.
:::

:::carte ref=K26 kp=INFO-203.C1:verifier titre="Refaire à l'identique"
Un résultat que personne ne peut refaire ne vaut pas grand-chose.
:::

:::recap refs=K17/1,K14/2 kp=INFO-203.C1:inversion titre="Deux lois, un seul geste"
:::
