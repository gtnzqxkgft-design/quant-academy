## Le chemin le plus court {#S1}

:::mission ref=K01 kp=MATH-402.C2:pied retour=S2 titre="Le champ et la route"
Tu es fatigué, la route est au loin, le sol est plat. Tu ne feras pas un pas de trop.
--- apres ---
**Approcher, c'est descendre une perpendiculaire.** Résumer une image, ajuster une droite, prévoir une vente : à chaque fois, on cherche le point le plus proche dans un espace plus simple. Un seul calcul répond à toutes ces questions.
:::

:::predire ref=K02 kp=MATH-402.C2:base titre="Une droite pour une courbe"
Une parabole qui monte de 0 à 1. Une seule droite, partant de l'origine, pour la remplacer. Laquelle ?
--- apres ---
**Le meilleur compromis est rarement exact.** Il partage l'erreur. Celui qui veut tomber juste en un point précis cherche autre chose : une interpolation, ou un développement limité. Demande-toi toujours ce que « proche » veut dire.
:::

## Le reste est perpendiculaire {#S2}

:::estompe ref=K03 kp=MATH-402.C2:pied montrer=0 titre="Un seul nombre pour une courbe"
**L'idée** : remplacer toute une fonction par une constante, et mesurer ce que l'on perd.
--- etape but="La meilleure constante" ---
Une intégrale, et tu reconnais une moyenne.
--- etape but="La longueur totale" ---
Le 6 aussi se met au carré.
--- etape but="Ce que l'on perd" ---
Pythagore, à l'envers.
:::

:::piege ref=K04 kp=MATH-402.C2:pied confiance=oui titre="Une ombre qui change avec la règle"
Sa formule est presque la bonne. Pour la mettre en défaut, double la longueur de $g$ et regarde.
--- apres ---
**Une projection dépend de la direction, pas de la longueur.** La formule complète est $\frac{\langle f, g\rangle}{\lVert g\rVert^2}\, g$. Le carré, en bas, compense les deux $g$ du haut.
:::

:::exemple ref=K05/3 kp=MATH-402.C2:pied pourquoi_apres=1 titre="Sept, sur deux"
$\langle f, g\rangle = 7$ et $\lVert g\rVert^2 = 2$.
--- etape but="La condition" ---
$\langle f - a g, g\rangle = 7 - 2a = 0$.
--- etape but="Le coefficient" ---
$a = 7 \div 2 = 3{,}5$. Tu peux oublier la formule, et garder la condition. Elle se retrouve en une ligne, et elle marche encore avec dix directions.
:::

:::carte ref=K06 kp=MATH-402.C2:pied lire=prop-projection titre="Le test de l'angle droit"
Quelqu'un te tend une réponse, sans explication. Tu peux la vérifier sans refaire son travail.
:::

:::predire ref=K07 kp=MATH-402.C2:pied titre="L'arbre et son ombre"
Le soleil est au plus haut. L'arbre penche un peu. Son ombre tombe droit sous lui.
--- apres ---
**Projeter raccourcit, ou ne change rien.** Si la longueur ne change pas, c'est que la fonction était déjà dans le sous-espace. Voilà un second test, encore plus rapide que le premier.
:::

:::carte ref=K08 kp=MATH-402.C2:pied titre="Presque toute la longueur"
Douze sur treize. On a envie de dire que c'est gagné. Calcule d'abord ce qui manque.
:::

:::recap refs=P1,K05/1 kp=MATH-402.C2:pied titre="Annuler ce qui reste"
:::

## Plusieurs directions à la fois {#S3}

:::carte ref=K09 kp=MATH-402.C2:base lire=def-orthonormee titre="Chacune son travail"
Dix directions, dix coefficients. Selon la famille choisie, c'est dix petits calculs, ou un gros système.
:::

:::estompe ref=K10 kp=MATH-402.C2:base montrer=0 titre="Une droite pour une cubique"
**L'idée** : deux directions perpendiculaires, deux calculs qui ne se parlent pas.
--- etape but="La hauteur" ---
La partie impaire s'annule d'elle-même.
--- etape but="La pente" ---
C'est au tour de la partie paire de s'annuler.
--- etape but="Et si l'on en ajoute une ?" ---
Regarde avec qui elle fait un angle droit.
:::

