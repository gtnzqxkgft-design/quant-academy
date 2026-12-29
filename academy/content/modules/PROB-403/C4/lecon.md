## Entre deux mesures {#S1}

:::presentation
Un cours bouge sans arrêt. L'ordinateur, lui, avance par sauts. Chaque saut crée une petite erreur, qui va souvent dans le même sens. Ce chapitre montre comment la mesurer, la réduire, et où dépenser son temps de calcul.
:::

:::objectifs
- Faire un pas d'Euler avec du hasard.
- Prévoir l'effet du nombre de pas sur l'erreur.
- Utiliser la correction de Milstein quand elle sert.
- Répartir le calcul entre pas et trajectoires.
:::

## Un pas, avec du hasard {#S2}

:::propriete id=prop-euler titre="Schéma d'Euler-Maruyama"
Pour $\mathrm{d}S = m S \, \mathrm{d}t + \sigma S \, \mathrm{d}W$, un pas $h$ et un tirage normal $Z$ :

$$S' = S + m S h + \sigma S \sqrt{h} \, Z$$
:::

:::point id=P1 type=nombre reponse="88"
Cours : 80 €. Tendance nulle. Volatilité : 0,5. Pas : 0,01 an. Tirage : 2. Nouveau cours, en € ?
:::

## De combien se trompe-t-on ? {#S3}

:::definition id=def-ordres titre="Erreur faible, erreur forte"
- **Faible** : l'erreur sur une moyenne, par exemple un prix. Avec Euler, elle suit le pas $h$.
- **Forte** : l'erreur sur chaque chemin, avec les mêmes chocs. Avec Euler, elle suit $\sqrt{h}$.

Ces ordres sont admis ici. Ils supposent des fonctions assez régulières.
:::

:::attention
Le brownien géométrique a une formule exacte : $S' = S \, e^{(m - \sigma^2 / 2) h + \sigma \sqrt{h} Z}$. Elle ne fait aucune erreur, même sur un grand pas.
:::

:::point id=P2 type=nombre reponse="0,04"
Avec 50 pas, Euler donne un biais de 0,24 € sur un prix. Quel biais avec 300 pas, en € ?
:::

## La correction de Milstein {#S4}

:::propriete id=prop-milstein titre="Schéma de Milstein"
Au pas d'Euler, on ajoute :

$$\frac{1}{2} \, \sigma^2 S h \, (Z^2 - 1)$$

L'erreur forte suit alors $h$ au lieu de $\sqrt{h}$. L'erreur faible suit toujours $h$.
:::

:::demonstration de=prop-milstein
Pendant le pas, $S$ s'écarte de sa valeur de départ d'environ $\sigma S W$, où $W$ est le brownien compté depuis le début du pas. Le choc oublié vaut donc $\sigma^2 S \int W \, \mathrm{d}W$. Le lemme d'Itô donne $\int W \, \mathrm{d}W = (W^2 - h) / 2$, avec $W = \sqrt{h} Z$ en fin de pas : on trouve $\frac{1}{2} \sigma^2 S h (Z^2 - 1)$.
:::

:::point id=P3 type=nombre reponse="0,08"
$\frac{1}{2} \sigma^2 S h = 0{,}01$ et $Z = -3$. Correction de Milstein ?
:::

## Où dépenser le calcul ? {#S5}

:::propriete id=prop-budget titre="Le coût de la précision"
Avec Euler, diviser l'erreur totale par $k$ demande $k$ fois plus de pas et $k^2$ fois plus de trajectoires, soit $k^3$ fois plus de calculs.
:::

:::demonstration de=prop-budget
Le biais suit le pas : il faut $k$ fois plus de pas. L'erreur standard suit l'inverse de la racine du nombre de trajectoires : il en faut $k^2$ fois plus. Le coût est le produit des deux.
:::

:::point id=P4 type=nombre reponse="50"
Avec 10 pas, le biais d'Euler est de 0,40 €. Combien de pas pour 0,08 € ?
:::

## Comme un quant {#S6}

Le même prix moyen, avec de plus en plus de pas. La valeur exacte est $100 \, e^{0{,}5} \approx 164{,}87$ :

```python
def moyenne(pas):
    s = 100
    h = 1 / pas
    for i in range(pas):
        s += s * 0.5 * h
    return s

for pas in [1, 2, 4, 8, 16]:
    x = moyenne(pas)
    print(pas, round(164.872 - x, 2))
```

L'erreur est bientôt divisée par 2 à chaque ligne.

:::exemple titre="Extrapoler vers un pas nul"
Euler donne 6,30 € avec 50 pas, et 6,24 € avec 100 pas. Quel prix pour un pas nul ?

--- solution ---

De 50 à 100 pas, le biais a été divisé par 2 : il a perdu 0,06 €. Il reste donc 0,06 € à retirer : 6,18 €.
:::

## Récapitulatif {#S7}

:::resume
- Euler : tendance × $h$, choc × $\sqrt{h}$.
- Deux fois plus de pas : biais divisé par 2.
- Milstein : utile si la taille du choc dépend du niveau.
- Erreur ÷ $k$ : calcul × $k^3$.
- Un contrat qui regarde tout le chemin demande des pas fins.
:::

:::references
- [mit-18-s096] couvre : équations différentielles stochastiques et formule d'Itô ; cours avancé, en anglais.
- [hull-options] couvre : simulation pas à pas d'un cours ; ouvrage non vérifié en ligne.
- [python-tutoriel-fr] couvre : les boucles et les fonctions des programmes.
:::
