## Dix taux, trois nombres {#S1}

:::presentation
Une table a souvent des dizaines de colonnes qui bougent ensemble. L'analyse en composantes principales trouve les quelques directions où il se passe vraiment quelque chose. C'est le théorème spectral, appliqué à une matrice de covariance.
:::

:::objectifs
- Centrer une table et calculer sa matrice de covariance.
- Trouver les axes principaux, et la part de variance de chacun.
- Calculer le score d'un jour, et le reconstruire.
- Lire un axe sans lui faire dire trop.
:::

Les données de ce chapitre sont inventées.

## Préparer la table {#S2}

:::definition id=def-centrer titre="Centrer, puis covariance"
On retire à chaque colonne sa moyenne. La table centrée s'appelle $X$, avec une ligne par jour. Sa matrice de covariance est $C = \frac{1}{n - 1}X^{T}X$.
:::

$C$ est symétrique, et ses valeurs propres ne sont jamais négatives : $w^{T}Cw$ est la variance des nombres $Xw$, donc une moyenne de carrés.

:::point id=P1 type=nombre reponse="4"
Trois jours : 7, 1 et 1 %. Après centrage, que devient le premier nombre ? (exemple fictif)
:::

## Le grand axe {#S3}

:::propriete id=prop-axe titre="Axes principaux"
La variance du nuage le long d'une direction $w$ de longueur 1 est $w^{T}Cw$. Elle est la plus grande dans la direction propre de la plus grande valeur propre $\lambda_1$, et elle y vaut $\lambda_1$.
:::

:::demonstration de=prop-axe
On écrit $w$ dans la base des directions propres : $w = a_1v_1 + \dots + a_pv_p$, avec $a_1^2 + \dots + a_p^2 = 1$. Alors $w^{T}Cw = \lambda_1a_1^2 + \dots + \lambda_pa_p^2$. C'est une moyenne des valeurs propres, qui ne dépasse jamais la plus grande. Elle l'atteint pour $w = v_1$.
:::

:::propriete id=prop-scores titre="Des scores sans lien"
Les scores de deux axes principaux différents ont une covariance nulle.
:::

:::demonstration de=prop-scores
Cette covariance vaut $v_1^{T}Cv_2 = \lambda_2\, v_1^{T}v_2$. Les deux directions sont perpendiculaires, donc elle est nulle.
:::

:::point id=P2 type=nombre reponse="7"
$C = \begin{pmatrix} 5 & 2 \\ 2 & 5 \end{pmatrix}$. Quelle est la variance le long de $(1 \,; 1)$, ramené à la longueur 1 ?
:::

## Combien d'axes garder ? {#S4}

:::definition id=def-part titre="Part de variance expliquée"
L'axe $i$ explique la part $\frac{\lambda_i}{\lambda_1 + \dots + \lambda_p}$. Le total est aussi la somme des variances des colonnes.
:::

La seconde phrase vient de la trace : la somme de la diagonale de $C$ est la somme de ses valeurs propres.

:::attention
« Garder 90 % » est une habitude, pas une loi. Avec beaucoup de colonnes et peu de jours, même du hasard pur donne un premier axe qui semble compter.
:::

:::point id=P3 type=nombre reponse="80" unite="%"
Les valeurs propres sont 8, 1 et 1. Quelle part explique le premier axe ?
:::

## Le score d'un jour {#S5}

:::definition id=def-score titre="Score et reconstruction"
Le score d'un jour $x$ sur l'axe $v$ est $x^{T}v$. Avec cet axe seulement, on reconstruit le jour par : score fois $v$. Avec tous les axes, la reconstruction est exacte.
:::

La variance perdue est la somme des valeurs propres jetées.

:::point id=P4 type=nombre reponse="6"
Un axe a pour poids $(0{,}6 \,; 0{,}8)$. Un jour centré donne $(10 \,; 0)$. Quel est son score ?
:::

## Lire un axe {#S6}

:::propriete id=prop-correl titre="Deux colonnes réduites"
Si deux colonnes ont une variance de 1 et une corrélation $\rho$ positive, le premier axe est $(1 \,; 1)$, et il explique la part $\frac{1 + \rho}{2}$.
:::

:::demonstration de=prop-correl
La matrice $\begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix}$ multiplie $(1 \,; 1)$ par $1 + \rho$, et $(1 \,; -1)$ par $1 - \rho$. Le total vaut 2.
:::

Trois réflexes, avant de raconter un axe :

- **Le signe** est un choix. On peut tout retourner.
- **Les unités** comptent. Si les colonnes n'ont pas la même, on divise chacune par son écart-type.
- **Le nom** est une hypothèse. Le calcul décrit, il n'explique pas.

:::point id=P5 type=nombre reponse="70" unite="%"
Deux colonnes ramenées à une variance de 1 ont une corrélation de 0,4. Quelle part explique le premier axe ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Tu as les rendements de 200 actions, sur deux ans. Fais-moi une analyse en composantes principales. » (exemple fictif)

--- solution ---

1. **Préparer.** Je centre chaque colonne. Je la divise par son écart-type si les actions n'ont pas du tout la même agitation.
2. **Calculer.** Je passe par les valeurs singulières de la table : c'est plus précis que de former $X^{T}X$.
3. **Choisir.** Je compare les valeurs propres à celles d'une table de hasard, de même taille.
4. **Lire.** Premier axe : tous les poids de même signe, c'est le marché. Les suivants opposent souvent des secteurs.
5. **Vérifier.** Je recommence sur une autre période. Un axe qui change tout le temps ne sert à rien.
:::

**Ton tour.** Prends trois grandeurs qui bougent ensemble dans ta vie : sommeil, travail, humeur. Écris les poids que tu devines pour le premier axe, puis donne-lui un nom.

## Récapitulatif {#S8}

:::resume
- On centre, puis on calcule la matrice de covariance.
- Les axes sont ses directions propres, perpendiculaires.
- La valeur propre est la variance de l'axe.
- Part : valeur propre, divisée par le total.
- Score : produit scalaire du jour et de l'axe.
- Signe libre, unités à surveiller, nom à prouver.
:::

:::references
- [mit-18-06] couvre : les matrices symétriques et les valeurs singulières, dont cette méthode est une application ; en anglais.
- [strang-linear-algebra] couvre : l'analyse en composantes principales par les valeurs singulières ; en anglais.
:::
