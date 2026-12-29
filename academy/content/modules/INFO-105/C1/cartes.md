## Des étudiants de 216 ans {#S1}

:::mission ref=K01 kp=INFO-105.C1:decrire retour=S6 titre="216 ans de moyenne"
Le calcul est juste. Le résultat est absurde.
--- apres ---
Un fichier réel contient des **codes**, des fautes et des trous. On regarde d'abord, on corrige ensuite, et on note tout.
:::

:::predire ref=K02 kp=INFO-105.C1:decrire titre="Deux nombres suffisent"
Le maximum, puis la valeur du milieu.
--- apres ---
Les extrêmes montrent les intrus. La **médiane** résiste à leur présence.
:::

## Regarder avant de toucher {#S2}

:::classer ref=K03 kp=INFO-105.C1:decrire titre="Quel regard ?"
Trois problèmes, trois demandes.
:::

:::estompe ref=K04 kp=INFO-105.C1:decrire montrer=2 titre="Un code n'est pas un âge"
**L'idée** : vider la case, pour que la moyenne la saute.
--- etape but="La condition" ---
Les cases égales à 999.
--- etape but="Le geste" ---
`mask` vide les cases où la condition est vraie.
--- etape but="À écrire" ---
La colonne, le geste, la condition.
:::

:::piege ref=K06 kp=INFO-105.C1:decrire confiance=oui titre="Moins trois cents actions"
Une quantité négative ?
--- apres ---
Une valeur étrange a parfois un sens. Cherche-le dans la notice avant de l'effacer.
:::

:::recap refs=P1,K05/1 kp=INFO-105.C1:decrire titre="Sans le code"
:::

## Une chose, deux écritures {#S3}

:::predire ref=K07 kp=INFO-105.C1:textes titre="Combien de secteurs ?"
Lis chaque mot, lettre par lettre.
--- apres ---
Pour un programme, deux écritures sont deux choses. À toi de les réunir.
:::

:::carte ref=K08 kp=INFO-105.C1:textes lire=met-textes titre="Deux gestes de texte"
Un geste par ligne.
:::

:::classer ref=K09 kp=INFO-105.C1:textes figure=ecritures titre="Quel geste ?"
Une espace, une majuscule, une abréviation.
:::

:::carte ref=K10 kp=INFO-105.C1:textes titre="Un dictionnaire de correspondances"
`'FR'` et `'Fr.'` veulent dire la même chose.
:::

:::piege ref=K11 kp=INFO-105.C1:textes confiance=oui titre="Deux fois Saint-Denis"
Même nom, à la lettre près.
--- apres ---
Pour dire « c'est la même chose », il faut un identifiant, pas seulement un nom.
:::

:::recap refs=P2,K12/1 kp=INFO-105.C1:textes titre="Réunir, puis compter"
:::

## Trop grand pour être vrai ? {#S4}

:::predire ref=K13 kp=INFO-105.C1:extremes figure=milieu titre="Le salaire du patron"
On retire un seul nombre sur cinq.
--- apres ---
Une moyenne suit les valeurs extrêmes. Une médiane les ignore presque.
:::

:::exemple ref=K14/1 kp=INFO-105.C1:extremes pourquoi_apres=1 titre="Trouver le milieu"
Cinq nombres : 6, 2, 80, 4, 3.
--- etape but="Ranger" ---
2, 3, 4, 6, 80.
--- etape but="Prendre le troisième" ---
La médiane vaut 4.
--- etape but="Comparer" ---
La moyenne vaut 19. À cause d'un seul nombre.
:::

:::carte ref=K15 kp=INFO-105.C1:extremes lire=met-distance titre="Loin du milieu"
Une règle qui signale, sans décider.
:::

:::classer ref=K16 kp=INFO-105.C1:extremes titre="Erreur, ou réalité ?"
Trois valeurs signalées.
:::

:::piege ref=K17 kp=INFO-105.C1:extremes confiance=oui titre="Nettoyer les krachs"
Le graphique est bien plus joli.
--- apres ---
En finance, les jours extrêmes sont l'information la plus précieuse. On ne les retire pas parce qu'ils dérangent.
:::

:::recap refs=P3,K18/1 kp=INFO-105.C1:extremes titre="À combien de distances ?"
:::

## Chaque correction laisse une trace {#S5}

:::predire ref=K19 kp=INFO-105.C1:journal titre="Trois mois plus tard"
On te demande une explication.
--- apres ---
On garde l'original intact, et la correction s'écrit dans un programme.
:::

:::carte ref=K21 kp=INFO-105.C1:journal lire=met-journal titre="Un nettoyage propre"
Regarder vient avant corriger.
:::

:::estompe ref=K20 kp=INFO-105.C1:journal montrer=2 titre="Noter avant de boucher"
**L'idée** : une colonne dit quelles cases ont été inventées.
--- etape but="Chercher les trous" ---
Un masque, vrai pour chaque case vide.
--- etape but="Boucher" ---
`ffill` met le dernier prix connu.
--- etape but="Garder la trace" ---
Le masque est rangé **avant** le remplissage.
:::

:::classer ref=K22 kp=INFO-105.C1:journal titre="Quel remède pour ce trou ?"
Trois trous, trois questions.
:::

:::piege ref=K25 kp=INFO-105.C1:journal confiance=oui titre="Trente pour cent en moins"
Le fichier nettoyé n'a plus aucun trou.
--- apres ---
Retirer des lignes change la population. Regarde toujours qui est parti.
:::

:::recap refs=P4,K24/1 kp=INFO-105.C1:journal titre="Ce qui a été retiré"
:::

## Comme un quant {#S6}

:::carte ref=K23 kp=INFO-105.C1:journal titre="Le bulletin de nettoyage"
Trois nombres à donner avec chaque résultat.
:::

:::carte ref=K28 kp=INFO-105.C1:journal titre="Même fichier, deux résultats"
Personne ne s'est trompé dans ses calculs.
:::

:::carte ref=K26 kp=INFO-105.C1:journal titre="Remplir par la moyenne"
40 % de cases vides, puis plus une seule.
:::

:::carte ref=K30 kp=INFO-105.C1:journal titre="Le travail est fini"
Que ranges-tu dans le dossier ?
:::

:::recap refs=K27,K29/1 kp=INFO-105.C1:extremes titre="Une virgule perdue"
:::
