## Combien de colliers différents ? {#S1}

:::mission ref=K01 kp=MATH-208.C4:burnside retour=S4 titre="Quatre perles sur un fil"
Un bol de perles noires, un bol de perles blanches. Le collier est fermé, sans début ni fin.
--- apres ---
**Compter à une symétrie près demande mieux qu'une division.** Les colliers très symétriques ont moins de dessins que les autres. Une formule répare cela : elle fait la moyenne de ce que chaque geste laisse en place.
:::

:::predire ref=K02 kp=MATH-208.C4:stabilisateur titre="Tenir un cube par un coin"
Tu le pinces entre deux doigts, par deux coins opposés. Il pivote.
--- apres ---
**Un point immobile n'arrête pas tout le reste.** Les gestes qui laissent un point en place forment un petit groupe. Sa taille, multipliée par le nombre de places possibles, donne la taille du groupe entier.
:::

## Le même, vu autrement {#S2}

:::estompe ref=K03 kp=MATH-208.C4:orbites montrer=0 titre="Le premier coup au morpion"
**L'idée** : une feuille, un crayon, et un adversaire qui a déjà l'air sûr de gagner. Tourne la feuille.
--- etape but="Deux coins" ---
Pose le doigt sur un coin, et fais tourner la feuille sous ton doigt.
--- etape but="Un coin, un bord" ---
Cherche un geste qui enverrait l'un sur l'autre. Prends ton temps.
--- etape but="Le compte" ---
Une famille par sorte de case.
:::

:::piege ref=K04 kp=MATH-208.C4:orbites confiance=oui titre="Des paquets égaux ?"
Il sort tout juste du chapitre 2, où tous les paquets avaient la même taille.
--- apres ---
**Les orbites rangent, mais sans égaliser.** Deux orbites sont égales ou disjointes, et elles couvrent tout. Leurs tailles, elles, varient : plus un point est symétrique, plus son orbite est petite.
:::

:::exemple ref=K05/3 kp=MATH-208.C4:orbites pourquoi_apres=1 titre="Vingt chaises, quinze d'un coup"
Le signal retentit. Tout le monde se lève, et tout le monde se rassoit ailleurs.
--- etape but="Une orbite" ---
0, 15, 10, 5, et retour à 0. Quatre chaises.
--- etape but="Combien d'orbites ?" ---
$20 \div 4 = 5$, le plus grand diviseur commun de 20 et 15. Les gens assis sur la chaise 1 ne parleront jamais à ceux de la chaise 0. Les couleurs d'un collier suivront la même règle.
:::

:::carte ref=K06 kp=MATH-208.C4:orbites lire=def-orbite titre="Un mot venu du ciel"
Quelqu'un appuie sur le point. Il se retrouve ailleurs. On note l'adresse, et on recommence.
:::

:::predire ref=K07 kp=MATH-208.C4:orbites titre="Et le retour ?"
Il est parti de $x$, il est arrivé en $y$. Il n'a pas gardé son ticket.
--- apres ---
**Un groupe n'a pas de sens unique.** Si $y = g \cdot x$, alors $x = g^{-1} \cdot y$. Sans inverses, on aurait des trajets sans retour, et plus d'orbites bien rangées.
:::

:::carte ref=K08 kp=MATH-208.C4:orbites lire=def-action titre="Ce qu'on demande à une action"
Deux gestes l'un après l'autre, ou un seul geste qui les résume.
:::

:::recap refs=P1,K05/1 kp=MATH-208.C4:orbites titre="Qui rejoint qui ?"
:::

## Ceux qui ne bougent pas {#S3}

:::carte ref=K09 kp=MATH-208.C4:stabilisateur lire=def-stabilisateur titre="Les gestes discrets"
Ils passent, et le point ne s'aperçoit de rien.
:::

:::estompe ref=K10 kp=MATH-208.C4:stabilisateur montrer=0 titre="Compter sans énumérer"
**L'idée** : choisis un coin. Où peut-il aller ? Et quand il y est, que reste-t-il à faire ?
--- etape but="Les places" ---
Peins un coin en rouge, et fais tourner le cube au hasard.
--- etape but="Le total" ---
Pour chaque place, le cube peut encore pivoter autour du coin.
--- etape but="Par un autre chemin" ---
Même groupe, autre point de vue. Cette fois, on divise.
:::

