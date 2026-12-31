## Une courbe en poussière {#S1}

:::mission ref=K01 kp=MATH-401.C1:largeur retour=S2 titre="Coincer une aire"
Une courbe sur du papier quadrillé. Tu ne connais aucune formule. Tu as des rectangles, autant que tu veux.
--- apres ---
**Cette méthode a servi pendant un demi-siècle, puis elle a trouvé sa limite.** Une fonction toute simple, avec deux valeurs seulement, la met en échec. En 1901, Henri Lebesgue publie trois pages qui changent l'ordre du calcul : ranger par valeur, puis mesurer. Les probabilités d'aujourd'hui sont écrites avec cette idée.
:::

:::predire ref=K02 kp=MATH-401.C1:folle titre="Zoomer sur un brouillard"
Deux valeurs, rien d'autre. Tu prends une loupe, puis un microscope, puis plus fort encore.
--- apres ---
**Certaines fonctions ne se calment jamais de près.** Une courbe ordinaire, vue de près, ressemble à un trait. Celle-ci ressemble à elle-même. C'est exactement ce que Riemann ne supporte pas.
:::

## Couper en largeurs {#S2}

:::estompe ref=K03 kp=MATH-401.C1:largeur montrer=0 titre="Quatre tranches sous une droite"
**L'idée** : des rectangles trop grands, puis des rectangles trop petits.
--- etape but="Par le haut" ---
Quatre hauteurs, prises à droite.
--- etape but="Par le bas" ---
Quatre hauteurs, prises à gauche.
--- etape but="L'incertitude" ---
Ce qui sépare les deux totaux.
:::

:::piege ref=K04 kp=MATH-401.C1:largeur confiance=oui titre="Quatre décimales"
Son calcul est propre. Son nombre a quatre chiffres après la virgule. Il est prêt à le graver.
--- apres ---
**Des décimales ne sont pas une preuve.** Un nombre précis peut être du mauvais côté. Pour connaître une quantité, il faut la tenir des deux mains : un plancher et un plafond.
:::

:::exemple ref=K05/3 kp=MATH-401.C1:largeur pourquoi_apres=1 titre="Une seule colonne d'erreur"
$f$ croît de 0 à 9, sur une longueur de 5, en 100 tranches.
--- etape but="La largeur d'une tranche" ---
$5 \div 100 = 0{,}05$.
--- etape but="La colonne" ---
$9 \times 0{,}05 = 0{,}45$. On n'a pas regardé la forme de $f$, seulement son point de départ et son point d'arrivée. Toute fonction croissante a donc une aire, même si elle fait des millions de petits sauts.
:::

:::carte ref=K06 kp=MATH-401.C1:largeur lire=def-riemann titre="Le contrat de Riemann"
Tu proposes une précision. Il doit fournir un découpage. Jusqu'où tient-il parole ?
:::

:::predire ref=K07 kp=MATH-401.C1:largeur titre="Une marche"
La courbe avance à plat. Puis elle monte d'un coup, comme une marche d'escalier.
--- apres ---
**Un défaut sur une largeur nulle ne coûte rien.** C'est vrai pour une marche, pour cent marches, et même pour certaines infinités. Garde cette phrase : la section 5 la rendra exacte.
:::

:::carte ref=K08 kp=MATH-401.C1:largeur titre="La tranche coupable"
Mille tranches bien rangées. Quelques-unes refusent de se fermer. Lesquelles ?
:::

:::recap refs=P1,K05/1 kp=MATH-401.C1:largeur titre="L'écart d'une fonction qui monte"
:::

## La fonction des fractions {#S3}

:::carte ref=K09 kp=MATH-401.C1:folle lire=def-dirichlet titre="Un million de rectangles"
Des rectangles si fins qu'on ne les voit plus. Il faut pourtant leur donner une hauteur.
:::

:::estompe ref=K10 kp=MATH-401.C1:folle montrer=0 titre="Cinq ou deux"
**L'idée** : dans chaque tranche, le meilleur et le pire se croisent.
--- etape but="Vu d'en haut" ---
Il y a une fraction dans chaque tranche.
--- etape but="Vu d'en bas" ---
Et aussi un nombre qui n'en est pas une.
--- etape but="Mille fois mille fois plus fin" ---
Refais le même raisonnement.
:::

