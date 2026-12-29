## Des dossiers dans des dossiers {#S1}

:::mission ref=K01 kp=INFO-205.C3:base retour=S6 titre="Combien de fichiers ?"
Un dossier, ses sous-dossiers, et leurs sous-dossiers.
--- apres ---
Une fonction peut **s'appeler elle-même** sur un problème plus petit. C'est la récursivité.
:::

:::predire ref=K02 kp=INFO-205.C3:base titre="Un compte à rebours"
Une fonction dont la dernière ligne l'appelle encore.
--- apres ---
Chaque appel est un nouvel appel, avec son propre `n`. Le dernier s'arrête sans rappeler personne.
:::

## S'appeler, puis s'arrêter {#S2}

:::classer ref=K03 kp=INFO-205.C3:base titre="Trois morceaux"
Une ligne, trois rôles.
:::

:::estompe ref=K04 kp=INFO-205.C3:base montrer=2 titre="La factorielle"
**L'idée** : le résultat pour $n$ se déduit du résultat pour $n - 1$.
--- etape but="Le plus petit cas" ---
$0! = 1$ : on répond sans aide.
--- etape but="Le problème plus petit" ---
`fact(n - 1)` donne la factorielle précédente.
--- etape but="L'assemblage" ---
On ajoute sa part.
:::

:::piege ref=K05 kp=INFO-205.C3:base confiance=oui titre="Sans arrêt"
Une ligne effacée.
--- apres ---
Sans cas de base, les appels ne finissent jamais. Python abandonne vers mille.
:::

:::carte ref=K06 kp=INFO-205.C3:base lire=def-recursion titre="Sauter par-dessus zéro"
Deux de moins à chaque appel.
:::

:::recap refs=P1,K07/1 kp=INFO-205.C3:base titre="Remonter depuis la base"
:::

## Suivre les appels {#S3}

:::predire ref=K08 kp=INFO-205.C3:pile titre="Afficher après"
Une seule ligne déplacée.
--- apres ---
Un appel ne finit qu'une fois ceux qu'il a lancés finis.
:::

:::carte ref=K09 kp=INFO-205.C3:pile lire=def-pile figure=appels titre="Qui finit en premier ?"
Quatre appels ouverts.
:::

:::carte ref=K10 kp=INFO-205.C3:pile titre="Des listes dans des listes"
On ne connaît pas la profondeur.
:::

:::piege ref=K12 kp=INFO-205.C3:pile confiance=oui titre="Cinq mille appels"
La fonction est juste. Elle échoue quand même.
--- apres ---
Chaque appel ouvert prend de la place. Pour une longue ligne droite, on préfère une boucle.
:::

:::recap refs=P2,K11/1 kp=INFO-205.C3:pile titre="La hauteur de la pile"
:::

## Diviser pour régner {#S4}

:::predire ref=K14 kp=INFO-205.C3:diviser titre="Le champion de chaque moitié"
Deux moitiés, deux champions, une finale.
--- apres ---
On coupe, on résout chaque morceau, on assemble.
:::

:::estompe ref=K15 kp=INFO-205.C3:diviser montrer=2 titre="Le tri fusion, enfin complet"
**L'idée** : ranger deux moitiés, puis les fusionner.
--- etape but="La fusion" ---
Écrite au chapitre précédent.
--- etape but="Le cas de base" ---
Zéro ou une valeur : déjà rangé.
--- etape but="Le reste" ---
Couper, ranger chaque moitié, fusionner.
:::

:::exemple ref=K16/1 kp=INFO-205.C3:diviser pourquoi_apres=1 titre="Une puissance en trois gestes"
On veut $3^8$.
--- etape but="Un carré" ---
$3^2 = 9$.
--- etape but="Encore un" ---
$3^4 = 9 \times 9 = 81$.
--- etape but="Le dernier" ---
$3^8 = 81 \times 81 = 6\,561$ : trois multiplications, pas sept.
:::

:::carte ref=K17 kp=INFO-205.C3:diviser lire=def-diviser titre="La puissance rapide"
Et si l'exposant est impair ?
:::

:::piege ref=K18 kp=INFO-205.C3:diviser confiance=oui titre="Deux appels pour un"
Le résultat est le même.
--- apres ---
On range le résultat d'un appel dans une variable, plutôt que de le demander deux fois.
:::

:::recap refs=P3,K16/2 kp=INFO-205.C3:diviser titre="Élever au carré"
:::

## Boucle ou récursion ? {#S5}

:::carte ref=K20 kp=INFO-205.C3:choisir lire=def-choix titre="Une ligne ou un arbre ?"
Deux tâches, deux formes.
:::

:::predire ref=K21 kp=INFO-205.C3:choisir titre="Les appels de Fibonacci"
Un petit calcul, un grand compteur.
--- apres ---
Deux appels par appel : le même travail est refait encore et encore.
:::

:::classer ref=K22 kp=INFO-205.C3:choisir titre="Quarante, six, ou mille milliards"
Trois fonctions presque pareilles.
:::

:::carte ref=K23 kp=INFO-205.C3:choisir titre="La même, avec une boucle"
Un seul appel ouvert.
:::

:::piege ref=K30 kp=INFO-205.C3:choisir confiance=oui titre="Un None inattendu"
Le calcul est fait, la réponse a disparu.
--- apres ---
Chaque appel doit **rendre** la réponse de l'appel suivant.
:::

:::recap refs=P4,K28/1 kp=INFO-205.C3:choisir titre="Quand le travail double"
:::

## Comme un quant {#S6}

:::carte ref=K24/1 kp=INFO-205.C3:choisir titre="Les chemins d'un prix"
Ça monte, ou ça descend.
:::

:::carte ref=K25 kp=INFO-205.C3:choisir titre="La valeur d'une option"
De l'échéance vers aujourd'hui.
:::

:::carte ref=K26 kp=INFO-205.C3:choisir titre="Le même prix, deux chemins"
Un calcul refait pour rien.
:::

:::carte ref=K27 kp=INFO-205.C3:choisir titre="Une liste partagée"
Un `pop` dans une fonction récursive.
:::

:::recap refs=K13,K29 kp=INFO-205.C3:choisir titre="Avant de continuer"
:::
