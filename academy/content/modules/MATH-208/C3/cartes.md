## La preuve par neuf {#S1}

:::mission ref=K01 kp=MATH-208.C3:morphisme retour=S2 titre="Une multiplication douteuse"
Quelqu'un a posé l'opération à la main, sur un coin de nappe. Tu n'as pas envie de la refaire.
--- apres ---
**Oublier presque tout, et garder juste ce qui sert.** La preuve par neuf remplace un nombre par son reste, et le reste suit toujours les calculs. Une telle traduction s'appelle un morphisme.
:::

:::predire ref=K02 kp=MATH-208.C3:noyau titre="Deux chiffres échangés"
La fatigue, l'encre qui bave, un 8 et un 0 qui changent de place.
--- apres ---
**Ce que l'on oublie a une forme précise.** C'est un sous-groupe, le noyau. Connaître un outil, c'est connaître sa liste d'aveuglements.
:::

## Traduire sans trahir {#S2}

:::classer ref=K03 kp=MATH-208.C3:morphisme titre="Qui respecte l'addition ?"
Trois traducteurs se présentent. Essaie-les avec de très petits nombres, comme 0 et 1.
:::

:::piege ref=K04 kp=MATH-208.C3:morphisme confiance=oui titre="Le neutre en voyage"
Il a une petite valise vide. Il demande où est sa chambre.
--- apres ---
**Neutre sur neutre, inverse sur inverse.** Ces deux règles ne sont pas dans la définition. Elles se démontrent en une ligne, à partir de $f(ab) = f(a)f(b)$.
:::

:::exemple ref=K05/3 kp=MATH-208.C3:morphisme pourquoi_apres=1 titre="$f(1) = 4$, sur 9 heures"
On ne t'a donné qu'un seul mot du dictionnaire. C'était le bon.
--- etape but="Traduire chaque 1" ---
$8 = 1 + 1 + \ldots + 1$, donc $f(8) = 8 \times 4 = 32$.
--- etape but="Enlever les tours" ---
$32 = 3 \times 9 + 5$. La réponse est 5. Qui connaît l'image du générateur connaît tout le morphisme.
:::

:::manipuler ref=K06 kp=MATH-208.C3:morphisme modele=fonction famille=exponentielle u0=1 taux=1 x=1 x_min=0 x_max=7 x_pas=1 y_min=0 y_max=130 niveau=64 nom_x="x" nom_y="2 puissance x" sans=formule masquer=antecedent titre="Additionner en bas, multiplier en haut"
Fais deux pas en bas, puis trois. En haut, le nombre a été multiplié par quatre, puis par huit.
:::

:::predire ref=K07 kp=MATH-208.C3:morphisme titre="Que savent les signes ?"
Deux nombres cachés derrière un rideau. On ne voit dépasser que leurs signes.
--- apres ---
**On oublie bien par rapport à une loi, jamais dans l'absolu.** Le signe est un morphisme pour la multiplication des nombres non nuls. Pour l'addition, il ne vaut rien.
:::

:::carte ref=K08 kp=MATH-208.C3:morphisme lire=def-morphisme titre="Un voyage plus court"
Il lui fallait six pas pour rentrer. On l'a traduit dans une autre langue.
:::

:::recap refs=P1,K05/1 kp=MATH-208.C3:morphisme titre="Un seul mot du dictionnaire"
:::

## Ce que l'on oublie {#S3}

:::carte ref=K09 kp=MATH-208.C3:noyau lire=def-noyau titre="Ceux que l'on ne voit plus"
Ils passent devant le contrôle, un par un. L'appareil affiche zéro.
:::

:::estompe ref=K10 kp=MATH-208.C3:noyau montrer=0 titre="Quatre fois $x$"
**L'idée** : écris les douze réponses. C'est court, et cela se répète.
--- etape but="Une valeur" ---
Vingt, sur un cadran qui s'arrête à douze.
--- etape but="Les disparus" ---
Cherche ceux dont le quadruple fait un tour complet, ou deux, ou trois.
--- etape but="Les rescapés" ---
Compte les réponses différentes, pas les questions.
:::

:::piege ref=K11 kp=MATH-208.C3:noyau confiance=oui titre="Un petit noyau"
Il tient la poubelle à bout de bras. Elle est presque vide. Il a l'air inquiet.
--- apres ---
**Petit noyau, bonne mémoire.** Noyau réduit au neutre : la fonction ne confond personne, on dit qu'elle est injective. Noyau énorme : elle confond presque tout le monde.
:::

:::exemple ref=K12/3 kp=MATH-208.C3:noyau pourquoi_apres=1 titre="$9x$, sur 24 heures"
Neuf, dix-huit, vingt-sept. Trois tours plus tard, quelqu'un disparaît.
--- etape but="Quand tombe-t-on sur 0 ?" ---
$9x$ est un multiple de 24 quand $x$ est un multiple de 8.
--- etape but="Les compter" ---
0, 8 et 16 : trois éléments. C'est le plus grand diviseur commun de 9 et 24. Il était dans le chapitre 1, sous un autre nom.
:::

:::carte ref=K13 kp=MATH-208.C3:noyau titre="Compter les disparus"
La machine fait le tour du cadran, un carnet à la main. Il lui manque la question à poser.
:::

:::predire ref=K14 kp=MATH-208.C3:noyau titre="Deux éléments confondus"
Même visage à l'arrivée. Au départ, ils n'habitaient pas la même maison.
--- apres ---
**Confondus veut dire voisins par le noyau.** Les éléments envoyés sur une même valeur forment une classe du noyau. Ils sont donc toujours aussi nombreux. Voilà d'où venait la coïncidence.
:::

:::recap refs=P2,K12/1 kp=MATH-208.C3:noyau titre="Combien disparaissent ?"
:::

