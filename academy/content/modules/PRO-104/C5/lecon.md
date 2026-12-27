## Un nombre, un seul endroit {#S1}

:::presentation
Une petite brûlerie de café (exemple fictif) veut embaucher. Son classeur annonce une caisse positive en juin. Pour tester l'embauche, il faut changer des nombres recopiés dans des dizaines de formules. Ce chapitre apprend à bâtir un modèle : les hypothèses d'un côté, les calculs au milieu, les résultats au bout. Ensuite, on le bouscule sans le casser.
:::

:::objectifs
- Ranger un classeur en trois zones : hypothèses, calculs, résultats.
- Écrire chaque hypothèse une seule fois et l'appeler par une référence.
- Fixer une référence avec le signe dollar avant de copier.
- Construire une trésorerie sur six mois.
- Faire varier deux hypothèses et dire laquelle compte le plus.
:::

La lecture et les questions se font sur téléphone. Deux cartes et un travail demandent un ordinateur et un tableur. La Brûlerie Amarante et tous les montants sont des exemples fictifs.

:::definition id=def-hypothese titre="Hypothèse, calcul, résultat"
Une **hypothèse** est un nombre que l'on choisit ou que l'on suppose : un prix, une quantité, un loyer. Un **calcul** est une formule. Un **résultat** est la réponse que l'on lit pour décider. Un **modèle** est un classeur qui relie les trois, dans cet ordre.
:::

Un nombre tapé au milieu d'une formule est **écrit en dur**. `=800*12` donne le bon total aujourd'hui. Le jour où le prix change, il faut retrouver toutes les formules qui contiennent 12, et une seule oubliée suffit à fausser la suite.

:::exemple titre="Le prix change"
Un classeur calcule les ventes, la commission de la banque et la marge. Le prix, 12 €, y est tapé dans 18 formules. Il passe à 13 €. Que faut-il faire, avant et après réorganisation ?

--- solution ---

1. **En dur.** Corriger 18 formules, et vérifier qu'aucune autre ne contient un 12 qui désigne autre chose.
2. **Une cellule.** Écrire 12 dans une cellule d'hypothèse, et mettre dans les formules l'adresse de cette cellule.
3. **Ensuite.** Le prix passe à 13 : une seule saisie, et les 18 formules suivent.
:::

:::point id=P1 type=nombre reponse="4500" unite="€"
La cellule B2 contient un prix, 15, et B3 une quantité, 250. La cellule B5 contient `=B2*B3`. Tu tapes 18 dans B2. Que vaut B5 ?
:::

## Le dollar tient la cellule {#S2}

:::definition id=def-absolue titre="Référence absolue et référence mixte"
`$B$2` est une référence **absolue** : elle reste sur B2 quand on copie la formule. `B$2` fixe seulement la ligne, `$B2` seulement la colonne : ce sont des références **mixtes**. Sans dollar, la référence se déplace avec la copie.
:::

:::propriete id=prop-une-fois titre="Une hypothèse, un effet complet"
Si un prix n'est écrit que dans une cellule et que toutes les formules l'appellent, changer cette cellule recalcule tout ce qui dépend du prix, et rien d'autre.
:::

:::demonstration de=prop-une-fois
Le tableur recalcule une formule quand l'une des cellules qu'elle appelle change, directement ou à travers d'autres formules. Toute grandeur qui dépend du prix l'appelle donc par une chaîne de références, et elle est recalculée. Une formule sans aucune chaîne vers cette cellule ne dépend pas d'elle, et ne bouge pas. Un 12 tapé en dur n'est relié à rien : il resterait à l'ancien prix.
:::

La touche F4, sous Excel et LibreOffice sur la plupart des claviers, ajoute les dollars pendant la saisie. Sous Google Sheets aussi. Sur certains ordinateurs portables, il faut appuyer en même temps sur la touche Fn.

## Six mois de caisse {#S3}

:::definition id=def-treso titre="Trésorerie d'un mois"
La **trésorerie** de fin de mois est celle du début, plus l'argent **encaissé**, moins l'argent **payé** pendant le mois. Une vente faite mais pas encore payée par le client ne compte pas encore.
:::

:::exemple titre="Deux mois à la main"
Exemple fictif. Départ : 5 000 €. Ventes : 4 000 € en janvier, 4 500 € en février. La moitié est encaissée le mois même, le reste le mois suivant. Paiements : 5 500 € par mois.

--- solution ---

1. **Janvier.** Encaissé : 2 000 €. Fin de mois : $5\,000 + 2\,000 - 5\,500 = 1\,500$ €.
2. **Février.** Encaissé : $2\,250 + 2\,000 = 4\,250$ €. Fin de mois : $1\,500 + 4\,250 - 5\,500 = 250$ €.
3. **Lecture.** La fin d'un mois est le début du suivant : la formule se copie vers la droite.
:::

:::python
```python
solde = 8000
ventes_avant = 0
quantite = 800
for mois in range(1, 7):
    ventes = 12 * quantite
    encaisse = 0.6 * ventes + 0.4 * ventes_avant
    solde = solde + encaisse - 5 * quantite - 6500
    print(mois, round(solde))
    ventes_avant = ventes
    quantite = quantite * 1.05
```

```sortie
1 3260
2 2448
3 1920
4 1691
5 1776
6 2190
```
:::

:::point id=P2 type=nombre reponse="3700" unite="€"
Caisse en début de mois : 2 500 €. Ventes du mois : 6 000 €, dont 70 % encaissées dans le mois. Encaissé des ventes précédentes : 1 500 €. Paiements : 4 500 €. Quelle est la caisse en fin de mois ?
:::

## Bousculer le modèle {#S4}

:::definition id=def-sensibilite titre="Analyse de sensibilité"
Une **analyse de sensibilité** change une hypothèse à la fois, d'une même proportion, et note l'effet sur le résultat. Une **table à deux entrées** croise les valeurs de deux hypothèses : une en lignes, l'autre en colonnes.
:::

Dans une table à deux entrées, chaque case appelle la valeur de sa ligne et celle de sa colonne. Il faut donc une référence qui garde la colonne, `$A3`, et une qui garde la ligne, `B$2`.

:::finance sans_donnees="la brûlerie est fictive ; la méthode vaut pour un budget réel"
Un prêteur ou un investisseur demande rarement un seul chiffre. Il demande ce qui se passe si le prix ou les quantités sont moins bons que prévu. Un modèle à hypothèses séparées répond en une minute, et montre quelle hypothèse il faut vérifier en premier.
:::

## Comme en entretien {#S5}

:::exemple titre="Répondre à voix haute"
« Comment vérifiez-vous qu'un modèle de budget tient la route ? »

--- solution ---

1. **Comment y penser.** La structure d'abord, puis des valeurs extrêmes dont on connaît la réponse.
2. **À voix haute.** « Je cherche les nombres écrits dans les formules. Puis je mets les ventes à zéro : la caisse doit baisser exactement des charges fixes chaque mois. »
:::

:::resume
- Hypothèses, calculs, résultats : trois zones, dans cet ordre.
- Une hypothèse est écrite une fois ; les formules l'appellent.
- `$B$2` ne bouge pas à la copie ; `B$2` garde la ligne, `$B2` garde la colonne.
- Trésorerie : début, plus encaissé, moins payé.
- Sensibilité : une hypothèse à la fois, de la même proportion.
- Deux hypothèses : une table, lignes et colonnes.
- Contrôle : une valeur extrême dont on connaît la réponse.
:::

:::references
- [icaew-modelling] couvre : séparer données, calculs et résultats, éviter les nombres écrits dans les formules et rendre un classeur relisible ; en anglais.
:::
