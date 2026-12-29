## Le bug qui se tait {#S1}

:::mission ref=K01 kp=INFO-102.C3:silence retour=S5 titre="Rouge, ou silencieux ?"
Tes programmes vont se tromper. Ceux des meilleurs aussi. Tous les jours.
--- apres ---
Un programmeur passe plus de temps à chercher des bugs qu'à écrire. Ce n'est pas de la malchance : c'est le métier. Et cela s'apprend, avec des outils simples.
:::

:::predire ref=K02 kp=INFO-102.C3:tableau titre="L'échange raté"
Quatre lignes, et déjà un bug.
--- apres ---
Lire un programme, ce n'est pas deviner ce que son auteur voulait. C'est suivre ce que la machine **fait**.
:::

## Jouer à l'ordinateur {#S2}

:::carte ref=K03 kp=INFO-102.C3:tableau lire=def-trace titre="Un verre vide"
Où ranger l'ancienne valeur, avant qu'elle ne disparaisse ?
:::

:::exemple ref=K04/1 kp=INFO-102.C3:tableau pourquoi_apres=1 titre="Le tableau des variables"
Exemple : `x = 4`, `y = 3`. À chaque tour : `x = x + y`, puis `y = y - 1`.
--- etape but="Tour 1" ---
`x` vaut 4 + 3 = 7, et `y` vaut 2.
--- etape but="Tour 2" ---
`x` vaut 7 + 2 = 9, et `y` vaut 1.
--- etape but="Tour 3" ---
`x` vaut 9 + 1 = 10, et `y` vaut 0.
:::

:::estompe ref=K05 kp=INFO-102.C3:tableau montrer=0 titre="Trois variables"
**L'idée** : une ligne par tour, et l'on ne saute rien.
--- etape but="Tour 1" ---
`c` = 1 + 1 = 2. Puis `a` = 1, `b` = 2.
--- etape but="Tour 2" ---
`c` = 1 + 2 = 3. Puis `a` = 2, `b` = 3.
--- etape but="Tour 3" ---
`c` = 2 + 3 = 5. Puis `a` = 3, `b` = 5.
:::

:::piege ref=K06 kp=INFO-102.C3:tableau confiance=oui titre="Les mêmes lignes"
Seul l'ordre a changé.
--- apres ---
Mettre ses chaussettes puis ses chaussures, ou l'inverse : les mêmes gestes, un autre résultat.
:::

:::recap refs=P1,K04/2 kp=INFO-102.C3:tableau titre="À la main"
:::

## Ce que Python te dit {#S3}

:::classer ref=K07 kp=INFO-102.C3:message titre="Trois messages"
C'est de l'anglais, mais toujours les mêmes mots.
:::

:::carte ref=K08 kp=INFO-102.C3:message lire=met-message titre="Par où commencer ?"
Un message rouge fait peur une seconde. Ensuite, il t'aide.
:::

:::carte ref=K10 kp=INFO-102.C3:message titre="Une lettre de moins"
Un programme peut être faux **sans** message. Regarde bien.
:::

:::piege ref=K09 kp=INFO-102.C3:message confiance=oui titre="La ligne montrée du doigt"
Python s'arrête quelque part. Est-ce là qu'il faut corriger ?
--- apres ---
La ligne du message, c'est le lieu de l'accident. La cause est souvent quelques lignes plus haut. Remonte le chemin de la variable.
:::

:::carte ref=K11 kp=INFO-102.C3:message titre="Du texte déguisé"
Vingt, ou « 20 » ?
:::

:::predire ref=K12 kp=INFO-102.C3:message titre="Une case de trop"
La liste a trois éléments. La boucle fait quatre tours.
--- apres ---
Un programme qui s'arrête en route a déjà fait une partie du travail. Avec un vrai fichier, cela peut laisser des dégâts.
:::

:::carte ref=K13 kp=INFO-102.C3:message titre="Pour toutes les listes"
Ne compte pas à sa place.
:::

:::recap refs=P2,K14 kp=INFO-102.C3:message titre="Lire l'erreur"
:::

