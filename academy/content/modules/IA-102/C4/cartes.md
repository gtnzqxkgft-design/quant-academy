## Quinze plus vingt font 1520 {#S1}

:::mission ref=K01 kp=IA-102.C4:cause retour=S4 titre="1520"
Le programme tourne, sans aucun message. Le résultat, lui, est absurde.
--- apres ---
L'IA voulait réparer l'endroit où l'erreur **se voit**. La cause était deux lignes plus haut. Avant de corriger, on cherche où la mauvaise valeur est née.
:::

:::predire ref=K02 kp=IA-102.C4:erreur titre="Ligne 4, dit Python"
Le message est précis. Est-il complet ?
--- apres ---
Python montre la ligne **où il s'est arrêté**, pas celle qui a tort. Prends la valeur bizarre, et remonte jusqu'à sa naissance.
:::

## Lire le message {#S2}

:::estompe ref=K03 kp=IA-102.C4:erreur montrer=0 titre="Un message, trois informations"
**L'idée** : lire de bas en haut.
--- etape but="Quoi ?" ---
La dernière ligne.
--- etape but="Où ?" ---
La dernière ligne de code citée.
--- etape but="Qui a demandé ?" ---
Juste au-dessus.
:::

:::classer ref=K04 kp=IA-102.C4:erreur titre="Trois noms d'erreur"
Les mots anglais aident. Range-les.
:::

:::exemple ref=K06/3 kp=IA-102.C4:erreur pourquoi_apres=1 titre="Trente nombres"
La première place porte le numéro 0.
--- etape but="Compter" ---
De 0 à 29, cela fait trente places.
--- etape but="La dernière place" ---
$30 - 1 = 29$.
:::

:::carte ref=K05 kp=IA-102.C4:erreur titre="Après l'erreur"
Suis le programme, jusqu'à l'arrêt.
:::

:::predire ref=K07 kp=IA-102.C4:erreur titre="Le pire des bogues"
Imagine chacun dans une banque, un vendredi soir.
--- apres ---
Un programme sérieux **préfère s'arrêter** plutôt que répondre faux. Quand tu écris une consigne, demande une erreur claire en cas d'entrée impossible.
:::

:::piege ref=K08 kp=IA-102.C4:erreur confiance=oui titre="Vingt lignes rouges"
La panique dure deux secondes. Ensuite, on lit.
--- apres ---
Et les lignes du milieu ? **Saute celles que tu n'as pas écrites.** La première de tes lignes, en remontant, est le bon point de départ.
:::

:::recap refs=P1,K06/1 kp=IA-102.C4:erreur titre="De bas en haut"
:::

## Couper en deux {#S3}

:::estompe ref=K09 kp=IA-102.C4:reduire montrer=0 figure=moities titre="Mille lignes, une fautive"
**L'idée** : à chaque essai, la moitié des lignes devient innocente.
--- etape but="Première coupe" ---
Garde la moitié qui plante.
--- etape but="Deuxième coupe" ---
La moitié de ce qui reste.
--- etape but="Jusqu'au bout" ---
Compte les coupes, pas les lignes.
:::

:::manipuler ref=K11 kp=IA-102.C4:reduire modele=fonction famille=exponentielle u0=1024 taux=-0.5 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=1050 nom_x="coupes en deux" nom_y="lignes suspectes" niveau=20 sans=formule masquer=antecedent lettre=n titre="Ce qui reste à lire"
Coupe, encore et encore.
:::

:::exemple ref=K12/3 kp=IA-102.C4:reduire pourquoi_apres=1 titre="Trente-deux lignes"
Une seule est fautive.
--- etape but="Couper" ---
32, 16, 8, 4, 2, 1.
--- etape but="Compter les coupes" ---
Cinq flèches entre ces six nombres : $2^5 = 32$.
:::

:::carte ref=K10 kp=IA-102.C4:reduire titre="La première version cassée"
Hier, tout marchait. Quelle version a tout changé ?
:::

:::carte ref=K13 kp=IA-102.C4:reduire titre="Réduire, geste par geste"
Le premier geste est celui qu'on saute toujours.
:::

:::piege ref=K14 kp=IA-102.C4:reduire confiance=oui titre="Une fois sur dix"
Tu relances. Plus de bogue. Tu fermes l'ordinateur ?
--- apres ---
Combien de lancers faut-il ? **Une trentaine** : sans vraie correction, il n'y aurait alors qu'environ 4 % de chances de ne rien voir.
:::

:::recap refs=P2,K12/2 kp=IA-102.C4:reduire titre="Combien de coupes"
:::

## Vérifier avant de corriger {#S4}

:::estompe ref=K16 kp=IA-102.C4:cause montrer=0 titre="Deux pistes pour 45 €"
**L'idée** : une piste est bonne si elle prédit un résultat que l'autre ne prédit pas.
--- etape but="La piste A" ---
Trois livraisons.
--- etape but="La piste B" ---
Quatre articles.
--- etape but="L'essai qui tranche" ---
Calcule A et B pour chaque proposition.
:::

