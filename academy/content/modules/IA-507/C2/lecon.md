## La lame tournée {#S1}

:::presentation
Une cellule malade reste malade quand on tourne la lame. Un réseau ordinaire ne le sait pas : il doit l'apprendre, sens par sens. On peut aussi l'écrire dans sa construction. Cette leçon reprend ce que cela change, ce que cela économise, et les cas où c'est une erreur.
:::

:::objectifs
- Distinguer une réponse invariante d'une réponse équivariante.
- Compter les poids qu'une symétrie économise.
- Construire une couche qui respecte les quarts de tour, et le démontrer.
- Refuser une symétrie que le problème ne respecte pas.
:::

## Ne pas bouger, ou bouger avec {#S2}

:::definition id=def-deux titre="Invariance et équivariance"
Soit $T$ une transformation de l'image, par exemple un décalage ou un quart de tour. Un modèle $f$ est **invariant** si $f(Tx) = f(x)$ pour toute image $x$ : la réponse reste. Il est **équivariant** si $f(Tx) = T' f(x)$, où $T'$ est la façon dont la même transformation agit sur la réponse. Quand la réponse est une carte posée sur l'image, $T'$ est simplement $T$.
:::

Le nombre de cellules est invariant. Leur contour est équivariant.

:::propriete id=prop-chaine titre="Suivre, puis oublier"
Si $f$ est équivariant, et si $g$ ne change pas quand on applique $T'$ à son entrée, alors appliquer $f$ puis $g$ donne un modèle invariant.
:::

:::demonstration de=prop-chaine
$g(f(Tx)) = g(T' f(x))$, car $f$ est équivariant. Puis $g(T' f(x)) = g(f(x))$, car $g$ est invariant. La réponse n'a pas bougé.
:::

:::attention
Un modèle qui répond la même chose à toutes les images est invariant. L'invariance ne remplace pas une mesure de l'exactitude.
:::

:::point id=P1 type=nombre reponse="17"
Un détecteur équivariant place un défaut à la case 12. On décale l'image de 5 cases vers la droite. À quelle case le place-t-il ? (Les numéros montent vers la droite.)
:::

## Un même motif partout {#S3}

:::propriete id=prop-partage titre="La symétrie impose le partage"
Une couche linéaire de $n$ cases vers $n$ cases a $n^2$ poids. Si elle est équivariante par décalage en boucle, $n$ nombres suffisent à la décrire.
:::

:::demonstration de=prop-partage
Notons $D$ le décalage d'une case, et $e_1$ l'image où seule la case 1 est allumée, avec la valeur 1. L'image $e_2$, où seule la case 2 est allumée, vaut $D e_1$. Donc $f(e_2) = f(D e_1) = D f(e_1)$ : c'est la réponse à $e_1$, décalée d'une case. De même pour toutes les cases suivantes.

Toute image est une somme de cases allumées, chacune multipliée par sa valeur. Comme $f$ est linéaire, sa réponse est la somme des réponses. Tout se déduit donc de $f(e_1)$, qui contient $n$ nombres.
:::

Si l'on demande en plus que chaque case ne regarde que $k$ voisines, il reste $k$ poids. C'est la **convolution** : un petit motif que l'on fait glisser sur l'image.

:::attention
Une vraie image a des bords. Près d'eux, le motif rencontre les zéros ajoutés autour, et l'équivariance par décalage n'est plus exacte.
:::

:::point id=P2 type=nombre reponse="30"
Une couche dense relie 6 cases à 6 cases. On lui impose l'équivariance par décalage en boucle. Combien de poids économise-t-on ?
:::

## Les quatre quarts de tour {#S4}

:::definition id=def-groupe titre="Le groupe des quarts de tour"
Soit $R$ le quart de tour. On considère quatre gestes : ne rien faire, $R$, $R^2$ et $R^3$. Deux de ces gestes, l'un après l'autre, donnent encore l'un des quatre, et chacun peut être annulé par un autre ou par lui-même. Un tel ensemble de transformations s'appelle un **groupe**. Ici, $R^4$ revient à ne rien faire : on compte les sens modulo 4, comme sur un cadran à quatre positions.
:::

La première façon de s'en servir est d'essayer tous les sens.

:::propriete id=prop-moyenne titre="Moyenne et maximum"
Soit $f$ un modèle qui rend un nombre. La moyenne $m(x) = \frac{1}{4}\left(f(x) + f(Rx) + f(R^2x) + f(R^3x)\right)$ est invariante par quart de tour. Le maximum des quatre scores l'est aussi.
:::