:::piege ref=K11 kp=MATH-401.C1:folle confiance=oui titre="Encore un effort"
Il croit que tu abandonnes. Il te tend un ordinateur plus puissant.
--- apres ---
**Quand le résultat ne bouge pas, change de méthode, pas de vitesse.** Un écart qui reste à 1 après mille fois plus de travail dit quelque chose. Il faut l'écouter.
:::

:::exemple ref=K12/3 kp=MATH-401.C1:folle pourquoi_apres=1 titre="Un écart qui ne fond pas"
10 aux fractions, 4 ailleurs, sur une longueur de 0,5.
--- etape but="La différence de hauteur" ---
$10 - 4 = 6$.
--- etape but="Sur toute la longueur" ---
$6 \times 0{,}5 = 3$. La somme haute vaut 5, la somme basse vaut 2, pour tout découpage. Aucune tranche n'est meilleure qu'une autre : il n'y a rien à optimiser.
:::

:::carte ref=K13 kp=MATH-401.C1:folle titre="La machine n'a rien vu"
Un million d'essais, un résultat net. Ton ami est sûr de lui. La machine aussi.
:::

:::predire ref=K14 kp=MATH-401.C1:folle titre="Un dé sans fin"
Tu lances, tu notes le chiffre, tu relances. Personne ne siffle la fin de la partie.
--- apres ---
**Être partout n'est pas être nombreux.** Les fractions touchent chaque intervalle, et ne remplissent aucune longueur. Leur poids est nul. Si $D$ avait une intégrale, elle devrait donc valoir 0.
:::

:::recap refs=P2,K12/1 kp=MATH-401.C1:folle titre="Le haut, le bas, et rien entre"
:::

## Couper en hauteurs {#S4}

:::predire ref=K15 kp=MATH-401.C1:hauteur titre="Un chauffage nerveux"
Clic. Clac. Clic. Toute la nuit, le voyant s'allume et s'éteint. La facture, elle, ne fera qu'une ligne.
--- apres ---
**Ranger d'abord, multiplier ensuite.** On ne suit plus le temps, on suit les valeurs. Il ne reste qu'une question par valeur : pendant combien de temps ?
:::

:::estompe ref=K16 kp=MATH-401.C1:hauteur montrer=0 titre="Un escalier rangé"
**L'idée** : une valeur, une longueur. Peu importe où.
--- etape but="La valeur 2" ---
Cherche tous ses morceaux.
--- etape but="La valeur 5" ---
Un seul morceau.
--- etape but="Le total" ---
La valeur 0 ne rapporte rien.
:::

:::exemple ref=K17/3 kp=MATH-401.C1:hauteur pourquoi_apres=1 titre="Deux valeurs, deux longueurs"
8 sur une longueur de 0,25, et 1 sur une longueur de 0,75.
--- etape but="La première valeur" ---
$8 \times 0{,}25 = 2$.
--- etape but="La seconde" ---
$1 \times 0{,}75 = 0{,}75$. Total : 2,75. Lis maintenant les longueurs comme des probabilités : 8 avec une chance sur quatre, 1 trois fois sur quatre. Tu viens de calculer une espérance. C'est la même formule, et ce n'est pas un hasard.
:::

:::manipuler ref=K18 kp=MATH-401.C1:hauteur modele=fonction famille=affine m=0.4 p=1.2 x=1 x_min=0 x_max=8 x_pas=0.5 y_min=0 y_max=5 niveau=3.2 nom_x="valeur c" nom_y="intégrale" sans=formule masquer=antecedent titre="Monter un seul étage"
Augmente la valeur prise sur l'ensemble. Tout le reste ne bouge pas.
:::

:::carte ref=K19 kp=MATH-401.C1:hauteur lire=def-idee-lebesgue titre="La recette de 1901"
Les cinq étapes sont dans le désordre. L'une d'elles demandera un chapitre entier.
:::