## Calculer avec des paquets {#S4}

:::predire ref=K15 kp=MATH-208.C3:quotient titre="Mardi, plus sept cent trois"
Un calendrier au mur, avec un chat par mois.
--- apres ---
**Un jour de la semaine est un paquet infini de dates.** On ajoute des paquets en choisissant une date dans chacun, et le résultat ne dépend pas du choix. C'est cela, un groupe quotient.
:::

:::classer ref=K16 kp=MATH-208.C3:quotient titre="À gauche comme à droite ?"
Pour chaque sous-groupe, compare les deux façons de le décaler.
:::

:::exemple ref=K17/3 kp=MATH-208.C3:quotient pourquoi_apres=1 titre="Trente-six heures, vues par douze"
On a mis des lunettes qui rendent identiques 1, 13 et 25.
--- etape but="Le nouveau cadran" ---
Il ne reste que douze classes. C'est une horloge à 12 heures.
--- etape but="L'ordre de 8" ---
Diviseur commun de 12 et 8 : 4. L'ordre est $12 \div 4 = 3$. Sur le grand cadran, il était de 9. En oubliant, on revient plus vite.
:::

:::carte ref=K18 kp=MATH-208.C3:quotient titre="Le morceau du milieu"
Quatre lettres en file. L'une d'elles s'est glissée entre deux autres, et il faut la faire sortir par la droite.
:::

:::carte ref=K19 kp=MATH-208.C3:quotient lire=def-quotient titre="Celui qui ne fait rien, là-haut"
Dans ce nouveau groupe, chaque élément est un sac. L'un des sacs est spécial.
:::

:::piege ref=K20 kp=MATH-208.C3:quotient confiance=oui titre="Le paquet et ses éléments"
Il a ouvert les deux boîtes, et il a commencé à comparer les chocolats un par un.
--- apres ---
**Une égalité d'ensembles ne dit rien de l'ordre dedans.** $gHg^{-1} = H$ : conjuguer mélange $H$, mais n'en fait sortir personne. C'est bien plus faible que commuter.
:::

:::recap refs=P3,K17/1 kp=MATH-208.C3:quotient titre="Après avoir oublié"
:::

## Ce qu'il reste {#S5}

:::predire ref=K21 kp=MATH-208.C3:isomorphisme titre="Quatre fois deux"
Huit mouvements, deux tiroirs. On ouvre le premier, et l'on compte.
--- apres ---
**Les tiroirs ont toujours la même taille.** Pour tout morphisme d'un groupe fini : taille du départ = taille du noyau × taille de l'image. C'est Lagrange, vu par une fonction.
:::

:::estompe ref=K22 kp=MATH-208.C3:isomorphisme montrer=0 titre="Douze fois $x$"
**L'idée** : un seul diviseur commun, et trois réponses.
--- etape but="Les disparus" ---
Douze et trente se ressemblent plus que tu ne le crois.
--- etape but="Les rescapés" ---
Trente, rangé en paquets.
--- etape but="Une autre valeur" ---
Zéro n'a aucun privilège. Trouve un seul $x$, les autres viennent avec lui.
:::

:::carte ref=K23 kp=MATH-208.C3:isomorphisme lire=prop-iso titre="Une copie exacte"
Deux groupes, deux alphabets, et la même table quand on change les étiquettes.
:::

:::exemple ref=K24/3 kp=MATH-208.C3:isomorphisme pourquoi_apres=1 titre="64 éléments, 16 oubliés"
Seize éléments sont rentrés dans le zéro. On regarde qui est encore debout.
--- etape but="Partager" ---
$64 \div 16 = 4$ valeurs.
--- etape but="Vérifier" ---
4 doit aussi diviser la taille du groupe d'arrivée, puisque l'image en est un sous-groupe. Si ce n'est pas le cas, le morphisme annoncé n'existe pas.
:::

:::piege ref=K25 kp=MATH-208.C3:isomorphisme confiance=oui titre="Quinze et huit"
Il a déjà dessiné les flèches. Il y en a de toutes les couleurs.
--- apres ---
**Deux divisions valent mieux que mille essais.** Quand les tailles n'ont aucun diviseur commun, à part 1, les deux groupes n'ont rien à se dire.
:::

:::carte ref=K26 kp=MATH-208.C3:isomorphisme titre="La preuve en morceaux"
Quatre lignes. L'une d'elles commence par « c'est permis », et elle a raison de le dire.
:::

:::recap refs=P4,K24/1 kp=MATH-208.C3:isomorphisme titre="Combien de valeurs ?"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-208.C3:morphisme titre="« Un que tout le monde connaît »"
Il y en a un dans chaque calculatrice, sur une touche un peu usée.
--- apres ---
**Un bon exemple dit d'où l'on part, où l'on arrive, et ce que l'on perd.** Départ, arrivée, noyau : trois mots, et ta réponse est complète.
:::

:::carte ref=K28 kp=MATH-208.C3:noyau titre="Ne confond jamais"
Tu pourrais comparer tous les couples. Le jury a un train.
:::

:::piege ref=K29 kp=MATH-208.C3:quotient confiance=oui titre="« Un morceau du groupe »"
Le mot « quotient » lui a rappelé un gâteau. Il a déjà le couteau.
--- apres ---
**Un sous-groupe est un morceau. Un quotient est un regard.** Le premier garde peu d'éléments, avec tous leurs détails. Le second garde tout le monde, avec moins de détails.
:::

:::carte ref=K30 kp=MATH-208.C3:isomorphisme titre="D'où vient l'horloge ?"
Une droite infinie, avec un nombre tous les pas. Quelqu'un l'enroule autour d'un cadran.
:::

:::recap refs=K24/2 kp=MATH-208.C3:isomorphisme titre="Encore des valeurs"
:::