:::demonstration de=prop-moyenne
Remplaçons $x$ par $Rx$. Les quatre scores deviennent $f(Rx)$, $f(R^2x)$, $f(R^3x)$ et $f(R^4x)$. Quatre quarts de tour ramènent au départ : $R^4x = x$. Le dernier score est donc $f(x)$. On retrouve les quatre mêmes nombres, dans un autre ordre. Ni leur moyenne ni leur maximum ne dépendent de l'ordre.
:::

On peut faire mieux que d'essayer quatre fois tout le réseau : mettre les quatre sens dans chaque couche. La sortie n'est plus une carte, mais une pile de quatre cartes $F_0, F_1, F_2, F_3$, une par sens du motif.

Quand l'image tourne, que doit faire cette pile ? Deux choses à la fois : chaque carte tourne, et les sens avancent d'un cran. On note $T'$ cette action : $(T'F)_s = R\,F_{s-1}$, avec les numéros comptés modulo 4.

On note $w \star x$ la carte obtenue en faisant glisser le motif $w$ sur $x$. Les images et les motifs sont carrés, le motif a un centre, et on ajoute des zéros autour de l'image.

:::propriete id=prop-couche titre="Tourner les poids, décaler les sens"
La première couche a un motif $w$, et calcule $F_s = (R^s w) \star x$.

Une couche suivante a un carré de poids par sens reçu, $w_0, w_1, w_2, w_3$. Elle calcule $G_s$, la somme sur les quatre sens $t$ de $(R^s w_{t-s}) \star F_t$.

Ces deux couches sont équivariantes par quart de tour.
:::

:::demonstration de=prop-couche
**Un fait de départ.** Si l'on tourne à la fois le motif et l'image, on fait les mêmes comparaisons, à des places tournées : $(Rw) \star (Rx) = R(w \star x)$.

**La première couche.** On lui donne $Rx$. Sa carte de sens $s$ devient $(R^s w) \star (Rx) = R\left((R^{s-1} w) \star x\right) = R\,F_{s-1}$. C'est exactement $(T'F)_s$.

**Une couche suivante.** On lui donne $T'F$, donc $R\,F_{t-1}$ à la place de $F_t$. Chaque terme de la somme devient $(R^s w_{t-s}) \star (R\,F_{t-1}) = R\left((R^{s-1} w_{t-s}) \star F_{t-1}\right)$.

