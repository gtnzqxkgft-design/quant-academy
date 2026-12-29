## Deux points d'avance {#S1}

:::presentation
Un gérant est payé pour s'écarter de son indice, dans le bon sens. Ce chapitre mesure de combien il s'écarte, ce qu'il en tire, et comment on lui donne un budget pour le faire.
:::

:::objectifs
- Calculer un écart de suivi et un ratio d'information.
- Estimer le temps qu'il faut pour prouver un talent.
- Relier qualité des prévisions et nombre de paris.
- Répartir un budget de risque entre des gérants.
:::

## S'écarter de l'indice {#S2}

:::definition id=def-suivi titre="Écart de suivi"
Le rendement actif d'une période est $a = R - R_b$ : le fonds moins l'indice. L'écart de suivi est l'écart type de $a$ :

$$TE = \sqrt{\mathrm{Var}(R - R_b)}$$

En anglais : *tracking error*. On passe du mois à l'année en multipliant par $\sqrt{12}$.
:::

:::point id=P1 type=nombre reponse="2" unite=%
Écarts avec l'indice, sur quatre mois : +2, −2, +2, −2 %. Écart de suivi mensuel, en % ?
:::

## Le ratio d'information {#S3}

:::definition id=def-ratio titre="Ratio d'information"
$$IR = \frac{\text{avance moyenne sur l'indice}}{\text{écart de suivi}}$$

C'est l'avance obtenue pour chaque point de risque pris contre l'indice.
:::

:::propriete id=prop-preuve titre="Le temps de la preuve"
Avec un ratio annuel $IR$ observé sur $T$ années, la statistique de test de l'avance moyenne vaut $t = IR \times \sqrt{T}$.
:::

:::demonstration de=prop-preuve
L'avance moyenne $\bar{a}$ sur $T$ années sans lien a une erreur type égale à $TE \div \sqrt{T}$. On divise : $t = \bar{a} \div (TE \div \sqrt{T}) = (\bar{a} \div TE) \times \sqrt{T}$. Le premier facteur est le ratio d'information.
:::

:::point id=P2 type=nombre reponse="0,5"
Fonds : 11 %. Indice : 8 %. Écart de suivi : 6 %. Ratio d'information ?
:::

## Un petit talent, souvent {#S4}

:::definition id=def-loi titre="Loi fondamentale de la gestion active"
Si la corrélation entre prévisions et résultats vaut $IC$, et si le gérant fait $N$ paris **indépendants** par an :

$$IR \approx IC \times \sqrt{N}$$
:::

:::attention
C'est une approximation. Elle suppose des paris sans lien, un talent constant et aucune contrainte. Dans la réalité, les règles du fonds et les coûts font perdre une partie de ce ratio.
:::

:::point id=P3 type=nombre reponse="1"
Qualité des prévisions : 0,05. Paris indépendants par an : 400. Ratio d'information ?
:::

## Un budget de risque {#S5}

:::methode titre="Répartir un écart de suivi"
1. Fixer l'écart de suivi total que le client accepte.
2. Donner plus de budget aux gérants dont le ratio est solide.
3. Réunir des gérants sans lien : les variances s'ajoutent, pas les écarts types.
4. Comparer l'écart réel à l'écart prévu.
:::

:::point id=P4 type=nombre reponse="2"
Ratio d'information : 0,4. Budget d'écart de suivi : 5 %. Avance attendue, en points ?
:::

## Comme en entretien {#S6}

Un gérant sans aucun talent et un bon gérant, sur cinq ans. Combien de fois chacun affiche-t-il un ratio d'au moins 0,5 ?

```python
import random
random.seed(4)
for vrai in [0, 0.5]:
    k = 0
    for i in range(5000):
        a = [random.gauss(vrai, 1)
             for j in range(5)]
        if sum(a) / 5 >= 0.5:
            k += 1
    print(vrai, round(100 * k / 5000), '%')
```

Sans aucun talent, 14 % des gérants paraissent très bons sur cinq ans, et le bon gérant n'y arrive qu'une fois sur deux. Le ratio observé trompe dans les deux sens.

:::exemple titre="Un client et trois gérants"
Trois gérants sans lien ont chacun un ratio de 0,4 et un écart de suivi de 3 %. Que gagne le client à les prendre tous ?

--- solution ---

Avance totale : $3 \times 0{,}4 \times 3 = 3{,}6$ points. Écart de suivi : $\sqrt{9 + 9 + 9} \approx 5{,}2$ %. Ratio : $3{,}6 \div 5{,}2 \approx 0{,}69$. C'est $0{,}4 \times \sqrt{3}$ : la même racine que dans la loi fondamentale.
:::

## Récapitulatif {#S7}

:::resume
- Rendement actif : fonds moins indice.
- Écart de suivi : l'écart type de ces différences.
- Ratio d'information : avance ÷ écart de suivi.
- Preuve : ratio × racine des années.
- Loi fondamentale : qualité × racine du nombre de paris.
:::

:::references
- [bkm-investments] couvre : le ratio d'information et la gestion active ; en anglais, ouvrage non ouvert.
- [cfa-programme] couvre : l'écart de suivi et la loi fondamentale ; en anglais.
- [python-tutoriel-fr] couvre : les boucles des programmes.
:::