:::exemple ref=K17/3 kp=IA-102.C4:cause pourquoi_apres=1 titre="Écrire la prédiction"
5 articles à 12 €, livraison 3 €. Piste : la livraison à chaque article.
--- etape but="Le prix d'un article, selon la piste" ---
$12 + 3 = 15$ €.
--- etape but="Ce que l'écran devrait montrer" ---
$5 \times 15 = 75$ €. Le bon total serait 63 €.
:::

:::carte ref=K18 kp=IA-102.C4:cause titre="Regarder à l'intérieur"
Un `print` bien placé vaut dix hypothèses.
:::

:::carte ref=K20 kp=IA-102.C4:cause titre="Réparer une seule ligne"
La cause est connue. La correction est courte.
:::

:::carte ref=K21 kp=IA-102.C4:cause titre="L'écart qui parle"
Le total est faux, mais de combien ?
:::

:::piege ref=K19 kp=IA-102.C4:cause confiance=oui titre="Trois changements, un miracle"
Ça marche. On ne touche plus à rien ?
--- apres ---
Que faire maintenant ? **Annule-les un par un**, en relançant à chaque fois. Celui qui ramène le bogue est la correction ; les autres s'en vont.
:::

:::recap refs=P3,K17/1 kp=IA-102.C4:cause titre="Si ma piste est bonne"
:::

## Parler à l'assistant {#S5}

:::estompe ref=K22 kp=IA-102.C4:assistant montrer=0 titre="Une phrase complète"
**L'idée** : l'IA ne voit pas ton écran. Donne-lui de quoi refaire le bogue.
--- etape but="Premier morceau" ---
« Avec… »
--- etape but="Deuxième morceau" ---
« je voudrais… »
--- etape but="Troisième morceau" ---
« et je vois… »
:::

:::exemple ref=K23/3 kp=IA-102.C4:assistant pourquoi_apres=1 titre="Cinq essais au hasard, ou neuf minutes"
Un correctif prend 6 minutes. Réduire prend 9 minutes.
--- etape but="Au hasard" ---
$5 \times 6 = 30$ minutes.
--- etape but="Avec méthode" ---
$9 + 6 = 15$ minutes : tu en gagnes 15.
:::

:::carte ref=K24 kp=IA-102.C4:assistant titre="« Je suis certaine »"
Le ton est assuré. Et la preuve ?
:::

:::carte ref=K25 kp=IA-102.C4:assistant titre="La bonne conversation"
Cinq échanges, un seul correctif.
:::

:::piege ref=K26 kp=IA-102.C4:assistant confiance=oui titre="L'essai passe enfin"
L'IA a travaillé pour ton essai. Lis ce qu'elle a écrit.
--- apres ---
Comment s'en protéger ? **Garde un essai que tu ne lui montres pas.** S'il passe aussi, la réparation est sans doute vraie.
:::

:::recap refs=P4,K23/1 kp=IA-102.C4:assistant titre="Réduire, puis demander"
:::

## Comme en entretien {#S6}

:::carte ref=K28 kp=IA-102.C4:cause titre="La liste qui se souvient"
Quatre lignes, et une surprise que beaucoup de codeurs découvrent tard.
:::

:::carte ref=K30 kp=IA-102.C4:reduire titre="Des centaines de versions"
On te demande un nombre, pas une méthode.
:::

:::predire ref=K27 kp=IA-102.C4:assistant titre="Votre bogue difficile"
Prépare cette histoire avant l'entretien.
--- apres ---
Termine par **ce que tu as changé** : l'essai ajouté, la consigne plus claire. Une erreur bien racontée vaut un projet réussi.
:::

:::piege ref=K29 kp=IA-102.C4:reduire confiance=oui titre="Chez moi, ça marche"
La phrase la plus célèbre du métier.
--- apres ---
Et si le client ne peut pas tout envoyer ? Demande-lui **le plus petit exemple qui échoue**, avec des noms inventés.
:::

:::travail duree=40 titre="Un vrai bogue, réduit"
Casse ton outil exprès, ou reprends un bogue que tu as eu. Mène l'enquête jusqu'au bout, avec une IA.
--- grille ---
- Le bogue se refait à coup sûr, avec une entrée écrite.
- Le cas réduit tient en moins de cinq lignes.
- Deux causes possibles sont notées, avec ce que chacune prédit.
- Un essai a éliminé l'une des deux, avant tout correctif.
- Le cas réduit est ajouté aux essais de l'outil.
--- apres ---
Écris cette enquête en dix lignes et garde-la : c'est ta réponse à « racontez un bogue difficile ».
:::

:::recap refs=K12/1,K17/2 kp=IA-102.C4:reduire titre="Avant le correctif"
:::
