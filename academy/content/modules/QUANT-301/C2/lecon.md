## De quelle taille, les pas ? {#S1}

:::presentation
Au chapitre 1, on te donnait les deux cours possibles. Dans la vraie vie, personne ne te les donne. Le modèle de **Cox, Ross et Rubinstein** les fabrique à partir d'un seul nombre : la volatilité.
:::

:::objectifs
- Régler $u$ et $d$ sur une volatilité et une durée de pas.
- Calculer $q$ et repérer un arbre mal réglé.
- Valoriser une option européenne à plusieurs pas.
- Valoriser une option américaine.
:::

## Régler l'arbre {#S2}

:::definition id=def-crr titre="Arbre de Cox-Ross-Rubinstein"
La durée $T$ est découpée en $n$ pas de durée $\Delta t = \frac{T}{n}$. À chaque pas, l'action est multipliée par
$$u = e^{\sigma \sqrt{\Delta t}} \qquad \text{ou} \qquad d = e^{-\sigma \sqrt{\Delta t}} = \frac{1}{u}.$$
La probabilité risque-neutre d'une hausse est $q = \frac{e^{r \Delta t} - d}{u - d}$. Il faut $\sigma \sqrt{\Delta t} > r \Delta t$.
:::

:::attention
Le rendement attendu de l'action n'apparaît nulle part.
:::

:::point id=P1 type=nombre reponse="0.15"
$\sigma = 30$ % par an, quatre pas par an. Combien vaut $\sigma \sqrt{\Delta t}$ ?
:::

## La probabilité dans cet arbre {#S3}

:::propriete id=prop-variance titre="Pourquoi la racine du temps"
Les pas sont indépendants : leurs **variances** s'ajoutent. Sur un pas, le rendement logarithmique vaut $+\sigma \sqrt{\Delta t}$ ou $-\sigma \sqrt{\Delta t}$. Quand $q$ est proche de $\frac{1}{2}$, sa variance est proche de $\sigma^2 \Delta t$. Sur $n$ pas, on retrouve $n \sigma^2 \Delta t = \sigma^2 T$.
:::

:::demonstration de=prop-variance
Le carré du rendement vaut toujours $\sigma^2 \Delta t$. Son espérance est $(2q - 1) \sigma \sqrt{\Delta t}$. La variance vaut donc $\sigma^2 \Delta t \left(1 - (2q - 1)^2\right)$. Quand les pas raccourcissent, $q$ s'approche de $\frac{1}{2}$ et la parenthèse de 1.
:::

:::point id=P2 type=nombre reponse="0.52" forme=probabilite
$u = 1{,}25$, $d = 0{,}8$, et un euro placé devient 1,034 €. Quelle est la probabilité risque-neutre d'une hausse ?
:::

## Valoriser à plusieurs pas {#S4}

:::propriete id=prop-retour titre="Remonter l'arbre"
À la fin, l'option vaut son gain. À chaque nœud précédent,
$$V = e^{-r \Delta t} \left( q V_u + (1 - q) V_d \right).$$
:::

:::exemple titre="Un put européen à deux pas"
$u = 2$, $d = 0{,}5$, un euro placé devient 1,25 €. L'action vaut 40 €, le prix d'exercice 50 €. Que vaut le put ?

--- solution ---

$q = 0{,}5$, donc chaque nœud vaut $0{,}4 \times$ (haut + bas). À la fin : 0 €, 10 €, 40 €. Un pas avant : 4 € et 20 €. Aujourd'hui : $0{,}4 \times 24 = 9{,}60$ €.
:::

:::point id=P3 type=nombre reponse="16" unite="€"
$q = 0{,}5$. Une option vaudra 30 € ou 10 €. Un euro placé devient 1,25 €. Que vaut-elle maintenant ?
:::

## Attendre ou exercer {#S5}

:::propriete id=prop-americaine titre="Option américaine dans un arbre"
À chaque nœud, on compare l'exercice immédiat et la valeur de l'attente, puis on garde le plus grand. Sur une action sans dividende, un call américain vaut autant qu'un call européen. Un put américain peut valoir plus.
:::

:::point id=P4 type=nombre reponse="18" unite="€"
Un put américain a un prix d'exercice de 70 €. L'action vaut 52 €, et attendre vaut 15 €. Que vaut l'option ?
:::

## Comme un quant {#S6}

:::methode titre="Construire un arbre"
1. Choisis le nombre de pas : $\Delta t = T \div n$.
2. Calcule $u$, $d$, puis $q$. Vérifie que $q$ est entre 0 et 1.
3. Écris les gains à la fin.
4. Remonte. Pour une option américaine, compare à chaque nœud.
5. Recommence avec un pas de plus, et prends la moyenne.
:::

**Ton tour.** Valorise un call de prix d'exercice 40 € dans l'arbre de l'exemple, en européen puis en américain. Que remarques-tu ?

## Récapitulatif {#S7}

:::resume
- $u = e^{\sigma \sqrt{\Delta t}}$ et $d = 1/u$.
- Les variances s'ajoutent, d'où la racine du temps.
- Il faut $0 < q < 1$ ; sinon, le pas est trop long.
- On remonte de la fin vers aujourd'hui.
- Option américaine : le plus grand entre exercer et attendre.
:::

:::references
- [hull-options] couvre : les arbres binomiaux et les options américaines ; ouvrage non vérifié en ligne.
- [mit-18-s096] couvre : le modèle binomial ; en anglais.
:::
