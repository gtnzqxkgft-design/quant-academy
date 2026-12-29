## Soixante lignes d'un coup {#S1}

:::mission ref=K01 kp=INFO-102.C5:decouper retour=S4 titre="Soixante lignes, un résultat faux"
Tout est dans un seul bloc. L'erreur est quelque part.
--- apres ---
Un gros programme juste est fait de petits morceaux justes. On coupe, on teste chaque morceau, puis on assemble.
:::

:::predire ref=K02 kp=INFO-102.C5:verifier titre="Ceci doit être vrai"
Un mot nouveau, à la troisième ligne.
--- apres ---
Un test silencieux est un test réussi. On peut en écrire vingt sans remplir l'écran.
:::

## Écrire ce qui doit être vrai {#S2}

:::carte ref=K03/1 kp=INFO-102.C5:verifier lire=def-assert titre="À toi de calculer d'abord"
À gauche, ce que fait la fonction. À droite, ce que **tu** as calculé.
:::

:::classer ref=K04 kp=INFO-102.C5:verifier titre="Continuer ou s'arrêter ?"
Lis bien le premier mot de chaque ligne.
:::

:::carte ref=K05 kp=INFO-102.C5:verifier titre="Un message utile"
Un test qui échoue peut te parler.
:::

:::carte ref=K25 kp=INFO-102.C5:verifier titre="Et la suite ?"
Trois lignes, dont une fausse.
:::

:::recap refs=P1,K03/2 kp=INFO-102.C5:verifier titre="La valeur attendue"
:::

## Choisir ses tests {#S3}

:::carte ref=K06 kp=INFO-102.C5:cas titre="Faire passer le test"
Le test est écrit avant la fonction.
:::

:::piege ref=K07 kp=INFO-102.C5:cas confiance=oui titre="Cinq tests sur cinq"
Tout est vert, tout est silencieux.
--- apres ---
On ne peut pas tout essayer. On choisit donc les tests qui ont **le plus de chances** d'échouer.
:::

:::classer ref=K08 kp=INFO-102.C5:cas titre="Quel genre de test ?"
Trois appels de la même fonction.
:::

:::exemple ref=K11/1 kp=INFO-102.C5:cas pourquoi_apres=2 titre="Trois tests bien choisis"
Exemple fictif : une banque prend 5 € de frais **en dessous de** 500 €.
--- etape but="Un cas simple" ---
100 € : des frais, sans hésiter.
--- etape but="La limite" ---
500 € : pas de frais, car 500 n'est pas en dessous de 500.
--- etape but="Son voisin" ---
499 € : des frais. Ces deux derniers tests encadrent la règle.
:::

:::carte ref=K09 kp=INFO-102.C5:cas titre="Un signe qui manque"
C'est l'erreur la plus fréquente du monde.
:::

:::carte ref=K10 kp=INFO-102.C5:cas lire=def-limite titre="La liste qui fait tout tomber"
Zéro, vide, égal : trois cas limites à essayer partout.
:::

:::recap refs=P2,K11/2 kp=INFO-102.C5:cas titre="Juste avant, juste dessus"
:::

## Couper en morceaux {#S4}

:::carte ref=K12 kp=INFO-102.C5:decouper lire=met-decouper titre="Une méthode, quatre temps"
Le clavier ne sert qu'au troisième.
:::

:::predire ref=K13 kp=INFO-102.C5:decouper titre="Une phrase, combien de tâches ?"
Cherche les verbes cachés dans la demande.
--- apres ---
Un bon morceau a un nom clair, reçoit peu de choses, et **renvoie** un résultat.
:::

:::estompe ref=K14 kp=INFO-102.C5:decouper montrer=2 titre="Une année, puis toutes"
**L'idée** : résoudre le problème pour une seule année, puis recommencer.
--- etape but="Une seule année" ---
`un_an(100, 0.1)` renvoie 110. On peut déjà la tester.
--- etape but="Recommencer" ---
La boucle tourne `n` fois.
--- etape but="Relier" ---
À chaque tour, `c` prend la valeur renvoyée par `un_an`.
:::

:::piege ref=K27 kp=INFO-102.C5:decouper confiance=oui titre="Calculer et afficher"
`print` est la dernière ligne de la fonction.
--- apres ---
Les fonctions **calculent**. Le programme principal **affiche**.
:::

:::carte ref=K15/1 kp=INFO-102.C5:decouper titre="Combien de lignes à relire ?"
C'est là que l'on gagne du temps.
:::

:::recap refs=P3,K15/2 kp=INFO-102.C5:decouper titre="Des petits morceaux"
:::

## Assembler {#S5}

:::estompe ref=K16 kp=INFO-102.C5:assembler montrer=2 titre="Ce qu'il te reste vraiment"
**L'idée** : deux morceaux sont prêts, et déjà testés. On les relie.
--- etape but="Le gain" ---
`gain(100, 200)` renvoie 100.
--- etape but="L'impôt" ---
`impot(100)` renvoie 30.
--- etape but="Le reste" ---
Le gain, moins l'impôt : 70.
:::

:::carte ref=K17/1 kp=INFO-102.C5:assembler titre="Vérifier à la main"
Avant d'écrire un test, on fait le calcul soi-même.
:::

:::predire ref=K18 kp=INFO-102.C5:assembler titre="Deux fonctions emboîtées"
Commence toujours par l'intérieur des parenthèses.
--- apres ---
Pour suivre un programme assemblé, on remplace chaque appel par son résultat, un par un.
:::

:::carte ref=K26 kp=INFO-102.C5:assembler titre="Définir, tester, utiliser"
Six lignes, un seul bon ordre.
:::

:::recap refs=P4,K17/2 kp=INFO-102.C5:assembler titre="Du gain au net"
:::

## Presque égal {#S6}

:::piege ref=K19 kp=INFO-102.C5:approche confiance=oui titre="Un calcul d'école primaire"
0,1 plus 0,2. Rien de plus.
--- apres ---
Avec des nombres à virgule, on ne demande jamais « égal ». On demande « assez proche ».
:::

:::carte ref=K20 kp=INFO-102.C5:approche lire=met-proche titre="Mesurer un écart"
Tu écris ici un outil que tu réutiliseras partout.
:::

:::carte ref=K21/1 kp=INFO-102.C5:approche titre="Sans le signe"
Une distance ne dit pas de quel côté on se trouve.
:::

:::carte ref=K22 kp=INFO-102.C5:approche titre="Ni trop large, ni trop serré"
La tolérance dépend de ce que tu mesures.
:::

:::recap refs=P5,K21/2 kp=INFO-102.C5:approche titre="La distance, puis la tolérance"
:::

## Comme un quant {#S7}

:::carte ref=K28 kp=INFO-102.C5:cas titre="Partir de zéro ?"
Une erreur classique, invisible tant que les prix sont positifs.
:::

:::carte ref=K23 kp=INFO-102.C5:assembler titre="La pire chute"
Le nombre que tout investisseur demande en premier.
:::

:::carte ref=K24 kp=INFO-102.C5:cas titre="Le test qui manque"
Trois tests passent. Ils se ressemblent tous.
:::

:::carte ref=K30 kp=INFO-102.C5:decouper titre="Changer sans casser"
Le code change. Et la confiance ?
:::

:::carte ref=K29/1 kp=INFO-102.C5:approche titre="Un écart, comparé à quoi ?"
2 € d'écart sur 10 €, ou sur 10 millions : ce n'est pas la même erreur.
:::

:::recap refs=K29/2,K17/3,K11/3 kp=INFO-102.C5:approche titre="Trois calculs à la main"
:::
