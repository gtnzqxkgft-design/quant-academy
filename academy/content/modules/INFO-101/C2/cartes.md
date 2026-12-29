## Un nom peut changer de valeur {#S1}

:::mission ref=K01 kp=INFO-101.C2:convertir retour=S3 titre="Trois actions, 118 millions"
Le nombre affiché a l'air sérieux, et il est absurde. À la fin de la section 3, tu sauras réparer ce programme en ajoutant un seul mot.
--- apres ---
Un fichier envoie toujours du texte. Avant de calculer, on convertit : `int(prix) * 3` donne 354 €. Sans ce mot, Python ne prévient pas.
:::

:::predire ref=K02 kp=INFO-101.C2:suivre titre="Le même nom, des deux côtés"
En maths, « stock = stock + 5 » n'a aucun sens. En Python, c'est une ligne très courante.
--- apres ---
`=` range. Python calcule d'abord ce qui est **à droite**, avec l'ancienne valeur. Puis il range le résultat sous le nom de gauche.
:::

:::carte ref=K03 kp=INFO-101.C2:suivre lire=def-variable titre="Acheter, puis vendre"
Un nom garde **une seule** valeur : la dernière rangée. Pour suivre un programme, note cette valeur après chaque ligne.
:::

:::carte ref=K04 kp=INFO-101.C2:suivre titre="Échanger deux valeurs"
Deux verres pleins à échanger : il en faut un troisième. En Python, c'est pareil.
:::

:::predire ref=K05 kp=INFO-101.C2:suivre titre="Les raccourcis"
Mettre à jour un nom est si fréquent que Python a une écriture courte.
--- apres ---
`+=` ajoute, `-=` enlève, `*=` multiplie. Le signe du calcul vient **avant** le `=`.
:::

:::carte ref=K06 kp=INFO-101.C2:suivre titre="Une page blanche"
Trois lignes, et le raccourci que tu viens de voir.
:::

:::recap refs=K34/1 kp=INFO-101.C2:suivre titre="Sans regarder"
:::

## Quatre sortes de valeurs {#S2}

:::predire ref=K07 kp=INFO-101.C2:types titre="Le point qu'on n'attendait pas"
Le compte est rond. Regarde bien ce que Python écrit quand même.
--- apres ---
Python distingue les **entiers** (`int`) et les **nombres à virgule** (`float`). La barre `/` fabrique toujours un `float`.
:::

:::exemple ref=K08 kp=INFO-101.C2:types pourquoi_apres=2 titre="Reconnaître un type"
Chaque valeur a un type. Pose-toi trois questions, dans l'ordre.
--- etape but="Y a-t-il des guillemets ?" ---
Oui : c'est un texte, `str`. Même si l'on voit un nombre dedans.
--- etape but="Est-ce la réponse à une question ?" ---
`3 > 2` répond `True` ou `False` : c'est un `bool`.
--- etape but="Y a-t-il un point ?" ---
Oui, `float`. Non, `int`.
:::

:::carte ref=K09 kp=INFO-101.C2:types lire=def-types titre="Une question à Python"
Tu connais `=`, qui range. Voici `==`, qui **demande**. Rien n'est rangé : Python répond.
:::

:::piege ref=K10 kp=INFO-101.C2:types confiance=oui titre="Trente centimes"
Dix centimes et vingt centimes. Un enfant répondrait.
--- apres ---
Ne compare jamais deux `float` avec `==`. Demande plutôt si l'écart est minuscule : `abs(a - b) < 0.000001`. `abs` enlève le signe.
:::

:::carte ref=K11 kp=INFO-101.C2:types lire=prop-type-resultat titre="Le point est contagieux"
Un entier et un nombre à virgule se rencontrent dans une multiplication.
:::

:::recap refs=P1,P2 kp=INFO-101.C2:types titre="Sans regarder"
:::

## Du texte au nombre {#S3}

:::predire ref=K12 kp=INFO-101.C2:convertir titre="Cinq plus trois"
Regarde les guillemets avant de répondre.
--- apres ---
Un même signe change de travail selon le type. Entre deux nombres, `+` additionne. Entre deux textes, il **colle**.
:::

:::carte ref=K13 kp=INFO-101.C2:convertir lire=def-conversions titre="Réparer le total de ta mission"
Un fichier envoie toujours du texte. À toi de le transformer avant de calculer.
:::

:::piege ref=K14 kp=INFO-101.C2:convertir titre="La virgule française"
Le mot est le bon : `float` lit les nombres à virgule. Pourtant, Python s'arrête.
--- apres ---
Un export français écrit `118,40`. Python attend `118.40`. Remplace la virgule **avant** de convertir.
:::

:::estompe ref=K15 kp=INFO-101.C2:convertir montrer=2 titre="Un vrai prix de fichier"
Trois gestes, toujours dans cet ordre.
--- etape but="Nettoyer le texte" ---
La virgule devient un point.
--- etape but="Convertir" ---
`float` s'il y a des centimes, `int` pour un entier.
--- etape but="Calculer" ---
Seulement maintenant.
:::

