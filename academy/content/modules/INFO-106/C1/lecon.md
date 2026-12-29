## Trois fois plus haut {#S1}

:::presentation
Un graphique se lit en une seconde, et se croit en une seconde. Ici, tu apprends à en faire un bon avec quatre lignes de Python, et à repérer ceux qui trompent.
:::

:::objectifs
- Mettre des cours en base 100 et les tracer avec matplotlib.
- Lire un axe logarithmique.
- Choisir entre courbe, histogramme et nuage de points.
- Repérer un axe coupé ou un point de départ choisi.
:::

## La base 100 {#S2}

:::definition id=def-base titre="Base 100"
Cours $P_0, P_1, \dots, P_n$. La série en base 100 vaut :

$$B_t = 100 \times \frac{P_t}{P_0}$$
:::

Toutes les courbes partent de 100. Une valeur de 130 veut dire : +30 % depuis le départ. Le prix, lui, a disparu.

:::attention
La date de départ compte. Deux actions doivent partir du **même jour** : on garde d'abord les dates communes.
:::

:::point id=P1 type=nombre reponse="125"
Un cours passe de 80 € à 100 €. Valeur d'arrivée en base 100 ?
:::

## L'axe qui multiplie {#S3}

:::definition id=def-log titre="Axe logarithmique"
Une même distance correspond à une même **multiplication**. La hauteur d'un cours $P$ est proportionnelle à $\log P$.
:::

:::propriete id=prop-droite titre="Taux constant"
Sur un axe logarithmique, un cours qui grandit à taux constant dessine une droite.
:::

:::demonstration de=prop-droite
Avec un taux $g$ par an, $P_t = P_0 (1+g)^t$. Donc $\log P_t = \log P_0 + t \log(1+g)$ : c'est une fonction affine de $t$, de pente $\log(1+g)$.
:::

En Python, une seule ligne suffit : `plt.yscale('log')`.

:::point id=P2 type=nombre reponse="9"
Sur un axe logarithmique, doubler prend 3 cm. Combien de cm de 10 € à 80 € ?
:::

## Une question, un graphique {#S4}

| Je veux voir | Graphique | Commande |
|---|---|---|
| une évolution | courbe | `plt.plot(x, y)` |
| une répartition | histogramme | `plt.hist(x, bins=20)` |
| un lien entre deux séries | nuage de points | `plt.scatter(x, y)` |
| des tailles à comparer | barres | `plt.bar(noms, y)` |

:::attention
Le nombre de tranches change l'histogramme. Trop peu : la forme disparaît. Trop : on ne voit que le hasard.
:::

:::point id=P3 type=nombre reponse="3" unite=%
Un histogramme décrit 400 jours. La tranche de gauche en compte 12. Quelle part des jours, en % ?
:::

## L'art de tromper {#S5}

:::methode titre="Cinq questions devant un graphique"
1. Où commence l'axe ? Des barres partent de zéro.
2. Où commence la période ? Au plus bas, tout monte.
3. Y a-t-il deux axes verticaux ? Alors leur croisement ne veut rien dire.
4. Est-ce un cumul ? Un cumul monte presque toujours.
5. D'où viennent les données ?
:::

:::point id=P4 type=nombre reponse="3"
Deux barres : 70 et 80. L'axe commence à 65. Combien de fois la seconde paraît-elle plus haute ?
:::

## Comme un quant {#S6}

Le même cours, sur deux axes. Change `gain` et relance :

```python
import matplotlib.pyplot as plt
gain = 0.08
p = [100]
for an in range(50):
    g = gain
    if an == 5:
        g = -0.5
    p.append(p[-1] * (1 + g))
plt.plot(p)
plt.title('Axe ordinaire')
plt.xlabel('années')
plt.show()
plt.plot(p)
plt.yscale('log')
plt.title('Axe logarithmique')
plt.xlabel('années')
plt.show()
print(round(p[5]), round(p[6]))
```

La sixième année, le cours perd la moitié de sa valeur : de 147 € à 73 €. Sur le premier graphique, on la remarque à peine. Sur le second, c'est l'accident du siècle.

:::exemple titre="« Que penses-tu de ce graphique ? »"
Une brochure montre un fonds à +60 % « depuis octobre », sur un axe qui va de 95 à 165, sans l'indice de référence.

--- solution ---

Trois questions. Pourquoi octobre : était-ce le point bas ? Je demande la courbe depuis la création du fonds. Que faisait le marché au même moment ? Je trace les deux en base 100, depuis le même jour. Enfin l'axe : pour une courbe, partir de 95 n'est pas un problème, puisqu'il est affiché.
:::

## Récapitulatif {#S7}

:::resume
- Base 100 : chaque cours divisé par le premier, fois 100.
- Axe logarithmique : même distance, même multiplication.
- Taux constant : une droite sur cet axe.
- Évolution, répartition, lien : courbe, histogramme, nuage.
- Des barres partent de zéro.
- Regarde toujours la date de départ.
:::

:::references
- [matplotlib-debut] couvre : figure, axes, courbes et échelles ; en anglais.
- [openstax-finance] couvre : rendements et graphiques de cours ; en anglais.
- [python-tutoriel-fr] couvre : les listes et les fonctions.
:::