## L'espion {#S4}

:::carte ref=K15 kp=INFO-102.C3:espion titre="Où le placer ?"
Une seule ligne ajoutée, et le programme te raconte ce qu'il fait.
:::

:::carte ref=K16 kp=INFO-102.C3:espion lire=def-espion titre="Lire un espion"
Chaque ligne affichée est une ligne de ton tableau.
:::

:::carte ref=K17 kp=INFO-102.C3:espion titre="Pose ton espion"
Le numéro du tour, puis la valeur que tu soupçonnes.
:::

:::carte ref=K18 kp=INFO-102.C3:espion titre="L'enquête"
L'espion a parlé. À toi de conclure.
:::

:::recap refs=P3,K19/1 kp=INFO-102.C3:espion titre="Entre deux lignes"
:::

## Sans un bruit {#S5}

:::carte ref=K20 kp=INFO-102.C3:silence titre="La moyenne fausse"
Le voilà, le bug du début : aucun message, et un nombre faux.
:::

:::estompe ref=K21 kp=INFO-102.C3:silence montrer=2 titre="Il fait froid"
**L'idée** : chercher ce que le programme suppose sans le dire.
--- etape but="Trouver l'hypothèse cachée" ---
Partir de 0, c'est supposer qu'une température dépasse 0.
--- etape but="La remplacer par un fait" ---
Le premier élément de la liste, lui, existe vraiment.
--- etape but="Vérifier" ---
De −5, on passe à −2, et l'on y reste.
:::

:::carte ref=K23 kp=INFO-102.C3:silence titre="Juste à la limite"
Une note tombe pile sur 10.
:::

:::piege ref=K24 kp=INFO-102.C3:silence confiance=oui titre="Toujours le week-end"
En français, la phrase est correcte.
--- apres ---
Python ne comprend pas l'intention. De chaque côté de `or`, il faut une question **complète**.
:::

:::carte ref=K22 kp=INFO-102.C3:silence titre="Attaquer son propre programme"
Ton but n'est pas de montrer qu'il marche. C'est de le casser.
:::

:::recap refs=P4,K32/1 kp=INFO-102.C3:silence titre="De combien se trompe-t-il ?"
:::

## Chercher comme un détective {#S6}

:::predire ref=K25/1 kp=INFO-102.C3:methode titre="Mille lignes"
Tout relire prendrait la journée.
--- apres ---
Un `print` au milieu : si la valeur est déjà fausse, le bug est avant. Sinon, il est après. Et l'on recommence, sur la moitié qui reste.
:::

:::carte ref=K26 kp=INFO-102.C3:methode lire=met-chercher titre="Dans l'ordre"
Le réflexe du débutant : changer des choses au hasard.
:::

:::piege ref=K27 kp=INFO-102.C3:methode confiance=oui titre="Trois changements d'un coup"
Et miracle, ça marche.
--- apres ---
Une chose à la fois. Si elle ne change rien, tu la remets comme avant.
:::

:::carte ref=K28 kp=INFO-102.C3:methode titre="36 fois plus riche"
Avant de lire le programme, demande-toi : quel résultat est **possible** ?
:::

:::recap refs=P5,K25/2 kp=INFO-102.C3:methode titre="Couper en deux"
:::

## Comme un quant {#S7}

:::carte ref=K30 kp=INFO-102.C3:silence titre="Dix de plus, dix de moins"
Le résultat est rond. Il est même rassurant.
:::

:::carte ref=K31 kp=INFO-102.C3:methode titre="Trop beau"
Ton écran affiche une fortune.
:::

:::carte ref=K29/1 kp=INFO-102.C3:tableau titre="Le plus grand perd le plus petit"
Écris les couples, sans en sauter un.
:::

:::carte ref=K32/2 kp=INFO-102.C3:silence titre="Toujours divisé par trois"
Le nombre écrit en dur a encore frappé.
:::

:::recap refs=K29/2,K19/2,K04/3 kp=INFO-102.C3:tableau titre="Trois lectures"
:::