:::piege ref=K16 kp=INFO-101.C2:convertir confiance=oui titre="3,9 devient…"
Deux conversions. L'une des deux surprend presque tout le monde.
--- apres ---
`int` **coupe**. Pour arrondir au plus proche, écris `round(3.9)` : 4.
:::

:::carte ref=K17 kp=INFO-101.C2:convertir titre="Remettre dans l'ordre"
Le même programme, en morceaux. Demande-toi ce que chaque ligne a besoin de connaître.
:::

:::recap refs=K36/1,P3 kp=INFO-101.C2:convertir titre="Sans regarder"
:::

## Calculer dans le bon ordre {#S4}

:::predire ref=K18 kp=INFO-101.C2:calculer titre="Des œufs et des boîtes"
Deux signes que tu n'as jamais vus sur une calculatrice.
--- apres ---
`//` : combien de fois **en entier**. `%` : ce qui **reste**. Ici, `%` n'a rien à voir avec un pourcentage.
:::

:::carte ref=K19/1 kp=INFO-101.C2:calculer lire=def-division-entiere titre="Combien d'actions entières ?"
On n'achète pas un quart d'action partout. `//` répond exactement à cette question.
:::

:::carte ref=K20/1 kp=INFO-101.C2:calculer lire=prop-reste titre="Et l'argent qui reste ?"
Le reste est toujours plus petit que le prix d'une action. Sinon, tu en achèterais une de plus.
:::

:::carte ref=K21 kp=INFO-101.C2:calculer titre="Les deux, dans un programme"
Ton budget entre, deux nombres sortent. Change le budget pour voir.
:::

:::piege ref=K22 kp=INFO-101.C2:calculer confiance=oui titre="Une hausse de 5 300 %"
Le stagiaire est sûr de lui. Le programme ne signale rien.
--- apres ---
Python suit l'ordre des maths : parenthèses, puissance, `*` et `/`, enfin `+` et `-`. Il ne devine pas ton intention.
:::

:::estompe ref=K23 kp=INFO-101.C2:calculer montrer=2 titre="Réparer la hausse"
Une hausse se calcule en deux temps.
--- etape but="L'écart" ---
Prix d'après, moins prix d'avant : 4 €.
--- etape but="Protéger cet écart" ---
Des parenthèses, pour qu'il soit calculé en premier.
--- etape but="Comparer au départ" ---
Diviser par le prix d'avant.
:::

:::piege ref=K35 kp=INFO-101.C2:calculer confiance=oui titre="Avec un signe moins"
Rare, mais les examinateurs l'adorent. Prends ton temps.
--- apres ---
`//` va toujours vers l'entier **du dessous**. Et la puissance passe avant le signe moins : pour le carré de −3, écris `(-3) ** 2`.
:::

:::recap refs=K24/1,P4 kp=INFO-101.C2:calculer titre="Sans regarder"
:::

## Une phrase lisible {#S5}

:::predire ref=K25 kp=INFO-101.C2:phrase titre="Un pourcentage tout seul"
Tu sais ouvrir un trou dans une phrase, avec `f`. Après le nom, deux-points donnent une consigne d'écriture : un **format**.
--- apres ---
`:.1%` multiplie par 100, garde une décimale et ajoute `%`. Ne multiplie donc pas toi-même.
:::

:::carte ref=K26 kp=INFO-101.C2:phrase lire=def-fstring titre="Des euros et des centimes"
`:.2f` écrit un nombre avec deux décimales. Le 2 est le nombre de chiffres après le point.
:::

:::piege ref=K27 kp=INFO-101.C2:phrase titre="Arrondi, ou pas ?"
`:.0f` demande zéro décimale. Puis le programme affiche `x` tout seul.
--- apres ---
Un format change **l'affichage**, jamais la valeur. Garde tous les chiffres pour calculer, arrondis seulement pour montrer.
:::

:::carte ref=K28 kp=INFO-101.C2:calculer titre="Ton portefeuille"
Exemple fictif : 40 actions A, une ligne B, un peu d'argent de côté. Garde ce programme, tu l'agrandiras au prochain chapitre.
:::

:::recap refs=K37/1,P5 kp=INFO-101.C2:phrase titre="Sans regarder"
:::

## Comme en entretien {#S6}

:::carte ref=K29 kp=INFO-101.C2:types titre="Un signe, ou deux ?"
La question paraît trop facile. Elle sert à voir si tu expliques clairement.
:::

:::pont ref=K30 kp=INFO-101.C2:types domaine=finance titre="Compter en centimes"
Tu as vu que 0,1 + 0,2 ne tombe pas juste. Une banque ne peut pas s'en contenter.
--- apres ---
Quand tu calcules des rendements, un `float` suffit largement. Pour tenir des comptes au centime, on utilise des entiers.
:::

:::carte ref=K31 kp=INFO-101.C2:calculer lire=def-priorites titre="Trouver la phrase fausse"
Trois affirmations dites avec assurance. Vérifie-les une par une.
:::

:::carte ref=K32 kp=INFO-101.C2:convertir titre="Ce qui doit t'inquiéter"
On ne te demande pas de coder. On veut savoir où tu regardes.
:::

:::recap refs=K33,P6 kp=INFO-101.C2:phrase titre="Sans regarder"
:::
