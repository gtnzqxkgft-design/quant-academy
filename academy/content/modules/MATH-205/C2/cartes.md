## Un échiquier abîmé {#S1}

:::mission ref=K01 kp=MATH-205.C2:invariant retour=S6 figure=echiquier titre="31 dominos, 62 cases"
Le compte tombe juste. Est-ce suffisant ?
--- apres ---
Une propriété qui ne change jamais, ici « une claire et une foncée par domino », prouve en une phrase ce que mille essais ne prouveraient pas.
:::

:::predire ref=K02 kp=MATH-205.C2:forte titre="La tablette de chocolat"
Compte les morceaux, pas les gestes.
--- apres ---
Quelle que soit la façon de casser, le résultat est le même. On le prouve avec une récurrence **forte**.
:::

## Le pas suivant {#S2}

:::predire ref=K03 kp=MATH-205.C2:simple titre="Un terme de plus"
Ne refais jamais un travail déjà fait.
--- apres ---
La récurrence, c'est cela : du cas $n$, on passe au cas $n + 1$ avec un seul petit effort.
:::

:::exemple ref=K04/1 kp=MATH-205.C2:simple pourquoi_apres=1 titre="De 4 à 5"
On sait que $S_4 = 1 + 2 + 3 + 4 = 10$.
--- etape but="Trouver le nouveau terme" ---
Dans $S_5$, il y a un terme de plus : 5.
--- etape but="L'ajouter" ---
$S_5 = 10 + 5 = 15$.
--- etape but="Comparer à la formule" ---
$\frac{5 \times 6}{2} = 15$ : elle marche encore.
:::

:::manipuler ref=K32 kp=MATH-205.C2:simple modele=fonction famille=exponentielle u0=1 taux=1 x=0 x_min=0 x_max=5 x_pas=1 niveau=16 y_min=0 y_max=34 nom_x="jours" nom_y="personnes" lettre=t sans=formule masquer=antecedent titre="Jour après jour"
Avance d'un jour à la fois.
:::

:::carte ref=K05 kp=MATH-205.C2:simple lire=prop-recurrence titre="Les quatre lignes d'une preuve"
Toujours les mêmes, dans le même ordre.
:::

:::estompe ref=K06 kp=MATH-205.C2:simple montrer=0 titre="Toujours divisible par 3"
**L'idée** : faire apparaître le cas $n$ dans le cas $n + 1$.
--- etape but="Le départ" ---
Remplace $n$ par 0.
--- etape but="Le pas" ---
Multiplie toute la supposition par 4.
--- etape but="La forme voulue" ---
Mets 3 en facteur.
:::

:::piege ref=K07 kp=MATH-205.C2:simple confiance=oui titre="Le mot de trop"
Lis la première phrase, mot à mot.
--- apres ---
Quel entier as-tu le droit de choisir ? **Un** entier $n$, quelconque. Écris : « soit $n$ un entier tel que… ».
:::

:::recap refs=P1,K08/1 kp=MATH-205.C2:simple titre="Un terme de plus"
:::

## Tous les cas d'avant {#S3}

:::predire ref=K09 kp=MATH-205.C2:forte titre="Couper 40 en morceaux"
Regarde les deux facteurs.
--- apres ---
Quand le cas $n$ ne dépend pas de $n - 1$, on suppose **tous** les cas d'avant.
:::

:::carte ref=K10 kp=MATH-205.C2:forte lire=prop-forte titre="Tout entier se décompose"
Une preuve en quatre phrases.
:::

:::estompe ref=K11 kp=MATH-205.C2:forte montrer=0 titre="Des timbres à 4 € et à 5 €"
**L'idée** : quelques départs de suite, puis un pas fixe.
--- etape but="Un premier montant" ---
Cherche avec une seule sorte de timbres.
--- etape but="Reculer d'un timbre" ---
19 € moins un timbre.
--- etape but="Combien de départs ?" ---
Il faut combler tous les trous entre deux pas.
:::

:::carte ref=K12/1 kp=MATH-205.C2:forte titre="Le dernier montant impossible"
Écris la liste des montants, et barre ceux que tu sais payer.
:::

