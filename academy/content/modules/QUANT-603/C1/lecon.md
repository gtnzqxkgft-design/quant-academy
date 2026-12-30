## Le même code, un autre monde {#S1}

:::presentation
Une stratégie gagne six mois, puis rend tout, sans que son code ait changé. Le marché, lui, a changé de régime. Tu apprends à le mesurer, à ne pas clignoter, puis à deviner ce que l'on ne voit pas.
:::

:::objectifs
- Mesurer l'agitation d'une période et la ramener à l'année.
- Étiqueter un historique avec une ligne choisie pour une bonne raison.
- Éviter les allers-retours avec deux lignes.
- Expliquer ce qu'un régime caché apporte de plus.
:::

## Deux humeurs {#S2}

:::definition id=def-regime titre="Régime de marché"
Une période pendant laquelle le marché bouge selon les mêmes règles : même agitation, même tendance, mêmes liens entre les actions. On en change plus ou moins brusquement, et sans prévenir.
:::

:::point id=P1 type=nombre reponse="16" unite=%
Un jour ordinaire bouge de 1 %. Volatilité sur un an, en %, avec 256 jours de Bourse ?
:::

## Tracer une ligne {#S3}

:::definition id=def-methode titre="Étiqueter un historique"
1. Choisir ce que l'on mesure : volatilité, tendance, croissance, inflation.
2. Fixer la ligne, avec une raison écrite.
3. Étiqueter chaque jour, avec les seules données connues ce jour-là.
4. Comparer les gains, régime par régime.
:::

On peut croiser deux mesures. Avec la croissance et l'inflation, chacune forte ou faible, on obtient quatre régimes de l'économie.

:::point id=P2 type=nombre reponse="15" unite=%
Sur 400 jours, 60 dépassent la ligne. Part du temps en régime agité, en % ?
:::

## Le voyant qui clignote {#S4}

:::definition id=def-deux-lignes titre="Deux lignes"
On allume au-dessus de la ligne haute, on éteint sous la ligne basse. Entre les deux, on garde l'état précédent. Les ingénieurs appellent cela une hystérésis.
:::

Voici 500 jours fabriqués, avec une tempête de 80 jours au milieu :

:::python
```python
import numpy as np

g = np.random.default_rng(4)
s = [0.6] * 250 + [2.0] * 80
s = s + [0.6] * 170
r = g.normal(0, s)
v = []
for i in range(20, 500):
    v.append(16 * r[i-20:i].std())

def voyant(haut, bas):
    e, t = 0, []
    for x in v:
        if x > haut:
            e = 1
        if x < bas:
            e = 0
        t.append(e)
    return np.array(t)

for h, b in [(11, 11), (15, 10)]:
    t = voyant(h, b)
    n = (t[1:] != t[:-1]).sum()
    print(h, b, 'changements', n)
    print('  jours allumés', t.sum())
```
:::

Avec une seule ligne à 11, le voyant change 26 fois d'avis. Avec deux lignes, 2 fois : il s'allume, puis s'éteint. Les deux voyants restent allumés plus de 80 jours, car la volatilité des 20 derniers jours met du temps à redescendre.

Change la graine `4` plusieurs fois. Le nombre de changements du premier voyant bouge beaucoup. Celui du second reste à 2 dans la plupart des cas.

:::point id=P3 type=nombre reponse="2"
On allume au-dessus de 25, on éteint sous 15. Volatilité : 16, 28, 20, 14. Combien de jours allumés ?
:::

## L'humeur cachée {#S5}

:::definition id=def-cache titre="Régime caché"
Un régime que l'on ne mesure pas directement. On suppose qu'il existe, on observe les rendements qu'il produit, et on calcule la probabilité d'y être. On dit aussi régime latent.
:::

Une ligne répond oui ou non. Un régime caché répond avec un degré de confiance. En échange, il faut supposer beaucoup de choses : combien de régimes, et comment chacun bouge.

:::point id=P4 type=nombre reponse="65" unite=%
Gros mouvements passés : 13 en régime agité, 7 en régime calme. En voilà un. Probabilité d'être en régime agité, en % ?
:::

## Comme un quant {#S6}

:::exemple titre="« Combien de régimes faut-il ? »"
Une question d'entretien sur la construction d'un modèle.

--- solution ---

Le moins possible. Avec deux régimes, chacun garde assez de jours pour être mesuré. Avec six, certains n'ont que quelques semaines d'histoire, et le modèle décrit des accidents. Je commence à deux, je vérifie que chaque séjour dure, puis je demande si un troisième améliore les résultats sur des années que le modèle n'a pas vues.
:::

## Récapitulatif {#S7}

:::resume
- Un régime : des règles qui tiennent un temps, puis changent.
- L'agitation n'est pas la direction.
- Fixe ta ligne avant de voir les gains.
- Deux lignes évitent le clignotement.
- Un régime caché se donne en probabilité.
:::

:::references
- [mit-6-041] couvre : probabilités conditionnelles et chaînes de Markov ; en anglais.
- [numpy-debutants] couvre : tableaux et tirages utilisés dans le programme ; en anglais.
:::
