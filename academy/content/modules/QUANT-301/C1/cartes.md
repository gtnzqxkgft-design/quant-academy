## Deux avis, un seul prix {#S1}

:::mission ref=K01 kp=QUANT-301.C1:proba retour=S6 titre="Qui a raison ?"
Même droit, mêmes cours, deux avis opposés sur la suite.
--- apres ---
Un dérivé vaut ce que coûte sa **copie**. L'avis de chacun sur la hausse n'entre pas dans ce coût.
:::

:::predire ref=K02 kp=QUANT-301.C1:copier figure=deux titre="Une action et une dette"
L'action monte à 120 €, ou tombe à 90 €.
--- apres ---
En mélangeant une action et une dette, on fabrique soi-même les gains d'un dérivé.
:::

## Copier un dérivé {#S2}

:::exemple ref=K03/1 kp=QUANT-301.C1:copier pourquoi_apres=2 titre="Combien d'actions ?"
L'action finira à 110 € ou 90 €. Un dérivé paiera 15 € ou 5 €.
--- etape but="L'écart des gains" ---
$15 - 5 = 10$.
--- etape but="L'écart des cours" ---
$110 - 90 = 20$.
--- etape but="Le nombre d'actions" ---
$\Delta = 10 \div 20 = 0{,}5$.
:::

:::estompe ref=K04 kp=QUANT-301.C1:copier montrer=0 titre="Le prix d'une copie"
**L'idée** : des actions, une dette, et le même gain dans les deux cas.
--- etape but="Les actions" ---
L'écart des gains, divisé par l'écart des cours.
--- etape but="La dette" ---
Elle ramène le cas de la baisse à la bonne somme.
--- etape but="Le coût" ---
Les actions, moins l'argent emprunté aujourd'hui.
:::

:::piege ref=K05 kp=QUANT-301.C1:copier confiance=oui titre="Une étude optimiste"
90 % de chances de hausse, dit-elle.
--- apres ---
La copie doit marcher dans les **deux** cas. Leur fréquence n'y change rien.
:::

:::manipuler ref=K06 kp=QUANT-301.C1:copier modele=fonction famille=trinome a=0.01 b=0 c=0 x=90 x_min=80 x_max=130 x_pas=5 compare=affine compare_m=2.1 compare_p=-108 nom_x="cours final" nom_y="valeur" unite_x="€" unite_y="€" nom_a="dérivé" nom_b="copie" y_min=50 y_max=175 sans=formule,racines,delta,sommet masquer=image_b titre="Exacte en deux points"
Déplace le cours final. Où les deux tracés se touchent-ils ?
:::

:::recap refs=P1,K07/1 kp=QUANT-301.C1:copier titre="Régler la copie"
:::

## La probabilité du prix {#S3}

:::predire ref=K08 kp=QUANT-301.C1:proba titre="Le pari équilibré"
Deux cours possibles, un taux nul.
--- apres ---
Une seule probabilité garde la moyenne à sa place. On l'appelle **risque-neutre**.
:::

:::carte ref=K09/1 kp=QUANT-301.C1:proba lire=def-q titre="Avec un taux"
Un facteur de hausse, un de baisse, un placement.
:::

:::carte ref=K10 kp=QUANT-301.C1:proba titre="Ce que q veut dire"
Une probabilité un peu spéciale.
:::

:::piege ref=K11 kp=QUANT-301.C1:proba confiance=oui titre="40 % de chances ?"
Une conclusion bien rapide.
--- apres ---
$q$ se déduit des prix et du taux. Elle ne dit rien de la fréquence réelle des hausses.
:::

:::classer ref=K12 kp=QUANT-301.C1:proba titre="Trois marchés"
L'un est normal, les deux autres offrent de l'argent.
:::

:::recap refs=P2,K13/1 kp=QUANT-301.C1:proba titre="Trouver q"
:::

## Le prix est une moyenne {#S4}

:::predire ref=K14 kp=QUANT-301.C1:moyenne titre="Une drôle de coïncidence"
Le même droit, par un autre chemin.
--- apres ---
Copie ou moyenne actualisée sous $q$ : c'est **toujours** le même prix.
:::

:::carte ref=K15 kp=QUANT-301.C1:moyenne lire=prop-prix titre="Pourquoi c'est vrai"
Cinq étapes mélangées.
:::

:::estompe ref=K16 kp=QUANT-301.C1:moyenne montrer=0 titre="Trois gestes"
**L'idée** : une probabilité, une moyenne, une division.
--- etape but="La probabilité" ---
La moyenne du cours final doit valoir $200 \times 1{,}05$.
--- etape but="La moyenne" ---
Chaque gain, pesé par sa probabilité.
--- etape but="Aujourd'hui" ---
On divise par ce que devient un euro placé.
:::

:::piege ref=K17 kp=QUANT-301.C1:moyenne confiance=oui titre="Une banque trop sûre d'elle"
Elle paie 14 € ce qui se fabrique pour 10 €.
--- apres ---
Utiliser son avis à la place de $q$ offre un gain sans risque aux autres.
:::

:::recap refs=P3,K18/1 kp=QUANT-301.C1:moyenne titre="Moyenne, puis actualisation"
:::

## Recopier à chaque étape {#S5}

:::predire ref=K19 kp=QUANT-301.C1:etapes figure=deuxpas titre="Et après la première hausse ?"
Une étape est passée, une autre arrive.
--- apres ---
Le nombre d'actions change à chaque nœud. Copier sur plusieurs étapes, c'est **ajuster** en chemin.
:::

:::estompe ref=K20 kp=QUANT-301.C1:etapes montrer=0 titre="Remonter deux étapes"
**L'idée** : trois petits arbres d'une étape.
--- etape but="Le nœud du haut" ---
Ses deux suites paient 46,20 € et 21 €.
--- etape but="Le nœud du bas" ---
Ses deux suites paient 21 € et 0 €.
--- etape but="Le départ" ---
Ses deux suites sont les réponses précédentes.
:::

:::carte ref=K23/1 kp=QUANT-301.C1:etapes lire=prop-auto titre="La bonne dose, maintenant"
Une hausse est déjà passée.
:::

:::piege ref=K22 kp=QUANT-301.C1:etapes confiance=oui titre="Qui paie l'ajustement ?"
Il faut acheter 0,525 action de plus.
--- apres ---
Ajuster change la **composition** de la copie, pas sa valeur.
:::

:::recap refs=P4,K21/1 kp=QUANT-301.C1:etapes titre="Compter les chemins"
:::

## Comme un quant {#S6}

:::carte ref=K24/1 kp=QUANT-301.C1:moyenne titre="Une obligation d'acheter"
Pas d'arbre dans l'énoncé.
:::

:::carte ref=K25 kp=QUANT-301.C1:moyenne titre="Le prix d'un euro, cas par cas"
Deux billets, un par avenir.
:::

:::carte ref=K28/1 kp=QUANT-301.C1:moyenne titre="Lire un prix à l'envers"
Le marché donne le prix. À toi de trouver $q$.
:::

:::carte ref=K26 kp=QUANT-301.C1:copier titre="Trois fins possibles"
Une action, un placement, et un cas de trop.
:::

:::recap refs=K29,K30 kp=QUANT-301.C1:proba titre="Avant de continuer"
:::