:::piege ref=K11 kp=MATH-208.C4:stabilisateur confiance=oui titre="Des voisins d'orbite"
Deux coins du même cube. On les prendrait pour des jumeaux.
--- apres ---
**Même taille, éléments différents.** Le stabilisateur de $g \cdot x$ est $gSg^{-1}$, où $S$ est celui de $x$. Il est réglé sur un autre axe.
:::

:::exemple ref=K12/3 kp=MATH-208.C4:stabilisateur pourquoi_apres=1 titre="120 gestes, 8 immobiles"
Un groupe très agité. Un point très calme.
--- etape but="Partager" ---
$120 \div 8 = 15$ points dans l'orbite.
--- etape but="Pourquoi diviser ?" ---
Les gestes se rangent en paquets de huit : tous ceux d'un paquet envoient $x$ au même endroit. Un paquet, une place. C'est le théorème de Lagrange, avec des points au bout des doigts.
:::

:::carte ref=K13 kp=MATH-208.C4:stabilisateur lire=prop-orbite titre="Deux gestes, une arrivée"
Ils sont partis par deux chemins différents. Ils se retrouvent au même endroit, un peu gênés.
:::

:::predire ref=K14 kp=MATH-208.C4:stabilisateur titre="Sept gestes, cinq points"
Sept déménageurs, cinq chaises. On s'attend à du bruit.
--- apres ---
**Les tailles d'orbite divisent la taille du groupe.** Quand la taille est un nombre premier, une orbite est entière ou réduite à un point. Beaucoup de théorèmes sur les groupes se démontrent en comptant ces points seuls.
:::

:::recap refs=P2,K12/1 kp=MATH-208.C4:stabilisateur titre="Orbite, fois stabilisateur"
:::

## Une moyenne qui compte {#S4}

:::predire ref=K15 kp=MATH-208.C4:burnside titre="Seize divisé par quatre"
La division était belle. Le résultat était faux. Quelqu'un a triché, et c'est un collier.
--- apres ---
**Diviser suppose que tout le monde a été compté autant de fois.** Pour les colliers symétriques, ce n'est pas le cas. On va leur redonner leur part, en comptant les gestes qui les laissent tranquilles.
:::

:::estompe ref=K16 kp=MATH-208.C4:burnside montrer=0 titre="Une rotation à la fois"
**L'idée** : pour chaque rotation, cherche les colliers qui ne remarquent rien.
--- etape but="Zéro cran" ---
Personne n'a bougé. Personne ne se plaint.
--- etape but="Un cran" ---
Chaque perle regarde sa voisine, et doit se reconnaître.
--- etape but="Deux crans" ---
Chaque perle regarde celle d'en face.
:::

:::exemple ref=K17/3 kp=MATH-208.C4:burnside pourquoi_apres=1 titre="Un triangle, cinq couleurs"
Trois coins, cinq pots de peinture, et un triangle qui tourne.
--- etape but="Les points fixes" ---
Rotation nulle : $5^3 = 125$. Les deux autres : 5 chacune, quand les trois coins sont pareils.
--- etape but="La moyenne" ---
$(125 + 5 + 5) \div 3 = 45$. Sans correction, $125 \div 3$ n'était même pas entier. Les cinq triangles d'une seule couleur avaient été lésés.
:::

:::manipuler ref=K18 kp=MATH-208.C4:burnside modele=fonction famille=affine m=4 p=0 x=1 x_min=0 x_max=10 x_pas=1 y_min=0 y_max=40 niveau=24 nom_x="colliers différents" nom_y="somme" sans=formule masquer=antecedent titre="Chacun pèse quatre"
On pose les colliers sur une balance, un par un. Ils ont tous le même poids, et c'est bien la surprise.
:::

:::carte ref=K19 kp=MATH-208.C4:burnside lire=prop-burnside titre="La preuve en morceaux"
Un tableau : une ligne par geste, une colonne par dessin. On fait la somme en ligne, puis en colonne.
:::