Posons $u = t - 1$. Alors $t - s = u - (s-1)$, et le terme s'écrit $R\left((R^{s-1} w_{u-(s-1)}) \star F_u\right)$. Quand $t$ parcourt les quatre sens, $u$ aussi. La somme vaut donc $R\,G_{s-1}$, c'est-à-dire $(T'G)_s$.
:::

Avec plusieurs cartes reçues, on additionne ces résultats, et la preuve ne change pas. Appliquer ensuite la même fonction à chaque case respecte aussi la symétrie.

:::exemple titre="Et si l'on oublie de décaler les sens ?"
Une image d'une seule case : tourner la carte ne change rien, il ne reste que les sens. Les poids sont $w_0 = 5$, $w_1 = 1$, $w_2 = 0$, $w_3 = 2$. La pile reçue est (1 ; 0 ; 0 ; 0). L'image tourne : la pile devient (0 ; 1 ; 0 ; 0). Compare les sorties avec et sans décalage des sens.

--- solution ---

**Sans décalage**, chaque sens de sortie utilise les mêmes poids dans le même ordre. On obtient (5 ; 5 ; 5 ; 5), puis (1 ; 1 ; 1 ; 1). La seconde pile n'est pas la première avancée d'un cran : l'équivariance est perdue.

**Avec décalage**, on obtient (5 ; 2 ; 0 ; 1), puis (1 ; 5 ; 2 ; 0). La sortie a avancé d'un cran, comme l'entrée.
:::

:::methode titre="Compter les poids d'une couche de rotation"
1. Regarde ce que la couche reçoit. Pour la première couche, ne multiplie pas par 4 : l'image n'a qu'un sens. Avec $c$ cartes reçues et $m$ motifs, elle a $c \times m \times k^2$ poids.
2. Pour une couche suivante, chaque carte reçue existe dans quatre sens : le compte devient $4 \times c \times m \times k^2$.
3. Ne compte pas les sens de sortie : ils viennent des mêmes poids, tournés et décalés.
:::

Prenons une couche suivante, avec $c$ cartes, $c$ motifs et une taille $k \times k$. Elle a $4c^2k^2$ poids, contre $c^2k^2$ sans rotation. Pour revenir au même total, on divise $c$ par 2, car $4 \times \left(\frac{c}{2}\right)^2 = c^2$. C'est le choix du réseau P4CNN de Cohen et Welling, en 2016. À nombre de paramètres presque égal, il fait 2,28 % d'erreur sur des chiffres tournés, contre 3,98 % pour le meilleur résultat d'avant.

Ses auteurs ajoutent un maximum pris sur les rotations, après la dernière couche. Ce maximum retire les sens. Mais s'il est pris case par case, il laisse une carte qui tourne encore avec l'image. Pour que la réponse soit invariante, il faut aussi résumer les places, par un maximum ou une moyenne sur toute la carte, ou n'avoir plus qu'une seule case par sens.

:::point id=P3 type=nombre reponse="6"
Un modèle note une image dans ses quatre sens : 4, 10, 2 et 8. On tourne l'image d'un quart de tour. Quelle est la moyenne de ses quatre scores ?
:::

## Quand la symétrie trompe {#S5}

Avant d'imposer une symétrie, demande : si je tourne l'entrée, la bonne réponse reste-t-elle, ou tourne-t-elle de la même façon ? Si ce n'est ni l'un ni l'autre, la symétrie est fausse. Quatre situations demandent de s'arrêter.

- **La bonne réponse ne respecte pas la symétrie.** Un 6 retourné ressemble à un 9. Du sable filmé de côté tombe vers le bas de l'image, pas vers la gauche.
- **L'angle n'est pas prévu.** Un réseau construit pour les quarts de tour ne garantit rien à 30 degrés.
- **Une étape casse la chaîne.** Garder une case sur deux suffit : un point blanc sur fond noir compte ou disparaît selon sa place.
- **On oublie trop tôt.** Pour une image 2 × 2, la moyenne d'un score linéaire sur les quatre sens ne garde que le total de l'image. Pour une image plus grande, il reste un total par groupe de cases qui s'échangent en tournant. En 3 × 3, cela fait trois totaux : le centre, les coins, les milieux des côtés.

:::exemple titre="Oublier trop tôt"
On lit une image 2 × 2 dans le sens des aiguilles. Score : 2 × la première case + la deuxième, moyenné sur les quatre sens. Peut-on séparer (4 ; 0 ; 0 ; 0) de (1 ; 1 ; 1 ; 1) ?

--- solution ---

Première image : les scores sont 8, 4, 0 et 0, de moyenne 3. Seconde image : 3 dans chaque sens, de moyenne 3. La moyenne ne les sépare pas. Le maximum, lui, donne 8 et 3 : il garde ici une trace de la forme.
:::

:::point id=P4 type=nombre reponse="5"
Deux réseaux ont des taux d'erreur séparés de 0,05 point de pourcentage, sur 10 000 images de test. Combien d'images les séparent ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Faut-il un réseau à rotations pour nos photos de satellite ? »"
Une équipe inventée repère des bateaux sur des photos prises d'en haut. Son réseau ordinaire marche bien, sauf quand les bateaux sont en diagonale.

--- solution ---

**Comment raisonner.** Vu d'en haut, un bateau n'a pas de sens préféré : la symétrie est plausible. La tâche demande une position, donc il faut l'équivariance, et non l'invariance. Mais les erreurs sont en diagonale, et quatre quarts de tour ne couvrent pas cet angle.

**Comment le dire.** « La symétrie est vraie ici, mais les quarts de tour ne règlent pas les diagonales. Je commence par montrer au réseau des images tournées de tous les angles, je mesure l'erreur angle par angle, puis je compare avec un réseau à rotations de même taille. »
:::

## Récapitulatif {#S7}

:::resume
- Invariant : la réponse reste. Équivariant : elle suit l'image.
- Équivariant puis invariant : l'ensemble est invariant.
- L'équivariance par décalage partage les poids.
- Une couche de rotation tourne ses motifs et décale les sens.
- Réponse invariante : on résume à la fin.
- Le gain va à la taille ou à la précision.
- Si la réponse ne reste ni ne suit, on refuse la symétrie.
:::

:::references
- [cohen-2016] couvre : les réseaux équivariants aux rotations, P4CNN et ses résultats sur des chiffres tournés, les essais sur CIFAR-10. En anglais.
:::
