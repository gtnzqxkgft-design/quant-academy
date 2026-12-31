## Avant de payer {#S1}

:::presentation
Un modèle qui crée ne se juge pas avec une seule note. Tu apprends ici ce que chaque mesure voit, ce qu'elle laisse passer, et comment chercher si le modèle ressort ses exemples. Sauf mention d'une source, les exemples sont inventés.
:::

:::objectifs
- Montrer qu'une bonne vraisemblance peut donner de mauvais échantillons.
- Calculer une distance entre deux nuages, et trouver un cas où elle échoue.
- Séparer la précision de la couverture.
- Chercher si le modèle recopie ses exemples.
:::

## Une bonne note, de mauvaises images {#S2}

La vraisemblance part de vraies images neuves, et lit la densité que le modèle leur donne. Elle ne regarde pas ce que le modèle fabrique.

:::propriete id=prop-melange titre="Noyer un bon modèle coûte peu"
Soit $p$ la densité d'un bon modèle, $q$ celle d'un modèle de bruit, et $w$ un nombre entre 0 et 1, non nul. Le mélange a pour densité $m = w\,p + (1 - w)\,q$. Pour toute image $x$ telle que $p(x) > 0$, on a $\ln m(x) \ge \ln p(x) - \ln(1/w)$.
:::

:::demonstration de=prop-melange
Une densité n'est pas négative, donc $(1 - w)\,q(x) \ge 0$ et $m(x) \ge w\,p(x)$. Le logarithme est croissant : $\ln m(x) \ge \ln w + \ln p(x)$. Or $\ln w = -\ln(1/w)$. L'inégalité vaut pour chaque image, donc aussi pour la moyenne sur les images de test.
:::

Avec $w = 0{,}01$, la perte est d'au plus $\ln(100) \approx 4{,}61$ nats par image. C'est l'exemple de Theis, van den Oord et Bethge (2015). Pour une image de 3 072 nombres, cela fait environ $0{,}0015$ nat par nombre. Pourtant, sur 100 tirages, on voit en moyenne 99 images de bruit.

L'inverse existe aussi. Une table qui ressort ses images d'entraînement en montre de très belles, et donne une probabilité nulle à une image neuve.

:::attention
La borne est un maximum de perte. Si le bruit donne lui aussi un peu de densité à la vraie image, la perte est plus petite.
:::

:::point id=P1 type=nombre reponse="1.9"
Un mélange tire un bon modèle 30 % du temps, et du bruit sinon. À une image, le bon modèle donne la densité 4, le bruit la densité 1. Quelle densité donne le mélange ?
:::

## Comparer deux nuages {#S3}

On mesure des traits sur chaque image, puis on compare le nuage des vraies images à celui des images fabriquées. La note appelée FID (*Fréchet inception distance*) suit ce principe, avec de nombreux traits calculés par un réseau. Avec un seul trait, tout se fait à la main.

:::definition id=def-distance titre="Distance entre deux nuages, pour un trait"
Si les deux nuages ont pour moyennes $m_1$ et $m_2$, et pour écarts types $s_1$ et $s_2$, la distance vaut $(m_1 - m_2)^2 + (s_1 - s_2)^2$. Plus elle est basse, plus les deux résumés se ressemblent.
:::

:::propriete id=prop-distance titre="D'où vient cette formule"
On associe à chaque valeur $X$ du premier nuage une valeur $Y$ du second, et l'on mesure la moyenne de $(X - Y)^2$. Quelle que soit l'association, cette moyenne vaut au moins $(m_1 - m_2)^2 + (s_1 - s_2)^2$. Pour deux lois normales, ce minimum est atteint.
:::

:::demonstration de=prop-distance
La moyenne d'un carré est le carré de la moyenne, plus la variance. Donc $E[(X - Y)^2] = (m_1 - m_2)^2 + s_1^2 + s_2^2 - 2\,\mathrm{Cov}(X, Y)$. La covariance ne dépasse pas $s_1 s_2$. On obtient au moins $(m_1 - m_2)^2 + s_1^2 + s_2^2 - 2 s_1 s_2$, c'est-à-dire $(m_1 - m_2)^2 + (s_1 - s_2)^2$. Pour deux lois normales, on prend $X = m_1 + s_1 Z$ et $Y = m_2 + s_2 Z$, avec le même $Z$ normal centré réduit : la covariance vaut alors exactement $s_1 s_2$.
:::

:::exemple titre="Une distance nulle entre deux nuages différents"
Vrais points : quatre fois $-3$ et quatre fois $3$. Points fabriqués : $-6$, six fois $0$, et $6$. Quelle est la distance ?

--- solution ---

Les deux moyennes sont nulles. La variance des vrais points vaut $8 \times 9 / 8 = 9$. Celle des points fabriqués vaut $(36 + 36) / 8 = 9$. La distance est donc nulle. Pourtant, les vrais points forment deux tas, et la plupart des points fabriqués tombent au milieu, là où il n'y a aucun vrai point.
:::

:::attention
Même un modèle qui suit exactement la vraie loi n'obtient pas zéro sur un tirage. La moyenne de $n$ points indépendants garde une variance égale à $v / n$, où $v$ est la variance de la loi. On compare donc deux modèles avec le même nombre d'images.
:::

Un même modèle de diffusion a reçu deux notes FID : 3,17 face aux images d'entraînement, 5,24 face aux images de test. Une note se publie avec l'ensemble qui a servi à la calculer.

:::point id=P2 type=nombre reponse="20"
Vraies images : moyenne 3, écart type 1. Images fabriquées : moyenne 7, écart type 3. Quelle est la distance ?
:::

## Réussir, et varier {#S4}