:::piege ref=K20 kp=MATH-401.C1:hauteur confiance=oui titre="Un quart de tour"
Il a vraiment tourné sa feuille. Il te montre la courbe couchée sur le côté, l'air satisfait.
--- apres ---
**La nouveauté n'est pas la direction, c'est ce que l'on mesure.** Riemann ne mesure que des segments. Lebesgue doit mesurer n'importe quel étage, même en miettes. Il lui faut une règle graduée pour la poussière.
:::

:::recap refs=P3,K17/1 kp=MATH-401.C1:hauteur titre="Valeur fois longueur"
:::

## Quand la limite sort du cadre {#S5}

:::predire ref=K21 kp=MATH-401.C1:limite titre="Une fraction à la fois"
Tu allumes un point. Puis un deuxième. Puis un troisième. La liste n'a pas de fin.
--- apres ---
**Chaque fonction est sage, leur limite ne l'est pas.** C'est le vrai reproche fait à Riemann. En analyse et en probabilités, on passe sans arrêt à la limite. On ne veut pas vérifier chaque fois si l'aire a survécu.
:::

:::estompe ref=K22 kp=MATH-401.C1:limite montrer=0 titre="Trois points, six cents tranches"
**L'idée** : un point n'a pas de largeur. Ses tranches, si.
--- etape but="Les tranches touchées" ---
Pense au cas où un point tombe sur une frontière.
--- etape but="Leur largeur" ---
Six tranches parmi six cents.
--- etape but="L'aire" ---
Et avec six millions de tranches ?
:::

:::carte ref=K23 kp=MATH-401.C1:limite lire=prop-critere titre="Où saute-t-elle, au juste ?"
Une règle, une fonction, et une contradiction apparente. Relis bien le mot « sauts ».
:::

:::exemple ref=K24/3 kp=MATH-401.C1:limite pourquoi_apres=1 titre="Cinquante points"
50 points, 400 tranches.
--- etape but="Les tranches touchées" ---
Au plus $2 \times 50 = 100$.
--- etape but="Leur largeur" ---
$100 \div 400 = 0{,}25$. C'est encore beaucoup. Avec 400 000 tranches, il reste 0,00025. Le nombre de points est fixé, le nombre de tranches ne l'est pas : c'est lui qui gagne.
:::

:::piege ref=K25 kp=MATH-401.C1:limite confiance=oui titre="Une infinité de pointes"
Le dessin ressemble à un hérisson. Une pointe haute au milieu, puis de plus en plus petites, partout.
--- apres ---
**Compter les sauts ne suffit pas, il faut les mesurer.** $D$ et la fonction en pointes sautent toutes les deux une infinité de fois. L'une saute partout, l'autre sur un ensemble de longueur nulle. C'est toute la différence.
:::

:::carte ref=K26 kp=MATH-401.C1:limite titre="Compter les hautes pointes"
Les grandes pointes sont rares. Ce programme les compte.
:::

:::recap refs=P4,K24/1 kp=MATH-401.C1:limite titre="Des points contre des tranches"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-401.C1:largeur titre="« Intégrable, c'est-à-dire ? »"
Un tableau blanc, une craie. La question est courte, et l'on attend une phrase exacte.
--- apres ---
**Donne la définition avant les exemples.** Puis cite une classe qui la vérifie : les fonctions continues, ou croissantes. Tu montres que tu sais à quoi elle sert.
:::

:::carte ref=K28 kp=MATH-401.C1:folle titre="« Un contre-exemple ? »"
On te laisse trente secondes. Tu connais le plus célèbre de tous.
:::

:::piege ref=K29 kp=MATH-401.C1:hauteur confiance=oui titre="« En une phrase »"
Tu pourrais parler dix minutes. On t'en demande une seule, de phrase.
--- apres ---
**Prends une image que tout le monde a vécue.** Le chauffage, une poignée de pièces triées par valeur. Puis dis ce que cela demande en plus : une façon de mesurer.
:::

:::carte ref=K30 kp=MATH-401.C1:limite titre="« À quoi bon ? »"
La question piège des cours de théorie. Elle mérite une vraie réponse.
:::

:::recap refs=K24/2 kp=MATH-401.C1:limite titre="Encore des points"
:::
