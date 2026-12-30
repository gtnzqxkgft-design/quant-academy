## Le dossier de quelqu'un d'autre {#S1}

:::mission ref=K01 kp=INFO-206.C1:ranger retour=S2 titre="vrai_final.py"
La personne qui l'a écrit est partie. Le rapport est attendu à vingt heures.
--- apres ---
**Un projet se juge à une question : quelqu'un d'autre peut-il le refaire ?** Ce qui est reçu, ce qui est écrit et ce qui est fabriqué vivent dans trois endroits. Une seule commande relie le tout.
:::

:::predire ref=K02 kp=INFO-206.C1:commande titre="Six programmes, un ordre"
Cela marche depuis trois mois, sans un accroc.
--- apres ---
**Un oubli ne fait aucun bruit.** Une commande unique n'oublie rien, et elle s'arrête dès qu'une étape échoue.
:::

## Séparer ce qui se garde {#S2}

:::exemple ref=K03/3 kp=INFO-206.C1:ranger pourquoi_apres=1 titre="Cinq cents fichiers"
500 fichiers, dont 15 reçus d'un fournisseur.
--- etape but="Ce qui se refait" ---
$500 - 15 = 485$ fichiers.
--- etape but="En part" ---
$485 / 500 = 97$ %. Presque tout le dossier peut disparaître ce soir, si le code et les 15 fichiers sont en sûreté.
:::

:::classer ref=K04 kp=INFO-206.C1:ranger titre="Quatre dossiers"
Trois fichiers cherchent leur place.
:::

:::carte ref=K05 kp=INFO-206.C1:ranger titre="Un prix à 0,01 €"
La veille, il valait cent fois plus. Tout le monde voit l'erreur.
:::

:::carte ref=K06 kp=INFO-206.C1:ranger lire=def-dossiers titre="Effacer sans trembler"
Le grand ménage, en trois lignes.
:::

:::piege ref=K07 kp=INFO-206.C1:ranger confiance=oui titre="« Au cas où »"
Quarante graphiques, tous presque pareils.
--- apres ---
Et un rapport déjà envoyé à un client ? **Celui-là se garde.** Il est devenu un document : range-le à part, avec sa date et la version du code.
:::

:::recap refs=P1,K03/1 kp=INFO-206.C1:ranger titre="Garder, ou refaire"
:::

## Qui a besoin de qui {#S3}

:::exemple ref=K08/3 kp=INFO-206.C1:liens pourquoi_apres=1 titre="Douze modules"
Douze modules, et chacun appelle tous les autres.
--- etape but="Autour de chacun" ---
11 autres modules.
--- etape but="Sans compter deux fois" ---
$12 \times 11 / 2 = 66$ liens. Personne ne garde 66 liens en tête. Un bon découpage en laisse une douzaine.
:::

:::carte ref=K09 kp=INFO-206.C1:liens titre="Dans quel ordre ?"
Cinq étapes, du fichier au rapport.
:::

:::classer ref=K10 kp=INFO-206.C1:liens figure=etapes titre="Que faut-il refaire ?"
Trois changements, et trois réponses différentes.
:::

:::estompe ref=K12 kp=INFO-206.C1:liens montrer=2 titre="Suivre les flèches"
**L'idée** : on part de l'étape changée, et on suit chaque flèche une fois.
--- etape but="La file" ---
Les étapes à visiter.
--- etape but="La mémoire" ---
Une étape déjà vue ne se visite pas deux fois.
--- etape but="La suite" ---
Où mène cette étape ?
:::

:::carte ref=K11 kp=INFO-206.C1:liens titre="L'un dans l'autre"
Deux fichiers qui se tiennent par la main.
:::

:::carte ref=K13 kp=INFO-206.C1:liens titre="Un module aveugle"
Il ne sait même pas que des fichiers existent.
:::

:::piege ref=K14 kp=INFO-206.C1:liens confiance=oui titre="« On trouve tout »"
Deux mille lignes, une barre de défilement minuscule.
--- apres ---
Par où commencer le découpage ? **Par les calculs.** Sors une fonction, écris son test, relance tout. Puis la suivante. Un projet se découpe en marchant.
:::

:::recap refs=P2,K08/1 kp=INFO-206.C1:liens titre="Les liens"
:::

## Une seule commande {#S4}

:::exemple ref=K15/3 kp=INFO-206.C1:commande pourquoi_apres=1 titre="Ne pas tout refaire"
Lecture 300 s, nettoyage 30 s, calcul 15 s, rapport 3 s. Le nettoyage change.
--- etape but="Ce qui n'a pas bougé" ---
La lecture : 300 secondes épargnées.
--- etape but="Le reste" ---
$30 + 15 + 3 = 48$ secondes. On garde le résultat de chaque étape dans un fichier, et l'on repart du bon.
:::

