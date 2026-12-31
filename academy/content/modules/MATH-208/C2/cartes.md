## Douze œufs, des boîtes de cinq {#S1}

:::mission ref=K01 kp=MATH-208.C2:lagrange retour=S4 titre="Des boîtes toutes pleines"
La cuisine est petite. Les boîtes sont neuves. Il ne faut casser personne.
--- apres ---
**La taille d'un sous-groupe divise la taille du groupe.** Un groupe se range en paquets égaux, comme des œufs. De là sortent des interdictions, des preuves en une ligne, et le calcul de puissances énormes.
:::

:::predire ref=K02 kp=MATH-208.C2:classes titre="Des équipes égales"
Vingt-quatre personnes dans une salle. L'animateur a un sifflet et une idée.
--- apres ---
**Ranger sans reste, c'est diviser.** Pour un groupe, on ne choisit pas les équipes au hasard : on prend un sous-groupe, et on le décale. Il fait tout le travail.
:::

## Un groupe dans un groupe {#S2}

:::estompe ref=K03 kp=MATH-208.C2:sousgroupe montrer=0 titre="Le club de trois heures"
**L'idée** : dedans, on doit pouvoir ajouter et défaire sans jamais sortir.
--- etape but="Ajouter" ---
Prends les deux plus grands, et regarde où tu tombes.
--- etape but="Défaire" ---
On finit le tour. On ne recule pas.
--- etape but="Compter" ---
Commence par zéro. Il est petit, mais il a payé sa cotisation.
:::

:::piege ref=K04 kp=MATH-208.C2:sousgroupe confiance=oui titre="Le début du cadran"
Quatre heures voisines, bien serrées, avec le zéro en tête. Elles ont l'air d'une famille.
--- apres ---
**Une partie ne devient pas un groupe parce qu'elle a l'air bien rangée.** Sur une horloge, les seuls sous-groupes sont les multiples d'un diviseur. Des heures voisines n'en forment jamais un, sauf l'horloge entière.
:::

:::exemple ref=K05/3 kp=MATH-208.C2:sousgroupe pourquoi_apres=1 titre="Les multiples de 5, sur 45"
0, 5, 10, 15, et ainsi de suite jusqu'au bord.
--- etape but="Le dernier" ---
Le dernier est 40. Après lui, 45, qui est 0.
--- etape but="Combien ?" ---
$45 \div 5 = 9$, en comptant 0. Si tu comptes les nombres après 0, tu en trouves huit, et il te manque toujours le même. C'est l'erreur des piquets et des clôtures, revenue en habit du dimanche.
:::

:::carte ref=K06 kp=MATH-208.C2:sousgroupe lire=prop-test titre="Un test, une ligne"
Tu pourrais vérifier trois règles. Il fait beau dehors.
:::

:::predire ref=K07 kp=MATH-208.C2:sousgroupe titre="Le club des miroirs"
Quatre miroirs se réunissent un soir. Ils ont une carte de membre, mais pas de zéro.
--- apres ---
**Deux miroirs donnent une rotation.** Les rotations, elles, restent entre elles. Dans le groupe du carré, il y a dix sous-groupes en tout, et celui des rotations est le plus facile à voir.
:::

:::carte ref=K08 kp=MATH-208.C2:sousgroupe lire=def-engendre titre="Le petit groupe d'un seul"
Il marche toujours du même pas. Derrière lui, des traces, à égale distance.
:::

:::recap refs=P1,K05/1 kp=MATH-208.C2:sousgroupe titre="Combien sont-ils, avec zéro ?"
:::

## Des paquets de même taille {#S3}

:::carte ref=K09 kp=MATH-208.C2:classes lire=def-classe titre="Un étage plus haut"
Trois voisins prennent l'ascenseur ensemble. Ils gardent leurs distances.
:::

:::estompe ref=K10 kp=MATH-208.C2:classes montrer=0 titre="L'immeuble de douze"
**L'idée** : décale, et regarde si tu reconnais quelqu'un.
--- etape but="Quatre crans" ---
On les attendait au quatrième. Ils sont redescendus au rez-de-chaussée.
--- etape but="Un seul en commun ?" ---
Essaie de donner deux adresses à la même personne.
--- etape but="Le nombre d'étages" ---
Douze habitants, trois par étage.
:::