:::piege ref=K11 kp=MATH-402.C2:base confiance=oui titre="Deux ombres qui se chevauchent"
Deux projections justes, une addition juste. Et pourtant, le total est faux.
--- apres ---
**Vérifie l'angle avant d'additionner.** Dans une régression, c'est le problème des variables liées entre elles : l'âge et l'ancienneté, la surface et le nombre de pièces. Leurs coefficients ne se lisent pas séparément.
:::

:::exemple ref=K12/3 kp=MATH-402.C2:base pourquoi_apres=1 titre="Quatre, sur vingt-cinq"
$\langle g, e\rangle = 4$, $\lVert e\rVert = 1$, $\lVert g\rVert^2 = 25$.
--- etape but="La part retirée" ---
Sa norme vaut 4, et son carré 16.
--- etape but="Ce qui reste" ---
$25 - 16 = 9$. Le reste a une norme de 3. On le divise par 3, et l'on obtient une nouvelle direction, de longueur 1, perpendiculaire à $e$. Une étape de Gram-Schmidt vient de se terminer.
:::

:::carte ref=K13 kp=MATH-402.C2:base titre="La machine à redresser"
Deux listes qui penchent l'une sur l'autre. Il manque le nombre qui dit combien retirer.
:::

:::predire ref=K14 kp=MATH-402.C2:base titre="Plus d'ombre que d'objet"
Il est content : il a trouvé deux gros coefficients. Toi, tu fais une addition.
--- apres ---
**Les ombres ne dépassent pas l'objet.** Cette inégalité, celle de Bessel, a une suite : quand la famille est complète, elle devient une égalité. Ce sera le cœur du chapitre 3.
:::

:::recap refs=P2,K12/1 kp=MATH-402.C2:base titre="Retirer, au carré"
:::

## Une régression est une projection {#S4}

:::predire ref=K15 kp=MATH-402.C2:regression titre="Cent dimensions"
Un nuage de cent points sur l'écran. Une droite passe au milieu. L'image est célèbre, et elle trompe.
--- apres ---
**Le nuage et la géométrie sont deux dessins différents.** Dans le nuage, chaque client est un point. Dans la géométrie, chaque **colonne** est un vecteur. L'angle droit est dans le second dessin, et on ne peut pas le voir.
:::

:::estompe ref=K16 kp=MATH-402.C2:regression montrer=0 titre="La plus petite régression du monde"
**L'idée** : trois mesures, une projection, aucun logiciel.
--- etape but="La hauteur" ---
La projection sur la colonne de 1.
--- etape but="La pente" ---
La projection sur la colonne des $x$.
--- etape but="Le reste" ---
Trois écarts, trois carrés.
:::

:::exemple ref=K17/3 kp=MATH-402.C2:regression pourquoi_apres=1 titre="Vingt-cinq, puis quatre"
Le total des carrés est de 25. Il en reste 4 après la régression.
--- etape but="La part qui reste" ---
$4 \div 25 = 0{,}16$.
--- etape but="La part expliquée" ---
$1 - 0{,}16 = 0{,}84$. « Expliquée » est un mot trompeur : la droite n'explique rien, elle accompagne. Une projection ne dit pas laquelle des deux colonnes agit sur l'autre.
:::

:::manipuler ref=K18 kp=MATH-402.C2:regression modele=fonction famille=affine m=-4 p=10 x=0 x_min=0 x_max=5 x_pas=0.5 y_min=-10 y_max=10 niveau=0 nom_x="coefficient a" nom_y="lien restant" sans=formule masquer=antecedent titre="Ne plus rien laisser"
Augmente le coefficient. Ce que le reste partage encore avec $g$ diminue. Arrête-toi quand il ne partage plus rien.
:::

:::carte ref=K19 kp=MATH-402.C2:regression lire=prop-normales titre="Un zéro qui ne prouve rien"
Le rapport est fier : « la somme de nos erreurs est nulle ». Faut-il applaudir ?
:::