:::definition id=def-couverture titre="Précision et couverture"
On fixe une petite distance $d$. La précision est la part des points fabriqués qui ont un vrai point à moins de $d$. La couverture est la part des vrais points qui ont un point fabriqué à moins de $d$.
:::

Une précision haute avec une couverture basse décrit un modèle qui se répète. L'inverse décrit un modèle qui va partout, avec beaucoup de déchets.

:::propriete id=prop-jumelles titre="Compter les jumelles"
Un modèle sait faire $N$ images, toutes aussi probables. Parmi $n$ tirages indépendants, le nombre moyen de paires identiques vaut $\frac{n(n - 1)}{2N}$.
:::

:::demonstration de=prop-jumelles
Il y a $n(n - 1)/2$ paires de tirages. Dans une paire, la seconde image est égale à la première avec une chance de $1/N$. La moyenne d'une somme est la somme des moyennes, même si les paires ne sont pas indépendantes entre elles. On multiplie donc le nombre de paires par $1/N$.
:::

:::methode titre="Estimer un répertoire de tête"
1. Tire $n$ images, et compte les paires identiques.
2. Calcule le nombre de paires, environ $n^2 / 2$.
3. Divise-le par le nombre de paires identiques.

Cent images et cinq paires de jumelles : environ $5\,000 / 5 = 1\,000$ images différentes. Si certaines images sortent plus souvent que d'autres, le vrai répertoire est plus grand que cette estimation ne le suggère.
:::

:::point id=P3 type=nombre reponse="70" unite="%"
40 points fabriqués, dont 36 proches d'un vrai. 50 vrais points, dont 35 ont un point fabriqué tout près. Quelle est la couverture, en % ?
:::

## Créer, ou recopier {#S5}

Face à ses propres exemples, une table obtient 100 % de précision. Sa couverture atteint aussi 100 % si l'on tire assez d'images pour que chaque exemple sorte au moins une fois. Avec autant de tirages que d'exemples, s'ils sont nombreux et bien séparés, elle n'en couvre qu'environ 63 % en moyenne : chaque exemple est oublié avec une chance de $(1 - 1/N)^N$, proche de $0{,}37$. Ces deux notes peuvent donc être très hautes pour un modèle qui ne crée rien. Il faut une autre recherche.

:::methode titre="Chercher des copies"
1. Choisis une distance entre deux images, et note-la : le résultat en dépend.
2. Tire beaucoup d'images, sans tri.
3. Pour chacune, trouve l'exemple d'entraînement le plus proche.
4. Fais de même pour de vraies images de test : c'est le repère.
5. Retiens les images bien plus proches que ce repère.
6. Regarde chaque suspecte à côté de son exemple.
:::

:::attention
Ce tri n'attrape pas toutes les copies. Avec une distance calculée pixel par pixel, une copie décalée, recadrée ou plus claire peut être loin de son exemple. Elle n'est pas retenue, donc personne ne la regarde. Recommence la recherche avec des traits calculés par un réseau : ils peuvent rapprocher deux images que les pixels séparent. Même avec les deux recherches, rien ne garantit de tout trouver.
:::

Carlini et ses coauteurs (2023) ont cherché des copies dans 175 millions d'images produites par Stable Diffusion. Ils en ont repéré 50, soit environ 0,29 par million. Sur CIFAR-10, une autre expérience a trouvé 1 280 images mémorisées pour $2^{20}$ images tirées de 16 modèles, soit environ 1 221 par million. Ces deux taux ne se comparent pas directement : les modèles, les bases et les recherches diffèrent.

:::attention
Les images présentes plusieurs fois dans la base jouent un grand rôle dans la recopie. Elles ne sont pas les seules concernées : le modèle Imagen a aussi recopié 3 images présentes une seule fois.
:::

:::point id=P4 type=nombre reponse="0.15"
Une image fabriquée est à distance 3 de son exemple le plus proche. Les images de test sont en moyenne à 20 du leur. Quel est le rapport de la première distance à la seconde ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Lequel des deux mettez-vous en service ? »"
Modèle A : meilleure vraisemblance, précision 35 %, couverture 85 %. Modèle B : vraisemblance un peu plus basse, précision 92 %, couverture 60 %. Il s'agit d'illustrer des fiches de produits, et chaque image est relue par une personne.

--- solution ---

Le raisonnement part de l'usage. Avec A, près de deux images sur trois sont loin de toute vraie image : la relecture coûte cher. Avec B, il manque 40 % des cas réels : il faut savoir lesquels. La vraisemblance de A s'explique bien, puisqu'il oublie moins de cas.

En deux phrases : « Je prends B si les produits à illustrer sont dans la partie qu'il couvre, car presque toutes ses images sont utilisables. Avant la mise en service, je cherche des copies de ses exemples, car aucune de ces trois notes ne suffit à les révéler. »
:::

## Récapitulatif {#S7}

:::resume
- La vraisemblance voit les oublis, et mal les déchets.
- Une distance nulle entre résumés ne dit pas la même forme.
- La précision part des images fabriquées, la couverture part des vraies.
- Une copie se repère par rapport à une image neuve.
- Le tri dépend de la distance choisie.
- Ne trouver aucune copie ne prouve pas leur absence.
:::

:::references
- [theis-2015] couvre : la vraisemblance et la qualité visible, le mélange à 99 % de bruit, la table d'images. En anglais.
- [metriques-synthetiques-2021] couvre : le même exemple de bruit, et des mesures point par point. En anglais.
- [ddpm-arizona-2024] couvre : les deux notes FID d'un même modèle, 3,17 et 5,24. En anglais.
- [carlini-2023] couvre : la recherche de copies dans des modèles de diffusion. En anglais.
- [reproduction-2025] couvre : le résumé de l'expérience sur CIFAR-10. En anglais.
:::
