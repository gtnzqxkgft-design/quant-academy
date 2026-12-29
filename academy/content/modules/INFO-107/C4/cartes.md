## Un nombre plausible {#S1}

:::mission ref=K01 kp=INFO-107.C4:verifier retour=S6 titre="Quatorze endroits"
Une modification, un seul essai.
--- apres ---
Un **test** compare le résultat à une réponse que l'on connaît déjà, et le fait tout seul, à chaque modification.
:::

:::predire ref=K02 kp=INFO-107.C4:verifier titre="Une affirmation"
Un mot nouveau, deux fois.
--- apres ---
`assert` ne dit rien quand tout va bien. Il arrête le programme quand l'affirmation est fausse.
:::

## Un test qui dit oui ou non {#S2}

:::classer ref=K03 kp=INFO-107.C4:verifier titre="Trois tests, un seul bon"
Peut-il échouer ? Peut-il réussir à tort ?
:::

:::estompe ref=K04 kp=INFO-107.C4:verifier montrer=2 titre="Démasquer les fausses fonctions"
**L'idée** : deux cas bien choisis éliminent les fonctions qui font semblant.
--- etape but="Les suspectes" ---
Trois fonctions, dont une seule double vraiment.
--- etape but="Le premier cas" ---
Pour 7, il faut 14.
--- etape but="Le second cas" ---
Pour 0, il faut 0.
:::

:::carte ref=K07 kp=INFO-107.C4:verifier lire=def-test titre="Un bon nom de test"
Trente tests, un échec.
:::

:::piege ref=K05 kp=INFO-107.C4:verifier confiance=oui titre="Le test fantôme"
Un nom qui ne commence pas comme les autres.
--- apres ---
pytest cherche les noms en `test_`. Vérifie toujours le nombre de tests lancés.
:::

:::recap refs=P1,K06/1 kp=INFO-107.C4:verifier titre="Lire le résultat"
:::

## Les cas qui font mal {#S3}

:::predire ref=K08 kp=INFO-107.C4:limites titre="La moyenne de rien"
Une liste ordinaire, puis une liste vide.
--- apres ---
Une liste vide, un seul élément, un zéro : ces cas arrivent toujours un jour.
:::

:::classer ref=K09 kp=INFO-107.C4:limites figure=bornes titre="La valeur qui trahit"
Trois fautes, trois âges.
:::

:::carte ref=K10 kp=INFO-107.C4:limites lire=def-limites titre="La plus forte baisse"
Quatre listes à prévoir.
:::

:::piege ref=K11 kp=INFO-107.C4:limites confiance=oui titre="Trente centimes, encore"
Le calcul est juste, le test échoue.
--- apres ---
On ne compare pas deux nombres à virgule avec `==`. On accepte un écart minuscule.
:::

:::recap refs=P2,K29/1 kp=INFO-107.C4:limites titre="Combien de cas ?"
:::

## Tester une erreur {#S4}

:::predire ref=K14 kp=INFO-107.C4:refuser titre="Un refus attendu"
On espère une erreur.
--- apres ---
Refuser fait partie du travail de la fonction. Cela se teste aussi.
:::

:::estompe ref=K15 kp=INFO-107.C4:refuser montrer=2 titre="Un détecteur de refus"
**L'idée** : essayer, et noter si l'erreur est venue.
--- etape but="La fonction testée" ---
Elle refuse les prix nuls ou négatifs.
--- etape but="Le détecteur" ---
Il reçoit la fonction et une valeur.
--- etape but="Les trois sorties" ---
Essayer, attraper, et prévoir le cas où rien ne vient.
:::

:::piege ref=K16 kp=INFO-107.C4:refuser confiance=oui titre="Un filet trop large"
Le test attrape tout.
--- apres ---
On attrape l'erreur attendue, et elle seule.
:::

:::classer ref=K17 kp=INFO-107.C4:refuser titre="Calculer ou refuser ?"
Trois listes de prix.
:::

:::carte ref=K30 kp=INFO-107.C4:refuser lire=def-refus titre="Le refus oublié"
Un test qui réussit trop facilement.
:::

:::recap refs=P3,K31/1 kp=INFO-107.C4:refuser titre="Compter les refus"
:::

## Trouver la panne {#S5}

:::carte ref=K19 kp=INFO-107.C4:chasser lire=def-chasse titre="Avant de toucher au code"
Le résultat est faux.
:::

:::carte ref=K20 kp=INFO-107.C4:chasser titre="La chasse, dans l'ordre"
Cinq étapes.
:::

:::carte ref=K21 kp=INFO-107.C4:chasser titre="Lire le message"
Douze lignes, une seule à lire d'abord.
:::

:::exemple ref=K22/1 kp=INFO-107.C4:chasser pourquoi_apres=1 titre="Couper en deux"
Un calcul de 8 étapes, une seule est fausse.
--- etape but="Au milieu" ---
La valeur est juste après l'étape 4 : la faute est entre 5 et 8.
--- etape but="Encore" ---
Fausse après l'étape 6 : la faute est en 5 ou en 6.
--- etape but="Le dernier regard" ---
On regarde après l'étape 5. Trois regards ont suffi.
:::

:::carte ref=K24 kp=INFO-107.C4:chasser titre="Une hausse oubliée"
Le test échoue, le code semble juste.
:::

:::piege ref=K23 kp=INFO-107.C4:chasser confiance=oui titre="Trois changements d'un coup"
Cela remarche. Mais pourquoi ?
--- apres ---
Une seule correction à la fois, puis tous les tests.
:::

:::recap refs=P4,K26/1 kp=INFO-107.C4:chasser titre="Le temps des tests"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=INFO-107.C4:chasser titre="Un gain trop beau"
Comment douter utilement ?
:::

:::carte ref=K18 kp=INFO-107.C4:refuser titre="Refuser sans rien abîmer"
L'erreur, et le solde.
:::

:::carte ref=K27 kp=INFO-107.C4:chasser titre="Un test capricieux"
Neuf fois sur dix.
:::

:::carte ref=K28 kp=INFO-107.C4:chasser titre="Après la réparation"
Le petit test a-t-il fini son travail ?
:::

:::recap refs=K13,K12 kp=INFO-107.C4:limites titre="Avant de continuer"
:::