:::piege ref=K13 kp=MATH-205.C2:forte confiance=oui titre="Combien de départs ?"
Compte les cas dont le pas a besoin.
--- apres ---
De combien de cas ton pas recule-t-il ? De deux : vérifie alors deux départs. Sinon, le cas $n = 1$ ne repose sur rien.
:::

:::recap refs=P2,K14/1 kp=MATH-205.C2:forte titre="Cassures et suites"
:::

## Ce qui ne change pas {#S4}

:::predire ref=K15 kp=MATH-205.C2:invariant titre="Pair ou impair, à la fin ?"
Essaie avec deux ordres différents, si tu veux.
--- apres ---
Cherche toujours ce que **chaque** coup laisse intact : une somme, une parité, un reste, une couleur.
:::

:::carte ref=K16/1 kp=MATH-205.C2:invariant lire=def-invariant titre="La couleur la plus rare"
Compte chaque couleur à part.
:::

:::estompe ref=K17 kp=MATH-205.C2:invariant montrer=0 titre="Peut-on afficher 20 ?"
**L'idée** : tous les coups partagent un diviseur.
--- etape but="Le diviseur commun" ---
Cherche-le entre 6 et 9.
--- etape but="La propriété" ---
Vraie au départ, vraie après chaque coup.
--- etape but="La conclusion" ---
Teste 20.
:::

:::carte ref=K19 kp=MATH-205.C2:invariant titre="Le cavalier"
Clair, foncé, clair, foncé…
:::

:::piege ref=K18 kp=MATH-205.C2:invariant confiance=oui titre="Permis, ou seulement pas interdit ?"
Un invariant est un mur, pas une porte.
--- apres ---
Que prouve un invariant ? Qu'un but est impossible. Pour montrer qu'un but est possible, donne la suite de coups.
:::

:::recap refs=P3,K20/1 kp=MATH-205.C2:invariant titre="Le total qui reste"
:::

## Les fausses preuves {#S5}

:::predire ref=K21 kp=MATH-205.C2:fausses titre="Tous les chevaux ont la même couleur"
Teste le raisonnement sur les plus petits groupes.
--- apres ---
Le pas doit marcher pour **tous** les entiers à partir du départ, même le tout premier.
:::

:::estompe ref=K22 kp=MATH-205.C2:fausses montrer=0 titre="Quand la course s'inverse"
**L'idée** : $2^n$ finit par gagner, mais pas tout de suite.
--- etape but="Un premier essai" ---
$2^3$ contre $3^2$.
--- etape but="Un deuxième" ---
$2^4$ contre $4^2$.
--- etape but="Le bon départ" ---
Le premier rang où l'inégalité est stricte.
:::

:::carte ref=K23/1 kp=MATH-205.C2:fausses lire=met-depart titre="Choisir le départ"
Teste les petits entiers, un par un.
:::

:::carte ref=K25 kp=MATH-205.C2:fausses figure=disque titre="Couper un disque"
La figure montre 3 droites.
:::

:::piege ref=K24 kp=MATH-205.C2:fausses confiance=oui titre="Un pas sans départ"
Le raisonnement de la fin est juste.
--- apres ---
As-tu vérifié le premier domino ? Un pas correct peut prolonger une phrase fausse aussi bien qu'une phrase vraie.
:::

:::recap refs=P4,K26/1 kp=MATH-205.C2:fausses titre="Départ et morceaux"
:::

## Comme en examen {#S6}

:::carte ref=K27/1 kp=MATH-205.C2:simple titre="La somme des carrés"
Une formule à connaître.
:::

:::carte ref=K28 kp=MATH-205.C2:forte titre="Deux tas d'allumettes"
Joue une partie dans ta tête, avec deux tas de 1.
:::

:::carte ref=K29 kp=MATH-205.C2:invariant titre="Des barres de quatre"
Deux couleurs ne suffisent plus : prends-en quatre.
:::

:::carte ref=K30/1 kp=MATH-205.C2:invariant titre="Un tournoi, une phrase"
Compte les perdants.
:::

:::carte ref=K31 kp=MATH-205.C2:fausses titre="Un domino sur deux"
Suis la chaîne depuis le départ.
:::

:::recap refs=K23/2,K26/2 kp=MATH-205.C2:fausses titre="Deux derniers contrôles"
:::