:::piege ref=K11 kp=MATH-208.C2:classes confiance=oui titre="« C'est H, décalé »"
Il a raison sur la taille. Il a raison sur les écarts. Il manque quelqu'un à l'entrée.
--- apres ---
**Une classe a la forme du sous-groupe, sans le neutre.** Un plan qui passe par zéro est un espace vectoriel. Un plan parallèle, à côté, n'en est pas un. C'est la même idée.
:::

:::exemple ref=K12/3 kp=MATH-208.C2:classes pourquoi_apres=1 titre="36 éléments, paquets de 4"
Trente-six personnes, des tables de quatre, et pas une chaise de trop.
--- etape but="Partager" ---
$36 \div 4 = 9$ classes.
--- etape but="Lire le résultat" ---
Le sous-groupe est une de ces neuf classes. Les huit autres sont ses copies. Et si tu avais trouvé un nombre à virgule, c'est que ton sous-groupe n'en était pas un.
:::

:::carte ref=K13 kp=MATH-208.C2:classes titre="Pourquoi la même taille ?"
On pourrait craindre que deux voisins arrivent sur la même chaise.
:::

:::predire ref=K14 kp=MATH-208.C2:classes titre="Un élément en commun"
Deux paquets se frôlent. Un seul élément hésite entre les deux.
--- apres ---
**Se toucher, c'est être égal.** « Être dans la même classe » est une relation d'équivalence. Ses paquets ne se chevauchent jamais, et ils couvrent tout.
:::

:::recap refs=P2,K12/1 kp=MATH-208.C2:classes titre="Compter les paquets"
:::

## La taille divise {#S4}

:::predire ref=K15 kp=MATH-208.C2:lagrange titre="Cinq dans douze"
Tu ne connais pas le groupe. Tu sais seulement qu'il a douze éléments.
--- apres ---
**Le théorème de Lagrange répond sans regarder.** Il vaut pour tous les groupes finis, même ceux que personne n'a jamais dessinés. C'est sa force : une division remplace une recherche.
:::

:::estompe ref=K16 kp=MATH-208.C2:lagrange montrer=0 titre="Sept, et tout s'éclaire"
**L'idée** : la taille du petit groupe de $a$ divise sept.
--- etape but="Une contrainte" ---
Le petit groupe de $a$ est un sous-groupe. Tu connais la règle.
--- etape but="Deux possibilités" ---
Sept n'a que deux diviseurs. L'un des deux est déjà pris par $e$.
--- etape but="La conclusion" ---
Sept puissances différentes, pour sept places.
:::

:::exemple ref=K17/3 kp=MATH-208.C2:lagrange pourquoi_apres=1 titre="Les tailles permises, dans 24"
Vingt-quatre éléments. On dresse la liste des invités possibles.
--- etape but="Les diviseurs, par deux" ---
$1 \times 24$, $2 \times 12$, $3 \times 8$, $4 \times 6$.
--- etape but="Le compte" ---
Huit tailles permises, seize interdites. Permis ne veut pas dire présent : il faut encore aller voir. Mais on ne perd plus de temps avec 5, 7 ou 9.
:::

:::manipuler ref=K18 kp=MATH-208.C2:lagrange modele=fonction famille=affine m=6 p=0 x=1 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=72 niveau=48 nom_x="classes" nom_y="éléments rangés" sans=formule masquer=antecedent titre="Ranger, six par six"
On remplit la première boîte. Elle contient le neutre. Puis la suivante.
:::

:::carte ref=K19 kp=MATH-208.C2:lagrange lire=prop-lagrange titre="La preuve en morceaux"
Quatre lignes mélangées. La dernière contient un signe « fois », et elle en est fière.
:::