:::piege ref=K20 kp=MATH-208.C4:burnside confiance=oui titre="La rotation inutile"
Elle n'a rien laissé en place. Il a déjà sorti la gomme.
--- apres ---
**Une moyenne se fait sur tout le monde.** On divise par le nombre de gestes, pas par le nombre de gestes utiles. C'est l'erreur la plus courante avec cette formule.
:::

:::recap refs=P3,K17/1 kp=MATH-208.C4:burnside titre="La moyenne des points fixes"
:::

## Des perles sur un fil {#S5}

:::predire ref=K21 kp=MATH-208.C4:colliers titre="Sept perles, un cran"
Tu fermes les yeux. Quelqu'un tourne le collier d'une perle. Tu rouvres les yeux, et rien n'a changé.
--- apres ---
**Un cran oblige toutes les perles à se ressembler.** Et si le nombre de perles est premier, n'importe quelle rotation, sauf la nulle, a le même effet.
:::

:::estompe ref=K22 kp=MATH-208.C4:colliers montrer=0 titre="Six perles, deux crans"
**L'idée** : relie chaque perle à celle qui prend sa place. Tu obtiens des cercles.
--- etape but="Les cercles" ---
Pars de la perle 0. Quand tu reviens, prends une perle oubliée.
--- etape but="Les couleurs" ---
Un cercle, une couleur. On choisit pour chaque cercle.
--- etape but="Trois crans" ---
Les cercles sont plus petits. Il y en a donc plus.
:::

:::carte ref=K23 kp=MATH-208.C4:colliers lire=prop-colliers titre="Des cercles et des couleurs"
Les perles se tiennent par la main, en petites rondes. Chaque ronde choisit une couleur.
:::

:::exemple ref=K24/3 kp=MATH-208.C4:colliers pourquoi_apres=1 titre="Cinq perles, trois couleurs"
Cinq est premier. Le travail est presque fini.
--- etape but="Les points fixes" ---
Rotation nulle : $3^5 = 243$. Les quatre autres : 3 chacune.
--- etape but="La moyenne" ---
$(243 + 12) \div 5 = 51$ colliers. Dont trois d'une seule couleur, et 48 mélangés. Chacun de ces 48 a bien cinq dessins : $48 \times 5 + 3 = 243$. Le compte est bon.
:::

:::piege ref=K25 kp=MATH-208.C4:colliers confiance=oui titre="Un théorème dans un bol de perles"
Tu cherchais des colliers. Tu tiens un résultat d'arithmétique, et tu ne l'as pas vu passer.
--- apres ---
**Compter des objets démontre des divisibilités.** Les dessins à plusieurs couleurs se rangent par paquets de $p$, puisque $p$ est premier et qu'aucun n'est symétrique. Leur nombre, $c^p - c$, est donc divisible par $p$.
:::

:::carte ref=K26 kp=MATH-208.C4:colliers titre="Douze perles, trois couleurs"
À la main, on y passerait l'hiver. La machine a besoin d'un seul mot.
:::

:::recap refs=P4,K24/1 kp=MATH-208.C4:colliers titre="Des cercles, puis des couleurs"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-208.C4:orbites titre="Neuf, ou trois ?"
La question a l'air d'un piège pour enfants. Elle est posée par quelqu'un qui n'a pas souri.
--- apres ---
**Dis la symétrie avant le nombre.** « À une symétrie près » change la réponse. Celui qui le précise montre qu'il sait ce qu'il compte.
:::

:::carte ref=K28 kp=MATH-208.C4:stabilisateur titre="Douze pentagones"
Un objet que tu n'as jamais tenu en main. Il n'a que deux nombres à te donner.
:::

:::piege ref=K29 kp=MATH-208.C4:burnside confiance=oui titre="Cinq colliers et demi"
Le résultat est encadré au tableau. Il te regarde, avec sa virgule.
--- apres ---
**Un résultat impossible est un cadeau.** Vérifie d'abord que tu as bien toutes les rotations, puis refais les points fixes, en commençant par les gestes qui se ressemblent.
:::

:::carte ref=K30 kp=MATH-208.C4:colliers titre="Le dos du collier"
On vient de découvrir que le collier avait un envers. Tout le monde se penche.
:::

:::recap refs=K24/2 kp=MATH-208.C4:colliers titre="Sept perles, deux couleurs"
:::