:::piege ref=K20 kp=MATH-402.C2:regression confiance=oui titre="Le chiffre qui ne sait que monter"
Douze variables, douze progrès. Le graphique est magnifique. Un détail te gêne.
--- apres ---
**Une mesure qui ne peut pas baisser ne juge rien.** Garde des données à part, que le modèle ne voit pas, et mesure l'erreur dessus. Là, une variable inutile se paie.
:::

:::recap refs=P3,K17/1 kp=MATH-402.C2:regression titre="La part de l'ombre"
:::

## La meilleure prévision {#S5}

:::predire ref=K21 kp=MATH-402.C2:prevision titre="Le terrain sans bord"
Tu avances vers le puits. Le terrain commence tout près. Tu cherches son premier point.
--- apres ---
**« Le plus proche » n'existe pas toujours.** Un espace sans bord, ou avec des trous, laisse la recherche tourner sans fin. Un sous-espace fermé dans un espace complet : voilà la garantie. C'est à cela que servait le chapitre 1.
:::

:::estompe ref=K22 kp=MATH-402.C2:prevision montrer=0 titre="Le glacier regarde le ciel"
**L'idée** : une information découpe les jours en groupes. Dans chaque groupe, une moyenne.
--- etape but="Il pleut" ---
Deux valeurs possibles, à égalité.
--- etape but="Il fait beau" ---
Même geste, autres nombres.
--- etape but="Ce qui reste d'incertitude" ---
Un carré d'erreur par type de jour, puis la moyenne.
:::

:::carte ref=K23 kp=MATH-402.C2:prevision lire=prop-esperance titre="Une définition devenue simple"
Tu l'as calculée dans un autre module, avec des tableaux. La voici en une phrase.
:::

:::exemple ref=K24/3 kp=MATH-402.C2:prevision pourquoi_apres=1 titre="Vingt-cinq et vingt-quatre"
$X$ a un écart type de 25, sa prévision de 24.
--- etape but="Les variances" ---
$625 - 576 = 49$.
--- etape but="L'erreur" ---
$\sqrt{49} = 7$. La prévision reprend presque tout l'écart type, et il reste pourtant une erreur de 7. Cette égalité porte un nom en probabilités : la formule de la variance totale. C'est Pythagore.
:::

:::piege ref=K25 kp=MATH-402.C2:prevision confiance=oui titre="Vingt jours pour un colis d'un jour"
Quatre colis arrivent le lendemain, le cinquième s'est perdu. Il annonce vingt jours à tous ses clients.
--- apres ---
**La pénalité choisit la réponse.** Au carré, une grande erreur coûte très cher, et la moyenne court vers les valeurs extrêmes. En valeur absolue, la médiane reste avec la majorité. Demande ce que coûte une erreur, avant de choisir.
:::

:::carte ref=K26 kp=MATH-402.C2:prevision titre="Chaque hypothèse à son poste"
Une preuve en cinq lignes, avec tout le chapitre 1 dedans. Remets-la debout.
:::

:::recap refs=P4,K24/1 kp=MATH-402.C2:prevision titre="Prévision et erreur, à angle droit"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-402.C2:pied titre="« La meilleure, comment ? »"
On attend une méthode, pas un résultat. Pense au champ et à la route.
--- apres ---
**Une condition, une formule, une erreur.** Dis l'angle droit, donne le coefficient, puis termine par Pythagore. Trois phrases, et ton interlocuteur sait que tu pourrais refaire le calcul.
:::

:::carte ref=K28 kp=MATH-402.C2:base titre="« Et Gram-Schmidt ? »"
Deux noms, une procédure. On te demande pourquoi, pas comment.
:::

:::piege ref=K29 kp=MATH-402.C2:regression confiance=oui titre="« Dessinez-moi un R² »"
Tout le monde sait le lire dans un tableau. Peu de gens savent le montrer avec les mains.
--- apres ---
**Montre un angle, puis donne la limite.** Deux doigts écartés suffisent. Ajoute que ce nombre ne baisse pas quand on ajoute une variable, et qu'il ne prouve aucune cause.
:::

:::carte ref=K30 kp=MATH-402.C2:prevision titre="« Que prévoyez-vous ? »"
La question paraît simple. Il lui manque un morceau, et c'est à toi de le signaler.
:::

:::recap refs=K24/2 kp=MATH-402.C2:prevision titre="Encore un triangle"
:::
