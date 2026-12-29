## Un seul jour de décalage {#S1}

:::presentation
Une règle bien écrite peut encore mentir. Tu vas la rejouer sur le passé sans jamais utiliser l'avenir, payer tous les frais, avancer tour par tour, puis la comparer à des paires prises au hasard.
:::

:::objectifs
- Calculer un résultat quotidien avec la position de la veille.
- Retirer les ordres, l'emprunt et les dividendes.
- Enchaîner des périodes de choix et de négociation.
- Mesurer ce que ton choix apporte face au hasard.
:::

:::attention
Tous les résultats de ce chapitre sont inventés. Un bon test sur le passé ne promet rien pour l'avenir.
:::

## Le résultat, jour après jour {#S2}

:::definition id=def-resultat titre="Résultat du jour"
$g_t = p_{t-1} \, (e_t - e_{t-1})$, où $p_{t-1}$ est la position prise la **veille au soir**, et $e_t$ l'écart de ce soir.
:::

On suppose ici que l'ordre passe au prix du soir. Plus prudent encore : attendre le lendemain, donc utiliser $p_{t-2}$. Un bon résultat doit survivre à ce second décalage.

:::point id=P1 type=nombre reponse="3" unite=€
Hier soir, position de −1. L'écart passe de 50 à 47 €. Résultat du jour, en € ?
:::

## La facture {#S3}

:::definition id=def-facture titre="Coût d'une opération"
- Quatre ordres : deux pour entrer, deux pour sortir.
- L'emprunt des titres vendus, payé pour chaque jour gardé.
- Les dividendes des titres vendus, à rendre au prêteur.
:::

:::point id=P2 type=nombre reponse="20" unite=€
5 000 € de chaque côté, 0,1 % par ordre. Frais d'ordres pour toute l'opération, en € ?
:::

## Avancer, recommencer {#S4}

:::python
```python
import random
import numpy as np

g = random.Random(9)
e = [0]
for _ in range(1249):
    e.append(0.9*e[-1] + g.gauss(0, 1))
e = np.array(e)

for d in range(250, 1250, 250):
    m = e[d-250:d].mean()
    s = e[d-250:d].std()
    z = (e[d:d+250] - m) / s
    p, r = 0, 0
    for i in range(249):
        if p == 0 and abs(z[i]) > 1.5:
            p = -1 if z[i] > 0 else 1
            r = r - 0.4
        elif p * z[i] > 0:
            p, r = 0, r - 0.4
        r += p * (e[d+i+1] - e[d+i])
    print('tour', d // 250, round(r, 1))
```
:::

Ici, l'écart a été fabriqué pour revenir vers zéro : la règle gagne, frais compris. Remplace `0.9` par `1` : l'écart ne revient plus, et les tours deviennent un tirage au sort.

:::propriete id=prop-tours titre="Enchaîner les tours"
Des rendements $r_1, \dots, r_n$ donnent ensemble $(1 + r_1) \cdots (1 + r_n) - 1$.
:::

:::point id=P3 type=nombre reponse="8" unite=%
Deux tours : +20 %, puis −10 %. Rendement total, en % ?
:::

## Mieux que le hasard ? {#S5}

:::methode titre="Comparer à des paires au hasard"
1. Tire le même nombre de paires, dans les mêmes métiers.
2. Applique la même règle, les mêmes dates, les mêmes frais.
3. Recommence plusieurs centaines de fois.
4. Compte la part des tirages qui font au moins aussi bien que toi.
:::

:::point id=P4 type=nombre reponse="3" unite=%
500 tirages au hasard, 15 font au moins aussi bien. Quelle part, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="« Pourquoi devrais-je croire à votre test ? »"
Une question d'entretien.

--- solution ---

La journée du signal n'est jamais comptée, et le gain survit à un jour de retard en plus. Paires, ratios et seuils viennent toujours de l'année précédente. J'ai compté les quatre ordres, l'emprunt et les dividendes, et les actions disparues sont dans la base. Sur cinq cents tirages dans les mêmes métiers, moins de 5 % font aussi bien. Et voici ce que je ne sais pas : la taille maximale avant de déplacer les prix.
:::

## Récapitulatif {#S7}

:::resume
- Position d'hier, mouvement d'aujourd'hui.
- Quatre ordres, un emprunt, des dividendes.
- Choisir, négocier, recommencer.
- Le hasard, avec la même règle, est le bon adversaire.
:::

:::references
- [gatev-2006] couvre : périodes de formation et de négociation, comparaison à des paires tirées au hasard ; article non ouvert, en anglais.
- [bailey-2014] couvre : résultats gonflés par le nombre d'essais ; article non ouvert, en anglais.
- [numpy-debutants] couvre : tranches et différences ; en anglais.
:::