:::manipuler modele=fonction famille=affine ref=K16 kp=INFO-206.C1:commande m=12 p=-180 x=0 x_min=0 x_max=30 x_pas=1 nom_x="rapports" nom_y="minutes gagnées" sans=formule masquer=racines nom_zero="ni gain, ni perte" titre="Le temps regagné"
Avance de rapport en rapport. Quand passes-tu au-dessus de zéro ?
--- apres ---
**Trois semaines de rapports quotidiens, et la commande est remboursée.** Le vrai gain est ailleurs : elle fait la même chose le jour où tu es malade.
:::

:::carte ref=K17 kp=INFO-206.C1:commande titre="Une étape échoue"
La deuxième étape rend une mauvaise nouvelle.
:::

:::carte ref=K18 kp=INFO-206.C1:commande titre="Deux fois de suite"
Le doigt a glissé. La commande est repartie.
:::

:::estompe ref=K19 kp=INFO-206.C1:commande montrer=2 titre="Une clé, une ligne"
**L'idée** : une ligne qui a la même clé remplace l'ancienne.
--- etape but="Le parcours" ---
Chaque ligne a une clé et un prix.
--- etape but="Le résultat" ---
La base, dans l'ordre des clés.
--- etape but="Le rangement" ---
Que faire si la clé existe déjà ?
:::

:::piege ref=K20 kp=INFO-206.C1:commande confiance=oui titre="« Seulement la dernière »"
Trois secondes au lieu de trois minutes. Tentant.
--- apres ---
Comment savoir si une étape d'avant a changé ? **On compare les dates des fichiers**, ou leur empreinte. Un petit outil le fait à ta place, et ne relance que le nécessaire.
:::

:::recap refs=P3,K15/1 kp=INFO-206.C1:commande titre="La commande"
:::

## Les réglages hors du code {#S5}

:::exemple ref=K21/3 kp=INFO-206.C1:reglages pourquoi_apres=1 titre="Cent vingt essais"
6 durées, 5 seuils, 4 marchés.
--- etape but="Le compte" ---
$6 \times 5 \times 4 = 120$ essais.
--- etape but="La conséquence" ---
Une boucle lit les réglages et lance chaque essai. Et 120 essais, c'est aussi 120 occasions d'avoir de la chance : on les garde tous.
:::

:::classer ref=K22 kp=INFO-206.C1:reglages titre="Code, réglages, ou nulle part ?"
Trois informations, trois places.
:::

:::carte ref=K23 kp=INFO-206.C1:reglages titre="Chez moi, ça marche"
Un chemin, écrit en entier.
:::

:::carte ref=K24 kp=INFO-206.C1:reglages titre="Par défaut"
On ne change qu'un réglage. Les autres restent.
:::

:::carte ref=K25 kp=INFO-206.C1:reglages titre="Lire un réglage"
Deux nombres, dans un petit texte.
:::

:::piege ref=K26 kp=INFO-206.C1:reglages confiance=oui titre="Le résultat perdu"
La courbe était magnifique. C'était mardi, ou mercredi.
--- apres ---
Qu'écrire à côté d'un résultat ? **La date, la version du code, les réglages et le nom du fichier de données.** Quatre lignes, écrites par le programme.
:::

:::recap refs=P4,K21/1 kp=INFO-206.C1:reglages titre="Les réglages"
:::

## Comme un quant {#S6}

:::predire ref=K27 kp=INFO-206.C1:ranger titre="« Que perdez-vous ? »"
La question arrive en fin d'entretien, l'air de rien.
--- apres ---
Fais l'essai sur ton propre projet : **clone-le dans un dossier vide, et lance la commande.** Ce qui manque est ce que tu aurais perdu.
:::

:::predire ref=K28 kp=INFO-206.C1:liens titre="« Votre découpage ? »"
Il a ouvert ton dépôt sur son écran.
--- apres ---
Entraîne-toi à dire chaque module **en une phrase, sans le mot « et »**. Si le « et » revient, le module fait deux choses.
:::

:::carte ref=K29 kp=INFO-206.C1:commande titre="« Que dois-je taper ? »"
Un terminal ouvert, un curseur qui clignote.
:::

:::carte ref=K30 kp=INFO-206.C1:reglages titre="« Pourquoi 2,5 ? »"
Son doigt s'est arrêté sur une ligne.
:::

:::recap refs=K03/2,K15/2 kp=INFO-206.C1:commande titre="Avant de partir"
:::