:::piege ref=K20 kp=MATH-208.C2:lagrange confiance=oui titre="« Donc il y en a un »"
Il a trouvé que six était permis. Il cherche déjà les six éléments.
--- apres ---
**La réciproque est fausse.** Quand la taille est un nombre premier $p$ qui divise celle du groupe, un théorème de Cauchy garantit un sous-groupe. Pour 6, qui n'est pas premier, rien n'est promis.
:::

:::recap refs=P3,K17/1 kp=MATH-208.C2:lagrange titre="Les tailles permises"
:::

## Une puissance énorme, sans calculer {#S5}

:::predire ref=K21 kp=MATH-208.C2:fermat titre="Sans calculer"
Six éléments sur ce petit cadran. L'un d'eux est monté à la puissance six, et il a le vertige.
--- apres ---
**Élevé à la taille du groupe, tout élément revient au neutre.** Dans un groupe à $N$ éléments, $a^N = e$. Le petit théorème de Fermat est ce résultat, pour les nombres de 1 à $p - 1$.
:::

:::estompe ref=K22 kp=MATH-208.C2:fermat montrer=0 titre="Cent fois deux"
**L'idée** : l'exposant vit sur sa propre horloge, plus petite d'une heure.
--- etape but="Quand revient-on ?" ---
Treize heures, et le zéro est resté dehors.
--- etape but="L'exposant" ---
Cent, rangé par douzaines.
--- etape but="Le résultat" ---
Quatre petites multiplications par deux.
:::

:::carte ref=K23 kp=MATH-208.C2:fermat lire=prop-fermat titre="Le mot « premier »"
Dans un théorème, chaque mot paie son loyer. Celui-ci a l'air de ne rien faire.
:::

:::exemple ref=K24/3 kp=MATH-208.C2:fermat pourquoi_apres=1 titre="$6^{50}$, sur 17 heures"
Un nombre de trente-neuf chiffres frappe à la porte d'une petite horloge.
--- etape but="L'exposant" ---
On divise par 16 : $50 = 3 \times 16 + 2$.
--- etape but="La puissance" ---
$6^2 = 36$, et $36 = 2 \times 17 + 2$. La réponse est 2. L'exposant se range par paquets de 16, et le résultat par paquets de 17. Les mélanger est l'erreur la plus fréquente du chapitre.
:::

:::piege ref=K25 kp=MATH-208.C2:fermat confiance=oui titre="Le tricheur"
Il a passé l'examen des nombres premiers. Il a une belle note. Il transpire un peu.
--- apres ---
**« Si $p$ est premier, alors » ne dit pas « seulement si ».** Certains nombres, comme 561, trompent même tous les $a$ qui n'ont pas de diviseur commun avec eux. Les tests sérieux ajoutent une vérification.
:::

:::carte ref=K26 kp=MATH-208.C2:fermat titre="Un million de pas"
La machine est courageuse. Mais tu peux lui éviter presque tout le chemin.
:::

:::recap refs=P4,K24/1 kp=MATH-208.C2:fermat titre="D'abord l'exposant"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-208.C2:sousgroupe titre="« Un sous-groupe, c'est quoi ? »"
Une petite question, pour commencer. Les petites questions sont celles où l'on glisse.
--- apres ---
**Une phrase, un test, un exemple.** La définition montre que tu sais, le test que tu sais faire, et l'exemple que tu n'as pas appris par cœur.
:::

:::carte ref=K28 kp=MATH-208.C2:classes titre="Personne dehors"
On te demande si un élément pourrait rester sans abri. Il pleut.
:::

:::piege ref=K29 kp=MATH-208.C2:lagrange confiance=oui titre="« Attendez, je regarde »"
Huit éléments, une longue table, et une craie toute neuve qui n'attend que cela.
--- apres ---
**Lagrange d'abord.** Devant une question sur la taille ou l'ordre, divise avant de chercher. Souvent, il ne reste plus rien à chercher.
:::

:::carte ref=K30 kp=MATH-208.C2:fermat titre="« À quoi ça sert ? »"
Il l'a dit gentiment. Il a payé son café avec son téléphone, juste avant d'entrer.
:::

:::recap refs=K24/2 kp=MATH-208.C2:fermat titre="Encore une puissance"
:::
