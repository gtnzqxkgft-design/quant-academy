## Presque équitable {#S1}

:::presentation
Une marche aléatoire avance de +1 ou de −1 à chaque pas. C'est le modèle le plus simple d'une fortune de joueur, d'un capital ou d'un cours. On sait pourtant tout calculer avec : la probabilité d'être ruiné, la durée moyenne, la chance de toucher un niveau. En rapetissant les pas, on obtient le mouvement brownien du chapitre suivant.
:::

:::objectifs
- Trouver la loi de la position et son écart-type.
- Calculer une probabilité de ruine, dans un jeu équitable ou non.
- Calculer une durée moyenne de jeu.
- Utiliser le principe de réflexion pour un niveau touché en route.
- Passer d'une échelle de temps à une autre.
:::

## Où en est la marche ? {#S2}

:::propriete id=prop-marche titre="Position après n pas"
Avec $h$ hausses sur $n$ pas, la position est $S_n = 2h - n$. Le nombre de hausses suit une loi binomiale. Pour une marche équitable, la moyenne de $S_n$ est nulle et son écart-type vaut $\sqrt{n}$.
:::

:::demonstration de=prop-marche
Il y a $h$ hausses et $n - h$ baisses, donc $S_n = h - (n - h)$. Un pas équitable a une moyenne nulle et une variance de 1. Les pas sont indépendants : leurs variances s'ajoutent, et la variance de $S_n$ vaut $n$.
:::

:::point id=P1 type=nombre reponse="6"
Une marche a fait 40 pas, dont 23 vers le haut. Elle est partie de 0. Où est-elle ?
:::

## Réussir, ou tout perdre {#S3}

:::propriete id=prop-ruine titre="Ruine du joueur"
On gagne 1 avec une probabilité $p$, on perd 1 avec une probabilité $q = 1 - p$. On part de $a$ et l'on s'arrête à $b$ ou à 0. Si $p = q$, la probabilité d'atteindre $b$ est $\frac{a}{b}$. Sinon, avec $\rho = \frac{q}{p}$, elle vaut $\frac{\rho^a - 1}{\rho^b - 1}$.
:::

:::demonstration de=prop-ruine
Le cas équitable a été traité au chapitre 1. Dans l'autre cas, on regarde $M_n = \rho^{S_n}$. Compte tenu du passé, sa moyenne suivante est $\rho^{S_n}\left(p\rho + \frac{q}{\rho}\right) = \rho^{S_n}(q + p) = M_n$ : c'est une martingale, bornée entre les deux arrêts. Par le théorème d'arrêt, si $x$ est la probabilité d'atteindre $b$, on a $x\rho^b + (1 - x) = \rho^a$. On en tire $x$.
:::

Quand le jeu est favorable ($\rho < 1$) et que l'on ne s'arrête jamais, la probabilité d'être ruiné un jour vaut $\rho^a$.

:::point id=P2 type=nombre reponse="0.0625" forme=probabilite
Un jeu favorable a un rapport de 0,5. Tu pars avec 4 € et tu ne t'arrêtes jamais. Quelle est la probabilité d'être ruiné un jour ?
:::

## Combien de temps ? {#S4}

:::propriete id=prop-duree titre="Durée moyenne"
Dans un jeu équitable, en partant de $a$ et en s'arrêtant à $b$ ou à 0, le nombre moyen de parties vaut $a(b - a)$. Dans un jeu qui perd $m$ en moyenne par partie, la durée moyenne jusqu'à la ruine vaut $\frac{a}{m}$.
:::

:::demonstration de=prop-duree
On mesure la distance $S$ depuis le départ : on s'arrête à $b - a$ ou à $-a$. Comme $S_n^2 - n$ est une martingale, la durée moyenne est égale à la moyenne du carré final. Celle-ci vaut $\frac{a}{b}(b-a)^2 + \frac{b-a}{b}a^2 = \frac{a(b-a)}{b}(b - a + a) = a(b-a)$. On justifie le passage à la limite en coupant d'abord le jeu à une durée fixée.
:::

:::point id=P3 type=nombre reponse="96"
Jeu équitable par mises de 1 €. Tu pars de 8 € et tu t'arrêtes à 20 € ou à 0. Combien de parties, en moyenne ?
:::

## Retourner le chemin {#S5}

:::propriete id=prop-reflexion titre="Principe de réflexion"
Pour une marche équitable partie de 0 et un niveau $a > 0$, la probabilité de toucher $a$ en $n$ pas au plus vaut $2P(S_n > a) + P(S_n = a)$.
:::

:::demonstration de=prop-reflexion
Un chemin qui finit au-dessus de $a$, ou sur $a$, l'a forcément touché. Reste à compter ceux qui touchent $a$ et finissent en dessous. On retourne la partie qui suit le premier passage à $a$ : on obtient un chemin de même longueur, aussi probable, qui finit au-dessus. La correspondance marche dans les deux sens, donc ces chemins ont la probabilité $P(S_n > a)$.
:::

:::attention
Le calcul demande une marche équitable. Avec une pente, un chemin et son miroir n'ont plus la même probabilité.
:::

:::point id=P4 type=nombre reponse="0.14" forme=probabilite
Un cours suit une marche équitable à tout petits pas. Il a une probabilité de 0,07 de finir au-dessus de 130. Quelle est la probabilité qu'il touche 130 en route ?
:::

## Des pas de plus en plus petits {#S6}

:::propriete id=prop-limite titre="Vers le mouvement brownien"
On fait $n$ pas équitables par unité de temps, chacun de taille $\frac{1}{\sqrt{n}}$. La variance par unité de temps reste égale à 1. Quand $n$ grandit, la position au temps $t$ se rapproche d'une loi normale de moyenne 0 et de variance $t$. Le processus limite est le mouvement brownien (résultat admis).
:::

:::point id=P5 type=nombre reponse="10" unite="%"
L'écart-type d'une journée est de 2 %. Les jours sont indépendants. Quel est l'écart-type sur 25 jours ?
:::

## Comme un quant {#S7}

:::exemple titre="Un ordre de vente, sur un exemple fictif"
Un cours vaut 100. Il suit une marche équitable à petits pas, avec un écart-type de 1 par jour. On place un ordre de vente à 90, pour 25 jours. Quelle est la probabilité qu'il se déclenche ?

--- solution ---

1. **Écart-type sur 25 jours** : $1 \times \sqrt{25} = 5$.
2. **Distance** : 90 est à 10 du départ, soit 2 écarts-types.
3. **Finir sous 90** : une loi normale passe sous −2 écarts-types avec une probabilité d'environ 0,023.
4. **Toucher 90** : environ $2 \times 0{,}023 = 0{,}046$.
5. **Limite** : ce modèle ignore les sauts et les périodes agitées. Dans la réalité, c'est plus fréquent.
:::

**Ton tour.** Lance une pièce trente fois, et note la position après chaque lancer. Quel est le plus haut niveau touché ? Est-ce aussi ta position finale ?

## Récapitulatif {#S8}

:::resume
- Position : deux fois les hausses, moins les pas.
- Distance typique : racine du nombre de pas.
- Ruine : le rapport perdre sur gagner décide.
- Durée équitable : produit des deux distances.
- Toucher un niveau : environ deux fois finir au-delà.
- Jeu défavorable : chaque partie de plus coûte.
:::

:::references
- [bertsekas-tsitsiklis] couvre : la ruine du joueur, les marches et la loi binomiale ; en anglais.
- [mit-18-s096] couvre : les marches aléatoires et leur limite brownienne ; en anglais.
:::
