## +400 % en un an {#S1}

:::presentation
Quatrième projet : le moteur qui rejoue le passé jour après jour, tient les comptes et donne un bilan. Tu lui apprends aussi à se surveiller lui-même, car un moteur faux flatte toujours son auteur.
:::

:::objectifs
- Avancer dans le temps sans jamais regarder demain.
- Tenir l'argent, les actions et les frais.
- Résumer un test par son gain, sa pire baisse et son ratio de Sharpe.
- Vérifier le moteur sur des cas dont la réponse est connue.
:::

:::attention
Les prix, les frais et les stratégies de ce chapitre sont inventés. Rien ici n'est un conseil d'achat.
:::

## Jour après jour {#S2}

:::definition id=def-jour titre="Une journée du moteur"
1. Recevoir les prix du jour.
2. Exécuter l'ordre décidé la veille.
3. Noter la valeur du portefeuille.
4. Calculer le signal, avec les prix connus.
5. Préparer l'ordre du lendemain.
:::

:::point id=P1 type=nombre reponse="-2" unite=%
Hier soir, tout ton argent était en actions. Aujourd'hui, le marché perd 2 %. Ce soir, tu vends tout. Résultat de la journée, en % ?
:::

## Le livre de comptes {#S3}

:::definition id=def-valeur titre="Valeur du portefeuille"
$V_t = C_t + n_t \, p_t$, avec $C_t$ l'argent disponible, $n_t$ le nombre d'actions et $p_t$ le prix. Un achat de $q$ actions donne $C_t = C_{t-1} - q \, p_t - f$, où $f$ désigne les frais.
:::

:::point id=P2 type=nombre reponse="797" unite=€
Tu as 2 000 €. Tu achètes 30 actions à 40 €, avec 3 € de frais. Argent restant, en € ?
:::

## Deux nombres côte à côte {#S4}

:::definition id=def-baisse titre="Pire baisse"
$\min_t \left( \dfrac{V_t}{\max_{s \leq t} V_s} - 1 \right)$ : chaque jour, on compare la valeur au plus haut atteint jusque-là.
:::

:::propriete id=prop-an titre="Du jour à l'année"
Si les jours sont indépendants, la moyenne se multiplie par le nombre de jours et l'écart type par sa racine. Le ratio de Sharpe se multiplie donc par la racine.
:::

:::point id=P3 type=nombre reponse="20" unite=%
Sommet : 150 €. Creux suivant : 120 €. Baisse, en % ?
:::

## Chasser les erreurs {#S5}

Le moteur entier tient en une trentaine de lignes. Il achète quand le prix dépasse sa moyenne de vingt jours.

:::python
```python
import numpy as np

g = np.random.default_rng(9)
r = g.normal(0.0003, 0.01, 1000)
p = 100 * np.cumprod(1 + r)
cash, n, frais = 10000.0, 0, 5
voulu, ordres, val = 0, 0, []
for i in range(1000):
    if voulu and n == 0:
        n = int((cash - frais) // p[i])
        cash = cash - n * p[i] - frais
        ordres += 1
    elif not voulu and n > 0:
        cash = cash + n * p[i] - frais
        n = 0
        ordres += 1
    val.append(cash + n * p[i])
    if i >= 20:
        m = p[i - 20:i].mean()
        voulu = p[i] > m
v = np.array(val)
h = np.maximum.accumulate(v)
d = 100 * (v / h - 1).min()
print('ordres     ', ordres)
print('moteur     ', round(v[-1]), '€')
print('garder     ', round(1e4 * p[-1] / p[0]), '€')
print('pire baisse', round(d), '%')
```
:::

Ici, la stratégie fait moins bien que garder l'action. Remplace maintenant `p[i] > m` par `r[(i + 2) % 1000] > 0` : le moteur devine la hausse du surlendemain, et le miracle de minuit apparaît. Tu sais désormais le reconnaître.

:::methode titre="Vérifier un moteur"
1. Ne rien acheter : la valeur ne bouge pas.
2. Acheter et garder : on retrouve le calcul fait à la main.
3. Cours figé : on perd exactement les frais.
4. Ordres au hasard, cours sans tendance : on perd les frais, en moyenne.
5. Chaque soir : argent positif, total juste.
:::

:::point id=P4 type=nombre reponse="960" unite=€
Le cours est figé. Départ : 1 000 €. Ta stratégie passe 20 ordres à 2 € de frais. Valeur finale, en € ?
:::

## Comme un quant {#S6}

:::exemple titre="« Comment savez-vous que votre moteur ne triche pas ? »"
Une question d'entretien.

--- solution ---

Le signal du soir ne sert que le lendemain, la boucle l'impose. Sur un cours figé, je perds les frais au centime près. Avec des ordres au hasard, sur mille essais, la moyenne est négative, du montant des frais. Et un surveillant arrête le test si l'argent devient négatif. J'ai aussi glissé exprès une règle qui regarde demain : le résultat explose, et je sais à quoi ressemble la triche.
:::

## Récapitulatif {#S7}

:::resume
- Signal ce soir, ordre demain.
- Valeur = argent + actions × prix.
- Gain et pire baisse, toujours ensemble.
- Placebo, cours figé, achat simple : trois contrôles avant toute idée.
:::

:::references
- [bailey-2014] couvre : trop d'essais et faux bons résultats ; en anglais, article non ouvert.
- [lo-2002] couvre : marge d'erreur du ratio de Sharpe ; en anglais, article non ouvert.
:::
