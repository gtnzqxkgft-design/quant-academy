## La paire de rêve {#S1}

:::presentation
Une stratégie de paires commence par une liste. Tu vas l'écrire en Python : ramener les prix à 1, mesurer les distances, trier par métier. Et surtout, apprendre à ne pas te laisser séduire par le hasard.
:::

:::objectifs
- Mesurer la distance entre deux parcours de prix.
- Compter les fausses paires qu'un test laisse passer.
- Exiger une raison économique et un écart qui paie les frais.
- Séparer la période du choix de celle de la mesure.
:::

:::attention
Les actions de ce chapitre sont inventées. Rien ici n'est un conseil d'achat ou de vente.
:::

## Mesurer la ressemblance {#S2}

:::definition id=def-distance titre="Distance entre deux parcours"
On divise chaque prix par le premier : $a_t = \dfrac{A_t}{A_0}$ et $b_t = \dfrac{B_t}{B_0}$. La **distance** est $\sum_t (a_t - b_t)^2$.
:::

:::point id=P1 type=nombre reponse="1.15"
Une action passe de 80 à 92 €. Ramenée à 1 au départ, combien vaut-elle ?
:::

## Les faux espoirs {#S3}

:::propriete id=prop-faux titre="Fausses découvertes attendues"
Si aucune des $M$ paires n'est liée, un test au seuil $\alpha$ en valide $M \alpha$ en moyenne.
:::

:::demonstration de=prop-faux
Pour chaque paire, on note 1 si elle passe, 0 sinon. L'espérance de cette variable est $\alpha$. L'espérance d'une somme est la somme des espérances, même si les paires partagent des actions : $M \times \alpha$.
:::

:::python
```python
import random
from itertools import combinations
import numpy as np

g = random.Random(3)

def marche():
    p = [100]
    for _ in range(250):
        h = 1 + g.gauss(0, 0.01)
        p.append(p[-1] * h)
    return np.array(p)

cours = [marche() for _ in range(40)]
c = np.corrcoef(cours)
paires = combinations(range(40), 2)
v = [c[i, j] for i, j in paires]
n = sum(x > 0.8 for x in v)
print(len(v), 'paires sans lien')
print(n, 'au-dessus de 0,8')
```
:::

Quarante marches au hasard, aucun lien, et pourtant beaucoup de paires semblent se suivre. Change la graine 3 et relance.

:::point id=P2 type=nombre reponse="30"
600 paires sans lien, seuil de 5 %. Combien passent en moyenne ?
:::

## Une raison de revenir {#S4}

:::methode titre="Trois filtres avant de mesurer"
1. Le même métier, les mêmes clients ou la même matière première.
2. Des actions faciles à acheter, à vendre et à emprunter.
3. Un écart qui s'ouvre assez pour payer quatre ordres.
:::

:::point id=P3 type=nombre reponse="950"
100 actions en 5 métiers de 20. Combien de paires du même métier ?
:::

## Choisir avant, mesurer après {#S5}

:::definition id=def-formation titre="Formation et négociation"
La **période de formation** sert à choisir les paires. La **période de négociation**, juste après, sert à les acheter et les vendre. On avance ensuite, et on recommence.
:::

La base doit contenir les actions qui existaient à l'époque, y compris celles qui ont disparu depuis.

:::point id=P4 type=nombre reponse="6"
48 mois de données. On choisit sur 12 mois, on négocie 6 mois, on avance de 6 mois. Combien de tours ?
:::

## Comme un quant {#S6}

:::exemple titre="« Comment choisissez-vous vos paires ? »"
Une question d'entretien.

--- solution ---

Je pars des actions qui existaient à l'époque. Je ne forme des paires que dans un même métier. Je mesure la distance sur un an, je garde peu de paires, et je calcule combien le hasard en aurait validé. Je négocie sur les six mois suivants, puis je compare à des paires tirées au hasard.
:::

## Récapitulatif {#S7}

:::resume
- Distance : prix ramenés à 1, somme des carrés des écarts.
- $M$ essais au seuil $\alpha$ : $M\alpha$ faux.
- Une raison économique, et un écart plus grand que les frais.
- Choisir sur une période, mesurer sur la suivante.
:::

:::references
- [gatev-2006] couvre : sélection par la distance, formation puis négociation, comparaison au hasard ; article non ouvert, en anglais.
- [numpy-debutants] couvre : tableaux et tranches ; en anglais.
- [mit-18-s096] couvre : séries temporelles en finance ; en anglais.
:::
