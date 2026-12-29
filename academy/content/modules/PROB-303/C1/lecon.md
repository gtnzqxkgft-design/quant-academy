## Laquelle est la Bourse ? {#S1}

:::presentation
Une série temporelle est une suite de mesures dans l'ordre du temps : un cours, une température, des ventes. L'ordre compte, et l'œil se trompe souvent. Ce chapitre donne les premiers outils : reconnaître une série stable, mesurer sa mémoire, et la comparer au hasard.
:::

:::objectifs
- Dire si une série est stationnaire, et ce qui bouge sinon.
- Calculer et lire une autocorrélation.
- Séparer un lien réel d'un lien dû au hasard.
- Reconnaître une marche aléatoire et mesurer son incertitude.
- Passer des prix aux rendements.
:::

## Ce qui ne change pas {#S2}

:::definition id=def-stationnaire titre="Série stationnaire"
Une série dont la moyenne et la variance restent les mêmes dans le temps, et où la corrélation entre deux dates dépend seulement de leur **écart**. On dit aussi : stationnaire au sens faible.
:::

:::point id=P1 type=nombre reponse="0.2"
Dans une série stationnaire, la corrélation entre le jour 1 et le jour 4 vaut 0,2. Que vaut-elle entre le jour 30 et le jour 33 ?
:::

## Se ressembler à soi-même {#S3}

:::definition id=def-autocorrelation titre="Autocorrélation de retard k"
On retire la moyenne. On multiplie chaque valeur par celle qui la précède de $k$ rangs, on additionne, puis on divise par la somme des carrés. Le résultat est entre −1 et 1. Le graphique de ces nombres, retard après retard, s'appelle souvent ACF.
:::

:::point id=P2 type=nombre reponse="0.4"
Somme des produits de voisins : 20. Somme des carrés : 50. Autocorrélation de retard 1 ?
:::

## Un lien, ou du bruit ? {#S4}

:::definition id=def-bruit titre="Bruit blanc"
Une série de moyenne nulle et de variance fixe, sans aucune corrélation entre ses dates. Cela n'interdit pas d'autres liens : les **carrés** peuvent rester corrélés.
:::

:::propriete id=prop-bande titre="Bande du hasard"
Pour un bruit blanc de $n$ valeurs indépendantes, environ 95 % des autocorrélations calculées restent entre $-\frac{2}{\sqrt{n}}$ et $\frac{2}{\sqrt{n}}$.
:::

:::propriete id=prop-ljung titre="Juger toutes les barres ensemble"
$Q = n(\rho_1^2 + \rho_2^2 + \dots + \rho_m^2)$. Sans aucun lien, $Q$ suit à peu près une loi du khi-deux à $m$ degrés de liberté. Le test de Ljung-Box ajoute une petite correction utile quand $n$ est faible.
:::

:::point id=P3 type=nombre reponse="0.08"
Une série de 625 valeurs. Quel est le bord de la bande du hasard ?
:::

## La marche au hasard {#S5}

:::propriete id=prop-marche titre="Marche aléatoire"
$x_t = x_{t-1} + e_t$, où les $e_t$ sont sans lien, de variance $\sigma^2$. En partant de 0, la variance de $x_t$ vaut $t\sigma^2$ et son écart-type $\sigma\sqrt{t}$. Elle n'est pas stationnaire.
:::

:::demonstration de=prop-marche
$x_t = e_1 + e_2 + \dots + e_t$. Ces termes ne sont pas corrélés, donc leurs variances s'ajoutent : $t$ fois $\sigma^2$. Cette variance dépend de la date $t$ : la série ne peut pas être stationnaire.
:::

:::point id=P4 type=nombre reponse="21"
Une marche aléatoire avance par pas d'écart-type 3. Quel est l'écart-type de sa position après 49 pas ?
:::

## Des prix aux rendements {#S6}

:::propriete id=met-differences titre="Différencier"
On remplace chaque valeur par sa variation depuis la veille : $x_t - x_{t-1}$. Une marche aléatoire devient un bruit blanc. Pour un prix, on prend plutôt le rendement : la variation divisée par le prix de la veille.
:::

:::attention
Différencier une série déjà stationnaire crée un lien artificiel. Un bruit blanc différencié a une autocorrélation de −0,5 au retard 1.
:::

:::point id=P5 type=nombre reponse="-2"
Une série vaut 4, puis 7, puis 5. Quelle est sa dernière différence ?
:::

## Comme un quant {#S7}

:::exemple titre="Examiner une série inconnue"
On te donne 400 cours quotidiens. Que fais-tu avant tout modèle ?

--- solution ---

1. **Les prix.** Leur autocorrélation descend très lentement : ils errent. On passe aux rendements.
2. **Les rendements.** Moyenne et variance des deux moitiés : proches ? Si l'agitation triple, on le note.
3. **Les barres.** Bande : $2 \div 20 = 0{,}10$. On compte celles qui dépassent, puis on calcule $Q$.
4. **Les carrés.** S'ils sont liés, l'agitation se prévoit en partie, pas la direction.
5. **L'argent.** Un lien visible doit encore payer les frais.
:::

**Ton tour.** Lance une pièce trente fois. Trace la somme, +1 ou −1. Montre la courbe à quelqu'un et demande-lui quand il aurait fallu acheter.

## Récapitulatif {#S8}

:::resume
- Stationnaire : moyenne, variance et liens fixes.
- Autocorrélation : produits décalés sur somme des carrés.
- Bruit blanc : barres sous $\frac{2}{\sqrt{n}}$, presque toutes.
- Marche aléatoire : écart-type en $\sigma\sqrt{t}$, aucun retour.
- On modélise les rendements, pas les prix.
:::

:::references
- [mit-18-s096] couvre : l'analyse des séries temporelles et la stationnarité, appliquées à la finance ; en anglais.
- [hyndman-prevision] couvre : l'autocorrélation, le bruit blanc, la marche aléatoire et la différenciation ; en anglais.
:::
